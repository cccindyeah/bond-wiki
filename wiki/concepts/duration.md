---
title: 存續期間（Duration）
category: concepts
status: verified
sources:
  - raw/finra-duration-rate-changes.md
  - raw/finra-duration-investor-alert.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [duration, interest-rate-risk, bond-pricing, convexity]
---

# 存續期間（Duration）

> [!NOTE] 一句話直覺（教學設計類比）
> 如果債券價格與利率之間是「翹翹板」，**存續期間（Duration）就是這支翹翹板槓桿的「力臂長度」**：存續期間越長，市場利率只要輕輕撥動 1%，債券價格上下擺動的幅度就越大 `[教學設計範例]`。

## 正式定義與基本估算公式

**存續期間（Duration）**是用來衡量債券或債券基金價格對**市場利率變動敏感度**的核心指標 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。雖然通常以「年（Years）」為單位表示，但它**不等同於到期年限（Maturity）**，而是反映利率上下移動時，債券價格預期會變動的幅度和敏感程度 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。

### 基礎估算規則與公式
一般而言，**市場利率每變動 1 個百分點，債券價格會朝相反方向變動約等於其存續期間數值的百分比** `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`：

$$\frac{\Delta P}{P} \approx -\text{Duration} \times \Delta y$$

- $\frac{\Delta P}{P}$：債券價格的百分比變動幅度 `[教學設計範例]`
- $\text{Duration}$：修正存續期間（或一般簡報揭露之存續期間數值）`[source: raw/finra-duration-investor-alert.md]`
- $\Delta y$：市場利率（殖利率）變動幅度；負號反映債價與利率的反向關係 `[source: raw/finra-duration-rate-changes.md]`

> [!WARNING] 口徑與觀點差異：三種常見的「存續期間」定義
> 實務上常統稱為「存續期間（Duration）」，但依計算用途主要分為三種口徑，且在進階應用與凸性情境下各有不同 `[source: raw/finra-duration-investor-alert.md]`：
> 1. **麥考利存續期間（Macaulay Duration）**：計算投資人收回所有現金流（每期票息與到期本金）的基礎加權平均時間 `[source: raw/finra-duration-investor-alert.md]`。
> 2. **修正存續期間（Modified Duration）**：將麥考利存續期間調整後的版本，**直接衡量債券價格對殖利率變動的百分比敏感度**（即上述 $\Delta P/P \approx -D_{\text{mod}} \times \Delta y$ 所指的常用口徑）`[source: raw/finra-duration-investor-alert.md]`。
> 3. **有效存續期間（Effective Duration）**：針對含有「利率變動會改變未來現金流」之特殊條款債券（例如可提前贖回債券 Callable Bonds 或房貸抵押證券 MBS）所採用的存續期間指標 `[source: raw/finra-duration-investor-alert.md]`。

## 哪些條件會影響存續期間？

存續期間的計算會綜合考量到期時間、票息大小、殖利率與提前贖回條款 `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`：
1. **到期年限越長 $\rightarrow$ 存續期間越高**（對利率變動越敏感）`[source: raw/finra-duration-rate-changes.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
2. **票面利率越高 $\rightarrow$ 存續期間越低**（前期領回較多利息，對利率變動敏感度較低）`[source: raw/finra-duration-rate-changes.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
3. **浮動利率債券 $\rightarrow$ 存續期間較短**：因票面利率會隨市場指標定期重設，其存續期間通常顯著短於相同到期年限的固定利率債券 `[source: raw/finra-duration-investor-alert.md]`。

## 存續期間估算的限制：凸性（Convexity）

線性存續期間公式假設利率每上升或下降 1%，債券價格就會出現對稱相等的反向漲跌；但實務上並非永遠如此 `[source: raw/finra-duration-investor-alert.md]`：
- 例如**房貸抵押證券（RMBS）**在降息時，屋主可能提前轉貸還款（Refinance），使投資人提早失去高息貸款現金流，進而限制降息時債券價格的上漲幅度——專業上稱此非線性關係為「**凸性（Convexity）**」`[source: raw/finra-duration-investor-alert.md]`。
- 即便是一般不含選擇權的傳統公債（如 SEC 10 年期 3% 案例），在較大利率變動下（$\pm 1\%$），漲幅（$+8.2\%$）亦會略大於跌幅（$-7.5\%$），呈現正凸性 `[source: raw/sec-interest-rate-risk-bulletin.md]` `[教學設計範例]`。

## 數字範例（來自 FINRA 官方指南）

- **存續期間 10 年的債券／債券基金**：若市場利率上升 1%，價格預計下跌約 **10%**；若市場利率下降 1%，價格預計上漲約 **10%** `[source: raw/finra-duration-rate-changes.md]` `[source: raw/finra-duration-investor-alert.md]`。
- **存續期間 2 年的債券基金**：若市場利率上升 1%，基金淨值預計下跌約 **2%**；若利率下降 1%，淨值預計上漲約 **2%** `[source: raw/finra-duration-investor-alert.md]`。

## 常見關聯與延伸

- 易混淆比較：[到期年限 vs 存續期間](../comparisons/maturity-vs-duration.md)
- 風險全貌：[利率風險（Interest Rate Risk）](./interest-rate-risk.md)
- 更多試算案例：[存續期間與價格敏感度試算案例](../examples/duration-price-sensitivity-examples.md)

## 資料出處（Sources）

- [raw/finra-duration-rate-changes.md](../../raw/finra-duration-rate-changes.md) — FINRA *Brush Up on Bonds: Interest Rate Changes and Duration*
- [raw/finra-duration-investor-alert.md](../../raw/finra-duration-investor-alert.md) — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
