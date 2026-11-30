---
title: 債券價格與市場利率的反向關係（Inverse Relationship Between Bond Prices and Interest Rates）
category: mechanisms
status: verified
sources:
  - raw/sec-bonds-faqs.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [bond-pricing, interest-rate-risk, yield-to-maturity]
---

# 債券價格與市場利率的反向關係（Inverse Relationship Between Bond Prices and Interest Rates）

> [!NOTE] 一句話直覺：翹翹板效應（Seesaw Effect）
> SEC 將市場利率與固定利率債券價格的關係比喻為**翹翹板**：一端代表市場利率，另一端代表固定利率債券價格——當市場利率往下降時，既有債券價格就會往上升；反之當市場利率往上升時，既有債券價格就會往下降 `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 核心運作機制：為什麼降息會推升既有債價？

在債券投資中，有一項最基礎的原則：**市場利率（Market Interest Rates）與固定利率債券價格（Bond Prices）朝相反方向移動** `[source: raw/sec-interest-rate-risk-bulletin.md]`：

- **市場利率下降 $\rightarrow$ 既有固定利率債券價格上漲 $\rightarrow$ 新買家的到期殖利率下降** `[source: raw/sec-interest-rate-risk-bulletin.md]`
- **市場利率上升 $\rightarrow$ 既有固定利率債券價格下跌 $\rightarrow$ 新買家的到期殖利率上升** `[source: raw/sec-interest-rate-risk-bulletin.md]`

### 背後的市場競爭邏輯
假設你手中持有一張票面利率固定為 3% 的公債 `[source: raw/sec-interest-rate-risk-bulletin.md]`：
1. **當市場降息（利率從 3% 降至 2%）**：市場上新發行的同類公債只願意給付 2% 的票面利率。你手中這張「每年依然固定配 3%」的舊債券瞬間變得更有價值，因此在到期前若拿到次級市場出售，買家願意用高於面額的溢價購買，使債券價格上漲 `[source: raw/sec-interest-rate-risk-bulletin.md]`。然而對以較高價格接手的新買家而言，換算後的到期殖利率（Yield to Maturity, YTM）則會下降至接近市場新的 2% 水準 `[source: raw/sec-interest-rate-risk-bulletin.md]`。
2. **當市場升息（利率從 3% 升至 4%）**：市場新發行公債已經提供 4% 票面利率，導致你手中只配 3% 的舊債券失去吸引力 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。若要在到期前賣出，就必須降價折讓（Discount），直到接手買家算出的到期殖利率能追上 4% 市場水準為止 `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 影響價格波動幅度的關鍵條件

並非所有債券在利率變動時價格漲跌幅度都相同，主要取決於以下條件 `[source: raw/sec-interest-rate-risk-bulletin.md]`：
1. **到期年限（Maturity）**：到期期限越長，在到期前受市場利率波動影響的時間越久，因此**長天期債券的利率風險高於短天期債券**；長天期債券通常也因此提供較高的票面利率作為風險補償 `[source: raw/sec-interest-rate-risk-bulletin.md]`。
2. **票面利率（Coupon Rate）**：其他條件相同下，**票面利率越低，利率風險越高（價格對利率變動越敏感）** `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 實務迷思提醒：公債保證不賠錢嗎？

1. **持有至到期 vs. 提前賣出**：若投資人持有單一債券至到期日（且發行人未違約），會如期領回約定的票息與面額本金，期間市價起伏並不會改變到期拿回的本息 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。但若在到期前於次級市場賣出，成交價就可能高於或低於面額 `[source: raw/sec-bonds-faqs.md]`。
2. **政府擔保不保市價**：即使美國政府公債具政府擔保（保證準時付息、到期還本），**政府並不保證到期前在市場賣出的價格**；因此所有固定利率債券皆面臨利率風險 `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 常見關聯與延伸

- 央行政策源頭：[央行升降息與債券市場的傳導機制](./central-bank-monetary-policy.md)
- 關鍵例外分析：[為什麼降息時，債券價格不一定全部上漲？](./why-rate-cuts-may-not-lift-all-bonds.md)
- 量化敏感度指標：[存續期間（Duration）](../concepts/duration.md) 與 [到期年限 vs 存續期間](../comparisons/maturity-vs-duration.md)
- 完整數字試算：[SEC 利率變動 1% 的債價試算範例](../examples/sec-rate-change-pricing-example.md) 與 [存續期間與價格敏感度試算案例](../examples/duration-price-sensitivity-examples.md)
- 核心要素：[債券基本概念（Bond Basics）](../concepts/bond-basics.md) 與 [票面利率（Coupon Rate）](../concepts/coupon-rate.md)

## 資料出處（Sources）

- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments — When Interest Rates Go Up, Prices of Fixed-Rate Bonds Fall*
