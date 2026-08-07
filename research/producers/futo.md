# FUTO

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない。**
> **928 レコードの export 全体を機械走査し、`producer` 完全一致（`Futo`）0 件、
> レコード全文（JSON 全体）への部分一致でも文字列 `futo` は 0 件であることを実測した。OBP は 2 行。
> すなわち 2 行とも canonical の「欠落（gap）」である。**
> ⚠️ **`futo` は 4 文字の短いトークンであり、部分一致の偽陽性を警戒したが、実測値は 0 だった。
> Batch 12 が測定した「`producer='Bordeaux'` のヴィンテージ・ガイド参照レコード約 130 件」型のノイズは、本件では発生していない。**
> 🔒 **gap は conflict ではない（`CDX-23`・Abreu / Darioush 先例）。canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.futoestate.com` 本体・同ドメインから直リンクされる公式ボトル画像）
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料** —— 🔴 **本書では 2 系統。①公式ボトル画像（`s3.amazonaws.com/efcheckout/futowines/`）
>    ②🔴 **現行サイトから削除された旧・生産者頁**（Internet Archive 経由で取得した `futoestate.com` 自身の過去版）。
>    後者は本ドシエで最も価値の高い一次データを含む（後述）**
> `🏛` **公的登録簿／規制一次資料** —— **eCFR 27 CFR §4.23・§4.25・§4.26・§9.117・§9.134（`ecfr.gov`）／
>    Fish Friendly Farming 公認農場名簿／Napa Green 会員名簿／Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: **`https://www.futoestate.com/`**
> 走査元: **`robots.txt` → 現行サイトの全内部リンク 12 本を機械列挙し、実体のある 9 頁をすべて取得した。**
> 🔴 **`sitemap.xml` は HTTP 200 だが本文が空（0 バイト）。`sitemap_index.xml` は HTML を返すソフト 404。
> すなわちこのサイトには機械可読なサイトマップが実質存在しない。列挙はリンク走査で行った。**
> 🔴 **`robots.txt` 全文は 5 行：`# www.robotstxt.org/` ／ `# Allow crawling of all content` ／ `User-agent: *` ／ `Disallow:`（空＝全許可）。
> ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件。**
> **（Batch 15 Ultramarine の ClaudeBot 名指し拒否、Batch 14 Turley の `robots.txt` 内購入指示のいずれも、ここでは再発していない。）**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— フロントラベルには「文字」がほとんど無い。`CDX-15` の第 5 の解である。**
>
> 📄 🔴 **蔵の公式ボトル画像 4 点を 1400px に展開して実読した。フロントラベルの構成は次のとおりである。**
>
> | ボトル | ラベル実読（すべて） |
> |---|---|
> | 🔴 **FUTO 5500（Stags Leap District）** | 🔴 **銅／ブロンズ色の金属板 2 枚。左の板に**ヴィンテージ下 2 桁のみ**（`12` / `21`）。右の板は「F」を象った打ち抜き意匠で、その下に `FUTO`（小さなスモールキャップ）。**それ以外の文字は 1 字も無い** |
> | 🔴 **FUTO Oakville Estate Cabernet Sauvignon** | 🔴 **銀／スチール色の金属板 2 枚。左の板に `19` / `21`。右の板に「F」意匠 ＋ `FUTO`。**それ以外の文字は 1 字も無い** |
>
> 🔴 **すなわちフロントラベルに存在する語は `FUTO` ただ 1 語と、2 桁の数字だけである。**
> 🔴 **`Estate` も `5500` も `Oakville` も `Stags Leap District` も `Cabernet Sauvignon` も `Napa Valley` も、
> フロントラベルには印字されていない。**
> 🔴🔴 **そして 2 本を区別しているのは**金属の色**である —— 5500 は銅色、Oakville は銀色。
> 同一ヴィンテージ（2021）の 2 本を並べて実読して確定した。書体・レイアウト・文字列は完全に同一で、差は色だけである。**
>
> → 🔴 **`CDX-15` / NEXT_ACTIONS `3f-10` の第 5 の解。過去 4 件はいずれも「ラベルに `Estate` があるか無いか」で決着したが、
> 本件は**ラベルに製品名の語彙が一切存在しない**という別の型である。**
>
> | 先例 | `Estate` / レンジ語の正体 |
> |---|---|
> | **Ridge** | `Estate` は実在のフロントラベル表示だった（メニューが正しい） |
> | **Turley** | `Estate` はカテゴリ語ではなく、ラベルに `TURLEY ESTATE` と印字されていた |
> | **Darioush** | `Signature` は**レンジ名**で、3 本のフロントラベルのいずれにも無かった |
> | **Chappellet** | `Signature` は正式な製品名だが、語はラベルに無かった |
> | 🔴 **FUTO（本件）** | 🔴 **フロントラベルに製品名の語彙が**何も無い**。`Estate` の有無を問う以前に、産地も品種も生産者名以外の文字が存在しない** |
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— `Estate` はキュヴェ名でもカテゴリ語でもなく、「敷地名の後半分」である。しかも公的登録簿が独立にそれを裏づけた。**
>
> ✅ **蔵自身の製品名は `FUTO Oakville Estate Cabernet Sauvignon` ／ `FUTO 5500 Stags Leap District Estate Cabernet Sauvignon`。**
> 🔴 **`Estate` は単独で立つ語ではなく、`Oakville Estate` ／ `5500 ... Estate` という**敷地の固有名**の後半である。**
> 🏛 🔴 **決定的な裏づけ：Fish Friendly Farming 公認農場名簿が、FUTO の 2 つの農場を
> **`Futo Wines - Oakville Estate`** と **`Futo Wines - Stags Leap Estate`** として登録している。
> 生産者のウェブサイトとは独立した第三者の公的名簿が、`Estate` を**敷地名の一部**として記録している。**
> 🔴 **さらに蔵は散文でも敷地を `the 5500 Estate`（「the site-specific characters of the 5500 Estate」「our 5500 Estate」
> 「the highest plantings of the 5500 Estate」）と呼ぶ。すなわち `5500 Estate` は**畑の名前**であって、ワインの名前ではない。**
>
> → 🔴 **OBP 行 1 の `'5500 Estate,'` は「蔵が畑を指すのに使う名称」を、ワイン名の位置に置いたものである。誤りではないが、指示対象がずれている。**
> → 🔴 **OBP 行 2 の `'Estate,'` は `Oakville Estate` という複合名を分断し、`Oakville` を appellation 側に、`Estate` を label 側に割り振った結果である。**
> → §Important Cuvées・§Canonical Conflict ③
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— 生産者の一次データの大半が、生産者自身のサイトから「削除済み」である。`CDX-30` の第 3 の形。**
>
> 🔴 **現行サイト（2026-08-07 取得、生産者テキスト計 123,180 字）を機械検索した結果、次がすべて **0 件** である：**
> **`cases` ／ `barrel`（樽熟の意味では 0）／`months` ／`new French oak` ／ `pH` ／ `abv` ／ `brix` ／ `titratable` ／
> `harvest date` ／ `bottled on` ／ `tons per acre` ／ 価格（`$` ＋ 数字）。**
> 🔴 **PDF は 1 件も存在しない。テクニカルシートというものが、この蔵には無い。**
>
> 📄 🔴 **ところが Internet Archive 経由で取得した**同じ生産者の旧頁**（`futoestate.com/futo-5500/`・`/futo-oakville/`）は、
> 各ヴィンテージについて **生産ケース数と瓶詰月**を明記している。テイスティングノートの本文は現行サイトと**逐語で同一**である。**
>
> | | 📄 旧・生産者頁（Archive） | ✅ 現行・生産者頁 |
> |---|---|---|
> | **テイスティングノート** | **同一（逐語）** | **同一（逐語）** |
> | **組成（%）** | **有り** | **有り** |
> | 🔴 **生産ケース数** | 🔴 **有り** | 🔴 **削除されている** |
> | 🔴 **瓶詰月** | 🔴 **有り** | 🔴 **削除されている** |
>
> 🔴 **すなわち現行サイトだけを読むパイプラインは、この蔵について生産量を「非公表」と判定する。実際には生産者自身が公表していた。**
> 🔴 **Batch 16 Darioush の `CDX-30` は「PDF の不可視レイヤー」、Batch 17 Cheval Blanc は「無日付の総論頁 対 日付つきヴィンテージ頁」だった。
> 本件は第 3 の形 —— **同一 URL の時間軸上での内容欠落**である。生産者資料は「現在の版」だけでは完全ではない。**
> → §Canonical Conflict ⑤
>
> ---
>
> ⚠️ 🔴 **到達できなかった最重要事項：TTB Public COLA Registry は CAPTCHA に阻まれた。**
> 🏛 🔴 **`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（brand `FUTO`）は HTTP 200 を返すが、本文は
> F5/Shape 系のボット防御（`bobcmn` トークン ＋ `What code is in the image?` ＋ `Your support ID is: ...`）である。**
> 🔒 **本調査は回避を一切試みていない（本バッチの姉妹エージェントも同じ壁に当たっている）。**
> 🔴 **したがって本書は「COLA は**取得できなかった**」と記録する。「**登録が無い**」ではない。**
> 🔴 **この結果、法人名・連邦許可番号・licensed premises の street address・`Estate Bottled` 表示の有無が、いずれも未確定のまま残った。**

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Futo`** |
| 🔴 **本書が採る表記** | 🔴 **`FUTO`** —— **理由は 1 つだけ：ボトルに印字されている唯一の形だからである。**📄 **公式ボトル画像 4 点すべてで、金属板に `FUTO`（スモールキャップ）と実読した** |
| 🔴 **公式表記が 3 つ併存する** | 🔴 **蔵は自らを 3 通りに名乗る。どれも「正しい」**<br>✅ **① `FUTO`** —— ボトルのワードマーク。**物理的な唯一の表示**<br>✅ **② `FUTO Estate`** —— サイトの `company_name` 設定値、`og:site_name`、フッターの `© Futo Estate`、`/terms/` の「the website for FUTO Estate」<br>🏛 📄 **③ `Futo Wines`** —— **Fish Friendly Farming 公認農場名簿の登録名**（`Futo Wines - Oakville Estate` / `Futo Wines - Stags Leap Estate`）。同じ語が `futowines.com` ドメインと、画像配信 S3 バケット `efcheckout/futowines` にも現れる<br>⚠️ **蔵はこの 3 者の関係を説明していない** |
| 🔴 **法人名** | ⚠️ 🔴 **未確定。**🔴 **蔵のサイト設定にある `legal_entity` フィールドは**空文字列**である（実測）。`/terms/` も「The terms "FUTO Estate," "https://www.futoestate.com," "us" or "we" refer to the owner of this website」と書くのみで、法人を名指ししない**<br>🔴 **TTB COLA が CAPTCHA、CA SOS `bizfileonline.sos.ca.gov` が Incapsula `403`、CA ABC の照会 API が到達不能。**🔒 **いずれも回避を試みていない**<br>🔴 **Darioush で成立した「TTB が法人名を直接返す」経路が、本件では塞がっている** |
| 🔴 **創業者** | 📄 🔴 **`Tom Futo` と `Kyle Futo`。**「**Futo Wines began in 2002 when Tom and Kyle Futo purchased Oakford Vineyards.**」（**Archive 版 `/about/`、2020-10-21 取得**）<br>🔴🔴 **現行サイトは創業者を 1 人も名指ししない。**現行の `/wines/` Chapter One は「FUTO Estate began in 2002 with the purchase of Oakford Vineyards」と、**主語を蔵に置き換えている**<br>🔴 **すなわち `FUTO` は**家名**である。ブランド名が創業家の姓であることは、旧頁でしか確認できない** |
| 🔴 **現・体制** | ✅ 🔴 **`Jason Exposto`（head winemaker ＋ 栽培責任者）。**蔵が名指しする唯一の現職者である<br>⚠️ 🔴 **`/people/`（「People. Wine doesn't make itself.」）には**人名が 1 つも書かれていない**。頁は散文と動画のみで構成され、HTML 本文に固有名は 0 件（実測）。**チーム一覧というものが存在しない** |
| 🔴 **過去に関与した人物**（蔵が `/wines/` で名指し） | ✅ **`David Abreu`（栽培。Oakford 期から継続）／`Mark Aubert`（founding winemaker、2004 就任）／`Howard Backen`（ワイナリー設計）**<br>✅ **Oakford Vineyards 期の醸造：`Bob Levy`・`Heidi Barrett`・`Marco DiGiulio`** |
| 🔴 **所在（公表されている唯一の住所）** | ✅ 🔴 **`P.O. Box 410, Oakville, CA 94562 USA` ／ `707-944-9333` ／ `info@futoestate.com`**<br>🔴🔴 **私書箱である。蔵は取得した全資料（現行 123,180 字 ＋ 旧頁 6 件）のどこにも**街路住所を 1 度も印字していない**。`Silverado` の出現は **0 件**（実測）** |
| 🔴 **canonical id** | 🔍 🔴 **無し（0 件）。**`producer` 完全一致 0・レコード全文の部分一致（`futo`）も 0 |
| 🏛 **ドメイン** | 🏛 **`FUTOESTATE.COM` —— Verisign RDAP：登録 `2005-12-02`／満了 `2027-12-02`／最終更新 `2022-11-16`。NS は `NS45.DOMAINCONTROL.COM` / `NS46.DOMAINCONTROL.COM`**<br>🔴 **21 年の継続登録。初リリース（2004）の翌年に取得されている** |

