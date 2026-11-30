---
title: SEC 利率變動 1% 的債價試算範例
category: examples
status: verified
sources:
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [bond-pricing, worked-example, interest-rate-risk]
---

# SEC 利率變動 1% 的債價試算範例

> [!NOTE] 一句話重點
> 透過 SEC 投資人教育公告的實際數字案例可以看到：**同一張 3% 票面利率的 10 年期公債，一年後只要市場利率變動 1 個百分點，債券價格就會出現約 7.5%～8.2% 的反向漲跌** `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 原始條件設定

假設投資人今日以平價買進一張美國公債 `[source: raw/sec-interest-rate-risk-bulletin.md]`：
- **面額（Face Value）**：\$1,000 `[source: raw/sec-interest-rate-risk-bulletin.md]`
- **票面利率（Coupon Rate）**：3%（每半年付息一次）`[source: raw/sec-interest-rate-risk-bulletin.md]`
- **到期年限（Maturity）**：10 年 `[source: raw/sec-interest-rate-risk-bulletin.md]`
- **今日市場利率與殖利率**：3%（成交價格為 \$1,000）`[source: raw/sec-interest-rate-risk-bulletin.md]`

## 情境比較：一年後市場利率上升 vs. 下降 1%

一年後該債券剩餘到期年限為 9 年，固定票面利率仍維持 3%。以下為 SEC 公告列出的兩種情境對照 `[source: raw/sec-interest-rate-risk-bulletin.md]`：

| 財務指標 | 今日基準 | 情境 A：一年後降息 1% | 情境 B：一年後升息 1% |
| :--- | :--- | :--- | :--- |
| 市場利率（Market Interest Rate） | 3% | **2%**（$\downarrow 1\%$） | **4%**（$\uparrow 1\%$） |
| 票面利率（Coupon Rate，半年付息） | 3% | 3%（不變） | 3%（不變） |
| 面額（Face Value） | \$1,000 | \$1,000 | \$1,000 |
| 剩餘到期年限（Remaining Maturity） | 10 年 | 9 年 | 9 年 |
| **債券市場價格（Price）** | **\$1,000** | **\$1,082**（漲約 $+8.2\%$） | **\$925**（跌約 $-7.5\%$） |
| 到期殖利率（Yield to Maturity） | 3% | **2%** | **4%** |

## 案例解讀（為何價格變化這樣跑？）

1. **情境 A（降息 $\rightarrow$ 債價上漲）**：一年後市場新發行的同類債券只配 2%，而這張舊債券仍每年配 3%。在剩餘 9 年期間內，買家願意多付 \$82 的溢價（\$1,082）買下它；但以 \$1,082 買進並持有 9 年到期時只拿回 \$1,000 本金，折抵後新買家的年化報酬（YTM）剛好回到 2% `[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。
2. **情境 B（升息 $\rightarrow$ 債價下跌）**：一年後市場新債券已提供 4%，這張只配 3% 的舊債券必須降價至 \$925 折價出售，讓新買家在到期賺回 \$75 價差加上每年 3% 票息後，整體 YTM 追平市場的 4% `[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。
3. **漲跌幅度不完全對稱的細節**：同樣變動 1 個百分點，降息 1% 時價格上漲 \$82（$+8.2\%$），升息 1% 時下跌 \$75（$-7.5\%$），漲幅略大於跌幅（這反映債券價格與殖利率之間並非直線，而是具曲度的關係）`[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。

## 常見關聯與延伸

- 機制原理：[債券價格與市場利率的反向關係](../mechanisms/bond-price-yield-inverse.md)
- 基礎定義：[債券基本概念（Bond Basics）](../concepts/bond-basics.md)
- 票息影響：[票面利率（Coupon Rate）](../concepts/coupon-rate.md)

## 資料出處（Sources）

- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments — When Interest Rates Go Up, Prices of Fixed-Rate Bonds Fall*（Example 1 & Example 2）
