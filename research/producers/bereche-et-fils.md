# Bérêche & Fils

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 6 件存在する。928 レコードの export 全体を機械走査し、
> レコード全文（JSON 全体）への部分一致で `bereche` / `bérêche` を持つのは 7 件、うち `producer` 欄が
> `Bérêche et Fils` であるものが 6 件であることを実測した（7 件目は `Domaine Les Monts Fournois` の
> レコードで、本文中にベレッシュ兄弟への言及があるだけの別生産者）。OBP は 2 行。**
> 🔴 **intake の evidence は「canonical キュヴェ 5 件」と書く。これは**正しい** —— 6 レコードが
> 5 つのキュヴェ名（`Rive Gauche Blanc de Noirs Extra Brut` / `Rive Gauche Extra Brut` /
> `Reflet d'Antan Extra Brut` / `Ambonnay Grand Cru Millésimé Extra Brut` / `Le Cran Premier Cru Extra Brut`）に
> 分布し、`Rive Gauche Blanc de Noirs Extra Brut` だけが 2 ヴィンテージ（2014・2017）を持つ。**
> 🔍 **アクセントの格納形：canonical の 6 件はすべて `Bérêche et Fils`（`B` `U+00E9` `r` `U+00EA` `c` `h` `e`）で、
> **NFC 正規化済・表記ゆれ 0**。Gosset `Célébris`/`Celebris` 型の合成/分解の揺れは**本件では発生していない**（実測）。**
> 🔒 **canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— **`www.bereche.com` 本体・同ドメイン配信の `Livret 2026` PDF・ボトルラベル画像**
> `📄` **生産者著作だが現行サイトから消えている資料** —— **Internet Archive 経由で取得した旧 `bereche.com`（2015／2018／2019 年版）**
> `🏛` **公的登録簿／規制一次資料** —— **INAO 公示 AOC Champagne 明細書／委任規則 (EU) 2019/33 附属書 III／
>    `recherche-entreprises.api.gouv.fr`（INSEE・RNE）／Agence Bio opendata／Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 一次資料: **`https://www.bereche.com/`**
> 走査元: **`robots.txt` → `sitemap.xml` を機械列挙。**🔴 **sitemap は 6 URL しか持たない**が、
> HTML から `/nos-vins-de-champagne/<slug>` の 10 キュヴェページ、`/mention` `/policy` `/leaflet2026`、
> および `/en/` 系を抽出し、**FR 19 URL ＋ EN 5 URL を全取得**した。さらに `Livret 2026` PDF（2,290,190 B・
> md5 `0de58c14df7ee8342a94c9a1c7049f53`・`last-modified 2026-04-13`）を取得し `pdftotext -layout` で 25,550 字を抽出した。
> Internet Archive CDX で `bereche.com` ドメイン全体を列挙（HTML 86 URL）し、📄 **旧サイト 3 世代**を回収した。**
> 🔴 **`robots.txt` は 2 行のみ ——`User-Agent: *` ＋ `Sitemap:`。`Disallow` は **1 行も無い**。
> `Crawl-delay` 無し。ClaudeBot / GPTBot を名指しする記述も、AI エージェント宛の指示文も 0 件である。**
> ⚠️ 🔴 **`CDX-45` の判定：`/mention`（mentions légales）第 4 項は「**Toute reproduction, représentation, modification,
> publication, adaptation de tout ou partie des éléments du site … est interdite**」と定める。これは複製・再公表の禁止であり、
> `robot` `moisson` `extraction` `fouille` `aspiration` `données` の語は **0 件**（実測）。
> すなわち **本件では `CDX-45` は成立しない**（robots.txt より厳しい取得禁止条項は無い）。本書は蔵の文章を長文引用していない。**
> 🔴 **サイトには**年齢確認ゲート**がある（`/` への空 POST でセッション Cookie が発行される自己申告式）。
> これは CAPTCHA でもボット挑戦でもないため、規定どおり通過した。🔒 **CAPTCHA・ボット挑戦の回避は一切行っていない。****
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— 行 1 の 2 方向 `candidate` は、**ラベル実読**で決着した。
> しかも決着の中身は「どちらか」ではなく「**canonical の 2 キュヴェは 2 本のワインではない**」である。**
> ✅ 🔴 **蔵のボトル・フロントラベルを実読した（`rive-gauche-detail.png`・300×1140 px を 7 倍拡大）——
> `GRAND VIN DE CHAMPAGNE` / **`Bérêche & Fils`**（筆記体）/ `PROPRIÉTAIRES DE VIGNES` /
> `APPELLATION D'ORIGINE CONTRÔLÉE CHAMPAGNE` / **`RIVE GAUCHE`** / `MILLÉSIME 2016` / `4307 BOUTEILLES PRODUITES`。**
> 🔴🔴 **ラベルのキュヴェ名は `RIVE GAUCHE` の 4 文字だけである。`Blanc de Noirs` は**刷られていない**。階級語も無い。**
> ✅ 🔴 **さらに蔵の全文（FR 19 頁 ＋ Livret 2026 PDF ＋ 📄 旧サイト 3 世代）を機械検索した ——
> `blanc de noirs` の出現は **1 件だけ**で、それは **Antonio Galloni の批評引用文の中**（Mailly-Champagne について）である。
> 🔴 **蔵自身は `Blanc de Noirs` という語を**一度も使っていない**。**
> → 🔴 **`Blanc de Noirs` は**輸入者／メニュー側の語**であって蔵の語ではない。
> したがって canonical の `Rive Gauche Blanc de Noirs Extra Brut` は**生産者資料に証拠経路を持たないキュヴェ名**である。
> 蔵のキュヴェ名に対応するのは `Rive Gauche Extra Brut` の方である。**
> ⚠️ 🔴 **メニューの節が `BLANC DE NOIRS` であることは**状況証拠**であり、本書の判定には**一切使っていない**。
> Batch 18 Philipponnat の先例（節の議論を決め手にしない）を守った。決め手はラベルと蔵の語彙である。**
>
> 🔴🔴 **そして `Rive Gauche` は 1 本であって 2 本ではない —— 蔵の資料が 3 世代にわたって一貫している。**
>
> | 出典 | 年 | `Rive Gauche` の中身 |
> |---|---|---|
> | 📄 **旧 `bereche.com/bereche-et-fils`（2015 取得）** | 2007–2011 の生産実績を列挙 | 🔴 **`100% Meunier`。`Rive Gauche est issu d'une seule parcelle, Maisonselle, à Mareuil le Port`。`Dosage : 3g/L`** |
> | ✅ **現行 `/nos-vins-de-champagne/rive-gauche`** | `Millésime 2020` | 🔴 **`100% Meunier`。`Vallées de la Marne, Mareuil le Port, Parcelles « Maisoncelle » et « La Côte aux Châtaigners »`。`4 386 bouteilles`** |
> | ✅ **`Livret 2026` PDF** | `MILLÉSIME 2022` | 🔴 **`100% MEUNIER`。`VALLÉE DE LA MARNE, MAREUIL-LE-PORT`。`4 200 BOUTEILLES`** |
>
> 🔴 **11 年分の蔵資料が「Rive Gauche ＝ マレイユ＝ル＝ポールのムニエ 100%」で一致する。
> 「ピノ・ノワール主体でヴェル川左岸」という第 2 の Rive Gauche は**存在しない**。**
> → 🔴 **canonical の 2 キュヴェは「2 本のワイン」ではなく、**1 本のワインが 2 つの誤ったキュヴェ文字列に分裂したもの**である。
> ブリーフの `gap vs unreachable` の逆型 —— これは gap でも unreachable でもなく、**canonical 側が作った重複キュヴェ同一性**である。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— 行 2 の `Rilly La Montagne` は**実在する蔵のキュヴェ名**であり、
> `Premier Cru` も**ラベルに刷られている**。メニューは正しい。canonical に無いだけである。**
> ✅ 🔴 **`https://www.bereche.com/nos-vins-de-champagne/rilly-la-montagne` は **HTTP 200 で実在**する。
> ただし `/nos-vins-de-champagne` のグリッドからも、`sitemap.xml` からも、`Livret 2026` の畑マップからも**外されている**（未リンク頁）。
> HTML から slug を機械抽出しなければ到達できなかった。**
> ✅ 🔴 **その頁は完全な fiche である ——`Surface : 0.40 ha` / `Âge des vignes : 36 ans` / `Altitude : 178 m - 22% de pente` /
> `Terroir : Montagne de Reims, Rilly la Montagne « Les Sablons »` / `Assemblage : 100% Pinot Noir - **Millésime 2018**` /
> `Élevage : Fermentation lente en fûts, élevage sur lies, +36 mois de cave sur lattes, prise de mousse sous bouchon liège` /
> `Dégorgement : Décembre 2021` / `Disponibilité : Septembre 2022` / **`Dosage : 3 g/L`**。**
> ✅ 🔴 **📄 そのキュヴェのボトル・フロントラベルを Internet Archive から回収して実読した
> （`rilly-la-montagne-2016.jpg`・650×737 px を 3.5 倍拡大）——
> `GRAND VIN DE CHAMPAGNE` / **`Bérêche & Fils`** / `APPELLATION D'ORIGINE CONTRÔLÉE CHAMPAGNE` /
> **`RILLY-LA-MONTAGNE`**（ハイフン付き・キュヴェ名の位置）/ **`PREMIER CRU`** / `2621 BOUTEILLES - MILLÉSIME 2016`。**
> 🏛 🔴 **INAO 公示 AOC « Champagne » 明細書 第 I 章 II 項 c) を実取得して逐語確認した ——
> 「**le nom de l'appellation peut être complété par la mention " premier cru " pour les vins issus de raisins **récoltés** sur le
> territoire des communes suivantes : … Ludes, Mareuil-sur-Ay, … **Rilly-la-Montagne**, … Trépail …**」。
> **Rilly-la-Montagne は c) 項（`premier cru` のみ）に入り、b) 項（`grand cru` 可の 17 村）には入らない。****
> → 🔴 **行 2 の `Premier Cru` は ①ラベル実読 ②条文の村リスト の**2 経路で正しい**。
> Batch 16 Gaston Chiquet／Batch 18 Philipponnat の「階級は**収穫した村**に付く」規則が、ここでは**メニューを支持する側**に働いた。**
> 🏛 🔴 **さらに同明細書は「commune 名をワイン名として名乗る」こと自体を明文で認めている ——
> 「**Tous les raisins mis en œuvre pour l'élaboration des vins de base sont des raisins provenant de la commune ou du lieu-dit
> considéré … Le nom de la commune peut être associé à « Premier Cru » et « Grand Cru »**」。**
> → 🔴 **すなわち行 2 は「メニューが村名をキュヴェ欄に刷ってしまった」型では**ない**。
> **この蔵は村名をそのままキュヴェ名にする**（`Ambonnay` / `Mailly Champagne` / `Aÿ` / `Cramant` / `Rilly-la-Montagne`）。
> Batch 14 の「3 つの顔を持つ 1 つの欠陥」とは**別物**である。欠陥は canonical 側の**欠落**である。**
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— canonical の `bereche-rive-gauche-2017`（行 1 の唯一の 2017 レコード）は、
> **キュヴェ名・品種・産地・階級・タグのすべてが誤り**である。単なる dosage 汚染ではない。**
>
> | 欄 | canonical `bereche-rive-gauche-2017` | ✅/📄 蔵の資料 | 判定 |
> |---|---|---|---|
> | **`name`** | `Rive Gauche Blanc de Noirs Extra Brut` | ✅ **ラベルは `RIVE GAUCHE` のみ。`Blanc de Noirs` は蔵の語彙に 0 件** | 🔴 **誤り** |
> | **`grapes`** | `Pinot Noir ~60% / Pinot Meunier ~40%` | ✅ 📄 **`100% Meunier`（2015 年版・2020 年版・Livret 2026 の 3 世代一致）** | 🔴🔴 **誤り（品種そのものが違う）** |
> | **`subregion`** | `Ludes Premier Cru — Montagne de Reims` | ✅ **`Vallée de la Marne, Mareuil-le-Port`** | 🔴🔴 **誤り（地方も村も違う）** |
> | **`terroir`** | 「ランス川（ヴェル川）左岸区画」 | ✅ **`Rive Gauche` ＝ **マルヌ川**左岸（Mareuil-le-Port）。蔵は `Vallée de la Marne` と書く** | 🔴🔴 **誤り（川が違う）** |
> | **`tags`** に `Premier Cru` | あり | 🏛 **Mareuil-le-Port は INAO の b) 項にも c) 項にも**入っていない**。階級を名乗れない村である** | 🔴🔴 **誤り。かつ**法的に名乗れない表示**である** |
> | **`dosage`** | `Extra Brut — 3 g/L` | 📄 **旧サイト `Dosage : 3g/L`** | ✅ **一致する（本バッチで唯一の一致）** |
> | **`aging`** | `5+ years sur lie` | ⚠️ **蔵は 2020 年産 `36 mois`、2015 年版 `32 mois`。2017 年産の値は**未取得**** | ⚠️ **検証不能** |
>
> 🔴 **一方 canonical の `bereche-rive-gauche-2020`（`Rive Gauche Extra Brut`）は蔵の頁と**逐語一致**する ——
> `Meunier 100%` / `Mareuil-le-Port` / **`4,386 bottles`**（蔵の `4 386 bouteilles`）/ `two plots` / `harvested August 2020`。
> **同じ canonical の中で、同じ 1 本のワインについて、片方は正確で片方は全面的に誤っている。****
> → 🔴 **`CDX-新規`（提案）：`Rive Gauche` の 2017 レコードは、2020 レコードと**同一キュヴェの別ヴィンテージ**でありながら
> 品種・村・地方・階級が食い違う。**同一キュヴェ名の異ヴィンテージ間で不変欄（品種・村・階級）の整合を検査する仕掛けが無い。****
>
> 🔴 **シャンパーニュ `dosage` の連続汚染 —— 本件は**6 生産者目で初めて外れた**。**
> 🔴 **Billecart-Salmon（19 件）・Roederer・Laurent-Perrier・Krug・Philipponnat（2 件とも）に続く 6 番目として検査したが、
> 行 1 の `Extra Brut — 3 g/L` は蔵の `3g/L` と**一致した**。行 2 は canonical にレコードが無いので比較対象が存在しない。**
> 🏛 🔴 **法定帯の検算：委任規則 (EU) 2019/33 附属書 III A 部を EUR-Lex から実取得し逐語確認した ——
> 「**extra brut … If its sugar content is between 0 and 6 grams per litre.**」。
> Rive Gauche `3 g/L`・Rilly `3 g/L` はいずれも **0–6 g/L 帯に適合する**。**
> ⚠️ 🔴 **ただし Philipponnat のように「3 段すべてが埋まった」わけではない ——
> **`Extra Brut` の語はどちらのフロントラベルにも刷られていない**（実読で確認）。裏ラベル未確認。
> 埋まったのは②数値と③法定帯の 2 段であり、①ラベル表示は**未検証**である。**
>
> 🔴 **農法 —— 蔵は認証を**一つも主張していない**。そして登録簿もそれを裏づける。canonical のタグが誤りである。**
> ✅ 🔴 **蔵の全文（FR 19 頁 ＋ Livret ＋ 📄 旧サイト 3 世代）で `biodynam` **0 件** / `biologique` **0 件** /
> `certifié`（農法の意味で）**0 件** / `special club` **0 件** / `Club Trésors` **0 件**（実測）。**
> 🏛 🔴 **Agence Bio opendata：`?siret=33044752500016` → `nbTotal: 0`、`?nom=bereche` → `nbTotal: 0`。
> **陽性対照** `?nom=drappier` は 3 件（`DRAPPIER HERARD` / `SASU DRAPPIER TERRE NATURE` / `SAS CHAMPAGNE ANDRE DRAPPIER`）を返す。
> **到達失敗ではなく、本当に登録が無い**。**
> 🏛 🔴 **`recherche-entreprises.api.gouv.fr` の `complements` も `est_bio: false`。**
> → 🔴 **canonical の `bereche-rive-gauche-2020` / `-reflet-dantan-nv` / `-ambonnay-2018` に付く `Biodynamic` タグ、
> および `bereche-le-cran-2015` の「Special Club certified」記述は、**生産者資料にも公的登録簿にも根拠が無い**。** → §Canonical Conflict ④
> ✅ 🔴 **蔵が実際に書いていること（`/a-la-vigne`・Vincent BERECHE 署名の逐語）——
> 「**nos terres sont labourées, et nous jouons avec les adventices … La bonne gestion de ce couvert végétal nous permet de nous
> priver d'**herbicide**, d'**insecticide**, d'**anti-pourriture**. … La fertilisation est **organique** … aucun traitement n'est
> systématique … nous nous classons parmi les domaines qui traitent le moins, avec des **Indices Fréquence Traitement** les plus
> faibles de la Champagne.**」**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Bérêche & Fils`**（`ê` 曲折・アンパサンド）。`source_quality_flags` は 2 行とも **空** |
| **Canonical Name** | 🔍 **`Bérêche et Fils`**（6 レコードすべて。NFC・表記ゆれ 0） |
| 🔴 **蔵の正式表記** | 🔴🔴 **一意に決まらない。蔵自身の資料が **3 通りに割れている**（Batch 16「生産者自身の資料が自己矛盾」の再現）**<br>✅ 🔴 **① ボトル・フロントラベル（2 本とも実読）＝ **`Bérêche & Fils`**（`é` 鋭 ＋ **`ê` 曲折** ＋ `&`）**<br>✅ **② `Livret 2026` PDF 本文 ＝ `Pierre **BÉRÊCHE**` / `Jean-Pierre **BÉRÊCHE**`（曲折）**<br>✅ **③ 英語版 `<title>` ＝ `Champagne **Bérêche** et Fils`（曲折）**<br>⚠️ 🔴 **④ **フランス語版**の `<title>`・フッター ＝ `Champagne **Bérèche** et Fils` / `Maison **Bérèche** et Fils`（**`è` 重**）**<br>⚠️ **⑤ `shop.bereche.com` の `<title>` ＝ `Bérèche & Fils - Shop`（重）**<br>📄 **⑥ 旧サイト 3 世代（2015／2018／2019）＝ `Maison Bérèche` / `Bérèche et fils`（重）**<br>🔴 **判定：**ラベルが決める**（ブリーフ「ラベルと条文だけが決める」）。正しいのは **`ê`（曲折）**である。
FR 頁の `è` は **蔵自身のサイト上の誤植**であり、同じ蔵の英語頁と PDF と実ラベルがそれを否定する。**<br>🔴 **⚠️ 本件は「フランス語を優先せよ」の**例外**である。ここでは FR 頁の方が誤っており、EN 頁・PDF・ラベルが正しい。そのことを明記する** |
| 🔴 **ラベル上のブランド名** | ✅ 🔴 **`Bérêche & Fils`（筆記体・中央）。上に `GRAND VIN DE CHAMPAGNE`、下に金の細線**<br>🔴 **Rive Gauche のラベルはさらに `PROPRIÉTAIRES DE VIGNES` を持つ**（＝自社畑所有者の表示）<br>🔴 **`APPELLATION D'ORIGINE CONTRÔLÉE` ＋ `CHAMPAGNE`**<br>🔴 **キュヴェ名は最下段：`RIVE GAUCHE` ／ `RILLY-LA-MONTAGNE` ＋ `PREMIER CRU`**<br>🔴 **どちらも生産本数を刷る（`4307 BOUTEILLES PRODUITES` / `2621 BOUTEILLES`）と `MILLÉSIME` 年**<br>⚠️ 🔴 **`Extra Brut` はフロントラベルに**無い**。`Blanc de Noirs` も**無い**** |
| 🔴 **`CDX-40` チェック** | 🔴 **canonical の producer 文字列 `Bérêche et Fils` は、**曲折アクセントについては実ラベル・Livret PDF・EN `<title>` に証拠経路を持つ**。<br>⚠️ **接続詞は canonical が `et`、ラベルが `&`。`et` は 🏛 登記名（`CHAMPAGNE BERECHE ET FILS`）と EN `<title>` に一致するため、**証拠経路はある**。**<br>🔴 **むしろ **OBP の印字 `Bérêche & Fils` の方がラベルと完全一致する**。メニューの綴りは正しい**<br>→ 🔴 **`CDX-40` は**陰性**（証拠経路のない producer 文字列ではない）。ただし canonical とラベルの間に `et`／`&` の差がある** |
| 🔴 **法人名（SIRET 粒度）** | 🏛 ✅ 🔴 **`CHAMPAGNE BERECHE ET FILS`**<br>🏛 **SIREN `330447525` ／ **SIRET `33044752500016`**（siège・`etat A`・事業所 1）／ NAF **`01.21Z`（ブドウ栽培）** ／ nature juridique `5499` ／ `date_creation` **`1984-07-23`** ／ `date_debut_activite` `2008-01-01`**<br>🏛 **`dirigeants` ＝ **`BERECHE RAPHAEL`（1982-09 生・Gérant）** と **`BERECHE VINCENT`（1987-04 生・Gérant）**。2 名のみ**<br>🏛 **住所 `CRAON DE LUDES 51500 LUDES`（commune INSEE `51333`）／座標 `49.146637, 4.095762`**<br>⚠️ 🔴 **サイト真正性ゲート：`/mention` は法人名・住所（`Champagne BERECHE / 33 route de Louvois / 51500 LE CRAON DE LUDES`）を出すが、**RCS・SIRET・TVA を出さない**。<br>🔴 **したがって**住所一致**でゲートを通した（`Craon de Ludes` が登記の siège と一致）。補強として 🏛 RDAP の NS が `NS1/NS2.CPCREATION.FR` であり、`/mention` が自ら「Site intégré, édité & hébergé par : **CP CREATION**, Épernay」と書くことが一致する。✅ **生産者著作として採用する**** |
| ⚠️ 🔴 **同姓の別法人（`CDX-43` が大量に発動）** | 🏛 🔴 **`recherche-entreprises` は姓 `bereche` で **29 法人**を返す。うち **Ludes に 6 法人**が同居する：**<br>🏛 **① `CHAMPAGNE BERECHE ET FILS` SIREN `330447525` / SIRET `33044752500016` / NAF `01.21Z` ← **これが本件****<br>🏛 🔴 **② `GENERATION BERECHE` SIREN `913891230` / SIRET `91389123000017` / **同じ `33 CRAON DE LUDES`** / NAF `68.20B`（不動産）/ 2022-05-19 設立 / 社員は **`BERECHE ALINE` `BERECHE AUGUSTIN` `BERECHE GASTON`** ＝ **Raphaël・Vincent とは別人****<br>🏛 **③ `VINCENT ET SOLINE BERECHE` SIREN `849079074` / 同住所 / NAF `82.11Z` / Vincent が gérant**<br>🏛 **④ `R.BERECHE CONSULT & COLLECTION` SIREN `849068713` / `14 rue Victor Hugo, Ludes` / NAF `70.22Z` / Raphaël が gérant**<br>🏛 **⑤ `JEAN BERECHE` SIREN `380176875` ／ ⑥ `PIERRE BERECHE` SIREN `780394334`（**閉鎖 `etat C`**）**<br>🏛 🔴 **さらに **Verzenay／Verzy に別のベレッシュ栽培家が 5 法人**（`SYLVIE BERECHE` `JEAN-MARIE BERECHE` `SUZY LOHOU (BERECHE)` `LYSIANE JEANMICHEL (BERECHE)` `PASCAL BERECHE`）、**全員 NAF `01.21Z`（ブドウ栽培）**。**🔴 **姓でも村でも NAF でも分離できない。分離は SIRET でのみ成立する**<br>🏛 **⑦ `DOMAINE LES MONTS FOURNOIS` SIREN `917471674` / Ludes / NAF `11.02A`。canonical は**別生産者**として保持しており、その扱いは正しい** |
| 🔴 **所在** | ✅ 🏛 🔴 **`33 route de Louvois, 51500 Le Craon de Ludes, France` ／ `+33 (0)3 26 61 13 28` ／ `maison@bereche.com`**<br>🔴 **①`/mention` ②`/contact` ③`Livret 2026` の裏表紙 ④🏛 INSEE の siège、の 4 経路が一致**<br>⚠️ 🔴 **`Livret 2026` の裏表紙だけ電話を `+33 (0)3 26 **51** 13 28` と刷る（他は `61`）。**蔵の資料内の数字ずれとして記録する** |
| 🔴 **代表** | ✅ 🏛 🔴 **`Raphaël Bérêche` と `Vincent Bérêche` の兄弟。**🏛 **登記の `dirigeants` は 2 名とも `Gérant`**<br>✅ **`/les-hommes` は 13 名を列挙：`Raphaël` `Vincent` `Jérémie` `Patrick` `Xavier D` `Xavier B` `Brice` `Oscar` `Catherine` `Jean-Pierre` `Nelly` `Emma` `Juliette`**<br>🔴 **`Jean-Pierre`（父）が現役でチームに載る。`Juliette` は canonical の Monts Fournois レコードが言う「いとこ Juliette」と符合する（本書は照合していない）**<br>⚠️ **`Chef de Caves` という役職名を蔵は使っていない（実測 0 件）** |
| 🔴 **所有** | ✅ 🔴 **家族経営。**🏛 **登記の `dirigeants` は Bérêche 兄弟のみ。親会社・グループへの言及は蔵の全文で **0 件**、登記にも法人株主の記載は無い**<br>✅ **ラベルが `PROPRIÉTAIRES DE VIGNES` と自称する**<br>🔴 **Philipponnat（Lanson-BCC に完全沈黙）と正反対の、**そもそも親会社が無い**型** |
| ✅ **家系** | ✅ 🔴 **`MAISON FAMILIALE DE TRADITION CHAMPENOISE **DEPUIS 1847**`（トップページ・実測 8 箇所で `1847`）**<br>✅ **`Depuis **5 générations**`（`/a-la-vigne`）**<br>✅ **`Livret 2026` は `Réserve perpétuelle issue des vins de **Pierre BÉRÊCHE**, transmise et mise en bouteille par **Jean-Pierre BÉRÊCHE** depuis **1990**` と書く**<br>🔴 **すなわち世代は Pierre → Jean-Pierre → Raphaël／Vincent** |
| 🔍 **canonical id** | 🔍 **6 件。**`bereche-rive-gauche-2017` / `bereche-rive-gauche-2014` / `bereche-rive-gauche-2020` / `bereche-reflet-dantan-nv` / `bereche-ambonnay-2018` / `bereche-le-cran-2015`<br>🔴 **蔵は現在 **10 キュヴェ**（＋未リンクの `Rilly la Montagne` ＝ 11）を公開する。**canonical は過少**である**<br>🔴 **`Rilly la Montagne`（行 2）・`Les Beaux Regards`・`Campania Remensis`・`Mailly Champagne`・`Aÿ Grand Cru`・`Cramant Grand Cru`・`Brut Réserve`・`Une Champagne` の **8 キュヴェが canonical に不在**** |
| 🏛 **ドメイン** | 🏛 **`BERECHE.COM` — Verisign RDAP：登録 **`2013-08-12`**／満了 `2026-08-12`／最終更新 `2025-08-13`／NS `NS1.CPCREATION.FR` `NS2.CPCREATION.FR`**<br>⚠️ 🔴 **`champagne-bereche-et-fils.com` は **DNS 解決しない**。Internet Archive には 2002 年から記録があるが、2021 年以降のスナップショットは **OVH のパーキング頁**（`/__ovh/` 配下）である。**旧ドメインは失効し、現行は `bereche.com` である**<br>⚠️ **`bereche.fr` は A レコードを持つが TCP 接続が拒否される（未到達・アクセスしていない）**<br>⚠️ **`champagne-bereche.com` `berecheetfils.com` `champagne-bereche-et-fils.fr` は NXDOMAIN**<br>🔴 **`shop.bereche.com` は実在するが **物販のみ**（Tシャツ・グラス・スケートボード・ノート）。**ワインは 1 本も売っていない**。技術情報は無い** |

