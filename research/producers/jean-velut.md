# Jean Velut

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Jean Velut"` を持つレコードは実測 3 件。**全文字列走査でも `velut` は同じ 3 件、`montgueux` も同じ 3 件（他生産者の混入なし）。
> 🔴 **intake evidence が刷る「canonical キュヴェ 1 件」に相当する表現は、本生産者では成立しない。**`velut-temoignage-2008` と `jean-velut-temoignage-2015` は **`name` が `"Témoignage Blanc de Blancs Extra Brut"` でバイト同一**であり、evidence の集約行はこれを畳む。**本書は 3 件を自分で数え、3 件として扱う。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。🔍 `source_section` を持つ canonical レコードは **928 件中 0 件**（`CDX-149` 再確認）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`champagne-velut.fr` および同社 e-boutique） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・`geo.api.gouv.fr`・INAO cahier des charges・HVE annuaire (data.gouv)・Agence Bio opendata・TTB COLA） ／ `🏢` **機関発行者**（association Passion Chardonnay・Comité Champagne） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:2358ad4e99` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS` | `"Temoignage"` | 2015 | $215 | `alias` 0.9（`producer:exact` / `cuvee:alias` / `vintage:exact`） |
>
> 🔍 **matcher の提案先は `cuvee:jean-velut-temoignage-blanc-de-blancs-extra-brut`、実レコードは `jean-velut-temoignage-2015`。本書の結論は「マッチ先そのものは正しい」である。**⚠️ **ただし `alias` / 0.9 は「正しい」ことの情報を持たない。**§Canonical Conflict で 3 レコードを 1 フィールドずつ造り手の一次記述に照合した。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`CDX-176` に従い `prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=champagne-velut.fr&matchType=domain&output=json&fl=timestamp,original,statuscode,digest&collapse=urlkey&limit=6000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **398** |
> | 日付幅 | **2012-10-01 → 2025-11-21** |
> | ステータス内訳 | 200:359 / 404:20 / 301:8 / `-`:5 / 302:3 / 503:2 / 405:1 |
> | ホスト内訳 | `www.champagne-velut.fr` 371 ／ `www.champagne-velut.fr:80` 24 ／ `champagne-velut.fr` 3 |
> | 年別 | 2012:1 2013:2 2014:1 2015:53 2016:8 2017:5 2019:5 2020:68 2021:97 2022:38 2023:117 2024:1 2025:2 |
> | PDF | 3 |
> | 🔴 **OBP のヴィンテージ（2015）を挟む捕捉** | **有り。**2015 年に 53 URL、2016 年に 8 URL。**ただし当該キュヴェの発売は 9 年熟成後（2025 年前後）であり、「ヴィンテージを挟む」ことはこのキュヴェの記述の回収可能性を意味しない** → §Sources ⚠️ |
> | 🔴 **旧版に残る当該キュヴェの直接資料** | **1 本。**`📄 2017-03-27` `http://www.champagne-velut.fr/produit-4-temoignage_-_millesime_2008.html`（**14,472 B**）＝ **`Témoignage` の 2008 年ミレジメ商品ページ。**本書はこれを 2008 レコードの検証にのみ用いる。 |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ✅ `champagne-velut.fr/robots.txt`（**126 B**・`User-agent: * / Disallow: /wp-admin/ / Allow: /wp-admin/admin-ajax.php` ＋ sitemap 宣言）は**取得を禁じていない**。`CDX-156` の型（`robots.txt` が SPA 殻を返す）ではなく、本文に `User-agent:` を確認した。
> ✅ e-boutique（Shopify）の `robots.txt`（**3,678 B**）も `Allow: /` であり、禁じているのは**決済の自動完了**のみ（`Checkouts are for humans.`）。**本書は購入動線に一切触れていない。**
> ⚠️ **ただし `mentions-legales` §5 は「Le Client ne peut en aucune manière réutiliser, céder ou exploiter pour son propre compte tout ou partie des éléments ou travaux du Site.」と定める。**これは**取得**ではなく**再利用**の制限である。本書は複製せず、出典を明示した短い引用にとどめる。**辞退した URL は 0 本、失われた被覆は 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性（`CDX-93` / `CDX-185`）——「ドメイン文字列がそれらしい」で採用していない**
>
> 許された経路のうち **① 機関ディレクトリの外部リンク**と **③ 登記住所との一致**の**両方**が独立に閉じた。
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 **association Passion Chardonnay**（2014 年設立・「12 VIGNERONS - 10 TERROIRS - 1 CÉPAGE」）の会員フィシュ | **`Benoît Velut / Montgueux / https://www.champagne-velut.fr`** ——**機関側から当該ドメインへの外部リンクが立っている。**（サイト側フッターにも `Membre de l'association` として同協会へのリンクがある＝双方向） |
> | ③ 🏛 **登記住所との一致** | ✅ `mentions-legales` 本文: **`Propriétaire : EARL CHAMPAGNE VELUT … Numéro de TVA: FR67 380512459 – 9 RUE DU MOULIN 10300 MONTGUEUX`**。🏛 `recherche-entreprises`: **SIREN `380512459` = `EARL VELUT`／siège SIRET `38051245900021`／`9 RUE DU MOULIN 10300 MONTGUEUX`。TVA 番号の下 9 桁が SIREN と一致し、住所も一致する。** |
> | 📄 **旧版による三重確認** | 📄 2017 年捕捉のフッターも **`9 rue du Moulin / 10300 MONTGUEUX / contact@champagne-velut.fr`**。**同一ドメインが 2012 年から同一住所を刷り続けている。** |
>
> 🔴🔴 **`CDX-185` はここで反証の側に立つ。**「シャンパーニュのサイトに刷られた SIREN は CIVC のものかもしれない」は正しいが、**「だから SIREN で真正性を測れない」は行きすぎである。**本サイトが刷るのは **CIVC の `78038582900012` ではなく、自社の TVA 番号 `FR67 380512459`** であり、**それは登記の SIREN と一致する。**→ `CDX-196`（a）
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Jean Velut` ／ `"Temoignage"` ／ 2015 ／ $215 | 🔍 OBP |
| 造り手の自称 | **`Champagne Jean Velut`／`Vigneron à Montgueux`**（全ページの `<title>`） | ✅ |
| 法人 | **`EARL VELUT`**（SIRENE の `nom_complet`） | 🏛 |
| 法人（自社表記） | **`EARL CHAMPAGNE VELUT`**（mentions légales 本文・資本金 112 492,13 €） | ✅ |
| 法人（HVE 登録簿表記） | **`CHAMPAGNE JEAN VELUT`** | 🏛 |
| SIREN / siège SIRET | **`380512459`** ／ **`38051245900021`** | 🏛 |
| 設立 / 状態 | **1990-10-11** ／ **`A`（活動中）・`date_fermeture` 無し** | 🏛 |
| NAF / 法形態 | **`01.21Z` Culture de la vigne** ／ **`6598`（EARL）** | 🏛 |
| Gérant | **`VELUT BENOIT CAMILLE MARCEL`（生 1987）** | 🏛 |
| 住所 | **9 rue du Moulin, 10300 Montgueux** | 🏛 ✅ 📄 |
| 取引区分 | **Récoltant-Manipulant**（📄 2017 年版 `<title>` に `Récoltant Manipulant`） | 📄 |
| 現行ドメイン | `champagne-velut.fr`（WordPress・OVH・制作 Hachetag） ／ e-boutique `champagne-velut-boutique.fr`（Shopify） | ✅ |
| 米国輸入者（最新） | **`BONHOMIE WINE IMPORTS LLC`（NJ-I-15142）** | 🏛 COLA |

⚠️ **同一法人に 3 つの公式表記が並存する。**🏛 SIRENE は `EARL VELUT`、✅ 自社は `EARL CHAMPAGNE VELUT`、🏛 HVE 登録簿は `CHAMPAGNE JEAN VELUT`。**HVE 登録簿には SIRET 列が無く、突合は住所文字列でしか行えない。** → `CDX-195`

🔴 **`CDX-129` の型は立たない。**当該法人は 1990 年設立・現在も `A`。**2015 年の収穫時（2015 年 9 月）にも、2016 年 4 月のティラージュ時にも、この法人は存在していた。**

🔍 **同姓の別法人が同一住所に 3 つある（混同禁止）**: 🏛 `DENIS VELUT`（SIREN `411130198`・個人事業・NAF `01.21Z`・1997 年）／🏛 `GFA VELUTBAR`（`413932831`・NAF `68.20B` 不動産・1997 年・associés に Denis / Benoît / Paul / Lionel）／🏛 `SCI CHANET`（`330074543`・NAF `68.20B`・1984 年）。**さらに 🏛 `BENOIT VELUT (VELESTAB)`（`793434317`・NAF `01.61Z`・2013 年設立・`C` 廃止済）も同住所。**⚠️ **ワインを名乗るのは `EARL VELUT` のみである。**

---

## Overview

✅ **モンゲ（Montgueux、オーブ県、10300）に拠点を置く récoltant-manipulant。**シャルドネを軸に、ブラン・ド・ブラン、ブラン・ド・ノワール、ロゼ、コトー・シャンプノワ・ルージュまでを 8 キュヴェで構成する。

🏢 **規模（association Passion Chardonnay 会員フィシュ本文、造り手自身の署名テキスト）**: **7.7 ha ／ シャルドネ 85% ・ピノ・ノワール 15% ／ 年産 28,000 本。**
⚠️ **「7.5 ha」という数字が流通側に見られるが、本書は採らない。**機関フィシュ（🏢）と一致しないうえ、出典が小売である（公式ソースのみ・`feedback_official_sources_only`）。

✅ **自社の言葉**: 「Comme des interprètes, notre mission est de vous transmettre ce que l'année, la météo, le sous-sol et les imprévus ont pu graver dans nos vins.」（Partager）

---

## History

✅ **「Notre famille produit du vin dans la région depuis le XVIème siècle.」**（Révéler）——一族の当地でのブドウ栽培は 16 世紀に遡ると自称する。⚠️ **一次史料は提示されておらず、本書はこれを「造り手の自称」以上のものとして扱わない。**

✅ **「Il y a 60 ans, une génération de nouveaux vignerons a décelé, sur les douces pentes de Montgueux, un terroir encore enfoui sous la friche.」** そのなかで **Jean Velut と妻 Huguette** がモンゲの評判を興し、**息子 Denis が畑を広げ、1976 年にシャンパーニュ生産を開始**。現在は **Denis の息子 Benoît** が引き継ぐ。

🏛 **登記はこの世代交代と整合する。**`EARL VELUT`（1990 年設立）の現 gérant は **`VELUT BENOIT CAMILLE MARCEL`（生 1987）**、`DENIS VELUT`（生 1958）は 1997 年から自身の登録を保持し、`GFA VELUTBAR` では **Denis が gérant、Benoît・Paul・Lionel が associé**。
🏢 Passion Chardonnay も **「Son fils Denis et son petit-fils Benoît travaillent actuellement sur 7,7 hectares」** と書く。
⚠️ **登記は親子関係を明示していない。**「Denis の息子が Benoît」は ✅ と 🏢（いずれも造り手自身の署名テキスト）に依る。

📄 **2017 年時点の旧サイトは、キュヴェ構成が現在と異なる**（Premier Temps / Lumière et Craie / Champagne Rosé / **Témoignage - Millésimé 2008** / Le Coteau Champenois Rouge / Patience - Brut Nature）。**`Noir de Craie` と `L'Oubliée` と `Tocade` は当時のラインナップに無い。**

