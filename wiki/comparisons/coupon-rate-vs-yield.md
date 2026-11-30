---
title: 票面利率 vs 當期殖利率 vs 到期殖利率（Coupon Rate vs Current Yield vs YTM）
category: comparisons
status: verified
sources:
  - raw/finra-bond-yield-and-return.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [coupon-rate, yield, ytm, comparison]
---

# 票面利率 vs 當期殖利率 vs 到期殖利率（Coupon Rate vs Current Yield vs YTM）

> [!NOTE] 一句話直覺（教學設計類比）
> 新手最常把這三個數字搞混：
> - **票面利率**＝借據上印死的「固定年利息比率」；
> - **當期殖利率**＝「今年領的利息 $\div$ 你今天花多少錢買進」；
> - **到期殖利率（YTM）**＝算進「利息 ＋ 買貴或買便宜的到期價差」後的**完整年化報酬率** `[教學設計範例]`。

## 核心差異對照表

| 比較項目 | 票面利率（Coupon Rate） | 當期殖利率（Current Yield） | 到期殖利率（Yield to Maturity, YTM） |
| :--- | :--- | :--- | :--- |
| **計算基準** | 固定利息 $\div$ **債券面額** `[source: raw/sec-bonds-faqs.md]` | 每年固定利息 $\div$ **目前市價** `[source: raw/finra-bond-yield-and-return.md]` | 使未來全部票息與到期本金折現值等於**目前市價**的折現率 `[source: raw/finra-bond-yield-and-return.md]` |
| **是否隨市價變動** | **不會**（固定利率債券發行即鎖定）`[source: raw/finra-bond-yield-and-return.md]` | **會**（市價上升時下降，市價下跌時上升）`[source: raw/finra-bond-yield-and-return.md]` | **會**（市價與 YTM 永遠呈反向關係）`[source: raw/finra-bond-yield-and-return.md]` |
| **是否考量到期資本利得／損失** | 否 `[source: raw/finra-bond-yield-and-return.md]` | 否（未考量折溢價與利息再投資）`[source: raw/finra-bond-yield-and-return.md]` | **是**（同時納入票息、折溢價差與到期還本，且一般假設票息再投資）`[source: raw/finra-bond-yield-and-return.md]` |
| **主要用途** | 確認每年實際領多少現金利息 `[source: raw/sec-interest-rate-risk-bulletin.md]` | 快速估算持有當下的現金配息率 `[source: raw/finra-bond-yield-and-return.md]` | 評估以目前市價買進並**持有至到期**的整體年化報酬率 `[source: raw/finra-bond-yield-and-return.md]` |

> [!WARNING] 口徑與觀點差異：YTM 與「實際總報酬率（Total Return）」的差別
> 雖然 YTM 是衡量債券買進報酬最常用的標準指標，但 FINRA 特別提醒：**YTM 一般假設每期利息都能以相同殖利率再投資**，實務上市場利率持續變動，因此 **YTM 只是估算值**；債券真正的「總報酬率」只有在賣出或到期結算所有票息、再投資複利並扣除稅負與交易手續費後才能精確計算 `[source: raw/finra-bond-yield-and-return.md]`。

## 價格與三種利率的大小關係（教學整理）

- **平價交易（Price $=$ Face Value）**：票面利率 $=$ 當期殖利率 $=$ YTM（例如 FINRA 範例：面額 \$1,000、年息 \$45、以 100 元買進時，三者皆為 4.5%）`[source: raw/finra-bond-yield-and-return.md]` `[教學設計範例]`。
- **溢價交易（Price $>$ Face Value，例如市場降息後）**：票面利率 $>$ 當期殖利率 $>$ YTM（因高於面額買進，到期只拿回面額本金會產生價差抵減）`[source: raw/finra-bond-yield-and-return.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。
- **折價交易（Price $<$ Face Value，例如市場升息後）**：YTM $>$ 當期殖利率 $>$ 票面利率（因低於面額買進，到期拿回面額時額外賺取價差）`[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。

## FINRA 官方數字實例

假設投資人買進一張面額 \$1,000、每年配息 \$45 的債券 `[source: raw/finra-bond-yield-and-return.md]`：
- **平價成交（100，即 \$1,000）**：票面利率為 **4.5%**，當期殖利率亦為 **4.5%** `[source: raw/finra-bond-yield-and-return.md]`。
- **價格上漲至 103（即 \$1,030）**：票面利率依然固定是 **4.5%**（每年照領 \$45），但對以 \$1,030 買進的新買家而言，當期殖利率下降至 **4.37%**（$\$45 \div \$1,030$）`[source: raw/finra-bond-yield-and-return.md]`。

## 常見關聯與延伸

- 概念詳解：[票面利率（Coupon Rate）](../concepts/coupon-rate.md)
- 殖利率與曲線：[殖利率與到期殖利率（YTM）](../concepts/yield-to-maturity.md)
- 迷思澄清：[常見債券迷思問答](../myths/common-bond-myths.md)

## 資料出處（Sources）

- [raw/finra-bond-yield-and-return.md](../../raw/finra-bond-yield-and-return.md) — FINRA *Understanding Bond Yield and Return*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*
