---
slide: 12
title: 分析架構總結與知識溯源（Takeaways & Source Map）
cards:
  - cards/card-02-coupon-vs-yield.md
  - cards/card-04-duration-and-risk.md
  - cards/card-07-why-rate-cuts-exceptions.md
wiki_sources:
  - wiki/concepts/duration.md
  - wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md
raw_sources:
  - raw/sec-bonds-faqs.md
  - raw/sec-interest-rate-risk-bulletin.md
  - raw/finra-bond-yield-and-return.md
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
  - raw/fed-monetary-policy-how-it-works.md
  - raw/fed-far-forward-treasury-rates-2026.md
  - raw/tpex-gov-bonds-intro.md
  - raw/tpex-corporate-bonds-intro.md
  - raw/cbc-open-market-operations.md
---

# 分析架構總結與知識溯源（Takeaways & Source Map）

- **降息與債價判斷三步驟**：
  1. **確認商品結構**：固定利率且無 Call 條款才具備完整降息漲價空間 `[source: raw/sec-bonds-faqs.md]` `[source: raw/finra-duration-investor-alert.md]`。
  2. **追蹤對應天期殖利率**：政策降息不等於長端殖利率必降，須觀察未來政策路徑預期 `[source: raw/fed-monetary-policy-how-it-works.md]` 與實質風險溢酬 `[source: raw/fed-far-forward-treasury-rates-2026.md]`。
  3. **量化價格彈性**：以修正存續期間估算一階變動（$\Delta P/P \approx -D_{\text{mod}}\times \Delta y$），並留意正／負凸性修正 `[source: raw/finra-duration-investor-alert.md]`。
- **五大官方權威資料來源（Tier 1）**：SEC Investor.gov `[source: raw/sec-interest-rate-risk-bulletin.md]`、FINRA `[source: raw/finra-bond-yield-and-return.md]`、Federal Reserve Board `[source: raw/fed-monetary-policy-how-it-works.md]`、中華民國中央銀行（CBC）`[source: raw/cbc-open-market-operations.md]`、證券櫃檯買賣中心（TPEx）`[source: raw/tpex-gov-bonds-intro.md]`。

來源：wiki/concepts/duration.md、wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md
