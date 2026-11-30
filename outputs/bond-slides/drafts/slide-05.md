---
slide: 5
title: 債券定價實證與 Price–Yield Curves 互動分析
cards:
  - cards/card-03-price-yield-inverse.md
wiki_sources:
  - wiki/examples/sec-rate-change-pricing-example.md
  - wiki/mechanisms/bond-price-yield-inverse.md
raw_sources:
  - raw/sec-interest-rate-risk-bulletin.md
  - raw/finra-bond-yield-and-return.md
---

# 債券定價實證與 Price–Yield Curves 互動分析

- **SEC 官方試算基準**：$1,000 面額、3% 半年付息公債（剩餘 9 年），市場利率從 3% 降至 2% 時價格升至 **$1,082（+8.2%）**；升至 4% 時跌至 **$925（−7.5%）** `[source: raw/sec-interest-rate-risk-bulletin.md]`。
- **互動式定價模型** `[教學試算模型]`：調整**票面利率（0%–8%）**與**市場殖利率（0.5%–8%）**，比較 **2、5、10、30 年期**債券理論價格、溢折價比例（%）與 **Price–Yield 凸性曲線**。
- **定價公式與假設** `[source: raw/finra-bond-yield-and-return.md]` `[教學試算模型]`：
  $$P = \sum_{t=1}^{2N}\frac{F \cdot c / 2}{(1 + y / 2)^t} + \frac{F}{(1 + y / 2)^{2N}}$$
  假設面額 $F = \$1,000$、半年付息、水平殖利率曲線且無提前贖回條款；曲線向下凸出（正凸性）顯示降息漲幅大於等幅升息跌幅。

來源：wiki/examples/sec-rate-change-pricing-example.md、wiki/mechanisms/bond-price-yield-inverse.md
