---
slide: 6
title: 存續期間（Duration）：量化利率敏感度與三種口徑
cards:
  - cards/card-04-duration-and-risk.md
wiki_sources:
  - wiki/concepts/duration.md
  - wiki/examples/duration-price-sensitivity-examples.md
raw_sources:
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
---

# 存續期間（Duration）：量化利率敏感度與三種口徑

- **一階線性近似公式**：殖利率每變動 $\Delta y$，債價百分比變動約為 $-\text{Duration} \times \Delta y$ `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。
- **三種實務口徑** `[source: raw/finra-duration-investor-alert.md]`：
  - **Macaulay Duration**：計算債券的基礎存續期間（現金流加權平均收回時間）。
  - **Modified Duration**：修改自麥考利存續期間，直接衡量債券價格對殖利率變動的百分比敏感度。
  - **Effective Duration**：適用於含提前贖回權或房貸轉貸等現金流隨利率變動之債券。
- **FINRA / Fitch 官方敏感度實證**：
  - 債券基金：Duration 10 年在利率 $\pm 1\%$ 時淨值變動約 **$\mp 10\%$**；Duration 2 年則約 **$\mp 2\%$** `[source: raw/finra-duration-investor-alert.md]`。
  - 投資級公司債（Fitch 報告，利率 +2%）：10 年期（3.5% 票息、Duration 8.4）跌約 **15%**；30 年期（4.5% 票息、Duration 14.5）跌約 **26%** `[source: raw/finra-duration-investor-alert.md]`。

來源：wiki/concepts/duration.md、wiki/examples/duration-price-sensitivity-examples.md
