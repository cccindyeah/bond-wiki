---
title: 到期年限 vs 存續期間（Maturity vs Duration）
category: comparisons
status: verified
sources:
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [maturity, duration, comparison, interest-rate-risk]
---

# 到期年限 vs 存續期間（Maturity vs Duration）

> [!NOTE] 一句話直覺（教學設計類比）
> 「**到期年限（Maturity）**」回答的是「**合約什麼時候徹底結束還本？**」；而「**存續期間（Duration）**」回答的是「**當市場利率變動 1% 時，這張債券價格會有多敏感、大概會波動幾 %？**」——兩者雖然都常用「年」當單位，但意義完全不同 `[教學設計範例]`。

## 核心差異對照表

| 比較維度 | 到期年限（Maturity） | 存續期間（Duration） |
| :--- | :--- | :--- |
| **基本定義** | 發行機構必須全額償還債券面額本金的未來特定日期距離現在的時間 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]` | 衡量債券或債券基金價格對市場利率變動敏感度的指標（亦含現金流加權平均收回時間之意涵）`[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]` |
| **影響因子** | 僅看發行條件訂定的最終還本日 `[source: raw/finra-duration-rate-changes.md]` | 綜合考量**到期年限、票面利率高低、殖利率水準、浮動／固定設計與提前贖回條款** `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]` |
| **數值大小關係** | 對固定配息債券而言，到期年限通常**大於**存續期間 `[教學設計範例]` | 票面利率越高、殖利率越高或為浮動利率，存續期間就越低於到期年限 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]` |
| **投資決策意義** | 決定「持有至到期拿回本金」需要等待多久 `[source: raw/sec-interest-rate-risk-bulletin.md]` | 估算「**到期前若市場利率升降 1%，債價大概反向漲跌幾 %**」`[source: raw/finra-duration-rate-changes.md]` |

## 實務對照例子（來自 FINRA / Fitch 案例）

同一天期或不同條件的債券，其到期年限與存續期間並不相等 `[source: raw/finra-duration-investor-alert.md]`：
- 一張 **10 年期**、票面利率 **3.5%** 的 BBB 投資等級公司債，存續期間為 **8.4 年**（小於 10 年）`[source: raw/finra-duration-investor-alert.md]`。
- 一張 **30 年期**、票面利率 **4.5%** 的同等級公司債，存續期間為 **14.5 年**（遠小於 30 年，因期間有大量 4.5% 票息陸續回收）`[source: raw/finra-duration-investor-alert.md]`。
- **債券基金**：多數債券基金／ETF 沒有單一「到期日」，但基金月報或 Fact Sheet 都會揭露投資組合的「存續期間」，讓投資人直接判斷基金對利率升降的敏感度 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。

## 常見關聯與延伸

- 完整定義與公式：[存續期間（Duration）](../concepts/duration.md)
- 利率風險對比：[利率風險（Interest Rate Risk）](../concepts/interest-rate-risk.md)
- 價格變動試算：[存續期間與價格敏感度試算案例](../examples/duration-price-sensitivity-examples.md)

## 資料出處（Sources）

- [raw/finra-duration-rate-changes.md](../../raw/finra-duration-rate-changes.md) — FINRA *Brush Up on Bonds: Interest Rate Changes and Duration*
- [raw/finra-duration-investor-alert.md](../../raw/finra-duration-investor-alert.md) — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