### 🔴 ドメインの「1 文字トラップ」検査 —— **Batch 6–9 の `themascotwine.com` 型とは逆の結果が出た**

🏛 🔴 **`futowine.com` / `futovineyards.com` / `futowinery.com` を RDAP で probe した結果、3 件とも `200`（登録済み）である。**
🔴 **しかし登録日は**3 件とも `2005-12-02T19:02:01Z`** —— `futoestate.com` と**秒単位で同一**であり、
ネームサーバも `NS45/NS46.DOMAINCONTROL.COM` で**完全に一致**する。**
🔴 **`futowines.com`（2006-09-08 登録・NS59/NS60）は、アクセスすると `/pages/404.html` 上の JS で
`http://www.futoestate.com` へリダイレクトする。**
→ 🔴 **これは第三者によるなりすまし取得ではなく、**蔵自身による防衛的一括登録**である。**
→ 🔴 **`themascotwine.com` 型の罠（本物は `mascotwine.com`）の**逆の型**であり、真正性を**強める**方向に働く所見である。**

---

## Overview

✅ **アメリカ、カリフォルニア州ナパ・ヴァレー。**
📄 **2002 年に Tom Futo と Kyle Futo が Oakford Vineyards を購入して始まった。**
✅ **蔵は谷を挟んだ**2 つの敷地**を持つ —— 西側の丘陵にある Oakville の敷地と、
東側の岩がちな斜面にある Stags Leap District の敷地（蔵が `5500 Estate` と呼ぶ）。**

✅ 🔴 **蔵の自己規定は `/vineyards/` の 2 文に尽きる。**
✅ **「**Only 28 of FUTO's 198 total acres are cultivated. The majority of the land remains in its natural state of forest or rocky ridge,
where the incumbent ecosystem provides viticultural benefits only unspoiled nature can render.**」**
✅ **「**FUTO dwells on two properties. One is tucked into the western foothills in Oakville, the other lies across the valley on the
rocky slopes of Stags Leap District.**」**
🔴 **198 エーカーのうち 28 エーカーしか植えていない（14.1%）。これは蔵が自ら前面に出す数字である。**

✅ **醸造の思想は `/winery/` の 1 文：「**FUTO wine is the purest expression of our vineyards. In that spirit, the winery serves as a haven
where the freshly harvested fruit is transformed and protected on its journey into wine.**」**
📄 **Jason Exposto の言（Archive 版 `/winemaking/`）：「**With the pedigree of our vineyards, the caliber of our farming, and Napa Valley's
climate, I find myself using more restraint than influence in my winemaking.**」**

### 🔴 製品体系 —— 蔵は自らの歴史を「3 つの章」に区切って提示する

✅ 🔴 **`/wines/` は製品一覧ではなく、`The Estate: Today (2021–Present)` / `Chapter Two (2012–2020)` / `Chapter One (2002–2011)` の
3 章立ての年代記である。章ごとにラインナップが違う。**

| 章 | ワイン | 備考 |
|---|---|---|
| 🔴 **Chapter One（2002–2011）** | **FUTO Oakville Estate Red Wine**（2004–）／**FUTO OV**（2005–） | ✅ **`OV` は買収前の `Oakford Vineyards` への献名。初リリースは 2004 年** |
| 🔴 **Chapter Two（2012–2020）** | 🔴 **FUTO Oakville Estate Red Wine**（–2018）／🔴 **FUTO Oakville Estate Cabernet Sauvignon**（2019–）／🔴 **FUTO 5500 Stags Leap District Estate Cabernet Sauvignon**（2012–）／**FUTO OV\|SL**（2012–2019）／**FUTO Blanc**（2018–） | 🔴 **OBP の 2 行はどちらもこの章に属する** |
| **The Estate: Today（2021–）** | **FUTO Oakville Estate Cabernet Sauvignon ／ FUTO 5500 ／ FUTO Blanc ／ FUTO CFX Estate Red Wine ／ FUTO SETA Red ／ FUTO SETA Sauvignon Blanc** | ✅ **2021 に `CFX` と `SETA` が新設。`OV\|SL` は 2019 で終了** |

🔴 **ここが本ドシエで実務上もっとも効く点である —— OBP の 2 行は「現行ラインナップ」ではなく、
蔵が自ら「前の章」と位置づける期間の製品である。**

🔍 **THÉSEUS における状態は「2 行に対して 0 レコード」。canonical はこの蔵をまったく知らない。**

---

## History

⚠️ 🔴 **前置き。本節には、蔵の**2 つの版**が食い違う箇所がある。**
🔴 **現行 `/wines/` の 3 章立て年代記（2026 年時点）と、📄 Archive 版 `/about/`（2020-10-21 取得）が、
同じ出来事について異なる数値を書いている。本書はどちらも採らず、両方を併記する。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **2002** | 🔴 **創業。`Oakford Vineyards` を購入。**<br>📄 **「Futo Wines began in 2002 when **Tom and Kyle Futo** purchased Oakford Vineyards. Oakford, a **40 acre** property with **7 acres** of vineyard, had been **established in the 80's**」**<br>✅ **現行版は「a compact but auspiciously situated property in the western foothills above Oakville, comprising **forty acres** of varied terrain with approximately **seven acres** of planted vines」（創業者名は無し）** | 📄 **Archive `/about/`**<br>✅ **`/wines/` Chapter One** |
| ⚠️ 🔴 **2002–2004** | ⚠️ 🔴 **隣接地の取得。**🔴 **両版が食い違う：**<br>📄 **Archive 版「In **2004**, an adjoining **117 acre** parcel was added to the property, of which **6 acres** were planted」**<br>✅ **現行版「**Before ever releasing a wine**, FUTO purchased an adjoining **120 acres** planting around **seven** of them to Cabernet Franc, Cabernet Sauvignon, and Petit Verdot」**<br>🔴 **面積が 3 エーカー、植栽が 1 エーカー、取得時期の表現が食い違う** | 📄 ✅ **両版** |
| **2004** | ✅ **`Mark Aubert` を founding winemaker として採用。**✅ **初のエステートワインをリリース（`FUTO Oakville Estate Red Wine` 2004、72% CS / 28% Merlot）** | ✅ **`/wines/`** |
| **2005** | ✅ **`OV` を導入（Oakford Vineyards への献名）** | ✅ **`/wines/`** |
| 🔴 **2007–2009** | 🔴 **ワイナリーの建設。**✅ **「**FUTO's winery was designed by architect Howard Backen and constructed under his supervision at the **Oakville property** from 2007 to 2009**」**<br>🔴🔴 **「at the Oakville property」——**醸造所が Oakville 側にあることの明示**。§Winemaking の法的論点はここに懸かる** | ✅ **`/winery/`** |
| **2008** | ✅ **新ワイナリーで初の収穫を処理。**✅ **`Jason Exposto` を assistant winemaker として採用** | ✅ **`/wines/` `/winery/`** |
| ⚠️ **2009 / 2010** | ⚠️ 🔴 **Exposto が醸造の全責任を引き継ぐ。両版が食い違う：**<br>✅ **現行版「He took over full-time winemaking duties in **November of 2009**」**<br>📄 **Archive 版「**By 2010**, full winemaking responsibilities were handed to Jason」** | ✅ 📄 **両版** |
| **2011** | ✅ **Exposto が栽培の責任も引き継ぐ** | ✅ **`/wines/`** |
| ⚠️ 🔴 **2011 年末** | 🔴 **Stags Leap District の敷地を取得。**<br>✅ **現行版「**On the last day of 2011** after a six-year search, FUTO purchased an estate in the Stag's Leap appellation」**<br>📄 **Archive 版「**Late in 2011**, the Futos completed the purchase of a property in the eastern hills of Stags Leap District. This **40 acre** property included a **9 acre** Cabernet vineyard planted in **1986**」**<br>⚠️ 🔴 **現行版は「**ten acres** of vines planted in the **mid-eighties**」と書く。9 対 10 エーカー、1986 対 mid-eighties で食い違う**<br>🔴 **敷地面積 `40 acres` は Archive 版にしかない** | ✅ 📄 **両版** |
| **2012** | ✅ **`5500` の初ヴィンテージ。**✅ **`OV\|SL` を導入** | ✅ **`/wines/`** |
| 🔴 **2015** | 🔴 **5500 に 4 エーカーを追加植栽。**✅ **「on the crushed bedrock of an upper knoll with a **south-eastern exposure**, a significant detail considering Stags Leap's overall western-facing orientation. The majority ... Cabernet Sauvignon (**2.8 acres**), but a portion ... Sauvignon Blanc (**1.2 acres**)」** | ✅ **`/wines/`** |
| **2018** | ✅ **初の Sauvignon Blanc（`FUTO Blanc`）。5500 の新植区画から** | ✅ **`/wines/`** |
| 🔴 **2019** | 🔴🔴 **「**The 2019 vintage marked the first time the FUTO Estate from Oakville was 100% Cabernet Sauvignon**, which remains today, as well as the last vintage of OV\|SL.」**<br>🔴 **OBP 行 2 はまさにこの年である。§Important Cuvées 参照** | ✅ **`/wines/`** |
| **2021** | ✅ **`CFX`（Cabernet Franc 主体）と `SETA`（白・赤）を導入。**✅ **Exposto は「his thirteenth year and his twelfth as head winemaker」** | ✅ **`/wines/`** |

⚠️ 🔴 **面積の突き合わせ（本書の算術であり、蔵の記述ではない）：**
🔴 **現行版の数字（Oakville 7＋7 ＋ 5500 10＋4 ＝ **28**）は、蔵が `/vineyards/` で言う「28 acres cultivated」と**正確に一致する**。**
🔴 **Archive 版の数字（7＋6 ＋ 9＋4 ＝ 26）は一致しない。**
→ 🔴 **したがって「栽培面積」については現行版が内的に整合している。**
⚠️ 🔴 **一方、総面積 198 エーカーはどちらの版とも正確には一致しない（40＋120＋40 ＝ 200、40＋117＋40 ＝ 197）。
蔵は総面積の内訳を公表していない。本書はこの差を埋めない。**

---

## Location

| | |
|---|---|
| **Country** | **United States**（California） |
| **Region** | **Napa Valley**（🔍 canonical の USA 79 件はすべて `region = 'California'`。昇格時はこの慣行に従うことになる） |
| 🔴 **敷地** | ✅ 🔴 **2 か所。谷を挟んで向かい合う**<br>✅ **① `Oakville Estate` —— Oakville AVA、西側の丘陵**<br>✅ **② `5500 Estate` —— Stags Leap District AVA、東側の岩がちな斜面** |
| 🔴 **醸造所の所在** | ✅ 🔴 **Oakville 側のみ。**「**constructed under his supervision at the Oakville property from 2007 to 2009**」<br>🔴 **蔵は Stags Leap District 側に醸造設備があるとは 1 度も書いていない** |
| ⚠️ 🔴 **街路住所** | ⚠️ 🔴 **公表されていない。**私書箱（`P.O. Box 410, Oakville, CA 94562`）のみ |

### 🔴 敷地の詳細（📄 **Archive 版の畑頁が、現行サイトより遥かに詳しい**）