---

## Location

🏛 **Montgueux ＝ INSEE コミューン `10248`／県 `10`（Aube）／郵便番号 `10300`／人口 386。**`geo.api.gouv.fr` は正しく返す（陽性対照 `Troyes` = `10387` も同一パラメータで返る）。**`CDX-183` の「2016 年以前のコミューン名が INSEE で解決しない」型はここでは起きていない。**

🔴🔴 **【格付け】モンゲはグラン・クリュでもプルミエ・クリュでもない。法令本文で確認した（rule 11b の指示どおり II b) を自分で読んだ）。**

🏛 **出典 2 本（両方を読み、一致を確認した）**
- `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（**928,728 B**・25 頁・md5 `c0d8200339c7f377e53f7558c2424ee1`・2022 年 2 月 9-10 日 comité national 意見に基づく PNO）
- `https://extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（**568,833 B**・28 頁・md5 `73501cc16856b42aece0d6e88252a6b1`・**décret n° 2010-1441 で homologué された版**）

**抽出の生存証明（`CDX-132` 対策・`pdftotext -layout`、それぞれ 81,701 字 / 81,481 字）**: 文書内対照語 `commune` 28 / 28、`Aube` 5 / 5、`Ambonnay` 1 / 1、`Ay` 3 / 3、`Montgueux` **1 / 1**。**ダイアクリティカル除去の前後でカウント不変**、`\s*-\s*` 正規化後も `CHAMPAGNE` 2 件で不変、**`CHAM PAGNE` 型の空白注入は 0 件**。**抽出は生きている。**

