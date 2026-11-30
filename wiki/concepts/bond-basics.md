---
title: 債券基本概念（Bond Basics）
category: concepts
status: verified
sources:
  - raw/sec-bonds-faqs.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [bond-basics, cash-flow, risks]
---

# 債券基本概念（Bond Basics）

> [!NOTE] 一句話直覺（教學設計類比）
> 買債券就像是**你借錢給政府或大企業**，對方寫一張具有法律效力的「借據」給你：承諾在約定期間內定期給你「固定利息」，等到約定日期一到，再把「借去的本金」全額還給你 `[教學設計範例]`。

## 正式定義與現金流結構

債券（Bond）是一種債務證券（Debt Security），本質上類似借據（IOU）`[source: raw/sec-bonds-faqs.md]`。當投資人買進債券時，等於將資金借給發行機構（Issuer，可能為政府、地方政府或企業）；作為回報，發行機構承諾在債券存續期間內依約定利率定期支付利息（通常為每半年一次），並在債券到期日（Maturity Date）償還本金（Principal），即面額（Face Value 或 Par Value）`[source: raw/sec-bonds-faqs.md]`。

### 一張債券的四大基本要素
1. **發行機構（Issuer）**：借錢的一方，如中央政府、地方政府或公司 `[source: raw/sec-bonds-faqs.md]`。
2. **面額／本金（Face Value / Par Value）**：發行機構在債券到期時承諾償還給投資人的本金金額 `[source: raw/sec-bonds-faqs.md]`。
3. **票面利率與配息（Coupon Rate & Coupon Payments）**：債券發行時約定的固定利率與定期支付的利息（常見為每半年發放一次）`[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
4. **到期日（Maturity Date）**：發行機構必須全額償還債券面額本金的未來特定日期 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 常見債券種類

依據 SEC 投資人指南，主要債券可分為三大類 `[source: raw/sec-bonds-faqs.md]`：
- **公司債（Corporate Bonds）**：民營或上市櫃公司發行的債務證券，依信用評等可分為較低違約風險的「投資等級債（Investment-Grade）」與風險較高、提供較高利率補償的「非投資等級／高收益債（High-Yield）」`[source: raw/sec-bonds-faqs.md]`。
- **市政債（Municipal Bonds）**：美國州、市、郡等地方政府發行的債券 `[source: raw/sec-bonds-faqs.md]`。
- **美國政府公債（U.S. Treasuries）**：由美國財政部發行、具美國政府完全信用擔保（Full Faith and Credit），依期限與結構分為短期國庫券（Treasury Bills，數天至 52 週）、中期國庫券（Notes，10 年內）、長期公債（Bonds，通常 30 年期、每半年付息）與抗通膨債券（TIPS，本金隨消費者物價指數 CPI 調整）`[source: raw/sec-bonds-faqs.md]`。

## 投資人為何買債券？

1. 提供可預期的現金流（例如每半年一次固定配息）`[source: raw/sec-bonds-faqs.md]`。
2. 若持有至到期日且發行人未違約，可拿回完整本金，具資本保全功能 `[source: raw/sec-bonds-faqs.md]`。
3. 可分散並平衡股票投資組合的波動風險 `[source: raw/sec-bonds-faqs.md]`。

## 債券的五大主要風險

即使是公認安全的政府公債，仍伴隨不同風險 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`：
1. **利率風險（Interest Rate Risk）**：市場利率變動影響債券市價的風險；利率上升時，既有固定利率債券的市價通常下跌；即使美國政府公債保證到期還本付息，也不保證到期前在次級市場賣出的價格 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
2. **信用風險（Credit Risk）**：發行機構無法如期支付利息或償還本金而發生違約（Default）的風險 `[source: raw/sec-bonds-faqs.md]`。
3. **通膨風險（Inflation Risk）**：物價普遍上漲會侵蝕固定利息收入的實質購買力 `[source: raw/sec-bonds-faqs.md]`。
4. **流動性風險（Liquidity Risk）**：投資人想買賣債券時，市場上找不到足夠交易對手或理想成交價格的風險 `[source: raw/sec-bonds-faqs.md]`。
5. **提前贖回風險（Call Risk）**：當市場利率下降時，發行機構可能提前買回（贖回）債券並以較低利率重新發債（類似房貸戶在降息時轉貸），使投資人失去原本較高的配息 `[source: raw/sec-bonds-faqs.md]`。

## 數字範例（教學設計範例）

假設小明買進一張面額 \$1,000、票面利率 3%、5 年後到期、每年付息一次的債券 `[教學設計範例]`：
- **第 1～4 年**：每年領取固定利息 $\$1,000 \times 3\% = \$30$。
- **第 5 年到期日**：領取最後一次利息 $\$30$，並拿回本金 $\$1,000$，共計現金流 $\$1,030$。
- 若小明全程持有至到期日且發行人未違約，中間市場價格如何上下波動，都不會影響他拿回這筆約定的本息 `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 常見關聯與延伸

- 台灣市場實務：[台灣債券市場基本介紹](./taiwan-bond-market-basics.md)
- 核心要素拆解：[票面利率（Coupon Rate）](./coupon-rate.md) 與 [殖利率與到期殖利率（YTM）](./yield-to-maturity.md)
- 利率與價格連動：[債券價格與市場利率的反向關係](../mechanisms/bond-price-yield-inverse.md)
- 風險與敏感度：[利率風險（Interest Rate Risk）](./interest-rate-risk.md) 與 [存續期間（Duration）](./duration.md)
- 官方數字案例：[SEC 利率變動 1% 的債價試算範例](../examples/sec-rate-change-pricing-example.md)

## 資料出處（Sources）

- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*（What are bonds? / Why are bonds bought and sold? / What types of bonds are there? / What are the benefits and risks of bonds?）
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments — When Interest Rates Go Up, Prices of Fixed-Rate Bonds Fall*
