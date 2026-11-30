#!/usr/bin/env python3
"""Local health check (lint) script for the Bond-wiki LLM Wiki repository."""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from pathlib import Path

CONTENT_CATEGORIES = ("concepts", "mechanisms", "comparisons", "examples", "myths")
VALID_STATUSES = ("verified", "draft", "needs-review")
KEBAB_MD_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*\.md$")
MD_LINK_RE = re.compile(r"(?<!!)\[[^\]]+\]\(([^)]+)\)")
INLINE_SOURCE_RE = re.compile(r"\[source:\s*(raw/[^\]\s]+)")
RAW_IGNORED_NAMES = {"README.md", ".gitkeep", ".DS_Store"}

# Common non-Taiwan financial terms to flag for terminology consistency.
TERMINOLOGY_WATCHLIST = {
    "收益率": "建議改用台灣慣用語「殖利率」",
    "國債": "建議改用台灣慣用語「公債」（除非指稱特定專有名詞如美國國債期貨）",
    "久期": "建議改用台灣慣用語「存續期間」",
    "票息率": "建議統一使用「票面利率」",
}


@dataclass
class LintResult:
    """Collects lint errors, warnings, and summary metrics."""

    errors: list[str] = field(default_factory=list)
    warnings: list[str] = field(default_factory=list)
    raw_count: int = 0
    page_count: int = 0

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
    current_list_key: str | None = None
    for line in lines[1:end_idx]:
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue
        if stripped.startswith("- ") and current_list_key is not None:
            items = data.setdefault(current_list_key, [])
            if isinstance(items, list):
                items.append(stripped[2:].strip().strip("\"'"))
            continue
        current_list_key = None
        if ":" not in line:
            continue
        key, raw_val = line.split(":", 1)
        key = key.strip()
        val = raw_val.strip()
        if val == "":
            data[key] = []
            current_list_key = key
        elif val.startswith("[") and val.endswith("]"):
            inner = val[1:-1].strip()
            data[key] = [
                item.strip().strip("\"'") for item in inner.split(",") if item.strip()
            ]
        else:
            data[key] = val.strip("\"'")

    body = "\n".join(lines[end_idx + 1 :])
    return data, body


def strip_code_blocks(text: str) -> str:
    """Remove fenced code blocks so example snippets are not checked as links."""
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def collect_raw_files(root: Path) -> set[str]:
    """Return relative POSIX paths (e.g. 'raw/foo.md') for all raw source files."""
    raw_dir = root / "raw"
    if not raw_dir.exists():
        return set()
    files: set[str] = set()
    for path in raw_dir.rglob("*"):
        if not path.is_file() or path.name in RAW_IGNORED_NAMES:
            continue
        files.add(path.relative_to(root).as_posix())
    return files


def collect_registered_sources(root: Path) -> dict[str, str]:
    """Parse wiki/sources.md markdown table into {raw_path: ingest_status}."""
    sources_file = root / "wiki" / "sources.md"
    if not sources_file.exists():
        return {}
    registered: dict[str, str] = {}
    for line in sources_file.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if not cells:
            continue
        match = re.search(r"(raw/[A-Za-z0-9._/-]+)", cells[0])
        if match:
            status = cells[5].lower() if len(cells) >= 6 else ""
            registered[match.group(1)] = status
    return registered


def collect_content_pages(root: Path) -> list[Path]:
    """Return sorted list of wiki content markdown pages across categories."""
    pages: list[Path] = []
    wiki_dir = root / "wiki"
    for category in CONTENT_CATEGORIES:
        cat_dir = wiki_dir / category
        if not cat_dir.exists():
            continue
        for path in sorted(cat_dir.glob("*.md")):
            pages.append(path)
    return pages


def extract_relative_links(md_path: Path, root: Path) -> list[tuple[str, Path | None]]:
    """Extract relative file links from a markdown file and resolve their target Paths."""
    text = strip_code_blocks(md_path.read_text(encoding="utf-8"))
    results: list[tuple[str, Path | None]] = []
    for raw_target in MD_LINK_RE.findall(text):
        target = raw_target.strip().split()[0]
        if target.startswith(("http://", "https://", "mailto:", "#")):
            continue
        path_part = target.split("#", 1)[0]
        if not path_part:
            continue
        resolved = (md_path.parent / path_part).resolve()
        try:
            resolved.relative_to(root.resolve())
        except ValueError:
            results.append((target, None))
            continue
        results.append((target, resolved))
    return results


def check_raw_and_sources(
    root: Path,
    raw_files: set[str],
    registered: dict[str, str],
    cited_raw_files: set[str],
    result: LintResult,
) -> None:
    """Verify raw/ files are registered, ingested, and cited."""
    if not (root / "wiki" / "sources.md").exists():
        result.error("缺少來源登錄檔: wiki/sources.md")
        return

    for raw_rel in sorted(raw_files):
        if raw_rel not in registered:
            result.error(f"未登錄於 wiki/sources.md 的原始檔案: {raw_rel}")
        else:
            status = registered[raw_rel]
            if "ingested" not in status:
                result.error(f"尚未完成 Ingest 的原始檔案 ({status or '未標狀態'}): {raw_rel}")
        if raw_rel not in cited_raw_files:
            result.warn(f"尚未被任何 wiki 頁面引用的原始檔案: {raw_rel}")

    for reg_raw in sorted(registered):
        if not (root / reg_raw).exists():
            result.error(f"wiki/sources.md 登錄了不存在的檔案: {reg_raw}")


