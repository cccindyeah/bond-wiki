# Bond-wiki｜債券與利率 LLM Wiki 與教學簡報工作流

本專案參考 Andrej Karpathy 的 **LLM Wiki** 架構，建立一個以「債券與利率」為核心的結構化繁體中文知識庫，並以此 Wiki 作為**唯一知識來源（Single Source of Truth）**，透過可重複執行的 10 節點 Graph Workflow 產出 12 頁研究報告風格之離線互動 HTML 教學簡報《為什麼降息時，債券價格可能上漲？》。

---

## 1. Wiki 主題與知識範圍

- **目標讀者**：具備基礎金融、投資與總體經濟概念，希望深入複習固定收益機制的的大學生、金融實習生與新鮮人。
- **7 大核心主題**（全數完成並附台灣繁體中文與英文專業術語對照）：
  1. 債券基本概念與現金流（Bond Basics）
  2. 票面利率（Coupon Rate）
  3. 殖利率與到期殖利率（Yield / Yield to Maturity, YTM）
  4. 債券價格與殖利率反向關係（Bond Pricing）
  5. 存續期間（Macaulay / Modified / Effective Duration）與凸性（Convexity）
  6. 利率風險與持有方式差異（Interest Rate Risk）
  7. 央行升降息政策傳導（Fed & 台灣央行 CBC）及「降息未必推升所有債價」之實證與條款機制
- **權威資料來源（10 篇 Tier 1 官方資料）**：涵蓋 **SEC Investor.gov**、**FINRA**、**Federal Reserve Board**（含 2026 FEDS Notes）、**中華民國中央銀行（CBC）** 與 **證券櫃檯買賣中心（TPEx）**，完整登錄於 [`wiki/sources.md`](wiki/sources.md)。

---

## 2. 專案架構

本專案嚴守 **三層分離原則**（`raw/` 唯讀 → `wiki/` AI 編譯與交叉驗證 → `outputs/` 下游產出）：

```text
Bond-wiki/
├── README.md                          # 專案總覽與驗證紀錄
├── AGENTS.md                          # LLM Wiki 操作規範（來源層級、衝突處理、Schema 與 SOP）
├── workflow.md                        # 10 節點簡報生成 Graph Workflow 設計與 Mermaid 流程圖
├── .agents/workflows/
│   └── topic-slides.md                # 可執行 Agent 工作流程規格
├── raw/                               # 唯讀原始來源摘錄（10 篇 Tier 1 官方文獻 + README.md）
├── wiki/                              # AI 編譯之知識層（14 篇知識頁 + 索引與日誌）
│   ├── index.md                       # 總目錄與 7 大主題覆蓋進度
│   ├── sources.md                     # 已驗證來源與權威層級登錄表
│   ├── log.md                         # 只增不減之編年異動日誌
│   ├── concepts/                      # 6 篇核心概念頁
│   ├── mechanisms/                    # 3 篇運作機制頁
│   ├── comparisons/                   # 2 篇易混淆比較頁
│   ├── examples/                      # 2 篇官方數字試算頁
│   └── myths/                         # 1 篇常見迷思問答頁
├── scripts/
│   ├── lint_wiki.py                   # 知識庫連結、索引、Frontmatter、引用與術語檢查腳本
│   └── lint_slides.py                 # 簡報證據卡、大綱、逐頁稿與 HTML 離線檢查腳本
└── outputs/
    ├── why-bond-prices-rise-on-rate-cuts.html  # 最終 12 頁離線互動 HTML 簡報
    └── bond-slides/                   # Graph Workflow 中繼產物與審查紀錄
        ├── sources.md                 # 本次簡報授權來源清單
        ├── cards/                     # 7 張結構化證據卡
        ├── outline.md                 # 經核准之 12 頁簡報大綱
        ├── drafts/                    # 12 份審查通過之逐頁稿（slide-01.md ~ slide-12.md）
        └── report.md                  # 實際執行、獨立審查與瀏覽器測試報告
```

---

## 3. Graph Workflow 流程設計

簡報產出採用 10 節點可控管工作流程（完整 Mermaid 流程圖與退回上限規範見 [`workflow.md`](workflow.md)）：

