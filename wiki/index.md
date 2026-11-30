# 債券與利率知識庫總目錄（Wiki Index）

> 本頁為知識庫之內容導覽與頁面索引。每次批次 Ingest 或新增問答頁面後，必須同步更新本索引。
> 知識庫唯一原始資料區位於 `raw/`，已驗證來源清單請見 [`sources.md`](./sources.md)，異動紀錄請見 [`log.md`](./log.md)。

## 主題覆蓋進度（7 大核心主題）

- [x] 債券基本概念（Bond Basics）
- [x] 票面利率（Coupon Rate）
- [x] 殖利率（Yield / Yield to Maturity, YTM）
- [x] 債券價格（Bond Pricing）
- [x] 存續期間（Duration）
- [x] 利率風險（Interest Rate Risk）
- [x] 央行升降息政策（Central Bank Monetary Policy）

---

## 頁面分類索引

### 1. 核心概念頁（`concepts/`）

- [債券基本概念（Bond Basics）](concepts/bond-basics.md) — 債務借據本質、面額與到期現金流、債券種類與五大風險
- [票面利率（Coupon Rate）](concepts/coupon-rate.md) — 固定票息計算基準與低票息高利率風險機制
- [殖利率與到期殖利率（Yield & YTM）](concepts/yield-to-maturity.md) — 當期殖利率、YTM、YTC、YTW、實質報酬率與殖利率曲線
- [存續期間（Duration）](concepts/duration.md) — 利率敏感度估算公式、Macaulay／Modified／Effective 三口徑與凸性
- [利率風險（Interest Rate Risk）](concepts/interest-rate-risk.md) — 單一債券持有至到期 vs 提前賣出與債券基金差異
- [台灣債券市場基本介紹](concepts/taiwan-bond-market-basics.md) — 櫃買中心公債、地方債、公司債、金融債與交易機制

### 2. 運作機制與公式頁（`mechanisms/`）

- [債券價格與市場利率的反向關係](mechanisms/bond-price-yield-inverse.md) — 翹翹板效應、次級市場競爭定價邏輯與政府公債不保市價說明
- [央行升降息與債券市場的傳導機制](mechanisms/central-bank-monetary-policy.md) — 美國聯準會（FFR／IORB／QE）與台灣央行（重貼現率／公開市場操作）傳導
- [為什麼降息時，債券價格不一定全部上漲？](mechanisms/why-rate-cuts-may-not-lift-all-bonds.md) — 短端 vs 長端預期、遠期實質風險溢酬、浮動利率與贖回／負凸性限制

### 3. 易混淆概念比較頁（`comparisons/`）

- [票面利率 vs 當期殖利率 vs 到期殖利率](comparisons/coupon-rate-vs-yield.md) — 三者定義、隨市價變動差異與平價／折價／溢價比較
- [到期年限 vs 存續期間](comparisons/maturity-vs-duration.md) — 合約到期日與利率敏感度指標差異對照

### 4. 數字試算案例頁（`examples/`）

- [SEC 利率變動 1% 的債價試算範例](examples/sec-rate-change-pricing-example.md) — 10 年期 3% 票面利率公債在利率降至 2%（\$1,082）與升至 4%（\$925）之對照試算
- [存續期間與價格敏感度試算案例](examples/duration-price-sensitivity-examples.md) — FINRA 2 年 vs 10 年基金案例與 Fitch 利率上升 2% 公司債實例

### 5. 常見迷思與問答（`myths/`）

- [常見債券與利率迷思問答](myths/common-bond-myths.md) — 四大常見新手誤解澄清（降息必漲迷思、公債不虧錢迷思、低存續期間無風險迷思、票面利率等於報酬迷思）
