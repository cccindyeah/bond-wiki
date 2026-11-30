---
title: 殖利率與到期殖利率（Yield & Yield to Maturity, YTM）
category: concepts
status: verified
sources:
  - raw/finra-bond-yield-and-return.md
  - raw/sec-interest-rate-risk-bulletin.md
updated: 2026-11-30
tags: [yield, ytm, yield-curve, bond-pricing]
---

# 殖利率與到期殖利率（Yield & Yield to Maturity, YTM）

> [!NOTE] 一句話直覺（教學設計類比）
> 如果「票面利率」是商品包裝上印好的原價折扣券，「**到期殖利率（YTM）**」就是你按照**今天實際成交價**買進後，一路持有到最後一天所算出的「**真正年化報酬率**」——買得越貴（溢價），年化報酬率（殖利率）就越低；買得越便宜（折價），殖利率就越高 `[教學設計範例]`。

## 正式定義與核心指標

「**殖利率（Yield）**」是衡量投資債券所投入本金之報酬率的通用術語，且債券價格與殖利率呈**反向關係**：價格上升時殖利率下降，價格下跌時殖利率上升 `[source: raw/finra-bond-yield-and-return.md]`。實務上常見五種殖利率口徑 `[source: raw/finra-bond-yield-and-return.md]`：

1. **票面利率（Coupon Yield / Coupon Rate）**：債券發行時即約定且存續期間固定不變的年利率 `[source: raw/finra-bond-yield-and-return.md]`。
2. **當期殖利率（Current Yield）**：每年固定票息除以「目前市價」；若債券市價改變，當期殖利率也會跟著改變 `[source: raw/finra-bond-yield-and-return.md]`。
3. **到期殖利率（Yield to Maturity, YTM）**：投資人以目前市場價格買進債券並**持有至到期日**所能賺取的整體年化報酬率；數學上即為「使未來所有現金流（每期票息＋到期本金）折現總和等於目前債券價格的折現率」`[source: raw/finra-bond-yield-and-return.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
4. **贖回殖利率（Yield to Call, YTC）**：計算邏輯與 YTM 相同，但將到期日與面額改為「最早可贖回日」與「贖回價格」，用於評估具提前贖回條款債券的潛在報酬 `[source: raw/finra-bond-yield-and-return.md]`。
5. **最差殖利率（Yield to Worst, YTW）**：取 YTM 與 YTC 兩者中較低者，反映可贖回債券最保守的可能殖利率 `[source: raw/finra-bond-yield-and-return.md]`。

### YTM 的重要假設與限制
- **假設準時付息與再投資**：YTM 假設發行人準時支付利息與本金，且一般計算假設投資人將收到的每期利息再投入相同殖利率；由於市場利率持續波動，實務上幾乎不可能每次都用相同利率再投資，因此 **YTM 僅屬於事前估算值**，並非最終保證的總報酬率（Total Return），且未扣除稅負與手續費 `[source: raw/finra-bond-yield-and-return.md]`。
- **名目報酬 vs. 實質報酬率（Real Rate of Return）**：評估購買力時須扣除通膨率，例如名目報酬率 5% 遇上 3% 通膨率，實質報酬率約為 2% `[source: raw/finra-bond-yield-and-return.md]`。

## 殖利率曲線（Treasury Yield Curve）

**公債殖利率曲線（Treasury Yield Curve）**將同一交易日各到期天期公債的殖利率繪製成圖（縱軸為利率／殖利率、橫軸為到期年限）`[source: raw/finra-bond-yield-and-return.md]`：
- **典型正斜率曲線（Upward Sloping）**：持有期間越長的公債通常提供越高的殖利率（例如 FINRA 文中舉例：30 天期國庫券 2.55% 對比 20 年期公債 4.80%）`[source: raw/finra-bond-yield-and-return.md]`。
- **平坦化曲線（Flat Curve）**：當長短天期殖利率差距縮小時，投資人須權衡多承擔長天期風險是否只換來微幅增加的利息報酬 `[source: raw/finra-bond-yield-and-return.md]`。
- **基準定價角色**：美國 10 年期公債殖利率是大多數房貸利率的基準指標，兩者走勢長期高度連動超過 30 年 `[source: raw/finra-bond-yield-and-return.md]`。

## 數字範例（來自 FINRA 與計算驗證）

1. **當期殖利率計算（FINRA 原文案例）**：面額 \$1,000、每年配息 \$45 的債券，在平價（100 元，即 \$1,000）買進時票面利率與當期殖利率皆為 $4.5\%$；若債價上漲至 103（即 \$1,030），當期殖利率降至 $\$45 \div \$1,030 \approx 4.37\%$ `[source: raw/finra-bond-yield-and-return.md]`。
2. **YTM 與債價反向對照（SEC 原文案例）**：3% 票面利率的 10 年期公債在市場利率降至 2% 時價格漲為 \$1,082，新買家的 YTM 也隨之降至 2% `[source: raw/sec-interest-rate-risk-bulletin.md]`。

## 常見關聯與延伸

- 易混淆釐清：[票面利率 vs 當期殖利率 vs 到期殖利率](../comparisons/coupon-rate-vs-yield.md)
- 反向運作原理：[債券價格與市場利率的反向關係](../mechanisms/bond-price-yield-inverse.md)
- 利率傳導與長短天期差異：[為什麼降息時，債價不一定全部上漲？](../mechanisms/why-rate-cuts-may-not-lift-all-bonds.md)

## 資料出處（Sources）

- [raw/finra-bond-yield-and-return.md](../../raw/finra-bond-yield-and-return.md) — FINRA *Understanding Bond Yield and Return*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
