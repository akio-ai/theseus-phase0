# A. Margaine

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `margaine` を含むレコードは 1 件である**（全フィールドを JSON 文字列化し大小無視で照合）。その 1 件は `id = margaine-special-club-2014` ／ `producer = "A. Margaine"` ／ `name = "Special Club Brut Premier Cru"` ／ `vintage = "2014"`。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.champagnemargaine.com`。真正性は §Sources で 2 系統照合済み）
> `📄` **Internet Archive から復元した旧版**（造り手の旧サイト／🏢 Club の旧サイト。`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE ／ BO-AGRI の AOC Champagne cahier des charges ／ Agence Bio opendata ／ HVE annuaire ／ RDAP ／ TTB COLA）
> `🏢` **機関発行者**（Club Trésors de Champagne ＝ Spécial Club の発行主体）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:67ed46dc62` | `FRANCE \| SPARKLING > CHAMPAGNE \| **SPÉCIAL CLUB**` | `A. Margaine` ／ `Premier Cru Brut` | 2018 | $345 | `unresolved` / 0.0 |
> | `obp-beverage-2026-08:05f71d36ed` | 同上 | `A. Margaine` ／ `Premier Cru Brut` | 2014 | $295 | `unresolved` / 0.0 |
>
> 🔍 両行とも `_parts.label` = `null`、`normalized_cuvee` = `Brut`、`rank` = `Premier Cru`、`_collision_risk` = `LOW`。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ**（`D-2026-08-08-13`。**probe は「メニューに載っている当のヴィンテージ」に当てる**）
>
> | ドメイン | 📄 CDX URL 数 | 期間 | PDF | キュヴェ頁 | **2014／2018 を挟むか** | 現況（**body を読んだ**） |
> |---|---|---|---|---|---|---|
> | ✅ **`champagnemargaine.com`**（**現行・本物**） | 🔴 **378**（`text/html` 170） | **2016 → 2026**（2016:18 / 2017:144 / 2018:34 / 2019:93 / 2022:9 / 2023:1 / 2024:23 / 2025:37 / 2026:19） | **8** | 🔴 **有。`/les-vins/special-club`（旧）と `/champagnespécialclub`（新）** | ⚠️ **挟むが、内容は挟まない**（後述） | 🟢 **LIVE**。`185.230.63.107`（Wix）。`robots.txt` = `User-agent: * / Allow: /`（`*?lightbox=` のみ Disallow）。本文 1,515 字（コメント除去後の実測） |
> | 📄 **`champagne-margaine.com`**（**旧・同一主体**） | **212** | **2018 / 2021 / 2022** のみ | 0 | 有（`/les-vins/*`） | ❌ | 🔴 **DNS 解決せず**（`dig +short` 空・curl `http=000`）。**登録は生きている**（RDAP: 2015-04-15 登録・2027 まで有効）＝ **サイトだけが死んだ** |
> | ❌ **`margaine.com`** | **170**（2004 → 2026） | — | — | ❌ | ❌ | 🔴🔴 **`CDX-103` の囮。開発者ブログである**（`joomla-vs-drupal.html`・`parseint-8-8-nan.html`・`developper-module-nodejs-npm-link.html`）。**生産者と無関係。除外。** |
> | ❌ `champagne-margaine.fr` ／ `margaine.fr` ／ `a-margaine.com` ／ `specialclub.fr` | **各 0** | — | — | — | — | 存在しない |
> | 🏢 **`clubtresorsdechampagne.com`** | **1,000（limit 上限に達したため下限値）** | 2014 → 2026 | — | 🔴 **有。しかも Spécial Club の年別発表記事と加盟者フィシュ** | 🔴 **2014 を挟む（決定的・後述）** | 🟢 LIVE |
>
> 🔴🔴 **§7b の「Burguet の罠」が本件でそのまま再現した。** 素朴に立てた候補 `champagne-margaine.com`（ハイフン有）は **DNS が死んでおり**、そこで止めれば「A. Margaine のサイトは存在しない」と誤結論する。**実在は `champagnemargaine.com`（ハイフン無）で、378 URL・現在も LIVE。** 発見経路は **🏢 Club Trésors 加盟者フィシュ本文に刷られたメールアドレス `contact@champagnemargaine.com`** であり、**名前の順列からは作っていない**（`CDX-125`）。
> ⚠️ **なお両ドメインとも本物である。** 📄 旧サイトの `mentions-legales`（2016-05-25 / 2017-09-29 捕捉）が `URL : http://champagne-margaine.com/` と `contact@champagne-margaine.com` を刷っており、ハイフン有は**過去の自称ドメイン**であることが確定している。**「囮」ではなく「旧居」。**
> 🔴 **probe の最重要の所見: 造り手の Spécial Club 頁は、2016-05-25 から 2024-09-13 までの 12 capture すべてで `Special Club Millesime 2011` のまま凍結していた。**（digest は改版で動くが、キュヴェ本文は不変。**8 年間**）**すなわち造り手の署名層は 2014 も 2018 も一度も語っていない。** 📄 層は「在ったが、当該ヴィンテージについては空だった」——`D-2026-08-08-09` の予測子でいう「声は発されたが、**この 2 本については発されなかった**」型である。
>
> ---
>
> 🔴 **① 本ドシエの主軸 —— `_parts.label = null` は欠落ではない。キュヴェ名は `source_section` の側にある。**
> 🏢 **Club Trésors de Champagne の憲章本文（2026-08-08 取得）: `LE CLUB is renowned for its unique prestige vintage cuvée: the Spécial Club. Produced exclusively by the Clubmen / women … To qualify to produce this prestige cuvée, each winemaker must submit a promising vintage based on very strict specifications … The application is subject to 2 blind tastings by a panel of independent oenologists. Unique and recognizable thanks to the distinct shape of its bottle and LE CLUB crest/label`**
> 📄 🏢 **さらに 2014-04-18 捕捉の Club 運営規則（`/en/operating-rules/cuvee-special-club`）が、当時の規範をそのまま保存している: `Only made in years in which we are blessed with an exceptionally good harvest… Only made when the Club deems that the quality of the still wines is high enough for a vintage to be declared … each ‘Clubman’ is free to create his own champagne using grapes from his own vineyards … two tastings before a champagne can be given the seal of approval. The first is to test the blend of still wines before bottling … The second tasting is conducted after the champagne has been aged (3 years is the minimum period permitted)`**
> 🔴🔴 **したがって本件は `CDX-1` / `label=null` 族の**新しい形**である —— 「キュヴェ名が刷られていない」のではなく「**メニュー側で刷る必要が無い**」。ボトルの識別子は Club が発行する `Spécial Club` の刻印と専用ボトル形状であり、メニューはそれを**セクション見出しに繰り上げた**。`Premier Cru Brut` は**キュヴェ名ではなく格付＋ドザージュ区分の記述**である。**matcher は `source_section` を読んでいないので、この情報を構造的に取り落とす。**
>
> 🔴 **② 2014 は実在する。しかも 🏢 機関が A. Margaine を名指ししている。**
> 📄 🏢 **Club 公式ニュース `armel-le-cleach-parrain-des-cuvees-special-club-millesime-2014-5`（記事日付 2020-02-07、洗礼式は 2019-12-13 に Champagne J. Lassalle にて）:**
> **`22 Clubmen ont tiré le millésime « Spécial Club » 2014 pour un total de plus de 147 872 bouteilles et 3018 magnums . Il s'agit du … Champagne A. Margaine à Villers-Marmery …`**
> 🔴🔴 **＝ 🏢 Club が「2014 を Spécial Club として declare し、A. Margaine がそれを tirage した 22 軒の 1 つである」と明記している。OBP の 2014 行は実在する製品を指している。**（同記事は Jean-Pierre Vazart を当時の Club 会長として記載。）
>
> 🔴 **③ 2018 は確認できなかった。「未確認」であって「不在」ではない。**
> 🏢 **Club の年別発表記事は 🔍 実測で 2012・2013・2014・2017 の 4 本しか存在しない**（live `actualites-sitemap.xml` 全 13 件 ＋ 📄 CDX 全捕捉を突き合わせた実測）。**2015・2016・2018・2019 の記事はどの層にも無い。ところが 2015 と 2016 の Spécial Club は Club の商品として現に売られている**（🏢 `product-sitemap.xml` 実測 35 商品: 2006:2 / 2011:1 / 2012:3 / 2013:5 / **2014:7** / **2015:9** / **2016:5** / 2017:1 / 年無し:2）。
> 🔴 **したがって「2018 の発表記事が無い」ことに signal は無い**（`CDX-123` の一般化）。**Club のニュース層は年を網羅していない。**
> ⚠️ **他方、2017 の記事は `14 « Clubmen & Women » ont ainsi élaboré 20 cuvées Spécial Club 2017` と書き、生産者を列挙しているが A. Margaine を含まない。すなわち Margaine は毎年 tirage しているわけではない。** → §Open Questions 1
>
> 🔴 **④ `Premier Cru` は正しい。🏛 法令本文で確認した（§7b のハイフン罠を回避して）。**
> 🏛 **AOC Champagne cahier des charges、Chapitre Ier II c): `En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par la mention " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes : … Villers-Allerand, Villers-aux-Nœuds, **Villers-Marmery**, Voipreux et Vrigny.`**
> 🔴 **Villers-Marmery は c) 項（premier cru のみ）に在り、b) 項（grand cru も名乗れる 17 コミューン）には無い。したがって `Premier Cru` は正しく、`Grand Cru` は誤りになる。**
> ⚠️ **`CDX-119` の限定**: 実体取得したのは **2025-07-31 homologué 版**（BO-Agri、md5 `d2f945ab7cda0ddf597d7cc0076bbdaf`）と **2019-06-19 版**（INAO extranet、md5 `73501cc16856b42aece0d6e88252a6b1`）の 2 版。**2014 年収穫を支配した版そのものは取得していない。**ただし 2019 版のヘッダは `modifié par le décret n°2014-1183 du 13 octobre 2014` を明示しており、**2014 年 10 月以降の統合本文である**。両版で c) 項の文言・コミューン一覧は完全に一致した。
> ⚠️🔴 **§7b の PDF ハイフン罠は、本件では発火しなかったが、発火し得た。** 素朴な `zlib`＋`(...)` 抽出では両 PDF とも CID フォントのため **`Champagne` すら 0 件**を返した（＝抽出器の故障。`CDX-111` によりこの時点で不在を報告してはならない）。**`pdftotext -layout` に切り替えて初めて `Villers-Marmery` が raw で 1 件ヒットした。**（本 PDF は空白注入が無かったため raw と `\s*-\s*` 正規化後の件数が一致した。**一致したこと自体は正規化を省いてよい理由にならない。**）
>
> 🔴 **⑤ セパージュは Blanc de Blancs である。ただし「Spécial Club が」であって「A. Margaine が」ではない。**
> ✅ **造り手のテクニカルシート（`_files/ugd/cc0402_45d959f8fddc4cbc8fcbaf062e44f7d9.pdf`、md5 `a6a9dab3f2a4bf54b19c499dc33d9e27`）: `SPÉCIAL CLUB / Villers-Marmery / 1er Cru / Millésime 2016 / 100% Chardonnay / 8 g/L / 3 800 Bouteilles / 2016 100% / Ruelles 40%, Alouettes 45%, Montmedy 15% / 40% Fûts / Pas de Fermentation Malolactique / Min 66 sur lattes / Tirage : 2017 / Dégorgement : 6 mois avant expédition`**
> 🏢 **Club の加盟者フィシュは畑全体を `90% Chardonnay 10% Pinot Noir` と書く。**＝ **ドメインは blend、Spécial Club だけが 100% Chardonnay。**
> ⚠️ **これは 2016 の実測である。2014 と 2018 のセパージュを直接示す一次資料には到達していない。**
>
> 🔴🔴 **⑥ §7b の「ベース年の罠」が、この生産者の**他のキュヴェ**で現物として確認された。本件の 2 行では発火しないが、隣接行で必ず発火する。**
> ✅ **`LE BRUT` のテクニカルシート: `Base 2021 … 34% 2021 / 66% Vins de Réserve : 2012 – Quart de Mousse - Bas Leury 3,5% / 2018 – Grands Arbres, Croix de Fer, Champ d'Enfer 21% / 2019 - Broccot 16% / 2020 – Levoies, Montmedy 25,5%`** ＝ **法的には NV。しかもリザーヴに `2018` が含まれる。**
> ✅ 同様に `L'EXTRA-BRUT` = `Base 2021`、`BRUT ROSÉ` = `Base 2021`、`CUVÉE M` = `Base 2018`（`Soléra de 2002 à 2018`）。
> 🔴🔴 **すなわち A. Margaine のレンジには「2018」という数字が**3 通り**の意味で現れる: ①（もし在れば）Spécial Club のミレジム ② Le Brut のリザーヴ構成年 ③ Cuvée M のベース年。`Cuvée M` を「2018 年もの」として canonical 登録すれば誤った事実が固定される。**
> ✅ 🔴 **一方で本件の 2 行は安全側にある —— 🏢 Club 憲章が Spécial Club を `vintage cuvée` と規定し、運営規則が `a vintage to be declared` と書く以上、**Spécial Club に付く年号は定義上ミレジムである**。2014 はミレジムとして確定、2018 は（存在すれば）ミレジムである。**

## Identity

- **Canonical Name**: `A. Margaine`（🏢 Club Trésors 加盟者フィシュの表記は `Champagne A. MARGAINE`、✅ 造り手サイトの `<title>` は `CHAMPAGNE A.MARGAINE`、🏢 Club 商品名は `A.Margaine`）
- **Aliases**: `Champagne A. Margaine` ／ `A.Margaine`（ピリオド後の空白なし・🏢 Club 商品表記） ／ `Champagne Amargaine`（🏢 Club 公式 Instagram ハンドル `@champagneamargaine`・および旧サイトの内部パス `/htm/amargaine/`） ／ 📄 `Champagne Margaine`（2014 年当時の Club 加盟者 URL slug `champagne-margaine`）
- 🏛 **法人（2 つ・どちらも現存）**:
  - `EARL CHAMPAGNE A MARGAINE PERE ET FILS` — SIREN **349069575** / SIRET siège **34906957500018** / 設立 **1988-12-20** / NAF **01.21Z** / Villers-Marmery 51380 / **Gérant: MARGAINE ARNAUD GASTON ANDRE（生年 1967）**
  - `ARNAUD MARGAINE`（個人事業） — SIREN **394068944** / SIRET siège **39406894400013** / 登録 **1988-01-01** / NAF **01.21Z** / Villers-Marmery 51380
  - 🔴 **どちらも 2014 年収穫時にも 2018 年収穫時にも存在していた**（`CDX-129` の要求を満たす）。⚠️ **2 法人のどちらがどのキュヴェを瓶詰めしたかは登記からは判らない。**
- ⚠️ 🏛 **同姓の別生産者（`CDX-43`）**: `q=margaine` ＋ NAF `01.21Z` の全 6 件のうち、**`NICOLE LAPLANTE (MARGAINE)`（SIREN 349309104・REIMS 51100・1988-12-02）は別法人・別コミューン**であり本ドシエの対象外。`MARGUERITE MARGAIN`（69400 GLEIZE・綴りも県も異なる）も対象外。**Villers-Marmery 51380 に所在する `margaine` 名義の農業法人は上記 2 件のみ。**
- 🏛 **生産者区分（RM / NM / RC）と CIVC 職業番号: 未取得。** ✅ 造り手サイト・🏢 Club フィシュ・🏛 登記のいずれにも記載が無く、ラベル画像にも到達していない（🏛 TTB COLA が challenge のため。§Sources）。⚠️ **🏢 Club は加盟条件を `tous vignerons et élaborateurs`（📄 2014 年版フッタ）と書いており、これは RM に整合するが、**職業番号そのものではない**。「RM である」と書いてはならない。**

## Overview

A. Margaine は Montagne de Reims の **Villers-Marmery**（🏛 AOC Champagne 上 **premier cru**）に本拠を置く栽培家である。Villers-Marmery は Pinot Noir が支配する Montagne de Reims の中で **Chardonnay がほぼ全面を占める例外的な村**であり、造り手自身がこれを `un îlot de Chardonnay au cœur d'un océan de Pinot Noir` と表現する。ドメインの作付は 🏢 Club Trésors の実測フィシュで **90% Chardonnay / 10% Pinot Noir・7 ヘクタール**。同家は 🏢 **Club Trésors de Champagne（Spécial Club の発行主体）の加盟者**であり、OBP の 2 行はいずれもその **Spécial Club** 枠にある。

## History

- ✅ **造り手自身の記述（`/domaine-champagne-margaine`、2026-08-08 取得）**: `Les traces vigneronnes de notre famille remontent à 1796 et à Louis Margaine, le premier vigneron de la lignée. C'est son petit-fils, Gaston, qui fera les premiers pas dans l'art de la vinification. Aujourd'hui, **sept générations** se sont succédées pour perpétuer notre tradition vigneronne sur le terroir de Villers-Marmery.`
- ⚠️🔴 **🏢 Club のフィシュはこれと食い違う**: `Maison fondée en **1910**` ／ `Depuis 1910, **4 générations** … La **5ème génération**, avec **Mathilde Margaine**, est déjà sur le chemin de la connaissance et de l'apprentissage.`
- 🔴 **＝ 創業年（1796 vs 1910）も世代数（7 vs 4–5）も一致しない。** 両者はおそらく**別のものを数えている**（栽培の家系の起点 vs 自社元詰めメゾンの起点）が、**そう書いた資料は無い**。**接客で「創業○年」「○代目」と断言してはならない。** → §Open Questions 2
- ✅ **現在の体制**: `Père, mère et fille gérons l'exploitation`（造り手自身）。🏛 登記上の gérant は **Arnaud Margaine（1967 年生）**。🏢 Club が次世代として **Mathilde Margaine** を名指しする。
- 📄 **2014 年時点の当主の自己申告**（Club 加盟者フィシュ、2014-04-18 捕捉）: `Arnaud Margaine` 名義。`Les plus grands Millésimes de mon domaine... **1988 - 1999 - 2002**.` ／ `Si je n'étais pas vigneron... Je serais Militaire.`

## Location

- **3 Avenue de Champagne, 51380 Villers-Marmery, France**（✅ 造り手サイト全頁フッタ ／ 🏢 Club フィシュ ／ 📄 2014 年 Club フィシュ ／ 📄 旧サイト mentions légales —— **4 層で一致**）
- 🏛 **Villers-Marmery = AOC Champagne の `premier cru` 名乗り可能コミューン**（cahier des charges Chapitre Ier II c)。上記 ④）。**grand cru は不可。**
- ✅ **村の性格（造り手自身の記述）**: `Situé au cœur de la Montagne de Reims, Villers-Marmery est un îlot de Chardonnay au cœur d'un océan de Pinot Noir. Grâce à son exposition **sud, sud-est** et son encépagement presque exclusivement blanc, on y retrouve principalement des 100% Chardonnay singuliers de la Montagne de Reims. Avec son **mètre de terre végétale recouvrant la craie**, le terroir apporte des vins **frais, salins et puissants**, bien souvent dominés par des arômes d'agrumes.`
- 🏢 **Club フィシュ**: `Installé à Villers-Marmery, ce village a la singularité d'avoir un encépagement composé principalement de Chardonnay (**98%**).`
- ✅ **区画名（テクニカルシート実測）**: `Ruelles`, `Alouettes`, `Montmedy`, `Grands Arbres`, `Chemin de Verzy`, `Champs d'Enfer`, `Levoies`, `Croix de Fer`, `Broccot`, `Quart de Mousse - Bas Leury`。
  📄 **2016 年の旧サイトはさらに `Voies des Prêtes`, `Levoies`, `Cugnets` を Spécial Club 2011 の区画として挙げる。**
- **面積**: 🏢 現行 **7 ha** ／ 📄 2014 年当時 **6,5 ha**（同じ Club フィシュ系列での経年変化）。📄 2014 年フィシュはさらに `Production : 70 000 bouteilles` / `Ventes : France 60% - Export 40%` を記載。

## Farming

🔴 **本節は 70% バーの必須項目だが、一次資料が薄い。以下は実測できたことと、実測できなかったことの区別である。**

- 🏢 **Club フィシュ（現行）**: `Le travail du sol et de l'enherbement y a fait son grand retour. Avec un traitement «**pragmatique**» des vignes, la maison s'évertue à respecter l'environnement.`
  🔴 **`pragmatique` は造り手側が引用符付きで置いた語であり、認証名ではない。**
- ✅ **造り手自身の記述**: `De la vigne au vin, notre approche est **parcellaire**, visant à révéler toutes les typicités de notre terroir.` ／ `Les écrits de nos ancêtres nous guidant et nous aidant à suivre des méthodes précises de plantation et de taille, nous prenons chaque année méticuleusement soin de nos parcelles et de leurs spécificités.`
- 🏛 **Agence Bio: 登録なし（実測 0 件）。**
  - 陽性対照（**同一パラメータ `siret=` で実施**・`CDX-111`）: `siret=94396083100023` → `nbTotal 1`。**経路は生きている。**
  - `siret=34906957500018` → `nbTotal 0` ／ `siret=39406894400013` → `nbTotal 0` ／ `nom=MARGAINE` → `nbTotal 0`。
  - 🔴 **3 通りの引き方すべてで 0。Agence Bio は義務登録なので、これは「有機認証を受けていない」に近い。ただし `activites`（`CDX-118`）を見るまでもなく行が 1 本も無いので、区分の議論は生じない。**
- 🏛 **HVE annuaire（2025-06-01 時点、`csv.reader` で読解・delimiter `;`・cp1252 デコード・**25,330 行**・md5 `19eb9c2c48978f71f08eee0b1898e5ae`）: `MARGAINE` を含む行 **0 件**。**
  - 陽性対照（§7b の指示どおり）: `T.P.A.` → **1 行ヒット**。⚠️ **`LEFLAIVE` → 0 行（§7b の警告どおり落ちる。対照に使ってはならない）。**
  - コミューン水準の対照: `VILLERS-MARMERY` → **29 行**（`EARL HENRIET BAZIN`, `SCEV CHAMPAGNE SADI MALOT`, `EARL DARDENNE` 他）。**同じ村の 29 軒が載っている名簿に Margaine が無い。**
  - 🔴 **`CDX-123`: HVE annuaire は「掲載に同意した者」だけの名簿である（データセット説明文に明記）。したがってこれは **「取得できなかった」でも「認証されていない」でもなく、「掲載されていない」** である。3 つを言い分けること。**
- ❓ **Demeter / Biodyvin / VDC（Viticulture Durable en Champagne）: 未照会。** VDC は Comité Champagne 系の認証で、Champagne の栽培家の主要な認証経路だが、本 batch では到達していない。 → §Open Questions 3

## Winemaking

✅ **すべて造り手自身のテクニカルシート（PDF 実体取得・md5 §Sources）からの実測。**

| キュヴェ | 年表記 | セパージュ | ドザージュ | 樽 | マロ | 熟成 | 本数 |
|---|---|---|---|---|---|---|---|
| 🔴 **Spécial Club** | **Millésime 2016** | 100% Chardonnay | 8 g/L | **40% Fûts** | **Pas de FML** | **Min 66 mois sur lattes** ／ Tirage 2017 ／ Dégorgement 6 mois avant expédition | **3 800** |
| Le Brut | **Base 2021**（NV） | 85,5% Chardonnay / 14,5% Pinot Noir | 7 g/L | — | **52% avec FML** | 24 mois sur lattes ／ Tirage 2022 | 42 000 |
| L'Extra-Brut | **Base 2021**（NV） | 100% Chardonnay | 3,5 g/L | **56% Fûts** | Pas de FML | 24 mois sur lattes ／ Tirage 2022 | 3 300 |
| Brut Rosé | **Base 2021**（NV） | 76% blanc de blancs ＋ 16% blanc de noirs ＋ vin rouge 5% (2020) / 3% (2018) | 9 g/L | — | 76% sans FML | 24 mois sur lattes ／ Tirage 2022 | 4 500 |
| Cuvée M | **Base 2018** ／ **Soléra de 2002 à 2018** | 95% Chardonnay / 5% Pinot Noir | 4 g/L | Cuve Inox | 40% avec FML | **60 mois sur lattes** ／ Tirage 2020 ／ 年 25% 入替 | 2 000 |

- 🔴 **Spécial Club の実測 66 ヶ月は、🏢 Club が定める最低 3 年（📄 2014 年運営規則 `3 years is the minimum period permitted`）の 2 倍近い。**
- ⚠️ **上表はすべて「現行リリース」の数値である。2014 と 2018 の数値ではない。**
- 📄 **2011 年産 Spécial Club の当時の記述（旧サイト）**: `Assemblage : 100% Chardonnay de l'année 2011. Issu d'une sélection parcellaire de grande qualité (« Voies des Prêtes, Levoies et Cugnets») / Fermentation : malolactique non recherchée / Vinification : en cuve et en fût / Dosage : **7g/L** / Terroir : Villers-Marmery`
  🔍 **＝ 2011（7 g/L・区画 3 つ）から 2016（8 g/L・区画 3 つだが名前が違う・樽 40%）へ、レシピは動いている。中間の 2014 を上下どちらかから外挿してはならない。**

## Style

- ✅ **Spécial Club 2016 の造り手自身の記述**: `un champagne représentant ce millésime frais et ciselé, doté d'une grande élégance. Sa bulle fine et son nez pointu sont remarquables. En bouche, ce champagne se révèle longiligne et dynamique, avec une belle **acidité citronnée** en finale.`
- 🏢 **Club の商品頁のテイスティングノート**（同じ 2016 に対して）: `Le nez est fin et vif. Il révèle de jolies notes **iodées**. La bouche est vive et structurée avec une finale sur la **mandarine et le citron.`
  ⚠️🔴 **注意: この文言は 📄 旧サイトが 2011 年産に付けていたノートと一字一句同じである。**（📄 2016-05-25 capture: `le nez est fin et vif. Il révèle de jolies notes iodées. La bouche est vive et structurée avec une finale sur la mandarine et le citron.`）**すなわち Club 側のノートはヴィンテージを跨いで使い回されている。ヴィンテージ固有の描写として使ってはならない。**
- 🏢 **メゾンの自称スタイル**: `Des vins de terroir... **Simplicité et convivialité**`（現行フィシュ・📄 2014 年フィシュとも同文）。📄 2014 年フィシュの当主の言葉: `« Un vin de caractère reflète le caractère de l'homme qui l'a vinifié »`
- ⚠️ **三次評価**: ✅ 造り手サイトが `La RVF` の評として `2016 est un millésime tranchant, pointu et acide … A. Margaine signe ici un blanc de blancs ciselé, épuré et cristallin, d'une austérité noble … "Un vin vraiment exceptionnel" de Villers-Marmery.` を掲げる。**これは造り手が引用した第三者評であり、RVF 原典には当たっていない。** 事実の根拠には使わない。

## Important Cuvées

### 🔴 Spécial Club（OBP 2 行の対象）

**OBP `obp-beverage-2026-08:05f71d36ed` — `A. Margaine / Premier Cru Brut` / 2014 / $295**
→ 🔴 **`A. Margaine, Champagne Premier Cru Spécial Club, Millésime 2014` と同定できる。**
- 🏢 **根拠（決定的）**: Club 公式が `22 Clubmen ont tiré le millésime « Spécial Club » 2014 … du Champagne A. Margaine à Villers-Marmery` と名指し。
- 🔍 **canonical に既に存在する**: `margaine-special-club-2014` / `name = "Special Club Brut Premier Cru"` / `vintage = "2014"` / `grapes = ["Chardonnay 100%"]` / `dosage = "Brut — 5 g/L"` / `classification = "Premier Cru Brut Special Club"`。
- 🔴🔴 **にもかかわらず matcher は `unresolved` / confidence 0.0 を返している。→ `## Canonical Conflict` へ escalate（`CDX-130` 型）。**
- ⚠️ **canonical の `dosage = "5 g/L"` と `aging = "6+ years sur lie"` の一次的裏付けは本 batch で取れていない。**造り手の 2016 は **8 g/L**、2011 は **7 g/L**。**5 g/L は 2014 について確認できない数値である。** → §Open Questions 4

**OBP `obp-beverage-2026-08:67ed46dc62` — `A. Margaine / Premier Cru Brut` / 2018 / $345**
→ ❓ **`Spécial Club Millésime 2018` と推定されるが、確認できていない。**
- 🔴 **測定した不在**: ✅ 造り手 live `/champagnespécialclub` は **2016 のみ**。✅ `pages-sitemap.xml`（全 20 頁）に年号入り頁なし。✅ store-products sitemap は **HTTP 404**（Wix ショップの商品 sitemap が生成されていない）。🏢 Club の `product-sitemap.xml` 全 35 Spécial Club 商品に **2018 は 0 件**（最新は 2017 が 1 件）。🏢 Club ニュースに 2018 の記事なし。📄 Archive の造り手 Spécial Club 頁は 2024 年まで 2011 で凍結。
- 🔴 **しかしどれも「不在の証明」ではない**: Club の商品棚は在庫のスナップショットであり、ニュース層は年を網羅していない（2015・2016 の記事も無いのに商品は 9 件・5 件ある）。**「2018 は取得できなかった」であって「2018 は登録されていない」ではない。**
- 🔍 **時系列は矛盾しない**: 2016 は Tirage 2017 ＋ 66 ヶ月 sur lattes ＋ dégorgement 6 ヶ月前 → 市場投入は 2023 頃。同じリズムなら **2018 は Tirage 2019 → 2025 頃リリース**であり、2026 年 8 月のメニューに載ること自体は自然である。
- ⚠️🔴 **ただし「Margaine は毎年 Spécial Club を出す」わけではない。** 🏢 Club は 2017 について `14 Clubmen … 20 cuvées` と生産者を列挙し、**そこに A. Margaine は含まれない**。**2018 についても同じことが起きている可能性がある。**

### その他のレンジ（OBP 行なし・混同防止のため記録）
`Le Brut`（NV, Base 2021）／`L'Extra-Brut`（NV, Base 2021, 100% Chardonnay）／`Le Rosé`（NV, assemblage）／`Le Rosé de Saignée`（Extra-Brut）／`La Cuvée M`（Soléra 2002–2018）／`Ratafia`／`Fine`。
🔴 **✅ 造り手のナビゲーションは `Millésimés` の下に `Spécial Club` と `Blanc de Blancs Millésimé` を**別項目**として置いている。すなわち Spécial Club とは別に、ミレジム表記の Blanc de Blancs が存在する。**
⚠️🔴 **同じナビに `Blanc de Blancs - NM` という項目もある。この `NM` は文脈上「Non Millésimé」と読めるが、Champagne では `NM` が「Négociant-Manipulant」を意味する。造り手はどちらとも説明していない。断定してはならない。** → §Open Questions 5
🔴 **これは実務上の危険である —— メニューが `A. Margaine / Premier Cru Brut / 2018` としか刷らず、セクションが `SPÉCIAL CLUB` でなかったなら、この行は `Blanc de Blancs Millésimé 2018` でもあり得た。本件では section が救っている。**

## Staff Notes

**芯 3 点**

1. 🔴 **「Spécial Club」はこの造り手の付けたキュヴェ名ではなく、Club Trésors de Champagne が発行する認定である。** 例外的な収穫年にのみ Club が集団でヴィンテージ宣言し、加盟者は**自社畑のブドウのみ**で仕込み、**独立オエノローグの覆面試飲を 2 回**（瓶詰め前の静止ワイン段階と、最低 3 年熟成後）通してはじめて名乗れる。ボトル形状とクレストも Club 共通。**「特別なキュヴェ」ではなく「毎年出るとは限らない、審査を通ったものだけの年号付き」と説明するのが正確。**
2. 🔴 **Villers-Marmery は Montagne de Reims で Chardonnay がほぼ全面を占める例外的な村（造り手いわく「ピノ・ノワールの海に浮かぶシャルドネの島」）で、AOC 上は premier cru。** Spécial Club は 100% Chardonnay（ブラン・ド・ブラン）。**Côte des Blancs のシャルドネとは土地が違う** —— 造り手は南／南東向き斜面と、白亜の上に載る約 1 メートルの表土が `frais, salins et puissants` で柑橘寄りの性格を生むと書く。
3. 🔴 **2014 は Club 公式が A. Margaine を名指しで確認済み（2014 年産を仕込んだ 22 軒の 1 つ、全体で 147,872 本＋マグナム 3,018 本）。2018 は当店で確認が取れていない。** 2018 について客に何かを語る前に、**現物のボトルのラベルとバックラベルを見ること。**

**⚠️ 言ってはいけないことリスト**

- ❌ **「グラン・クリュ」と言わない。** 🏛 法令上 Villers-Marmery は premier cru のみ。grand cru を名乗れる 17 コミューンには入っていない。
- ❌ **「創業 1910 年」「4 代目」「7 代目」のいずれも断定しない。** 造り手は 1796 年起点・7 世代と書き、Club は 1910 年創業・5 代目と書く。**食い違っている。**「19 世紀から続く家族経営」程度に留める。
- ❌ **「ビオ」「オーガニック」「HVE 認証」と言わない。** 🏛 Agence Bio に登録なし（3 通りの引き方で 0 件、陽性対照は通過）。🏛 HVE 名簿にも記載なし（同じ村の 29 軒は載っている。ただし名簿は掲載同意者のみ）。造り手の自称は `traitement «pragmatique»` のみ。**「認証は確認できていない」が正しい言い方。**
- ❌ **「RM（レコルタン・マニピュラン）」と断定しない。** 職業番号を確認できていない。Club が加盟条件として `vignerons et élaborateurs` を掲げる点は言ってよいが、区分記号は言わない。
- ❌ **「2018 年産スペシャル・クラブ」と確定的に紹介しない。** メニューにそう出ていても、当店の一次確認は取れていない。**現物確認が済むまでは年号だけ読み上げる。**
- ❌ **ドザージュを「5 g/L」と言わない。** 造り手の実測は 2016 が 8 g/L、2011 が 7 g/L。2014 の数値は未確認。
- ❌ **テイスティングノート（ヨード香・マンダリン・レモンの余韻）を「この年の特徴」として語らない。** その文言は 2011 年産に付けられたものが 2016 年産にも使い回されている。
- ❌ **「マルゲーヌの 2018 年もの」という言い方を Spécial Club 以外に流用しない。** このドメインでは `Cuvée M` が「Base 2018」、`Le Brut` のリザーヴにも 2018 が入る。**数字の 2018 が 3 通りの意味で出てくる。**

## Akio's Insight

## Canonical Conflict

**衝突 ID**: `CC-A-MARGAINE-01`（`CDX-130` 型 —— canonical に正解が在るのに matcher が落とす）

1. **衝突の内容**
   OBP 行 `obp-beverage-2026-08:05f71d36ed`（`A. Margaine` / `Premier Cru Brut` / **2014**）は `match_state = unresolved`、`cuvee_state = unresolved`、`vintage_state = unresolved`、`confidence = 0.0` を返す。evidence は `'A. Margaine' の canonical キュヴェ 1 件に一致無し: 'Premier Cru Brut'`。
   **ところが canonical にはその 1 件として `margaine-special-club-2014` が存在し、`producer = "A. Margaine"`、`vintage = "2014"`、`classification = "Premier Cru Brut Special Club"` を持っている。**

2. **なぜ取り落とすように見えるか**
   matcher は `_parts` の派生値（`normalized_cuvee = "Brut"`）と canonical の `name`（`"Special Club Brut Premier Cru"`）を突き合わせている。**メニューがキュヴェ名を `source_section`（`FRANCE | SPARKLING > CHAMPAGNE | SPÉCIAL CLUB`）に繰り上げているため、行本文には `Special Club` の 2 語が存在しない。** 一方 canonical 側の `classification` は `"Premier Cru Brut Special Club"` であり、**メニューの `Premier Cru Brut` はこの文字列の部分集合として完全に含まれている。** さらに `vintage` は両側とも `"2014"` で厳密一致する。
   **すなわち matcher は ① `source_section` を参照していない ② `name` 以外のフィールド（`classification`）を照合していない ③ ヴィンテージ厳密一致を単独では昇格根拠にしていない —— の 3 点のいずれか（または全部）で落としている。**

3. **evidence**
   - 🔍 canonical 実測（928 要素・`margaine` 全文検索ヒット 1 件）: `id=margaine-special-club-2014`, `producer="A. Margaine"`, `name="Special Club Brut Premier Cru"`, `vintage="2014"`, `classification="Premier Cru Brut Special Club"`, `subregion="Villers-Marmery Premier Cru — Montagne de Reims"`, `grapes=["Chardonnay 100%"]`。
   - 🔍 intake 実測: 当該行の `producer_state="exact"` かつ `proposed_canonical_producer_id="producer:a-margaine"`。**生産者は解決している。落ちているのはキュヴェとヴィンテージだけ。**
   - 🏢 外部の裏づけ: Club Trésors 公式が 2014 年産 Spécial Club の生産者 22 軒に `Champagne A. Margaine à Villers-Marmery` を明記。**canonical のレコードは実在する製品に対応している。**
   - 🔍 同種の構造が canonical に **17 件**ある（`special club` を含むレコード。Mouzon-Leroux 2013 / Gaston Chiquet 2015 / Marc Hébrart 2019・2016 / H. Goutorbe 2012 / Mousse Fils 2018 / Pierre Gimonnet 2016 / Bérêche 2015 / Chartogne-Taillet 2015 / Egly-Ouriet 2016 / Dhondt-Grellet 2016 / Paul Bara 2015 / José Michel 2016 / Voirin-Jumel 2016 / Adrien Renoir NV 他）。**OBP の `SPÉCIAL CLUB` セクションが他生産者にも及ぶなら、同じ欠陥が複数行に波及している蓋然性がある。**

4. **OBP への影響**
   - **2014 行**: 本来 `resolved` になるべき行が `unresolved` として滞留している。**$295 の在庫が canonical と結合していない。**
   - **2018 行**: canonical に対応レコードが**無い**（`margaine-*` は 1 件のみ）。こちらの `unresolved` は**正しい挙動**である。**2 行は同じ状態値を持つが、原因が異なる。** 状態値だけを見て一括処理すると、片方は誤って新規作成され、もう片方は誤って重複を生む。
   - 🔴 **より広く: `_parts.label = null` かつ `source_section` にキュヴェ名がある行は、matcher の現在の入力設計では原理的に解決できない。**

5. **推奨解決策（本 batch では実行しない）**
   - matcher の照合対象に `source_section` の末端トークン（ここでは `SPÉCIAL CLUB`）を、**`_parts.label` が `null` の場合に限り**キュヴェ候補として供給する。
   - canonical 側の照合フィールドを `name` だけでなく `classification` にも広げ、**メニュー文字列が canonical 文字列の部分集合であるケース**を昇格候補にする。
   - `producer_state = "exact"` ＋ `vintage` 厳密一致 ＋ 当該生産者の canonical レコードが 1 件のみ、という 3 条件が揃う場合を、レビュー待ちの高信頼候補として別状態に置く。
   - ⚠️ **いずれも matcher / canonical の変更であり、本 batch の権限外。実行していない。**

6. **confidence**
   **高（2014 行について）** —— canonical レコードの実在、ヴィンテージ厳密一致、🏢 機関による製品実在の確認、の 3 つが揃っている。
   **中（波及範囲について）** —— 他 16 件の Spécial Club レコードに対応する OBP 行を本 batch では調べていない。

## Sources

**取得日はすべて 2026-08-08（JST/EDT 実時刻を `date` で確認）。キャッシュ: `research/producers/_sources/a-margaine/`**

### ✅ 造り手署名層 — `www.champagnemargaine.com`
**真正性ゲート（`D-2026-08-05-09`・最低 2 系統必要 → 2 系統通過）**
- ② 🏢 **機関フィシュが当該ドメインを掲げている**: Club Trésors de Champagne の加盟者フィシュ本文が `contact@champagnemargaine.com` を印字。**通過。**
- ③ 🏛 **RDAP（Verisign）**: `champagnemargaine.com` registration **2016-01-14T17:11:48Z** / expiration 2027-01-14 / last changed 2025-12-17 / status `client transfer prohibited`。**📄 CDX の最古捕捉 2016-05-23 と整合。通過。**
- ① ⚠️ **mentions légales の SIRET 照合は不可**: 現行サイトに mentions légales が無い。📄 旧サイトの mentions légales は掲載 SIRET が**制作会社 MKB Prod（RCS Reims 528 475 254 / SIRET 528 475 254 000 17）のもの**で、生産者の SIRET ではない。**この経路は使えなかった。**
- 🔴 **AI 生成偽サイトの痕跡（`CDX-93`）は無し**: `lovable-uploads/` 不在、Wix ホスティング（`185.230.63.107`）、ドメイン登録 2016 年（最近すぎない）、📄 Archive に 2016 年からの連続捕捉あり。

| 取得物 | 実測 | md5 |
|---|---|---|
| `robots.txt` | 200 / 560 B / `User-agent: * / Allow: /`（`*?lightbox=` のみ Disallow）→ **取得は許諾されている** | — |
| `/champagnespécialclub` | 200 / 841,670 B raw → **コメント除去後テキスト 1,515 字** | `d31c9c493a416935b24d9b29510626ff` |
| `/en/champagnespécialclub` | 200 / 830,824 B → テキスト 1,224 字 | `1fa89ac076f26c52bb86ec43e9593a33` |
| `/millésimés` | 200 / 815,736 B → テキスト 656 字 | `3779e08cce342147780ec68fe2d3d142` |
| `/en/millésimés` | 200 / 803,689 B → テキスト 388 字 | `008a5677b4bba8da82d0e537eb4d5104` |
| `/domaine-champagne-margaine` | 200 / 819,457 B → **テキスト 3,754 字**（本節最大の情報源） | `f0571518038a04f31ada8b05f54870f0` |
| `/blancdeblancs` | 200 / 815,600 B → テキスト 651 字 | — |
| `/champagnes` | 200 / 833,224 B → テキスト 656 字 | — |
| `sitemap.xml` → `pages-sitemap.xml` | 200 / **全 20 頁**（年号入り頁ゼロ） | `7dc42fcfa57fea996f5488eb83883dae`（index） |
| ❌ `store-products-sitemap.xml` | **404 / 2,206 B** | — |

🔴 **§7b の「殻」チェックを実施した**: `<!--` / `-->` を空白置換してからテキスト長を測定。**殻化の兆候なし**（raw 815–841 KB に対しテキスト 388–3,754 字だが、これは Wix の JS バンドルが raw を膨らませているためで、`<script>` 除去後に本文は正しく残る。`/domaine-champagne-margaine` が 3,754 字を返すことが陽性対照になっている）。

**✅ テクニカルシート PDF（実体取得・`file` で PDF と確認・1 頁ずつ）**

| ファイル | キュヴェ | bytes | md5 |
|---|---|---|---|
| `cc0402_45d959f8fddc4cbc8fcbaf062e44f7d9.pdf` | 🔴 **SPÉCIAL CLUB Millésime 2016** | 823,089 | `a6a9dab3f2a4bf54b19c499dc33d9e27` |
| `cc0402_601f35964bb1415aabb27df170105700.pdf` | LE BRUT Base 2021 | 788,603 | `21e0f2117495e1a46ecf45732a47c313` |
| `cc0402_01ce9eca286a4b79a88a82c8a2bab04a.pdf` | L'EXTRA-BRUT Base 2021 | 639,353 | `08f133b9f0d9d588a0a04eb4b494e781` |
| `cc0402_9d5ebe9c535d47e7a3e757322c1e25b9.pdf` | BRUT ROSÉ Base 2021 | 774,568 | `bdef1a29e4663e857d32f3724e8e4f86` |
| `cc0402_d5b23226ee084ab38042fa23ae46aee4.pdf` | CUVÉE M Base 2018 (Soléra) | 763,903 | `57f8f326d3573ed85393bc64585e0068` |

⚠️ **5 件とも byte 数・md5 が相異なる。**（`CDX-86` の「同一 session で前回のファイルが返る」欠陥が発火していないことの確認。）

### 📄 Internet Archive 層
- **ToS 判定**: 対象サイトの `robots.txt` はいずれも自動取得を許諾しており、**ToS による辞退は本ドシエでは発生していない。辞退した URL 数 = 0。失われた情報 = なし。**（`CDX-45` の未裁定論点は本件では発火しなかった。）
- 🔴 **CDX の `original` を逐語で使用**（§7b。`args` を落とすと 404 / 151,427 B になる罠を回避）。`https://web.archive.org/web/<ts>id_/<original>` 形式。
- **造り手 旧 Spécial Club 頁 `/les-vins/special-club`**: **12 capture を digest の変わり目ごとに実体取得**（`20160525053432` / `20170928072220` / `20180525192603` / `20181003013832` / `20190113224125` / `20190427022308` / `20190529003117` / `20210511185105` / `20230205001805` / `20230530002218` / `20231004085830` / `20240913145042`）。**12 件すべてで本文は `Special Club Millesime 2011`。** raw 9,171–10,050 B、テキスト 1,397–1,406 字。digest の変動はメニュー構成と Copyright 年の変化に由来する。
- **造り手 旧 mentions légales**: `20160525053342`（10,975 B）／`20170929054516`（11,056 B）。**テキストは 3,681 字で完全同一。**
- 🏢 **Club 旧サイト（決定的な 4 件）**:
  - `20140418214015` `/en/operating-rules/cuvee-special-club` — 28,076 B / テキスト 1,981 字。**Spécial Club の運営規則原文。**
  - `20140418160540` `/en/membres/champagne-margaine` — 36,802 B / テキスト 2,235 字。**2014 年当時の加盟者フィシュ（6,5 ha・70,000 本・当時の Spécial Club ミレジム `2008 - 2011 - 2012`）。**
  - `20231004074434` `/actualites/armel-le-cleach-parrain-des-cuvees-special-club-millesime-2014-5/` — 201,044 B / テキスト 5,114 字。**A. Margaine を名指しする 2014 年産の生産者一覧。**
  - `20240519073800` `/actualites/philippe-mille-parrain-des-cuvees-special-club-millesime-2017/` — 237,554 B / テキスト 4,747 字。**2017 年産の生産者一覧（A. Margaine を含まない）。**

### 🏢 Club Trésors de Champagne（`www.clubtresorsdechampagne.com`）
- `robots.txt` 200 / 458 B。Yoast ブロックが `User-agent: * / Disallow:`（＝全許可）。`/wp-content/uploads/` 系のみ Disallow。**取得対象はすべて許諾範囲内。**
- ⚠️🔴 **`CDX-126` / §7b の罠がここで発火した**: `/membres/`（`/en/` なし）は **HTTP 404 を返しながら body は 229,988 B** で、正常頁（228,633 B）より**大きい**。**status でも byte 数でも判別できない。**正しい経路は `sitemap_index.xml` → `membre-sitemap.xml`。
- ⚠️ **`/en/members/` の加盟者一覧は JS 描画で、素の HTML には Instagram キャプション由来の `@champagneamargaine` しか現れない。**加盟の確認をここで行うと**根拠が SNS ハンドルになってしまう。**正しい根拠は `membre-sitemap.xml` に列挙された **50 URL（fr 25 / en 25）**であり、そこに `https://www.clubtresorsdechampagne.com/membres/champagne-a-margaine/` が在る。
- **加盟者フィシュ**（fr 244,637 B / en 247,104 B）→ テキスト 4,297 字。7 ha・90/10・1910 年創業・Mathilde Margaine・住所・`contact@champagnemargaine.com`・`03 26 97 92 13`。
- **Spécial Club 商品頁** `/produit/a-margaine-special-club-2013-bouteille/` 243,614 B → テキスト 3,300 字。
  ⚠️🔴 **URL slug は `2013` だが、本文は `Millésime 2016` である。slug が陳腐化している。URL 文字列からヴィンテージを読んではならない。**
- **憲章頁** `/en/le-club-tresors-de-champagne/qui-sommes-nous-2/` 237,986 B → テキスト 5,911 字。
- **`product-sitemap.xml`** 85,537 B / 189 URL → Spécial Club 商品 35 件（年別内訳は上記 ③）。**`membre-sitemap.xml`** 27,460 B / 50 URL。**`actualites-sitemap.xml`** 8,489 B / 13 URL。

### 🏛 公的登記・法令
- **INSEE/RNE `recherche-entreprises.api.gouv.fr`**: `q=margaine&activite_principale=01.21Z` → **6 件**（24,949 B）／`q=champagne+margaine&activite_principale=01.21Z` → **2 件**（7,778 B）。SIREN 単体照会 2 件で役員・SIRET を取得。
  ⚠️ **§7b の指示どおり `code_commune` は使わず、NAF ＋ 名称で引いた。**
- **INAO / BO-Agri**: 製品頁 `https://www.inao.gouv.fr/produit/champagne-premier-cru-21056`（743,275 B）および `champagne-21054`（745,401 B）を経由してリンクを列挙し、**ファイル名を推測せずに**取得（§7b）。
  - **2025-07-31 homologué 版**（BO-Agri `document_administratif-677d59b2-...`）: 611,283 B / **28 頁** / md5 `d2f945ab7cda0ddf597d7cc0076bbdaf`。
  - **2019-06-19 版**（INAO extranet）: 568,833 B / **28 頁** / md5 `73501cc16856b42aece0d6e88252a6b1`。
  - 🔴 **抽出器の失敗と是正を記録する（`CDX-111`）**: 自前の `zlib`＋`(...)` 抽出は両 PDF で `Champagne` すら 0 件を返した（CID フォント）。**この時点で「Villers-Marmery は無い」と報告していれば `Premier Cru` は誤りという真実と正反対の結論になっていた。** `pdftotext -enc UTF-8 -layout` に切替後、テキスト 76,107 字 / 81,481 字を取得し、陽性対照 `Champagne` 28 件 / 29 件、`appellation` 37 件 / 68 件を確認した上で `Villers-Marmery` 各 1 件を得た。
  - 🏛 **本文で AOC 名を読んだ**（`D-2026-08-08-03`）: `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « CHAMPAGNE » homologué par l'arrêté du 31 juillet 2025 publié au JORF du 5 août 2025`。**別 AOC の取り違えは無い。**
- **Agence Bio opendata**: 陽性対照 `?siret=94396083100023` → `nbTotal 1`（**照会に使うのと同一パラメータで対照を取った**）。対象 2 SIRET ＋ `nom=MARGAINE` の 3 クエリすべて `nbTotal 0`。
  ⚠️ **最初に SIREN（9 桁）で引いて 0 を得たが、それは対照が `departement=` パラメータだったため無効な測定だった。SIRET（14 桁）に直し、対照も `siret=` に揃えて取り直している。**
- **HVE annuaire（data.gouv.fr、2025-06-01 時点）**: CSV 3,240,226 B / md5 `19eb9c2c48978f71f08eee0b1898e5ae`。**`csv.reader`（delimiter `;`、cp1252 デコード）で 25,330 行**（`grep` は使っていない —— `CDX-78` / `CDX-98`）。陽性対照 `T.P.A.` 1 行 ／ コミューン対照 `VILLERS-MARMERY` 29 行 ／ 対象 `MARGAINE` **0 行**。⚠️ `LEFLAIVE` は 0 行（§7b の警告どおり。対照として不適）。
- **RDAP**: Verisign `.com` 2 件（2,691 B / 2,699 B）。`champagne-margaine.com` registration **2015-04-15T15:59:02Z**・expiration 2027-04-15・last changed 2026-03-30・**登録は生存、DNS のみ消滅**。

### 🏛 TTB COLA — **今バッチの再試行を実施（`CDX-46`）。結果 = challenge。**
- **陽性対照** `https://www.ttb.gov/` → **HTTP 200 / 118,516 B / md5 `e8eaa373d073c39e931325836cfcfb07`。challenge マーカーなし。**（同一 session 内で取得。）
- **ブランド検索 4 クエリ（`CDX-97` に従い別クエリ・union 前提。`D-2026-08-08-02` に従い日付で絞らない）**:

| クエリ | HTTP | bytes | md5 | body 文字列判定 | support ID |
|---|---|---|---|---|---|
| `MARGAINE` | 200 | 46,053 | `d4927e8ff63a4289789c7181e5fbfed0` | 🔴 `Your support ID is:` ＋ `Please enable JavaScript` | `5964387807083701240` |
| `A MARGAINE` | 200 | 45,605 | `e6b861574487b80971179de24f257a2a` | 🔴 同上 | `5964387807086103801` |
| `A. MARGAINE` | 200 | 49,158 | `eb26bc03d8e4fd745c60e2c40f5677b5` | 🔴 同上 | `5964387807089178587` |
| `SPECIAL CLUB` | 200 | 45,359 | `f1a655ef4867d495a9eea8d66b413a5c` | 🔴 同上 | `5964387807095162650` |

- 🔴🔴 **§7b の訂正済み判別法を適用した結果**: **md5 は 4 件とも相異なり、byte 数も相異なる**（support ID が body に埋まるため）。**md5 の相違を「検索が走った」証拠と読めば誤る。** body 文字列を見て初めて **4 件すべて CAPTCHA challenge** と確定した。
- 🔴 **結論: 「未取得 (not retrieved)」である。「未登録 (not registered)」ではない。**
- 🔴 **本件での損失は具体的である**: `_parts.label = null` の 2 行に対して、**ボトルに実際に何が刷られているかを示す 🏛 経路は COLA しか無かった**。生産者区分（RM/NM/RC）と CIVC 職業番号、および 2018 年産の米国輸入実績が、この challenge により取得できていない。**`CDX-86` に従い label 画像は 1 枚も取得していない（検索自体が通っていないため）。**

### 🔍 THÉSEUS 内部
- `migration/out/export/db_wine_canonical.json` — **read-only で読解のみ。928 要素・`producer` 異なり 383。**
- `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json` — **read-only。担当 2 行を verbatim 抽出。**

## Confidence

- `reached_70`: **true**
- `estimated_completeness`: **84%**
- `confidence`: **high（2014 行・Identity・Location・Cuvées の骨格について） / medium（Farming・2018 行について）**

| 節 | 完成度 | 根拠と欠落 |
|---|---|---|
| Identity | **95%** | 🏛 登記 2 法人＋役員＋SIRET、🏢 機関フィシュ、同姓除外まで実測。**欠落 = RM/NM 区分と CIVC 番号。** |
| Overview | **95%** | ✅🏢🏛 の 3 層一致。 |
| History | **65%** | ⚠️ **創業年と世代数が造り手と機関で食い違ったまま**。どちらも一次だが和解できていない。 |
| Location | **95%** | 🏛 法令本文で premier cru を確定。区画名 10 以上を ✅ 実測。 |
| **Farming** | **70%** | 🏛 Agence Bio・HVE を陽性対照付きで測定し、**3 通りの「無い」を言い分けた**。**欠落 = VDC（Viticulture Durable en Champagne）未照会**、および造り手の栽培記述が `pragmatique` 一語しかない。 |
| Winemaking | **90%** | ✅ テクニカルシート 5 種を実体取得。**欠落 = 2014・2018 の数値。** |
| Style | **80%** | ✅ 造り手の記述あり。⚠️ **機関のノートが年跨ぎで使い回されている**ことを検出し無効化した。 |
| **Important Cuvées** | **80%** | 🔴 **2014 は 🏢 機関が名指しで確定。2018 は未確認**（不在の証明ではない）。OBP 2 行への紐付けは明示済み。 |
| Staff Notes | **95%** | 芯 3 点＋⚠️ 8 項目。すべて本文の実測に対応。 |
| Canonical Conflict | **90%** | `CDX-130` 型を 1 件特定し 6 項目で escalate。**波及範囲（他 16 件）は未調査。** |

## Open Questions

1. ❓🔴 **A. Margaine は 2018 年産 Spécial Club を tirage したか。** 🏢 Club は 2018 の発表記事を持たず（2015・2016 の記事も無いので不在に signal は無い）、商品棚にも 2018 は無い（最新 2017 が 1 件）。✅ 造り手サイトは 2016 で止まっている。**2017 については Club が生産者を列挙し、そこに A. Margaine は含まれない**ため、「毎年出す」前提は成り立たない。→ **解決経路: 🏢 Club への直接照会、または現物のバックラベル（Club のクレストとミレジム表記）。** OBP の $345 という価格は 2014（$295）より高く、より若い（＝より最近リリースされた）ヴィンテージと整合はする。**整合は証明ではない。**
2. ❓ **創業年と世代数の食い違い（✅ 1796 年／7 世代 vs 🏢 1910 年／4–5 世代）。** 両方とも一次だが、**何を起点に数えているかを書いた資料が無い**。ぶどう栽培の家系の起点と、自社元詰めメゾンの設立年を別々に数えている可能性が高いが、**推測である**。
3. ❓ **VDC（Viticulture Durable en Champagne）認証の有無。** Champagne の栽培家にとって主要な環境認証経路であり、🏛 Agence Bio・HVE の 2 つが空振りした本件では**最も可能性の高い残り経路**。本 batch では Comité Champagne 系の認証名簿に到達していない。
4. ❓ **canonical `margaine-special-club-2014` の `dosage = "Brut — 5 g/L"` と `aging = "6+ years sur lie"` の出所。** 造り手の実測値は 2016 = 8 g/L、2011 = 7 g/L であり、**5 g/L は本 batch のどの一次資料とも一致しない**。熟成は 2016 で 66 ヶ月（5.5 年）。**canonical のこの 2 値は要検証だが、本 batch では canonical を変更しない。**
5. ❓ **✅ ナビゲーションの `Blanc de Blancs - NM` の `NM` は「Non Millésimé」か「Négociant-Manipulant」か。** 前者と読むのが文脈上自然（同列に `Blanc de Blancs Millésimé` がある）だが、Champagne では後者が確立した略号であり、**造り手はどちらとも説明していない**。生産者区分の判定（Open Question 上の RM/NM）にも直結するため、断定を避けた。
6. ❓ **`CC-A-MARGAINE-01` の波及範囲。** canonical には `special club` を含むレコードが 17 件ある。**OBP の `SPÉCIAL CLUB` セクションに何行あり、そのうち何行が同じ理由で `unresolved` になっているか**を本 batch では調べていない。
7. ❓ **2 法人（`EARL CHAMPAGNE A MARGAINE PERE ET FILS` と個人事業 `ARNAUD MARGAINE`）のどちらが、どのキュヴェを瓶詰めしているか。** 🏛 登記は両方とも NAF 01.21Z・同一コミューンとしか言わない。`CDX-129` の観点では**どちらも 2014・2018 の両収穫時に存在していた**ので本件の結論は揺らがないが、認証や COLA を将来引くときはこの分岐が効く。
