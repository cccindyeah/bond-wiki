# 簡報大綱：為什麼降息時，債券價格可能上漲？

- **目標讀者**：沒有固定收益投資背景的大學生與金融初學者
- **語言**：台灣繁體中文＋核心金融術語英文對照
- **預期頁數**：12 頁（符合 10–12 頁規範）
- **視覺風格**：淺色簡潔高對比、簡單明瞭的表格與極簡 SVG 示意圖（不使用複雜 AI 裝飾圖形），每頁頁尾附 `來源：wiki/...` 溯源

---

### Slide 01：封面與核心問題——為什麼降息時，債券價格「可能」上漲？
- **教學目標**：點出「降息＝債券必漲？」的常見直覺與關鍵字「可能」，建立整份簡報的閱讀主軸。
- **核心重點**：破題說明本簡報將從「一張借據」出發，帶你看懂利率、價格、存續期間與央行政策的連動，以及為何有時降息也不一定全部上漲。
- **綁定證據卡**：`cards/card-01-bond-basics.md`、`cards/card-07-why-rate-cuts-exceptions.md`
- **溯源 Wiki**：`wiki/concepts/bond-basics.md`、`wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md`
- **版面設計**：簡潔封面卡片＋4 階段學習路徑橫幅。

### Slide 02：什麼是債券？一張「借據」的現金流結構（Bond Basics）
- **教學目標**：用生活化借據（IOU）類比讓零基礎讀者理解債券四大要素與現金流。
- **核心重點**：發行人（政府／企業）、面額（Par/Face Value）、票面利率（Coupon Rate）、到期日（Maturity Date）；簡化 \$1,000、3%、5 年期現金流圖解；簡介台灣公債與公司債。
- **綁定證據卡**：`cards/card-01-bond-basics.md`
- **溯源 Wiki**：`wiki/concepts/bond-basics.md`、`wiki/concepts/taiwan-bond-market-basics.md`
- **版面設計**：左側借據結構卡片＋右側極簡時間軸現金流 SVG 圖。

### Slide 03：買進前先分清：票面利率 vs. 當期殖利率 vs. 到期殖利率（YTM）
- **教學目標**：區分初學者最容易混淆的三種利率名詞，建立「價格與殖利率反向」的基礎。
- **核心重點**：三者定義與隨市價變化差異；引用 FINRA 實例（100 元買進 4.5% $\rightarrow$ 漲至 103 元時當期殖利率降至 4.37%）；補充 YTM 事前估算假設與實質報酬率概念。
- **綁定證據卡**：`cards/card-02-coupon-vs-yield.md`
- **溯源 Wiki**：`wiki/concepts/coupon-rate.md`、`wiki/concepts/yield-to-maturity.md`、`wiki/comparisons/coupon-rate-vs-yield.md`
- **版面設計**：三欄對照表＋平價／溢價／折價關係條。

### Slide 04：核心機制：為什麼降息會推升債券價格？（翹翹板效應）
- **教學目標**：解釋市場利率下降時，舊債券為何在二手市場變得更值錢。
- **核心重點**：SEC 翹翹板類比（Seesaw Effect）與次級市場競爭定價邏輯（舊債 3% 對比新債 2% $\rightarrow$ 買家願溢價買舊債 $\rightarrow$ 新買家 YTM 回到 2%）。
- **綁定證據卡**：`cards/card-03-price-yield-inverse.md`
- **溯源 Wiki**：`wiki/mechanisms/bond-price-yield-inverse.md`
- **版面設計**：極簡 SVG 翹翹板圖（左端市場利率、右端債價）＋三步驟因果箭頭。

### Slide 05：數字驗證：利率變動 1%，債價實際會怎麼跑？（SEC 官方案例）
- **教學目標**：透過 SEC 投資人公告真實案例，把抽象機制轉化為具體數字感。
- **核心重點**：\$1,000 面額、3% 票面利率、10 年期公債（一年後剩 9 年）：利率降至 2% 時價格漲至 **\$1,082（$+8.2\%$）**；利率升至 4% 時價格跌至 **\$925（$-7.5\%$）**。
- **綁定證據卡**：`cards/card-03-price-yield-inverse.md`
- **溯源 Wiki**：`wiki/examples/sec-rate-change-pricing-example.md`
- **版面設計**：三情境比較表（基準 3% vs 降息至 2% vs 升息至 4%）＋極簡柱狀示意。

### Slide 06：誰漲得多、誰跌得重？認識「存續期間」（Duration）
- **教學目標**：介紹量化利率敏感度的核心公式與 FINRA 實際數字對照。
- **核心重點**：存續期間如翹翹板力臂；估算公式 $\Delta P / P \approx -\text{Duration} \times \Delta y$；並列 Macaulay、Modified、Effective 三種口徑；FINRA 範例（2 年 vs 10 年基金在 $\pm 1\%$ 利率變動下分別波動 $\pm 2\%$ 與 $\pm 10\%$）與 Fitch 公司債 +2% 案例（-15% vs -26%）。
- **綁定證據卡**：`cards/card-04-duration-and-risk.md`
- **溯源 Wiki**：`wiki/concepts/duration.md`、`wiki/examples/duration-price-sensitivity-examples.md`
- **版面設計**：公式強調框＋短債 vs 長債敏感度對照表。