| | 🔴 **Oakville Estate** | 🔴 **5500 Estate（Stags Leap District）** |
|---|---|---|
| 🔴 **位置** | 📄 **「the western foothills of the Oakville appellation」** | 📄 **「In the **Southeast corner** of the Stags Leap District」**<br>📄 **Archive `/about/`：「the **eastern hills** of Stags Leap District」** |
| 🔴 **由来** | 📄 **旧 `Oakford Vineyards`（80 年代創設）＋ 隣接地** | 📄 🔴 **「located on the site of what was once a **rock quarry**」**<br>✅ **2018 年の 5500 は「Comprised of the **three quarry parcels** at the 5500 vineyard」** |
| 🔴 **土壌** | 📄 **「decomposed **sandstone and shale** from ancient uplifted seabed」** | 📄 🔴 **「There is **little topsoil** and the vines grow from shattered **rhyolitic tuff**, a type of rock consisting of consolidated volcanic ash」** |
| 🔴 **標高** | 📄 **250–500 ft** | 📄 **150–300 ft** |
| 🔴 **区画構成** | 📄 🔴 **「**six separate vineyard sites** that span more than **half a mile** along the hillside. **25 distinct vineyard blocks** are planted according to the topography, soil and microclimate」** | 📄 **「steep **terraced** hillsides」**<br>✅ **「the three quarry parcels」** |
| 🔴 **植栽年** | ⚠️ **Oakford 分は「80 年代」まで。新植分は 2002–2004 頃（版により食い違う）** | 📄 **1986（Archive）／✅ mid-eighties（現行）**<br>✅ **＋ 2015 年に 4 acres 追加** |
| 🔴 **品種** | 📄 **「**Cabernet Sauvignon is the predominating varietal**, of which, several selections are planted. In addition, Cabernet Franc, Petit Verdot, and Merlot」** | ✅ **Cabernet Sauvignon 主体 ＋ Merlot ＋（2015 植栽の）Sauvignon Blanc 1.2 acres** |
| 🔴 **向き・気候** | ⚠️ **未公表** | 📄 🔴 **「with a **western exposition**, there is sunshine long into the evening」「cool foggy mornings」**<br>✅ **2015 植栽分のみ south-eastern exposure（蔵が「significant detail」と明示）** |
| **栽培面積** | ✅ **約 14 acres**（7 ＋ 7、現行版） | ✅ **14 acres**（10 ＋ 4、現行版） |

🏛 🔴 **公的な地理的裏づけ：Fish Friendly Farming 名簿は 2 敷地を**別々の流域**に登録している ——
`Futo Wines - Oakville Estate` は **Middle Napa River**、`Futo Wines - Stags Leap Estate` は **Lower Napa River**。
生産者資料から独立に、2 敷地が別の場所にあることが確認できる。**

### 🏛 AVA の法的同定（**eCFR 27 CFR Part 9 を構造 API で機械列挙し、288 節から該当 2 節を特定した**）

| 条文 | 逐語（eCFR `2026-08-01` 版） |
|---|---|
| 🏛 🔴 **§9.117 Stags Leap District** | **「The name of the viticultural area described in this section is "**Stags Leap District**."」**<br>🔴 **「The Stags Leap District viticultural area is located in Napa County, California, **within the Napa Valley viticultural area**」**<br>🔴 **境界は `Silverado Trail` と `Yountville Cross Road`、および 400 ft 等高線で画される** |
| 🏛 **§9.134 Oakville** | **「The name of the viticultural area described in this section is "**Oakville**."」**<br>**「The Oakville viticultural area is located in Napa County in the State of California」。境界は `Silverado Trail` × `Skellenger Lane` から起こされる** |

🔴 **法定名は `Stags Leap District`（アポストロフィ無し）である。**
⚠️ 🔴 **ところが蔵は散文で `the Stag's Leap appellation` / `the Stag's Leap property`（アポストロフィ有り）と繰り返し書く。**
🔴 **ワイン名では `Stags Leap District`（法定形）を使うので、蔵は使い分けている。**
🔴 **`Stag's Leap`（アポストロフィ有り）は別の生産者の商標（Stag's Leap Wine Cellars ／ Stags' Leap Winery）と混同されやすい。
卓上ではこの区別を守る。** → §Staff Notes ⚠️ ⑤

❓ **公表されていない**: 街路住所、総面積 198 エーカーの敷地別内訳、植栽密度、台木、クローン（「several selections」まで）、
剪定方式、収量、灌漑の有無、5500 の追加 4 エーカー以外の区画別データ、2 敷地間の距離。

---

## Farming

### 🔴 蔵の主張 —— **ほとんど何も主張していない**

📄 **Archive 版 `/farming/` の全文（これが蔵の農法に関する記述のすべてである）：**
📄 **「**We believe the pinnacle of wine quality comes from hand farming hillside vineyards. The extra effort it takes is justified at
every harvest. Today our vineyard management is 100% in-house, we feel this is the best way to not only achieve consistency but
to also improve with every vintage.**」**
🔴 **現行サイトに `/farming/` 頁は存在しない。削除されている。**
✅ **現行サイトで農法に触れるのは `/vineyards/` の「rigorous hillside viticulture」と、
「The majority of the land remains in its natural state of forest or rocky ridge, where the incumbent ecosystem provides
viticultural benefits only unspoiled nature can render」の 2 か所だけである。**

### 🔴 認証の主張は **0 件** である（機械検索で証明）

🔴 **取得した生産者資料の全文（現行 123,180 字）に対し次を機械検索して、**すべて 0 件**である：**
**`organic` ／ `biodynam` ／ `Demeter` ／ `Napa Green` ／ `Fish Friendly` ／ `sustainab` ／ `certif` ／ `regenerat` ／
`irrigat` ／ `dry-farm` ／ `rootstock`。**
🔴 **この蔵は認証を 1 つも名乗っていない。**

### 🏛 🔴 公的登録簿による照合 —— **Darioush の**逆**の結果が出た**

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Fish Friendly Farming 公認農場名簿** | 🔴🔴 **FUTO の**2 敷地とも登録されている**。**<br>🔴 **`Futo Wines - Oakville Estate`（Related Watershed: **Middle Napa River**）**<br>🔴 **`Futo Wines - Stags Leap Estate`（Related Watershed: **Lower Napa River**）**<br>🔴 **陽性対照：Lower Napa River 頁は 283 行、Middle Napa River 頁は 309 行の農場行を完全に返す。かつ `Futo Wines - Stags Leap Estate` は名簿上 `Frisinger Winery` と `Gabrielle Collection` の**間**に、`Futo Wines - Oakville Estate` は `Galleron Ranch` の直前に位置しており、**アルファベット順の正しい位置に現れている**。取得は完全である**<br>🔴🔴 **すなわち蔵は認証を**持っているのに名乗っていない**。**<br>🔴 **Batch 16 Darioush は「全畑が Fish Friendly」と総論で**主張し**、名簿がそれを**両方向に否定**した。本件は正反対で、**主張ゼロ・登録あり**である。FFF 照合は Napa 生産者について両方向に効くことが確認された** |
| 🏛 **Napa Green 会員名簿**<br>`napagreen.org/wp-sitemap-posts-members-1.xml` | **会員頁 164 件を機械列挙。`futo` は 0 件。**<br>**陽性対照：`accendo-cellars` `adamvs` `alpha-omega-winery` `amici-cellars` `antinori-napa-valley` `artesa` … と ABC 順に完全解決する**<br>→ ✅ **Napa Green の会員ではない。蔵も名乗っていない。両者は整合する** |
| 🏛 ⚠️ **USDA Organic INTEGRITY / CCOF** | ⚠️ **照会していない。**🔴 **蔵は `organic` を 1 度も書いておらず、照合すべき主張が存在しないため**（Darioush では「certified organic since 2006」という主張があったので照合の必要が生じた） |

### 🔴 したがって本書の立場

🔴 **言ってよい：「畑仕事はすべて手作業で、畑の管理は 100% 自社で行うと蔵が書いています。
198 エーカーの敷地のうち、植えているのは 28 エーカーだけです。残りは森と岩の尾根のまま置いています。
2 つの敷地はどちらも Fish Friendly Farming の認証農場として公的名簿に登録されています。」**
🔴 **言わない：「オーガニックです」「ビオディナミです」「サステナブル認証です」——
蔵はこれらを 1 度も名乗っておらず、本書も確認していない。** → §Staff Notes ⚠️ ④

❓ **公表されていない**: 有機・ビオディナミの有無、被覆作物、堆肥、耕起、灌漑、収量、
Fish Friendly Farming 認証の取得年と認証番号（名簿は農場名と流域しか返さない）。

---

## Winemaking

### 🔴 まず、この蔵が **公表していないもの** を確定する

🔴 **取得した生産者資料の全文を機械検索した結果、次はすべて **0 件** である：**

| 項目 | 現行サイト | 📄 Archive 版旧頁 |
|---|---|---|
| 🔴 **樽（新樽比率・樽熟月数・製樽業者）** | 🔴 **0 件**（`months` 0・`new French oak` 0・樽熟の意味の `barrel` 0） | 🔴 **0 件** |
| 🔴 **発酵容器・醸造手順** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **アルコール度数 / pH / TA / Brix** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **収穫日 / 収量** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **蔵元価格** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **テクニカルシート PDF** | 🔴 **サイト全体で PDF 参照 0 件** | 🔴 **0 件** |

🔴 **すなわち FUTO には「ファクトシート」というものが存在しない。**
🔴 **Batch 16 Darioush が OBP 3 行ちょうどに per-vintage PDF を持っていたのとは正反対の状況である。**
🔴 **蔵が per-vintage で公表するのは **①ブレンド比率 ②テイスティングノート** の 2 つだけ。
そして 📄 **旧頁のみ** が **③生産ケース数 ④瓶詰月** を加える。**

⚠️ **唯一の例外：2024 SETA Sauvignon Blanc について「**Barrel fermented and aged sur lie**」と書く 1 か所のみ。
OBP の 2 本には該当しない。**

### 🔴 📄 OBP 2 本の per-vintage データ（**確定できたものだけを並べる**）

| 項目 | 🔴 **2018 FUTO 5500 Stags Leap District Estate Cabernet Sauvignon** | 🔴 **2019 FUTO Oakville Estate Cabernet Sauvignon** |
|---|---|---|
| 🔴 **蔵の正式名** | ✅ **`FUTO 5500 Stags Leap District Estate Cabernet Sauvignon`** | ✅ **`FUTO Oakville Estate Cabernet Sauvignon`** |
| 🔴 **組成** | ✅ 📄 🔴 **92% Cabernet Sauvignon, 8% Merlot**（現行・旧頁とも一致） | ✅ 📄 🔴 **100% Cabernet Sauvignon**（現行・旧頁とも一致） |
| 🔴 **生産量** | 📄 🔴 **447 ケース** | 📄 🔴 **485 ケース** |
| 🔴 **瓶詰** | 📄 🔴 **2020 年 7 月** | 📄 🔴 **2021 年 4 月** |
| 🔴 **区画** | ✅ 🔴 **「Comprised of the **three quarry parcels** at the 5500 vineyard」** | ⚠️ **未公表**（Oakville Estate 全体としか書かれない） |
| 🔴 **産地表示** | ✅ **`Stags Leap District`**（🏛 §9.117） | ✅ **`Oakville`**（🏛 §9.134） |
| ⚠️ **樽・発酵・熟成** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **分析値** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **蔵元価格** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| 🔍 **OBP 価格** | 🔍 **$1,760** | 🔍 **$2,160** |

🔴 **蔵元価格が非公表のため、Darioush で示せたような倍率は本件では算出できない。**

### 🏛 🔴 27 CFR との照合（**eCFR から条文を実取得して当てはめた**）

| 条文 | 逐語（eCFR `2026-08-01` 版） | 2 本への当てはめ |
|---|---|---|
| 🏛 **§4.23(a)** | 「**The names of one or more grape varieties may be used as the type designation of a grape wine only if the wine is also labeled with an appellation of origin as defined in § 4.25.**」 | 🔴 **2 本とも品種名を型式表示に使うため、産地表示が**法的に義務**である。**<br>🔴 **すなわちメニューが `Stags Leap District Cabernet Sauvignon` / `Oakville Cabernet Sauvignon` と AVA ＋ 品種を並べているのは、「メニューが産地を足した」のではなく、**法が両方を要求している**からである** |
| 🏛 🔴 **§4.23(b)** | 「**the name of a single grape variety may be used as the type designation if not less than 75 percent of the wine is derived from grapes of that variety, the entire 75 percent of which was grown in the labeled appellation of origin area.**」 | 🔴 **2018 5500 ＝ **92%** ✅（下限に対し 17 ポイントの余裕）**<br>🔴 **2019 Oakville ＝ **100%** ✅**<br>🔴 **どちらも適法。メニューの `Cabernet Sauvignon` は 2 本とも支持される** |
| 🏛 🔴 **§4.25(e)(3)(ii)** | 「**Not less than 85 percent of the wine is derived from grapes grown within the boundaries of the viticultural area.**」 | 🔴 **2 本とも**単一敷地のエステートワイン**として提示されており、蔵は他所からの購入果実に一切言及しない。整合する**<br>⚠️ **ただし蔵は産地構成比を公表しないため、85% 基準の充足を独立に検証することはできない** |
| 🏛 🔴 **§4.26 Estate bottled** | 「**The term Estate bottled may be used by a bottling winery on a wine label only if the wine is labeled with a viticultural area appellation of origin and the bottling winery: (1) Is located in the labeled viticultural area; (2) grew all of the grapes used to make the wine on land owned or controlled by the winery within the boundaries of the labeled viticultural area; (3) crushed the grapes, fermented the resulting must, and finished, aged, and bottled the wine in a continuous process**」<br>**(d)**「**No term other than Estate bottled may be used on a label to indicate combined growing and bottling conditions.**」 | 🔴🔴 **下の専項を参照** |