1. **Wiki Retrieval** → 檢索 `wiki/` 相關頁面產出 `outputs/bond-slides/sources.md`
2. **Coverage Check** → 檢驗 6 大教學面向覆蓋率（缺口退回檢索或停止補齊 Wiki）
3. **Evidence Cards** → 整理 7 張結構化證據卡，區分 `[source: raw/...]` 與 `[教學設計範例]`
4. **Outline** → 規劃 12 頁教學順序與版面設計
5. **Human Approval** → 強制暫停點，經使用者核准大綱後方可繼續
6. **Slide Drafting** → 產出 `slide-01.md` ～ `slide-12.md`
7. **Fidelity Check** → **獨立於生成者之隔離上下文審查**（僅提供逐頁稿與來源進行核對，單一修正迴圈上限 3 輪）
8. **HTML Rendering** → 渲染單一可離線開啟的獨立 HTML 簡報
9. **Render Check** → 結合 `lint_slides.py --stage all --strict`、公式驗算與真實瀏覽器實測（版面溢出退回精簡，程式問題退回渲染）
10. **Delivery** → 彙整實測報告至 [`outputs/bond-slides/report.md`](outputs/bond-slides/report.md)

---

## 4. 簡報成果與使用方式

- **產出檔案**：[`outputs/why-bond-prices-rise-on-rate-cuts.html`](outputs/why-bond-prices-rise-on-rate-cuts.html)（單一獨立檔案，無任何外部 CDN 相依，可直接雙擊於瀏覽器離線開啟）。
- **視覺與操作**：
  - 採深藍（`#0F2342`）、米白（`#FAF8F3`）與低飽和金色（`#B69148`）研究報告排版，內嵌 SVG 現金流時間軸、SEC 翹翹板定價圖、FINRA/Fitch 敏感度比較圖與央行傳導鏈。
  - 支援頁首進度條、頁碼（`01 / 12`）、快速跳頁點、按鈕與鍵盤操作（`←` / `→` / `Home` / `End`），每頁頁尾均標註 `來源：wiki/...`。
- **互動式定價與 Price–Yield Curves（Slide 05）**：
  - 支援即時調整**票面利率（`0%–8%`）**與**市場殖利率（`0.5%–8%`）**，同步計算 **2、5、10、30 年期**債券之理論價格、溢折價比例（`%`）與修正存續期間（`年`），並動態重繪 4 條 Price–Yield 凸性曲線。
  - 明確標示半年度現金流折現公式、面額 `$1,000` 假設、`[教學試算模型]` 標籤及 SEC 官方基準對照。

---

## 5. 實際檢查與驗證紀錄

所有檢查皆以實際腳本與真實瀏覽器執行，詳細輸出見 [`outputs/bond-slides/report.md`](outputs/bond-slides/report.md)：

| 檢查項目 | 執行指令 / 工具 | 實際結果 |
| :--- | :--- | :--- |
| **Wiki 健康檢查** | `python3 scripts/lint_wiki.py --strict` | `Raw: 10`、`Wiki: 14`、**0 Errors / 0 Warnings** |
| **簡報全流程結構與溯源檢查** | `python3 scripts/lint_slides.py --stage all --strict` | `Cards: 7`、`Outline: 12`、`Drafts: 12`、`HTML: 12`、**0 Errors / 0 Warnings** |
| **獨立忠實度審查（Node 7）** | 隔離唯讀 `research` 子代理兩輪審查 | Round 1 退回 8 頁局部引用／精確度問題；修正後 Round 2 **全數 12 頁 APPROVED** |
| **金融公式驗算** | Python 半年度 DCF 與修正存續期間獨立驗算 | 符合 SEC 9 年期 3% 公債基準（$y=2\%$ 得 `$1,081.99`；$y=4\%$ 得 `$925.04`） |
| **真實瀏覽器檢查（Node 9）** | 1280×720 視窗載入測試與互動驗證 | 12 頁**無溢出**、**0 Console Errors**、按鈕／鍵盤切頁與 Slide 05 滑桿／SVG 重繪正常；另已修正並複驗 Slide 02 SVG 標籤間距 |
