# AGENTS.md — 債券與利率 LLM Wiki 操作手冊與規範

本專案參考 Andrej Karpathy 的 **LLM Wiki** 架構，建立一個以「債券與利率」為核心的結構化知識庫，並作為後續產出教學 HTML 簡報《為什麼降息時，債券價格可能上漲？》的**唯一知識來源（Single Source of Truth）**。

---

## 1. 核心架構原則

1. **三層分離**：
   - `raw/`：**只讀不改（Immutable）**的原始資料層。所有事實、數據、公式與觀點的根源。
   - `wiki/`：**由 AI 編譯與維護**的知識層。包含概念頁、機制頁、比較頁、試算範例、迷思問答，以及 `index.md`、`sources.md`、`log.md`。
   - `outputs/`：**下游產出層**。所有簡報與教學文件只能引用 `wiki/` 內已驗證的知識，嚴禁直接引入未收錄於 `wiki/` 的外部宣稱。
2. **禁止捏造與幻覺**：所有定義、公式、歷史數據與因果論述必須可追溯至 `raw/` 檔案與核實過的原始來源網站。查不到或未核實的資訊一律不得寫入知識庫。

---

## 2. 目標讀者、語言與知識範圍

### 2.1 目標讀者與深度
- **讀者畫像**：一般大學生／社會新鮮人，具備一點點金融概念但並不充足，缺乏實際投資理財經驗。
- **撰寫風格**：**直覺類比 ＋ 數字試算範例 ＋ 基礎公式**（例如：修正存續期間估算價格變動公式）。先讓新手聽懂直覺，再帶出數字與公式驗證。

### 2.2 語言與命名規範
- **內容語言**：統一使用**台灣繁體中文**與台灣金融慣用術語（例如：`殖利率`、`公債`、`票面利率`、`存續期間`、`債券價格`）。
- **中英對照**：核心專有名詞於標題或首次出現時附上英文原名，例如：`到期殖利率（Yield to Maturity, YTM）`、`修正存續期間（Modified Duration）`。
- **檔案與目錄命名**：所有資料夾與 Markdown 檔名一律使用 **英文 kebab-case**（如 `wiki/concepts/coupon-rate.md`）。

### 2.3 知識範圍
- **7 大核心主題**（產出簡報前須完整涵蓋）：
  1. 債券基本概念（Bond Basics）
  2. 票面利率（Coupon Rate）
  3. 殖利率（Yield / Yield to Maturity, YTM）
  4. 債券價格（Bond Pricing）
  5. 存續期間（Duration）
  6. 利率風險（Interest Rate Risk）
  7. 央行升降息政策（Central Bank Monetary Policy）
- **允許延伸主題**：殖利率曲線與倒掛（Yield Curve & Inversion）、信用風險／違約風險、債券 ETF 與單一債券差異、實質利率與通膨預期等。
- **明確排除**：
  - 各國稅務法規（除非介紹特定商品結構時特別關鍵才簡要提及）。
  - 個股推薦或特定金融商品買賣建議。

---

## 3. 目錄結構

```text
Bond-wiki/
├── AGENTS.md                 # 本規範文件
├── raw/                      # 唯讀原始資料（使用者檔案與權威網頁存檔）
├── wiki/
│   ├── index.md              # 知識庫總目錄索引與 7 大主題進度
│   ├── sources.md            # 已驗證原始資料登錄表（含網址與權威層級）
│   ├── log.md                # 只增不減的異動日誌
│   ├── concepts/             # 核心概念頁
│   ├── mechanisms/           # 運作機制與公式頁
│   ├── comparisons/          # 易混淆概念比較頁
│   ├── examples/             # 數字試算案例頁
│   └── myths/                # 常見迷思與問答（含讀者提問沉澱）
├── scripts/
│   └── lint_wiki.py          # 本地自動化健康檢查腳本
└── outputs/                  # 教學 HTML 簡報產出區
```

---

## 4. 資料來源、引用與衝突處理規範

### 4.1 來源白名單與黑名單
- **白名單**：使用者提供的檔案，以及由 AI 搜尋並實地查核過的**具公信力權威網站**。
- **黑名單（嚴禁使用）**：未核實部落格、匿名論壇（如 PTT/Dcard/Reddit 匿名留言）、無法查證原始出處的轉載貼文、投資網紅無根據言論。

### 4.2 權威層級（Authority Tiers）
- **Tier 1**：央行與金融監管／官方機構（如 Fed、台灣央行、SEC Investor.gov、FINRA、證交所／櫃買中心）
- **Tier 2**：學術教材與國際專業協會（如 CFA Institute、大學教科書）
- **Tier 3**：具公信力之財經教育平台或大型金融機構研究教育專區（如 Investopedia 審訂條目）
- **Tier 4**：使用者個人筆記（核心數據與公式須配合 Tier 1–3 交叉核實）

### 4.3 引用與「事實 vs 類比」標示規範
1. **來源標註**：Wiki 頁面中所有定義、事實、數據與公式，必須在行內或段落末附上 `[source: raw/<filename>.md]`（可補充章節），並於頁尾列出完整來源清單。
2. **事實與類比分離**：
   - 來源文獻明確記載的定義／數據／機制 → 須標註 `[source: raw/...]`。
   - 為協助非金融背景讀者理解而設計的生活化類比或簡化數字試算 → 必須明確放在「**直覺類比**」或「**教學設計範例**」區塊，並註明 `[教學設計範例]`（不得偽裝成原始文獻數據；計算邏輯須符合對應公式）。