🏛 **II. ― Dénominations géographiques, indication du millésime, mentions complémentaires, b)**（2 版で本文一致）:
> `« En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions " grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy. »`

🔴 **17 コミューン、すべて Marne 県。**続く **II c)** が `premier cru` 単独の 40 コミューンを列挙するが、**そこにも Montgueux は無い。**
⚠️ **法令は `Ay` とダイアクリティカル無しで書く**（造り手側は `Aÿ`）——`CDX-153` が本文で再現した。

🔴 **`CDX-186` の訂正は正しく、かつ両半分が半分ずつ正しかった。**CDC は**格付けコミューンは列挙する**（II b / II c）。一方 **IV は生産地域そのものを列挙せず、`« les territoires délimités par l'article 17 de la loi du 6 mai 1919 »` に委任する**（例外規定のみコミューン名を挙げる）。**「CDC はコミューンを列挙しない」も「CDC はコミューンを列挙する」も、節を指定せずには真偽が決まらない。** → `CDX-196`（b）

🔴🔴 **【地理単位】モンゲは「コート・デ・バール」ではない。法令も造り手も、そう書いていない。**
🏛 **CDC X.1° a)（自然要因）**は生産地域を 3 つの構造に分ける:
> `« ― la Côte d'Ile-de-France dans la Marne … ; ― la Côte de Champagne avec le Vitryat marnais et le secteur aubois de Montgueux ; ― la Côte des Bar entrecoupée de multiples vallées … »`

🔴 **Montgueux は第 2 の「Côte de Champagne」に置かれ、「Côte des Bar」は別項として並置される。**
✅ 造り手も同じことを言う: 「Au Sud, nos voisins de la Côte des Bar reposant sur le calcaire ancien du Kimméridgien ; au Nord nos alter-ego de la Côte crayeuse « d'Ile de France »」。
→ 🔴 **canonical 3 件中 2 件がこれと逆を書いている。** §Canonical Conflict ① ／ `CDX-192`

✅ **地形と土壌（造り手の記述）**: 標高 **270 m** の独立丘。東にトロワ、北にセーヌ谷、西に Pays d'Othe。**村全体の植栽面積は 214 ha** にすぎず、**シャルドネが 90% 超**を占める（「le village de Chardonnay le plus méridional de la Champagne」）。土壌は **9,000 万年前・チューロニアン期の白亜**で、円石藻（Coccolithes）の堆積に由来する。
🏢 Passion Chardonnay も白亜と円石藻・約 9,000 万年（Crétacé）という同一の説明を、協会全体の枠組みとして掲げる。

---

## Farming

✅ **除草は機械的**: 畝間は不耕起で草を生やし、**刈り取り（tonte）と条間の中耕（binage）**で調整。秋から春にかけて **マメ科・穀類・アブラナ科の混播**。
✅ **施肥は自然素材**（écorces / guano / compost）——「nous nourrissons d'abord le sol」。🏢 協会フィシュも **「La fertilisation est 100% organique (fumier de cheval, guano, écorces) et les vignes 100% enherbées」** と書き、**馬糞**を加えて記述が一段細かい。
✅ **病害対策は予防が第一**（栄養バランス・厳格な剪定・丁寧な芽かき・relevage による通風）。**最後の手段としての防除剤について、造り手は「有機農業で使用可能なものもそうでないものも（utilisables en agriculture biologique ou non）」使うと明記する。**
✅ **区画周囲の土手（talus）と生垣（haies）を維持・再植栽。**

