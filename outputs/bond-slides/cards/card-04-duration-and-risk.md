---
card_id: card-04-duration-and-risk
title: 存續期間（Duration）公式、三口徑與敏感度案例
wiki_sources:
  - wiki/concepts/duration.md
  - wiki/comparisons/maturity-vs-duration.md
  - wiki/examples/duration-price-sensitivity-examples.md
raw_sources:
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
---

# Evidence Card 04：存續期間（Duration）公式、三口徑與敏感度案例

## 已驗證事實與定義
- 存續期間衡量債券或債券基金價格對市場利率變動的敏感度；雖常以「年」表示，但**不等同於到期年限（Maturity）** `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。
- **近似估算規則**：市場利率每變動 1 個百分點，債價反向變動約等於存續期間數值的百分比（$\frac{\Delta P}{P} \approx -\text{Duration} \times \Delta y$）`[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。
- **影響方向**：到期年限越長，存續期間越高；票面利率越高，存續期間越低；浮動利率債券存續期間通常短於同天期固定利率債券 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
- **FINRA 基金比較實例**：存續期間 10 年的基金遇利率升降 1%，淨值約反向變動 **10%**；存續期間 2 年的基金則約變動 **2%** `[source: raw/finra-duration-investor-alert.md]`。
- **Fitch 利率上升 2% 公司債實例**：10 年期（3.5% 票息、Duration 8.4）下跌約 **15%**；30 年期（4.5% 票息、Duration 14.5）下跌約 **26%** `[source: raw/finra-duration-investor-alert.md]`。

## 口徑差異提醒
- 三種常用口徑：**麥考利存續期間（Macaulay Duration）**計算現金流加權平均收回時間；**修正存續期間（Modified Duration）**直接衡量價格對殖利率變動敏感度；**有效存續期間（Effective Duration）**適用於含提前贖回等選擇權的債券 `[source: raw/finra-duration-investor-alert.md]`。

## 教學設計類比
- 若利率與債價是翹翹板，存續期間就是翹翹板的「力臂長度」：力臂越長，利率輕微升降 1%，債價擺動幅度就越大 `[教學設計範例]`。