---

## Overview

✅ **フランス、シャンパーニュ地方、モンターニュ・ド・ランス北面の **Ludes**（プルミエ・クリュ村）。
本拠は同村の集落 `Le Craon de Ludes` の `33 route de Louvois`。**
✅ 🔴 **`MAISON FAMILIALE DE TRADITION CHAMPENOISE DEPUIS 1847` —— 蔵がトップページに掲げる唯一の年号である。**
✅ 🔴 **現世代は Raphaël と Vincent の兄弟（🏛 登記上の共同 gérant）。父 Jean-Pierre もチームに載る。**

✅ 🔴 **蔵の自己規定（トップページ「Manifeste」の逐語骨子）——
`TRAVAIL DES SOLS - VIEILLES VIGNES - FERMENTATION LENTE SOUS BOIS - ÉLEVAGE SUR LIES - VIN NON FILTRÉ -
PRISE DE MOUSSE SOUS LIÈGE - DÉGORGEMENT MANUEL`。**
🔴 **この 7 語が蔵の全キュヴェを貫く技術的宣言であり、`Livret 2026` と旧サイト 3 世代でも一貫している。**

### 🔴 製品体系（✅ `/nos-vins-de-champagne` の HTML から slug を機械抽出して確定）

| キュヴェ（`/nos-vins-de-champagne/…`） | 蔵が示す中身 | 位置づけ |
|---|---|---|
| ✅ 🔴 **`rive-gauche`** | 🔴 **`Millésime 2020`（Livret は 2022）／`100% Meunier`／`Mareuil-le-Port`（Vallée de la Marne）／区画 `Maisoncelle`・`La Côte aux Châtaigniers`／`4 386 bouteilles`** | 🔴 **OBP 行 1 はここ。**🔴 **`Rive Gauche` ＝ **マルヌ川の左岸**。村名でも畑名でもなく、**川の岸**を指すキュヴェ名である** |
| ✅ 🔴 **`rilly-la-montagne`（未リンク）** | 🔴 **`Millésime 2018`／`100% Pinot Noir`／`0.40 ha`／`178 m - 22% de pente`／lieu-dit `Les Sablons`／`Dosage 3 g/L`** | 🔴🔴 **OBP 行 2 はここ。**🔴 **グリッド・sitemap・Livret 2026 のいずれからも外れている。HTML の slug 抽出でのみ到達した** |
| ✅ **`le-cran`** | ✅ **`Premier Cru`／`Millésime 2016`（Livret は 2018）／`50% Ch + 50% PN`／Ludes Premier Cru／区画 `Le Cran`・`Les Vignes Saint Jean`・`Les Hautes Plantes`／初ヴィンテージ **2004**** | ✅ **canonical は `bereche-le-cran-2015` を保持** |
| ✅ **`les-beaux-regards`** | ✅ **`Premier Cru`／`Millésime 2020`／`100% Chardonnay`／Ludes Premier Cru** | 🔴 **canonical に**不在**** |
| ✅ **`campania-remensis`** | ✅ **`Millésime 2020`／`75% PN + 20% Ch + 5% Ormes rouge`（ロゼ）／Ormes「Les Montées」／単一 3 ha 区画** | 🔴 **canonical に**不在**** |
| ✅ **`mailly-champagne-grand-cru`** | ✅ **`Millésime 2018`／`100% PN`／Mailly-Champagne Grand Cru／2011 年購入区画** | 🔴 **canonical に**不在**** |
| ✅ **`ambonnay-grand-cru`** | ✅ **`Grand Cru`／`Millésime 2018`／`100% PN`／`Les Feuchères`／`2 635 bouteilles`** | ✅ **canonical は `bereche-ambonnay-2018` を保持** |
| ✅ **`ay-grand-cru`** | ✅ **`Grand Cru`／`Millésime 2016`／`75% PN + 25% Ch`／区画 `Froide Terre`・`Brise Pot`** | 🔴 **canonical に**不在**** |
| ✅ **`cramant-grand-cru`** | ✅ **`Grand Cru`／`Millésime 2018`／`100% Chardonnay`／区画 `Bateau`・`Chemin de Chalons`** | 🔴 **canonical に**不在**** |
| ✅ **`brut-reserve`** | ✅ **NV／`30% Ch + 30% Meunier + 40% PN`／`85 000 bouteilles`（Livret は 90 000）** | 🔴 **canonical に**不在**。蔵の**主力**である** |
| ✅ **`reflet-d-antan`** | ✅ **NV／同 3 品種／**réserve perpétuelle depuis 1990**／`1 200 magnums` **のみ**** | ⚠️ **canonical は `bereche-reflet-dantan-nv` を持つが**内容が違う**（後述）** |
| ✅ 🔴 **`Une Champagne`（Livret のみ）** | 🔴 **`Millésime 2016`／`750 bouteilles`／`102 mois` 熟成／Avize・Cramant・Aÿ・Ambonnay・Mailly・Le Cran・Beauxregards** | 🔴 **サイトに頁が無い。Livret 2026 でのみ発表された新キュヴェ。canonical に不在** |