🏛 **認証（rule 10：範囲・期日・主体の 3 点そろえる）**

| 認証 | 範囲 | 期日 | 主体 | 層 |
|---|---|---|---|---|
| **HVE niveau 3** | 経営体（exploitation）単位 | **certification 日 `02/06/2024`** | **`CHAMPAGNE JEAN VELUT` / `9, RUE DU MOULIN` / `10300` / `MONTGUEUX`**（登録簿に SIRET 列なし＝住所突合） | 🏛 |
| **Viticulture Durable en Champagne (VDC)** | 造り手は「doublement certifiée」と表明 | ❓ **不明** | ❓ **公開登録簿を特定できず** | ✅ のみ |

🏛 **HVE 実測手順（rule 5 準拠・`grep` は使っていない）**: `data.gouv.fr` API でデータセット `61a92b5148113b5780a01cfb` を引き、`annuaire-des-exploitations-hve-juin-2025.csv`（**3,240,226 B**）を取得。**`utf-8` デコードは失敗し `cp1252` で成功**、**`csv.DictReader`（delimiter `;`）で 25,329 行**。`VELUT` を含む行は **1 行**、`MONTGUEUX` を含む行は **16 行**。
🔴 **その 1 行の `Activité principale végétale` は `Grandes cultures : céréales, oléagineux, protéagineux, autres` であって `Viticulture` ではない。**同ファイル内の他のモンゲ登録者（`EARL VIGNOBLE THERREY ERIC`・`EI ANTOINE BIGARD`・`EI HERVÉ LASSAIGNE` 他）は**すべて `Viticulture`**。→ 🔴 `CDX-195`
⚠️ **本書は「HVE 認証を持つ」を主張し、「大規模穀作経営である」は主張しない。**登録簿の活動欄は NAF と同様、統計上の分類であり、🏛 SIRENE の NAF は `01.21Z`（ブドウ栽培）である。

🏛 **有機認証は無い（有効な不在）**: Agence Bio opendata に siège SIRET `38051245900021` を照会 → **`nbTotal: 0`**。**同一パラメータ `?siret=` による陽性対照**（`82226934600018` = `ACTORIUS`、Aube 県）→ **`nbTotal: 1`。したがってこの不在は有効な不在である**（`CDX-111` / `CDX-137`）。
⚠️ **不在は「非認証」を意味するのみで、栽培内容の評価ではない。**造り手自身が有機を名乗っていないこととも整合する。

---

## Winemaking

✅ **プレスの時点から区画を分ける**: 「nous isolons au pressoir chacune de nos plus belles parcelles afin de laisser leur identité s'exprimer le plus clairement possible」。以後の醸造は **「simple et sans artifice」**、全区画を同じ扱いにし、片方を補正して「メッセージを濁らせる」ことをしない。
✅ **アッサンブラージュを「acte fondateur」と位置づける。**最新収穫のワインと過去収穫の「pépites」を都度試飲し、配合と、リザーヴに回す分を決める。
✅ **エントリーの `Premier Temps` は 30 か月ほどで出荷**——「le double du temps minimal pour un Champagne」。

🔴 **本 OBP 行のキュヴェ ―― `Témoignage 2015` の技術数値は、すべて造り手自身の記述に一致する（1 フィールドずつ照合した）。**

✅ **原文（Partager / 該当キュヴェ枠、末尾行）**: `« Tirage : Avril 2016 – 100% Chardonnay – Dosage : 5g/L »`
✅ **同枠 Identité**: `« Nos cuvées millésimées révèlent nos coups de cœur lors de la dégustation des vins de base. Un pur Chardonnay sublimé par 9 années de maturation. »`
✅ **英語版（The signatures）**: `« Bottling : April 2016 – 100% Chardonnay – Dosage : 5g/L »`

| フィールド | canonical `jean-velut-temoignage-2015` | 造り手の一次記述 | 判定 |
|---|---|---|---|
| `grapes` | `Chardonnay 100%` | 「100% Chardonnay」 | ✅ 一致 |
| `dosage` | `Extra Brut — 5 g/L` | 「Dosage : 5g/L」＋分類 `Extra Brut Millesimé 2015` | ✅ 一致 |
| `aging` | `9 years' maturation as published by the house (tirage April 2016)` | 「9 années de maturation」／「Tirage : Avril 2016」 | ✅ 一致 |
| `vintage` | `2015` | 「Blanc de blancs - Extra Brut Millesimé 2015」 | ✅ 一致 |
| `color` | `Blanc de Blancs` | 「Blanc de blancs」 | ✅ 一致 |

🏛 **法令との整合**: CDC V.5° a) は **millésimé の消費者向け出荷を「ティラージュから最低 36 か月」**と定める（非ミレジメは 15 か月）。**2016 年 4 月ティラージュ ＋ 9 年熟成は、この下限を大きく上回る。**

⚠️ **造り手が公表していない項目（本書は書かない）**: 圧搾レジーム、**マロラクティック発酵の有無**、熟成容器、**デゴルジュマン時期**、リキュール・デクスペディシオンの内容、生産本数。→ `❓` Open Questions

---

## Style

✅ **造り手が自ら掲げる村の風味指標**: 「nos raisins portent une signature gourmande, mûre, riche et élégante à la fois grâce au sous-sol de craie. Les fruits exotiques cohabitent avec la salinité et la fraîcheur, les agrumes répondent aux pêches et au miel d'acacia.」
——**エキゾチックフルーツ／塩気とフレッシュさ／柑橘に呼応する桃とアカシアの蜂蜜**。canonical 2015 レコードの `tasting` はこの 4 語群をそのまま受けている。

