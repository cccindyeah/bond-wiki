---
title: 票面利率（Coupon Rate）
category: concepts
status: verified
sources:
  - raw/sec-bonds-faqs.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [bond-basics, coupon-rate, interest-rate-risk]
---

# 票面利率（Coupon Rate）

> [!NOTE] 一句話直覺（教學設計類比）
> 票面利率就像債券這張借據上**印死的年利息比例**——不管外面市場利率怎麼漲跌、也不管這張借據在二手市場被轉賣成多少錢，發行人每年要付給你的「固定利息金額」只看面額乘上票面利率 `[教學設計範例]`。

## 正式定義與核心要點

多數債券在整個存續期間內會支付固定比率的利息；這些定期給付的利息稱為「票息（Coupon Payments）」，而約定的年利率則稱為「**票面利率（Coupon Rate）**」`[source: raw/sec-interest-rate-risk-bulletin.md]`。

- **計算基準為「面額」而非市價**：發行機構是依照債券的面額（Face Value）與約定的票面利率，按固定時程（如每半年）支付利息 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
- **固定利率債券的票面利率鎖定不變**：對固定利率債券而言，發行後即便市場利率降至 2% 或升至 4%，該張既有債券仍持續按照原始票面利率（例如 3%）支付利息 `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 票面利率如何影響利率風險？

除了到期年限外，**票面利率的高低**也會直接影響債券價格對市場利率變動的敏感度 `[source: raw/sec-interest-rate-risk-bulletin.md]`：

- **較低的票面利率 $\rightarrow$ 較高的利率風險（價格波動較大）** `[source: raw/sec-interest-rate-risk-bulletin.md]`
- **較高的票面利率 $\rightarrow$ 較低的利率風險（價格波動較小）** `[source: raw/sec-interest-rate-risk-bulletin.md]`

根據 SEC 投資人公告的說明：當兩張債券的到期日、信用風險等其他條件完全相同，僅票面利率不同（例如一張為 2%、另一張為 4%）時，若市場利率上升，**2% 票面利率債券的價格跌幅會大於 4% 票面利率的債券** `[source: raw/sec-interest-rate-risk-bulletin.md]`。

> [!TIP] 為什麼低票面利率波動比較大？（教學直覺補充）
> 因為高票面利率的債券在前期就能透過每期較多的配息，更快收回較多現金；而低票面利率的債券有較大比例的價值押在「最後到期才拿回的本金」上，因此對未來市場折現率的變動更敏感 `[教學設計範例]`。

## 數字範例（教學設計範例）

假設一張美國公債面額為 \$1,000、票面利率為 3%（每半年付息一次）`[source: raw/sec-interest-rate-risk-bulletin.md]`：
- 全年總利息為 $\$1,000 \times 3\% = \$30$；每半年實領 $\$15$ `[教學設計範例]`。
- 一年後就算市場利率降到 2%，導致這張債券在次級市場漲價到 \$1,082，發行人每年給付的利息**依然是 \$30**（而非 $\$1,082 \times 3\%$）`[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。

## 常見關聯與延伸

- 基礎定義：[債券基本概念（Bond Basics）](./bond-basics.md)
- 利率連動：[債券價格與市場利率的反向關係](../mechanisms/bond-price-yield-inverse.md)
- 易混淆比較：[票面利率 vs 當期殖利率 vs 到期殖利率](../comparisons/coupon-rate-vs-yield.md)
- 官方數字驗證：[SEC 利率變動 1% 的債價試算範例](../examples/sec-rate-change-pricing-example.md)

## 資料出處（Sources）

- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments — When Interest Rates Go Up, Prices of Fixed-Rate Bonds Fall*（The Effect of Coupon Rates on Interest Rate Risk）