🔴 **この蔵のキュヴェ命名規則は 2 系統である ——
①**村名そのもの**（`Ambonnay` / `Mailly Champagne` / `Aÿ` / `Cramant` / `Rilly-la-Montagne`）
②**リユ＝ディまたは概念名**（`Le Cran` / `Les Beaux Regards` / `Rive Gauche` / `Campania Remensis` / `Reflet d'Antan`）。**
→ 🔴 **したがって「メニューに村名が刷ってあるからキュヴェ欄の誤り」という推論は、**この蔵には適用できない**。**

⚠️ 🔴 **蔵の 2 資料でヴィンテージが 1 世代ずれている ——サイトのキュヴェ頁は Livret 2026 より**1 リリース古い**
（Rive Gauche：サイト 2020／Livret 2022、Le Cran：2016／2018、Ambonnay：2018／2020、Cramant：2018／2020、
Mailly：2018／2020、Aÿ：2016／2018、Campania：2020／2022、Beaux Regards：2020／2022）。
**サイトは更新が止まっている。Livret 2026 が最新である。****

🔍 **THÉSEUS における状態は「2 行に対して 6 レコード、うち行 1 に該当しうるものが 2 件、行 2 に該当するものが 0 件」。**

---

## History

⚠️ **前置き。蔵は年表頁を持たない。年を明示する記述は極めて少ない。本節はその少数の記述だけで構成する。
空白を第三者の記述で埋めることはしない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **1847** | 🔴 **`MAISON FAMILIALE DE TRADITION CHAMPENOISE DEPUIS 1847`。**🔴 **Ludes の畑について蔵は `3HA DEPUIS **1847**` と書く（Livret の畑マップ）。**⚠️ **創業者名も、1847 年に何が起きたかも蔵は書いていない** | ✅ **トップページ／`Livret 2026`** |
| ⚠️ **1955** | ⚠️ **Ormes の畑 `3,8 HA DEPUIS 1955`（Livret）／`3Ha depuis 1955`（サイト）** | ✅ **畑マップ** |
| ⚠️ **1961／1964／1969／1970／1973** | ⚠️ 📄 **区画の植樹年。**📄 **旧サイト：`Les Crans d'en haut` Chardonnay **1969**、`vigne St Jean` Pinot Noir **1973**、`Les Beaux Regards` **1964**、`Les Clos` **1970**。**✅ **現行：Rive Gauche の `Maisoncelle` は **1969** 植樹** | ✅ 📄 **キュヴェ頁** |
| ⚠️ **1980** | ⚠️ **Mareuil-le-Port（Rive Gauche）の畑 `3,25 HA DEPUIS 1980`（Livret）／`3Ha depuis 1980`（サイト）** | ✅ **畑マップ** |
| 🏛 **1984-07-23** | 🏛 **`CHAMPAGNE BERECHE ET FILS`（SIREN `330447525`）の `date_creation`** | 🏛 **INSEE / RNE** |
| 🔴 **1990** | 🔴 **`Reflet d'Antan` の réserve perpétuelle 開始 ——「**Réserve perpétuelle issue des vins de **Pierre BÉRÊCHE**, transmise et mise en bouteille par **Jean-Pierre BÉRÊCHE** depuis **1990**.**」**<br>🔴 **canonical は「**since 1985**」と書く。**7 年ずれる**** | ✅ **`Livret 2026` ／ `/nos-vins-de-champagne/reflet-d-antan`** |
| 🔴 **2004** | 🔴 **`Le Cran` の初ヴィンテージ ——「**le premier millésime fut produit en **2004**「** | ✅ **`Livret 2026` ／ `/nos-vins-de-champagne/le-cran`** |
| ⚠️ **2011** | ⚠️ **Mailly-Champagne Grand Cru の区画取得（`0,5 HA DEPUIS 2011`・「**Magnifique parcelle achetée en 2011**」）** | ✅ **キュヴェ頁／畑マップ** |
| 🏛 **2013-08-12** | 🏛 **`BERECHE.COM` 登録** | 🏛 **Verisign RDAP** |
| ⚠️ **2014** | ⚠️ **Trépail（Premier Cru）と Ambonnay（Grand Cru）の畑取得（`DEPUIS 2014`）** | ✅ **畑マップ** |
| ⚠️ **2016** | ⚠️ **Cramant（Grand Cru）の畑取得（`DEPUIS 2016`）** | ✅ **畑マップ** |
| ⚠️ **2018-08-30 〜 09-09** | ⚠️ **2018 年の収穫（`Vendange du 30 août au 9 septembre 2018` / `Moyenne cuverie 10,9°`）。**🔴 **行 2 のヴィンテージ 2019 ではない**（後述） | ✅ **`Livret 2026`** |
| ⚠️ **2020** | ⚠️ **Aÿ-Champagne（Grand Cru）の畑取得（`2 HA DEPUIS 2020`）。**⚠️ **収穫は `22 août au 8 septembre 2020` / `Moyenne cuverie 10,8°`** | ✅ **畑マップ／`Livret 2026`** |
| 🔴 **2021** | 🔴 **「**Il y a des années compliquées dans la vie d'un vigneron, et 2021 en fait partie.**」黒霜（4/7 に -7,5℃）・白霜（4/14）・5/5 の再度の霜・5/20 からのべと病 → Rot Gris → 7/14 に 200 mm の降雨で Rot brun。**収穫開始は 9/15**、発酵終了は **11/18**** | ✅ **`/a-la-vigne`** |
| ⚠️ **2022** | ⚠️ **`Vendange du 29 août au 13 septembre 2022` / `Moyenne cuverie 10,9°`。Rive Gauche は **8/31 に収穫・10,6°**** | ✅ **`Livret 2026`** |
| 🔴 **2023** | 🔴 **「**les vendanges les plus chaudes jamais enregistrées avec une température moyenne de 23,2 °C**」（前記録 2022 を +3,2℃ 上回る）** | ✅ **`/a-la-vigne`** |
| ⚠️ **2025** | ⚠️ **Verzenay（Grand Cru）の畑取得（`0,60 HA DEPUIS 2025`）。**🔴 **サイトの畑マップには**まだ載っていない**（Livret のみ）** | ✅ **`Livret 2026`** |
| ⚠️ **2026 現在** | ⚠️ **「**En raison d'importants travaux d'agrandissement et de modernisation nous ne sommes pas en mesure d'accueillir des visiteurs**」（拡張・近代化工事のため訪問受入停止）**<br>⚠️ **「**L'ensemble des vins du domaine est actuellement réservé à notre clientèle historique**」（全ワインが既存顧客向け）** | ✅ **`/contact`** |

⚠️ 🔴 **蔵が年を書いていないこと：**1847 年の創業者と創業の実態、Pierre → Jean-Pierre → Raphaël／Vincent の各世代交代年、
`Rive Gauche` の初ヴィンテージ、**`Rilly-la-Montagne` キュヴェの初ヴィンテージと終了年**、
`Crus Sélectionnés`（📄 旧サイトにあったネゴシアン・レンジ）の開始・終了年、コルク打栓（prise de mousse sous liège）への移行年。

---

## Location

| | |
|---|---|
| **Country** | **France** |
| **Region** | **Champagne** |
| 🔴 **蔵の所在** | ✅ 🏛 **`33 route de Louvois, Le Craon de Ludes, 51500 Ludes`（Montagne de Reims 北面）** |
| 🔴 **ラベル上の産地表示** | ✅ 🔴 **2 本とも `APPELLATION D'ORIGINE CONTRÔLÉE` ＋ `CHAMPAGNE`（600 dpi 相当に拡大して実読）**<br>🔴 **`RILLY-LA-MONTAGNE` のラベルだけが**キュヴェ名の位置に村名**を刷り、その直下に `PREMIER CRU` を刷る**<br>🔴 **`RIVE GAUCHE` のラベルには**階級語が無い**。これは正しい —— Mareuil-le-Port は階級を名乗れない村である** |
| 🏛 **その階級表示の法源** | 🏛 🔴 **INAO 公示 AOC « Champagne » 明細書 第 I 章 II 項 b)・c)（`3-CDC-Champagne-PNO.pdf`・25 頁・928,728 B）**<br>🏛 **b)（`grand cru` と `premier cru` の両方）17 村：`Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy`**<br>🏛 🔴 **c)（`premier cru` のみ）41 村：`… **Ludes**, Mareuil-sur-Ay, … **Rilly-la-Montagne**, … **Trépail** …`**<br>🔴 **条文は「**pour les vins issus de raisins **récoltés** sur le territoire des communes suivantes**」—— **収穫した村**に付く**<br>🔴 **当てはめ：**`Rilly-la-Montagne` = **Premier Cru**（c 項）／`Ludes` = **Premier Cru**（c 項）／`Trépail` = **Premier Cru**（c 項）／
`Ambonnay` `Mailly-Champagne` `Cramant` `Ay` `Verzenay` = **Grand Cru 可**（b 項）／
🔴 **`Ormes` と `Mareuil-le-Port` は**どちらの項にも無い** → 階級を名乗れない**<br>🔴 **蔵のラベルとキュヴェ頁の階級表記は、この村リストと **8 村すべてで一致する**（実測）。誤りは 0 件** |
| ⚠️ 🔴 **`CDX-30` の再現確認** | 🏛 🔴 **INAO の PDF URL は毎回 `file` で本体検証した。**🔴 **対照として推測 URL（`info.agriculture.gouv.fr` の別 ID）を叩くと **HTTP 200 で 8,354 B の HTML** が返り、`file` は `HTML document text` と判定した。**ブリーフの警告どおりの失敗が本セッションでも再現した**。実際に採用したのは PDF と判定された `3-CDC-Champagne-PNO.pdf` のみである** |

### 🔴 蔵が公表する畑 —— **3 つの数字が食い違う（生産者内部の矛盾）**

| 出典 | 総面積 | 村ごとの内訳 |
|---|---|---|
| ✅ **`/a-la-vigne` 本文** | 🔴 **`11.5ha`**（「**travaillent … sur 11.5ha de vignes**」） | — |
| ✅ **`/nos-vins-de-champagne` の畑マップ** | 🔴 **合計 **12,6 ha**（本書が加算）** | **Ormes 3 ／ Ludes 2,5 ／ Mailly 0,5 ／ Trépail 1,5 ／ Mareuil-le-Port 3 ／ Ambonnay 0,4 ／ Aÿ 1,3 ／ Cramant 0,4** |
| ✅ 🔴 **`Livret 2026` の畑マップ** | 🔴 **合計 **16,65 ha**（本書が加算）** | **Ormes 3,8 ／ Ludes 3 ／ Mailly 0,5 ／ Trépail 2,5 ／ Mareuil-le-Port 3,25 ／ Ambonnay 0,5 ／ Aÿ 2 ／ Cramant 0,5 ／ **Verzenay 0,60（2025 取得・サイトに未反映）**** |

⚠️ 🔴 **本書は「どれが正しい」と断定しない。**3 つとも蔵の資料である。**
🔴 **確実に言えるのは ①サイト本文の `11.5ha` は**サイト自身の畑マップの合計（12,6）とも合わない** ②Livret はサイトより
**4 ha 以上大きく、村ごとにも一様に大きい** ③Verzenay の 0,60 ha は Livret にしか無い、の 3 点である。**
🔴 **Batch 16「生産者自身の資料が自己矛盾」の再現例として記録する。**

### 🔴 OBP 2 行の畑（蔵の記述の逐語要旨）

| | 🔴 **Rive Gauche**（行 1） | 🔴 **Rilly-la-Montagne**（行 2） |
|---|---|---|
| **村・地方** | ✅ **`Mareuil-le-Port`（`Vallée de la Marne`）** | ✅ **`Rilly la Montagne`（`Montagne de Reims`）** |
| **区画（lieu-dit）** | ✅ **`Maisoncelle`（1969 年植樹・中腹・**北向き**）＋ `La Côte aux Châtaigniers`（急斜面）**<br>📄 **旧サイトは `Maisonselle` と綴る（1 字違い・蔵の誤植）** | ✅ **`Les Sablons`** |
| **面積** | ⚠️ **キュヴェ頁に無し。畑マップの Mareuil-le-Port は `3 ha`（サイト）／`3,25 ha`（Livret）** | ✅ 🔴 **`0.40 ha`**（キュヴェ頁が明記） |
| **樹齢** | ✅ **`54 ans`（2020 年版）／`56 ans`（Livret 2022 年版）** | ✅ **`36 ans`** |
| **標高・傾斜** | ⚠️ **公表なし** | ✅ 🔴 **`178 m - 22% de pente`** |
| **土壌** | ✅ **`sol argilo-marneux`＋`coquillages fossilisés`（粘土マルヌ質＋化石貝殻）**<br>📄 **旧サイト：`sables argileux` の下にすぐ `tuffeau` と `pierres meulières`** | ✅ **`Sol peu profond, très calcaires et sableux en surface`（浅い土壌・表層は非常に石灰質かつ砂質）** |
| 🏛 **階級** | 🏛 🔴 **無し（Mareuil-le-Port は b)c) いずれにも不在）。ラベルにも無い** | 🏛 ✅ 🔴 **`Premier Cru`（c 項）。**ラベルに刷られている**** |

❓ **公式に無い**: 各区画の標高（Rive Gauche）、植栽密度、台木、剪定方式、収量（ha あたり）、
Rilly の畑をいつ取得したか（Livret のマップに**載っていない**）、買いブドウの比率。
✅ **ただし Livret は買いブドウの存在を自ら明記する ——`NOS VIGNERONS PARTENAIRES : TRÉPAIL Premier Cru, AMBONNAY Grand Cru,
CRAMANT Grand Cru`／「**Ils nous fournissent des raisins issus d'une viticulture propre**」。**
🔴 **すなわち Trépail・Ambonnay・Cramant には**パートナー栽培家の果実**が入る。Rive Gauche と Rilly については記載が無い。**