### 🔴🔴 §4.26 —— **1 つの醸造所が 2 つの AVA の内側に同時に存在することはできない**

🔴 **事実関係は次のとおりである：**
🔴 **① 蔵の醸造所は Oakville 側にある（✅「constructed ... at the Oakville property from 2007 to 2009」）。**
🔴 **② 蔵は Stags Leap District 側に醸造設備があるとは 1 度も書いていない。**
🔴 **③ §4.26(a)(1) は `Estate bottled` の使用に「bottling winery が表示された AVA の**内側にあること**」を課す。**
🔴 **④ `Oakville` AVA（§9.134）と `Stags Leap District` AVA（§9.117）は、ナパ・ヴァレーを挟んで別々の場所にある。**

→ 🔴🔴 **したがって、**単一の bonded premises しか無いのであれば**、
`Oakville` 表示のワインには `Estate bottled` を使えても、`Stags Leap District` 表示の 5500 には**使えない**。**
🔴 **これは Batch 15 Ultramarine（`Estate bottled` が法的に不可能だった）と同型だが、本件は「**2 本のうち一方だけが不可能**」という非対称形である。**

⚠️ 🔴 **ただし本書は「ラベルが違法である」とは一切主張しない。理由は 3 つある：**
🔴 **(a) 蔵は取得した全資料で `Estate bottled` という語を **1 度も使っていない**（機械検索 0 件）。**
🔴 **(b) ワイン名の `Estate` は `Oakville Estate` / `Stags Leap Estate` という**敷地の固有名の一部**であり（🏛 FFF 名簿が独立に裏づける）、
§4.26 が規制する `Estate bottled` という法定用語とは別物である。**
🔴 **(c) 🔴 決定的に、**フロントラベルに `Estate` の語は印字されていない**（実読済）。裏ラベルは未確認である。**
🔴 **(d) 第二の bonded premises が Stags Leap District 側に存在する可能性を、本書は排除できていない
（🏛 TTB が CAPTCHA で塞がっており、permit を列挙できなかった）。**

→ 🔴 **本書が言えるのはここまで：「蔵は `Estate bottled` を名乗っておらず、フロントラベルにも `Estate` の語は無い。
仮に裏ラベルで名乗るとすれば、5500 については §4.26(a)(1) を満たす第二の醸造所が必要になる」。**
→ 🔴 **これは実ボトルの裏ラベル、または TTB COLA でしか決着しない。** → Open Questions 2

---

## Style

🔴 **この蔵は全ヴィンテージに公式テイスティングノートを付けている。第三者の評は本書では一切使っていない。**
📄 ✅ **以下はすべて蔵自身の逐語。**

### 🔴 2018 FUTO 5500 Stags Leap District Estate Cabernet Sauvignon（**OBP 行 1**）

✅ 📄 **「**Comprised of the three quarry parcels at the 5500 vineyard, this wine perfectly captures this epic site.
Dazzling aromatics of purple florals, crème de cassis, and white rock shimmer with perfect clarity. The palate has a powerful,
layered, symphonic feel and is packed with rich red-plum, black-cherry, and complex savory accents. The long finish is seamless,
profoundly pure and perfectly balanced.**」**

✅ **蔵によるワインの位置づけ（全ヴィンテージ共通の定型句）：「**Reflecting its rocky volcanic hillside origins, the FUTO 5500
Stags Leap District Estate Cabernet Sauvignon is **massively scaled but retains superb purity and energy**. A timeless wine that
resonates with refinement.**」**
📄 **敷地との対応（Archive 版 `/stags-leap/`）：「**The site's particular formulation of soil, temperature, fog, and sunshine results in
a wine that has the unique quality of being **massively scaled but surprising approachable in texture**.**」**
🔴 **2018 のノートだけが「三つの採石場区画」という区画名を出す。全 8 ヴィンテージのうちここだけである。**

### 🔴 2019 FUTO Oakville Estate Cabernet Sauvignon（**OBP 行 2**）

✅ 📄 **「**The 2019 FUTO Oakville reveals an inky purple/blue hue, and a fresh vivid bouquet of creme de cassis, toasted spice,
violets, chocolate, and graphite. On the palate there is an interplay of richness and weightlessness. A multilayered texture,
and purity runs through the core of the wine, fanning out into opulent mineral tinged finish framed by fine tannin and perfume.**」**

✅ **蔵による位置づけ：「**The combination of the inherent quality of our Oakville site and years of meticulous hillside viticulture has
ultimately rendered Cabernet Sauvignon **complete enough to carry our flagship wine on its own**. Powerful, balanced, and complex,
this pure Cabernet Sauvignon expresses the historical and evolving heart of FUTO Estate.**」**
🔴🔴 **この 1 文が 2019 という年の意味を説明している —— それまで Cabernet Franc を大きく入れて支えていた Oakville のワインが、
2019 年に初めて Cabernet Sauvignon 単独で成立した。蔵は `our flagship wine` と呼ぶ。**

### 🔴 2 敷地の対比（蔵自身の言葉。**卓上でそのまま使える唯一の対比**）

✅ **`OV|SL` の解説文より：「**Oakville is **imposing and impressive with its broad-shouldered stature**, while Stags Leap is a
**timeless beauty with classic proportions**. This wine is proof that 1+1 can equal 3.**」**
✅ **2016 `OV|SL` より：「**Oakville contributed much of the **plushness with crystallized purple fruit**, and seemingly endless layers.
While Stags Leap, with its **chiseled florals and complex mineral stain**, lend **poise and finesse**.**」**
🔴 **これは蔵が 2 敷地の性格を直接比較した唯一の記述であり、OBP の 2 本がまさにその 2 敷地の代表である。**

### ⚠️ 2018 / 2019 の作柄について

⚠️ 🔴 **蔵はヴィンテージ・レポートを 1 件も公表していない。**
⚠️ 🔴 **2018 と 2019 について、年の性格に触れる記述は **1 件も無い**（他年には「the cool, extended 2023 harvest」「the cool season」等がある）。**
→ 🔴 **これ以上を語らない。**

⚠️ 🔴 **蔵は Archive 版の畑頁に第三者の評（Robert Parker、Jeannie Cho Lee MW）を、現行の `og:description` に Antonio Galloni の評を掲げているが、
本書はこれらを事実源として一切使っていない。理由は内容ではなく**著作者**である。評は蔵の著作物ではない。**

---

## Important Cuvées

### 🔴🔴 まず論点を決着させる —— `5500 Estate` と `Estate` とは何か

| 検証 | 結果 |
|---|---|
| 🔴 **フロントラベルに印字されているか** | 🔴🔴 **されていない。**📄 **公式ボトル画像 4 点を実読した。ラベルにある文字は `FUTO` と 2 桁のヴィンテージ**だけ**である。`Estate` も `5500` も `Oakville` も `Stags Leap District` も `Cabernet Sauvignon` も無い**<br>🔴 **2 本を区別するのは**金属板の色**（5500 ＝ 銅色 / Oakville ＝ 銀色）** |
| 🏛 **TTB COLA による傍証** | ⚠️ 🔴 **取得できなかった。**CAPTCHA（F5/Shape）に阻まれた。🔒 **回避せず。**🔴 **「登録が無い」ではなく「取得できなかった」である** |
| 🔴 **蔵自身が使う名称は何か** | ✅ **`FUTO Oakville Estate Cabernet Sauvignon` ／ `FUTO 5500 Stags Leap District Estate Cabernet Sauvignon`。**<br>🔴 **`Estate` は単独では現れない。常に敷地名と結合している** |
| 🔴 **`Estate` はキュヴェ名か、カテゴリ語か** | 🔴🔴 **どちらでもない。**「**敷地の固有名の後半**」である<br>🏛 🔴 **決定的証拠：Fish Friendly Farming 公認農場名簿が、この 2 敷地を `Futo Wines - **Oakville Estate**` / `Futo Wines - **Stags Leap Estate**` として登録している。生産者サイトから独立した公的名簿が `Estate` を敷地名の一部として扱っている**<br>✅ **傍証：蔵は散文で `the 5500 Estate`（＝畑）と `the 5500 property` を交換可能に使う** |
| 🔴 **`5500` とは何か** | ✅ **蔵にとっては**敷地の名**であり、かつ**ラベル名**である。「the Stag's Leap property has yielded a profound Cabernet Sauvignon, which is **bottled under the label 5500**」**<br>⚠️ 🔴 **語源は不明。**🔴 **蔵は `5500` の由来を 1 度も説明していない。**🔴 **「Silverado Trail の番地ではないか」という仮説を検証したが、蔵の全資料に `Silverado` の出現は **0 件**、街路住所の印字も 0 件である。TTB（CAPTCHA）・CA SOS（Incapsula 403）・CA ABC（到達不能）がいずれも塞がっており、licensed premises の住所を取れなかった**<br>🔒 🔴 **したがって本書は語源を**未確定のまま残す**。推測で埋めない** → Open Questions 3 |
| 🔴 **判定** | 🔴 **① `Estate` はラベルに印字されておらず、キュヴェ名でもカテゴリ語でもない。敷地固有名 `Oakville Estate` / `Stags Leap Estate` の一部である**<br>🔴 **② `5500` は敷地名かつ蔵が明示するラベル名だが、フロントラベルには印字されていない**<br>🔴 **③ OBP の印字は蔵の語彙に由来しており**捏造ではない**。問題は `_parts` が複合名 `Oakville Estate` を `Estate`（label）と `oakville`（appellation）に**分断している**ことである** |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 2 行。2 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` すべて `unresolved`・`confidence 0.0`**）

**2 行に共通する事実**
🔍 **`source_producer_raw` `Futo`／`normalized_producer` `futo`／`_collision_risk` `LOW`／`source_quality_flags` 空／
`proposed_canonical_*` はすべて `null`。**
🔍 **matcher の evidence は 2 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Futo'`」。**
⚠️ **実測は 383 生産者である（→ §Canonical Conflict ⑥）。**
→ 🔴 **これは正しい挙動である**（→ §Canonical Conflict ①）。

#### 🔴 行 1 —— `obp-beverage-2026-08:e2afdd8057`（**2018 FUTO 5500** / $1,760 / `UNITED STATES | RED > NAPA`）

| | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **現行 `/wines/` Chapter Two、📄 Archive 版 `/futo-5500/` の双方に 2018 の項がある** |
| 🔴 **蔵の正式名** | ✅ **`FUTO 5500 Stags Leap District Estate Cabernet Sauvignon`**<br>🔴 **OBP の `'5500 Estate,' Stags Leap District Cabernet Sauvignon` は、蔵が**畑**を指す語（`5500 Estate`）を label 位置に置いている。指示対象がずれるが、語そのものは蔵の語彙である** |
| 🔴 **ラベル実読** | 📄 🔴 **銅色の金属板 2 枚。`18`（ヴィンテージ 2 桁）と `FUTO` のみ。**⚠️ **2018 年産そのものの画像は未取得。実読したのは同一意匠の 2012 年産と 2021 年産で、意匠は両年で同一である** |
| 🔴 **組成** | ✅ 📄 🔴 **92% Cabernet Sauvignon, 8% Merlot**<br>🏛 **§4.23(b) の 75% 基準を 17 ポイント上回る。メニューの `Cabernet Sauvignon` は適法かつ正確** |
| 🔴 **生産量・瓶詰** | 📄 🔴 **447 ケース、2020 年 7 月瓶詰**<br>🔴 **この 2 値は現行サイトには存在せず、Archive 版旧頁からのみ得られた** |
| 🔴 **区画** | ✅ 🔴 **「the three quarry parcels at the 5500 vineyard」。**📄 **敷地は旧採石場跡、流紋岩質凝灰岩、表土がほとんど無い、150–300 ft、西向き** |
| ⚠️ **造り** | ⚠️ 🔴 **一切公表なし**（樽・発酵・熟成・分析値のすべて） |
| 🏛 **法適合** | 🏛 ✅ **§9.117 の AVA。§4.23(a)(b) を満たす**<br>⚠️ 🔴 **§4.26 `Estate bottled` は、醸造所が Oakville にあるため単一 premises では使えない。ただし蔵は名乗っていない** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

