---
title: 為什麼降息時，債券價格不一定全部上漲？（Why Rate Cuts Do Not Lift All Bond Prices）
category: mechanisms
status: verified
sources:
  - raw/fed-monetary-policy-how-it-works.md
  - raw/fed-far-forward-treasury-rates-2026.md
  - raw/finra-duration-investor-alert.md
  - raw/sec-bonds-faqs.md
  - raw/tpex-corporate-bonds-intro.md
updated: 2026-11-30
tags: [central-bank, bond-pricing, term-premium, convexity, call-risk]
---

# 為什麼降息時，債券價格不一定全部上漲？（Why Rate Cuts Do Not Lift All Bond Prices）

> [!NOTE] 一句話直覺（教學設計類比）
> 央行降息只決定「**今天的隔夜短利率**」，但債券（尤其是長天期公債）的價格是由「**市場對未來 10～30 年的期待與擔憂**」決定。就像電梯降到 1 樓，如果大家反而更擔心 10 年後的停電風險或貨源不足，遠方的票價照樣可能降不下來、甚至更貴 `[教學設計範例]`。

## 核心疑問的正式答案

簡報主題之所以寫作「為什麼降息時，債券價格**可能**上漲？」而非「必然上漲」，原因在於：**「降息推升債價」在「市場長天期殖利率同步下滑的固定利率無選擇權債券」上成立；但在真實市場中，有四大官方研究與監管機構明確指出的機制會使部分債券在降息時漲幅受限，甚至不漲反跌** `[source: raw/fed-far-forward-treasury-rates-2026.md]` `[source: raw/finra-duration-investor-alert.md]`。

> [!WARNING] 口徑與觀點差異：教科書一般法則 vs. 長天期公債實證現象
> - **基礎定價法則（SEC / FINRA）**：當**債券本身的市場殖利率**下降時，固定利率債券價格一定上漲 `[source: raw/sec-interest-rate-risk-bulletin.md]` `[source: raw/finra-duration-rate-changes.md]`。
> - **總體實證情境（Federal Reserve Board, 2026）**：央行調降政策利率（如聯邦資金利率）並**不等同於**長天期公債殖利率必然跟著下降；FEDS Notes 實證指出，即便 FOMC 累計降息 **175 個基點（1.75%）**，美國 10 年期公債殖利率在長端遠期風險溢酬上升下仍維持在 **4% 以上** `[source: raw/fed-far-forward-treasury-rates-2026.md]`。

---

## 降息不一定讓所有債券上漲的四大原因

### 1. 央行控短端、市場定長端：遠期預期與未來利率路徑
聯準會調整聯邦資金利率目標會快速反映在短期國庫券（T-Bills）等短天期工具上；但長天期利率取決於市場對**未來貨幣政策路徑與整體經濟前景的預期**，而非僅取決於當下的政策利率 `[source: raw/fed-monetary-policy-how-it-works.md]`。若市場早已預期降息、或認為降息後經濟／通膨前景使未來短率維持偏高，長天期殖利率就未必下跌 `[source: raw/fed-monetary-policy-how-it-works.md]` `[source: raw/fed-far-forward-treasury-rates-2026.md]`。

### 2. 長端實質風險溢酬上升（供給衝擊與財政赤字疑慮）
根據聯準會理事會研究筆記（FEDS Notes, 2026），遠期名目公債利率可拆解為四個成分 `[source: raw/fed-far-forward-treasury-rates-2026.md]`：

$$\text{far fwd rate} = E[\pi] + \text{prem}[\pi] + E[r^f] + \text{prem}[r^f]$$

- $E[\pi]$：遠期預期通膨率
- $\text{prem}[\pi]$：遠期通膨風險溢酬
- $E[r^f]$：遠期預期實質短期利率
- $\text{prem}[r^f]$：遠期實質風險溢酬（即投資人持有長債所要求的額外風險補償）

該研究發現，儘管 FOMC 在一年半內降息 175 個基點，10 年期公債殖利率變動中超過 80% 可由 9–10 年遠期利率解釋；而遠期利率上升約 200 個基點的主因並非通膨預期失控，而是兩項風險推升了**實質風險溢酬（$\text{prem}[r^f]$）** `[source: raw/fed-far-forward-treasury-rates-2026.md]`：
1. **不利供給衝擊風險（Adverse Supply Shocks）**：同時推升通膨並壓抑經濟活動的衝擊風險提高，使長債避險價值下降 `[source: raw/fed-far-forward-treasury-rates-2026.md]`。
2. **聯邦債務與財政赤字永續性疑慮**：美國國會預算辦公室（CBO）預估公眾持有債務佔 GDP 比率將在十年內逼近 120%，引發市場對未來發債供給與債務可持續性的擔憂，進而要求更高的風險溢酬，撐高長天期公債殖利率 `[source: raw/fed-far-forward-treasury-rates-2026.md]`。

### 3. 浮動利率債券（Floating-Rate Bonds）存續期間極短
並非所有債券都採固定票面利率。浮動利率債券會依照預先約定的市場指標定期重新訂定當期票面利率 `[source: raw/tpex-corporate-bonds-intro.md]`；正因為票息會定期重設，浮動利率證券的**存續期間通常遠短於同天期固定利率債券** `[source: raw/finra-duration-investor-alert.md]`。因此當市場降息時，浮動利率債券不僅價格上漲空間極小，未來配息金額還可能隨指標利率下調而減少 `[source: raw/finra-duration-investor-alert.md]` `[source: raw/tpex-corporate-bonds-intro.md]`。

### 4. 提前贖回風險（Call Risk）與負凸性限制漲幅
- **可提前贖回債券（Callable Bonds）**：當市場利率下降時，發行機構可能啟動提前贖回權買回舊債，並改以較低利率重新發債（如同房貸戶降息轉貸），使債券價格漲幅在贖回價附近受限 `[source: raw/sec-bonds-faqs.md]` `[source: raw/finra-duration-investor-alert.md]`。
- **房貸抵押證券（RMBS）的凸性（Convexity）現象**：FINRA 指出，當利率下降時，房貸戶可能加速轉貸還款，導致投資該類債券的預期現金流提早流失，因此價格上漲幅度往往不如存續期間公式線性估算的那麼多 `[source: raw/finra-duration-investor-alert.md]`。

## 常見關聯與延伸

- 央行傳導基礎：[央行升降息與債券市場的傳導機制](./central-bank-monetary-policy.md)
- 敏感度衡量：[存續期間（Duration）](../concepts/duration.md)
- 迷思問答整理：[常見債券迷思問答](../myths/common-bond-myths.md)

## 資料出處（Sources）

- [raw/fed-far-forward-treasury-rates-2026.md](../../raw/fed-far-forward-treasury-rates-2026.md) — Federal Reserve Board FEDS Notes *Why have far-forward nominal Treasury rates increased so much in the past few years?*（2026）
- [raw/fed-monetary-policy-how-it-works.md](../../raw/fed-monetary-policy-how-it-works.md) — Federal Reserve Board *Monetary Policy: What Are Its Goals? How Does It Work?*
- [raw/finra-duration-investor-alert.md](../../raw/finra-duration-investor-alert.md) — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*
- [raw/tpex-corporate-bonds-intro.md](../../raw/tpex-corporate-bonds-intro.md) — 證券櫃檯買賣中心（TPEx）《公司債及金融債簡介》
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
- [raw/finra-duration-rate-changes.md](../../raw/finra-duration-rate-changes.md) — FINRA *Brush Up on Bonds: Interest Rate Changes and Duration*