---

## Farming

### ✅ 蔵が自分で書いていること（`/a-la-vigne`・**Vincent BERECHE 署名の逐語**）

- ✅ **`nos terres sont **labourées**, et nous jouons avec les **adventices** afin de réguler la vigueur de nos vignes et ainsi limiter les maladies`**（耕起し、雑草を使って樹勢を調整する）
- ✅ 🔴 **`La bonne gestion de ce couvert végétal nous permet de nous priver d'**herbicide**, d'**insecticide**, d'**anti-pourriture**`**（除草剤・殺虫剤・防腐剤を使わない）
- ✅ **`La fertilisation est **organique**, nous nourrissons la faune, qui à son tour nourrit la flore ; le sol fonctionne`**
- ✅ 🔴 **`Toutes nos interventions durant la saison végétative sont régies en fonction du **seuil de tolérance à la maladie**, ainsi **aucun traitement n'est systématique** et nous adaptons la dose au végétal`**
- ✅ **`le domaine ne rejette **aucun effluent**, et retraite chacun de ses déchets`**
- ✅ 🔴 **`nous nous classons parmi les domaines qui traitent le moins, avec des **Indices Fréquence Traitement** les plus faibles de la Champagne`**
- ✅ **`Vincent et Raphaël, accompagnés de gens du métier travaillent de manière rigoureuse et passionnée sur **11.5ha** de vignes`**
- ✅ **`Depuis **5 générations** … ils travaillent main dans la main avec leur équipe`**

✅ 🔴 **`/a-la-vigne` は「Historique des vendanges」として 2020〜2023 年の作柄を蔵自身の長文で公表する（本節冒頭の History 参照）。
これは fiche technique ではないが、**per-vintage の一次記述**としては本バッチで最も厚い部類である。**

### 🏛 🔴 公的登録簿による照合（**陽性対照つき**）

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Agence Bio opendata**<br>`opendata.agencebio.org/api/gouv/operateurs/` | 🔴 **`?siret=33044752500016` → `{"nbTotal":0,"items":[]}`**<br>🔴 **`?nom=bereche` → `{"nbTotal":0,"items":[]}`**<br>🔴 **陽性対照：`?nom=drappier` → `nbTotal: 3`（`DRAPPIER HERARD` / `SASU DRAPPIER TERRE NATURE` / `SAS CHAMPAGNE ANDRE DRAPPIER`）。**API は生きている。到達失敗ではない**<br>→ 🔴 **`CHAMPAGNE BERECHE ET FILS` は Agence Bio に **登録が無い**。有機認証（AB／EU bio）は **畑にも醸造にも存在しない**** |
| 🏛 **`recherche-entreprises.api.gouv.fr` の `complements`** | 🔴 **`est_bio: false` / `est_rge: false` / `est_patrimoine_vivant: false` / `est_ess: false`。**Agence Bio 側と整合する** |
| 🏛 ⚠️ **HVE 認証事業者名簿** | ⚠️ 🔴 **本調査では照会**していない**。理由：**蔵が HVE を一度も主張していない**（全文で `HVE` `Haute Valeur` 0 件）。<br>🔴 **⚠️ したがって「HVE でない」ことを本書は証明していない** |
| 🏛 ⚠️ **Demeter France / Biodyvin** | ⚠️ 🔴 **照会していない。理由：蔵は `biodynam` を **1 度も使っていない**（FR 19 頁 ＋ Livret ＋ 旧サイト 3 世代で 0 件）。主張の無い認証を登録簿で潰す作業は本件では優先しない**<br>🔴 **⚠️ 「Demeter でない」ことの証明はしていない。**ただし canonical の `Biodynamic` タグは**蔵の主張ではない**ことは確定した** |
| 🏛 ⚠️ **Club Trésors de Champagne（Special Club）** | ⚠️ 🔴 **蔵の全文で `Special Club` **0 件** / `Club Trésors` **0 件** / `Trésors` **0 件**（実測）。**ボトルも Special Club 特有の瓶形ではない**（Rive Gauche・Rilly とも通常のシャンパーニュ瓶）<br>🔴 **⚠️ Club の公開会員名簿は本調査で照会していない。「会員でない」とは言わない** |
| 🏛 ⚠️ **TTB COLA（米国輸入ラベル）** | ⚠️ 🔴 **取得できなかった。**§Sources に詳述。🔒 **回避は一切行っていない** |

### 🔴🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **Batch 10 の「認証日 vs 収穫年」ルールは**本件では発動しない**。理由は単純で、**当てはめるべき認証が 1 つも存在しない**からである。**
🔴 **蔵は認証を主張せず、登録簿にも登録が無い。したがって 2017 年産にも 2019 年産にも、農法認証は**どちらの方向にも主張できない**。**

🔴 **言ってよい（＝蔵が自分の言葉で書いている、恒常的な実践）：**
**「畑は耕します。雑草を敵にせず、樹勢の調整に使います。そのおかげで除草剤も殺虫剤も防腐剤も使いません。
肥料は有機質のみ。防除は『病気の許容閾値』で判断していて、決まった散布は一つもありません。
シャンパーニュで最も散布回数（IFT）が少ない生産者の一つだと蔵自身が書いています。」**

🔴 **言わない：**
**「ビオ（オーガニック）です」——** 🏛 **Agence Bio に登録が 0 件。蔵も `biologique` を一度も書かない。**
**「ビオディナミです」——** ✅ **蔵の全文で `biodynam` **0 件**。canonical のタグであって蔵の主張ではない。**
**「スペシャル・クラブです」——** ✅ **蔵の全文で **0 件**。canonical の記述であって蔵の主張ではない。**

❓ **公式に無い**: 被覆作物の草種、堆肥の内容、耕起回数、収量制限の数値、IFT の実数、
馬耕の有無、パートナー栽培家（Trépail・Ambonnay・Cramant）の農法の詳細。

---

## Winemaking

### 🔴 蔵の恒常的な製法（トップページ「Manifeste」の 7 語＋各キュヴェ頁）

✅ 🔴 **`FERMENTATION LENTE SOUS BOIS`（木樽での緩慢発酵）／`ÉLEVAGE SUR LIES`（澱の上での熟成）／
`VIN NON FILTRÉ`（**無濾過**）／`PRISE DE MOUSSE **SOUS LIÈGE**`（**コルク打栓での瓶内二次発酵**）／
`DÉGORGEMENT MANUEL`（**手作業デゴルジュマン**）／`TRAVAIL DES SOLS` ／ `VIEILLES VIGNES`。**
📄 🔴 **旧サイト（2015）も全キュヴェで `Tirage sous liège` と書く。**コルク打栓は少なくとも 2015 年以前からの一貫した方針である。**
🔴 **例外は `Brut Réserve` で、📄 旧サイトは `Prise de mousse : **sous capsules**, 24 mois` と書く（＝主力 NV は王冠）。**
✅ 🔴 **`/a-la-vigne`（2021 年の記述）：「**Les vins ont été vinifiés comme chaque année, longtemps sur lies et bien sûr, **sans aucune filtration**.**」**

### 🔴 ✅ OBP 2 行の per-vintage データ —— **どちらも取得できていない**

| 項目 | 🔴 **Rive Gauche 2017**（行 1） | 🔴 **Rilly-la-Montagne 2019**（行 2） |
|---|---|---|
| 🔴 **蔵が公開する最寄りのヴィンテージ** | ✅ **`Millésime 2020`（サイト）／`MILLÉSIME 2022`（Livret 2026）**<br>📄 **旧サイト（2015）は 2007–2011 の生産本数を持つ**<br>🔴 **2017 年産の fiche は**存在を確認できなかった**** | ✅ **`Millésime 2018`（サイト・未リンク頁）**<br>📄 **ラベル画像は `MILLÉSIME 2016`**<br>🔴 **2019 年産の fiche は**存在を確認できなかった**** |
| 🔴 **キュヴェ同一性** | ✅ 🔴 **確定（ラベル `RIVE GAUCHE` を実読）** | ✅ 🔴 **確定（ラベル `RILLY-LA-MONTAGNE` ＋ `PREMIER CRU` を実読）** |
| 🔴 **品種（キュヴェとして不変）** | ✅ 🔴 **`100% Meunier`（2015／2020／2022 の 3 世代一致）** | ✅ 🔴 **`100% Pinot Noir`（2018 年版）** |
| 🔴 **村・区画** | ✅ **`Mareuil-le-Port` / `Maisoncelle` ＋ `La Côte aux Châtaigniers`** | ✅ **`Rilly la Montagne` / `Les Sablons`** |
| 🔴 **醸造** | ✅ **`fermentation lente sous bois` ／ 📄 旧サイトは `fûts de 2 à 5 vins`** | ✅ **`Fermentation lente en fûts, élevage sur lies, +36 mois de cave sur lattes, prise de mousse sous bouchon liège`** |
| 🔴 **熟成（該当年ではない）** | ✅ **2020 年産 `36 mois` ／ 📄 2015 年版 `32 mois`** | ✅ **2018 年産 `+36 mois`** |
| 🔴 **Dosage（該当年ではない）** | 📄 🔴 **旧サイト（2007–2011 期）`Dosage : **3g/L**`**<br>⚠️ **現行頁と Livret は Rive Gauche の dosage を**書いていない**** | ✅ 🔴 **2018 年産 `Dosage : **3 g/L**`** |
| 🔴 **デゴルジュマン（該当年ではない）** | 📄 **旧サイト `Dégorgement : novembre`（月のみ）** | ✅ **2018 年産 `Décembre 2021`／`Disponibilité : Septembre 2022`** |
| 🔴 **生産本数（該当年ではない）** | ✅ **2020 年産 `4 386 bouteilles` ／ Livret 2022 年産 `4 200 bouteilles`**<br>✅ 🔴 **ラベル実読：2016 年産 `**4307 BOUTEILLES PRODUITES**`**<br>📄 **2007 `1697` / 2008 `1622` / 2009 `1666` / 2010 `2 907` / 2011 `4 046`** | ✅ 🔴 **ラベル実読：2016 年産 `**2621 BOUTEILLES**`**<br>⚠️ **2018・2019 年産の本数は未取得** |
| 🔴 **収穫日** | ⚠️ **2017 年は未取得。**⚠️ **Livret は 2018・2020・2022 の 3 年しか持たない**（2022 年の Rive Gauche は `8/31 収穫・10,6°`） | ⚠️ **2019 年は未取得。**🔴 **Livret の 3 年の中に 2019 は無い** |
| ⚠️ **アルコール・pH・TA** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **蔵元価格** | ⚠️ **取得していない。**`shop.bereche.com` は物販のみでワインを扱わない | ⚠️ **同左** |
| 🔍 **OBP 価格** | 🔍 **$440** | 🔍 **$540** |

### 🔴🔴 「2017 年産と 2019 年産の資料が存在しない」ことの**不在証明**

🔴 **ブリーフ規則 4 に従い、**複数経路＋陽性対照**で不在を確かめた。**

| 経路 | 結果 | 陽性対照 |
|---|---|---|
| ✅ **現行サイトのキュヴェ頁** | 🔴 **各キュヴェについて **1 ヴィンテージしか掲載しない**（Rive Gauche = 2020、Rilly = 2018）。過去ヴィンテージの一覧・アーカイブは**存在しない**** | 🔴 **同じ手順で 10 キュヴェ全頁を取得できている。取得手順の失敗ではない** |
| ✅ **`Livret 2026` PDF（2,290,190 B・25,550 字）** | 🔴 **10 キュヴェの現行ヴィンテージのみ。**`Rilly` の語は **0 件**（キュヴェも畑マップも）**。Rive Gauche は 2022 年産のみ** | 🔴 **同 PDF から他 9 キュヴェの完全な fiche を抽出できている** |
| 📄 **Internet Archive CDX（`bereche.com` ドメイン全体）** | 🔴 **`/nos-vins-de-champagne/*` のスナップショットは **1 件も存在しない**（現行サイト構造は Archive に取り込まれていない）**<br>🔴 **旧サイト（2015／2018／2019）は回収できたが、そこにも `Rilly-la-Montagne` **キュヴェ**は**存在しない**（2015 年のラインナップは Brut Réserve / Le Cran / Les Beaux Regards / Rive Gauche / Campania Remensis / Reflet d'Antan / Les Montées の 7 本）** | 🔴 **同じ CDX クエリで HTML 86 URL・旧サイト 3 世代・ボトル画像 3 点を実際に回収した。API は生きている** |
| 📄 **Internet Archive の画像資産** | ✅ 🔴 **`rilly-la-montagne-**2016**.jpg` と `rive-gauche.jpg`（`MILLÉSIME 2016`）を回収した。**どちらも 2016 年産**であり、2017・2019 は無い** | 🔴 **md5 で 3 点すべて相互に別ファイルであることを確認（`5a398a53…` / `268a3ffb…` / `3be96f19…`）** |
| ⚠️ **旧ドメイン `champagne-bereche-et-fils.com`** | ⚠️ 🔴 **DNS 解決せず。Archive の 2021 年以降のスナップショットは **OVH のパーキング頁**（`/__ovh/` 配下のフォント・アイコン）であり、蔵のコンテンツではない** | — |
| ⚠️ **TTB COLA** | ⚠️ 🔴 **挑戦により未取得**（§Sources） | — |

→ 🔴🔴 **結論：**この蔵は per-vintage の fiche technique を「現行ヴィンテージ 1 本ぶんだけ」公開する方式であり、
過去ヴィンテージの技術資料を**アーカイブしない**。したがって 2017 年産 Rive Gauche と 2019 年産 Rilly の
組成・dosage・デゴルジュマン日・生産本数は、**現時点では取得不能**である。**
🔴 **「存在しない」とは言わない。「蔵が公開しておらず、Archive にも残っていない」だけである。**
🔴 **Batch 18 Hubert Lamy の「publishing regression」型が、**穏やかな形で**再現した ——
📄 旧サイト（2015）は全キュヴェに `Dosage` `Dégorgement` `Production`（ヴィンテージ別の本数一覧つき）`Vinification` を載せていたが、
現行サイトはそれを**Rilly の未リンク頁 1 枚を除いて全部落とした**。Livret 2026 にも dosage は 1 件も無い。**

### 🏛 🔴 `Extra Brut` の法定糖分帯 —— 条文で確認した

🏛 🔴 **委任規則 (EU) 2019/33 附属書 III A 部（第 47 条(1)）を EUR-Lex（`CELEX:32019R0033`）から実取得。逐語：**
🏛 **「**extra brut, extra herb, ekstra briutas, ekstra brut, ekstra bruts, zvláště tvrdé, extra bruto, izredno suho, ekstra wytrawne, екстра брют —— If its sugar content is **between 0 and 6 grams per litre**.**」**
🏛 **（参考：`brut nature` は 3 g/l 未満かつ二次発酵後の糖添加なし、`brut` は 12 g/l 未満。）**

| | 蔵の dosage | 帯 | 判定 |
|---|---|---|---|
| **Rive Gauche**（📄 2007–2011 期の値） | 📄 **3 g/L** | 🏛 **0–6 g/l** | ✅ **法定帯に適合する** |
| **Rilly-la-Montagne**（✅ 2018 年産） | ✅ **3 g/L** | 🏛 **0–6 g/l** | ✅ **法定帯に適合する** |