def check_page(
    page: Path,
    root: Path,
    registered: dict[str, str],
    index_links: set[Path],
    result: LintResult,
) -> tuple[set[str], set[Path]]:
    """Validate frontmatter, citations, links, and terminology for one content page."""
    rel = page.relative_to(root).as_posix()
    expected_cat = page.parent.name
    cited_raw: set[str] = set()
    outbound_pages: set[Path] = set()

    if not KEBAB_MD_RE.match(page.name):
        result.error(f"檔名不符合英文 kebab-case 規範: {rel}")

    raw_text = page.read_text(encoding="utf-8")
    fm, body = parse_frontmatter(raw_text)
    if fm is None:
        result.error(f"缺少或無法解析 YAML frontmatter: {rel}")
        return cited_raw, outbound_pages

    for req_key in ("title", "category", "status", "sources", "updated", "tags"):
        if req_key not in fm or not fm[req_key]:
            result.error(f"{rel} 缺少必要 frontmatter 欄位: {req_key}")

    if fm.get("category") and fm.get("category") != expected_cat:
        result.error(
            f"{rel} 的 category ({fm.get('category')}) 與所在資料夾 ({expected_cat}) 不符"
        )

    status = str(fm.get("status", ""))
    if status and status not in VALID_STATUSES:
        result.error(f"{rel} 的 status 無效 ({status})，應為 {', '.join(VALID_STATUSES)}")

    fm_sources = fm.get("sources")
    if isinstance(fm_sources, list):
        for src in fm_sources:
            src_str = str(src)
            cited_raw.add(src_str)
            if not (root / src_str).exists():
                result.error(f"{rel} frontmatter 引用不存在的來源: {src_str}")
            elif src_str not in registered:
                result.error(f"{rel} frontmatter 引用未登錄於 sources.md 的來源: {src_str}")

    clean_body = strip_code_blocks(body)
    inline_sources = INLINE_SOURCE_RE.findall(clean_body)
    if not inline_sources:
        result.error(f"{rel} 內文缺少行內來源標註（格式：[source: raw/<filename>.md]）")
    for src in inline_sources:
        cited_raw.add(src)
        if not (root / src).exists():
            result.error(f"{rel} 內文引用不存在的來源: {src}")
        elif src not in registered:
            result.error(f"{rel} 內文引用未登錄於 sources.md 的來源: {src}")

    if page.resolve() not in index_links:
        result.error(f"{rel} 尚未收錄於 wiki/index.md")

    for target_str, resolved in extract_relative_links(page, root):
        if resolved is None or not resolved.exists():
            result.error(f"{rel} 包含斷裂或越界連結: {target_str}")
        elif resolved != page.resolve() and resolved.suffix == ".md":
            outbound_pages.add(resolved)

    for bad_term, suggestion in TERMINOLOGY_WATCHLIST.items():
        if bad_term in clean_body:
            result.warn(f"{rel} 出現非統一術語「{bad_term}」— {suggestion}")

    return cited_raw, outbound_pages


def run_lint(root: Path) -> LintResult:
    """Run all structural, citation, link, and index checks across the repository."""
    result = LintResult()

    index_path = root / "wiki" / "index.md"
    log_path = root / "wiki" / "log.md"
    if not index_path.exists():
        result.error("缺少索引檔: wiki/index.md")
    if not log_path.exists():
        result.error("缺少異動日誌: wiki/log.md")

    index_links: set[Path] = set()
    if index_path.exists():
        for target_str, resolved in extract_relative_links(index_path, root):
            if resolved is None or not resolved.exists():
                result.error(f"wiki/index.md 包含斷裂連結: {target_str}")
            else:
                index_links.add(resolved)

    raw_files = collect_raw_files(root)
    registered = collect_registered_sources(root)
    pages = collect_content_pages(root)
    result.raw_count = len(raw_files)
    result.page_count = len(pages)

    cited_raw_files: set[str] = set()
    inbound_counts: dict[Path, int] = {p.resolve(): 0 for p in pages}

    for page in pages:
        page_cited, outbound = check_page(page, root, registered, index_links, result)
        cited_raw_files.update(page_cited)
        for target in outbound:
            if target in inbound_counts:
                inbound_counts[target] += 1

    if len(pages) >= 2:
        for page in pages:
            if inbound_counts[page.resolve()] == 0:
                rel = page.relative_to(root).as_posix()
                result.warn(f"孤兒頁面（尚無其他知識頁面連入）: {rel}")

    check_raw_and_sources(root, raw_files, registered, cited_raw_files, result)
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description="Lint the Bond-wiki LLM Wiki.")
    parser.add_argument(
        "--root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Repository root directory (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Treat warnings as errors (non-zero exit code).",
    )
    args = parser.parse_args()

    res = run_lint(args.root.resolve())
    print("=== Bond-wiki Lint Report ===")
    print(f"Raw 原始檔案數: {res.raw_count}")
    print(f"Wiki 知識頁面數: {res.page_count}")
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
        print("\n檢查通過：目前結構、連結與來源紀錄皆正常。")

    has_failure = bool(res.errors) or (args.strict and bool(res.warnings))
    return 1 if has_failure else 0


if __name__ == "__main__":
    sys.exit(main())
