# 簡報生成 Graph Workflow 執行與檢查紀錄（Execution Report）

- **簡報主題**：為什麼降息時，債券價格可能上漲？
- **最終產出**：`outputs/why-bond-prices-rise-on-rate-cuts.html`
- **目前所在節點**：**Node 10：Delivery（完成全部審查、實測與交付）**
- **最新更新時間**：2026-11-30

---

## 一、全流程節點執行總覽（Node 1 – Node 10）

| 節點 | 名稱 | 狀態 | 修正輪數 | 關鍵產出 / 紀錄 |
| :--- | :--- | :--- | :--- | :--- |
| Pre-flight | Wiki 健康檢查 | ✅ 通過 | 0 | `scripts/lint_wiki.py --strict`（0 錯誤、0 警告） |
| Node 1 | Wiki Retrieval | ✅ 完成 | 0 | `outputs/bond-slides/sources.md`（14 頁 Wiki、10 篇 Tier 1 Raw） |
| Node 2 | Coverage Check | ✅ 通過 | 0 | 6 大核心教學面向 100% 覆蓋 |
| Node 3 | Evidence Cards | ✅ 通過 | 0 | `outputs/bond-slides/cards/card-01` ～ `card-07`（7 張） |
| Node 4 | Outline | ✅ 通過 | 0 | `outputs/bond-slides/outline.md`（12 頁） |
| Node 5 | Human Approval | ✅ 已核准 | - | 使用者核准 12 頁大綱並補充進階深度、深藍米白金風格與互動圖表需求 |
| Node 6 | Slide Drafting | ✅ 通過 | 1 | `outputs/bond-slides/drafts/slide-01.md` ～ `slide-12.md` |
| Node 7 | Fidelity Check | ✅ 通過（APPROVED） | 1 | 獨立審查子代理 `995c8338-d3c5-45b7-ae40-44d464a92d33`（Round 1 退回 8 頁 → Round 2 全數通過） |
| Node 8 | HTML Rendering | ✅ 完成 | 1 | `outputs/why-bond-prices-rise-on-rate-cuts.html`（Round 1 修正 Slide 02 SVG 標籤座標） |
| Node 9 | Render Check | ✅ 通過 | 0 | `lint_slides.py --stage all --strict` ＋ 公式驗算 ＋ 瀏覽器子代理 `0350ab91-3e29-427b-9c6a-2a6902e19b87` 實測 |
| Node 10 | Delivery | ✅ 完成 | - | 本報告與 Git Commit |

---

## 二、Node 7：獨立忠實度審查（Fidelity Check）真實紀錄

- **審查方式**：透過獨立 `research` 子代理（conversation ID: `995c8338-d3c5-45b7-ae40-44d464a92d33`）於隔離唯讀上下文執行，僅傳入 `outputs/bond-slides/drafts/*.md` 與 `cards/*.md`、`wiki/`、`raw/`。
- **Round 1 結果（REJECTED）**：通過 Slide 03、04、05、09；退回 **8 頁**局部問題至 Node 6 修正：
  1. `slide-01.md`：補齊「條款限制」對應之 `raw/finra-duration-investor-alert.md`、`raw/sec-bonds-faqs.md`、`raw/tpex-corporate-bonds-intro.md` 引用。
  2. `slide-02.md`：移除來源未明載之「系統性與非系統性風險」分類，改回「五大主要風險」。
  3. `slide-06.md`：修正 Modified Duration 定義精確度（「直接衡量債券價格對殖利率變動的百分比敏感度」）與 Macaulay Duration 描述。
  4. `slide-07.md`：移除未載於 FINRA 原文之「持續換券維持天期」推論、為「沒有單一到期日」與「到期年限通常大於存續期間」補標 `[教學設計範例]`，並補註 `raw/sec-bonds-faqs.md` 於流動性風險。
  5. `slide-08.md`：移除 `raw/` 與 `wiki/` 未提及之「隔夜逆回購利率」，並調整長天期殖利率用詞與聯準會原文一致。
  6. `slide-10.md`：將誤寫的 `Worst-case Yield（YTW）` 修正為 `最差殖利率（Yield to Worst, YTW）`，並改引 `raw/finra-bond-yield-and-return.md` 與 `wiki/concepts/yield-to-maturity.md`。
  7. `slide-11.md`：修正「央行僅直接調控隔夜短率」過度簡化說法，補上 `raw/fed-monetary-policy-how-it-works.md` 與 `raw/sec-bonds-faqs.md` 引用。
  8. `slide-12.md`：補齊五大 Tier 1 機構各自對應之 `raw/` 行內來源標註。