⚠️ 🔴 **ただし Philipponnat のように 3 段すべてが埋まったわけでは**ない**。**
🔴 **①ラベル表示：**`Extra Brut` はどちらのフロントラベルにも**刷られていない**（実読）。裏ラベル未確認 ——**未検証**
②数値：✅ **蔵が `3 g/L` と明記（ただし OBP の該当年ではない）**
③法定帯：🏛 ✅ **適合**
→ 🔴 **本書の判定：OBP の `Extra Brut` を**誤りとは言わない**（数値は帯の中にある）。しかし**正しいと確認したとも言わない**。
Krug で確立した扱い（ラベルの糖分表示が未検証なので「メニュー欠陥とは呼べない」）と同じ位置である。**

---

## Style

🔴 **以下はすべて蔵自身の記述の逐語（要旨）。第三者の評は 1 件も使っていない。**
⚠️ 🔴 **重要：蔵のキュヴェ頁には Antonio Galloni・William Kelley・Bettane & Desseauve・Le Point・RVF・
Bernard Burtschy の批評が**大量に転載されている**。本書はそれらを**一切採用していない**（ブリーフ規則 3・7）。
`Extra-Brut` と `Blanc de Noirs` という語がこの蔵の資料に現れるのは**その批評文の中だけ**である（実測）。**

### ✅ Rive Gauche（行 1・蔵の記述は 2020／2022 年産のもの）

| | 蔵の記述 |
|---|---|
| **土壌と酒質** | ✅ **`Meuniers de la Vallée de la Marne avec comme écrin : Mareuil-le-Port ; sa chair, son sol argilo-marneux et ses coquillages fossilisés, offrent à Rive Gauche une grande **complexité de texture**.`** |
| **区画** | ✅ **`Vieille vigne plantée en 1969 sur le lieu-dit « Maisoncelle », terroir mi-côte **exposition Nord**. Elle est complétée d'une parcelle à forte pente sur la « Côte aux Châtaigniers ».`** |
| **色・香り** | ✅ **`C'est une cuvée **gourmande, saumonée** et les arômes témoignent d'une belle maturité de raisin.`**（＝**サーモン色**。ムニエ 100% だが白ではなく色づく） |
| **味わい** | ✅ **`Le vin est très ouvert, la bouche se présente avec une matière **pleine et ample**, l'ensemble enchante, la bulle est d'une **ardeur exubérante**.`** |
| **フィニッシュ** | ✅ **`La finale est **saline** avec des **amers désaltérants**.`**（塩気と、渇きを癒す苦み） |
| 📄 **旧サイトの位置づけ** | 📄 **`Émouvant, sensible, unique, le **pur Meunier** est chaque année un beau challenge. Cela nécessite une grande précision dans l'élevage … nous privilégions un élevage dans des **fûts de gros volume** pour une meilleure restitution de l'**identité Meunier**.`** |
| 📄 **蔵の合わせ提案** | 📄 **`Un vin de gourmandise à déguster avec des **cochonnailles**.`**（シャルキュトリー） |

### ✅ Rilly-la-Montagne（行 2・蔵の記述は 2018 年産のもの）

⚠️ 🔴 **この頁は技術データだけを載せ、**蔵自身のテイスティングノートを持たない**（4 件の批評引用のみ）。**
🔴 **したがって本書は Rilly の官能記述を **1 行も持たない**。批評は採用しない。**
✅ **蔵が書くのは土壌のみ：`Sol peu profond, très calcaires et **sableux en surface**`（浅く、非常に石灰質で表層は砂質）。
lieu-dit 名 `**Les Sablons**`（＝「砂地」）がそれと符合する。**
✅ **`Altitude : 178 m - 22% de pente`（高標高・緩斜面）。**

⚠️ 🔴 **canonical の `points`（94 / 95 / 89）は第三者評価であり、本書では扱わない。蔵の資料に蔵自身の評点は 1 件も無い。**

---

## Important Cuvées

### 🔍 OBP 該当行（2 行）

#### 行 1 — `obp-beverage-2026-08:18690cbb8b`

| | |
|---|---|
| **節** | 🔍 **`FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS`** |
| **印字** | 🔍 **`Bérêche & Fils` / `'Rive Gauche,' Extra Brut` / `2017`** |
| **価格** | 🔍 **`$440`** |
| **状態** | 🔍 🔴 **`match_state: candidate` / `producer_state: exact` / `cuvee_state: candidate` / `vintage_state: candidate` / `confidence 0.0`** |
| **evidence（逐語）** | 🔍 **①`正規化トークン集合一致: 'Bérêche & Fils' ≡ 'Bérêche et Fils'` ②🔴 `ラベル 'Rive Gauche' が canonical の 2 キュヴェに同程度に該当し一意に決まらない: Rive Gauche Blanc de Noirs Extra Brut, Rive Gauche Extra Brut` ③🔴 `キュヴェが candidate のため vintage 階層は評価しない`** |
| **`_parts`** | 🔍 **`label = "Rive Gauche"` / `printed_rest = "Extra Brut"` / `appellation_display = "Extra Brut"` / `style = "extra brut"` / `rank = null`** |

🔴🔴 **本書の判定：**キュヴェは決着した。レコードは 1 件に決まる。ただし**その 1 件の中身は誤りだらけである**。**

| 候補 | 蔵の資料が言うこと | 判定 |
|---|---|---|
| ⚠️ **`Rive Gauche Blanc de Noirs Extra Brut`**（`bereche-rive-gauche-2017` / `-2014`） | 🔴 **キュヴェ名として**排除**。蔵は `Blanc de Noirs` を一度も書かず、ラベルにも刷らない（実測・実読）**<br>🔴 **しかし**ヴィンテージ 2017 を持つのはこのレコードだけ**である** | 🔴 **名前は誤り。しかし OBP 行 1 が指すのは **`bereche-rive-gauche-2017`** である（2017 を持つ唯一のレコード）** |
| ✅ **`Rive Gauche Extra Brut`**（`bereche-rive-gauche-2020`） | ✅ 🔴 **キュヴェ名として**正しい**。ラベル `RIVE GAUCHE` と一致する**<br>🔴 **しかしヴィンテージは 2020 であり、メニューの 2017 ではない** | 🔴 **名前は正しいがヴィンテージが違う。**行 1 ではない**** |

🔴🔴 **決め手は 2 つあり、どちらも**直接証拠**である：**
**① ✅ **ラベル実読**（`rive-gauche-detail.png` を 7 倍拡大）—— キュヴェ名は `RIVE GAUCHE` の 4 文字のみ。`Blanc de Noirs` は無い。
→ **canonical の 2 キュヴェ名のうち、蔵の名前と一致するのは `Rive Gauche Extra Brut` だけである。****
**② ✅ 📄 **蔵の 3 世代の資料**（2015 旧サイト／2020 現行頁／Livret 2026）が**すべて `100% Meunier`・`Mareuil-le-Port`**。
→ **「PN 60% + ムニエ 40%・ヴェル川左岸・Ludes Premier Cru」という第 2 の Rive Gauche は存在しない。
canonical の 2 キュヴェは 2 本のワインではなく、**1 本が 2 つの文字列に割れたもの**である。****
🔍 ⚠️ **メニューの節 `BLANC DE NOIRS` は状況証拠であり、**本書の判定には一切使っていない**（Batch 18 の先例を遵守）。**

🔴 **matcher の停止理由「キュヴェが candidate のため vintage 階層は評価しない」は、本件でも**逆効果**だった。**
🔍 🔴 **canonical 側のヴィンテージ保有：`Rive Gauche Blanc de Noirs Extra Brut` = **2014・2017** ／ `Rive Gauche Extra Brut` = **2020**。**
🔴 **メニューの印字は `2017`。**ヴィンテージを先に見れば、その場で 1 件に絞れていた。**
`confidence 0.0` は「決められなかった」ではなく「**決めようとしなかった**」である。Philipponnat 行 1 とまったく同じ形状の再現である。** → §Canonical Conflict ①

⚠️ 🔴 **卓上での扱い：**行 1 は `bereche-rive-gauche-2017` に紐づくが、そのレコードの品種・村・地方・階級は**全部誤っている**。
**canonical の値をそのまま読み上げてはならない**（§Staff Notes）。**

#### 行 2 — `obp-beverage-2026-08:40bbb81b8a`

| | |
|---|---|
| **節** | 🔍 **`FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS`** |
| **印字** | 🔍 **`Bérêche & Fils` / `'Rilly La Montagne,' Premier Cru Extra Brut` / `2019`** |
| **価格** | 🔍 **`$540`** |
| **状態** | 🔍 🔴 **`match_state: unresolved` / `producer_state: exact` / `cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence 0.0`** |
| **evidence（逐語）** | 🔍 **①`正規化トークン集合一致: 'Bérêche & Fils' ≡ 'Bérêche et Fils'` ②🔴 `'Bérêche et Fils' の canonical キュヴェ 5 件に一致無し: 'Rilly La Montagne'`** |
| **`_parts`** | 🔍 **`label = "Rilly La Montagne"` / `printed_rest = "Premier Cru Extra Brut"` / `rank = "Premier Cru"` / `style = "extra brut"`** |

✅ 🔴🔴 **本書の判定：**メニューは正しい。canonical に**レコードが存在しない**だけである。これは真正の gap である。**

| 検証 | 結果 |
|---|---|
| 🔴 **`Rilly La Montagne` は蔵のキュヴェか、村名の誤記か** | ✅ 🔴 **蔵のキュヴェである。**`https://www.bereche.com/nos-vins-de-champagne/rilly-la-montagne` が HTTP 200 で完全な fiche を返す（`0.40 ha` / `178 m - 22% de pente` / `Les Sablons` / `100% Pinot Noir` / `Millésime 2018` / `Dosage 3 g/L`）<br>🔴 **⚠️ ただし**未リンク頁**である —— グリッドにも sitemap にも Livret 2026 にも載らない。HTML の slug 抽出でのみ到達した** |
| 🔴🔴 **ラベルに何と刷ってあるか** | ✅ 🔴 **📄 Internet Archive から回収したボトル画像を 3.5 倍拡大して実読 ——<br>`GRAND VIN DE CHAMPAGNE` / `Bérêche & Fils` / `APPELLATION D'ORIGINE CONTRÔLÉE` / `CHAMPAGNE` /<br>**`RILLY-LA-MONTAGNE`**（キュヴェ名の位置・ハイフン付き） / **`PREMIER CRU`** / `2621 BOUTEILLES - MILLÉSIME 2016`** |
| 🏛 🔴 **`Premier Cru` は法的に正しいか** | 🏛 ✅ 🔴 **正しい。**INAO 公示 AOC « Champagne » 明細書 第 I 章 II 項 **c)** の 41 村リストに `Rilly-la-Montagne` が入る（`grand cru` は名乗れない b) 項には**入らない**）。<br>🔴 **条文は「収穫した村」に付くと明記する。この蔵の Rilly の果実は Rilly の `Les Sablons` から来る（蔵が明記）。→ **`Premier Cru` は適法**** |
| 🏛 🔴 **村名をキュヴェ名にしてよいか** | 🏛 ✅ 🔴 **明細書が明文で認める ——「**Tous les raisins mis en œuvre pour l'élaboration des vins de base sont des raisins provenant de la commune ou du lieu-dit considéré … Le nom de la commune peut être associé à « Premier Cru » et « Grand Cru »**」。<br>🔴 **かつこの蔵は同じ規則で `Ambonnay` `Mailly Champagne` `Aÿ` `Cramant` も村名キュヴェにしている（5 本）。**命名は蔵の一貫した方式である**** |
| 🔴 **ヴィンテージ 2019 は実在するか** | ⚠️ 🔴 **確認できなかった。**蔵が公開する Rilly は **2018 年産**、ラベル画像は **2016 年産**、批評引用は 2016 に言及する。**2019 は蔵のどの資料にも出てこない**<br>🔴 **ただし ①この蔵はキュヴェごとに現行 1 ヴィンテージしか公開しない ②Rilly は 2016・2018 の 2 年が確認できており毎年生産ではない可能性がある ③2019 を否定する記述も無い<br>→ ⚠️ 🔴 **「2019 年産 Rilly が存在しない」とは**一切言わない**。取得できていないだけである**** |
| 🔴 **canonical 側** | 🔍 🔴 **`Rilly` を含むレコードは 928 件中 **0 件**（機械走査で実測）。**intake の evidence「canonical キュヴェ 5 件に一致無し」は**正確**である**<br>→ 🔴 **これは `unreachable`（キュヴェ文字列の内側でしか区別できない）では**ない**。**真正の gap** である。<br>ブリーフの「2 本が cuvée 文字列の内側でしか違わないなら gap ではなく unreachable」は本件に**当てはまらない** —— `Rilly-la-Montagne` は他のどのキュヴェとも文字列が衝突しない** |

🔴 **綴りについて：メニューの `Rilly La Montagne`（スペース区切り・`La` 大文字）は、
蔵のサイト頁の見出し `RILLY LA MONTAGNE` と**一致する**。
一方 **ラベルと INAO 条文は `Rilly-la-Montagne`（ハイフン・`la` 小文字）**である。**
🔴 **→ canonical に新規レコードを作るなら、**ラベルと条文の綴り `Rilly-la-Montagne`** を採るべきである。
🔒 **本書は canonical を編集していない。判定の報告のみ。****

### 🔴 canonical が持つ他の 4 件（OBP 外・参考）

🔍 **`bereche-rive-gauche-2014` / `bereche-rive-gauche-2020` / `bereche-reflet-dantan-nv` / `bereche-ambonnay-2018` / `bereche-le-cran-2015`。**
🔴 **本書が偶発的に確認できた範囲でも：**
- 🔴 **`bereche-rive-gauche-2014` は 2017 年版と**同じ誤った内容**（`Pinot Noir ~60% / Pinot Meunier ~40%`・Ludes・Vesle）を持つ。**同じ誤りが 2 レコードに複製されている**
- ✅ **`bereche-rive-gauche-2020` は蔵の頁と**逐語一致**（`Meunier 100%` / `Mareuil-le-Port` / `4,386 bottles`）**
- 🔴 **`bereche-reflet-dantan-nv` は `perpetual reserve … since **1985** by Jean-Pierre Bérêche` と書くが、蔵は **`depuis 1990`** と 2 か所で書く。かつ蔵は `1 200 magnums` **のみ**と書くのに canonical は `2018 base` の通常ボトルとして扱う**
- ✅ **`bereche-ambonnay-2018` の `2,635 bottles` は蔵の `2 635 bouteilles` と一致する。`0.6ha` は蔵の畑マップの `0,4Ha`（サイト）／`0,5 HA`（Livret）と**一致しない****
- ⚠️ **`bereche-le-cran-2015` は蔵が 2015 年産を公開していないため検証できない。ただし `Special Club certified` は蔵の全文に **0 件**である**

🔒 **OBP 外レコードの全面検証は本書の範囲外とし、着手していない（ブリーフ規則 8）。**

---

## Staff Notes

### ✅ 言ってよいこと

