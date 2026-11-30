# 簡報知識來源清單（Slide Sources）

本文件記錄 Node 1（Wiki Retrieval）針對主題《為什麼降息時，債券價格可能上漲？》檢索出的所有 `wiki/` 頁面與其對應之 `raw/` 原始來源，作為本次簡報的**唯一授權知識範圍**。

## 1. 對應 Wiki 頁面清單（14 頁）

| 類別 | Wiki 頁面 | 核心貢獻主題 | 狀態 |
| :--- | :--- | :--- | :--- |
| `concepts` | `wiki/concepts/bond-basics.md` | 債券 IOU 本質、面額與配息現金流、主要債券類型與五大風險 | verified |
| `concepts` | `wiki/concepts/coupon-rate.md` | 票面利率定義、與面額綁定特性、低票息高利率風險 | verified |
| `concepts` | `wiki/concepts/yield-to-maturity.md` | 殖利率、當期殖利率、YTM、YTC/YTW、實質報酬與殖利率曲線 | verified |
| `concepts` | `wiki/concepts/duration.md` | 存續期間估算公式、三種口徑並列（Macaulay/Modified/Effective）與凸性 | verified |
| `concepts` | `wiki/concepts/interest-rate-risk.md` | 利率風險、持有至到期 vs 提前賣出、債券基金與政府擔保界線 | verified |
| `concepts` | `wiki/concepts/taiwan-bond-market-basics.md` | 台灣公債／公司債／金融債與固定／浮動利率設計 | verified |
| `mechanisms` | `wiki/mechanisms/bond-price-yield-inverse.md` | 翹翹板效應、次級市場競爭定價邏輯 | verified |
| `mechanisms` | `wiki/mechanisms/central-bank-monetary-policy.md` | Fed（FFR/IORB/QE）與台灣央行（重貼現率/公開市場操作）傳導 | verified |
| `mechanisms` | `wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md` | 降息不一定推升所有債價之四大機制（遠期風險溢酬、預期、浮動利率、贖回/負凸性） | verified |
| `comparisons` | `wiki/comparisons/coupon-rate-vs-yield.md` | 票面利率 vs 當期殖利率 vs YTM vs 總報酬率對照與 FINRA 範例 | verified |
| `comparisons` | `wiki/comparisons/maturity-vs-duration.md` | 到期年限 vs 存續期間定義與敏感度對照 | verified |
| `examples` | `wiki/examples/sec-rate-change-pricing-example.md` | SEC 10 年期 3% 公債利率變動 $\pm 1\%$ 價格試算（\$1,082 / \$925） | verified |
| `examples` | `wiki/examples/duration-price-sensitivity-examples.md` | FINRA 2 年 vs 10 年基金案例與 Fitch +2% 利率衝擊公司債案例 | verified |
| `myths` | `wiki/myths/common-bond-myths.md` | 新手四大常見誤區澄清 | verified |

## 2. 對應 Raw 原始來源（10 篇，全數 Tier 1）

- `raw/sec-bonds-faqs.md` — SEC Investor.gov *Bonds - FAQs*
- `raw/sec-interest-rate-risk-bulletin.md` — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
- `raw/finra-bond-yield-and-return.md` — FINRA *Understanding Bond Yield and Return*
- `raw/finra-duration-rate-changes.md` — FINRA *Brush Up on Bonds: Interest Rate Changes and Duration*
- `raw/finra-duration-investor-alert.md` — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
- `raw/fed-monetary-policy-how-it-works.md` — Federal Reserve Board *Monetary Policy: What Are Its Goals? How Does It Work?*
- `raw/fed-far-forward-treasury-rates-2026.md` — Federal Reserve Board FEDS Notes（2026）
- `raw/tpex-gov-bonds-intro.md` — 證券櫃檯買賣中心（TPEx）《中央登錄公債及地方政府債券簡介》
- `raw/tpex-corporate-bonds-intro.md` — 證券櫃檯買賣中心（TPEx）《公司債及金融債簡介》
- `raw/cbc-open-market-operations.md` — 中華民國中央銀行（CBC）《公開市場操作說明》