✅ **`Témoignage` 固有の記述（Empreinte）**: 「Le long vieillissement de cette cuvée unique a condensé toute une histoire que Témoignage chuchotera dans votre verre.」——**香味の列挙ではなく、長期熟成が「一つの物語を凝縮した」という比喩のみ。**
🔴 **したがって「黄桃・パイナップル・レモンコンフィ・ブリオッシュ・ヘーゼルナッツ」といった具体的な香味語は、このキュヴェについて造り手が発したものではない。**村レベルの指標からの外挿である。→ §Canonical Conflict ④

✅ **料理の合わせ（造り手自身）**: 「les poissons cuisinés à la japonaise, en cuisson tataki」／「St Jacques saisies et ananas rôti」／「homard rôti … sauce au beurre citronné」／「notre célèbre Chaource」／「Ste Maure de Touraine」。**canonical の `food_pairings` 5 項目はこの 5 つに一対一で対応する。** ✅ 一致

---

## Important Cuvées

✅ **造り手はキュヴェを 3 群に分ける**（FR ／ EN）:
**`Les intemporels`** = `The eternal` ／ **`Les identitaires`** = `The signatures` ／ **`Les pas de côté`** = `The side steps`

| 群 | キュヴェ | 造り手が公表する仕様 |
|---|---|---|
| Les intemporels | **Premier Temps** | Brut、Chardonnay 90% / Pinot Noir 10%（40 年来 80–100% Ch）、**Dosage 7 g/L**、現行ティラージュ 2023（36 か月熟成・2022 年 85% ＋ リザーヴ 15%） |
| Les intemporels | **Tocade** | Demi-sec、**32 g/L**（「le minimum pour un demi-sec」） |
| Les intemporels | **Lumière et Craie** | Blanc de blancs・**100% vins de réserve**・Brut、**Dosage 5 g/L**、現行ティラージュ 2020、タンクで 1–5 年 ＋ 瓶内で数年 |
| **Les identitaires** | 🔴 **Témoignage 2015** | **Blanc de blancs Extra Brut Millésimé 2015、100% Chardonnay、Tirage 2016 年 4 月、9 années de maturation、Dosage 5 g/L** |
| Les identitaires | **Patience** | Blanc de blancs・100% réserve・**Brut Nature（zéro dosage）**、最低 7 年熟成。**現在「temporairement indisponible」** |
| Les identitaires | **L'Oubliée** | Blanc de blancs Extra Brut、**オーク樽発酵**、単一年、5 年熟成、**Dosage 4 g/L**、現行ティラージュ 2022 |
| Les pas de côté | **Noir de Craie** | Blanc de Noirs Extra Brut、**Pinot Noir 100%**、樹齢 54 年の 1 区画（ブルゴーニュ由来の台木）、**Dosage 3 g/L**、現行ティラージュ 2021 |
| Les pas de côté | **Rosé** | Saignée・Pinot Noir 100%・Brut、半量カルボニック、**Dosage 7 g/L**、現行ティラージュ 2023 |
| Les pas de côté | **Coteaux Champenois Rouge** | Pinot Noir 2023、「certaines années」のみ |

✅ **e-boutique 実売価格（造り手直販・税込表示）**: **Témoignage 2015 = €37,20** ／ L'Oubliée €46,00 ／ Lumière et Craie €34,00 ／ Noir de Craie €33,40 ／ Rosé €29,50。
🔍 **OBP のオンプレミス価格は $215。**⚠️ **比較は輸入・流通・店舗マージンを跨ぐため、本書は倍率を計算しない。**

🏛 **米国ラベル承認（TTB COLA）—— `Témoignage` の COLA は存在しない**
ブランド `%VELUT%`（2012-01-01 → 2026-12-31）で **11 件**、うち **brand `JEAN VELUT` は 5 件**:

| TTB ID | 承認日 | Fanciful Name | Class/Type | Grape | 輸入者 |
|---|---|---|---|---|---|
| `12017001000075` | 2012-02-08 | （空欄） | SPARKLING WINE/CHAMPAGNE | N/A | WOLF VALLEY IMPORTS LTD.（PA-I-15121） |
| `13267001000121` | 2013-10-24 | （空欄） | **TABLE RED WINE** | N/A | （NJ-I-15142） |
| `20338001000193` | 2020-12-07 | **LUMIERE ET CRAIE** | SPARKLING WINE/CHAMPAGNE | Chardonnay | CÔTE D'OR IMPORTS LLC（OR-I-15039） |
| `22221001000655` | 2022-08-12 | **L'OUBLIEE** | SPARKLING WINE/CHAMPAGNE | Chardonnay | BONHOMIE WINE IMPORTS LLC（NJ-I-15142） |
| `26054001000116` | **2026-03-06** | （空欄） | SPARKLING WINE/CHAMPAGNE | Chardonnay | BONHOMIE WINE IMPORTS LLC（NJ-I-15142） |

🔴 **`Témoignage` / `TEMOIGNAGE` を fanciful name に持つ `JEAN VELUT` の COLA は 0 件。**
❓ **2026-03-06 の `26054001000116`（fanciful 空欄・Chardonnay・sparkling）が本キュヴェである可能性は排除できないが、登録簿はそれを述べていない。**ラベル画像は `CDX-86`（画像 endpoint がセッション内で前回画像を返す）を踏まないため取得していない。
🔍 **2013 年の `TABLE RED WINE` は、造り手の `Coteaux Champenois Rouge` と整合する。**

