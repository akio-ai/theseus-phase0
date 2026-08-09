# Antoine Bouvet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素、`json.load` で読んだ）に `bouvet` を含むレコードは実測 2 件。**両方とも `producer: "Antoine Bouvet"`。**⚠️ intake evidence が刷る「canonical キュヴェ 2 件」は偶然この件数と一致するが、本書は自分で数えた。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **「384」は誤りであり（`CDX-69`）、本書は引用しない。**
> 🔍 **`source_section` を持つ canonical レコードは実測 0 / 928（`CDX-149` を再確認）。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE-RNE・`recherche-entreprises`・INSEE avis de situation・BAN `api-adresse.data.gouv.fr`・`geo.api.gouv.fr`・INAO cahier des charges・EUR-Lex・Agence Bio opendata・HVE annuaire・TTB COLA） ／ `🏢` **機関発行者** ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:c76424ab9a` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` | `'Les Monts de la Vallée,' Extra Brut` | 2022 | $280 | `unresolved` 0.0（producer `exact`／cuvée `unresolved`） |
> | `obp-beverage-2026-08:8ecdbfa8f3` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` | `'Bisseuil,' Extra Brut` | 2021 | $360 | `unresolved` 0.0（producer `exact`／cuvée **`alias`**／vintage `unresolved`） |
>
> ---
>
> 🔴🔴 **【本ドシエの中心】この 2 行は、いずれも「canonical に無いから外れた」のではない。2 本とも canonical に実在し、TTB の公式ラベル登録にも実在する。外れた理由は 3 つとも matcher 側にある。**
>
> **① `Les Monts de la Vallée` は canonical にある —— ただし `id` の中に。**
> **② `Bisseuil` は canonical にある —— ただし `vintage` が `NV` として保持されている。**
> **③ そして canonical は、法令に存在しない dosage 語（`Extra Brut Nature`）を 2 レコードとも刷っている。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14`／`-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> ✅ **ドメイン導出は成功した。ただし許された経路②のみ**（`CDX-134`：機関フィシュ本文のメールアドレス・ドメイン）。
> 🏛 **Agence Bio 事業者フィシュ（`opendata.agencebio.org`・`numeroBio 19299`）本文の `email` 欄が `contact@champagne-bouvet.fr`。**→ ドメイン `champagne-bouvet.fr`。
> 🔴 **名前順列は一切使っていない**（`D-2026-08-08-14`・通算 0/33）。
>
> | 項目 | 実測 |
> |---|---|
> | 🏛 **RDAP `rdap.nic.fr/domain/champagne-bouvet.fr`** | **`status: active`**／**registration `2020-03-05T15:02:14Z`**／expiration `2027-03-05`／last changed `2026-04-30`。**registrar は IANA ID `1630`（LWS）。registrant は非公開（自然人）で INSEE siège 住所との突合はできなかった** |
> | 🔴 **ライブ実測 `https://champagne-bouvet.fr/`** | 🔴 **HTTP 200 / 17,455 B / md5 `2b2e21c1d7778b0aec3669596f005ca9`。`<title>` は `Bravo ! Votre domaine champagne-bouvet.fr a bien été créé avec LWS !` —— レジストラのパーキングページである。本文 2,521 字はすべて LWS のホスティング広告。ワインの語は一語も無い。** |
> | 🔴 **`www.` 版** | **同一バイト（md5 一致）。** |
> | 🔴 **`/fr` `/en`**（`CDX-155` により root 単独では probe しない） | **両方 404 / 1,532 B**（LWS の 404 テンプレ） |
> | 🔴 **CDX `matchType=domain`** | 🔴 **ユニーク URL 実測 11 本。**うち apex は **3 本のみ**（`/` 2020-05-14 200・`/favicon.ico` 2020-05-18・`/robots.txt` 2020-05-14）。**残り 8 本はすべて webmail サブドメイン**（`imap.` `mail.` `pop.` `smtp.` の `/` 302 と `/roundcube/` 200・2024 年） |
> | 🔴 **CDX `matchType=prefix`（`champagne-bouvet.fr/*`）** | 🔴 **0 行。**⚠️ **`CDX-176` がそのまま再現した。`domain` が 11 行返す同じドメインで `prefix` が 0 を返す。`prefix` の 0 を「アーカイブされていない」と読んだら誤る。** |
> | ✅ **CDX 陽性対照（同一エンドポイント・同一パラメータ `matchType=domain`）** | **生存。**`champagne-bollinger.com` → 行が返る（1999–2001 の捕捉を含む） |
> | 📄 **2020-05-14 捕捉の中身**（`id_` 生バイトで取得） | 🔴 **16,511 B・md5 `6dd9ef55e75f598c5fa2712d4660a822`・`<title>` は現在とほぼ同一の LWS パーキング文。本文 2,268 字。**🔴 **すなわちこのドメインは、2020 年 3 月の取得から 2026 年 8 月の現在まで、一度も造り手のサイトを載せたことがない。** |
> | 🔴 **造り手の声が回収可能な URL 数** | 🔴 **0** |
> | 🔴 **OBP のヴィンテージ（2021 / 2022）を挟む捕捉** | 🔴 **無し**（捕捉は 2020-05 の 3 本と 2024 年の webmail のみ） |
>
> 🔴🔴 **したがって本書に `✅`（造り手の署名層）は一行も無い。**
> 🔴 **`CDX-106` / `-143` の最も純粋な形がここにある —— HTTP 200・正しい Content-Type・正しいドメイン・しかも公的登記から導出した「本物の」ドメインでありながら、本文は一行もワインを語らない。**「機関フィシュのメールドメイン」経路は**実在するドメインを返したが、声は返さなかった。**
>
> ---
>
> 🔴 **【`CDX-45`】辞退した URL と、そのコスト（`D-2026-08-08-17` により Akio 判断待ち・自発着手しない）**
>
> 🏛 **Agence Bio フィシュが挙げるこの造り手の `siteWebs` は 1 本だけであり、それは `https://www.instagram.com/champagne_antoinebouvet/` である**（`typeSiteWeb: Instagram`・`active: true`）。
> 🔴 **`https://www.instagram.com/robots.txt` 本文を読んだ。冒頭に `Notice: Collection of data on Instagram through automated means is prohibited unless you have express written permission from Instagram` とあり、`User-agent: ClaudeBot` に対して `Disallow: /` が明示されている。**
> 🔴 **したがって本 run はこの URL を取得していない。辞退を記録する。**
> 🔴🔴 **コストは全損である。**この造り手が公的登記に申告した**唯一の自己発信チャネルがこれ 1 本**であり、ドメインはパーキングページ、Archive にも声は無い。**Ulysse Collin / Léclapart（`CDX-45` の先例）と同型：辞退した層が唯一の声だった。**
> 🔴 **失われた具体的情報は特定できる —— §Open Questions 1（dosage が `Extra Brut` か `Brut Nature` か）と §Open Questions 2（`Bisseuil` が `Premier Cru` を名乗っているか）は、造り手自身の投稿があれば解けた可能性が高い。**
>
> ---
>
> 🔴🔴 **【`CDX-183` に直接答える】`Bisseuil` は消えた commune だが、`premier cru` は消えていない。🏛 CDC 本文を自分で読んだ。**
>
> ⚠️ **`rule 11b`（`CDX-186`）に従い、「Champagne の CDC は commune を列挙しない」という旧ブリーフの主張（`CDX-165`）は破棄し、`II b)` を自分で読んだ。読める。列挙されている。**
>
> 🏛 **出典**: `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « CHAMPAGNE »`、**homologué par l'arrêté du 30 novembre 2022**（JORF 2022-12-10・BO du MASA 2022-12-15）。**PDF 954,359 B / 26 頁 / md5 `9d1de818f35d26df8681556b62844d16`、`pdftotext -layout` で 74,197 字抽出。**
> 🏛 **対照版**: 同 AOC の **PNO 版**（Comité national 2022-02-09/10 の avis に続く procédure nationale d'opposition・928,728 B / 25 頁 / md5 `c0d8200339c7f377e53f7558c2424ee1`・81,701 字）。**II b) / II c) の本文は 2 版で一致した。**
>
> **抽出の生存証明（`CDX-132` 対策・両版で実施）**: 文書内対照語 `Champagne` 28 / `cahier des charges` 10 / `Bisseuil` 1 / `Mareuil` 1 / `Ay` 3 / `Arbane` 1。**`Aÿ` は 0 件、`Arbanne` も 0 件** —— これは抽出の死ではなく、**法令の綴りがそうである**（`CDX-153` が予告したとおり）。**`\s*-\s*` 正規化の前後でカウント不変、`CHAMPAGNE - ` のような空白注入は 0 件。抽出は生きている。**
>
> 🏛 **II b)（grand cru を名乗れる 17 コミューン・法令の綴りのまま）**
> > `En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions " grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, **Ay**, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.`
>
> 🏛 **II c)（premier cru のみを名乗れるコミューン・抜粋）**
> > `... le nom de l'appellation peut être complété par la mention " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes : Avenay-Val-d'Or, Bergères-lès-Vertus, Bezannes, Billy-le-Grand, **Bisseuil**, Chamery, Champillon, ... Ludes, **Mareuil-sur-Ay**, Les Mesneux, ...`
>
> 🔴🔴 **これで `CDX-183` の問いは決着する。**
> **①** 🏛 **`Bisseuil` は II c) に在る = `premier cru` を名乗れるが `grand cru` は名乗れない。**canonical の `subregion: "Bisseuil — Premier Cru"` は**正しい。**
> **②** 🏛 **`Mareuil-sur-Ay` も II c)。`Ay` は II b)。**すなわち **2016 年の合併で生まれた 1 つの現行コミューン `Aÿ-Champagne`（INSEE `51030`）の中に、grand cru（Ay）と premier cru 2 つ（Bisseuil・Mareuil-sur-Ay）が同居している。**
> **③** 🔴🔴 **CDC は合併後も旧 3 コミューンを別々の名前で列挙し続けている。合併は cru の格を一切変えていない。**
> **④** 🔴🔴 **そして条文が結びつけているのは「収穫地」である** —— `pour les vins issus de raisins **récoltés sur le territoire** des communes suivantes`。**登記上の siège がどこかは条文が一言も述べていない。**（`CDX-152` が誤って逆向きに書いた点。本書は条文の側に従う。）
> ⚠️ **したがって `Bisseuil` というラベル表示は、法令の枠内では「収穫地コミューンの表示」として機能しうる。ただし「ラベルにそう書いてある」ことを本書は独立に確認していない。**→ `❓` Open Questions 2
>
> 🔍 **`geo.api.gouv.fr` の実測（`CDX-183` の「ゼロは不在ではない」を再現し、かつ陽性対照を通した）**
>
> | 照会（**同一エンドポイント `/communes`**） | 実測 |
> |---|---|
> | `?nom=Bisseuil` | 🔴 **`[]`** |
> | `/communes/51064`（Bisseuil） | 🔴 **`Not Found`** |
> | `/communes/51347`（Mareuil-sur-Aÿ） | 🔴 **`Not Found`** |
> | ✅ **陽性対照（同一エンドポイント）** `?nom=Aÿ-Champagne` | ✅ **1 件。生存。** |
> | 🔴 **`/communes/51030`** | 🔴 **`{"nom":"Aÿ-Champagne","code":"51030","codesPostaux":["51150","51160"],`**🔴 **`"anciensCodes":["51064","51347"]`**`,"population":5103}` |
>
> 🔴🔴 **`anciensCodes` フィールドが、この API 自身の中に答えを持っている。`[]` を返すのと同じ API が、`51064`（Bisseuil）と `51347`（Mareuil-sur-Aÿ）を `51030` の旧コードとして明示している。「`Bisseuil` で 0 件」→「Bisseuil は存在しない」は誤りであり、正しい読みは「`Bisseuil` は `51030` の旧コード `51064` である」。**
> ✅ **1 つの現行コミューンが 2 つの郵便番号（`51150` / `51160`）を持つことも、この 1 レスポンスが確定している。**
>
> ---
>
> 🔴🔴 **【`CDX-207` の現場】3 つの公的レジスターが、同じ 1 つの住所に 3 通りの郵便番号・コミューンコードを刷っている**
>
> | 出典（すべて 🏛） | 住所 | 郵便番号 | コミューンコード |
> |---|---|---|---|
> | **INSEE avis de situation**（PDF 158,907 B・`À la date du 09/08/2026`） | `20 RUE D'AY` | 🔴 **`51150`** | （記載なし）`AY-CHAMPAGNE` |
> | **`recherche-entreprises`**（SIRET `81106926900017`） | `20 RUE D'AY` | 🔴 **`51150`** | `51030` |
> | **Agence Bio**（`numeroBio 19299`・`Siège social`） | `20 RUE D'AY` | 🔴 **`51160`** | `51030` |
> | **Agence Bio**（同・`Lieux d'activité`） | `20 Rue d'Ay` / **`Mareuil sur Ay`** | 🔴 **`51160`** | 🔴🔴 **`51256`** |
> | ✅ **BAN `api-adresse.data.gouv.fr`（住所の権威データベース・score 0.958）** | **`20 Rue d'Ay 51160 Aÿ-Champagne`** | ✅ **`51160`** | ✅ **citycode `51030` / oldcitycode `51347` = `Mareuil-sur-Ay`** |
>
> 🔴🔴 **`51256` は「死んだコード」ではない。`geo.api.gouv.fr/communes/51256` は `{"nom":"Fontaine-sur-Ay","code":"51256",...,"population":316}` を返す —— 実在する別のコミューンである。**
> 🔴🔴 **すなわち Agence Bio は、消滅した `Mareuil-sur-Aÿ`（正しくは `51347`）を、**隣接する生きた別コミューンの INSEE コードに割り当てている。**`codeCommune` で join するパイプラインは、この造り手を隣村に置く。しかも 0 件でも例外でもなく、正常に見える 1 件が返る。**
> ✅ **BAN の `oldcitycode 51347` により、本書は siège の物理的位置を確定できた —— 旧 `Mareuil-sur-Aÿ`（premier cru・II c）である。**⚠️ **INSEE の `51150` は `Aÿ-Champagne` が持つ 2 つの郵便番号のうち誤った側であり、BAN と Agence Bio が一致して `51160` を返す。**
>
> ---
>
> 🔴 **【使えた層】🏛 TTB COLA は生きていた。ブロックされていない。**（`CDX-164` → `-182` → `-188` の系譜を、本 run が完成させた —— `CDX-208`）
>
> 🔴🔴 **レシピに欠けていた最後の一片は、クエリ文字列 `?action=search` だった。**
> **`POST https://ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（`action` 無し）は HTTP 200 / 39,048 B / `<title>` 正常 / `Your support ID is:` **0** / `Please enter at least one search criterion.` **0** / `errorbox` **0** を返す。それでも検索は走っていない。返るのは入力値をエコーバックした空フォームである。**
> ✅ **フォーム本体の `<form ... action="/colasonline/publicSearchColasBasicProcess.do?action=search">` を読んで初めて分かった。**
> ✅ **フォーム本文が制限値を明記している**: `you must enter dates in the "from" and "to" fields, and the date range must not exceed **15 years**`。🔴 **ブリーフが両論併記した「15 年 vs 15 か月」は、本文の側では 15 年である。本 run は `01/01/2015`–`08/09/2026` の窓を使い、正常に走った。**
>
> | 照会（`?action=search`・`productOrFancifulName` ＋ `productNameSearchType=E`・窓 2015-01-01→2026-08-09） | `Total Matching Records:` |
> |---|---|
> | ✅ **陽性対照 `BOLLINGER`** | ✅ **255。生存。** |
> | 🔴 **`ANTOINE BOUVET`** | 🔴 **28** |
> | ⚠️ **`BOUVET`**（別ブランド） | **25** |
> | **`BISSEUIL`** | **4** |
> | **`MONTS DE LA VALLEE`** | 🔴 **`No results were found that match the search criteria specified.`**（真のゼロの文字列。`Total Matching Records:` は出ない） |
>
> ⚠️🔴 **`BOUVET`（25 件）は `ANTOINE BOUVET`（28 件）の上位集合ではない。別ブランドである。**`BOUVET` 側の fanciful name は `SIGNATURE` `EXCELLENCE` `TRESOR` `CACHE CACHE` `THE DON CESAR` `VAU DE VEY` `LES REBOURGERES` であり、permit も `NY-I-1915` / `NY-I-15547`。**`ANTOINE BOUVET` 側は permit `NY-I-21212`（Wine Source Group LLC）と `CA-I-21648` / `FL-I-21456`。`CDX-87`（曖昧な生産者一致に `exact` が刻印される）が起こりうる形がここに実在する。`Bouvet` 単独を alias にしてはならない。** → §Canonical Conflict `C-4`
>
> ---
>
> 🔴🔴 **【決定的】🏛 TTB COLA が、メニューの 2 つのキュヴェ名を両方とも実在するものとして確定した**
>
> | TTB ID | Serial | Brand Name | **Fanciful Name** | 承認日 | Class/Type |
> |---|---|---|---|---|---|
> | `20125001000570` | `20BOU2` | **ANTOINE BOUVET** | 🔴 **`LES MONTS DE LA VALLEE`** | 2020-05-18 | SPARKLING WINE/CHAMPAGNE |
> | `24241001000031` | `24ABMR` | **ANTOINE BOUVET** | 🔴 **`LES MONTS DE LA VALÉE`**（法令外の綴り・原文ママ） | **2024-09-05** | SPARKLING WINE/CHAMPAGNE |
> | `22123001000074` | `22ABBI` | **ANTOINE BOUVET** | 🔴 **`BISSEUIL`** | 2022-05-05 | SPARKLING WINE/CHAMPAGNE |
> | `25266001000082` | `25ABBI` | **ANTOINE BOUVET** | 🔴 **`BISSEUIL`** | **2025-11-14** | SPARKLING WINE/CHAMPAGNE |
> | `23103001000040` | `23BVSG` | ANTOINE BOUVET | `SAIGNEE DE BISSEUIL` | 2023-04-17 | SPARKLING WINE/CHAMPAGNE |
> | `22123001000072` | `22ABCO` | ANTOINE BOUVET | `LES COUTURES` | 2022-05-17 | SPARKLING WINE/CHAMPAGNE |
> | `22301001000077` | `221258` | ANTOINE BOUVET | `LES COUTURES` | 2022-10-31 | SPARKLING WINE/CHAMPAGNE |
>
> 🔴 **`LES MONTS DE LA VALLEE` と `BISSEUIL` は、いずれも `Antoine Bouvet` ブランドの正式な fanciful name として TTB に登録されている。メニューの印字はどちらも造り手の実在キュヴェである。**
> ✅ **`24ABMR`（2024-09-05 承認）はメニューの 2022 年産と、`25ABBI`（2025-11-14 承認）はメニューの 2021 年産と、時系列上整合する。**⚠️ **COLA は millésime を独立フィールドに持たないため、これは整合であって同定ではない。** → `❓` Open Questions 3
>
> 🏛 **`25ABBI` の printable form（`viewColaDetails.do?action=publicFormDisplay`・16,821 B）本文から:**
> - **10. GRAPE VARIETAL(S)**: 🔴 **`50% CHARDONNAY / 50% PINOT NOIR`**
> - **11. WINE APPELLATION (If on label)**: 🔴 **`CHAMPAGNE`**
> - **6. BRAND NAME**: `ANTOINE BOUVET` ／ **7. FANCIFUL NAME**: `BISSEUIL`
> - **8. 申請者**: `Wine Source Group LLC`, 104 W 40TH ST STE 412, New York NY 10018（permit `NY-I-21212`）
> - **15.（外国語表示の訳を書く欄）**: 🔴 **空欄**
> - **16. 申請日** 2025-09-23 ／ **Status** `APPROVED`
>
> ✅ **`50% Chardonnay / 50% Pinot Noir` は canonical の `grapes`（`Pinot Noir 50%` / `Chardonnay 50%`）と一致する。**🔴 **`CDX-179` / `CDX-185` が求める「フィールド単位の検証」を、このキュヴェの品種構成については通過した。**
> ⚠️ **`WINE APPELLATION` 欄が `CHAMPAGNE` であることは、「ラベルに `Premier Cru` が刷られていない」ことの証明ではない。**`premier cru` は CDC II c) 上 **appellation 名そのものではなく `mention complémentaire`** であり、この欄が拾う対象かどうかを本書は決められない。**推測しない。** → `❓` Open Questions 2
>
> 🔴🔴 **そして本 run が測った新しい罠（`CDX-208` の後半）: この COLA には label image が 1 枚も添付されていない。**
> **`viewColaDetails.do`（詳細）にも `publicFormDisplay`（印刷用フォーム）にも、`image` を含む `<a>` / `<img>` は 1 本も無い（ページ内の `images/*.gif` はすべて TTB のサイト装飾）。`publicViewImage.do?ttbid=...&imageNumber=1` は 1,233 B の HTML を返し、`viewColaImage.do` は 302。**
> 🔴 **すなわち `rule 8`（COLA のラベル画像は session-scoped・1 セッション 1 枚・checksum せよ）は、そもそも画像が存在するという前提の上に立っている。承認済み COLA が画像ゼロで存在しうる。**
> 🔴🔴 **これが本 run で失われた最大の情報である。ラベル画像があれば §Open Questions 1（dosage）と 2（`Premier Cru` 表示）と 3（millésime）が 1 枚で解けた。**
>
> ---
>
> 🔴🔴 **【dosage を「黙って揃えない」】🏛 EU 法の閉じたリストを読んだ**
>
> 🏛 **`COMMISSION DELEGATED REGULATION (EU) 2019/33`, `ANNEX III PART A — List of terms referred to in Article 47(1), to be used for sparkling wine, ... quality sparkling wine ...`（EUR-Lex CELEX `32019R0033`・本文 138,879 字を抽出して読んだ）**
>
> | 🏛 用語（Annex III Part A・原文） | 🏛 使用条件（原文） |
> |---|---|
> | **`brut nature, naturherb, bruto natural, pas dosé, dosage zéro, ...`** | `If its sugar content is **less than 3 grams per litre**; these terms may be used only for products to which **no sugar has been added after the secondary fermentation**.` |
> | **`extra brut, extra herb, ...`** | `If its sugar content is **between 0 and 6 grams per litre**.` |
> | `brut, herb, ...` | `If its sugar content is less than 12 grams per litre.` |
>
> 🔴🔴 **`Article 47(1)` の参照するこのリストは閉じている。`Extra Brut Nature` という語は Annex III Part A に存在しない。**
> 🔴 **メニューが刷る `Extra Brut` はリストに在る。canonical が `classification` に刷る `Extra Brut Nature` はリストに無い。**
> ⚠️🔴 **ただし本書は「canonical が事実を誤っている」とは言わない。**canonical の `dosage` 欄は `Brut Nature — 0 g/L` であり、**0 g/L は `extra brut`（0–6 g/L）の条件も同時に満たす。**すなわち**数値としては両立するが、ラベル表示としては択一である。**
> 🔴 **どちらがボトルに刷られているかは、本調査では決まらない。**ラベル画像は COLA に無く、造り手のサイトは存在せず、唯一の自己発信（Instagram）は `CDX-45` で辞退した。
> 🔴🔴 **`D-2026-08-08-15` / `CDX-152` の規律に従い、本書は 2 つを黙って揃えない。矛盾をそのまま記録する。** → §Canonical Conflict `C-2` ／ `❓` Open Questions 1
>
> ---
>
> 🔴🔴 **【`CDX-206`：今度はメニューが誤りの側】section heading `BLANC DE NOIRS` が `Bisseuil` に対して成立しない**
>
> 🔍 **OBP の両行の `source_section` は `FRANCE | SPARKLING > CHAMPAGNE | BLANC DE NOIRS`。**
> 🔴 **しかし `Bisseuil` は 🏛 COLA が `50% CHARDONNAY / 50% PINOT NOIR` と申告し、canonical も独立に `color: "Blanc"` ＋ `grapes: [Pinot Noir 50%, Chardonnay 50%]` と持っている。シャルドネが半分入るワインは blanc de noirs ではない。**
> ✅ **`Les Monts de la Vallée` の側は矛盾しない**（canonical `color: "Blanc de Noirs"` ／ `Pinot Noir 100%`）。
> 🔍 **同じ section の他 20 行は blanc de noirs と整合的であり、この section は `Bérêche & Fils` の `'Rilly La Montagne,' Premier Cru Extra Brut` や `Egly-Ouriet` の `'Les Vignes de Vrigny,' Premier Cru Extra Brut` のように `Premier Cru` を刷る能力を持っている。**
> 🔴🔴 **すなわち `'Bisseuil,' Extra Brut` に `Premier Cru` が刷られていないのは、メニューの書式上の制約ではない。**⚠️ **それでも「造り手が名乗っていない」ことの証明ではない。** → `❓` Open Questions 2
> 🔴 **`CDX-151`（メニューが誤りの側）の 2 例目。4 バッチ続いた「canonical を疑え」の対称形である。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | **`Antoine Bouvet`** |
| **Canonical Name（本書の推奨）** | **`Antoine Bouvet`** ⚠️ **ただし §Canonical Conflict `C-4` を読むまで alias を設定してはならない** |
| 🏛 **法人形態** | **Entrepreneur individuel（個人事業主）**・`nature_juridique 1000` |
| 🏛 **Nom / Prénoms（INSEE avis 本文）** | **`BOUVET` / `ANTOINE JEAN FRANCOIS GATIEN`** |
| 🏛 **SIREN** | **`811 069 269`** |
| 🏛 **SIRET（siège・唯一）** | **`811 069 269 00017`**（`nombre_etablissements: 1`） |
| 🏛 **NAF / APE** | **`01.21Z` Culture de la vigne**（ブドウ栽培） |
| 🏛 **登記上の活動開始** | 🔴 **`2014-11-01`**（`Entreprise active depuis le 01/11/2014`） |
| 🏛 **状態** | **`A`（活動中）／`date_fermeture` `null`**（`CDX-141` に従い établissement レコードの `date_fermeture` も個別に読んだ → `null`） |
| 🏛 **経営者（`dirigeants`）** | **`BOUVET` / `ANTOINE JEAN FRANCOIS GATIEN`・生 `1992-10`・`personne physique`** |
| 🏛 **Enseigne / nom commercial** | 🔴 **無し**（`liste_enseignes: null` / `nom_commercial: null`） |
| 🏛 **有機事業者番号** | ✅ **`numeroBio 19299`**（`liste_id_bio: [19299]`） |
| ✅ **公式サイト** | 🔴 **実質的に不在。**`champagne-bouvet.fr` は 🏛 Agence Bio のメール欄から導出でき RDAP でも active だが、**2020 年の登録以来ずっと LWS のパーキングページ**。 |
| 🔴 **自己発信チャネル** | 🏛 Agence Bio 申告は **Instagram 1 本のみ**。**`CDX-45` により辞退（未取得）。** |
| 🔍 **canonical id** | **`bouvet-bisseuil-2021`** ／ **`bouvet-monts-de-la-vallee-2022`**（実測 2 件） |
| 🏛 **米国輸入者（COLA の permit 保有者）** | `Wine Source Group LLC`（NY・permit `NY-I-21212`）ほか `CA-I-21648` / `FL-I-21456`。⚠️ **輸入者の販促文は本書では事実として用いない。** |

⚠️🔴 **`Aÿ-Champagne` には `BOUVET` 姓の栽培法人（NAF `01.21Z`）が実測 6 軒ある。**
🏛 `GUY BOUVET`（`342082682`・1987）／`JEAN BOUVET`（`431154491`・1981）／`ANDRE BOUVET`（`428990097`・1988）／**`ANTOINE BOUVET`（`811069269`・2014）**／`FRANCINE BOUVET (POUL)`（`411344195`・1989）／`SYLVIE BOUVET (CAMATTE)`（`794505172`・2012）。
🔴 **`recherche-entreprises` を `departement=51` + `activite_principale=01.21Z` + `q=BOUVET` で引いた実測 9 件のうち 6 件がこの 1 コミューンに集中している。**⚠️ **本書はこの 6 軒の間の血縁・承継を一切主張しない。登記に記載が無い。** → §Staff Notes ⚠️ ②

---

## Overview

🔴 **本ドシエが一次資料で確定できたのは、次の 5 系統である。**

**①** 🏛 **`ANTOINE BOUVET` は 2014-11-01 に登記された個人事業主（NAF `01.21Z`・SIREN `811069269`）であり、2026-08 現在も活動中。経営者は 1992 年 10 月生まれの本人ただ 1 人。** → §Identity
**②** 🏛 **siège は `20 rue d'Aÿ`。BAN が `oldcitycode 51347` を返すことにより、これは 2016 年に `Aÿ-Champagne` に吸収された旧 `Mareuil-sur-Aÿ` の区域である。** → §Location
**③** 🏛 **CDC `II c)` により `Bisseuil` も `Mareuil-sur-Ay` も premier cru コミューンであり、`Ay` のみが `II b)` の grand cru。合併は cru の格を変えていない。条文は「収穫地」に格を結びつけている。** → 冒頭
**④** 🏛 **Ecocert（`FR-BIO-01`）による有機認証を 2020-11-11 から保持し、2026 年管理年度で `Raisin de cuve` に `AB` の状態がある。**🔴 **これは canonical の記述と真っ向から矛盾する。** → §Farming ／ §Canonical Conflict `C-3`
**⑤** 🏛 **TTB COLA が `LES MONTS DE LA VALLEE` と `BISSEUIL` の両方を `ANTOINE BOUVET` ブランドの実在 fanciful name として登録しており、`BISSEUIL` は `50% Chardonnay / 50% Pinot Noir`。** → §Important Cuvées

🔴🔴 **`✅`（造り手自身の言葉）は本書に一行も無い。**
⚠️ **したがって、区画名・面積・樹齢・植樹年・畑の所有関係・栽培哲学・醸造の実践・デゴルジュマン日・アッサンブラージュの構成については、本書は何も主張しない。**
🔴 **canonical はこれらをすべて具体的に書いているが、本 run はその出所を一つも確認できなかった。** → §Canonical Conflict `C-1`〜`C-3` ／ §Staff Notes

---

## History

🔴 **本書の「歴史」は、すべて 🏛 登記・登録の日付である。造り手が語った沿革は一行も取得していない。**

| 🏛 日付 | 出来事（**公的記録が述べたことのみ**） |
|---|---|
| **1992-10** | 🏛 `BOUVET ANTOINE JEAN FRANCOIS GATIEN` 生年月（`recherche-entreprises` の `dirigeants`） |
| **2014-11-01** | 🔴 **`ANTOINE BOUVET`（SIREN `811069269`・entrepreneur individuel・NAF `01.21Z`）の企業・établissement とも活動開始。**（INSEE avis: `Entreprise active depuis le 01/11/2014`） |
| **2016-01-01** | 🏛 `Aÿ` `Bisseuil` `Mareuil-sur-Aÿ` が合併し `Aÿ-Champagne`（INSEE `51030`）成立。**`geo.api.gouv.fr` の `anciensCodes: ["51064","51347"]` が旧コードを保持している。** |
| **2020-03-05** | 🏛 ドメイン `champagne-bouvet.fr` 登録（RDAP `registration`）。**しかしサイトは一度も公開されていない。** |
| **2020-05-14/18** | 📄 Internet Archive の唯一の apex 捕捉 3 本。**中身は当時から LWS のパーキングページ。** |
| **2020-05-18** | 🏛 **TTB COLA `20125001000570`（`LES MONTS DE LA VALLEE`）承認 —— 本 run が確認した最古の米国ラベル承認。** |
| **2020-11-11** | 🔴 **Agence Bio `datePremierEngagement` ＝ Ecocert 有機認証の最初の engagement。** |
| **2022-05-05 / 2022-05-17** | 🏛 COLA `BISSEUIL`（`22ABBI`）／`LES COUTURES`（`22ABCO`）承認 |
| **2023-04-17** | 🏛 COLA `SAIGNEE DE BISSEUIL`（`23BVSG`）承認 |
| **2024-09-05** | 🏛 COLA `LES MONTS DE LA VALÉE`（`24ABMR`）承認 |
| **2025-11-14** | 🔴 **COLA `BISSEUIL`（`25ABBI`）承認。品種欄 `50% CHARDONNAY / 50% PINOT NOIR`。申請日 2025-09-23。** |
| **2026 管理年度** | 🏛 Agence Bio `etatProductions`: `Raisin de cuve` に `AB` / `C1` / `C2` が併存（`anneeReferenceControle: 2026`） |
| **2026-08-09 現在** | 🏛 `etat_administratif: A`・`date_fermeture: null`（`date_mise_a_jour` `2026-08-08T10:35:46`・`date_mise_a_jour_rne` `2024-07-06T10:29:24`） |

🔴🔴 **canonical は「2011 年に祖父からドメーヌを継承」と 2 レコードとも書く。本 run はこれを裏づける一次資料を一つも取得していない。**
⚠️ **登記が述べるのは「2014-11-01 に個人事業として活動を開始した」ことのみである。**⚠️ **2011 年時点で本人は 18 歳であり、また `Aÿ-Champagne` には他に 5 軒の `BOUVET` 名義の栽培法人がある（うち `GUY BOUVET` 1987・`ANDRE BOUVET` 1988・`JEAN BOUVET` 1981 が先行世代の年代）。**🔴 **しかし登記に親族関係・承継の記載は一行も無く、本書は「祖父」を主張も否定もしない。** → `❓` Open Questions 4 ／ §Staff Notes ⚠️ ②

---

## Location

| | |
|---|---|
| **Country** | France 🏛 |
| **Region** | Champagne — Grande Vallée de la Marne 🏛 |
| 🏛 **現行コミューン** | **`Aÿ-Champagne`（INSEE `51030`・人口 5,103・郵便番号 `51150` と `51160` の 2 つ）** |
| 🏛 **旧コミューン（BAN `oldcitycode`）** | 🔴 **`51347` = `Mareuil-sur-Aÿ`** |
| ✅ **住所（BAN 正規形・score 0.958）** | **`20 Rue d'Ay, 51160 Aÿ-Champagne`** |
| ⚠️ **INSEE / `recherche-entreprises` の刷る郵便番号** | 🔴 **`51150`**（BAN・Agence Bio と不一致。`Aÿ-Champagne` が持つ 2 つのうち誤った側） |
| 🏛 **座標（INSEE）** | `49.046711762, 4.0308808727` ／ 🏛 **Agence Bio siège** `49.046595, 4.03080299` |
| 🔴 **Agence Bio の `Lieux d'activité`** | `20 Rue d'Ay` / **`Mareuil sur Ay`** / `51160` / 🔴 **`codeCommune 51256` = `Fontaine-sur-Aÿ`（実在する別コミューン）** |

### 🏛 AOC `Champagne` の法的定義（本書が本文で確認した条項のみ）

| | |
|---|---|
| **初回認定** | 🏛 **`décret du 29 juin 1936`**（`reconnue initialement par le décret du 29 juin 1936`） |
| **法令の土台** | 🏛 **`loi du 6 mai 1919` art. 17** —— `La récolte des raisins, la vinification, l'élaboration des vins, incluant l'élevage et le conditionnement sont assurés sur les territoires délimités par l'article 17 de la loi du 6 mai 1919` |
| **色と種類** | 🏛 **`vins mousseux blancs ou rosés`**（III） |
| **millésime 表示** | 🏛 II a) —— `sous réserve du respect des conditions de production fixées pour les vins millésimés` |
| **`grand cru` を名乗れるコミューン（II b・17）** | 🏛 `Ambonnay, Avize, **Ay**, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay, Verzy` |
| **`premier cru` を名乗れるコミューン（II c・抜粋）** | 🏛 `Avenay-Val-d'Or, ..., **Bisseuil**, ..., **Mareuil-sur-Ay**, ..., Vrigny` |
| 🔴 **格の結びつけ先** | 🏛 **収穫地** —— `pour les vins issus de raisins **récoltés sur le territoire** des communes suivantes`。**登記 siège ではない。** |

🔴🔴 **この造り手の siège は旧 `Mareuil-sur-Aÿ`（premier cru）に在り、メニューが刷る `Bisseuil` も premier cru である。2 つは 2016 年以降、行政上は同一コミューン `Aÿ-Champagne` の中にある。**
⚠️ **`Aÿ`（grand cru）も同じコミューンに含まれる。したがって「アイ＝シャンパーニュの造り手」という言い方は、grand cru を含意しかねない。§Staff Notes ⚠️ ④ を参照。**

⚠️ **この造り手の所有区画・面積・樹齢は、本調査で一つも確定していない。**canonical は `Avenay Val d'Or` `Bisseuil` `Mareuil-sur-Aÿ` の 3 村・計 5 ha・平均樹齢 35 年、リュー・ディ `Les Pautes` `Les Rocheforts` `Faussard` `Beguine` を挙げるが、**本 run はいずれの出所も確認していない。** → §Canonical Conflict `C-1`

---

## Farming

🔴 **この節は 3 つの公的登録簿だけで構成されている。造り手の実践については何も主張しない。**
🔴 **`CDX-76` / `CDX-138` に従い、認証を「生産者レベルの真偽値」として扱わない。以下はすべて 機関 × 期間 × scope × 法人 の 4 軸で書いてある。**

### 🏛 ① Agence Bio 事業者レジストリ（`opendata.agencebio.org`）— 🔴 **陽性**

| 照会（**同一パラメータ `siret=`**） | 結果 |
|---|---|
| 🔴 **`siret=81106926900017`**（`ANTOINE BOUVET` siège・唯一の établissement） | 🔴 **`nbTotal: 1`** |
| ✅ **陽性対照（同一パラメータ `siret=`）** `siret=88323582200029` | ✅ **`nbTotal: 1`。生存。** |

🔴 **`CDX-137`（siège だけでなく登記が挙げる `nombre_etablissements` 分の SIRET を全部引け）に従ったが、この事業者は `nombre_etablissements: 1` であり、引くべき SIRET は 1 本しか存在しない。**

**🏛 フィシュ本文（`numeroBio 19299`・`dateMaj 2025-02-04`）**

| 項目 | 実測 |
|---|---|
| **raisonSociale** | `BOUVET ANTOINE JEAN FRANCOIS GATIEN` |
| **認証機関** | 🔴 **`Ecocert France` / `numeroControleEu: FR-BIO-01`** |
| **`etatCertification`** | 🔴 **`ENGAGEE`** |
| **`dateEngagement` / `datePremierEngagement`** | 🔴 **`2020-11-11`**（`dateNotification` `2020-11-26`） |
| **`dateSuspension` / `dateArret`** | **いずれも `null`** |
| **`activites` / `annuaireActivites`** | `Production` ／ `Viticulture` |
| **`productions`（`anneeReferenceControle: 2026`）** | 🔴 **`Raisin de cuve`（code `01.21.12`）に `AB` ＋ `C1` ＋ `C2` が併存**／`Jachère...`（`01.91`）に `C1` `C2` `CS` |
| **`mixite`** | `Non` |
| **`categories` / `venteAnnuaire`** | `Vente aux consommateurs`／`venteParticuliers: true`・`venteProsDetail: true`・`venteProsGros: false` |
| **`email`** | 🔴 **`contact@champagne-bouvet.fr`** ←（本 run のドメイン導出根拠・`CDX-134`） |
| **`siteWebs`** | 🔴 **Instagram 1 本のみ**（`CDX-45` で辞退） |

🔴🔴 **`Raisin de cuve` に `AB`（認証済）と `C1`/`C2`（転換 1 年目・2 年目）が同一年度に併存している。すなわち 2026 年時点で、この生産者の畑は一部が認証取得済み・一部がまだ転換中である。「全面オーガニック」でも「非オーガニック」でもない。**
⚠️ **本書は面積比を持たない。Agence Bio は状態のみを公開し、ha を公開しない。** → `❓` Open Questions 5

### 🏛 ② `recherche-entreprises` の `complements.est_bio`

| SIREN | 事業者 | `est_bio` |
|---|---|---|
| **`811069269`** | **ANTOINE BOUVET** | ✅ **`true`** |

✅ **2 つの独立した公的経路（Agence Bio 本体・`recherche-entreprises` の集約フラグ）が一致して陽性。**

### 🏛 ③ HVE — `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`（data.gouv・CSV 3,240,226 B）

🔴 **`CDX-98` / `rule 5` に従い、`grep` せず Python で読んだ。**`utf-8-sig` は **position 43 の `0xE9`** で失敗 → `latin-1` で明示 decode。**`csv.DictReader`（delimiter `;`）で実測 25,329 行**（パーサ名を明記する義務に従う）。

| 照会 | 結果 |
|---|---|
| ✅ **陽性対照 `SAS T.P.A.`**（`LEFLAIVE` は死んでいる） | ✅ **1 行。生存。**`21 RUE EUGENE SPULLER / 21200 BEAUNE / COTE-D'OR / Viticulture / 認証日 29/03/2024` |
| `Nom ou Raison sociale` に `BOUVET`（全国） | **4 行。**`SCEA DOMAINE BOUVET`(73250)・`EI BOUVET BASTIEN`(73250)・`EI BOUVET YVAN`(73250)・`BOUVET`(35380)。🔴 **Marne 県は 0 行。** |
| `Code Postal` が `51150` または `51160` | **165 行。**🔴 **`ANTOINE BOUVET` は無い。**（同郵便番号には `SA CHAMPAGNE BOLLINGER` `SA CHAMPAGNE DEUTZ` `SA CHAMPAGNE BILLECART-SALMON` `SAS CHAMPAGNE PHILIPPONNAT` 等が載る） |

⚠️ **HVE は opt-out（全国 ~29% 被覆）であり、この不在は「未掲載」を意味するに過ぎない。**⚠️ **スナップショット時点の話であり、それ以前・以降については何も言えない（`CDX-138`）。**

⚠️🔴 **本 CSV に `CDX-153` の同族欠陥がある。`Aÿ-Champagne` が `A-CHAMPAGNE` として刷られる行（`ÿ` のバイト脱落）と `AY-CHAMPAGNE` として刷られる行が、同一ファイル内に混在する。`AY-CHAMPAGNE` でも `AŸ-CHAMPAGNE` でも取りこぼす。**本書は郵便番号で引いた。

### 🔴 結論（この節が主張できる最大値）

✅ **2 つの独立した公的登録簿が一致して、`ANTOINE BOUVET`（SIREN `811069269`）に Ecocert の有機事業者登録（`FR-BIO-01`・engagement 2020-11-11・`ENGAGEE`・停止/中止日なし）を記録している。2026 管理年度の `Raisin de cuve` は `AB` と転換中（`C1`/`C2`）が併存する。**
🔴 **HVE には掲載が無い（陽性対照生存）。ただし opt-out ゆえ signal ではない。**
🔴🔴 **これは canonical の記述と正面から矛盾する。**canonical `description_en` は `Biodynamic on 1 ha since 2016, with full conversion planned (**without seeking organic certification**)` と書く。**🏛 登録簿は 2020-11-11 以来の有機認証を記録している。** → §Canonical Conflict `C-3`
⚠️ **ビオディナミについては別問題である。**🏛 **Demeter / Biodyvin は照会していない**（`CDX-123`：opt-in 名簿の不在は signal ではなく、Biodyvin のアーカイブ名簿は 2018 年以降 名前を持たないため不在の証拠に使えない）。**本書はビオディナミを主張も否定もしない。**
⚠️ **🏢 Comité Champagne のディレクトリは照会していない。**`rule 10`：同ディレクトリは opt-in のエノツーリズム名簿であり、**その不在は一切の signal を持たない。**

---

## Winemaking

🔴 **本調査は醸造について造り手の記述を一行も取得していない。**
**圧搾（taille / cuvée の切り分け）・発酵容器・樽の有無・マロラクティック・澱熟成月数・ルミュアージュ・デゴルジュマン日・リキュール・SO2・分析値 —— いずれも主張しない。**

🏛 **🏛 が確定した醸造に関わる事実は、次の 2 点だけである。**
- 🏛 **`BISSEUIL`（COLA `25ABBI`）の品種構成は `50% CHARDONNAY / 50% PINOT NOIR`。**
- 🏛 **`LES COUTURES`（COLA `22ABCO`）の品種構成は `CHARDONNAY, PINOT MEUNIER`。**（メニュー外のキュヴェだが、この造り手が 3 品種を扱うことを示す）

🏛 **CDC が課す枠だけを、法令の言葉として記録する（造り手の実践ではない）。**
- 🏛 **`La récolte des raisins, la vinification, l'élaboration des vins, incluant l'élevage et le conditionnement sont assurés sur les territoires délimités par l'article 17 de la loi du 6 mai 1919`** —— 収穫から瓶詰めまでが法定区域内で行われること。
- 🏛 **`L'appellation d'origine contrôlée " Champagne " est réservée aux vins mousseux blancs ou rosés.`**

🏛 **dosage 区分（EU 2019/33 Annex III Part A・Art. 47(1)）**
- 🏛 **`brut nature` / `pas dosé` / `dosage zéro`**: 残糖 **3 g/L 未満**、かつ**二次発酵後に糖を一切添加していない**こと。
- 🏛 **`extra brut`**: 残糖 **0〜6 g/L**。
🔴 **この 2 つは別区分であり、ラベルには択一で刷られる。`Extra Brut Nature` はこのリストに存在しない。** → `❓` Open Questions 1

⚠️ **canonical は「天然酵母のみ・補糖なし・酵素なし・無清澄無濾過・重力・木製ピュピートルで手作業ルミュアージュ・自家製リキュール・D.G. 2025-07-29（Bisseuil）／2024-07-05（Monts de la Vallée）・NV は 2019＋2022 のアッサンブラージュ」と具体的に書く。本 run はこの一つも確認していない。** → §Canonical Conflict `C-1`

---

## Style

🔴 **本ドシエはスタイルについて一切主張しない。**
**造り手のテイスティングノートが存在せず（公式サイトはパーキングページ・Instagram は `CDX-45` で辞退）、🏢 機関のノートも取得できていない。**

⚠️🔴 **さらに、canonical の 2 レコードのテイスティングノートは互いに独立していない。**
🔍 **`tasting_en` を `difflib.SequenceMatcher(autojunk=False)` で突合したところ、25 字以上の一致ブロックが 4 本・計 193 字ある**（A 447 字 / B 362 字）。**逐語一致する部分列**:
- `Deep gold with copper highlights, ultra-fine ` （45 字）
- `raspberry, griotte cherry` （25 字）
- `, plum, subtle cassis. With time: forest floor, white pepper, nutmeg, toast. ` （77 字）
- `. Long, powerful finish with salinity, spice, ` （46 字）

🔴🔴 **一方は 50% シャルドネのブラン、他方は 100% ピノ・ノワールのブラン・ド・ノワールである。同じ香味語列が両方に載っている以上、この記述は 2 本を区別していない。**`tasting`（日本語）の一致率も **0.653**。
🔴 **`CDX-150` / `CDX-179` / `CDX-185` の系譜そのもの。ソムリエがこのノートを読み上げると、どちらのボトルについても同じことを言うことになる。** → §Canonical Conflict `C-1`
⚠️ **`CDX-140`: ノートはヴィンテージをまたいで逐語的に再利用される。仮に第三者ノートが見つかっても 2021 / 2022 のものとは限らない。**

---

## Important Cuvées

### 🔍 OBP 掲載分（THÉSEUS intake より・**全 2 本・両方 `unresolved` 0.0**）

| # | row_id | 印字 | VT | 価格 | 🏛 COLA での実在 | 🏛 法令上の整合 |
|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:c76424ab9a` | **`'Les Monts de la Vallée,' Extra Brut`** | **2022** | **$280** | ✅ **`20BOU2`（2020-05-18）／`24ABMR`（2024-09-05）** | ✅ `Extra Brut` は EU 2019/33 Annex III Part A の正規用語（0–6 g/L） |
| 2 | `obp-beverage-2026-08:8ecdbfa8f3` | **`'Bisseuil,' Extra Brut`** | **2021** | **$360** | ✅ **`22ABBI`（2022-05-05）／`25ABBI`（2025-11-14）** | ✅ 同上。🏛 **`Bisseuil` は CDC II c) の premier cru コミューン** |

### 🏛 この造り手の COLA 上のキュヴェ全体像（本 run が読めた範囲・`ANTOINE BOUVET` 28 件中）

| Fanciful Name | 初出 COLA | 品種（COLA 申告） |
|---|---|---|
| **`LES MONTS DE LA VALLEE`** / **`LES MONTS DE LA VALÉE`** | 2020-05-18 / 2024-09-05 | `N/A`（申告なし） |
| **`BISSEUIL`** | 2022-05-05 / 2025-11-14 | 🔴 **`50% CHARDONNAY / 50% PINOT NOIR`**（2025 版） |
| `LES COUTURES` | 2022-05-17 / 2022-10-31 | `CHARDONNAY, PINOT MEUNIER` |
| `SAIGNEE DE BISSEUIL` | 2023-04-17 | `N/A` |
| （fanciful name 無しの登録が 20 件超） | 2020–2025 | — |

⚠️ **28 件のうち 20 件までしか 1 ページに表示されず、ページ 2 の取得はセッションでフォームがリセットされたため完遂していない。上表は下限である。**

🔴🔴 **`BISSEUIL` は 4 件しかない `BISSEUIL` 検索結果のうち 2 件を占める。残る 2 件は `AR LENOBLE` の `BISSEUIL`（2019・2020）。**⚠️ **すなわち「Bisseuil」はこの造り手固有の商標ではなく、複数の生産者が村名として使う。canonical / matcher が `Bisseuil` を単独でキュヴェキーにするのは危険である。** → §Canonical Conflict `C-4`

🔴🔴 **本調査では、この 2 本のいずれについても次の 3 点を確定できていない。**
- **ボトルの dosage 表示が `Extra Brut` か `Brut Nature` か** → `❓` 1
- **ボトルに `Premier Cru` が刷られているか** → `❓` 2
- **COLA のどの登録がメニューの 2021 / 2022 に対応するか（COLA に millésime 欄が無い）** → `❓` 3

**COLA の label image はこの登録群に 1 枚も添付されておらず、造り手のサイトはパーキングページで、唯一の自己発信は `CDX-45` で辞退した。3 つの経路が同時に閉じている。**

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① 若い自作農（レコルタン）。2 本とも彼が自分の名前で出しているシャンパーニュ。**
「**シャンパーニュの、ご自身の名前でやっている造り手**です。**フランスの商業登記では 2014 年に個人事業として登録**されていて、**登記上の経営者はご本人お一人**です。**今夜は 2 本、2022 年と 2021 年**でございます。」

**② 村の話。合併で 1 つの村になったが、格は変わっていない。**
「**このドメーヌの住所は、2016 年にアイ＝シャンパーニュという 1 つの村に統合された、旧マルイユ・シュール・アイの区域**にございます。
**もう 1 本の『ビスイユ』も、同じ統合で同じ村に入った旧ビスイユです。**
**シャンパーニュの法令は、いまも 3 つの旧村を別々に書き分けていまして、アイはグラン・クリュ、ビスイユとマルイユ・シュール・アイはプルミエ・クリュです。統合で格が変わったわけではございません。**」

**③ 有機。登録簿に載っている——ただし「全部が」ではない。**
「**フランスの有機事業者登録に、2020 年 11 月からエコセールの認証で載っております。**
**ただ 2026 年の登録簿では、認証済みの区画と、まだ転換中の区画が両方ございます。**
**『全部がオーガニック』とは申し上げられません。**」

### 追加で使える一手

- **格の説明**: 「**シャンパーニュの法令では、グラン・クリュを名乗れるのは 17 の村だけ**です。**ビスイユとマルイユ・シュール・アイは、その次のプルミエ・クリュに当たる村**です。」
- **法令の枠**: 「**AOC シャンパーニュ自体は 1936 年 6 月の政令で認められています。**産地の範囲はいまも**1919 年 5 月 6 日の法律の第 17 条**が定めたものが土台です。」
- **もう 1 本のキュヴェ名について**: 「**『レ・モン・ド・ラ・ヴァレ』も『ビスイユ』も、米国の公式ラベル登録に、この造り手のキュヴェ名として実際に登録されております。**」
- **品種**: 「**『ビスイユ』のほうは、公式のラベル申請上、シャルドネ 50%・ピノ・ノワール 50% です。**」
- **価格差の説明**: 「**$280 と $360。同じ造り手の、別の村・別の年の 2 本**です。」

### ⚠️ 言ってはいけないこと（**一次資料の裏が無い／出典が沈黙している／出典が割れている**）

1. 🔴🔴 **「2011 年に祖父からドメーヌを継いだ」と言わない。**
   **登記が述べるのは `2014-11-01` の活動開始のみ。**親族関係・承継の記載は一行も無い。⚠️ **同じ村には `BOUVET` 姓の栽培法人が他に 5 軒あるが、その関係も登記は述べていない。**
2. 🔴🔴 **「ブラン・ド・ノワール」と言わない（`Bisseuil` について）。**
   🏛 **TTB の公式ラベル申請が `50% CHARDONNAY / 50% PINOT NOIR` と申告している。**🔴 **メニューの section 見出し `BLANC DE NOIRS` は、この 1 本については成立しない。**（`Les Monts de la Vallée` の側はピノ・ノワール 100% で矛盾しない。）
3. 🔴🔴 **「ブリュット・ナチュール」「ドザージュ・ゼロ」「0 g/L」と言わない。**
   **メニューは 2 本とも `Extra Brut` と刷っている。**🏛 **EU 法（2019/33 Annex III Part A）では `extra brut`（0–6 g/L）と `brut nature`（3 g/L 未満・二次発酵後の加糖なし）は別区分**であり、ラベルには択一で刷られる。**canonical が持つ `Extra Brut Nature` という語は法令のリストに存在しない。**🔴 **どちらがボトルに刷られているか、本調査では確認できていない。**メニューの語（`Extra Brut`）を使うこと。
4. 🔴🔴 **「プルミエ・クリュ」とラベル上の表示として言わない。**
   🏛 **ビスイユもマルイユ・シュール・アイも、法令上は premier cru を名乗れる村である**——これは言ってよい。🔴 **しかし「このボトルにプルミエ・クリュと刷ってある」ことは確認できていない。**⚠️ **同じページの他の造り手（ベレッシュ、エグリ・ウーリエ）は `Premier Cru` を刷っているのに、この 2 行には刷られていない。**
5. 🔴🔴 **「グラン・クリュ」と言わない。**
   ⚠️ **住所は `Aÿ-Champagne` だが、この現行コミューンは grand cru の `Ay` と premier cru 2 村を同時に含む。**「アイの造り手」という言い方はグラン・クリュを含意しかねない。**旧村名（マルイユ・シュール・アイ／ビスイユ）で言うこと。**
6. 🔴 **「コート・デ・バール」と言わない。**
   🔴 **canonical の英文がビスイユを `the Côte des Bar's northern extension` と書いているが、これは誤りである。**🏛 **ビスイユは Marne 県、グランド・ヴァレ・ド・ラ・マルヌ側の村であり、コート・デ・バールは Aube 県である。**
7. 🔴 **区画名・面積・樹齢・植樹年を言わない。**
   **`5 ha`・`平均樹齢 35 年`・`Les Pautes 1958`・`Les Rocheforts 1964`・`Faussard 1968`・`Beguine 1968`・`Avenay Val d'Or` —— いずれも本調査で裏が取れていない。**
8. 🔴 **醸造（天然酵母・無補糖・無濾過・木製ピュピートル・自家製リキュール・デゴルジュマン日）を語らない。** **一次資料が一つも無い。**
9. 🔴🔴 **テイスティングノートを造り手の言葉として語らない。**
   🔴 **さらに、canonical の 2 本のノートは香味語列を 193 字ぶん逐語共有しており、2 本を区別していない。**そのまま読み上げると、シャルドネ半分のワインとピノ 100% のワインに同じことを言うことになる。
10. 🔴 **「全部オーガニック」と言わない。**
    🏛 **2026 管理年度の登録簿は `AB`（認証済）と `C1`/`C2`（転換中）を併存させている。**面積比は公開されていない。
11. ⚠️ **「ビオディナミ」と言わない。** **本調査は Demeter / Biodyvin を照会しておらず（`CDX-123` により opt-in 名簿の不在は証拠にならない）、造り手自身の言明も取得していない。**
12. ⚠️ **公式サイトを案内しない。**
    🔴 **`champagne-bouvet.fr` は登記上のメールドメインとして実在し RDAP でも active だが、2020 年の取得以来ずっとレジストラ（LWS）のパーキングページである。**「公式サイトに載っています」と言ってはいけない。
13. ⚠️ **「ブーヴェ」だけで呼ばない。** 🏛 **`BOUVET` という別ブランドの発泡ワイン（`SIGNATURE` `EXCELLENCE` `TRESOR` 等）が TTB に 25 件登録されている。**必ず **「アントワーヌ・ブーヴェ」**とフルネームで言うこと。
14. 🔴 **第三者点数を言わない。**
15. ⚠️ **「輸入元の資料によれば」を事実として使わない。** 🏛 **COLA の permit 保有者は `Wine Source Group LLC` だが、輸入者の販促文は本書では事実として採用していない。**

---

## Akio's Insight

---

## Canonical Conflict

🔴 **5 件を escalate する。いずれも本書では実行していない。**

### `C-1` — 🔴🔴 canonical の 2 レコードは、出所不明の具体的記述で満たされている（`CDX-179` / `-185` の系譜）

① **canonical ID**: `bouvet-bisseuil-2021` ／ `bouvet-monts-de-la-vallee-2022`
② **なぜ衝突に見えるか**: 両レコードは `terroir` / `winemaking` / `description` に、区画名（`Les Pautes` `Les Rocheforts` `Faussard` `Beguine`）・植樹年（1958 / 1964 / 1968）・面積（5 ha）・平均樹齢（35 年）・デゴルジュマン日（`29 July 2025` / `5 July 2024`）・NV アッサンブラージュ（`2019 + 2022`）まで書いている。**造り手のサイトが存在せず、Archive にも捕捉が無く、機関ディレクトリにもフィシュが無い状況で、この粒度の情報が canonical に入っている出所を本 run は特定できなかった。**
③ **証拠**: 🔴 CDX `matchType=domain` 実測 11 URL・apex 捕捉 3 本・すべてパーキングページ（陽性対照生存）。🔴 ライブドメインは LWS パーキング（md5 `2b2e21c1d7778b0aec3669596f005ca9`）。🔴 造り手の申告する `siteWebs` は Instagram 1 本のみ。🏛 COLA には label image が 1 枚も無い。
🔴 **一方で、検証できた 1 フィールドは一致した** —— canonical `grapes: [Pinot Noir 50%, Chardonnay 50%]` は 🏛 COLA `25ABBI` の `50% CHARDONNAY / 50% PINOT NOIR` と一致する。**フィールドごとに真偽が分かれている。**
④ **OBP への影響**: 🔴 **ソムリエがこの記述を読み上げれば、裏の取れない具体的数字を客に断言することになる。**⚠️ **ただし「誤りである」証拠も無い。**
⑤ **推奨（未実行）**: **区画名・植樹年・面積・デゴルジュマン日に `provenance` を付すか、造り手一次資料が取れるまで `unverified` フラグを立てること。**🔒 **記録のみ。canonical を書かない。**
⑥ **Confidence**: **Medium**（不在の証明は陽性対照つきで High だが、「記述が誤り」とまでは言えない）

### `C-2` — 🔴🔴 `Extra Brut Nature` は EU 法の閉じたリストに存在しない dosage 語である（`CDX-204`）

① **canonical ID**: `bouvet-bisseuil-2021` ／ `bouvet-monts-de-la-vallee-2022`（**両方の `classification` が `"Extra Brut Nature"`、両方の `dosage` が `"Brut Nature — 0 g/L"` で byte 一致**）
② **なぜ衝突に見えるか**: 🔍 メニューは 2 行とも `Extra Brut` を刷る。canonical は `Extra Brut Nature`。**intake の cuvée 一致は `alias`（`Bisseuil` ⊆ `Bisseuil Extra Brut Nature`）として通っており、evidence 文は「canonical 側がスタイル語を名称に含むだけの表記差」と述べる。🔴 これは表記差ではない。**
③ **証拠**: 🏛 **EU 2019/33 `Annex III Part A`（`Article 47(1)` 参照の閉じたリスト）**: `brut nature ... If its sugar content is less than 3 grams per litre; these terms may be used only for products to which no sugar has been added after the secondary fermentation.` ／ `extra brut ... If its sugar content is between 0 and 6 grams per litre.` **`extra brut nature` はリストに無い。**
④ **OBP への影響**: 🔴 **`alias` 判定が「スタイル語の表記差」として通ってしまうため、matcher は 2 つの法定区分の差を検出できない。**⚠️ **0 g/L は両区分の数値条件を同時に満たすため、事実としては両立しうる。矛盾しているのは*表示*である。**
⑤ **推奨（未実行）**: **`classification` を法定用語のいずれかに正すか、`label_printed` と `measured_dosage` を分離すること。**🔴 **ただし `❓` 1 が解けるまで、どちらに寄せるかは決められない。黙って揃えてはならない（`D-2026-08-08-15` / `CDX-152`）。**
⑥ **Confidence**: 🔴 **High**（法令本文・メニュー原文・canonical 実測がすべて手元にある）

### `C-3` — 🔴🔴 canonical が「有機認証を求めていない」と書くが、公的登録簿は 2020 年からの認証を記録している（`CDX-205` の一部）

① **canonical ID**: `bouvet-bisseuil-2021`（`description_en`）
② **なぜ衝突に見えるか**: canonical: `Biodynamic on 1 ha since 2016, with full conversion planned (**without seeking organic certification**).` 日本語側も「有機認証を求めず」の趣旨。
③ **証拠**: 🏛 **Agence Bio `numeroBio 19299` / SIRET `81106926900017`**: `Ecocert France` `FR-BIO-01`・`etatCertification: ENGAGEE`・`dateEngagement 2020-11-11`・`dateSuspension: null`・`dateArret: null`・2026 管理年度の `Raisin de cuve` に `AB`。🏛 **`recherche-entreprises` `complements.est_bio: true`。**✅ **Agence Bio 陽性対照（同一パラメータ `siret=`）生存。**
④ **OBP への影響**: 🔴 **ソムリエがこの英文を読み上げると、事実と逆のことを言う。**しかも「認証を取らない自然派」という物語は売り文句として使われやすい。
⑤ **推奨（未実行）**: **`description` / `description_en` の当該節を差し替えるか削除。**⚠️ **同時に `tags` の `Biodynamic` は本 run では裏付けも反証も取れていない（Demeter / Biodyvin 未照会・`CDX-123`）。有機の訂正をビオディナミの肯定に流用しないこと。**🔒 **記録のみ。**
⑥ **Confidence**: 🔴 **High**（2 つの独立した公的経路が一致・陽性対照つき）

### `C-4` — 🔴 `Bouvet` 単独・`Bisseuil` 単独を alias にしてはならない（`CDX-87` の生きた形が 2 つ）

① **canonical ID**: 該当なし（将来のリスク）
② **なぜ衝突に見えるか**: 🏛 **TTB COLA に `BOUVET` という別ブランドが 25 件ある**（`SIGNATURE` `EXCELLENCE` `TRESOR` `CACHE CACHE` `THE DON CESAR` `VAU DE VEY` `LES REBOURGERES`・permit `NY-I-1915` / `NY-I-15547`）。**`ANTOINE BOUVET`（permit `NY-I-21212` / `CA-I-21648` / `FL-I-21456`）とは別ブランドである。**🏛 **さらに `Aÿ-Champagne` には `BOUVET` 姓の栽培法人が実測 6 軒（`GUY` `JEAN` `ANDRE` `ANTOINE` `FRANCINE` `SYLVIE`）。**
🔴 **`Bisseuil` 側も同じ。**🏛 **COLA の `BISSEUIL` 検索 4 件のうち 2 件は `AR LENOBLE` の `BISSEUIL`。**`Bisseuil` は村名であって、この造り手固有の商標ではない。
③ **証拠**: 上記すべて実測（`Total Matching Records:` を positive discriminator として確認・陽性対照 `BOLLINGER` 255）。
④ **OBP への影響**: 🔴 **`Bouvet` を producer alias にすると別ブランドを吸い込む。`Bisseuil` を cuvée キーにすると `AR Lenoble` を吸い込む。**
⑤ **推奨（未実行）**: **producer alias は `Antoine Bouvet` のフルネームのみ。cuvée キーは必ず producer とペアで持つこと。**
⑥ **Confidence**: 🔴 **High**

### `C-5` — 🔴🔴 `Les Monts de la Vallée` は canonical に実在する —— ただし matcher が読まない `id` の中に（`CDX-203`）

① **canonical ID**: **`bouvet-monts-de-la-vallee-2022`**（`name: "Mareuil-sur-Aÿ Extra Brut Nature"`）
② **なぜ衝突に見えるか**: 🔍 **行 `c76424ab9a` の evidence は `'Antoine Bouvet' の canonical キュヴェ 2 件に一致無し: 'Les Monts de la Vallée'` と刷る。🔴 しかし「一致無し」と言われた 2 件のうち 1 件が、まさにその wine である。**
🔴 **キュヴェ名 `monts-de-la-vallee` は `id` の中にだけ在り、`name` には村名 `Mareuil-sur-Aÿ` が入っている。**
③ **証拠**: 🔍 canonical 実測（`id` / `name` / `terroir` はすべて Mareuil-sur-Aÿ の `Faussard` `Beguine` を指し、`color: Blanc de Noirs` / `Pinot Noir 100%`）。🏛 **TTB COLA が `LES MONTS DE LA VALLEE` を `ANTOINE BOUVET` の実在 fanciful name として 2 度登録している（`20BOU2` 2020-05-18・`24ABMR` 2024-09-05）。すなわちメニューの印字は正しく、canonical にレコードも在る。**
④ **OBP への影響**: 🔴🔴 **`CDX-135` / `-136` / `-147` / `-148` が `classification` / `subregion` / `source_section` で観測した欠陥の、4 番目の locus が `id` である。**⚠️ **`CDX-149` により `source_section` は canonical 928 件中 0 件で使えないが、`id` は 928 件すべてに在る。**🔴 **`match_state` で一括処理すると、この行に対して「誤って新規レコードを作る」ほうに倒れる —— 正解が既に DB に在るのに。**（`CDX-130` と同型。）
🔴 **もう 1 行（`8ecdbfa8f3` / `Bisseuil` 2021）は逆で、cuvée は `alias` で当たっているのに canonical が `vintage: "NV"` を保持しているためヴィンテージだけで落ちている。**⚠️ **canonical `id` は `bouvet-bisseuil-2021` であり、`id` は 2021 と言い、`vintage` は `NV` と言う。同一レコード内で不整合。**🏛 **COLA `25ABBI`（2025-11-14 承認）は 2021 年産と時系列上整合するが、COLA に millésime 欄が無いため同定はできていない。**
⑤ **推奨（未実行）**: **matcher の照合対象に `id` を加えるか、canonical に `cuvee_name` フィールドを立てること。加えて `id` と `vintage` の不整合（`bouvet-bisseuil-2021` vs `NV`）を棚卸しすること。**🔒 **記録のみ。canonical にも matcher にも触れていない。**
⑥ **Confidence**: 🔴 **High**（canonical 実測・OBP evidence 実測・🏛 COLA の 3 者が一致）

---

## Sources

### 🏛 公的登記・法令

| # | 出典 | 実測 |
|---|---|---|
| 1 | **`recherche-entreprises.api.gouv.fr`** `?q=Antoine Bouvet&code_commune=51030` | SIREN `811069269`・SIRET `81106926900017`・NAF `01.21Z`・`nature_juridique 1000`・`etat_administratif A`・`date_fermeture null`・`dirigeants[0] BOUVET / ANTOINE JEAN FRANCOIS GATIEN / 1992-10`・`complements.est_bio true`・`liste_id_bio [19299]`・`nombre_etablissements 1` |
| 2 | **`recherche-entreprises`** `?q=BOUVET&departement=51&activite_principale=01.21Z` | **9 件。**うち `AY-CHAMPAGNE` が 6 件 |
| 3 | **INSEE avis de situation**（`api-avis-situation-sirene.insee.fr/identification/pdf/81106926900017`） | **PDF 158,907 B / 1 頁 / `À la date du 09/08/2026`。**`Entreprise active depuis le 01/11/2014`・`20 RUE D'AY 51150 AY-CHAMPAGNE`・法定注記（`n'ont de valeur que pour les applications statistiques`）を確認 |
| 4 | **`geo.api.gouv.fr/communes`** | `?nom=Bisseuil` → `[]`／`/51064` `/51347` → `Not Found`／**`/51030` → `anciensCodes: ["51064","51347"]`・`codesPostaux: ["51150","51160"]`**／✅ 陽性対照 `?nom=Aÿ-Champagne` 生存 |
| 5 | **BAN `api-adresse.data.gouv.fr/search`** `?q=20 rue d'Ay&citycode=51030` | **`20 Rue d'Ay 51160 Aÿ-Champagne`・`citycode 51030`・`oldcitycode 51347` (`Mareuil-sur-Ay`)・score 0.958** |
| 6 | **INAO CDC `« CHAMPAGNE »`（homologué・arrêté du 30 novembre 2022 / JORF 2022-12-10）** | **PDF 954,359 B / 26 頁 / md5 `9d1de818f35d26df8681556b62844d16` / 抽出 74,197 字。**`I` `II a) b) c)` `III` `IV` を本文で読了。抽出生存対照済 |
| 7 | **同 CDC の PNO 版**（Comité national 2022-02-09/10） | **PDF 928,728 B / 25 頁 / md5 `c0d8200339c7f377e53f7558c2424ee1` / 抽出 81,701 字。`II b)` `II c)` 本文が homologué 版と一致** |
| 8 | **EUR-Lex CELEX `32019R0033`**（Commission Delegated Regulation (EU) 2019/33） | **抽出 138,879 字。`ANNEX III PART A`（`Article 47(1)`）の `brut nature` / `extra brut` / `brut` の条件を本文で確認** |
| 9 | **Agence Bio opendata** `?siret=81106926900017` | **`nbTotal: 1`。**`numeroBio 19299`・Ecocert `FR-BIO-01`・`ENGAGEE`・`dateEngagement 2020-11-11`・2026 年度 `Raisin de cuve` に `AB`/`C1`/`C2`・`email contact@champagne-bouvet.fr`・`siteWebs` は Instagram 1 本・`Lieux d'activité` の `codeCommune 51256` |
| 10 | ✅ **同 陽性対照** `?siret=88323582200029` | **`nbTotal: 1`。生存。** |
| 11 | **HVE annuaire（data.gouv CSV 3,240,226 B）** | **`latin-1` 明示 decode ＋ `csv.DictReader(delimiter=';')` で実測 25,329 行。**✅ 陽性対照 `SAS T.P.A.` 1 行生存。`BOUVET` 全国 4 行（Marne 0）。CP `51150`/`51160` 165 行に該当なし |
| 12 | **TTB COLA `publicSearchColasBasicProcess.do?action=search`** | ✅ 陽性対照 `BOLLINGER` **255**／`ANTOINE BOUVET` **28**／`BOUVET` **25**／`BISSEUIL` **4**／`MONTS DE LA VALLEE` **`No results were found...`** |
| 13 | **TTB COLA 詳細 6 件**（`24241001000031` `25266001000082` `22123001000074` `20125001000570` `23103001000040` `22123001000072`） | fanciful name・品種・承認日・permit を本文で読了 |
| 14 | **TTB COLA printable form `25266001000082`**（16,821 B） | **10. `50% CHARDONNAY / 50% PINOT NOIR`・11. `CHAMPAGNE`・15. 空欄・16. 申請日 2025-09-23・`APPROVED`。🔴 label image は 0 枚** |
| 15 | **RDAP `rdap.nic.fr/domain/champagne-bouvet.fr`** | `status: active`・registration `2020-03-05T15:02:14Z`・expiration `2027-03-05`・registrar IANA ID `1630` |

### 📄 Internet Archive（造り手自身のドメイン）

| # | 出典 | 実測 |
|---|---|---|
| 16 | **CDX `matchType=domain`** `champagne-bouvet.fr` | **11 ユニーク URL。**apex 3 本（2020-05）＋ webmail 8 本（2024） |
| 17 | **CDX `matchType=prefix`** 同ドメイン `/*` | 🔴 **0 行**（`CDX-176` の再現） |
| 18 | ✅ **CDX 陽性対照** `champagne-bollinger.com` `matchType=domain` | ✅ **生存** |
| 19 | 📄 **`web.archive.org/web/20200514204955id_/`** | **16,511 B / md5 `6dd9ef55e75f598c5fa2712d4660a822`。中身は LWS パーキングページ** |

### ⚠️ ライブ実測（造り手ドメイン）

| # | 出典 | 実測 |
|---|---|---|
| 20 | `https://champagne-bouvet.fr/` ／ `https://www.champagne-bouvet.fr/` | **HTTP 200 / 17,455 B / md5 `2b2e21c1d7778b0aec3669596f005ca9`（両者 byte 一致）。LWS パーキング。本文 2,521 字** |
| 21 | `/fr` `/en`（`CDX-155` 対策） | **両方 404 / 1,532 B** |
| 22 | `https://champagne-bouvet.fr/robots.txt` | **HTTP 200。`User-Agent: *` / `Crawl-delay : 60` / `Disallow : /*calendar*` `/*guestbook*`。🔴 辞退不要（該当パスなし）** |

### 🔴 `CDX-45` により辞退した URL

| # | URL | 辞退理由（**本文を読んだ**） |
|---|---|---|
| 23 | `https://www.instagram.com/champagne_antoinebouvet/` | 🔴 **`instagram.com/robots.txt` 本文: `Collection of data on Instagram through automated means is prohibited unless you have express written permission from Instagram` ＋ `User-agent: ClaudeBot` / `Disallow: /`。**🔴 **この造り手が公的登記に申告した唯一の自己発信チャネルであり、コストは全損。** |

### 🔍 THÉSEUS 内部（read-only）

| # | 出典 | 実測 |
|---|---|---|
| 24 | `migration/out/export/db_wine_canonical.json` | **928 要素・`producer` 異なり 383・`bouvet` 全文ヒット 2 件・`source_section` を持つレコード 0 件** |
| 25 | `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json` | **704 行。**`FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` 節は **22 行**（うち本件 2 行）。同節に `Premier Cru` を刷る行が複数存在することを確認 |
| 26 | `difflib.SequenceMatcher(autojunk=False)` による canonical 2 レコードの `tasting_en` 突合 | **25 字以上の一致ブロック 4 本・計 193 字（A 447 / B 362）。`tasting`（日本語）一致率 0.653** |

### 🚫 使わなかった／使えなかった層

- 🏢 **Comité Champagne のディレクトリ**: `rule 10` により opt-in のエノツーリズム名簿であり、**その不在は一切の signal を持たない**ため照会していない。
- 🏢 **Demeter / Biodyvin**: `CDX-123` により、opt-in 名簿の不在は signal ではなく、アーカイブ名簿は陽性対照が 0 を返すため不在の証拠に使えない。
- 🚫 **輸入者（`Wine Source Group LLC`）の販促資料**: `official sources only` により事実として採用していない。permit 番号のみ 🏛 COLA 本文から引いた。
- 🚫 **小売・アグリゲータ・ブログ・Wikipedia**: 一切参照していない。

---

## Confidence

| 節 | 評価 | 根拠 |
|---|---|---|
| **Identity** | **95%** | 🏛 SIREN / SIRET / NAF / 法形態 / 経営者 / 生年月 / 状態 / 有機番号がすべて 2 つの独立した公的経路で確定。同姓の 6 軒も列挙済み |
| **Overview** | **80%** | 🏛 のみで 5 系統を確定。✅ が皆無なので上限がある |
| **History** | **45%** | 🔴 **すべて登記・登録・COLA の日付。造り手の語る沿革はゼロ。**canonical の「2011 年に祖父から」は裏が取れず、否定もできない |
| **Location** | **95%** | 🏛 BAN の `oldcitycode 51347` で siège の旧コミューンまで確定。🏛 CDC `II b)` `II c)` を本文で読了し `Bisseuil` / `Mareuil-sur-Ay` / `Ay` の格を確定。3 レジスターの不一致も全部測った |
| **Farming** | **90%** | 🏛 Ecocert 認証を機関 × 期間 × scope × 法人の 4 軸で確定（陽性対照つき）。HVE は不在を陽性対照つきで確認。⚠️ 面積比が非公開、ビオディナミは未照会 |
| **Winemaking** | **25%** | 🔴 **造り手の記述ゼロ。**🏛 COLA の品種申告 2 件と CDC / EU 法の枠のみ |
| **Style** | **10%** | 🔴 **主張しない。**canonical の 2 ノートが 193 字を逐語共有していることを測っただけ |
| **Important Cuvées** | **85%** | 🏛 **COLA が両キュヴェの実在を確定し、`Bisseuil` の品種構成まで出した。**⚠️ dosage / `Premier Cru` 表示 / millésime 対応は未解決 |
| **Staff Notes** | **90%** | 芯 3 点はすべて 🏛 に載る。禁止事項 15 項がすべて実測に紐づく |
| **Canonical Conflict** | **95%** | 5 件すべて実測。うち 3 件（`C-2` `C-3` `C-5`）は High |

🔴 **本ドシエの上限を決めているのは 1 点だけ —— `✅`（造り手の署名層）が完全にゼロであること。**
**ドメインは公的登記から正しく導出できたが 6 年間パーキングページであり、Archive にも声は無く、唯一の自己発信（Instagram）は `CDX-45` で辞退した。**
✅ **その代わり、🏛 の層はこのワークストリームで最も厚い部類に入った —— 登記 3 経路・住所 2 経路・法令 3 本（CDC 2 版 ＋ EU 規則）・認証 3 経路・そして TTB COLA が 7 件のラベル登録と 1 件の完全な申請フォームを返した。**

| | |
|---|---|
| **総合** | 🔴 **76%** |

reached_70: YES

---

## Open Questions

1. 🔴🔴 **このボトルの dosage 表示は `Extra Brut` か `Brut Nature` か。**
   メニューは 2 本とも `Extra Brut`、canonical は `Extra Brut Nature`（🏛 EU 2019/33 Annex III Part A に存在しない語）＋ `dosage: Brut Nature — 0 g/L`。**0 g/L は両区分の数値条件を満たすが、ラベル表示は択一である。**
   **解ける経路**: ① COLA の label image（🔴 この登録群には 0 枚）② 造り手の Instagram（🔴 `CDX-45` で辞退）③ 実ボトルの現物確認。→ §Canonical Conflict `C-2`
2. 🔴🔴 **ラベルに `Premier Cru` が刷られているか。**
   🏛 CDC `II c)` は `Bisseuil` / `Mareuil-sur-Ay` 産に `premier cru` の表示を許す（**収穫地基準**）。🏛 COLA の `11. WINE APPELLATION` 欄は `CHAMPAGNE` のみだが、`premier cru` は `mention complémentaire` であってこの欄が拾う対象かどうか不明。🔍 同じメニュー節の他の造り手は `Premier Cru` を刷っており、この 2 行は刷っていない。
3. 🔴 **COLA のどの登録がメニューの 2021 / 2022 に対応するか。**
   **COLA に millésime フィールドが無い。**`25ABBI`（2025-11-14）が 2021 年産と、`24ABMR`（2024-09-05）が 2022 年産と時系列上整合するが、これは整合であって同定ではない。
4. 🔴 **canonical の「2011 年に祖父からドメーヌを継承」の出所はどこか。**
   🏛 登記の活動開始は `2014-11-01`、本人は 1992-10 生。`Aÿ-Champagne` に他 5 軒の `BOUVET` 名義栽培法人があるが、登記に親族関係の記載は無い。→ §Canonical Conflict `C-1`
5. ⚠️ **有機の `AB` と転換中（`C1`/`C2`）の面積比はどれだけか。**
   🏛 Agence Bio は状態のみを公開し ha を公開しない。**「全部オーガニック」も「一部だけ」も、比率としては言えない。**
6. 🔴 **canonical の区画名・植樹年（`Les Pautes 1958` / `Les Rocheforts 1964` / `Faussard 1968` / `Beguine 1968`）・面積 5 ha・平均樹齢 35 年・デゴルジュマン日は、どの一次資料に基づくか。**
   本 run はいずれも確認できなかった。**否定もしていない。** → §Canonical Conflict `C-1`
7. ⚠️ **`Aÿ-Champagne` の他 5 軒の `BOUVET`（`GUY` `JEAN` `ANDRE` `FRANCINE` `SYLVIE`）とこの事業者の関係。**
   登記は一切述べていない。**推測してはならない。**
8. ⚠️ **`Les Monts de la Vallée` は畑名（lieu-dit）か、造り手の命名か。**
   🏛 COLA は `fanciful name`（＝任意の商品名）欄に置いており、法令上の climat / lieu-dit として登録されているかは確認していない。canonical はこのキュヴェを `Mareuil-sur-Aÿ` の `Faussard` ＋ `Beguine` の 2 区画と結びつけるが、その出所は `❓` 6 と同じである。
