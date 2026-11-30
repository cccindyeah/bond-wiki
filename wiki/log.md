# 知識庫異動日誌（Wiki Log）

> 本檔案為**只增不減（Append-only）**的編年異動紀錄，記錄每次批次 Ingest、Query 問答沉澱、衝突裁決、Lint 檢查與簡報產出。

## [2026-11-30] init | 初始化「債券與利率」LLM Wiki 專案結構

- 建立 `AGENTS.md` 操作憲章與工作流程規範
- 建立 `raw/`、`wiki/`（含 `concepts/`、`mechanisms/`、`comparisons/`、`examples/`、`myths/`）、`scripts/`、`outputs/`
- 建立 `wiki/index.md`、`wiki/sources.md`、`wiki/log.md`
- 建立本地檢查腳本 `scripts/lint_wiki.py`

## [2026-11-30] ingest | Stage 1：完成前兩篇 SEC Investor.gov 資料 Ingest

- **涵蓋來源**：`raw/sec-bonds-faqs.md`、`raw/sec-interest-rate-risk-bulletin.md`
- **新增頁面**：
  - `wiki/concepts/bond-basics.md`
  - `wiki/concepts/coupon-rate.md`
  - `wiki/mechanisms/bond-price-yield-inverse.md`
  - `wiki/examples/sec-rate-change-pricing-example.md`
- **更新索引**：`wiki/index.md`（標記債券基本概念、票面利率、債券價格為已覆蓋）、`wiki/sources.md`（將上述 2 份來源標記為 `ingested`）

## [2026-11-30] ingest | Stage 2：完成其餘 8 篇權威資料批次 Ingest 與交叉整合

- **涵蓋來源**：`raw/finra-bond-yield-and-return.md`、`raw/finra-duration-rate-changes.md`、`raw/finra-duration-investor-alert.md`、`raw/fed-monetary-policy-how-it-works.md`、`raw/fed-far-forward-treasury-rates-2026.md`、`raw/tpex-gov-bonds-intro.md`、`raw/tpex-corporate-bonds-intro.md`、`raw/cbc-open-market-operations.md`
- **新增頁面**：
  - `wiki/concepts/yield-to-maturity.md`
  - `wiki/concepts/duration.md`
  - `wiki/concepts/interest-rate-risk.md`
  - `wiki/concepts/taiwan-bond-market-basics.md`
  - `wiki/mechanisms/central-bank-monetary-policy.md`
  - `wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md`
  - `wiki/comparisons/coupon-rate-vs-yield.md`
  - `wiki/comparisons/maturity-vs-duration.md`
  - `wiki/examples/duration-price-sensitivity-examples.md`
  - `wiki/myths/common-bond-myths.md`
- **更新既有頁面交叉連結**：`wiki/concepts/bond-basics.md`、`wiki/concepts/coupon-rate.md`、`wiki/mechanisms/bond-price-yield-inverse.md`
- **口徑與觀點並列記錄**：
  - `wiki/concepts/duration.md` 並列說明 Macaulay Duration、Modified Duration 與 Effective Duration 三種常見口徑。
  - `wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md` 並列呈現基礎債價與殖利率反向定價法則與聯準會實證（降息期間長端實質風險溢酬推升長債殖利率）。
  - `wiki/comparisons/coupon-rate-vs-yield.md` 說明 YTM 事前估算假設與實際總報酬率（Total Return）差異。
- **更新索引**：完成 `wiki/index.md` 7 大核心主題全部勾選；將 `wiki/sources.md` 全部 10 份來源標記為 `ingested`。

## [2026-11-30] lint | 執行全庫嚴格檢查與來源核實（Stage 2）

- 執行指令：`python3 scripts/lint_wiki.py --strict`
- 檢查結果：`Raw 原始檔案數: 10`、`Wiki 知識頁面數: 14`、`錯誤 (Errors): 0`、`警告 (Warnings): 0`
- 語意與來源覆核：全部 10 篇 `raw/` 來源皆已實地開啟讀取並核實網址與數據，跨頁術語（台灣繁體金融用語）與公式一致，事實陳述與 `[教學設計範例]` 區隔清楚。

## [2026-11-30] output | 完成教學 HTML 簡報《為什麼降息時，債券價格可能上漲？》

- **執行流程**：依 `workflow.md` 完成 Node 6（12 頁逐頁稿）→ Node 7（獨立子代理兩輪忠實度審查 `APPROVED`）→ Node 8（單一離線研究報告風格 HTML 渲染，含 Slide 05 互動式 Price–Yield Curves 模型）→ Node 9（`lint_slides.py --stage all --strict` 零錯誤、公式驗算、瀏覽器 1280×720 無溢出及互動實測）→ Node 10（交付）。
- **產出位置**：`outputs/why-bond-prices-rise-on-rate-cuts.html`、`outputs/bond-slides/drafts/slide-01.md` ～ `slide-12.md`、`outputs/bond-slides/report.md`。
