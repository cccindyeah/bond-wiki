---
card_id: card-03-price-yield-inverse
title: 市場利率與債券價格的反向關係（翹翹板效應）
wiki_sources:
  - wiki/mechanisms/bond-price-yield-inverse.md
  - wiki/examples/sec-rate-change-pricing-example.md
raw_sources:
  - raw/sec-interest-rate-risk-bulletin.md
  - raw/finra-duration-rate-changes.md
updated: 2026-11-30
---

# Evidence Card 03：市場利率與債券價格的反向關係（翹翹板效應）

## 已驗證事實與定義
- 市場利率與固定利率債券價格呈反向關係（SEC 稱為「翹翹板 Seesaw」）：市場利率下降 $\rightarrow$ 既有固定利率債價上漲 $\rightarrow$ 新買家 YTM 下降；市場利率上升 $\rightarrow$ 既有債價下跌 $\rightarrow$ 新買家 YTM 上升 `[source: raw/sec-interest-rate-risk-bulletin.md]`。
- **核心原因（次級市場競爭定價）**：當市場利率從 3% 降至 2%，新債券只配 2%，原本配 3% 的舊債券更具價值，因此二手市場買家願意溢價購買 `[source: raw/sec-interest-rate-risk-bulletin.md]` `[source: raw/finra-duration-rate-changes.md]`。
- **SEC 官方試算案例**（面額 \$1,000、票面利率 3%、半年付息、10 年期公債，一年後剩 9 年）：
  - 市場利率維持 3% $\rightarrow$ 價格 \$1,000（YTM 3%）`[source: raw/sec-interest-rate-risk-bulletin.md]`
  - 市場利率降至 2% $\rightarrow$ 價格漲至 **\$1,082**（約 $+8.2\%$，YTM 降至 2%）`[source: raw/sec-interest-rate-risk-bulletin.md]`
  - 市場利率升至 4% $\rightarrow$ 價格跌至 **\$925**（約 $-7.5\%$，YTM 升至 4%）`[source: raw/sec-interest-rate-risk-bulletin.md]`

## 教學設計解讀
- 漲跌不對稱（$+8.2\%$ vs $-7.5\%$）反映債價與殖利率之間並非直線，而是呈現微幅正向彎曲（正凸性）`[教學設計範例]`。