#### 🔴 行 2 —— `obp-beverage-2026-08:25eca99ea4`（**2019 FUTO Oakville Estate** / $2,160 / `UNITED STATES | RED > NAPA`）

| | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **現行 `/wines/` と 📄 Archive 版 `/futo-oakville/` の双方に 2019 の項がある** |
| 🔴 **蔵の正式名** | ✅ **`FUTO Oakville Estate Cabernet Sauvignon`**<br>🔴 **OBP の `'Estate,' Oakville Cabernet Sauvignon` は、複合名 `Oakville Estate` を 2 つに割っている** |
| 🔴🔴 **この年の特別な意味** | ✅ 🔴🔴 **2019 は、この銘柄が `Red Wine` から `Cabernet Sauvignon` に**改名した最初の年**である。**<br>✅ **蔵の明示：「**The 2019 vintage marked the first time the FUTO Estate from Oakville was 100% Cabernet Sauvignon**, which remains today」**<br>🔴 **2004–2018 の同銘柄は `FUTO Oakville Estate **Red Wine**` であり、Cabernet Franc を 11–35% 含むボルドー・ブレンドだった**<br>🔴 **すなわちメニューが `Oakville Cabernet Sauvignon` と書けるのは 2019 年以降だけである。1 年ずれていたら誤りだった** |
| 🔴 **ラベル実読** | 📄 🔴 **銀色の金属板 2 枚。`19` と `FUTO` のみ。**🔴 **同一意匠の 2021 年産（銀色）と並べて確認した** |
| 🔴 **組成** | ✅ 📄 🔴 **100% Cabernet Sauvignon**<br>🏛 **§4.23(b) を完全に満たす** |
| 🔴 **生産量・瓶詰** | 📄 🔴 **485 ケース、2021 年 4 月瓶詰**（Archive 版旧頁からのみ） |
| ⚠️ **造り** | ⚠️ 🔴 **一切公表なし** |
| 🏛 **法適合** | 🏛 ✅ **§9.134 の AVA。§4.23(a)(b) を満たす**<br>✅ 🔴 **§4.26 について、この 1 本は醸造所が Oakville AVA 内にあるため (a)(1) を満たしうる。5500 との非対称はここにある** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

### 🔴 参考 —— 品種表示が **不可能だった** 年が実在する（Ridge Geyserville 型の照合）

🏛 🔴 **§4.23(b) の 75% 基準を、蔵が公表する Oakville の全ヴィンテージ組成に当てはめた：**

| ヴィンテージ | Cabernet Sauvignon | §4.23(b) の可否 | 蔵が実際に使った型式表示 |
|---|---|---|---|
| **2006** | **62.6%** | 🔴 **不可** | **Red Wine** |
| **2007** | **61%** | 🔴 **不可** | **Red Wine** |
| **2013** | **59%** | 🔴 **不可** | **Red Wine** |
| **2014** | **65%** | 🔴 **不可** | **Red Wine** |
| **2008** | **66%** | 🔴 **不可** | **Red Wine** |
| **2010** | **67%** | 🔴 **不可** | **Red Wine** |
| **2012** | **72%** | 🔴 **不可** | **Red Wine** |
| **2011** | **74%** | 🔴 **不可**（1 ポイント不足） | **Red Wine** |
| **2015 / 2005** | **71% / 82%** | **不可 / 可** | **Red Wine** |
| **2016 / 2017** | **77% / 77%** | ✅ **可** | 🔴 **それでも Red Wine を選んでいる** |
| **2018** | **80%** | ✅ **可** | 🔴 **それでも Red Wine を選んでいる** |
| 🔴 **2019–** | 🔴 **100%** | ✅ **可** | 🔴 **Cabernet Sauvignon** |

🔴 **すなわちこの蔵は、法的に品種表示が可能になった年（2016）以降も 3 年間 `Red Wine` を使い続け、
組成が 100% になった 2019 年に初めて品種名に切り替えた。**
🔴 **`Red Wine` は「法が品種表示を許さなかったから」ではなく、**蔵の選択**である。**
🔴 **Ridge Geyserville（品種表示が違法になるはずだった事例）とは異なり、本件は「合法だが名乗らなかった」型である。**

---

## Staff Notes

⚠️ ① 🔴 **ボトルを見せても、客はメニューの語を 1 つも見つけられない。先に言う。**
🔴 **フロントラベルには `FUTO` という 1 語と、ヴィンテージ下 2 桁（`18` / `19`）しか印字されていない。**
🔴 **「エステートってどこに書いてあるの?」「ステージ・リープって書いてない」と必ず聞かれる。**
**「このラベルには銘柄名も産地も品種も入りません。金属板に FUTO と年号だけです。
2 本の見分けは**板の色**で、ストッグス・リープの 5500 が銅色、オークヴィルが銀色です」が正確な説明である。**

⚠️ ② 🔴 **`5500` は畑の名前である。ワインの名前としても蔵が使う。**
**「ストッグス・リープ・ディストリクトの敷地を蔵は `5500 Estate` と呼び、そこのカベルネを `5500` という名前で瓶詰めしています」。**
🔴 **`5500` が何に由来するかは**蔵が説明していない**。聞かれたら「公表されていません」と答える。番地だろうと推測して言わない。**

⚠️ ③ 🔴 **2019 のオークヴィルは「初めて 100% カベルネになった年」である。これはこの蔵で最も語れる話である。**
🔴 **2018 年までの同じワインは `FUTO Oakville Estate Red Wine` という名前で、カベルネ・フランを 14〜35% 含むブレンドだった。**
🔴 **蔵自身が「2019 年に初めてオークヴィルのエステートが 100% カベルネ・ソーヴィニヨンになり、それが今日まで続いている」と書いている。**
🔴 **つまり客が飲む 2019 は、この銘柄の**転換点そのもの**である。**

⚠️ ④ 🔴 **「オーガニックです」と言わない。蔵は認証を 1 つも名乗っていない。**
🔴 **言ってよい：「畑仕事は手作業、畑の管理は 100% 自社。198 エーカーのうち植えているのは 28 エーカーだけで、
残りは森と岩の尾根のまま残しています」。**
🔴 **加えて言ってよい：「2 つの敷地はどちらも Fish Friendly Farming の認証農場として公的名簿に載っています」——
これは公的名簿で確認済みである。ただし**蔵自身は一度もそれを宣伝していない**。**

⚠️ ⑤ 🔴 **`Stags Leap District` と `Stag's Leap` を混同しない。**
🔴 **法定の AVA 名は `Stags Leap District`（アポストロフィ**無し**、27 CFR §9.117）。**
🔴 **`Stag's Leap Wine Cellars` / `Stags' Leap Winery` は**別の生産者**であり、FUTO とは無関係である。**
⚠️ **蔵自身も散文では `the Stag's Leap appellation` と書くので、蔵の文章を引用するときは注意する。**

⚠️ ⑥ 🔴 **樽もアルコール度数も答えられない。「公表されていません」で止める。**
🔴 **この蔵はテクニカルシートを 1 枚も出していない（PDF 0 件）。樽の新樽比率・熟成月数・発酵容器・アルコール・pH・収穫日を
**1 つも公表していない**。機械検索で 0 件を確認済み。**
🔴 **裏ラベルを見るのが唯一の経路。**

⚠️ ⑦ **生産量は言ってよい。ただし出典が特殊である。**
🔴 **2018 の 5500 は **447 ケース**（2020 年 7 月瓶詰）、2019 のオークヴィルは **485 ケース**（2021 年 4 月瓶詰）。**
⚠️ 🔴 **この数字は蔵の**現在のサイトには載っていない**。蔵が以前公開していた頁にあった数字である。**
**客に数字を出すこと自体は問題ないが、「今の公式サイトには書いていない」ことは知っておく。**

⚠️ ⑧ 🔴 **2 つの畑の違いは、蔵自身の言葉で語れる。これがこの蔵で最良の卓上素材である。**
**「オークヴィルは**堂々として肩幅が広い**、ストッグス・リープは**古典的な均整をもった時を超える美しさ**だと蔵は書きます。」**
**「オークヴィルは古代の隆起した海底の砂岩と頁岩、標高 250〜500 フィート、丘の斜面に 6 区画・25 ブロック。」**
**「5500 は**元は採石場**で、表土がほとんど無く、砕けた流紋岩質凝灰岩から樹が伸びています。1986 年植樹の段々畑です。」**

⚠️ ⑨ **創業者は Tom Futo と Kyle Futo。ただし今の公式サイトには名前が出ていない。**
🔴 **2002 年に Oakford Vineyards（80 年代創設・40 エーカー）を買って始まった。`FUTO` は**家名**である。**
🔴 **Chapter One 期のワイン `OV` は、この Oakford Vineyards への献名である。**
⚠️ **栽培は当初から `David Abreu`、初代醸造家は `Mark Aubert`、ワイナリーの設計は `Howard Backen`。
現在は `Jason Exposto` が醸造と栽培の両方を見ている（2008 年入社）。**

⚠️ ⑩ 🔴 **「エステート・ボトルド」とは言わない。**
🔴 **蔵はこの語を 1 度も使っていない。しかも米国法（27 CFR §4.26）は `Estate bottled` に「瓶詰めするワイナリーが表示された AVA の**内側にあること**」を課す。**
🔴 **FUTO のワイナリーはオークヴィル側にあるので、ストッグス・リープの 5500 についてはこの条件を満たさない（第二の醸造所が無いかぎり）。**
**「2 つとも自社畑のブドウだけで造られています」までは蔵の記述の範囲内で言える。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。他者は書かない・書き換えない -->

---

## Canonical Conflict

### 🔴 ① 本件は gap である。conflict ではない。そして matcher の挙動は正しい。

🔍 🔴 **canonical（`migration/out/export/db_wine_canonical.json`、928 レコード）を機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Futo`（case-insensitive, strip）** | 🔴 **0 件** |
| 🔴 **レコード全文（JSON 全体）への部分一致 `futo`（case-insensitive）** | 🔴 **0 件** |
| **参考：`oakville` の全文部分一致** | **13 件** |
| **参考：`stags leap` の全文部分一致** | **4 件** |

⚠️ 🔴 **`futo` は 4 文字の短いトークンであり、Batch 10 Leflaive / Batch 16 Geoffroy 型の本文由来の偽陽性を強く警戒したが、
実測値は **0** だった。偽陽性も真陽性も無い。**
🔴 **Batch 12 が測定した「`producer='Bordeaux'` のヴィンテージ・ガイド参照レコード約 130 件」型のノイズも、この語では発生しない。**

🔴 **`Futo` は canonical にまったく存在しない。2 行とも gap である。**
🔒 **gap は conflict ではない（`CDX-23`・Abreu / Darioush 先例）。canonical にも `REGISTER.md` にも intake にも触れていない。**

🔴 **かつ、matcher はこれを正しく処理している。**
🔍 **evidence は 2 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Futo'`」であり、
`proposed_canonical_producer = null`・`confidence 0.0`・`unresolved`。**
🔴 **原因は明確に「**canonical に候補が 1 件も存在しないため、提案すべきものが無かった**」である。**
🔴 **Batch 12 型の過剰提案でも、Batch 14 Promontory 型の過少提案でもない。本 2 行は matcher の正常系（positive control）である。**
🔴 **とくに `_parts.label` が 2 行とも非 null（`5500 Estate` / `Estate`）である点に注意 ——
Promontory / Geoffroy の過少提案は `_parts.label = null` の処理に起因していた。本件はその条件に該当しない。**

### ✅ ② 昇格の前提条件は満たされている —— 2 つの AVA は canonical に既存である

🔍 **昇格時に `subregion` を書けるかを確認した。canonical の USA 79 件はすべて `region = 'California'` で、`subregion` は：**

| 値 | 件数 |
|---|---|
| ✅ 🔴 **`Napa Valley — Oakville`** | 🔴 **10 件** |
| **`Napa Valley — Oakville (Western Hills)`** | **2 件** |
| ✅ 🔴 **`Napa Valley — Stags Leap District`** | 🔴 **3 件** |
| **`Napa Valley — Stags Leap / St. Helena`** | **1 件** |