---

## Staff Notes

⚠️ ① **「モンゲ ＝ コート・デ・バール」と言わない。**法令（CDC X.1° a）も造り手も、モンゲを **Côte de Champagne**（Vitryat と並ぶ白亜の区域）に置き、Côte des Bar（キンメリジャンの石灰岩）とは別の単位として扱う。**行政区分としてオーブ県であることと、地理単位としてコート・デ・バールであることは別の話である。**
⚠️ ② **格付けの話が出たら「無格付け」と即答してよい。**CDC II b) の grand cru 17 コミューンも II c) の premier cru 40 コミューンも、**全て Marne 県**であり、Montgueux は含まれない。**これは「格が低い」ではなく「制度の対象外」である。**
⚠️ ③ **「シャンパーニュのモンラッシェ」は造り手の自称ではない。**✅ サイトが引くのは **Heidsieck の chef de caves、Daniel Thibaut の言**——「S'il est un Montrachet en Champagne, c'est à Montgueux qu'on le trouvera !」。**帰属を落として「モンゲはシャンパーニュのモンラッシェ」とだけ言わない。**
⚠️ ④ **熟成年数の言い方**: 造り手は「**9 années de maturation**」と書き、「9 years **sur lie**（澱の上で 9 年）」とは書いていない。**デゴルジュマン時期が非公表である以上、「澱と 9 年接触」は言えない。**「ティラージュ 2016 年 4 月から 9 年の熟成」と言う。
⚠️ ⑤ **ドザージュ 5 g/L は Extra Brut。**同蔵の `Lumière et Craie` も 5 g/L だが分類は **Brut**。⚠️ **同じ数値が別の分類で刷られている**ので、数値と分類を並べて言う。
⚠️ ⑥ **有機・ビオディナミとは言わない。**🏛 Agence Bio に登録が無く（有効な不在）、✅ 造り手自身が「有機で使用可能なものもそうでないものも」使うと明記している。**言えるのは HVE レベル 3（2024-06-02）と VDC。**
⚠️ ⑦ **MLF・樽・デゴルジュマンを聞かれたら「蔵は公表していない」。**`L'Oubliée` にはオーク樽の言及があるが、**`Témoignage` には無い。**他キュヴェの仕様を本キュヴェに移さない（本バッチで 2 度計測された誤りの型）。
⚠️ ⑧ **綴りは `Témoignage`（アクセント有り）。**メニューは `Temoignage` と刷るが、**造り手は FR / EN 両ページで 3/3 アクセント付き、アクセント無しは 0 件。**アクセントを落とすのは機械層（Shopify のスラッグ・2017 年の旧 URL・TTB 登録簿）である。

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない（rule "Matcher untouched. Implementation forbidden."）。**

🔍 **canonical 実測 3 レコード**（evidence 行の集約表現が畳んでいる。`name` がバイト同一のため）:
`velut-lumiere-et-craie`（NV）／`velut-temoignage-2008`（2008）／`jean-velut-temoignage-2015`（2015）

**① 🔴🔴 `subregion` が 3 件中 2 件で法令・造り手の双方と矛盾する（`CDX-192`）**

| レコード | `subregion` | 判定 |
|---|---|---|
| `jean-velut-temoignage-2015` | `Montgueux — Aube` | ✅ 正しい |
| `velut-temoignage-2008` | 🔴 `Montgueux — Côte des Bar` | 🔴 誤り |
| `velut-lumiere-et-craie` | 🔴 `Montgueux — Côte des Bar` | 🔴 誤り |

🔴 **散文側はさらに強く誤っている。**`velut-lumiere-et-craie` の `description` は「コート・デ・バールのモンゲ村」「**コート・デ・バールでは珍しいチョーク丘陵**」と書き、`description_en` は `"a Chardonnay enclave on the Côte des Bar"` / `"The chalk hills here are unusual for the Côte des Bar"`。`velut-temoignage-2008` も `"the chalk terroir of Montgueux"` を Côte des Bar の枠内で語る。
🏛 **CDC X.1° a) は Montgueux を `la Côte de Champagne` に置き、`la Côte des Bar` を別項として並べる。**✅ 造り手は「Au Sud, nos voisins de la Côte des Bar reposant sur le calcaire ancien du Kimméridgien」と、**隣人**として書く。
🔴 **同一生産者の 3 レコードが 2 対 1 で割れている＝ canonical 内部の不整合であり、外部との不一致でもある。**

**② 🔴🔴 `velut-temoignage-2008` の技術数値に一次的裏づけが無い（`CDX-191`・本バッチ `CDX-179` の型の再現）**

| フィールド | canonical 2008 | 造り手の記述 | 判定 |
|---|---|---|---|
| `grapes` | `Chardonnay 100%` | 📄 2017 年商品ページに「millésimée」の説明はあるが**セパージュの明示は無い**。✅ 現行サイトはミレジメ群を「Toujours 100% Chardonnay」と総称する | ⚠️ 群レベルの記述からの推定 |
| `dosage` | 🔴 `Extra Brut — 3 g/L` | 📄 **2008 年ページにドザージュの記載は一切無い。**🔴 **`3 g/L` は現行サイトが `Noir de Craie` に公表している値である** | 🔴 **裏づけ無し** |
| `aging` | 🔴 `10+ years sur lie` | 📄 **記載無し。**✅ 現行サイトにも 2008 年の熟成年数は無い | 🔴 **裏づけ無し** |