### Slide 07：到期年限 $\neq$ 存續期間，以及「利率風險」的實戰差異
- **教學目標**：釐清到期年限與存續期間差別，並比較單一債券持有至到期 vs 提前賣出／債券基金。
- **核心重點**：10 年期公司債 Duration 為 8.4、30 年期為 14.5；單一債券持有至到期可拿回面額（不違約前提），但提前賣出或持有沒有單一到期日的債券基金須承受市價波動；政府公債不保到期前市價。
- **綁定證據卡**：`cards/card-04-duration-and-risk.md`、`cards/card-05-hold-vs-sell-and-funds.md`
- **溯源 Wiki**：`wiki/comparisons/maturity-vs-duration.md`、`wiki/concepts/interest-rate-risk.md`
- **版面設計**：雙欄對比卡（單一債券到期 vs 提前賣出／債券基金）。

### Slide 08：央行降息是如何傳導到債券市場的？（Fed 與台灣央行）
- **教學目標**：說明央行政策利率如何影響短天期利率，又為何未必等比例控制長天期利率。
- **核心重點**：美國聯準會（FOMC）聯邦資金利率／IORB 迅速傳導至國庫券與短率，長端利率則取決於未來政策路徑預期與 QE／前瞻指引；台灣央行（CBC）則以重貼現率搭配發行定期存單與公開市場操作引導短率。
- **綁定證據卡**：`cards/card-06-central-bank-transmission.md`
- **溯源 Wiki**：`wiki/mechanisms/central-bank-monetary-policy.md`
- **版面設計**：極簡傳導鏈流程 SVG（央行政策利率 $\rightarrow$ 短期市場利率 $\rightarrow$ 長端預期與殖利率曲線）。

### Slide 09：為什麼降息不一定讓所有債券上漲？（一）短端降息 vs. 長端殖利率
- **教學目標**：用聯準會 2026 研究實證解答標題的「可能」二字。
- **核心重點**：對比教科書單債法則與聯準會實證（FOMC 降息 175 bps 期間 10 年期公債殖利率仍維持 4% 以上）；拆解遠期利率四成分，指出「不利供給衝擊風險」與「聯邦債務／財政赤字疑慮」推升遠期實質風險溢酬，加上市場可能已提前定價降息。
- **綁定證據卡**：`cards/card-07-why-rate-cuts-exceptions.md`
- **溯源 Wiki**：`wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md`
- **版面設計**：雙口徑對照卡＋遠期利率四成分拆解方塊圖。

### Slide 10：為什麼降息不一定讓所有債券上漲？（二）商品結構與條款限制
- **教學目標**：說明即使市場整體殖利率下滑，特定債券商品仍漲幅有限的原因。
- **核心重點**：1) **浮動利率債券**：票息定期重設、存續期間極短；2) **可提前贖回債券（Callable Bonds）**：降息時發行人提前買回重發低利債；3) **房貸抵押證券（RMBS）負凸性**：屋主加速轉貸還款限制債價漲幅。
- **綁定證據卡**：`cards/card-07-why-rate-cuts-exceptions.md`
- **溯源 Wiki**：`wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md`、`wiki/concepts/taiwan-bond-market-basics.md`
- **版面設計**：三欄商品條款結構比較卡。

### Slide 11：新手最常踩的四大債券誤區總整理（Common Myths Recap）
- **教學目標**：透過四組「直覺誤解 vs. 事實澄清」強化防呆觀念。
- **核心重點**：1) 央行降息 $\neq$ 長債必漲；2) 政府公債擔保還本付息 $\neq$ 保證到期前不虧錢；3) 低存續期間 $\neq$ 零風險（仍有信用／通膨／流動性／贖回風險）；4) 票面利率 $\neq$ 實際買進報酬率。
- **綁定證據卡**：`cards/card-05-hold-vs-sell-and-funds.md`、`cards/card-07-why-rate-cuts-exceptions.md`
- **溯源 Wiki**：`wiki/myths/common-bond-myths.md`、`wiki/concepts/interest-rate-risk.md`
- **版面設計**：2×2 迷思釐清卡片矩陣。

### Slide 12：總結檢核表與知識溯源（Takeaways & Source Map）
- **教學目標**：收斂核心公式與判斷檢查表，並提供完整 Wiki 與權威來源總覽。
- **核心重點**：三句話記住「降息與債價」判斷步驟（看商品是否固定利率且無贖回 $\rightarrow$ 看該天期殖利率是否真的下滑 $\rightarrow$ 用存續期間估算波動幅度）；列出本次引用之五大權威機構與 14 篇 Wiki 總覽。
- **綁定證據卡**：`cards/card-02-coupon-vs-yield.md`、`cards/card-04-duration-and-risk.md`、`cards/card-07-why-rate-cuts-exceptions.md`
- **溯源 Wiki**：`wiki/index.md`、`wiki/sources.md`、`wiki/concepts/duration.md`、`wiki/mechanisms/why-rate-cuts-may-not-lift-all-bonds.md`
- **版面設計**：三步驟決策流程＋完整來源溯源清單。