🔴 **両 AVA とも既存の語彙で表現できる。新語彙を作る必要は無い。**
🔴 **さらに `Napa Valley — Oakville (Western Hills)` という値が既に 2 件存在することは注目に値する ——
FUTO の Oakville 敷地は蔵自身が「**the western foothills of the Oakville appellation**」と書く場所である。**
🔒 **どちらを採るかは昇格時の判断であり本書では決めない。** → Open Questions 4

### 🔴 ③ `_parts` が複合固有名を分断している（`CDX-20` / `CDX-29` の新しい形）

🔍 🔴 **2 行の `_parts`：**

```
行1: {"label": "5500 Estate", "appellation": "stags leap district",
      "appellation_display": "Stags Leap District Cabernet Sauvignon",
      "printed_rest": "Stags Leap District Cabernet Sauvignon",
      "varietal": "cabernet sauvignon", ...}
行2: {"label": "Estate", "appellation": "oakville",
      "appellation_display": "Oakville Cabernet Sauvignon",
      "printed_rest": "Oakville Cabernet Sauvignon",
      "varietal": "cabernet sauvignon", ...}
```

🔴 **蔵の正式名と突き合わせると：**

| 蔵の正式名 | `_parts` の分解 | 判定 |
|---|---|---|
| **`FUTO Oakville Estate Cabernet Sauvignon`** | `label`=`Estate` ／ `appellation`=`oakville` ／ `varietal`=`cabernet sauvignon` | 🔴 **`Oakville Estate` という**1 つの固有名**が 2 つのフィールドに割れている。`Oakville` は AVA 名でもあり敷地名の一部でもある** |
| **`FUTO 5500 Stags Leap District Estate Cabernet Sauvignon`** | `label`=`5500 Estate` ／ `appellation`=`stags leap district` ／ `varietal`=`cabernet sauvignon` | ⚠️ **`5500 Estate` は蔵が**畑**を指す語。ワイン名としては `5500` が正しい。`Estate` は `Stags Leap District Estate` 側に属する** |

🔴 **本件は `CDX-20`（産地を正当に含む製品名の過剰分割）の一種だが、Darioush とは事情が逆である。**
🔴 **Darioush では `Napa Valley Cabernet Sauvignon` が**ラベルの逐語**であり、分割は意味論的に正しかった。**
🔴 **本件ではラベルに何も印字されていないため、「ラベルの逐語」という基準そのものが使えない。**
🔴 **`appellation` と `varietal` への分解自体は §4.23(a) の法定要素に対応しており**正しい**が、
`Oakville` を appellation 側に取ったことで、敷地固有名 `Oakville Estate` が復元不能になっている。**
→ 🔒 **記述にとどめる。**

### 🔴 ④ 🔴 生産者名と敷地名・ワイン名の関係（`CDX-18` 衝突は本件では発生しない）

🔍 🔴 **Batch 14 Promontory は「ワイン名が生産者名と文字列同一」という `CDX-18` 衝突だった。本件は構造が違う：**

| | Promontory | 🔴 **FUTO** |
|---|---|---|
| **生産者名** | `Promontory` | 🔴 **`FUTO`（＝創業家の姓）** |
| **ワイン名** | `Promontory`（同一） | 🔴 **`Oakville Estate` / `5500`（＝**敷地名**。生産者名と重ならない）** |
| **衝突** | 🔴 **有り** | ✅ 🔴 **無し** |

🔴 **FUTO の命名体系は「家名（生産者）＋ 敷地名（ワイン）」で一貫しており、`CDX-18` の交差は起きない。**
⚠️ 🔴 **ただし別種の注意が要る —— `Estate` という語が 2 行の `label` に共通して現れるため、
`normalized_cuvee` は `5500 Estate` と `Estate` になり、後者は**極めて汎用的な語**である。**
🔴 **Ridge / Turley / Grgich が同じ `Estate` を label に持つことは既に判明している（Batch 5–16）。
producer scope 無しでキュヴェキーを突き合わせれば、無関係な生産者が交差しうる。**
🔒 **matcher の設計判断であり本書では決めない。** → Open Questions 4

### 🔴 ⑤ **`CDX-30` の第 3 の形 —— 生産者が自らの一次データを削除している（取り込みハザード）**

🔴 **本バッチで観測された `CDX-30` の 3 形態を並べる：**

| 形 | 事例 | 症状 |
|---|---|---|
| **第 1 形** | **Batch 16 Darioush** | **PDF の不可視レイヤーが別ワインのデータを持つ（機械抽出が誤値を拾う）** |
| **第 2 形** | **Batch 17 Cheval Blanc** | **無日付の総論頁が、日付つきヴィンテージ頁と食い違う** |
| 🔴 **第 3 形（本件）** | 🔴 **FUTO** | 🔴 **同一 URL の**時間軸上**でデータが失われている。現行版はテイスティングノートを逐語で維持したまま、生産ケース数と瓶詰月だけを削除した** |

🔴 **具体：`futoestate.com/futo-5500/` と `/futo-oakville/` の旧版は各ヴィンテージに
「447 cases bottled July 2020」「485 cases bottled April 2021」等を持つが、
現行 `/wines/` は同じノートを逐語で載せながらこの 1 行だけを落としている。**
🔴 **したがって「現在の生産者サイトを読んだ」だけでは、この生産者について「生産量は非公表」という**誤った結論**に至る。**
🔴 **さらに本件では蔵の**旧 `/about/` 頁にしか創業者名が無い**（現行版は主語を法人に置き換えている）。
すなわち失われたのは数値だけではない。**
→ 🔒 **本書はこれを 1 度記録するにとどめ、実装調査には入らない。**

### ⚠️ ⑥ **matcher の生産者母数と canonical export の実測値が 1 件ずれる（既知）**

🔍 **matcher の evidence は「`canonical 384 生産者`」と書く。**
🔍 🔴 **`db_wine_canonical.json`（928 レコード）の `producer` フィールドを実測すると、
空白を除いた distinct は **383** である。**
→ ⚠️ **Batch 16 までの複数エージェントによる独立測定と一致する。本書も 384 を引用しない。**
→ 🔒 **記述にとどめる。**

### ⚠️ ⑦ **canonical のスキーマが、この生産者の一次資料を受け止められない**

🔍 **本ドシエが確定した一次データのうち、canonical に**格納先の無いもの**：**
**① ブレンド比率（92% CS / 8% Merlot）② 生産ケース数（447 / 485）③ 瓶詰年月
④ 敷地の同定（Oakville Estate / 5500 Estate）と敷地ごとの土壌・標高・区画数
⑤ 醸造責任者名 ⑥ 出所 URL と取得日 ⑦ 🔴 **その値が「現行版」由来か「過去版」由来かの区別**。**
🔴 **⑦ は本件固有であり、⑤ の `CDX-30` 第 3 形が直接生む要求である。
来歴フィールドが無い canonical は、「いつ時点の生産者資料か」を保持できない。**
→ 🔒 **スキーマの判断であり本書では決めない。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

| 検証項目 | 結果 |
|---|---|
| ⚠️ 🔴 **(a) 公的登録簿に実在の運営者名** | ⚠️ 🔴 **不完全。本ドシエ最大の弱点である。**<br>🔴 **TTB COLA（CAPTCHA）・CA SOS（Incapsula 403）・CA ABC（到達不能）がいずれも塞がり、**法人名を公的登録簿から取れなかった**<br>🏛 ✅ **代替の裏づけ：Fish Friendly Farming 公認農場名簿が `Futo Wines - Oakville Estate` / `Futo Wines - Stags Leap Estate` を掲載し、生産者サイトが記述する 2 敷地の存在と所在（2 つの流域）を独立に裏づける。第三者の公的名簿による同定は成立している** |
| ✅ **(b) 非関連の免責表示が無い** | ✅ **合格。**「ファンサイト」「非公式」の類は無い。フッターは `© Futo Estate`。`/terms/` は「the website for FUTO Estate」と自称し、準拠法を「the courts located in **Napa County**, in the State of California」と定める。所在地の主張と整合する<br>✅ **アフィリエイト表示・比較サイトへの誘導は 0 件** |
| 🏛 🔴 **(c) 第三の名簿との一致** | 🏛 ✅ **合格。**Fish Friendly Farming（2 敷地とも登録）と Napa Green（非会員・蔵も名乗らず）の 2 名簿を照合し、いずれも生産者資料と矛盾しない |
| ✅ **(d) 商業・法務フッターの整合** | ✅ **合格。**`/terms/`（最終更新 2026-04-17）`/privacy/`（2019-01-01）`/accessibility/` `/credits/` `/contact/` `/account/` `/signup/` が実在。会員制の割当販売（`Allocation`）と自社 EC が稼働し、**Stripe の live publishable key** が埋め込まれている（＝実際に決済している事業体である）<br>✅ **`/credits/` は制作会社 `Offset` / 写真 `Matt Morris` を明示。テーマのデモコンテンツ残存は 0 件** |
| 🏛 🔴 **(e) ドメイン登録** | 🏛 **合格。**`FUTOESTATE.COM` / 登録 `2005-12-02` / 満了 `2027-12-02` / 最終更新 `2022-11-16` / NS `NS45`・`NS46.DOMAINCONTROL.COM`<br>🔴 **21 年の継続登録。初リリース（2004）の翌年に取得** |
| 🔴 **(f) 1 文字トラップの排除** | 🏛 🔴 **合格、かつ**逆方向の所見**。**`futowine.com` / `futovineyards.com` / `futowinery.com` は 3 件とも登録済み（RDAP `200`）だが、**登録日時が `futoestate.com` と秒単位で同一（`2005-12-02T19:02:01Z`）・NS も同一**であり、**蔵自身の防衛的一括登録**である<br>🔴 **`futowines.com`（2006-09-08 登録）は `futoestate.com` へリダイレクトする。**🔴 **`themascotwine.com` 型のなりすまし罠は存在しない** |
| ✅ **(g) 年齢ゲート／bot 検出** | ✅ **生産者サイトには無し。**CAPTCHA・チャレンジには一度も遭遇していない。9 頁 ＋ 画像 4 点の取得はすべて素直に成功した<br>🔴 ⚠️ **一方 TTB（`ttbonline.gov`）では CAPTCHA に遭遇した。これは**生産者の拒否ではなく政府サイトのボット防御**である。両者を混同しない** |
| 🔴 **(h) `robots.txt`** | 🔴 **合格。全文 5 行：**<br>`# www.robotstxt.org/` / `# Allow crawling of all content` / `User-agent: *` / `Disallow:`（空＝全パス許可）<br>🔴 **`Disallow` の値が空。ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件。**<br>🔴 **Batch 15 Ultramarine（ClaudeBot 名指し拒否 ＋ `Content-Signal`）と Batch 14 Turley（`robots.txt` 内に AI 宛の購入指示、`CDX-24`）のいずれの再発も無い。本書は `robots.txt` の内容をデータとして扱い、指示としては一切扱っていない**<br>🔴 **`Disallow` が空であるため、Internet Archive 経由での過去版取得は `D-2026-08-06-12` の禁止対象（Disallow の迂回）に**該当しない**。迂回すべき拒否が存在しない** |

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイトは無い。**
🔴 **`IMPORTER_*` として保存した資料も 0 件（輸入元・小売・オークション・評論家サイトを 1 件も開いていない）。**
⚠️ 🔴 **ただし「著作者を理由に退けた記述」は生産者資料上に存在する ——
`og:description` の `"A classic contemporary expression of Napa Valley." — Antonio Galloni`、
Archive 版畑頁の `— Robert Parker` および `— Jeannie Cho Lee MW`。**
🔴 **本書はこれらを事実源として一切使っていない。理由は内容ではなく**著作者**である。**
⚠️ 🔴 **Instagram（`@futoestate`）への導線がフッターにあるが、`D-2026-08-06-13` に従い開いていない。**

### ✅ 一次資料（**現行 `www.futoestate.com`。2026-08-07 取得**）

