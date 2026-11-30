# 教學 HTML 簡報生成 Graph Workflow 設計規範

本文件定義從 `wiki/`（唯一知識來源，Single Source of Truth）產出《為什麼降息時，債券價格可能上漲？》教學 HTML 簡報之**可重複執行 Graph Workflow**，涵蓋 10 個節點、輸入輸出契約、檢查標準、局部退回機制與停止條件。

---

## 一、Graph 流程圖（Mermaid）

```mermaid
flowchart TD
    N1["1. Wiki Retrieval\n檢索相關 Wiki 頁面"] --> N2["2. Coverage Check\n覆蓋率與來源完整性檢查"]
    N2 -->|資料充足| N3["3. Evidence Cards\n編製證據卡"]
    N2 -->|"資料不足 (<=3 輪)"| N1
    N2 -->|"Wiki 本身缺漏 / 超出 3 輪"| STOP1["STOP: 通知使用者補充 Wiki"]

    N3 -->|證據卡檢查通過| N4["4. Outline\n規劃 10-12 頁教學大綱"]
    N3 -->|"證據卡錯誤 (<=3 輪)"| N3
    N3 -->|超出 3 輪| STOP2["STOP: 記錄錯誤並中止"]

    N4 -->|大綱檢查通過| N5["5. Human Approval\n人工確認大綱"]
    N4 -->|"大綱缺漏 (<=3 輪)"| N4
    N4 -->|超出 3 輪| STOP2

    N5 -->|確認通過| N6["6. Slide Drafting\n依大綱與證據卡撰寫逐頁稿"]
    N5 -->|要求調整大綱| N4

    N6 --> N7["7. Fidelity Check\n獨立上下文忠實度與引用審查"]
    N7 -->|審查通過| N8["8. HTML Rendering\n產出單一離線 HTML 簡報"]
    N7 -->|"內容錯誤或缺引用 (<=3 輪, 僅修問題頁)"| N6
    N7 -->|超出 3 輪| STOP2

    N8 --> N9["9. Render Check\n腳本與瀏覽器顯示驗收"]
    N9 -->|全部通過| N10["10. Delivery\n輸出簡報與完整執行報告"]
    N9 -->|"版面或程式錯誤 (<=3 輪)"| N8
    N9 -->|"單頁文字過長溢出 (<=3 輪)"| N6
    N9 -->|超出 3 輪| STOP2
```

---

## 二、全域原則與限制

1. **單一知識來源**：所有知識定義、公式、歷史與官方案例皆必須來自 `wiki/`（並可溯源至 `raw/`）；嚴禁在生成簡報階段自行引入外部未入庫事實。
2. **事實與類比分離**：生活化教學類比與簡化數字舉例須明確標示 `[教學設計範例]`，不得冒充來源實證。
3. **局部修正與迴圈上限**：每個修正迴圈最多執行 **3 輪**；超過 3 輪仍未通過則**立即停止**並將失敗原因、真實錯誤訊息記錄於 `outputs/bond-slides/report.md`。
4. **獨立忠實度審查（Fidelity Check）**：Node 7 必須由**獨立於生成者（Node 6）的新開對話或子代理**執行，僅傳入「待審查逐頁稿＋對應證據卡與 `wiki/`/`raw/` 來源」，避免生成者自審盲點。
5. **真實腳本驗證**：所有結構、引用、字數與渲染檢驗皆須實際執行 `scripts/lint_slides.py`（及瀏覽器檢查工具）並紀錄真實輸出，嚴禁口頭宣稱通過。

---

## 三、各節點詳細規格（Inputs / Outputs / Checks / Rollback）

