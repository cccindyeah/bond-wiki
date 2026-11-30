#!/usr/bin/env python3
"""Structure, traceability, and render-readiness linter for the slide workflow."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

KEBAB_MD_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.md$")
WIKI_PATH_RE = re.compile(r"wiki/[a-z0-9-]+/[a-z0-9-]+\.md")
RAW_PATH_RE = re.compile(r"raw/[a-z0-9-]+\.md")
CARD_PATH_RE = re.compile(r"(?:outputs/bond-slides/)?cards/[a-z0-9-]+\.md")
INLINE_SOURCE_RE = re.compile(r"\[source:\s*(raw/[^\]\s]+)\]")
SLIDE_HEADING_RE = re.compile(r"^#{2,3}\s+Slide\s+(\d+)\b", re.IGNORECASE | re.MULTILINE)
TERMINOLOGY_WATCHLIST = {
    "收益率": "建議改用台灣慣用語「殖利率」",
    "國債": "建議改用台灣慣用語「公債」",
    "久期": "建議改用台灣慣用語「存續期間」",
    "票息率": "建議統一使用「票面利率」",
}

MIN_SLIDES = 10
MAX_SLIDES = 12
MAX_DRAFT_CHARS = 1200
MAX_DRAFT_LINES = 30


@dataclass
class SlideLintResult:
    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    card_count: int = 0
    outline_slides: int = 0
    draft_slides: int = 0
    html_slides: int = 0

    def error(self, msg: str) -> None:
        self.errors.append(msg)

    def warn(self, msg: str) -> None:
        self.warnings.append(msg)


def parse_frontmatter(text: str) -> tuple[dict[str, object] | None, str]:
    """Parse minimal YAML frontmatter without external dependencies."""
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return None, text
    end_idx = None
    for idx in range(1, len(lines)):
        if lines[idx].strip() == "---":
            end_idx = idx
            break
    if end_idx is None:
        return None, text

    data: dict[str, object] = {}
    current_key: str | None = None
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_key is not None:
            items = data.setdefault(current_key, [])
            if isinstance(items, list):
                items.append(stripped[2:].strip().strip("\"'"))
            continue
        current_key = None
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip()
        val = raw_val.strip()
        if val == "":
            data[key] = []
            current_key = key
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [
                item.strip().strip("\"'") for item in inner.split(",") if item.strip()
            ]
        else:
            data[key] = val.strip("\"'")
    return data, "\n".join(lines[end_idx + 1 :])


def check_sources_file(root: Path, result: SlideLintResult) -> None:
    """Validate outputs/bond-slides/sources.md and its referenced wiki/raw files."""
    sources_path = root / "outputs" / "bond-slides" / "sources.md"
    if not sources_path.exists():
        result.error("缺少簡報來源清單: outputs/bond-slides/sources.md")
        return

    text = sources_path.read_text(encoding="utf-8")
    wiki_refs = sorted(set(WIKI_PATH_RE.findall(text)))
    raw_refs = sorted(set(RAW_PATH_RE.findall(text)))

    if not wiki_refs:
        result.error("outputs/bond-slides/sources.md 未引用任何 wiki/ 頁面")
    if not raw_refs:
        result.error("outputs/bond-slides/sources.md 未引用任何 raw/ 來源")

    for rel in wiki_refs + raw_refs:
        if not (root / rel).exists():
            result.error(f"outputs/bond-slides/sources.md 引用不存在的路徑: {rel}")


def check_cards(root: Path, result: SlideLintResult) -> set[str]:
    """Validate outputs/bond-slides/cards/*.md and return set of valid card paths."""
    cards_dir = root / "outputs" / "bond-slides" / "cards"
    if not cards_dir.exists():
        result.error("缺少證據卡資料夾: outputs/bond-slides/cards/")
        return set()

    cards = sorted(p for p in cards_dir.glob("*.md") if p.name != "README.md")
    result.card_count = len(cards)
    if not cards:
        result.error("outputs/bond-slides/cards/ 內尚無任何證據卡")
        return set()

    valid_cards: set[str] = set()
    for card in cards:
        rel = card.relative_to(root).as_posix()
        if not KEBAB_MD_RE.match(card.name):
            result.error(f"證據卡檔名不符合 kebab-case: {rel}")

        fm, body = parse_frontmatter(card.read_text(encoding="utf-8"))
        if fm is None:
            result.error(f"證據卡缺少 YAML frontmatter: {rel}")
            continue

        for key in ("card_id", "title", "wiki_sources", "raw_sources", "updated"):
            if key not in fm or not fm[key]:
                result.error(f"{rel} 缺少必要 frontmatter 欄位: {key}")

        wiki_sources = fm.get("wiki_sources")
        if isinstance(wiki_sources, list):
            for w in wiki_sources:
                if not (root / str(w)).exists():
                    result.error(f"{rel} wiki_sources 路徑不存在: {w}")
        raw_sources = fm.get("raw_sources")
        if isinstance(raw_sources, list):
            for r in raw_sources:
                if not (root / str(r)).exists():
                    result.error(f"{rel} raw_sources 路徑不存在: {r}")

        inline_srcs = INLINE_SOURCE_RE.findall(body)
        if not inline_srcs:
            result.error(f"{rel} 內文缺少行內來源標註 [source: raw/...]")
        for src in inline_srcs:
            if not (root / src).exists():
                result.error(f"{rel} 內文引用不存在的 raw 來源: {src}")

        for bad_term, suggestion in TERMINOLOGY_WATCHLIST.items():
            if bad_term in body:
                result.warn(f"{rel} 出現非統一術語「{bad_term}」— {suggestion}")

        valid_cards.add(f"cards/{card.name}")

    return valid_cards


def check_outline(
    root: Path, valid_cards: set[str], result: SlideLintResult
) -> list[int]:
    """Validate outputs/bond-slides/outline.md structure, slide count, and mappings."""
    outline_path = root / "outputs" / "bond-slides" / "outline.md"
    if not outline_path.exists():
        result.error("缺少簡報大綱: outputs/bond-slides/outline.md")
        return []

    text = outline_path.read_text(encoding="utf-8")
    matches = list(SLIDE_HEADING_RE.finditer(text))
    slide_nums = [int(m.group(1)) for m in matches]
    result.outline_slides = len(slide_nums)

    if not (MIN_SLIDES <= len(slide_nums) <= MAX_SLIDES):
        result.error(
            f"outline.md 頁數 ({len(slide_nums)}) 不在 {MIN_SLIDES}-{MAX_SLIDES} 頁規範範圍內"
        )
    expected = list(range(1, len(slide_nums) + 1))
    if slide_nums != expected:
        result.error(f"outline.md 投影片編號不連貫: {slide_nums}")

    for idx, m in enumerate(matches):
        start = m.start()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        section = text[start:end]
        num = m.group(1)

        wiki_refs = WIKI_PATH_RE.findall(section)
        if not wiki_refs:
            result.error(f"outline.md Slide {num} 未標註對應的 wiki/ 頁面")
        for w in wiki_refs:
            if not (root / w).exists():
                result.error(f"outline.md Slide {num} 引用不存在的 wiki 頁面: {w}")

        card_refs = CARD_PATH_RE.findall(section)
        if not card_refs:
            result.error(f"outline.md Slide {num} 未綁定任何證據卡 (cards/...)")
        for c in card_refs:
            norm = c.replace("outputs/bond-slides/", "")
            if norm not in valid_cards:
                result.error(f"outline.md Slide {num} 引用不存在的證據卡: {c}")

    for bad_term, suggestion in TERMINOLOGY_WATCHLIST.items():
        if bad_term in text:
            result.warn(f"outline.md 出現非統一術語「{bad_term}」— {suggestion}")

    return slide_nums


def check_drafts(root: Path, expected_count: int, result: SlideLintResult) -> None:
    """Validate outputs/bond-slides/drafts/slide-XX.md files."""
    drafts_dir = root / "outputs" / "bond-slides" / "drafts"
    if not drafts_dir.exists():
        result.error("缺少逐頁稿資料夾: outputs/bond-slides/drafts/")
        return

    drafts = sorted(drafts_dir.glob("slide-*.md"))
    result.draft_slides = len(drafts)
    if not drafts:
        result.error("outputs/bond-slides/drafts/ 內尚無逐頁稿")
        return

    if expected_count and len(drafts) != expected_count:
        result.error(
            f"逐頁稿數量 ({len(drafts)}) 與 outline.md 頁數 ({expected_count}) 不符"
        )

    for draft in drafts:
        rel = draft.relative_to(root).as_posix()
        text = draft.read_text(encoding="utf-8")
        fm, body = parse_frontmatter(text)
        if fm is None:
            result.error(f"逐頁稿缺少 YAML frontmatter: {rel}")
            body_text = text
        else:
            body_text = body

        wiki_refs = WIKI_PATH_RE.findall(text)
        if not wiki_refs:
            result.error(f"{rel} 缺少 wiki/ 溯源標註")
        for w in wiki_refs:
            if not (root / w).exists():
                result.error(f"{rel} 引用不存在的 wiki 頁面: {w}")

        raw_refs = RAW_PATH_RE.findall(text)
        if not raw_refs:
            result.error(f"{rel} 缺少 raw/ 來源引用")
        for r in raw_refs:
            if not (root / r).exists():
                result.error(f"{rel} 引用不存在的 raw 來源: {r}")

        non_empty_lines = [ln for ln in body_text.splitlines() if ln.strip()]
        if len(non_empty_lines) > MAX_DRAFT_LINES:
            result.error(
                f"{rel} 內容行數過多 ({len(non_empty_lines)} > {MAX_DRAFT_LINES})，可能導致簡報溢出"
            )
        if len(body_text.strip()) > MAX_DRAFT_CHARS:
            result.error(
                f"{rel} 字數過長 ({len(body_text.strip())} > {MAX_DRAFT_CHARS})，請退回 Slide Drafting 精簡"
            )

        for bad_term, suggestion in TERMINOLOGY_WATCHLIST.items():
            if bad_term in body_text:
                result.warn(f"{rel} 出現非統一術語「{bad_term}」— {suggestion}")


def check_html(root: Path, expected_count: int, result: SlideLintResult) -> None:
    """Validate single-file offline HTML presentation output."""
    html_path = root / "outputs" / "why-bond-prices-rise-on-rate-cuts.html"
    if not html_path.exists():
        result.error("缺少最終 HTML 簡報: outputs/why-bond-prices-rise-on-rate-cuts.html")
        return

    html = html_path.read_text(encoding="utf-8")
    if re.search(r'<script[^>]+src=["\']https?://', html, re.IGNORECASE) or re.search(
        r'<link[^>]+href=["\']https?://', html, re.IGNORECASE
    ):
        result.error("HTML 簡報包含外部網路資源連結，不符合單一離線檔案規範")

    slide_blocks = re.findall(
        r'<section[^>]*class=["\'][^"\']*\bslide\b[^"\']*["\'][^>]*>(.*?)</section>',
        html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    result.html_slides = len(slide_blocks)
    if not (MIN_SLIDES <= len(slide_blocks) <= MAX_SLIDES):
        result.error(
            f"HTML 投影片頁數 ({len(slide_blocks)}) 不在 {MIN_SLIDES}-{MAX_SLIDES} 範圍內"
        )
    if expected_count and len(slide_blocks) != expected_count:
        result.error(
            f"HTML 投影片頁數 ({len(slide_blocks)}) 與大綱頁數 ({expected_count}) 不符"
        )

    for idx, block in enumerate(slide_blocks, start=1):
        if not WIKI_PATH_RE.search(block):
            result.error(f"HTML 第 {idx} 頁缺少 wiki/ 溯源頁尾標註")

    if "ArrowRight" not in html or "ArrowLeft" not in html:
        result.error("HTML 簡報缺少鍵盤左右方向鍵（ArrowLeft / ArrowRight）切頁邏輯")


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint slide workflow artifacts.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory.",
    )
    parser.add_argument(
        "--stage",
        choices=("sources", "cards", "pre-approval", "drafts", "render", "all"),
        default="pre-approval",
        help="Workflow stage to validate.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as errors.",
    )
    args = parser.parse_args()
    root = args.root.resolve()
    res = SlideLintResult()

    check_sources_file(root, res)
    valid_cards: set[str] = set()
    outline_nums: list[int] = []

    if args.stage in ("cards", "pre-approval", "drafts", "render", "all"):
        valid_cards = check_cards(root, res)
    if args.stage in ("pre-approval", "drafts", "render", "all"):
        outline_nums = check_outline(root, valid_cards, res)
    if args.stage in ("drafts", "render", "all"):
        check_drafts(root, len(outline_nums), res)
    if args.stage in ("render", "all"):
        check_html(root, len(outline_nums), res)

    print(f"=== Slide Workflow Lint Report (stage={args.stage}) ===")
    print(f"證據卡數 (Cards): {res.card_count}")
    print(f"大綱頁數 (Outline Slides): {res.outline_slides}")
    print(f"逐頁稿數 (Draft Slides): {res.draft_slides}")
    print(f"HTML 頁數 (Rendered Slides): {res.html_slides}")
    print(f"錯誤 (Errors): {len(res.errors)}")
    print(f"警告 (Warnings): {len(res.warnings)}")

    if res.errors:
        print("\n[ERRORS]")
        for err in res.errors:
            print(f"  - {err}")
    if res.warnings:
        print("\n[WARNINGS]")
        for warn in res.warnings:
            print(f"  - {warn}")
    if not res.errors and not res.warnings:
        print("\n檢查通過：目前階段產出結構與來源溯源皆符合規範。")

    has_failure = bool(res.errors) or (args.strict and bool(res.warnings))
    return 1 if has_failure else 0


if __name__ == "__main__":
    sys.exit(main())
