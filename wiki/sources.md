# 已驗證原始資料登錄表（Verified Sources Registry）

> 本表追蹤所有位於 `raw/` 的原始資料及其查證狀態與權威層級。
> 任何事實陳述進入 `wiki/` 前，對應來源必須先完成可信度與網址查核並登錄於此表。

## 權威層級定義

- **Tier 1**：央行與金融監管／官方機構（如 Fed、台灣央行、SEC Investor.gov、FINRA、台灣證交所／櫃買中心）
- **Tier 2**：學術教材與國際專業協會（如 CFA Institute、大學教科書）
- **Tier 3**：具公信力之金融教育或機構研究報告（如 Investopedia 審訂條目、大型投信／銀行教育專區）
- **Tier 4**：使用者提供之個人筆記或整理資料（須配合 Tier 1–3 交叉核實核心數據與公式）

## 來源清單

| 檔案路徑 | 來源標題與機構 | 權威層級 | 原始網址 / 來源說明 | 查證日期 | Ingest 狀態 | 備註 |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `raw/sec-bonds-faqs.md` | Bonds - FAQs (SEC Investor.gov) | Tier 1 | https://www.investor.gov/introduction-investing/investing-basics/investment-products/bonds-or-fixed-income-products/bonds | 2026-11-30 | ingested | 債券基本概念與主要風險 |
| `raw/sec-interest-rate-risk-bulletin.md` | Investor Bulletin: Fixed Income Investments — When Interest Rates Go Up, Prices of Fixed-Rate Bonds Fall (SEC Investor.gov) | Tier 1 | https://www.investor.gov/introduction-investing/general-resources/news-alerts/alerts-bulletins/investor-bulletins-86 | 2026-11-30 | ingested | 利率與債價反向關係及試算表 |
| `raw/finra-bond-yield-and-return.md` | Understanding Bond Yield and Return (FINRA) | Tier 1 | https://www.finra.org/investors/insights/bond-yield-return | 2026-11-30 | ingested | 票面利率、當期殖利率、YTM、殖利率曲線 |
| `raw/finra-duration-rate-changes.md` | Brush Up on Bonds: Interest Rate Changes and Duration (FINRA) | Tier 1 | https://www.finra.org/investors/insights/bonds-interest-rate-changes-duration | 2026-11-30 | ingested | 存續期間與利率敏感度規則 |
| `raw/finra-duration-investor-alert.md` | Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio (FINRA) | Tier 1 | https://syndication.finra.org/content/duration-what-interest-rate-hike-could-do-your-bond-portfolio | 2026-11-30 | ingested | Macaulay / Modified / Effective Duration 與凸性 |
| `raw/fed-monetary-policy-how-it-works.md` | Monetary Policy: What Are Its Goals? How Does It Work? (Federal Reserve Board) | Tier 1 | https://www.federalreserve.gov/monetarypolicy/monetary-policy-what-are-its-goals-how-does-it-work.htm | 2026-11-30 | ingested | FOMC 聯邦資金利率傳導與長短期利率差異 |
| `raw/fed-far-forward-treasury-rates-2026.md` | Why have far-forward nominal Treasury rates increased so much in the past few years? (Federal Reserve Board FEDS Notes) | Tier 1 | https://www.federalreserve.gov/econres/notes/feds-notes/why-have-far-forward-nominal-treasury-rates-increased-so-much-in-the-past-few-years-20260212.html | 2026-11-30 | ingested | 降息期間 10 年期公債殖利率未降反撐之原因分析 |
| `raw/tpex-gov-bonds-intro.md` | 中央登錄公債及地方政府債券簡介 (證券櫃檯買賣中心 TPEx) | Tier 1 | https://www.tpex.org.tw/zh-tw/bond/service/introduction/gov-bond.html | 2026-11-30 | ingested | 台灣公債發行與等殖成交機制 |
| `raw/tpex-corporate-bonds-intro.md` | 公司債及金融債簡介 (證券櫃檯買賣中心 TPEx) | Tier 1 | https://www.tpex.org.tw/zh-tw/bond/service/introduction/co-bond.html | 2026-11-30 | ingested | 台灣公司債、金融債與付息／利率條件 |
| `raw/cbc-open-market-operations.md` | 公開市場操作說明 (中華民國中央銀行 CBC) | Tier 1 | https://www.cbc.gov.tw/tw/cp-1006-39762-906DF-1.html | 2026-11-30 | ingested | 台灣重貼現率、存單利率與公開市場操作傳導 |
