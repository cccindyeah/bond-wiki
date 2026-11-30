---
title: 存續期間與價格敏感度試算案例（Duration Price Sensitivity Examples）
category: examples
status: verified
sources:
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [duration, worked-example, interest-rate-risk, bond-pricing]
---

# 存續期間與價格敏感度試算案例（Duration Price Sensitivity Examples）

> [!NOTE] 一句話重點
> 用公式 $\frac{\Delta P}{P} \approx -\text{Duration} \times \Delta y$ 就能快速心算：同樣遇到市場降息 1%，**存續期間 10 年的債券基金約上漲 10%，而存續期間 2 年的基金只約上漲 2%** `[source: raw/finra-duration-investor-alert.md]`。

## 案例一：不同存續期間的債券基金比較（FINRA 官方範例）

假設市場利率（殖利率）同步變動 **$\pm 1\%$**（100 個基點），比較兩檔不同存續期間的債券基金淨值預估變化 `[source: raw/finra-duration-investor-alert.md]`：

| 基金類型 | 存續期間（Duration） | 情境 A：利率下降 1%（$\Delta y = -1\%$） | 情境 B：利率上升 1%（$\Delta y = +1\%$） |
| :--- | :--- | :--- | :--- |
| **短天期債券基金** | **2 年** | 淨值預估 **上漲約 2%** `[source: raw/finra-duration-investor-alert.md]` | 淨值預估 **下跌約 2%** `[source: raw/finra-duration-investor-alert.md]` |
| **長天期債券基金** | **10 年** | 淨值預估 **上漲約 10%** `[source: raw/finra-duration-investor-alert.md]` | 淨值預估 **下跌約 10%** `[source: raw/finra-duration-investor-alert.md]` |

這正是為什麼期待降息行情的投資人常關注長存續期間債券，但也同時承擔了利率一旦反向上升時等比例擴大的下跌風險 `[source: raw/finra-duration-investor-alert.md]` `[教學設計範例]`。

## 案例二：利率大幅上升 2% 時的長短債跌幅差異（FINRA 引用 Fitch 報告案例）

根據 FINRA 投資人警示引述 Fitch 報告數據，若市場利率從低檔環境上升 **2%**（200 個基點），比較兩檔 BBB／Baa 投資等級公司債的市價變動 `[source: raw/finra-duration-investor-alert.md]`：

| 債券條件 | 到期年限 | 票面利率 | 存續期間 | 利率上升 2% 之價格變化 |
| :--- | :--- | :--- | :--- | :--- |
| **中長天期投資等級公司債** | 10 年 | 3.5% | **8.4** | 市價預估下跌約 **15%** `[source: raw/finra-duration-investor-alert.md]` |
| **超長天期投資等級公司債** | 30 年 | 4.5% | **14.5** | 市價預估下跌約 **26%** `[source: raw/finra-duration-investor-alert.md]` |

> [!TIP] 為什麼線性公式算出的數字和實際跌幅略微不同？
> 用線性公式估算 8.4 $\times (-2\%) = -16.8\%$，而實際報告顯示下跌約 $15\%$；14.5 $\times (-2\%) = -29\%$，實際報告下跌約 $26\%$。這是因為一般不含提前贖回條款的固定利率債券具備**正凸性（Convexity）**，當殖利率大幅上升時，實際價格跌幅會比單純直線外推略為緩和一點 `[source: raw/finra-duration-investor-alert.md]` `[教學設計範例]`。

## 案例三：回顧驗證 SEC 10 年期公債案例（教學綜合驗證）

在 [SEC 利率變動 1% 的債價試算範例](./sec-rate-change-pricing-example.md) 中，剩餘 9 年、票面利率 3% 的 \$1,000 公債在殖利率由 3% 降至 2% 時，價格上漲至 \$1,082（$+8.2\%$）；殖利率升至 4% 時，價格跌至 \$925（$-7.5\%$）`[source: raw/sec-interest-rate-risk-bulletin.md]`。其平均變動幅度約在 $7.85\%$ 左右，與 9 年期 3% 票面利率債券約 7.8 年的修正存續期間估算結果高度吻合 `[教學設計範例]`。

## 常見關聯與延伸

- 存續期間公式與三種口徑：[存續期間（Duration）](../concepts/duration.md)
- 易混淆比較：[到期年限 vs 存續期間](../comparisons/maturity-vs-duration.md)
- SEC 基礎試算表：[SEC 利率變動 1% 的債價試算範例](./sec-rate-change-pricing-example.md)

## 資料出處（Sources）

- [raw/finra-duration-rate-changes.md](../../raw/finra-duration-rate-changes.md) — FINRA *Brush Up on Bonds: Interest Rate Changes and Duration*
- [raw/finra-duration-investor-alert.md](../../raw/finra-duration-investor-alert.md) — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