1. ✅ **「リュード村の家族蔵です。1847 年からここにいて、いまは 5 代目のラファエルとヴァンサンのベレッシュ兄弟が二人で回しています。」**
2. ✅ 🔴 **「蔵の宣言は 7 語です —— 土を耕す、古木、木樽での緩慢発酵、澱の上での熟成、**無濾過**、**コルクで瓶内二次発酵**、**手作業デゴルジュマン**。王冠ではなくコルクを打って二次発酵させるので、1 本ずつ手で澱抜きします。」**
3. ✅ 🔴 **「『リヴ・ゴーシュ』は **マルヌ川の左岸** という意味です。マレイユ＝ル＝ポールの畑で、**ムニエ 100%**。1969 年植えの古木で、北向きの中腹です。」**
4. ✅ 🔴 **「ムニエだけで造る単一品種のシャンパーニュで、蔵は『**純粋なムニエは毎年が挑戦だ**』と書いています。粘土マルヌ質の土に化石の貝殻が混じるのがこの畑の特徴です。」**
5. ✅ 🔴 **「色は**サーモンがかります**。ムニエ 100% でもロゼではありません。蔵の言葉では『ふくよかで、泡が奔放で、最後に塩気と心地よい苦みが残る』。」**
6. ✅ 🔴 **「生産量はごく小さいです。ラベルに本数が刷ってあって、2016 年は **4,307 本**でした。」**
7. ✅ 🔴 **「『リリー・ラ・モンターニュ』は**村の名前がそのままキュヴェ名**です。この蔵はアンボネイ、マイィ、アイ、クラマンも同じやり方で、村の名前をワインの名前にしています。」**
8. ✅ 🔴 **「リリー・ラ・モンターニュは **プルミエ・クリュ村**です。ラベルにもそう刷ってあります。畑は『レ・サブロン』という区画で、**0.4 ヘクタールだけ**、標高 178 メートル、傾斜 22%。**ピノ・ノワール 100%** です。」**
9. ✅ 🔴 **「土は浅くて、表面は砂質で非常に石灰質。区画名の『サブロン』は『砂地』という意味です。」**
10. ✅ 🔴 **「ドザージュは 3 グラム。2018 年産は 36 か月以上熟成させて、2021 年 12 月に澱抜きしています。」**（🔴 **必ず「2018 年産の数字です」と添える**）
11. ✅ **「畑では除草剤も殺虫剤も防腐剤も使いません。肥料は有機質だけ。散布は『病気の許容閾値』で判断していて、決まった防除は一つもない、と蔵が書いています。」**
12. ✅ 🔴 **「蔵は今、拡張工事のため見学を受け付けていません。ワインも既存の取引先向けに限っている、と自分で書いています。」**

### ⚠️ Must-Not-Say（言ってはならないこと）

1. 🔴🔴 **「リヴ・ゴーシュはピノ・ノワール 60% とムニエ 40% のブレンドです」——** canonical の値であって蔵の値ではない。
   ✅ **蔵の資料は 2015 年・2020 年・2026 年の 3 世代とも `**100% Meunier**`。**ピノ・ノワールは 1% も入っていない。**
2. 🔴🔴 **「リヴ・ゴーシュはランス川（ヴェル川）の左岸です」／「リュードの畑です」——** canonical の記述であって蔵の記述ではない。
   ✅ **`Rive Gauche` は **マルヌ川**の左岸、**マレイユ＝ル＝ポール**（ヴァレ・ド・ラ・マルヌ）である。**川も村も地方も違う。**
3. 🔴🔴 **「リヴ・ゴーシュはプルミエ・クリュです」——** 🏛 **マレイユ＝ル＝ポールは INAO の Premier Cru 村リストにも
   Grand Cru 村リストにも**入っていない**。階級を名乗れない村である。**ラベルにも階級語は無い。**言えば表示規則違反の説明になる。**
4. 🔴 **「リヴ・ゴーシュはブラン・ド・ノワールです」——** 🔴 **蔵は `Blanc de Noirs` という語を**一度も使っていない**（実測）。
   ラベルにも無い。メニューの節見出しであって蔵の言葉ではない。**言うなら「黒ブドウ（ムニエ）だけで造った白」と説明する。**
5. 🔴 **「リリーの 2019 年はこういうワインです」（技術数値を添えて）——** 🔴 **蔵が公開しているのは **2018 年産**である。
   2019 年産の資料は取得できていない。**組成・ドザージュ・熟成・澱抜き日を 2019 年のものとして語ってはならない。**
6. 🔴 **「リヴ・ゴーシュの 2017 年は…」（技術数値を添えて）——** 🔴 **同上。蔵の数字は 2020 年産と 2022 年産、
   および 📄 2007〜2011 年産である。**2017 年産の数字は 1 つも取得できていない。**
7. 🔴 **「ビオ（オーガニック）です」——** 🏛 **Agence Bio に登録が **0 件**（SIRET・名称の両方で照会、陽性対照つき）。
   🏛 登記も `est_bio: false`。蔵も `biologique` を一度も書かない。
8. 🔴 **「ビオディナミです」——** ✅ **蔵の全資料で `biodynam` **0 件**。canonical のタグであって蔵の主張ではない。
9. 🔴 **「スペシャル・クラブ認定です」——** ✅ **蔵の全資料で `Special Club` / `Club Trésors` とも **0 件**。
   canonical の `bereche-le-cran-2015` の記述であって蔵の主張ではない。ボトルもクラブ専用瓶ではない。
10. 🔴 **「ルフレ・ダンタンは 1985 年からのソレラです」——** ✅ **蔵は 2 か所で `**depuis 1990**` と書く。**
    しかも「**ピエール・ベレッシュのワインを、ジャン＝ピエール・ベレッシュが受け継いで 1990 年から瓶詰めしている**」という言い方である。
11. 🔴 **「ドザージュ 2 グラムです」（リヴ・ゴーシュ）——** 🔴 **それは蔵の頁に**転載された批評家の記述**である。
    蔵自身の数字は 📄 旧サイトの `3g/L` のみで、しかも 2007〜2011 年期のものである。**批評家の数字を蔵の数字として語らない。**
12. ⚠️ **「アルコール度数は○%です」／「pH は」——** 蔵は 2 本とも一切公表していない（機械検索で 0 件を確認済）。
13. ⚠️ **「94 点です」「95 点です」——** canonical の `points` は第三者評価であり、蔵の資料に蔵自身の評点は 1 件も無い。
    本書は評点を検証していない。
14. ⚠️ 🔴 **「ベレッシュは『ベレーシュ』と書きます」（`è` で）——** 🔴 **蔵のフランス語頁は `Bérèche` と綴るが、
    **実ラベル・Livret 2026・英語版はすべて `Bérêche`（曲折 `ê`）**である。**ラベルが正しい。**
    メニューの `Bérêche & Fils` はラベルと完全一致しており、**メニューの綴りの方が正確**である。
15. ⚠️ **「9 ヘクタールの蔵です」／「11.5 ヘクタールです」と断定する——** 🔴 **蔵自身が 3 つの数字を持つ
    （本文 `11.5ha` ／ サイトの畑マップ合計 12.6 ha ／ Livret 2026 の畑マップ合計 16.65 ha）。**どれか 1 つを断定しない。**
    言うなら「蔵は 8〜9 の村に小さな区画を持っていて、資料によって合計面積の書き方が違います」と言う。

---

## Akio's Insight

🖋 **Akio 専用。他者は書かない・書き換えない。**

---

## Canonical Conflict

### 🔴🔴 ① `bereche-rive-gauche-2017`（行 1 の該当レコード）は、**キュヴェ名・品種・村・地方・階級のすべてが誤り**

🔍 **`confidence 0.0` の `candidate` であったため、このレコードは誰にも検証されていなかった。**

| 欄 | canonical | ✅/📄 生産者資料 | 判定 |
|---|---|---|---|
| **`producer`** | `Bérêche et Fils` | ✅ **ラベル `Bérêche & Fils`（曲折 `ê`）／🏛 登記 `CHAMPAGNE BERECHE ET FILS`** | ✅ **`CDX-40` 陰性（証拠経路あり）。ただし `et`／`&` の差** |
| 🔴 **`name`** | 🔴 **`Rive Gauche Blanc de Noirs Extra Brut`** | ✅ **ラベルは `RIVE GAUCHE` のみ。`Blanc de Noirs` は蔵の語彙に **0 件**** | 🔴🔴 **誤り** |
| 🔴 **`grapes`** | 🔴 **`Pinot Noir ~60% / Pinot Meunier ~40%`** | ✅ 📄 **`100% Meunier`（3 世代一致）** | 🔴🔴 **誤り（品種構成が根本から違う）** |
| 🔴 **`subregion`** | 🔴 **`Ludes Premier Cru — Montagne de Reims`** | ✅ **`Vallée de la Marne, Mareuil-le-Port`** | 🔴🔴 **誤り（地方・村とも違う）** |
| 🔴 **`terroir` / `terroir_en`** | 🔴 **「ヴェル川左岸」「Left-bank plots along the Vesle river near Ludes」** | ✅ **`Rive Gauche` ＝ **マルヌ川**左岸** | 🔴🔴 **誤り（川が違う）** |
| 🔴 **`tags`** | 🔴 **`Premier Cru` を含む** | 🏛 **Mareuil-le-Port は INAO の b)c) いずれにも不在＝階級を名乗れない** | 🔴🔴 **誤り。かつ**表示規則上、主張してはならない値**である** |
| ✅ **`dosage`** | `Extra Brut — 3 g/L` | 📄 **旧サイト `3g/L`** | ✅ **一致（シャンパーニュ dosage 汚染の連鎖が**初めて途切れた**）** |
| ⚠️ **`aging`** | `5+ years sur lie` | ⚠️ **2017 年産の値は取得できていない** | ⚠️ **検証不能** |
| 🔴 **`description` / `winemaking`** | 🔴 **「ピノ・ノワールとピノ・ムニエのブレンド」「ピノ・ノワール主体のブレンド（一部ムニエ）」** | ✅ **`100% Meunier`** | 🔴🔴 **誤り** |

🔴 **`bereche-rive-gauche-2014` も**同一の誤った内容**を持つ。**誤りが 2 レコードに複製されている。**
🔴 **一方 `bereche-rive-gauche-2020` は蔵の頁と逐語一致する（`4,386 bottles` まで）。**
→ 🔴🔴 **同一キュヴェの 3 レコードのうち、2 件が全面的に誤り、1 件が完全に正しい。
`CDX-新規`（提案）：**同一キュヴェ名の異ヴィンテージ間で、不変であるべき欄（品種・村・地方・階級）の整合を検査する仕掛けが無い。**
🔒 **canonical は読み取りのみ。修正していない。**

### 🔴 ② matcher が vintage 階層を評価しないため、1 件に絞れたはずの候補が 2 件のまま残った

🔍 **行 1 の evidence 逐語：`キュヴェが candidate のため vintage 階層は評価しない`。**
🔍 🔴 **canonical 側の 2 候補のヴィンテージ保有：`Rive Gauche Blanc de Noirs Extra Brut` = **2014・2017** ／
`Rive Gauche Extra Brut` = **2020**。**
🔴 **メニューの印字は `2017`。ヴィンテージを先に見れば、**その場で 1 件に確定**していた。**
🔴 **`confidence 0.0` は「決められなかった」ではなく「**決めようとしなかった**」に近い。**
→ 🔴 **Batch 18 Philipponnat 行 1 で提案した `CDX-新規` が**そのまま再現した**。2 バッチ連続・2 生産者連続である。
**ヴィンテージによる候補フィルタは cuvée 確定の前に走らせられる。**
🔒 **matcher は開いていない。挙動の記述にとどめる（ブリーフ規則 8）。**

### 🔴🔴 ③ `Rilly-la-Montagne` は canonical に 0 件 —— **真正の gap**

🔍 🔴 **928 レコード全文走査で `rilly` を含むレコードは **0 件**。intake の evidence は正確である。**
✅ 🔴 **しかし蔵はこのキュヴェの完全な fiche を公開しており、ボトルラベルも実在し、`Premier Cru` は 🏛 条文で適法である。**
🔴 **さらに canonical に不在のキュヴェは Rilly だけではない —— 蔵の 11 キュヴェのうち **8 つが canonical に無い**
（`Rilly la Montagne` / `Les Beaux Regards` / `Campania Remensis` / `Mailly Champagne` / `Aÿ Grand Cru` /
`Cramant Grand Cru` / `Brut Réserve` / `Une Champagne`）。**主力の `Brut Réserve`（年産 85,000〜90,000 本）すら無い。**
→ 🔴 **`unreachable` ではなく **gap** である。`Rilly-la-Montagne` は他のどのキュヴェ文字列とも衝突しない。**
🔴 **綴りは **ラベルと条文に合わせて `Rilly-la-Montagne`**（ハイフン）を採るべきである。メニューとサイト見出しの `Rilly La Montagne` は
ハイフン無しだが、ラベルと INAO 条文はハイフン付きである。**
🔒 **`REGISTER.md` には一切書いていない。判定の報告のみ。**

### 🔴 ④ `Biodynamic` タグと `Special Club certified` は生産者資料にも登録簿にも根拠が無い

🔍 **canonical は `bereche-rive-gauche-2020` / `-reflet-dantan-nv` / `-ambonnay-2018` の 3 件に `Biodynamic` タグを付け、
`bereche-le-cran-2015` の `description_en` / `winemaking_en` に `Special Club certified` と書く。**
✅ 🔴 **蔵の全資料（FR 19 頁 ＋ Livret 2026 ＋ 📄 旧サイト 3 世代）で `biodynam` **0 件** / `biologique` **0 件** /
`Special Club` **0 件** / `Club Trésors` **0 件**（実測）。**
🏛 🔴 **Agence Bio は SIRET でも名称でも **0 件**（陽性対照 `drappier` = 3 件で API の生存を確認）。🏛 登記も `est_bio: false`。**
→ 🔴 **`Biodynamic` は**事実として誤り**と本書は判定する（主張も認証も存在しない）。
`Special Club` については、Club の会員名簿を本書は照会していないため「**蔵の資料に根拠が無い**」までを言う。**
🔴 **`NDtech` タグ（`bereche-rive-gauche-2020` / `-reflet-dantan-nv` / `-ambonnay-2018`）も同様に蔵の資料に **0 件**である。
蔵が書くのは `prise de mousse sous liège`（コルクでの瓶内二次発酵）であって、栓の商品名ではない。**

### 🔴 ⑤ `bereche-reflet-dantan-nv` は年も形式も蔵と食い違う

| 欄 | canonical | ✅ 蔵の資料 | 判定 |
|---|---|---|---|
| 🔴 **réserve perpétuelle 開始年** | 🔴 **`since **1985** by Jean-Pierre Bérêche`** | ✅ **`issue des vins de **Pierre** BÉRÊCHE, transmise et mise en bouteille par **Jean-Pierre** BÉRÊCHE **depuis 1990**`**（Livret 2026 とサイトの 2 経路） | 🔴 **誤り（**5 年ずれ**、かつ「誰の」の記述も違う）** |
| 🔴 **形式** | 🔴 **通常ボトル前提（`2018 base`・`dosage Brut — 6 g/L`）** | ✅ 🔴 **`PRODUCTION : **1 200 MAGNUMS**`。**マグナムのみ**。蔵は「**Nous avons souhaité protéger cette cuvée avec un format magnum**」と理由まで書く** | 🔴 **誤り** |
| 🔴 **`2/3 replaced annually`** | 🔴 **記載あり** | ⚠️ **蔵の資料に該当記述 **0 件**** | ⚠️ **根拠不明** |
| 🔴 **品種** | `Pinot Noir / Chardonnay / Meunier`（比率なし） | ✅ **`30% CHARDONNAY, 30% MEUNIER, 40% PINOT NOIR`** | ⚠️ **比率が欠落しているだけで誤りではない** |

🔒 **OBP 外レコードであり、本書は全面検証していない。偶発的に確認できた範囲の報告である。**

### ⚠️ ⑥ 蔵自身の資料が食い違う（生産者内部の矛盾・Batch 16 型の再現）

