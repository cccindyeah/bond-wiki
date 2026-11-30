---
title: 利率風險（Interest Rate Risk）
category: concepts
status: verified
sources:
  - raw/sec-bonds-faqs.md
  - raw/sec-interest-rate-risk-bulletin.md
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
updated: 2026-11-30
tags: [interest-rate-risk, duration, bond-funds]
---

# 利率風險（Interest Rate Risk）

> [!NOTE] 一句話直覺（教學設計類比）
> 利率風險就像是**買了一張提早綁定固定利率的定存單，但市場卻突然大升息**——如果你放著等到期，原本約好的本金和利息一毛都不會少；但如果你中途急著用錢、要把這張「利率較低的舊單子」轉賣給別人，就只能折價讓利才能賣出 `[教學設計範例]`。

## 正式定義與核心要點

**利率風險（Interest Rate Risk）**是指市場利率變動導致固定利率債券（或債券基金）市價下跌的風險 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。經濟學家也常以「**存續期間風險（Duration Risk）**」來特指債券價格對利率變動 1% 的敏感度風險 `[source: raw/finra-duration-investor-alert.md]`。

### 三項關鍵事實
1. **所有固定利率債券皆有利率風險（包含政府公債）**：即使是美國政府公債（U.S. Treasuries），其政府擔保僅保證準時付息與到期全額還本，**並不保證到期前在次級市場賣出的價格** `[source: raw/sec-interest-rate-risk-bulletin.md]`。
2. **低利率環境買長債，潛在利率風險更高**：當市場利率處於低檔時，債券價格較高、殖利率較低、票面利率通常也較低，因此一旦後續市場利率反彈，價格面臨的回檔幅度往往更明顯 `[source: raw/sec-interest-rate-risk-bulletin.md]` `[source: raw/finra-duration-investor-alert.md]`。
3. **低存續期間 $\neq$ 零風險**：即使選擇存續期間很短的債券或債券基金來壓低利率風險，投資人依然要面對信用違約風險（Credit/Default Risk）、通膨風險（Inflation Risk）、提前贖回風險（Call Risk）與流動性風險（Liquidity Risk）`[source: raw/sec-bonds-faqs.md]` `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。

## 單一債券（持有至到期）vs. 債券基金／提前賣出

| 持有方式 | 利率變動時的影響 | 關鍵原因 |
| :--- | :--- | :--- |
| **單一債券：持有至到期** | 期間市價會波動，但**到期領回約定票息與面額本金**（前提是發行人未違約）`[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]` | 已在買進時鎖定至到期日的現金流與報酬條件 `[source: raw/finra-duration-rate-changes.md]` |
| **單一債券：到期前賣出** | 若市場利率上升，可能須以**低於面額的折價賣出**而產生資本損失；反之降息時可能溢價賣出 `[source: raw/sec-bonds-faqs.md]` `[source: raw/finra-duration-rate-changes.md]` | 賣出當下須與市場最新發行利率競爭定價 `[source: raw/sec-interest-rate-risk-bulletin.md]` |
| **債券基金（含主要持長債者）** | 基金淨值直接隨市場利率與投資組合存續期間上下波動；升息時淨值可能顯著下跌 `[source: raw/finra-duration-investor-alert.md]` | 投資人可在基金公開說明書或 Fact Sheet（如 *Bond Holding Statistics*）查詢投資組合的存續期間 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]` |

## 影響利率風險高低的兩大債券條件

- **到期年限**：到期年限越長 $\rightarrow$ 利率風險越高；到期年限越短 $\rightarrow$ 利率風險越低 `[source: raw/sec-interest-rate-risk-bulletin.md]`。
- **票面利率**：票面利率越低 $\rightarrow$ 利率風險越高；票面利率越高 $\rightarrow$ 利率風險越低 `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 常見關聯與延伸

- 量化指標：[存續期間（Duration）](./duration.md)
- 反向價格機制：[債券價格與市場利率的反向關係](../mechanisms/bond-price-yield-inverse.md)
- 迷思澄清：[常見債券迷思問答](../myths/common-bond-myths.md)

## 資料出處（Sources）

- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
- [raw/finra-duration-rate-changes.md](../../raw/finra-duration-rate-changes.md) — FINRA *Brush Up on Bonds: Interest Rate Changes and Duration*
- [raw/finra-duration-investor-alert.md](../../raw/finra-duration-investor-alert.md) — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
