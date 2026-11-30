---
slide: 3
title: 票面利率、當期殖利率與到期殖利率（Coupon Rate vs. Yield vs. YTM）
cards:
  - cards/card-02-coupon-vs-yield.md
wiki_sources:
  - wiki/concepts/coupon-rate.md
  - wiki/concepts/yield-to-maturity.md
  - wiki/comparisons/coupon-rate-vs-yield.md
raw_sources:
  - raw/sec-interest-rate-risk-bulletin.md
  - raw/finra-bond-yield-and-return.md
---

# 票面利率 vs. 當期殖利率 vs. 到期殖利率（YTM）

| 指標 | 計算基準 | 隨市價變動 | 核心意義 |
| :--- | :--- | :--- | :--- |
| **票面利率（Coupon Rate）** | 年票息 $\div$ 面額 `[source: raw/sec-interest-rate-risk-bulletin.md]` | 固定不變 | 約定現金票息金額 |
| **當期殖利率（Current Yield）** | 年票息 $\div$ 市價 `[source: raw/finra-bond-yield-and-return.md]` | 反向變動 | 即時現金配息率 |
| **到期殖利率（YTM）** | 未來現金流折現等於市價之折現率 `[source: raw/finra-bond-yield-and-return.md]` | 反向變動 | 持有至到期估算年化報酬 |

- **FINRA 實證對照**：面額 $1,000、年息 $45 債券於平價 100 時當期殖利率為 **4.5%**；當市價升至 103（$1,030）時，當期殖利率降至 **4.37%** `[source: raw/finra-bond-yield-and-return.md]`。
- **口徑界線**：YTM 假設準時付息且票息以相同殖利率再投資，故屬估算值；實質報酬率（Real Rate of Return）另須扣除通膨率（如名目 5% − 通膨 3% = 2%）`[source: raw/finra-bond-yield-and-return.md]`。

來源：wiki/concepts/yield-to-maturity.md、wiki/comparisons/coupon-rate-vs-yield.md