| 項目 | サイト | `Livret 2026` | 📄 旧サイト |
|---|---|---|---|
| 🔴 **蔵の名前の綴り** | 🔴 **FR = `Bérèche`（重）／EN = `Bérêche`（曲折）** | ✅ **`BÉRÊCHE`（曲折）** | 📄 **`Bérèche`（重）** |
| 🔴 **総面積** | 🔴 **本文 `11.5ha` ／ 畑マップ合計 **12,6 ha**** | 🔴 **畑マップ合計 **16,65 ha**（Verzenay 0,60 を含む）** | — |
| 🔴 **各キュヴェのヴィンテージ** | 🔴 **Rive Gauche 2020 / Le Cran 2016 / Ambonnay 2018 / Cramant 2018 / Mailly 2018 / Aÿ 2016** | 🔴 **同 2022 / 2018 / 2020 / 2020 / 2020 / 2018 ——**すべて 1 世代新しい**** | — |
| ⚠️ **Ambonnay の区画名** | ⚠️ **キュヴェ頁 `Les Feuchères`／畑マップ `Les Feucherers`** | ⚠️ **キュヴェ頁 `LES FEUCHERES`／畑マップ `«La Jument»`** | — |
| ⚠️ **Campania Remensis の Chardonnay 比率** | ⚠️ **見出し `20% Chardonnay`／本文「**avec 25% de Chardonnay**」——**同じ頁の中で矛盾**** | ✅ **`20% CHARDONNAY`／本文も `20%`（修正済み）** | — |
| ⚠️ **電話番号** | ⚠️ **`03 26 **61** 13 28`** | ⚠️ **`+33 (0)3 26 **51** 13 28`** | 📄 **`03 26 61 13 28`** |
| ⚠️ **Maisoncelle の綴り** | ✅ **`Maisoncelle`** | ✅ **`Maisoncelle`** | 📄 **`Maisonselle`** |
| ⚠️ **Rive Gauche の区画数** | ⚠️ **2 区画（`Maisoncelle` ＋ `La Côte aux Châtaigniers`）** | ⚠️ **同 2 区画** | 📄 **「**issu d'une **seule** parcelle, Maisonselle**」＝ 1 区画** |

🔴 **本書はどれかを「正」と断定していない。**ラベルと条文で決まる欄（綴り・階級）だけを断定した。**

### 🔴 ⑦ 蔵の「publishing regression」—— 📄 旧サイトの方が技術情報が濃い

📄 🔴 **2015 年版 `bereche.com/bereche-et-fils` は、全 7 キュヴェについて
`La vigne`（区画・植樹年・土壌）／`Assemblage`／`Vinification`（樽の使用回数・打栓方式・熟成月数）／`Personnalité`／
**`Production`（ヴィンテージ別の本数一覧）**／**`Dégorgement`**／**`Dosage`** を載せていた。**
✅ 🔴 **現行サイトは `Dosage` と `Dégorgement` を **Rilly の未リンク頁 1 枚を除いて全部落とした**。
`Livret 2026` にも dosage は **1 件も無い**（実測）。**
→ 🔴 **Batch 18 Hubert Lamy 型の再現。**ただし本件は旧資産が Archive に残っており、回収できた**（Lamy より軽症）。**
🔴 **卓上への含意：この蔵の dosage を語るときは「いつの資料の数字か」を必ず添えること。**

🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~74%)
confidence: Medium-High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 🔴 **法人同定が **SIRET 粒度**で完結した（`33044752500016`・SIREN `330447525`・NAF `01.21Z`・gérant は Raphaël と Vincent）**<br>🔴 **`CDX-43` が**本バッチ最大規模で発動**した —— 姓 `bereche` の法人 **29 件**、うち **Ludes に 6 法人**（同一住所に 3 法人）、**Verzenay／Verzy に別のベレッシュ栽培家 5 法人（全員 NAF 01.21Z）**。すべて列挙して SIRET で分離した**<br>🔴 **`CDX-40` 陰性：canonical の `Bérêche et Fils` は曲折アクセントについてラベル・Livret・EN `<title>` に証拠経路を持つ**<br>🔴 **アクセントの格納形を実測し、Gosset 型の合成/分解の揺れが**無い**ことを確認した**<br>⚠️ **減点：`/mention` が RCS・SIRET・TVA を出さないため、サイト真正性は**住所一致＋RDAP の NS 一致**という間接経路で通した（Philipponnat の完全一致より弱い）** |
| 🔴 **Overview** | 🔴 **High** | 🔴 **製品体系を HTML の slug 機械抽出で確定し、**サイトのグリッドにも sitemap にも Livret にも載っていない `rilly-la-montagne` 頁を発見した**（これが行 2 の決着に直結した）<br>🔴 **キュヴェ命名規則が「村名そのもの」と「リユ＝ディ／概念名」の 2 系統であることを 11 キュヴェの実測から確定した**<br>🔴 **サイトと Livret でヴィンテージが 1 世代ずれていることを 8 キュヴェで実測した** |
| ⚠️ **History** | ⚠️ **Low-Medium** | ⚠️ 🔴 **本ドシエ最弱の節。**蔵は年表を持たず、年を書く記述が極端に少ない**<br>✅ **確定できたのは 1847（創業・畑）／1990（réserve perpétuelle）／2004（Le Cran 初年）／2011・2014・2016・2020・2025（各村の取得年）／🏛 1984-07-23（法人）／🏛 2013-08-12（ドメイン）のみ**<br>🔴 **減点：**創業者名も、Pierre → Jean-Pierre → 兄弟の各世代交代年も、`Rive Gauche` と `Rilly` の初ヴィンテージも、**一つも取れていない**** |
| 🔴 **Location** | 🔴 **High** | 🏛 🔴 **INAO 明細書の村リストを条文から実取得し、蔵の 8 村すべてに当てはめて **階級表記が 1 件も誤っていない**ことを確認した**<br>🏛 🔴 **`Rilly-la-Montagne` が c) 項（premier cru のみ）に入り b) 項に入らないことを逐語で確定 —— これが行 2 の法的裏づけである**<br>🏛 🔴 **`Mareuil-le-Port` と `Ormes` がどちらの項にも無い（＝階級を名乗れない）ことを確定 —— これが canonical の `Premier Cru` タグ誤りの根拠である**<br>🔴 **`CDX-30` の HTTP 200-HTML 罠を対照実験で再現確認し、毎回 `file` で本体検証した**<br>⚠️ **減点：蔵の総面積が 3 通りに割れており、埋められない** |
| ⚠️ **Farming** | ⚠️ **Medium-High** | ✅ **蔵の記述は Vincent 署名の逐語で厚い（除草剤・殺虫剤・防腐剤なし／有機質肥料／閾値判断／IFT 最小／廃水ゼロ）**<br>🏛 🔴 **Agence Bio を **SIRET と名称の 2 経路＋陽性対照**で照会し、**登録 0 件**を確定した。🏛 登記の `est_bio: false` と整合する**<br>🔴 **これにより canonical の `Biodynamic` タグを**事実として誤り**と判定できた**<br>⚠️ **減点：HVE 名簿と Demeter／Biodyvin を照会していない（蔵が主張していないため優先しなかった）。「認証が無い」ことの証明は Agence Bio 系に限られる**<br>⚠️ **`Club Trésors`（Special Club）の会員名簿も未照会** |
| ⚠️ **Winemaking** | ⚠️ **Low-Medium** | 🔴🔴 **本ドシエ最大の穴。**OBP 2 行の**どちらについても per-vintage の技術資料が取得できていない**（Rive Gauche 2017・Rilly 2019）**<br>🔴 **その不在を **5 経路＋陽性対照**（現行サイト／Livret PDF／Archive CDX の HTML／Archive の画像資産／旧ドメイン）で確かめ、「蔵は現行 1 ヴィンテージしか公開しない」という publishing の性質まで特定した。**不在証明としては強い**<br>✅ **キュヴェとして不変の欄（品種・村・区画・製法）は 3 世代の資料で確定した**<br>🏛 **`extra brut` = 0–6 g/l を (EU) 2019/33 から実取得して当てはめたが、**ラベル表示が未検証**のため 3 段のうち 2 段しか埋まっていない**<br>🔴 **減点：組成以外の per-vintage 値（dosage・デゴルジュマン日・生産本数・収穫日）が 2 行とも**空**である** |
| ⚠️ **Style** | ⚠️ **Medium** | ✅ **Rive Gauche は蔵自身の官能記述を逐語で取得した（サーモン色・塩気・渇きを癒す苦み・「純粋なムニエは毎年が挑戦」）**<br>🔴 **減点：**`Rilly-la-Montagne` は蔵自身のテイスティングノートを**持たない**（頁にあるのは批評 4 件のみ）。本書は批評を採用しないため、行 2 の官能記述は **0 行**である**<br>🔴 **かつ蔵の記述は 2020／2022 年産のものであり、OBP の 2017・2019 年産のものではない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴🔴 **本ドシエ最大の成果。**①**行 1 の 2 方向 `candidate` を **ラベル実読**（`RIVE GAUCHE` のみ・`Blanc de Noirs` 無し）と **蔵の語彙の機械検索**（`blanc de noirs` は批評文中の 1 件のみ）という 2 つの直接証拠で決着させ、**メニューの節を一切使わなかった**（Batch 18 の先例遵守）**<br>②**さらに「canonical の 2 キュヴェは 2 本ではなく、1 本が 2 文字列に割れたもの」という**より上流の診断**まで到達した**<br>③**行 2 を **未リンク頁の発見**＋**ラベル実読**（`RILLY-LA-MONTAGNE` ＋ `PREMIER CRU`）＋**条文の村リスト**の 3 経路で確定し、**メニューが正しく canonical が欠落**であることを示した**<br>⚠️ **減点：どちらの行も**該当ヴィンテージそのもの**の資料は無い。ラベルは 2016 年産のものである** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **`bereche-rive-gauche-2017` の **6 欄の誤り**（name・grapes・subregion・terroir・tags・description）を欄ごとに判定し、同じ誤りが 2014 レコードにも複製されていることを示した**<br>🔴 **同一キュヴェの 3 レコードのうち 1 件（2020）が完全に正しいことを対照として示し、`CDX-新規`（不変欄の異ヴィンテージ間整合検査）を導いた**<br>🔴 **matcher の順序欠陥が Philipponnat から**2 バッチ連続で再現**したことを evidence の逐語で特定した**<br>🔴 **`Biodynamic` `NDtech` `Special Club` の 3 つの無根拠タグ／記述を実測 0 件で潰した**<br>🔴 **`Rilly` が真正の gap（unreachable ではない）であることを 928 件走査で確定した** |
| 🔴 **Staff Notes** | 🔴 **High** | 🔴 **12 の言ってよいこと、**15 の Must-Not-Say**。🔴「ピノ 60/ムニエ 40」「ヴェル川左岸／リュード」「プルミエ・クリュ（リヴ・ゴーシュ）」「ブラン・ド・ノワール」「2019 年の数値」「2017 年の数値」「ビオ」「ビオディナミ」「スペシャル・クラブ」「1985 年から」「ドザージュ 2g」「度数・pH」「点数」「`Bérèche` 表記」「面積の断定」の 15 を個別に塞いだ** |
| **総合** | ⚠️ 🔴 **Medium-High — staff-usable、ただし per-vintage は語れない。** | 🔴 **言えること：この蔵が何者か（1847 年からリュードの家族蔵・5 代目の Raphaël と Vincent・SIRET `33044752500016`・自社畑は 8〜9 村に分散）、OBP 2 行が**どのワインか**（行 1 = マレイユ＝ル＝ポールのムニエ 100%・行 2 = リリー＝ラ＝モンターニュ Premier Cru のピノ・ノワール 100%）、ラベルに何と印字されているか（実読）、`Premier Cru` が**条文とラベルの両方で正しい**こと、`Blanc de Noirs` が**蔵の語ではない**こと、農法の実践内容、そして**認証が一つも無い**こと。**<br>🔴 **言えないこと：**OBP 2 行の該当ヴィンテージ（2017・2019）の技術数値は**一つも無い** —— 組成以外の dosage・デゴルジュマン日・生産本数・収穫日・熟成月数。米国輸入ラベル（COLA が挑戦で塞がっている）。蔵の総面積（3 通り）。1847 年の創業者と各世代の交代年。Rilly キュヴェの初年と現況（未リンク頁である理由）。**<br>🔴 **本ドシエの性格：Philipponnat が「per-vintage 資料も法人同定も登録簿照合も全部開通し、塞がっているのは COLA だけ」型だったのに対し、本件は **「キュヴェ同一性・法的階級・法人同定・認証の不在はすべて決着したが、**per-vintage 資料が構造的に存在しない**」型**である。ブリーフが予告した「小さなグロワールは歴史的に失敗する profile」に**部分的に当たった** —— 失敗したのは per-vintage 層だけで、identity 層と法的層は Philipponnat と同等の強度で閉じた。**<br>🔴 **そして本ドシエ最大の価値は 3 点にある —— ①行 1 を**状況証拠（メニューの節）に一切寄りかからず**ラベルと蔵の語彙だけで決着させ、しかも「2 キュヴェは 1 本の分裂である」という上流の診断に到達したこと ②行 2 で「メニューが正しく canonical が欠けている」ことを**未リンク頁の発掘とラベル実読と条文**の 3 経路で確定し、`Premier Cru` の適法性まで示したこと ③canonical のシャンパーニュ汚染が **dosage ではなく品種・村・地方・階級**に及ぶ事例を初めて示したこと（dosage は本件では**正しかった**）。** |

---

## Open Questions

1. 🔴🔴 **`Rive Gauche 2017` と `Rilly-la-Montagne 2019` の fiche technique。**
   🔴 **蔵は現行 1 ヴィンテージしか公開せず、Internet Archive にも現行サイト構造のスナップショットが**1 件も無い**。**
   🔴 **必要な値：組成の確認、**dosage**、デゴルジュマン日、生産本数、収穫日、瓶内熟成月数。**
   → **蔵への直接照会案件（`maison@bereche.com`）。第三者資料では埋めない。**
   ⚠️ **📄 旧サイトの `Dosage : 3g/L`（Rive Gauche・2007–2011 期）と ✅ 現行 Rilly 頁の `3 g/L`（2018 年産）は
   **当該年の値ではない**。卓上でそのまま使わないこと。**

2. 🔴🔴 **`Rilly-la-Montagne` キュヴェの現況 —— なぜ未リンクなのか。**
   ✅ 🔴 **頁は HTTP 200 で生きているが、`/nos-vins-de-champagne` のグリッド、`sitemap.xml`、
   **`Livret 2026` の畑マップとキュヴェ一覧の両方**から外れている。Livret に `Rilly` の語は **0 件**である。**
   ⚠️ 🔴 **仮説は 2 つあり、本書はどちらも消していない ——
   ①区画を手放した／契約が終わり、キュヴェが**廃止された**（頁だけが残っている）
   ②単に Livret 2026 の在庫リストに載らなかっただけで、キュヴェは継続している。**
   🔴 **これは行 2 の在庫可否に直結する。**確認すべき点：Rilly の畑（`Les Sablons` 0.4 ha）を蔵が現在も持っているか、
   最終ヴィンテージは何年か。**
   → **蔵への直接照会案件。**

3. 🔴 **`Bérêche` か `Bérèche` か —— 蔵に確認すべき。**
   ✅ 🔴 **ラベル（2 本とも実読）・`Livret 2026` 本文・英語版 `<title>` は **`ê`（曲折）**。**
   ⚠️ 🔴 **フランス語版 `<title>`・フッター・`shop.bereche.com`・📄 旧サイト 3 世代は **`è`（重）**。**
   🔴 **本書はラベルを採って `ê` と判定したが、**蔵自身が自社サイトの主要言語版で別の綴りを使い続けている**という事実は残る。**
   🏛 **登記は無アクセント（`BERECHE`）で判定材料にならない。**
   → **蔵への照会案件。canonical の `Bérêche et Fils` は現状で妥当だが、`et`／`&` の選択も併せて確認したい。**