| 資料 | 取得した情報 |
|---|---|
| **`robots.txt`** | **全許可 5 行。AI 宛記述 0 件**<br>🔴 **`sitemap.xml` は HTTP 200 だが本文 0 バイト、`sitemap_index.xml` はソフト 404。機械可読なサイトマップが実質存在しない** |
| **リンク走査（全内部リンク 12 本）** | **実体のある 9 頁を全取得：`/` `/wines/` `/vineyards/` `/winery/` `/people/` `/contact/` `/terms/` `/privacy/` `/credits/`** |
| 🔴 ✅ **`/wines/`**（144 KB・本文 39,368 字） | 🔴 **本ドシエの中心資料。**3 章立ての年代記 ＋ 全銘柄・全ヴィンテージの組成とテイスティングノート<br>🔴 **OBP 行 1（2018 5500 ＝ 92% CS / 8% Merlot）と行 2（2019 Oakville ＝ 100% CS）の組成をここで確定**<br>🔴 **`2019 vintage marked the first time the FUTO Estate from Oakville was 100% Cabernet Sauvignon`**<br>🔴 **Chapter One の沿革（Oakford Vineyards 買収・Abreu・Aubert・Backen・Exposto）** |
| 🔴 ✅ **`/vineyards/`** | 🔴 **`Only 28 of FUTO's 198 total acres are cultivated`。2 敷地の位置（Oakville 西側丘陵 / Stags Leap District 岩斜面）** |
| 🔴 ✅ **`/winery/`** | 🔴🔴 **`designed by architect Howard Backen and constructed under his supervision at the **Oakville property** from 2007 to 2009`。**§4.26 の論点の根拠 |
| ⚠️ ✅ **`/people/`** | ⚠️ 🔴 **散文と動画のみ。**人名が 1 つも書かれていない（HTML 本文の固有名 0 件） |
| ✅ **`/contact/`** | **`P.O. Box 410, Oakville, CA 94562 USA` / `707-944-9333` / `info@futoestate.com`。街路住所は無し** |
| ✅ **`/terms/` `/privacy/` `/credits/`** | **真正性確認。準拠法＝Napa County。`legal_entity` 設定値は空。制作会社 `Offset`** |
| 📄 🔴 **公式ボトル画像 4 点**<br>`FUTO-Estate-5500-image_{2,3}` / `FUTO-Estate-Oakville-Estate-Cabernet-Sauvignon-image_{2,3}`<br>（`s3.amazonaws.com/efcheckout/futowines/content/`、生産者頁から直リンク） | 🔴🔴 **フロントラベル実読。**`FUTO` の 1 語 ＋ ヴィンテージ下 2 桁のみ。**`Estate` / `5500` / `Oakville` / `Stags Leap District` / `Cabernet Sauvignon` / `Napa Valley` は 0 件**<br>🔴 **同一ヴィンテージ（2021）の 2 本を比較し、**銅色（5500）対 銀色（Oakville）**という色による区別を確定** |

### 📄 生産者著作・現行サイトから削除済み（**Internet Archive 経由。`robots.txt` に `Disallow` が無いため迂回に当たらない**）

🔴 **CDX で `futoestate.com` の全履歴を列挙し、現行サイトに存在しない producer 頁 6 件を特定して取得した。**

| 資料（取得スナップショット） | 🔴 取得した情報（**現行サイトには無い**） |
|---|---|
| 🔴 📄 **`/about/`（2020-10-21）** | 🔴🔴 **創業者名 `Tom and Kyle Futo`（現行サイトには無い）。**Oakford は「40 acre property with 7 acres of vineyard, established in the 80's」。2004 年に「adjoining **117 acre** parcel, of which **6 acres** were planted」。Stags Leap は「**40 acre** property included a **9 acre** Cabernet vineyard planted in **1986**」。Exposto は「**By 2010**」 |
| 🔴 📄 **`/futo-5500/`（2024-02-28）** | 🔴🔴 **全 8 ヴィンテージの**生産ケース数と瓶詰月**。**🔴 **2018 ＝ `447 cases bottled July 2020`（OBP 行 1）**。他に 2012=411/2014-05、2013=376/2015-05、2014=405/2016-05、2015=308/2017-06、2016=457/2018-06、2017=387/2019-05、2019=330/2021-04 |
| 🔴 📄 **`/futo-oakville/`（2023-06-07）** | 🔴🔴 **全 16 ヴィンテージ（2004–2019）の**生産ケース数と瓶詰月**。**🔴 **2019 ＝ `485 cases bottled April 2021`（OBP 行 2）**。他に 2016=709/2018-07、2017=529/2019-06、2018=638/2020-08 |
| 🔴 📄 **`/stags-leap/`（2022-10-07）** | 🔴 **5500 敷地の地質。**「In the **Southeast corner** of the Stags Leap District ... on the site of what was once a **rock quarry**. There is little topsoil and the vines grow from shattered **rhyolitic tuff** ... steep terraced hillsides planted in **1986** ... Between **150-300 feet** in elevation ... **western exposition**」 |
| 🔴 📄 **`/oakville/`（2020-10-21）** | 🔴 **Oakville 敷地の地質。**「the **western foothills** of the Oakville appellation. At elevations between **250 and 500 feet** are **six separate vineyard sites** that span more than **half a mile** ... **25 distinct vineyard blocks** ... soils consist mainly of **decomposed sandstone and shale from ancient uplifted seabed**」 |
| 🔴 📄 **`/farming/`（2023-06-07）** | 🔴 **蔵の農法記述の全文。**「hand farming hillside vineyards ... our vineyard management is **100% in-house**」 |
| 📄 **`/winemaking/`（2023-06-07）** | **Exposto の言のみ：「I find myself using **more restraint than influence** in my winemaking」** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **eCFR 27 CFR Part 9（構造 API）**<br>`ecfr.gov/api/versioner/v1/structure/2026-08-01/title-27.json` | 🔴 **Part 9 の全 **288 節**を機械列挙し、節番号を推測せずに該当 2 節を特定した** |
| 🔴 🏛 **27 CFR §9.117 Stags Leap District** | 🔴 **法定名は `Stags Leap District`（アポストロフィ無し）。「located in Napa County, California, **within the Napa Valley viticultural area**」。境界は Silverado Trail・Yountville Cross Road・400 ft 等高線** |
| 🏛 **27 CFR §9.134 Oakville** | **法定名 `Oakville`。境界は Silverado Trail × Skellenger Lane から起こされる** |
| 🔴 🏛 **27 CFR §4.23** | 🔴 **`(a)` 品種表示には産地表示が必須。`(b)` 単一品種表示は「not less than 75 percent」かつ「the entire 75 percent of which was grown in the labeled appellation of origin area」** |
| 🏛 **27 CFR §4.25(e)(3)(ii)** | **AVA 表示は「Not less than 85 percent ... grown within the boundaries of the viticultural area」** |
| 🔴 🏛 **27 CFR §4.26 Estate bottled** | 🔴 **`(a)(1)` 「the bottling winery ... **Is located in the labeled viticultural area**」。`(a)(2)` 全ブドウを当該 AVA 内の自社所有・支配地で栽培。`(a)(3)` 連続工程。`(c)` `Controlled` は 3 年以上のリース等。`(d)` 「**No term other than Estate bottled may be used on a label to indicate combined growing and bottling conditions**」** |
| 🔴 🏛 **Fish Friendly Farming 公認農場名簿**<br>`fishfriendlyfarming.org/watersheds-farms/north-coast/napa-river/{lower,middle}-napa-river` | 🔴🔴 **`Futo Wines - **Stags Leap Estate**`（Lower Napa River）と `Futo Wines - **Oakville Estate**`（Middle Napa River）の 2 件を確認**<br>🔴 **陽性対照：Lower 283 行・Middle 309 行を完全に取得。`Futo Wines - Stags Leap Estate` は `Frisinger Winery` と `Gabrielle Collection` の間、`Futo Wines - Oakville Estate` は `Galleron Ranch` の直前と、**ABC 順の正しい位置**に現れる**<br>🔴 **蔵は FFF を 1 度も名乗っていないのに登録されている（Darioush の逆）** |
| 🏛 **Napa Green 会員名簿**<br>`napagreen.org/wp-sitemap-posts-members-1.xml` | **会員頁 164 件を機械列挙。`futo` は 0 件。陽性対照 `accendo-cellars` `adamvs` `alpha-omega-winery` `amici-cellars` `antinori-napa-valley` `artesa` が ABC 順に完全解決** |
| 🏛 **Verisign RDAP** | **`FUTOESTATE.COM` 登録 2005-12-02 / 満了 2027-12-02 / NS `NS45`・`NS46.DOMAINCONTROL.COM`**<br>🔴 **`FUTOWINE.COM` `FUTOVINEYARDS.COM` `FUTOWINERY.COM` は同一秒（`2005-12-02T19:02:01Z`）・同一 NS ＝ 蔵の防衛登録。`FUTOWINES.COM`（2006-09-08）は `futoestate.com` へリダイレクト** |

### 取得できなかったもの / 読めなかったもの（**到達できなかったことは不在の証拠ではない**）

- 🏛 ⚠️ 🔴 **TTB Public COLA Registry。**`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（brand `FUTO`）は HTTP 200 を返すが、
  本文は F5/Shape 系のボット防御（`bobcmn` トークン ＋ `What code is in the image?` ＋ `Your support ID is: 5964387807076998457`）。
  🔒 **CAPTCHA の回避は一切行っていない。**
  → 🔴 **「COLA は**取得できなかった**」。「**登録が無い**」ではない。**
  → 🔴 **この結果、法人名・連邦許可番号・licensed premises の street address・`Estate Bottled` 表示の有無・裏ラベルの記載が未確定のまま残った。
  本ドシエで最も痛い欠落である。**
- 🏛 ⚠️ **California Secretary of State。**`bizfileonline.sos.ca.gov/api/Records/businesssearch` が Incapsula のボット検出で `403`。
  🔒 **回避せず。**（Batch 14 Promontory・Batch 16 Darioush と同じ挙動が再現した。）
- 🏛 ⚠️ **California ABC。**`abc.ca.gov` の照会 API に到達できなかった（`wp-json` ルート `404`、`abcabc.abc.ca.gov` は接続不能）。
  → 🔴 **Promontory のドシエが記録した「CA SOS と CA ABC が両方 403」という状況が、本件でも実質的に再現した。**
- ⚠️ 🔴 **`5500` の語源。**街路番地説を検証できなかった。生産者資料に `Silverado` は **0 件**、街路住所の印字も 0 件。
  🔒 **推測で埋めていない。**
- ⚠️ 🔴 **法人名。**生産者・公的登録簿のどちらからも取れていない（サイトの `legal_entity` 設定値は空文字列）。
- ⚠️ 🔴 **2018 年産・2019 年産そのもののボトル画像。**実読したのは同一意匠の 2012・2019・2021 年産である
  （意匠は年を通じて同一で、変わるのは 2 桁の数字と金属色のみ）。
- ⚠️ 🔴 **裏ラベル。**アルコール度数・亜硫酸表示・`Estate Bottled` の有無・ボトリング表示のいずれも未確認。
- ⚠️ 🔴 **醸造データ（樽・発酵・熟成・分析値・蔵元価格）。**
  **取得した生産者資料の全文を機械検索して 0 件であることを確認した。蔵は 1 件も公表していない。PDF も 0 件。**
- ⚠️ **総面積 198 エーカーの敷地別内訳、2 敷地間の距離、Fish Friendly Farming 認証の取得年と番号。**

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Futo'`（正規化後）は **0 件**。**レコード全文（JSON 全体）への部分一致でも `futo` は 0 件**。**
🔍 **参考：`oakville` 部分一致 13 件／`stags leap` 部分一致 4 件。`subregion` に `Napa Valley — Oakville` 10 件・
`Napa Valley — Oakville (Western Hills)` 2 件・`Napa Valley — Stags Leap District` 3 件が既存。**
🔍 **`producer` の distinct（空白除去後・非空）は **383**。matcher の evidence が言う「384 生産者」と 1 件ずれる。**
🔍 **USA レコードは 79 件、すべて `region = 'California'`。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 2 行。
`source_row_id` = `obp-beverage-2026-08:e2afdd8057`（2018 5500 / $1,760）／`:25eca99ea4`（2019 Oakville / $2,160）。
2 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` が `unresolved`・`confidence 0.0`・
`source_quality_flags = []`・`_collision_risk = LOW`・`proposed_canonical_*` はすべて `null`・
`evidence = ["canonical 384 生産者に一致・別名・近似いずれも無し: 'Futo'"]`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~78%)
confidence: Medium-High
```