📄 **2008 年ページが実際に述べていること（全文の要旨）**: 一部の年はベースワインが単独で成り立ち、長期熟成で潜在力を出せると判断して millésimée を仕立てる。2008 は「millésime attendu, encore plein d'énergie」で、口中は「fraîche et charpentée」、花の香りに**アーモンドとヴィエノワズリー**が重なる。
🔴 **canonical 2008 の `tasting`（ライムのコンフィ／サワークリーム／白トリュフ／ヘーゼルナッツ）は、造り手が書いた 2 語（amande / viennoiserie）のいずれとも一致しない。**

**③ ⚠️ `velut-lumiere-et-craie` の 3 フィールドに裏づけが無い**
- 🔴 `aging: "24+ months sur lie"` — ✅ 造り手は「タンクで 1–5 年 ＋ 瓶内で数年（vieilli encore plusieurs années en bouteille）」と書く。**「24 か月以上シュール・リー」は造り手の言い方ではない。**
- 🔴 `winemaking`: 「ステンレスタンクで発酵。**マロラクティック発酵あり**。**手作業デゴルジュマン**」 — ✅ **造り手は MLF もデゴルジュマン方式も公表していない。**（`velut-temoignage-2008` も同じ 2 語を持つ）
- ⚠️ `description`: 「ヴェルの**エントリー・ブラン・ド・ブラン**」 — ✅ 造り手は `Lumière et Craie` を「**notre synthèse de Montgueux**」と呼び、**「cuvée fondatrice」は `Premier Temps`** である。**序列の付け方が造り手の分類（intemporels / identitaires / pas de côté）と異なる。**
- ✅ `dosage: "Brut — 5 g/L"` は一致。

**④ ⚠️ `jean-velut-temoignage-2015` は技術値が全て正しい一方、`tasting` は村レベル記述からの外挿である**
🔴 **本 OBP 行のマッチ先レコードは、`grapes` / `dosage` / `aging` / `vintage` / `color` / `food_pairings` のすべてが造り手の一次記述と一致する（上表）。**本バッチで `alias` / 0.9 行が rule 13 を無傷で通った初例。
⚠️ **ただし `tasting` / `tasting_en` の香味語（黄桃・パイナップル・レモンコンフィ・アカシアの蜂蜜・ブリオッシュ・ヘーゼルナッツ）は、造り手が `Témoignage` について発した語ではない。**造り手の当該キュヴェ記述は「長い熟成が一つの物語を凝縮した」という比喩のみで、香味語は**村レベル**（Révéler の「fruits exotiques / salinité / agrumes / pêches / miel d'acacia」）に属する。**誤りではないが、層が違う。**
⚠️ `obp_note` は「蔵元 e-boutique の直販価格は €37.20」と書く。**本書の実測でも €37,20 で一致する**（2026-08-09 時点）。✅

**⑤ ⚠️ 日本語表記が canonical 内で割れている**
`velut-lumiere-et-craie` は「**ジャン・ヴェル**」、`jean-velut-temoignage-2015` は「**ジャン・ヴリュ**」。**同一人物・同一生産者に 2 つのカタカナ表記が併存する。**🔒 本書はどちらが正しいかを主張しない（一次音源を取得していない）。→ `❓` Open Questions

**⑥ 🔍 matcher について記録のみ**
`cuvee_state: alias` の根拠は「メニュー `Temoignage` ⊆ canonical `Témoignage Blanc de Blancs Extra Brut`」。**アクセントの有無を跨いだ包含判定は働いている。**
🔴 **ただし evidence 行「canonical に vintage 2015 実在（保有: 2008, 2015）」は、`name` がバイト同一の 2 レコードを保有ヴィンテージの列としてのみ表現しており、`Lumière et Craie`（NV）を含めた 3 レコードの存在を明示しない。**`_collision_risk: LOW` は妥当だが、**「canonical にこの生産者のレコードが何件あるか」は evidence からは読めない。**

---

## Sources

**✅ 造り手の署名層（`champagne-velut.fr` — SIREN/TVA と登記住所で真正性を確認済）**
- `https://www.champagne-velut.fr/partager/`（68,291 B）— 全 9 キュヴェの Identité / Empreinte / Amitiés / Suggestions と技術仕様
- `https://www.champagne-velut.fr/en/sharing/`（64,661 B）— 同英語版（`The signatures`）
- `https://www.champagne-velut.fr/reveler/`（55,470 B）／ `https://www.champagne-velut.fr/en/243-2/`（53,679 B）— 村・地質・家族史
- `https://www.champagne-velut.fr/respecter/`（57,724 B）— 栽培・認証・醸造姿勢
- `https://www.champagne-velut.fr/mentions-legales/`（77,586 B）— `EARL CHAMPAGNE VELUT` / `FR67 380512459` / 9 rue du Moulin
- `https://www.champagne-velut.fr/contact/`（55,866 B）— 訪問は 48 時間前予約制
- `https://champagne-velut-boutique.fr/products/temoignage-2015`（190,199 B）— **€37,20 EUR**

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: 398 URL / 2012-10-01 → 2025-11-21
- `https://web.archive.org/web/20170327192931/http://www.champagne-velut.fr/produit-4-temoignage_-_millesime_2008.html`（14,472 B）— 2008 ミレジメの当時の記述、住所・`Récoltant Manipulant`

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search?q=velut&code_postal=10300` — 11 法人。`EARL VELUT` SIREN `380512459`
- `geo.api.gouv.fr/communes?nom=Montgueux` — `10248` / `10` / `10300` / 386 人（陽性対照 `Troyes` = `10387`）
- `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（928,728 B・md5 `c0d8200339c7f377e53f7558c2424ee1`）
- `extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（568,833 B・md5 `73501cc16856b42aece0d6e88252a6b1`・homologué 版）
- `static.data.gouv.fr/…/annuaire-des-exploitations-hve-juin-2025.csv`（3,240,226 B・cp1252・`csv.DictReader` delim `;`・25,329 行）
- `opendata.agencebio.org/api/gouv/operateurs/?siret=38051245900021` → 0（陽性対照 `82226934600018` → 1）
- `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search` — brand `%VELUT%` 11 件（陽性対照 `%BOLLINGER%` 315 件）

**🏢 機関発行者**
- `https://www.passion-chardonnay.fr/` — 会員フィシュ `Benoît Velut / Montgueux`（7,7 ha・Ch 85% / PN 15%・28 000 本/年・100% 有機質施肥）＋ 当該ドメインへの外部リンク

