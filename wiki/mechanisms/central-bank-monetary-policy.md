---
title: 央行升降息與債券市場的傳導機制（Central Bank Monetary Policy & Bond Market Transmission）
category: mechanisms
status: verified
sources:
  - raw/fed-monetary-policy-how-it-works.md
  - raw/cbc-open-market-operations.md
  - raw/fed-far-forward-treasury-rates-2026.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [central-bank, monetary-policy, federal-reserve, cbc, interest-rate-transmission]
---

# 央行升降息與債券市場的傳導機制（Central Bank Monetary Policy & Bond Market Transmission）

> [!NOTE] 一句話直覺（教學設計類比）
> 央行調降政策利率，就像是調整金融體系最源頭的「**隔夜批發資金水龍頭**」：短天期利率的水位會立刻跟著下降；但水要流到 10 年、30 年後的「長天期公債水池」，還要看市場對未來通膨、經濟與政府發債量的集體預期 `[教學設計範例]`。

## 美國聯準會（Federal Reserve）的升降息機制

### 1. 政策目標與決策機構
聯準會依聯邦準備法負有促進「充分就業（Maximum Employment）」、「物價穩定（Stable Prices）」與「溫和長期利率」之責（俗稱雙重使命 Dual Mandate），其中聯邦公開市場操作委員會（FOMC）認定每年 2% 的個人消費支出（PCE）通膨率最符合雙重使命 `[source: raw/fed-monetary-policy-how-it-works.md]`。
- **降息（寬鬆貨幣政策）**：當整體需求放緩、失業率上升且通膨下降時，FOMC 藉由降息降低市場利率，刺激消費與企業投資 `[source: raw/fed-monetary-policy-how-it-works.md]`。
- **升息（緊縮貨幣政策）**：當整體需求過熱、通膨升溫時，FOMC 藉由升息提高利率，為經濟降溫並抑制通膨 `[source: raw/fed-monetary-policy-how-it-works.md]`。

### 2. 主要政策工具：聯邦資金利率（Federal Funds Rate）
FOMC 主要透過調整「**聯邦資金利率（Federal Funds Rate）**」目標區間來改變政策立場——這是銀行之間相互借貸央行準備金的**隔夜利率** `[source: raw/fed-monetary-policy-how-it-works.md]`。
- 聯準會主要是藉由調整「給付給銀行準備金餘額的利率（Interest on Reserve Balances）」，引導銀行隔夜拆借利率落在目標區間內（因為銀行不會願意以低於央行無風險準備金利率的水準把錢借給別人）`[source: raw/fed-monetary-policy-how-it-works.md]`。

### 3. 如何傳導至債券市場（短端直接 vs. 長端間接）
- **對短天期利率的快速直接傳導**：聯邦資金利率目標調整後，會迅速反映在商業本票（Commercial Paper）、美國短期國庫券（Treasury Bills）以及浮動利率貸款上 `[source: raw/fed-monetary-policy-how-it-works.md]`。
- **對長天期債券殖利率的間接傳導**：長天期利率不僅取決於當前的聯邦資金利率，更反映市場對**未來貨幣政策路徑與整體經濟展望的預期** `[source: raw/fed-monetary-policy-how-it-works.md]`。因此，聯準會對未來利率走勢的溝通（前瞻指引，Forward Guidance）與大規模資產購買（LSAP / QE，直接買入長天期公債增加市場需求），都會壓低長期債券殖利率 `[source: raw/fed-monetary-policy-how-it-works.md]`。

## 台灣中央銀行（CBC）的利率傳導機制

中華民國中央銀行透過調整政策利率（如**重貼現率 Rediscount Rate**）與「**公開市場操作（Open Market Operations）**」來調控市場資金與利率 `[source: raw/cbc-open-market-operations.md]`：
1. **發行央行存單（沖銷市場餘裕資金）**：台灣因經常帳長期順差、銀行體系資金充裕，台灣央行最常透過每日發行定期存單（7 天至 2 年期）回收餘裕資金；央行存單發行利率主要隨**重貼現率**調整，進而引導國內短天期貨幣市場利率於適度水準 `[source: raw/cbc-open-market-operations.md]`。
2. **債（票）券附買回與買斷交易（挹注流動性）**：當市場需要流動性時，央行可與指定金融機構進行政府公債、金融債券或央行存單的附買回（RP）與買斷交易 `[source: raw/cbc-open-market-operations.md]`。

## 為什麼央行降息通常會推升債券價格？

1. 央行調降政策利率 $\rightarrow$ 帶動短天期市場利率及（若市場預期未來維持寬鬆）中長天期公債殖利率下降 `[source: raw/fed-monetary-policy-how-it-works.md]` `[source: raw/cbc-open-market-operations.md]`。
2. 根據債價與殖利率的反向關係，市場殖利率下滑時，原本鎖定較高固定票面利率的既有債券價格隨之上漲 `[source: raw/sec-interest-rate-risk-bulletin.md]`。
3. **關鍵提醒**：政策利率不等於長天期公債殖利率；若長端市場預期或風險溢酬反向上升，降息並不保證長天期債券價格一定上漲 `[source: raw/fed-far-forward-treasury-rates-2026.md]`。

## 常見關聯與延伸

- 關鍵例外分析：[為什麼降息時，債價不一定全部上漲？](./why-rate-cuts-may-not-lift-all-bonds.md)
- 債價反向機制：[債券價格與市場利率的反向關係](./bond-price-yield-inverse.md)
- 殖利率與曲線：[殖利率與到期殖利率（YTM）](../concepts/yield-to-maturity.md)

## 資料出處（Sources）

- [raw/fed-monetary-policy-how-it-works.md](../../raw/fed-monetary-policy-how-it-works.md) — Federal Reserve Board *Monetary Policy: What Are Its Goals? How Does It Work?*
- [raw/cbc-open-market-operations.md](../../raw/cbc-open-market-operations.md) — 中華民國中央銀行（CBC）《公開市場操作說明》
- [raw/fed-far-forward-treasury-rates-2026.md](../../raw/fed-far-forward-treasury-rates-2026.md) — Federal Reserve Board FEDS Notes（2026）
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