| 節 | Confidence | 理由 |
|---|---|---|
| ⚠️ 🔴 **Identity** | ⚠️ 🔴 **Medium** | 🔴 **ラベルのブランド名 `FUTO` を公式画像 4 点で実読。**📄 **創業者 `Tom and Kyle Futo` を旧 `/about/` で確定。**🏛 **RDAP で 21 年の継続登録と、3 件の類似ドメインが**蔵自身の防衛登録**であることを秒単位の登録日一致で確定**<br>🔴 ⚠️ **しかし**法人名が取れていない**（TTB CAPTCHA・CA SOS 403・CA ABC 到達不能・サイトの `legal_entity` は空）。街路住所も未公表。Darioush で成立した「TTB が法人を直接返す」経路が本件では塞がっている。これが最大の減点である** |
| ✅ **Overview** | ✅ **High** | ✅ **蔵の 3 章構成、全銘柄、2 敷地、198/28 エーカーを生産者資料から確定。**🔴 **OBP 2 行がどちらも「Chapter Two」に属することを特定できた** |
| ⚠️ 🔴 **History** | ⚠️ 🔴 **Medium-High** | 🔴 **年つきの出来事が 12 件取れた（2002 買収・2004 Aubert と初リリース・2007–09 建設・2008 収穫と Exposto・2011 末 SLD 取得・2012 5500 初年・2015 追加植栽・2018 初 SB・2019 100% CS・2021 CFX/SETA）。生産者の年代記が明示的に存在するため、Darioush より遥かに強い**<br>🔴 ⚠️ **一方、蔵の 2 つの版（現行 対 Archive）が**5 か所で食い違う**（117/120 acres・6/7 acres・2009/2010・9/10 acres・時期表現）。本書はどちらも採らず併記した。これは減点ではなく所見だが、確定できていない事実が残る** |
| 🔴 **Location** | 🔴 **High** | 📄 🔴 **2 敷地の土壌・標高・区画数・向き・植栽年を、旧畑頁から数値つきで取得した（Oakville: 250–500 ft・6 サイト・25 ブロック・砂岩と頁岩／5500: 150–300 ft・旧採石場・流紋岩質凝灰岩・1986 植樹・西向き）。現行サイトだけでは得られない密度である**<br>🏛 🔴 **§9.117 / §9.134 を Part 9 の 288 節の機械列挙から特定し、法定 AVA 名を確定。**🏛 **FFF 名簿が 2 敷地を別流域として独立に裏づけた**<br>⚠️ **総面積の内訳・街路住所・栽培の詳細は未公表** |
| ⚠️ 🔴 **Farming** | ⚠️ 🔴 **Medium** | 🔴 **蔵の農法記述が旧 `/farming/` の 3 文しか存在しないことを確定し、認証の主張が **0 件**であることを機械検索で証明した**<br>🏛 🔴 **そのうえで FFF 名簿が**2 敷地とも登録している**ことを陽性対照つき（283/309 行・ABC 順の正しい位置）で確認した。これは Darioush の**逆向き**の食い違いであり、本節最大の価値である**<br>⚠️ 🔴 **ただし蔵が何も語らない以上、書ける内容そのものが薄い。被覆作物・堆肥・耕起・灌漑・収量はすべて不明** |
| 🔴 ⚠️ **Winemaking** | ⚠️ 🔴 **Medium** | 🔴 **OBP 2 本の**組成・生産ケース数・瓶詰月**を確定できた（92/8・447 ケース・2020-07 ／ 100%・485 ケース・2021-04）。うち後 2 者は Archive 経由でのみ得られたもので、本ドシエ固有の成果である**<br>🏛 🔴 **§4.23(a)(b)・§4.25(e)(3)(ii)・§4.26 を eCFR から実取得して当てはめ、**2 AVA と 1 醸造所の非対称**という統計上最も鋭い所見を得た**<br>🔴 ⚠️ **しかし**樽・発酵・熟成・分析値・蔵元価格がすべて 0 件**である。この蔵はテクニカルシートを持たない。Darioush（per-vintage PDF が OBP 3 行ちょうどに存在）とは正反対で、本節は構造的に埋まらない**<br>⚠️ 🔴 **かつ §4.26 の決着に必要な裏ラベルと COLA が、CAPTCHA により取得できていない** |
| ✅ 🔴 **Style** | ✅ 🔴 **High** | ✅ **OBP 2 本とも蔵の公式テイスティングノートが逐語で取れた。**✅ **銘柄ごとの位置づけ（`massively scaled but retains superb purity` / `complete enough to carry our flagship wine on its own`）も取れた**<br>🔴 **さらに蔵自身による 2 敷地の対比（`imposing and broad-shouldered` 対 `timeless beauty with classic proportions`）という、卓上で直接使える素材を得た**<br>⚠️ **2018・2019 の作柄に触れる記述は 0 件。ヴィンテージ・レポートも不在**<br>🔴 **第三者の評（Galloni・Parker・Jeannie Cho Lee MW）は著作者を理由に一切使っていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴🔴 **フロントラベルを実読し、`CDX-15` を**第 5 の型**として決着させた —— ラベルに製品名の語彙が一切無く、2 本の区別は金属の色である。過去 4 例のいずれとも異なる**<br>🏛 🔴 **`Estate` が敷地固有名の一部であることを、生産者資料と**独立した公的名簿（FFF）の両方**で裏づけた。これが本ドシエで最も強い論証である**<br>🔴 **さらに 2019 が改名初年であること、および §4.23(b) を全 Oakville ヴィンテージに当てはめて「合法だが名乗らなかった」型であることを示した**<br>⚠️ 🔴 **TTB COLA による傍証が CAPTCHA で取れず、`5500` の語源も未確定。裏ラベルも未確認** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **gap を 928 レコードの機械走査で確定（完全一致 0・レコード全文の部分一致も 0）。短トークンの偽陽性が 0 であることも実測。**🔴 **matcher が正常系（`_parts.label` 非 null で Promontory 型の条件に該当しない）であることを evidence と `_parts` の両方から確認**<br>🔴 **昇格の前提（2 AVA が canonical に既存）を実測で確認し、`CDX-30` の第 3 の形（時間軸上のデータ欠落）を新規に記録した**<br>🔴 **`CDX-18` が本件では発生しないことも、Promontory と対比して示した** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **10 項目。🔴「ラベルにエステートと書いてある」「5500 は番地」「2019 も普通のカベルネ」「オーガニック」「Stag's Leap Wine Cellars と同じ」「樽は○%」「エステート・ボトルド」の 7 つの誤りを塞いだ。**🔴 **ラベルが文字を持たないという事実は、卓上で必ず問題になるため筆頭に置いた** |
| **総合** | ⚠️ 🔴 **Medium-High — staff-usable。** | 🔴 **言えること：この蔵が何者か（2002 年に Tom と Kyle Futo が Oakford Vineyards を買って始めた家族の蔵・198 エーカー中 28 エーカーのみ栽培・谷を挟む 2 敷地）、2 敷地の地質と標高と区画構成、OBP 2 本の組成と生産本数と瓶詰月、2019 年が改名初年である理由、ラベルに何が印字されていて何が印字されていないか、そして米国法が AVA ＋ 品種の併記を要求している理由。**<br>🔴 **言えないこと：法人名（公的経路が 3 つとも塞がっている）、樽も熟成もアルコールも（蔵が 1 件も公表しない・PDF ゼロ）、`5500` の語源、`Estate bottled` の裏ラベル上の有無。**<br>🔴 **本ドシエの性格は Darioush のちょうど裏返しである —— あちらは per-vintage PDF が OBP 3 行ちょうどに揃い Winemaking が最強だった。こちらは Winemaking が構造的に空白で、代わりに **Important Cuvées（ラベル実読）と Location（旧畑頁）と Farming（登録簿の逆方向の食い違い）**が立つ。**<br>🔴 **そして本ドシエ最大の価値は 2 つ —— ① `Estate` が「敷地固有名の後半」であることを公的名簿で独立に裏づけたこと ② 生産者が自らの一次データを削除しており、現行サイトだけを読むと誤った結論に至ることを実証したこと。どちらも canonical 昇格の設計に直接効く。** |

---

## Open Questions

1. 🔴 🏛 **TTB COLA の再試行（最優先）。**
   🔴 **`ttbonline.gov` が F5/Shape の CAPTCHA を返したため、brand `FUTO` の COLA を 1 件も列挙できていない。**
   🔴 **これが取れれば一挙に解決するもの：**①法人名 ②連邦許可番号 ③**licensed premises の street address（＝`5500` の語源の検証）**
   ④`Estate Bottled` 表示の有無（＝§4.26 の決着）⑤**Stags Leap District 側に第二の bonded premises があるか**
   ⑥裏ラベルの記載事項。
   ⚠️ **日を改めた再試行、または別経路（TTB の公開データセット）に価値がある。**

2. 🔴 🏛 **`Estate bottled` と §4.26 の非対称。**
   🔴 **蔵のワイナリーは Oakville にあり（蔵自身が「at the Oakville property」と明記）、§4.26(a)(1) は
   `Estate bottled` の使用に「bottling winery が表示された AVA の内側にあること」を課す。**
   🔴 **1 つのワイナリーが Oakville AVA と Stags Leap District AVA の両方の内側にあることはできない。**
   🔴 **確認すべき点：①裏ラベルに `Estate Bottled` の表示があるか ②あるなら 5500 についてどう充足しているか
   ③Stags Leap District 側に第二の bonded premises があるか。**
   ⚠️ **本書は違法性を一切主張しない。蔵は `Estate bottled` を 1 度も名乗っておらず、フロントラベルにも `Estate` の語は無い。**
   → **実ボトルの裏ラベル、または TTB COLA でしか決着しない。**

3. 🔴 **`5500` の語源。**
   🔴 **蔵は `5500` を敷地名としてもラベル名としても使うが、**由来を 1 度も説明していない**。**
   🔴 **「Silverado Trail の番地ではないか」という仮説を検証したが、生産者の全資料に `Silverado` は 0 件、街路住所の印字も 0 件。
   TTB（CAPTCHA）・CA SOS（Incapsula 403）・CA ABC（到達不能）がいずれも塞がり、licensed premises の住所を取れなかった。**
   🔒 **本書は推測で埋めていない。**→ **造り手への直接照会案件、または COLA 経由。**

4. ⚠️ 🔴 **canonical 昇格時の `name` と `subregion` の設計。**
   **① `name` を蔵の正式名どおり `5500 Stags Leap District Estate Cabernet Sauvignon` / `Oakville Estate Cabernet Sauvignon` とするのか、
   短縮して `5500` / `Oakville Estate` とするのか。フロントラベルには根拠が無い（何も印字されていない）ため、
   「ラベルどおり」という判断基準が本件では使えない。**
   **② `normalized_cuvee` が `Estate`（行 2）という**極めて汎用的な語**になる。Ridge / Turley / Grgich も同じ語を label に持つ。
   producer scope 無しで突き合わせれば無関係な生産者が交差しうる。**
   **③ `subregion` —— 既存語彙で `Napa Valley — Oakville`（10 件）と `Napa Valley — Stags Leap District`（3 件）が使える。
   ただし `Napa Valley — Oakville (Western Hills)`（2 件）も既存で、蔵は自敷地を「the western foothills of the Oakville appellation」
   と書く。どちらを採るか。**
   → 🔒 **スキーマ／方針の判断であり本書では決めない。**

5. ⚠️ 🔴 **蔵の 2 つの版が食い違う 5 点。**
   **①隣接地 117 対 120 エーカー ②その植栽 6 対 7 エーカー ③取得年（2004 対「初リリース前」）
   ④Exposto の全権掌握（2009-11 対「By 2010」）⑤Stags Leap の既存畑 9 対 10 エーカー（1986 対 mid-eighties）。**
   🔴 **栽培面積の合計については現行版が `28 acres` と正確に整合するが、総面積 198 エーカーはどちらの版とも一致しない。**
   → **どちらが現行の公式見解かの照会案件。**

6. ⚠️ 🏛 **Fish Friendly Farming の認証内容。**
   🔴 **名簿は 2 敷地を掲載するが、**取得年・認証番号・対象面積**を返さない。**
   🔴 **かつ蔵はこの認証を 1 度も名乗っていない。取得後に告知していないのか、名簿側が先行しているのかを確認したい。**

7. ⚠️ 🔴 **法人名。**
   **蔵のサイト設定の `legal_entity` は空文字列であり、`/terms/` も「the owner of this website」としか書かない。
   TTB・CA SOS・CA ABC の 3 経路がすべて塞がっているため、この蔵の法人格が特定できていない。**
   → 🔴 **`D-2026-08-05-08`（surname substring で生産者を折り畳まない）の観点からも、
   SIREN/SIRET に相当する識別子を持たないまま昇格することの是非は検討に値する。**

8. ⚠️ **醸造データ全般。**
   **樽（新樽比率・月数・製樽業者）、発酵容器、マロラクティック、澱引き、アルコール・pH・TA・収穫日・蔵元価格 ——
   蔵はこれらを 1 つも公表しておらず、テクニカルシート PDF も存在しない（機械検索で確認済み）。**
   → **蔵への直接照会、または実ボトルの裏ラベル。**