**⚠️ 沈黙・不到達**
- `champagne.fr` の VDC 認証ページ（旧 URL）は **HTTP 404 / 140,942 B**。🔴 **`CDX-139` の再現：機関の 404 が本ドシエで取得したどの正常頁より大きい。**→ **VDC の公開登録簿は特定できなかった。**
- 造り手は **Facebook / Instagram / YouTube** へリンクするが、本書は一次発信の検証可能性が担保できないため採らない。
- 🔴 **7.5 ha という数値が流通側に見られるが採らない**（🏢 の 7,7 ha と不一致・出典が小売）。
- 🔴 **本キュヴェの発売は 9 年熟成後であり、`📄` 層に `Témoignage 2015` の記述は存在しない。**2015–2016 年の捕捉（61 URL）は**このキュヴェについては何も述べない。**アーカイブが「ヴィンテージを挟む」ことは、そのヴィンテージのキュヴェ記述が回収できることを意味しない（`D-2026-08-08-18` の系）。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE ＋ ✅ mentions légales ＋ 📄（3 層一致） | **100%** |
| Overview | ✅ ＋ 🏢（面積・比率・生産本数） | **90%** |
| History | ✅（3 世代・1976 年）＋ 🏛（生年・役職で整合）＋ 📄 | **85%** |
| Location | 🏛 CDC 本文（II b / IV / X）＋ 🏛 INSEE ＋ ✅ | **100%** |
| Farming | ✅ 詳述 ＋ 🏢 ＋ 🏛 HVE（期日確定）／⚠️ VDC は主体・期日不明 | **85%** |
| Winemaking | ✅ 当該キュヴェの技術値 4 点が一次確認／⚠️ MLF・容器・デゴルジュマン非公表 | **80%** |
| Style | ✅ 村レベルは一次／⚠️ キュヴェ固有の香味語は造り手に無い | **70%** |
| Important Cuvées | ✅ 全 9 キュヴェの仕様 ＋ ✅ 直販価格 ＋ 🏛 COLA 5 件 | **95%** |
| Canonical Conflict | 🔍 3 レコード × 全技術フィールドを一次記述に照合 | **100%** |
| **総合** | | **🔴 88%** |

reached_70: YES

**帯**: **High**。✅ 一次層が厚く（サイト 6 頁 ＋ e-boutique）、🏛 が独立に 5 系統（SIRENE / INSEE geo / INAO CDC / HVE / Agence Bio / TTB COLA）、🏢 が 1 系統、📄 が 398 URL。**ドメインの真正性は経路 ①（機関の外部リンク）と経路 ③（登記住所・TVA 一致）が独立に閉じている。**
**天井の理由**: 造り手が圧搾・MLF・熟成容器・デゴルジュマン・生産本数を非公表とし、`Témoignage` 固有のテイスティング記述を持たないため、`Winemaking` と `Style` が構造的に上限に当たる。

---

## Open Questions

1. ❓ **`Témoignage 2015` のマロラクティック発酵の有無、熟成容器、デゴルジュマン時期、生産本数。**✅ 非公表。他キュヴェ（`L'Oubliée` の樽）から移してはならない。
2. ❓ **canonical `velut-temoignage-2008` の `3 g/L` と `10+ years sur lie` の出所。**📄 2008 年ページにも ✅ 現行サイトにも無い。**`3 g/L` は現行 `Noir de Craie` の公表値と一致する。**🔒 記録のみ。
3. ❓ **TTB COLA `26054001000116`（2026-03-06・brand `JEAN VELUT`・sparkling・Chardonnay・fanciful 空欄）は `Témoignage 2015` か。**登録簿は述べていない。ラベル画像は `CDX-86` を踏むため未取得。
4. ❓ **VDC（Viticulture Durable en Champagne）認証の主体・付与日・有効期間。**公開登録簿を特定できず（Comité Champagne の当該 URL は 404）。
5. ❓ **canonical のカタカナ表記「ジャン・ヴェル」／「ジャン・ヴリュ」のどちらを採るか。**一次音源未取得。
6. ❓ **OBP メニューの `Temoignage`（アクセント無し）はどこから来たか。**造り手は FR / EN とも `Témoignage`（3/3）。アクセント無しは Shopify スラッグ・2017 年旧 URL・TTB 登録簿という**機械層**に存在する。**機構は在るが、経路は確定していない。**
7. ❓ **HVE 登録簿が本経営体の主活動を `Grandes cultures` と記載する理由。**同ファイル内の他のモンゲ登録者は全て `Viticulture`、🏛 SIRENE の NAF は `01.21Z`。登録簿に SIRET 列が無く、突合は住所のみ。
8. ❓ **一族の「16 世紀から」の主張の一次史料。**✅ 自称のみ。