- **Round 2 複審結果（APPROVED）**：修正後先通過 `lint_slides.py --stage drafts --strict`，獨立審查子代理複審 9 份更新頁面全數標為 `PASS`，整體判定 **APPROVED**。

---

## 三、Node 9：程式檢查、公式驗算與瀏覽器實測紀錄

### 1. 腳本結構與溯源檢查（最新執行結果）
執行 `python3 scripts/lint_slides.py --stage all --strict`：
```text
=== Slide Workflow Lint Report (stage=all) ===
證據卡數 (Cards): 7
大綱頁數 (Outline Slides): 12
逐頁稿數 (Draft Slides): 12
HTML 頁數 (Rendered Slides): 12
錯誤 (Errors): 0
警告 (Warnings): 0

檢查通過：目前階段產出結構與來源溯源皆符合規範。
```

執行 `python3 scripts/lint_wiki.py --strict`：
```text
=== Bond-wiki Lint Report ===
Raw 原始檔案數: 10
Wiki 知識頁面數: 14
錯誤 (Errors): 0
警告 (Warnings): 0

檢查通過：目前結構、連結與來源紀錄皆正常。
```

### 2. 金融公式驗證（Python 獨立驗算）
- 半年度折現定價公式於 SEC 10 年期 3% 公債（剩餘 9 年）驗證：
  - $y = 2\%$：$\$1,081.99 \approx \$1,082$（與 SEC Bulletin 一致）
  - $y = 3\%$：$\$1,000.00$
  - $y = 4\%$：$\$925.04 \approx \$925$（與 SEC Bulletin 一致）
- 2Y / 5Y / 10Y / 30Y（$c = 3\%$）理論價格與修正存續期間驗算通過（單調遞減且凸性正確）。

### 3. 真實瀏覽器檢查（Browser Subagent `0350ab91-3e29-427b-9c6a-2a6902e19b87`，1280×720 視窗）
- **訪問來源**：`http://127.0.0.1:8765/why-bond-prices-rise-on-rate-cuts.html`（HTTP 200 OK；無外部資源請求）。
- **Console 狀態**：初始載入、12 頁切換與互動操作全程 **0 Console Errors / 0 Page Errors**。
- **翻頁與進度條／頁尾**：按鈕（「上一頁」/「下一頁」）與鍵盤（`ArrowRight` / `ArrowLeft`）均可正常切換 `01 / 12` ～ `12 / 12`，頂部金色進度條等比例變化，每頁皆顯示 `來源：wiki/...` 頁尾。
- **溢出檢查**：12 頁於 `1280x720` 下皆無垂直或水平溢出（`.stage` 邊界 `y=44..668.5`、`x=0..1280`，`.slide-body` 最低子元素 `maxDeepBottom` 介於 `483.8` 至 `590.1`，均未觸及 `.slide-footer`）。
- **Slide 05 互動模型實測數值**：
  - 預設 `c=3.00%, y=2.00%`：2Y `$1019.51`（`+1.95%` / ModDur `1.94`）、5Y `$1047.36`（`+4.74%` / `4.64`）、10Y `$1090.23`（`+9.02%` / `8.69`）、30Y `$1224.78`（`+22.48%` / `20.85`）。
  - 點擊「升息情境 (`c=3%, y=4%`)」：2Y `$980.96`（`-1.90%`）、5Y `$955.09`（`-4.49%`）、10Y `$918.24`（`-8.18%`）、30Y `$826.20`（`-17.38%`），`#pyChart` 標記線同步移至 `y=4.00%`。
  - 調整滑桿至 `c=5.00%, y=2.50%`：2Y `$1048.48`（`+4.85%`）、5Y `$1116.82`（`+11.68%`）、10Y `$1219.99`（`+22.00%`）、30Y `$1525.43`（`+52.54%`），SVG 縱軸自動重縮放為 `$400–$2400` 並重繪 4 條曲線與即時圓點。
- **局部視覺修正（Node 8 Round 1）**：第 1 次瀏覽器目視檢查發現 Slide 02 現金流 SVG 中「末期票息 \$30」與 Y4 柱狀略微重疊；調整柱體間距並將文字右移至 Y5 柱體右側（`x=433, text-anchor="start"`）後複驗，距離 Y4 達 `95.14px`、無任何重疊或裁切。