| 節點 | 名稱 | 輸入（Inputs） | 輸出（Outputs） | 檢查標準（Pass Criteria） | 退回與停止條件 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Wiki Retrieval** | `wiki/index.md`、`wiki/sources.md`、`wiki/{concepts,mechanisms,comparisons,examples,myths}/*.md` | `outputs/bond-slides/sources.md` | 列齊與主題相關的 Wiki 頁面與對應 `raw/` 來源；無斷裂引用 | 若有遺漏可由 Node 2 退回重檢（上限 3 輪） |
| **2** | **Coverage Check** | `outputs/bond-slides/sources.md`、目標主題清單（6 大教學面向） | 覆蓋率判定紀錄（寫入 `report.md`） | 6 大教學面向皆有對應 `verified` Wiki 頁面與可核實數據 | 缺漏可先退回 Node 1 補檢；若確認 `wiki/` 本身缺乏必要資料或逾 3 輪，**立即停止並通知使用者** |
| **3** | **Evidence Cards** | 檢索到的 `wiki/` 頁面與對應 `raw/` 檔案 | `outputs/bond-slides/cards/*.md` | 每張卡含核心結論、公式/數字、`[source: raw/...]`、`wiki/` 路徑與 `[教學設計範例]` 區隔 | `lint_slides.py` 或人工發現引錯來源／公式不符 → 僅退回對應證據卡修正（上限 3 輪） |
| **4** | **Outline** | `outputs/bond-slides/cards/*.md`、讀者設定（大學生初學者，10–12 頁） | `outputs/bond-slides/outline.md` | 10–12 頁結構完整、教學順序由淺入深、每頁皆綁定證據卡與 Wiki 頁面 | 若涵蓋不足或順序斷層 → 退回 Node 4 修正（上限 3 輪） |
| **5** | **Human Approval** | `outputs/bond-slides/outline.md`、`outputs/bond-slides/report.md` | 使用者核准決議 | 使用者明確回覆同意大綱 | 若使用者要求調整大綱 → 退回 Node 4 修改並重新送審；**未核准前嚴禁進入 Node 6** |
| **6** | **Slide Drafting** | 已核准之 `outline.md`、`cards/*.md` | `outputs/bond-slides/drafts/slide-01.md` ～ `slide-NN.md` | 頁數 10–12 頁、每頁附 `來源：wiki/...`、字數與要點符合單頁投影篇幅、無台灣術語不一致 | 若被 Node 7 或 Node 9 退回 → **僅局部修正有問題的逐頁稿**（各自上限 3 輪） |
| **7** | **Fidelity Check** | 僅提供 `drafts/*.md` 與對應 `cards/*.md`、`wiki/`、`raw/`（**獨立對話／代理**） | 忠實度審查結果（寫入 `report.md`） | 事實、數字、公式、口徑皆與 `wiki/` 及 `raw/` 一致；無幻覺推論或漏標來源 | 發現錯誤或缺引用 → 標記問題頁並退回 Node 6 局部修正（上限 3 輪，逾限停止） |
| **8** | **HTML Rendering** | 通過 Node 7 的 `drafts/*.md` | `outputs/why-bond-prices-rise-on-rate-cuts.html` | 單一可離線開啟 HTML、簡潔清晰視覺風格（無複雜 AI 裝飾圖）、支援按鈕與鍵盤翻頁、每頁含 `wiki/` 溯源頁尾 | 被 Node 9 檢出程式／排版錯誤 → 退回 Node 8 修復（上限 3 輪） |
| **9** | **Render Check** | `outputs/why-bond-prices-rise-on-rate-cuts.html`、`scripts/lint_slides.py` | 腳本輸出與實際瀏覽器檢查紀錄（寫入 `report.md`） | `lint_slides.py --stage all` 零錯誤；頁數 10–12 頁、無溢出（Overflow）、按鈕／鍵盤切頁正常、無 Console Error | 程式／CSS 版面問題退回 Node 8；單頁文字過長溢出退回 Node 6 精簡（各上限 3 輪，逾限停止） |
| **10** | **Delivery** | 通過全部檢查的 HTML 簡報與 `report.md` | 最終交付物與摘要報告 | 產出完整報告、列出來源與檢查真實結果、完成 Git Commit | 若任何檢查未通過不得交付 |