4. 🔴 **canonical に無い 8 キュヴェ、特に `Brut Réserve`。**
   🔍 🔴 **canonical はこの生産者について 6 件しか持たず、蔵は 11 キュヴェを公開する。**
   🔴 **主力の `Brut Réserve`（年産 85,000〜90,000 本・蔵の生産量の大半）が canonical に**存在しない**。**
   🔴 **蔵の頁と Livret 2026 から、8 キュヴェすべての組成・区画・生産本数・熟成月数は**取得可能**である
   （dosage を除く）。本書はブリーフ規則 8 に従い着手していない。**
   → **次回の作業対象として明示的に残す。**

5. 🔴 **`bereche-rive-gauche-2014` / `-2017` の誤りの**出所**。**
   🔴 **「ヴェル川左岸」「Ludes Premier Cru」「Pinot Noir ~60% / Pinot Meunier ~40%」という 3 点セットは、
   蔵のどの資料にも、蔵の頁に転載された批評にも**存在しない**（実測）。**
   ⚠️ 🔴 **すなわちこれは「生産者資料の誤読」ではなく、**別の情報源からの混入**か**生成**である。
   同じ内容が 2 レコードに複製されていることも、単発の誤記ではないことを示唆する。**
   🔴 **`Rive Gauche` を「川の左岸」と解釈するところまでは正しく、そこから**間違った川**（マルヌではなくヴェル）を選び、
   その川に沿う村（Ludes）を当て、Ludes が Premier Cru であることから階級タグを付けた —— という連鎖が見える。**
   → 🔴 **`CDX-新規`（提案）：canonical の記述文が**推論で生成された**痕跡を検出する検査。
   本件では「川の名前」という一語の誤りが、村・地方・階級・品種の 4 欄に伝播している。**
   🔒 **本書は canonical を編集していない。**

6. ⚠️ 🔴 **TTB COLA の再試行。**
   🔴 **ブリーフの仕様どおりに試行した（`publicSearchColasBasic.do?action=search` を GET してセッション Cookie を取得 →
   `Referer` を付与 → 日付範囲を 15 年以内（2012-01-01〜2026-12-31）に収め → `receivedCodeArray` と
   `classTypeDesired` を含む form body を `publicSearchColasBasicProcess.do` へ POST）。**
   🔴 **結果：GET・POST とも HTTP 200 だが、本体は **Imperva / F5 TSPD のボット挑戦**である
   （`window["bobcmn"]` ＋ `Please enable JavaScript` ＋ `captcha`）。
   support ID：**GET `5964387807089124554`／POST `5964387807080932168`**。**
   🔒 🔴 **回避は一切行っていない（ブリーフ規則 5）。**⚠️ **`publicViewAttachment.do` の取り違えリスクにも**曝露していない**（添付を 1 件も取得していない）。**
   🔴 **報告：`CDX-46` は Batch 18 に続き**本セッションでも再現した**。挑戦の出方は IP／セッション依存である可能性が高い。**
   🔴 **取れれば ①米国輸入ラベルの `Extra Brut` 表示（＝フロントラベルに無い語の検証）②`Blanc de Noirs` が
   輸入者表示に現れるか ③輸入者 ④2017／2019 ヴィンテージの実在 が確認でき、行 1・行 2 の最大の穴が埋まる。**

7. ⚠️ **`Rive Gauche` の区画数 —— 1 区画か 2 区画か。**
   📄 **旧サイト（2015）：「**Rive Gauche est issu d'une **seule** parcelle, Maisonselle**」（1 区画）**
   ✅ **現行サイトと `Livret 2026`：`Parcelles « Maisoncelle » **et** « La Côte aux Châtaigniers »`（2 区画）**
   ⚠️ 🔴 **どこかの時点で `La Côte aux Châtaigniers` が加わったと読めるが、蔵はその年を書いていない。**
   🔴 **OBP の 2017 年産が 1 区画なのか 2 区画なのかは**確定できない**。**
   → **蔵への照会案件。Open Questions 1 と併せて聞く。**

8. ⚠️ **蔵の総面積（`11.5ha` / 12,6 ha / 16,65 ha）。**
   ⚠️ 🔴 **3 つとも蔵の資料である。本文の `11.5ha` は**同じサイトの畑マップの合計とすら合わない**。**
   🔴 **Livret がサイトより一様に大きいのは、①買いブドウの区画を含めた ②新規取得（Verzenay 0,60 ha・2025）を反映した
   ③単に更新した、のいずれかだが確定できない。**
   → **蔵への照会案件。DGFiP-Etalab 地籍で埋めることは**できない**（フランスの公開地籍に所有者情報は無い）。**

9. ⚠️ **`Special Club`（Club Trésors de Champagne）の会員名簿照会。**
   🔍 **canonical は `bereche-le-cran-2015` を `Special Club certified` と書く。**
   ✅ 🔴 **蔵の全資料に `Special Club` は **0 件**であり、ボトルもクラブ専用瓶ではない。**
   ⚠️ **しかし Club の公開会員名簿を本書は照会していない。「会員でない」ことの証明はしていない。**
   → **`clubtresorsdechampagne` 系の公開名簿を次回照会する価値がある（`CDX-43` の「認証がブランド名でない名義で登録される」型に注意）。**

---

## Sources

### ✅ 生産者著作（本体ドメイン `www.bereche.com`）

- ✅ **`/robots.txt`** — 2 行のみ（`User-Agent: *` ＋ `Sitemap:`）。**`Disallow` 0 件**・`Crawl-delay` 無し・AI エージェント宛の指示文 0 件
- ✅ **`/sitemap.xml`** — 6 URL のみ（`/` `/a-la-vigne` `/nos-vins-de-champagne` `/les-hommes` `/videos` `/contact`）
- ✅ 🔴 **HTML から機械抽出した追加 URL：`/mention` `/policy` `/leaflet2026` ＋ `/nos-vins-de-champagne/<slug>` **10 件**
  （`rive-gauche` `les-beaux-regards` `campania-remensis` `mailly-champagne-grand-cru` `le-cran` `ay-grand-cru`
  `brut-reserve` `reflet-d-antan` `cramant-grand-cru` `ambonnay-grand-cru`）
- ✅ 🔴 **`/nos-vins-de-champagne/rilly-la-montagne`（**未リンク・sitemap 外・グリッド外**。HTTP 200・8,858 B）** ← **行 2 の決着点**
- ✅ **英語版 5 頁（`/en` `/en/in-the-vineyard` `/en/our-champagne-wines` `/en/contact` ＋ EN キュヴェ頁 3 件）**
  🔴 **FR/EN 比較の結果：**EN 版の本文は **FR 版と完全に同一のフランス語テキスト**であり、ナビゲーションのみ英訳されている。
  Batch 8 Coulée de Serrant 型（EN が別の数字を持つ）は**本件では発生していない**（実測）**
- ✅ 🔴 **`Livret 2026` PDF —— `https://www.bereche.com/leaflet2026`（2,290,190 B・`content-type: application/pdf`・
  `last-modified: 2026-04-13`・**md5 `0de58c14df7ee8342a94c9a1c7049f53`**）。`pdftotext -layout` で 25,550 字を抽出**
- ✅ 🔴 **ボトル画像 `rive-gauche-detail.png`（300×1140 px・1,371,433 B・md5 `1e90e27668b5af0fa85ec85a8ffee97b`）。
  **7 倍に拡大してフロントラベルを実読した****
- ⚠️ **`shop.bereche.com`** — 物販のみ（Tシャツ・グラス・スケートボード・ノート）。**ワイン 0 件・技術情報 0 件**。`robots.txt` は `Sitemap:` のみ

### 📄 生産者著作だが現行サイトから消えている（Internet Archive 経由）

- 📄 🔴 **旧 `bereche.com/bereche-et-fils`（`20150811180950`・24,127 B）** — **全 7 キュヴェの完全な fiche**
  （`Assemblage` / `Vinification` / **`Dosage`** / **`Dégorgement`** / **ヴィンテージ別 `Production`**）。
  🔴 **`Rive Gauche` の `100% Meunier`・`Maisonselle, Mareuil le Port`・`Dosage : 3g/L`・2007–2011 の本数はここから取得した**
- 📄 **旧 `bereche.com/crus-selectionnes/collection-2018`（`20181224214112`）／`collection-2019`（`20190720132228`）** —
  🔴 **`Crus Sélectionnés` という**別のネゴシアン・レンジ**（`Côte Grand Cru`＝Avize／`Montagne Grand Cru`＝Mailly・Rilly-la-Montagne）が
  存在したことを示す。**現行サイトには跡形も無い**
- 📄 🔴 **ボトルラベル画像 2 点（`ups/cuvees/` 配下・現行サイトから消滅）：**
  `rilly-la-montagne-2016.jpg`（`20200514013409`・25,295 B・**md5 `5a398a53d89b008f05feb5bdf35d7d53`**）← **行 2 の決着点**
  `rive-gauche.jpg`（`20200513225200`・25,495 B・**md5 `268a3ffb8c86f09a573df1914081e054`**）
  🔴 **3 点すべて md5 で相互に別ファイルであることを確認した（取り違えなし）**
- 📄 **Internet Archive CDX で `bereche.com` ドメイン全体を列挙（HTML 86 URL・画像資産を含め 1,000 行）**

### 🏛 公的登録簿・規制一次資料

- 🏛 🔴 **INAO 公示 AOC « Champagne » 明細書** — `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`
  （25 頁・928,728 B・`file` で PDF 本体を検証済）。第 I 章 II 項 b)・c) の村リストと、
  commune 名をワイン名にする条件（第 IX 章相当）を逐語取得
  🔴 **⚠️ `CDX-30` の再現確認：対照として叩いた `info.agriculture.gouv.fr` の別 ID は **HTTP 200 で 8,354 B の HTML** を返した。
  `file` による本体検証を毎回行った**
- 🏛 **委任規則 (EU) 2019/33 附属書 III A 部**（`extra brut` = 0–6 g/l） — EUR-Lex `CELEX:32019R0033`（606,833 B・逐語取得）
- 🏛 🔴 **`recherche-entreprises.api.gouv.fr`** —
  `?q=330447525` で `CHAMPAGNE BERECHE ET FILS`（SIRET `33044752500016`・NAF `01.21Z`・`date_creation 1984-07-23`・
  gérant `BERECHE RAPHAEL`／`BERECHE VINCENT`・`est_bio: false`）を取得。
  `?q=bereche&per_page=25` で **姓 `bereche` の法人 29 件**を列挙し、Ludes 6 法人・Verzenay/Verzy 5 法人を分離
- 🏛 🔴 **Agence Bio opendata** — `?siret=33044752500016` → `nbTotal 0`／`?nom=bereche` → `nbTotal 0`。
  **陽性対照 `?nom=drappier` → `nbTotal 3`**
- 🏛 **Verisign RDAP** — `BERECHE.COM`（登録 `2013-08-12` / 満了 `2026-08-12` / NS `NS1.CPCREATION.FR` `NS2.CPCREATION.FR`）

### ⚠️ 取得できなかったもの / 読めなかったもの —— **到達不能は不在の証拠ではない**

| 対象 | 結果 |
|---|---|
| 🔴🔴 **`Rive Gauche 2017` の fiche technique（行 1 の該当年）** | ⚠️ 🔴 **取得できなかった。**5 経路で不在を確認した：①現行サイトは 2020 年産のみ ②`Livret 2026` は 2022 年産のみ ③Archive CDX に `/nos-vins-de-champagne/*` のスナップショットが **0 件** ④Archive の画像は 2016 年産ラベルのみ ⑤旧ドメインは OVH パーキング。**<br>🔴 **陽性対照：同じ手順で 10 キュヴェ全頁・Livret PDF・旧サイト 3 世代・ラベル 3 点を実際に回収している。**取得手順の失敗ではない**<br>🔴 **「存在しない」とは**一切言わない**。蔵が公開していないだけである** |
| 🔴🔴 **`Rilly-la-Montagne 2019` の fiche technique（行 2 の該当年）** | ⚠️ 🔴 **同上。**蔵が公開する Rilly は 2018 年産、ラベル画像は 2016 年産。**2019 はどの経路にも現れない**<br>🔴 **かつ `Livret 2026` に `Rilly` の語は **0 件**である（キュヴェ一覧・畑マップとも）** |
| 🔴🔴 **TTB Public COLA Registry** | ⚠️ 🔴 **取得できなかった。**<br>🔴 **ブリーフの訂正仕様どおりに試行した（GET でセッション Cookie → `Referer` 付与 → 日付範囲 15 年以内 → `receivedCodeArray` と `classTypeDesired` を含む完全な form body を POST）。**<br>🔴 **結果：GET・POST とも HTTP 200 だが本体は **Imperva / F5 TSPD のボット挑戦**（`window["bobcmn"]` ＋ `Please enable JavaScript` ＋ `captcha`）。support ID：**GET `5964387807089124554` ／ POST `5964387807080932168`****<br>🔒 🔴 **回避は一切行っていない（ブリーフ規則 5）**<br>🔴 **報告：`CDX-46` が Batch 18 に続き**再現した**。「常に CAPTCHA」でも「常に通る」でもなく、IP／セッション依存とみられる**<br>⚠️ **`publicViewAttachment.do` の取り違えリスクには**曝露していない**（添付を 1 件も取得していない）** |
| ⚠️ **HVE 認証事業者名簿** | ⚠️ 🔴 **照会**していない**。蔵が HVE を一度も主張していないため優先しなかった。**「HVE でない」ことの証明はしていない** |
| ⚠️ **Demeter France / Biodyvin** | ⚠️ 🔴 **照会していない。蔵が `biodynam` を 0 件しか使わないため優先しなかった。**「Demeter でない」ことの証明はしていない**<br>🔴 **ただし canonical の `Biodynamic` タグが**蔵の主張ではない**ことは実測で確定した** |
| ⚠️ **Club Trésors de Champagne（Special Club）の会員名簿** | ⚠️ 🔴 **照会していない。**蔵の資料に `Special Club` は 0 件だが、「会員でない」ことの証明はしていない** → Open Questions 9 |
| ⚠️ 🔴 **`/mention` の RCS・SIRET・TVA** | ⚠️ 🔴 **蔵の mentions légales は法人名と住所しか出さない。**Philipponnat のような登録簿との完全一致による真正性確定はできていない**<br>🔴 **代替として ①住所一致（`Craon de Ludes` ＝ 🏛 登記の siège）②RDAP の NS が `CPCREATION.FR` で `/mention` の記載編集者と一致、の 2 経路で通した** |
| ⚠️ **裏ラベル・`Extra Brut` の表示** | ⚠️ 🔴 **未確認。蔵のボトル画像はフロントのみで、**`Extra Brut` はどちらのフロントラベルにも刷られていない**。COLA が塞がっているため米国輸入ラベルも取れていない** |
| ⚠️ **`bereche.fr`** | ⚠️ **A レコード（`213.186.33.5`）を持つが TCP 接続が拒否される。到達していない（アクセスもしていない）** |
| ⚠️ **`champagne-bereche-et-fils.com`（旧ドメイン）** | ⚠️ 🔴 **DNS 解決せず。Archive には 2002 年からの記録があるが、2021 年以降は **OVH のパーキング頁**（`/__ovh/` 配下）であり蔵のコンテンツではない。**2002〜2020 年の実コンテンツは本調査では回収していない**** |
| ⚠️ **蔵元価格・在庫** | ⚠️ **収集していない。`shop.bereche.com` はワインを扱わない。`/contact` は「全ワインが既存顧客向け」と書く** |

⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
⚠️ **intake の `evidence` 文字列にある `canonical 384 生産者` は誤り（実測 383）。本書は 384 を一度も引用していない。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**
