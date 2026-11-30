---
title: 常見債券與利率迷思問答（Common Bond & Rate Myths）
category: myths
status: verified
sources:
  - raw/sec-interest-rate-risk-bulletin.md
  - raw/finra-duration-investor-alert.md
  - raw/finra-bond-yield-and-return.md
  - raw/fed-far-forward-treasury-rates-2026.md
  - raw/fed-monetary-policy-how-it-works.md
  - raw/sec-bonds-faqs.md
updated: 2026-11-30
tags: [myths, qa, interest-rate-risk, central-bank]
---

# 常見債券與利率迷思問答（Common Bond & Rate Myths）

本頁彙整沒有金融背景的初學者在理解「降息與債券價格」時最容易誤會的四大觀念，並附上官方機構文件依據。

---

## 迷思 1：「只要央行宣布降息，買長天期公債或債券 ETF 就一定會上漲？」

**事實：不一定。**

1. 央行調整的政策利率（例如聯準會的聯邦資金利率）直接影響的是**隔夜與超短天期利率**；但 10 年、20 年期等長天期公債殖利率反映的是市場對**未來利率路徑、經濟展望以及長端實質風險溢酬**的集體定價 `[source: raw/fed-monetary-policy-how-it-works.md]` `[source: raw/fed-far-forward-treasury-rates-2026.md]`。
2. 聯準會 FEDS Notes（2026）指出，儘管 FOMC 累計降息 **175 個基點**，10 年期美國公債殖利率仍維持在 **4% 以上**，主因是供給衝擊風險與聯邦債務／財政赤字疑慮推升了長端實質風險溢酬 `[source: raw/fed-far-forward-treasury-rates-2026.md]`。
3. 此外，若買的是**浮動利率債券**或具**提前贖回條款／房貸轉貸特性**的債券，降息時價格漲幅也會受到限制 `[source: raw/finra-duration-investor-alert.md]` `[source: raw/sec-bonds-faqs.md]`。

👉 延伸閱讀：[為什麼降息時，債券價格不一定全部上漲？](../mechanisms/why-rate-cuts-may-not-lift-all-bonds.md)

---

## 迷思 2：「政府公債有國家擔保，代表絕對不會虧錢？」

**事實：政府保證的是「到期還本付息」，不保證「到期前賣出的市場價格」。**

- 美國政府公債確實具備政府完全信用擔保，保證準時給付票息並在到期日全額償還面額本金 `[source: raw/sec-bonds-faqs.md]` `[source: raw/sec-interest-rate-risk-bulletin.md]`。
- 但 SEC 明確提醒：**政府並不保證你在到期前於次級市場賣出債券的成交價格**。若買進後市場利率上升，你必須在到期前賣出（或持有沒有單一到期日的長天期公債基金／ETF），就可能因利率風險而面臨帳面或實際虧損 `[source: raw/sec-interest-rate-risk-bulletin.md]` `[source: raw/finra-duration-investor-alert.md]`。

👉 延伸閱讀：[利率風險（Interest Rate Risk）](../concepts/interest-rate-risk.md)

---

## 迷思 3：「只要選『低存續期間』的債券或債券基金，就等於沒有風險？」

**事實：低存續期間只降低「利率風險」，不代表沒有其他風險。**

- FINRA 明確指出，即使債券或債券基金的存續期間很低（對利率升降不敏感），它依然暴露在**信用／違約風險（Default Risk）、通膨風險（Inflation Risk）、提前贖回風險（Call Risk）與流動性風險**之下 `[source: raw/finra-duration-investor-alert.md]` `[source: raw/sec-bonds-faqs.md]`。

👉 延伸閱讀：[存續期間（Duration）](../concepts/duration.md)

---

## 迷思 4：「債券票面利率寫 4.5%，所以我買進後的年化報酬率一定是 4.5%？」

**事實：只有以「面額平價」買進並持有至到期才接近 4.5%；實際買進價格不同，殖利率與總報酬率就不同。**

- **票面利率**只決定每年配發的固定利息金額（面額 $\times$ 票面利率）；但如果你在次級市場用**溢價**（如 103 元，\$1,030）買進，你的**當期殖利率**會降至 $4.37\%$，且因為到期只拿回 \$1,000 面額，**到期殖利率（YTM）**會更低 `[source: raw/finra-bond-yield-and-return.md]`。
- 若再計入通膨侵蝕購買力，**實質報酬率（Real Rate of Return）**也需將名目報酬減去通膨率計算 `[source: raw/finra-bond-yield-and-return.md]`。

👉 延伸閱讀：[票面利率 vs 當期殖利率 vs 到期殖利率](../comparisons/coupon-rate-vs-yield.md)

---

## 資料出處（Sources）

- [raw/fed-far-forward-treasury-rates-2026.md](../../raw/fed-far-forward-treasury-rates-2026.md) — Federal Reserve Board FEDS Notes（2026）
- [raw/fed-monetary-policy-how-it-works.md](../../raw/fed-monetary-policy-how-it-works.md) — Federal Reserve Board *Monetary Policy: What Are Its Goals? How Does It Work?*
- [raw/sec-interest-rate-risk-bulletin.md](../../raw/sec-interest-rate-risk-bulletin.md) — SEC Investor.gov *Investor Bulletin: Fixed Income Investments*
- [raw/sec-bonds-faqs.md](../../raw/sec-bonds-faqs.md) — SEC Investor.gov *Bonds - FAQs*
- [raw/finra-duration-investor-alert.md](../../raw/finra-duration-investor-alert.md) — FINRA *Duration—What an Interest Rate Hike Could Do to Your Bond Portfolio*
- [raw/finra-bond-yield-and-return.md](../../raw/finra-bond-yield-and-return.md) — FINRA *Understanding Bond Yield and Return*