### 4.4 不同來源衝突處理
1. 優先採用較高權威層級（Tier 1 ＞ Tier 2 ＞ Tier 3 ＞ Tier 4）之定義與口徑。
2. **常用雙口徑並列**：若實務或教材中存在兩種皆常見的說法或定義（例如：`麥考利存續期間（Macaulay Duration）` 與 `修正存續期間（Modified Duration）` 常被混稱「存續期間」；或「央行降息通常推升債價」vs「長天期公債有時因通膨／財政預期而在降息時不漲反跌」），**兩者皆須明確並列呈現**，使用 `> [!WARNING] 口徑與觀點差異` 標示各自出處與適用情境，並於 `wiki/log.md` 記錄。

---

## 5. Wiki 頁面標準格式（Page Schema）

每個位於 `wiki/{concepts,mechanisms,comparisons,examples,myths}/*.md` 的頁面**必須**包含以下 YAML Frontmatter 與結構：

```markdown
---
title: 票面利率（Coupon Rate）
category: concepts
status: verified
sources:
  - raw/sec-what-are-bonds.md
updated: 2026-11-30
tags: [bond-basics, coupon-rate]
---

# 票面利率（Coupon Rate）

> [!NOTE] 一句話直覺（教學設計類比）
> ...

## 正式定義與核心要點
...（含 [source: raw/...] 引用）...

## 運作機制 / 公式（視頁面類型選填）
...

## 數字範例（教學設計範例）
...

## 常見關聯與延伸
- 相關概念：[到期殖利率](../concepts/yield-to-maturity.md)
- 易混淆比較：[票面利率 vs 殖利率](../comparisons/coupon-rate-vs-yield.md)

## 資料出處（Sources）
- [raw/sec-what-are-bonds.md](../../raw/sec-what-are-bonds.md) — 來源標題與章節說明
```

- `category` 必須為 `concepts`、`mechanisms`、`comparisons`、`examples`、`myths` 之一。
- `status` 可為 `verified`、`draft`、`needs-review`。

---

## 6. 標準作業流程（Workflows）

### Workflow A：權威資料查證與入庫（Research & Capture）
1. 當使用者要求蒐集資料或補充來源時，僅搜尋 Tier 1–3 權威網站，並實際開啟／核實網頁內容與網址可存取性。
2. 將整理好的原文摘要與關鍵段落存為 `raw/<kebab-case>.md`，檔頭必須註明標題、機構、權威層級、URL、查證日期。
3. 更新 `wiki/sources.md`（狀態先標記為 `pending` 或隨後的 `ingested`）。

### Workflow B：多篇批次 Ingest（Batch Ingest）
1. 一次讀取多份尚未處理的 `raw/` 檔案（檢查 `wiki/sources.md` 或 `lint_wiki.py` 報告）。
2. 進行跨來源比對：整理新知識點、檢查與既有 `wiki/` 頁面的術語／公式一致性，依 §4.4 處理衝突。
3. 批次建立或更新 `wiki/{concepts,mechanisms,comparisons,examples,myths}/` 頁面，並維護雙向內部連結。
4. 同步更新 `wiki/index.md`、`wiki/sources.md`（將狀態標為 `ingested`）以及 `wiki/log.md`。
5. 執行 `python3 scripts/lint_wiki.py` 確認結構無誤，並向使用者回報**完整變更清單**（新增／修改頁面、覆蓋來源、發現的衝突或待確認事項）。

### Workflow C：隨時提問與知識沉澱（Interactive Query）
1. 使用者在閱讀資料過程中隨時提問時，**優先且嚴格依據 `wiki/`（必要時回查 `raw/`）回答**，每個關鍵論述皆附上對應 Wiki 頁面與來源出處。
2. 若問題超出目前 Wiki 覆蓋範圍，明確告知使用者目前知識庫尚未收錄，並詢問是否搜尋權威來源補充入庫。
3. 若該問答對釐清概念極具價值，整理成條目存入 `wiki/myths/`（或更新對應頁面），並同步更新 `wiki/index.md` 與 `wiki/log.md`。

### Workflow D：健康檢查與來源驗收（Lint & Verification）
1. 執行 `python3 scripts/lint_wiki.py`，檢查：
   - 斷裂連結（Broken markdown links）
   - 孤兒頁面（無其他頁面連入，或未收錄於 `wiki/index.md`）
   - 缺少 `raw/` 引用的頁面或未登錄於 `wiki/sources.md` 的來源
   - 尚有未 Ingest 的 `raw/` 檔案
   - Frontmatter 欄位缺失或分類不符
2. 執行人工／AI 語意審查：
   - 術語、符號與公式（如 Duration 公式）跨頁是否完全一致。
   - 「來源事實」與「教學類比／範例」是否清楚區隔。
   - **來源真實性覆核**：確認所有引用資料皆能在已核實的來源網站或原始檔案中查得，無誤植或腦補。
3. 紀錄 Lint 結果至 `wiki/log.md`。

### Workflow E：產出教學 HTML 簡報（Presentation Build）
- **啟動門檻**：7 大核心主題皆已在 `wiki/index.md` 完成勾選、`scripts/lint_wiki.py` 零錯誤、且所有核心出處均完成來源網站核實，經使用者確認後始可製作。
- **產出規格**：
  - 檔案位置：`outputs/why-bond-prices-rise-on-rate-cuts.html`
  - 形式：單一可離線開啟的獨立 HTML 檔（內嵌 CSS/JS，支援鍵盤方向鍵與按鈕翻頁，約 10–15 頁）。
  - 內容原則：**以 `wiki/` 為唯一知識來源**，每一頁投影片須明確標註對應的 `wiki/` 頁面溯源出處（例如頁尾附上 `來源：wiki/mechanisms/bond-price-yield-inverse.md`）。
  - 視覺風格：簡單明瞭、排版清爽、字體大小適中，圖表與示意以簡潔清晰的 SVG／表格呈現，避免過度花俏或複雜的裝飾性 AI 圖形。
