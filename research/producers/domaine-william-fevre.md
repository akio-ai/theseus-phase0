# Domaine William Fèvre

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 0 件である。**`migration/out/export/db_wine_canonical.json` の **928 レコード全件**を
> 機械走査し、①`producer` 欄が `Domaine William Fèvre` あるいは `William Fèvre` であるレコード **0 件**
> ②レコード全文（JSON 全体）に対するアクセント畳み込み部分一致で文字列 `fevre` / `fèvre` を含むレコード **0 件**を実測した。
> **衝突（false friend）も 0 件**である（`dunn` × `Jeb Dunnuck` のような別生産者散文への混入はここでは発生しない）。
> canonical の distinct `producer` は **383**（`CDX-69` の実測値。**384 は引用しない**）。
> 🔴 **したがって本件の形は「producer id は解決するがキュヴェ集合が空」である。**
> `intake/store/t-btg/lines.json` の matcher evidence が逐語で
> 「**Domaine William Fèvre に canonical キュヴェが 1 件も無い**」（`reason: producer_has_no_cuvee`）と書くとおりで、
> **Cathiard / Hudson / Colgin / Dunn の「canonical に一切存在しない」型とは別である。**
> ⚠️ ただし**両半分を実測した結果、より正確には**——「producer id は matcher の出力側にのみ存在し、
> canonical export の側には producer レコードも wine レコードも存在しない」。
> `producer:domaine-william-fevre` を含むファイルは repo 全体で **5 件**（`research/out/t-01/mapping.json`,
> `research/store/t-01/{shells,annotations}.json`, `intake/store/t-btg/{lines,products}.json`）であり、
> **`migration/out/export/` 配下には 1 件も無い**。**「空の生産者エントリ」は canonical ではなく research shell 側の実体である。**
> 🔒 **canonical も `REGISTER.md` も intake も migration も docs/state も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者／現行の親会社が現に公開している資料** —— `www.lafite.com/*/domaines/william-fevre/*`（現行の一次発信面）、
>    および **`api-vins.bouchard-pereetfils.com` が本日オンデマンド生成した公式 fiche PDF とボトル実画像**
> `📄` **生産者著作だが現行サイトから消えている資料** —— **`www.williamfevre.fr` の旧サイト**（Internet Archive／CDX で回収。
>    2025-06-24 まで HTTP 200、2025-08-17 以降 301。**旧サイト配信の fiche PDF 20 件を実取得**）
> `🏛` **公的登録簿／規制一次資料** —— `recherche-entreprises.api.gouv.fr`（INSEE・RNE）／
>    **INAO 公認 AOC「Chablis」cahier des charges（2023-12-11 homologué）**／Agence Bio opendata／
>    Ecocert 自社証明書レジストリ／**DGFiP 地籍 lieux-dits（etalab cadastre・AOC Chablis 全 17 コミューン）**／
>    **HVE 認証事業体公式 annuaire（data.gouv.fr・2025-06-01 版）**／**NIC Chile whois**
> `🏢` **親会社／グループの公表資料** —— 🔴 **本件では親会社が存在する**（§Identity・4 階層すべて登記で追跡済み）
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: **2026-08-08**（本書の全取得は 2026-08-08 JST/EDT に実施）
> 一次資料: ✅ **`https://www.lafite.com/fr/domaines/william-fevre/`** ／ 📄 **`https://www.williamfevre.fr/`（現在は 301）**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— `Champs Royaux` には**法的地位が一切無い**。3 経路で証明した。**
> 🏛 **① INAO の在効 AOC「Chablis」cahier des charges（`md5 9a2f56766dc7854caf2f864fbffe7b5e`・15 頁・
> **2023 年 12 月 11 日の arrêté で homologué、2023 年 12 月 21 日 JORF 掲載**）の全文に、
> 文字列 `Royaux` は **0 件**。同 cahier が列挙する「premier cru」に付しうる **LISTE DES CLIMATS**（Beauroy / Fourchaume /
> Montée de Tonnerre / Vaillons ほか）に `Champs Royaux` は**含まれない**。**
> 🏛 **② 同 cahier の唯一の逃げ道は逐語「**qu'il s'agisse du nom d'un **lieu-dit cadastré****」（2 mm 以下で印字）である。
> そこで **AOC Chablis の生産地域 17 コミューン全部**（Beine / Béru / Chablis / La Chapelle-Vaupelteigne /
> Chemilly-sur-Serein / Chichée / Collan / Courgis / Fleys / Fontenay-près-Chablis / Lignorelles / Ligny-le-Châtel /
> Maligny / Poilly-sur-Serein / Préhy / Villy / Viviers）の **DGFiP 地籍 lieux-dits を 17/17 取得**し、
> **distinct 1,797 件**を機械列挙した。`ROYAU` を含む地名は **0 件**。**
> 🏛 **陽性対照：同じ経路が Chablis コミューン（89068・204 件）から `LES CLOS` `LES PREUSES` `LES VAUDESIRS`
> `CÔTE DE VALMUR` を正しく返す。到達失敗ではない。**
> ✅ **③ ラベル実読（下記）でも `Champs Royaux` は AOC 表示の**下**に**筆記体**で置かれ、
> `APPELLATION CHABLIS CONTRÔLÉE` とは明確に別の行である。**
> → 🔴🔴 **`Champs Royaux` は**純粋な商業キュヴェ名**である。climat でも lieu-dit でもない。これは断定してよい。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— `Champs Royaux` は**買いブドウのワイン**である。そして**英語版がその事実を落としている**。**
> 📄 ✅ **蔵の公式 fiche（FR）逐語：「**SUPERFICIE ET LOCALISATION DES PARCELLES : **Sélection de 37 hectares
> parmi nos meilleurs approvisionnements en raisins**.**」**
> ✅ **同じ fiche の EN 版（本日 `api-vins` が生成した現行版）は同じ欄をこう刷る ——
> 「**DOMAIN SURFACE: 37 hectares**」。**
> 🔴 **`approvisionnements en raisins`（ブドウの仕入れ）が `DOMAIN SURFACE`（自社畑面積）に化けている。**
> **英語だけを読んだ者は「37 ha の自社畑」と理解する。**これは `CDX-30`（生産者自身の資料が矛盾する）の言語間版である。**
> 📄 **対照：姉妹キュヴェ `Chablis Domaine`（fiche `6CH--D`）の同じ欄は
> 「**46,8 hectares, dans la continuité des Premiers Crus**」であり、**仕入れの語が無い**。
> **蔵は自社畑ワインと買いブドウワインを、同じ AOC の中で別キュヴェとして刷り分けている。****
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— 所有チェーンを**登記で 4 階層すべて**確定した。Bollinger 型の「未確認」に落ちていない。**
> 🏛 **`WILLIAM FEVRE` SAS（SIREN **379093016**）の **Président de SAS は自然人ではなく法人 `ALPHA URSAE`（SIREN 954030458）**。
> `ALPHA URSAE` の Président de SAS は **`DBR (LAFITE) DOMAINES & CHÂTEAUX`（SIREN 805105194）**。
> さらにその Président de SAS が **`LES DOMAINES BARONS DE ROTHSCHILD (LAFITE)`（SIREN 308382928）**である。**
> 🏢 **DBR 自身の法務頁が逐語で「**Les Domaines Barons de Rothschild (Lafite), Société en commandite par actions /
> **308 382 928-RCS Bordeaux** / capital **12.100.320 €** / **40-50 cours du Médoc-33 300 Bordeaux****」と名乗り、
> 🏛 登記の SIREN・RCS・住所と**完全一致**する。**
> 🏢 **DBR は逐語で「**Reprise par les Domaines Barons de Rothschild Lafite en **janvier 2024****」と書く。**
> 🏛 **`ALPHA URSAE` の設立日は **2023-06-30**（NAF `66.30Z`・所在 `40 COURS DU MEDOC 33300 BORDEAUX`）。
> **取得ビークルの設立が 2024 年 1 月完了の半年前**という時系列は、DBR の自己申告と整合する。**
> 📄 🔴 **蔵自身の旧サイトのフッターも変わっている —— **2022-08-18 の版は `Maisons & Domaines Henriot`**、
> **2024-12-06 の版は `Domaines Barons de Rothschild Lafite`**。生産者著作の側からも交代が読める。**
> ⚠️ **フランスの公開登記は**株主を公開しない**。したがって本書が言えるのは「**登記上の Président de SAS の連鎖**」であって、
> 持分比率ではない。**Henriot 家／Artémis 等の現在の持分については本書は何も主張しない。****
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— 有機認証は **2024 年 `Champs Royaux` に届くと言えない**。`CDX-76` が発動する。**
> 🏛 **Agence Bio opendata（`?siret=37909301600028`）：`numeroBio 14512` / 認証機関 **`Ecocert France`（`FR-BIO-01`）** /
> `etatCertification: ENGAGEE` / **`datePremierEngagement: 2020-07-08`** / `activites: [Production, Préparation]` /
> `Raisin de cuve: AB (anneeReferenceControle 2026)` / `Vins de raisin: AB (2026)` / 🔴 **`mixite: "Oui"`** /
> `gerant: DIDIER SEGUIER`。**
> 🏛 **陽性対照：同 API に `?nom=laroche` を投げると 24 件を SIRET つきで返す。到達成功。**
> 🏛 **認証機関自身（`certificat.ecocert.com/entreprise/B8893684-…`）も `WILLIAM FEVRE` `21 Avenue d'Oberwesel 89800 Chablis`
> を「Certification Agriculture biologique Europe (EU) 2018/848」として現に保持している。**
> 🔴 **しかし `mixite: "Oui"` は「同一事業者内に**非有機の生産が併存する**」ことを意味する。
> そして `Champs Royaux` は**買いブドウ**である。→ **事業者が AB であることは、この 1 本が AB であることを意味しない。****
> ✅ 🔴 **決定的：**ラベル実読で `Champs Royaux` のボトルに **AB ロゴも EU 有機リーフも `FR-BIO-01` の表示も無い**。**
> → 🔴🔴 **判定：**「William Fèvre は有機認証事業者である」は言える。「2024 `Champs Royaux` は有機である」は**言ってはならない**。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`William Fèvre`**（`FRANCE \| WHITE > BURGUNDY`・p.12・`source_line_no 697`・`layout: producer_heading`）<br>🔍 **行本体は `2024\t\t'Champs Royaux,' Chablis\t\t\t\t\t\t125`。**生産者名は行に無く、セクション見出し側にある**（`producer_from_wine_prefix`） |
| **Canonical Name** | 🔍 🔴 **存在しない。**canonical 928 レコードに `Fèvre` は 0 件。`producer:domaine-william-fevre` は research shell `rs:pro:80bdf17f146362c3` と OBP annotation `ra:59c87a6434b3358b` の中にのみ存在する |
| 🔴 **ラベル上のブランド名（実読）** | ✅ 🔴 **蔵の公式ボトル画像（2350×5928 px・`s3-eu-west-1.amazonaws.com/bpfbdd/…`・fiche から直リンク）を 2 倍拡大して実読。上から逐語：**<br>**`CHABLIS`**（大・セリフ・レタースペース）<br>**`APPELLATION CHABLIS CONTRÔLÉE`**（小）<br>🔴 **`Champs Royaux`**（**筆記体・イタリック**）<br>🔴 **`WILLIAM FEVRE`**（最大・緑・**アクセント無し `FEVRE`**）<br>`WILLIAM FEVRE` / `CHABLIS - FRANCE`（小・2 行）<br>`PRODUIT DE FRANCE - PRODUCT OF FRANCE`<br>透かしに三つ葉のロゴと `WILLIAM FEVRE CHABLIS`<br>🔴 **ラベルに `Domaine` の語は**無い**。`MIS EN BOUTEILLE AU DOMAINE` も**無い**。ヴィンテージ表示も**この面には無い**。有機／HVE ロゴも**無い** |
| 🔴 **表記の 3 通り** | 🔍 OBP: **`William Fèvre`**（アクセント有・`Domaine` 無）<br>🔍 canonical id: **`domaine-william-fevre`**（`Domaine` 有）<br>✅ ラベル: **`WILLIAM FEVRE`**（アクセント無・`Domaine` 無）<br>✅ 蔵の散文・fiche: **`Domaine William Fèvre`**（両方有）<br>🏛 登記: **`WILLIAM FEVRE`**（アクセント無・`Domaine` 無）<br>🔴 **→ ブリーフ規則「ラベルが決める」を適用すると **`William Fèvre`**（`Domaine` を含まない）。**canonical の id 文字列 `domaine-william-fevre` は蔵の散文表記に由来し、ラベルにも登記にも無い**（→ §Canonical Conflict ②） |
| 🔴 **法人名（SIRET 粒度）** | 🏛 🔴 **`WILLIAM FEVRE`**<br>🏛 **SIREN `379093016` ／ **SIRET（siège）`37909301600028`**（`etat A`）／ NAF **`01.21Z`（Culture de la vigne）** ／ nature juridique **`5710`（SAS）** ／ 会社の `date_creation` **`1990-07-25`**（siège 事業所の開設は `1998-08-10`）／ 事業所 3（うち稼働 1）／ 従業員 tranche `12`（＝50〜99 名）／ `est_bio: true` / `liste_id_bio: [14512]`**<br>🏛 **住所 `21 AVENUE D'OBERWESEL 89800 CHABLIS`（`codeCommune 89068`）**<br>🏛 **`finances 2022`: `ca` **21 129 096 €** / `resultat_net` **3 971 964 €****<br>🏛 **監査人 `KPMG SA`（titulaire）／`SALUSTRO REYDEL SA`（suppléant）**<br>📄 **旧サイト `mentions-legales` の自己申告：「**William Fèvre / 21 Avenue d'Oberwesel. 89800 Chablis, France / **RCS : B 379 093 016** / Capital social : **8 700 000€** / Directeur de la publication : **Christian Albouy**」**<br>🔴 **→ RCS 番号が 🏛 登記の SIREN と**完全一致**。旧サイト真正性ゲート通過（`D-2026-08-05-09` 準拠） |
| 🔴🔴 **親会社（4 階層・すべて 🏛 登記）** | 🏛 **① `WILLIAM FEVRE` `379093016` ← Président de SAS = **法人**<br>🏛 **② `ALPHA URSAE` `954030458`**（SAS・NAF `66.30Z` 持株会社活動・**設立 2023-06-30**・`40 COURS DU MEDOC 33300 BORDEAUX`・`categorie_entreprise: ETI`・監査人 `ERNST & YOUNG AUDIT`）← Président de SAS =<br>🏛 **③ `DBR (LAFITE) DOMAINES & CHÂTEAUX` `805105194`**（SAS・NAF `64.20Z`・設立 2014-09-24・`40-50 cours du Médoc 33300 Bordeaux`）← Président de SAS =<br>🏛 **④ `LES DOMAINES BARONS DE ROTHSCHILD (LAFITE)` `308382928`**（🏢 自社法務頁で `Société en commandite par actions` / `RCS Bordeaux 308 382 928` / capital `12.100.320 €` を自認。登記と一致）<br>🏢 **DBR の逐語：「**Reprise par les Domaines Barons de Rothschild Lafite en **janvier 2024****」<br>⚠️ **株主・持分は登記が公開しない。本書は連鎖の**役員関係**のみを主張する** |
| 🔴 **同名・関連の別法人（`CDX-43` チェック — **発動する**）** | 🏛 **`fevre` × département 89 で登記を検索すると **92 件**。うち **NAF `01.21Z`（ブドウ栽培）で稼働中**のものだけで：**<br>🏛 **① **`WILLIAM FEVRE` `379093016`**・Chablis ← **本件**<br>🏛 **② `DOMAINE NATHALIE ET GILLES FEVRE` `407881861`・Fontenay-près-Chablis**<br>🏛 **③ `DOMAINE REGIS FEVRE (DOMAINE DE BRECHAIN)` `409478989`・Chablis**<br>🏛 **④ `DOMAINE CECILE FEVRE` `990059388`・Fontenay-près-Chablis**<br>🏛 **⑤ `JEAN FEVRE` `488426487`・Fontenay-près-Chablis**<br>🏛 **⑥ `JACQUES FEVRE` `433219862`・Fontenay-près-Chablis**<br>🏛 **⑦ `ODILE FEVRE (BIDAULT)` `429382138`・Chablis**<br>🔴 **→ シャブリ地区だけで**稼働中の Fèvre 系ブドウ栽培者が 7 者**いる。`CDX-43` は**強く発動する**。分離は SIREN で行うほか無い**<br>🏛 **さらに `WILLIAM FEVRE` を冠する**別法人が 7 件**あり、うち 4 件は**Fèvre 家側に残っている**（下表） |
| 🔴 **`WILLIAM FEVRE` を冠する法人の全景（🏛 登記実測）** | 🏛 **`WILLIAM FEVRE` `379093016`・SAS・`01.21Z`・**稼働**・Président = ALPHA URSAE ← **DBR 側****<br>🏛 **`LES VIGNOBLES WILLIAM FEVRE` `803821925`・SAS・`68.10Z`（不動産）・**稼働**・Président = **ALPHA URSAE** ← **DBR 側****<br>🏛 **`WILLIAM FEVRE DEVELOPPEMENT` `419839964`・`64.30Z`・**稼働**・gérant = `BEN-SALAH (FEVRE) AURELE` / `FEVRE ANOUK` ← **Fèvre 家側****<br>🏛 **`GROUPEMENT FONCIER VITICOLE WILLIAM FEVRE` `824115216`・`68.20B`・**稼働**・associés = `BEN SALAH (FEVRE) AURELE` / `FEVRE CATHERINE` / `HERCE CHLOÉ / ELOÏSE / GAËTAN` ← **Fèvre 家側（農地保有）****<br>🏛 **`STE DU VIGNOBLE WILLIAM FEVRE FERMAGE` `420030256`・`01.1G`・稼働（事業所は閉鎖 `F`）・gérant = **`FEVRE, WILLIAM NARCISSE`（1929 年 5 月生）**←**創業者本人****<br>🏛 **`WILLIAM FEVRE` `325453918`・個人事業・`01.1G`・**廃止 `C`**・1982-09-01・`FEVRE WILLIAM NARCISSE`**<br>🏛 **`SOCIETE DES VINS WILLIAM FEVRE` `378970537`・`52.2J`・**廃止 `C`****<br>🏛 **`STE FERMIERE DU VIGNOLE WILLIAM FEVRE` `419840095`・`01.21Z`・**廃止 `C`****<br>🔴 **→ **`William Fèvre` という名は、現在 2 つの陣営に分かれて登記に残っている**。DBR が持つのは `379093016` と `803821925` の 2 件だけであり、**Fèvre 家（Aurèle Ben-Salah 旧姓 Fèvre ら）が同名の法人を稼働させ続けている**。接客上も検索上も危険な構図である |
| 🔴 **négoce / domaine の分離** | 🏛 🔴 **法人としては**分かれていない**。ボトリング主体は `WILLIAM FEVRE` SAS **1 社のみ**であり、NAF は `01.21Z`（栽培）1 本。**稼働中の別 négoce 法人は登記に無い**（`SOCIETE DES VINS WILLIAM FEVRE` `378970537` は `52.2J` で**廃止済み**）<br>✅ 📄 🔴 **分離は**商品側**で行われている。蔵の商品コード自体が二分されている —— **`…-D` = Domaine（自社果実）／`…-A` = 買い果実側**。`6CH--D` = `Chablis Domaine`（46,8 ha 自社）、`6CHCRA` = `Chablis Champs Royaux`（37 ha 分の**仕入れ**）、`6CH--A` = `Chablis`、`6PC--A` = `Petit Chablis`。**Grand Cru / Premier Cru は全件 `-D`**<br>🔴 **→ `Champs Royaux` は **négoce（買いブドウ）側**である。これが本行の核心である |
| 🔴 **チリの `Fèvre`（`CDX-43` 国際版）** | 🏛 🔴 **`williamfevre.cl` の NIC Chile 登録簿を照会：**Titular = `Exportadora San Luis S.A.`**（チリ法人）。**フランスの `WILLIAM FEVRE` SAS とは登記上いかなる関係も確認できない**<br>⚠️ **`https://williamfevre.cl/` は本セッションから **TLS 証明書のホスト名不一致で接続不成立**（`no alternative certificate subject name matches`）。**到達不能であって不在ではない**<br>🔴 **→ **チリに同名の別ワイナリーが実在する**。`William Fèvre` を国名なしで扱ってはならない |
| ⚠️ **ドメイン** | 🔴 **`williamfevre.fr` / `www.williamfevre.fr` は本日 **HTTP 301 → `https://www.lafite.com/fr/domaines/william-fevre`**。蔵の独立サイトは**消滅している**<br>📄 **Internet Archive CDX：`williamfevre.fr*` は **2,233 行**（最古 **2006-11-24**）、HTTP 200 の distinct URL **1,966 件**。根 URL は **2025-06-24 まで 200**、**2025-08-17 に 301**。→ **2025 年 7 月前後にサイトが畳まれた**<br>📄 **`williamfevre.com*` は CDX **240 行**（最古 **2001-12-01**）。ただし本日 `williamfevre.com` / `www.williamfevre.com` はいずれも **TCP 接続不能**（`Couldn't connect to server`）。🔴 **蔵の fiche PDF が今日なお脚注に刷る `www.williamfevre.com` と `contact@williamfevre.com` は、**現在つながらないアドレスである**<br>⚠️ **`domainewilliamfevre.com` は HTTP 200 で応答するが、実体は **Spaceship.com のドメイン売却パーキング頁**（`$1,888`）。**生産者とは無関係**。なりすまし判定の材料としてのみ記録 |
| ⚠️ **サイトの技術的性格** | ⚠️ **現行面 `www.lafite.com` は WordPress（Yoast sitemap index）。**curl には UA を問わず HTTP 403**、WebFetch では 200。ボット選別がある<br>🏛 **`www.lafite.com/robots.txt` は逐語 `User-agent: *` / `Disallow:`（**空**） / `Sitemap: https://www.lafite.com/sitemap_index.xml`。**機械可読の禁止経路は 0 件**<br>🔴 **`domaine-sitemap.xml` は 272 URL を返す。うち `william-fevre` を含むのは **20 件**（4 言語 × 5 頁：ルート / lire / observer / deguster / visiter）。**`page-sitemap.xml` にワイン個別頁は 1 件も無い**<br>📄 ⚠️ **旧サイトの fiche PDF は蔵のドメインではなく **`api-vins.bouchard-pereetfils.com/pdf/william/<code>.<lang>.pdf`** から配信されていた。ボトル画像も `s3-eu-west-1.amazonaws.com/**bpfbdd**/…`（= Bouchard Père & Fils のバックエンド）。**旧親会社 Maisons & Domaines Henriot の共通基盤が、所有交代後の今日も William Fèvre の公式 fiche を生成し続けている**（本日 `CreationDate D:20260807231054` の PDF を実取得）。**インフラ上は移管が完了していない** |

---

## Overview

✅ 🏛 **フランス、ブルゴーニュ北端の **Chablis**（Yonne 県）。本拠は **21 avenue d'Oberwesel, 89800 Chablis**。
シャルドネ単一品種の白ワインのみを造る。**

✅ 🏢 **現行の親会社 DBR (Lafite) の逐語による自己規定 —— **「**70 hectares** répartis sur **90 parcelles distinctes**」
「**Plus grand propriétaire de Grands Crus**」**（＝ Chablis Grand Cru の最大所有者）。**

📄 🔴 **蔵自身の旧サイトも同じ 2 数字を書く：「**Constitué de **70 hectares** et de **90 parcelles distinctes**, le Domaine
William Fèvre est à la fois complexe et d'une richesse inouïe.**」→ **2 経路が一致する。**

### 🔴 現行の全製品（✅ `lafite.com/fr/domaines/william-fevre/deguster/` と 📄 旧サイト `Cahier des vins` が**完全一致**）

🔴 **OBP の 1 行は最下段の `Chablis` 区分に属する。**

| 区分 | 蔵の表記 | 件数 |
|---|---|---|
| **Grands Crus** | `Bougros « Côte Bouguerots »` / `Bougros` / `Les Clos` / `Les Preuses` / `Valmur` / `Vaudésir` | **6** |
| **Premiers Crus** | `Beauroy` / `Fourchaume` / `Les Lys` / `Mont de Milieu` / `Montée de Tonnerre` / `Montmains` / `Vaillons` / `Vaulorent` / `Vosgros` | **9** |
| 🔴 **Chablis** | `Chablis` / 🔴 **`Chablis Champs Royaux`**（**本行**） / `Chablis Domaine` / `Petit Chablis` | **4** |

🔴 **観察：**Chablis 村名クラスだけで 4 銘柄あり、うち **2 つ（`Chablis` と `Chablis Champs Royaux`）が買いブドウ側、
1 つ（`Chablis Domaine`）が自社畑側**である。**同じ AOC・同じ生産者・同じ年で、中身の出所が違うボトルが 3 種並ぶ。**
**OBP のメニューは `Champs Royaux` と正しく書いており、これは曖昧ではない。**

---

## History

### 📄 創業（蔵自身の旧サイト `Un domaine prestigieux` 逐語）

📄 **「**1959** marque les débuts du domaine lorsque **William Fèvre** déclare sa première récolte. Issu d'une famille présente
dans le vignoble de Chablis **depuis plus de 250 ans**, c'est en toute légitimité qu'il peut se lancer comme vigneron avec les
**7 hectares familiaux**. Au fil des ans, le domaine s'enrichit de nouvelles parcelles … Il devient l'un des plus grands
propriétaires de vignes à Chablis avec un prestigieux vignoble de **51 hectares** dont **15,9 sont classés en Premier Cru**
et **15,2 en Grand Cru**.**」**

🏛 **登記による人物照合：`FEVRE, WILLIAM NARCISSE`（**1929 年 5 月生**）は
`STE DU VIGNOBLE WILLIAM FEVRE FERMAGE`（`420030256`・1998 年設立）の gérant として、
また個人事業 `WILLIAM FEVRE`（`325453918`・1982-09-01・**廃止**）の事業主として登記に実在する。**
🔴 **→ 「William Fèvre」は**実在の個人**であり、生年まで登記で確認できる。ブランド名は人名である。**

⚠️ 🔴 **ただし **1959 年という創業年は登記では確認できない**。登記上の最古の `WILLIAM FEVRE` は 1982 年である。
蔵の「1959」は**初収穫申告の年**として自己申告されているもので、法人設立年ではない。区別して扱う。**

### 🏢 📄 所有の変遷（証拠経路つき）

| 年 | 出来事 | 経路 |
|---|---|---|
| **1959** | William Fèvre が初収穫を申告。家族の **7 ha** から出発 | 📄 蔵散文（自己申告） |
| **1982-09-01** | 🏛 個人事業 `WILLIAM FEVRE`（`325453918`）登記 | 🏛 INSEE/RNE |
| **1990-07-25** | 🏛 **SAS `WILLIAM FEVRE`（`379093016`）設立** ＝ **現在ボトリングしている法人** | 🏛 INSEE/RNE |
| **1998** | 🔴 **`rachat`（売却）** —— 蔵自身が 2015 年のニュースで逐語「**Cette certification récompense la démarche du domaine depuis son **rachat en 1998****」と書く | 📄 蔵ニュース（2015-05-26） |
| **1998-07 / 1998-08 / 1998-09** | 🏛 **同年に `WILLIAM FEVRE DEVELOPPEMENT` `STE FERMIERE DU VIGNOLE` `STE DU VIGNOBLE … FERMAGE` の 3 社が新設され、SAS の siège 事業所も `1998-08-10` に開設**。⚠️ **1998 年に法人再編があったことは登記で読めるが、「誰が買ったか」は登記に書かれていない** | 🏛 INSEE/RNE |
| **〜2022** | 📄 **旧サイトのフッターが `Maisons & Domaines Henriot`**（2022-08-18 の版で実読） | 📄 Internet Archive |
| **2023-06-30** | 🏛 **`ALPHA URSAE`（`954030458`）設立**。Bordeaux・NAF `66.30Z`・DBR (LAFITE) DOMAINES & CHÂTEAUX が Président | 🏛 INSEE/RNE |
| 🔴 **2024-01** | 🏢 **DBR (Lafite) が取得。逐語「Reprise par les Domaines Barons de Rothschild Lafite en janvier 2024」** | 🏢 lafite.com |
| **2024-12-06** | 📄 **旧サイトのフッターが `Domaines Barons de Rothschild Lafite` に変わっている**（実読） | 📄 Internet Archive |
| **2025-06-24 → 2025-08-17** | 🔴 **`williamfevre.fr` が 200 から 301 へ。独立サイト廃止** | 📄 Internet Archive CDX |
| **2025-10-17 / 2026-01-13** | 🏢 **lafite.com の William Fèvre 各頁の `lastmod`**。現行面はこの時点の更新 | 🏢 `domaine-sitemap.xml` |

⚠️ 🔴 **ブリーフが警告するとおり「Henriot 系のワイン事業が 2020 年代に動いた」ことは、
本書の取得範囲では **蔵のフッターの変化**と **`ALPHA URSAE` の設立日**という 2 つの間接証拠でしか裏づけられない。
🔒 **本書は「1998 年に Henriot が買った」とは**主張しない**。蔵が書くのは `rachat en 1998` までであり、
買主名は蔵の取得済み資料に**一度も書かれていない**（→ §Open Questions 2）。**

---

## Location

| | |
|---|---|
| **Country / Region** | ✅ 🏛 **France / Bourgogne — Chablis（Yonne, 89）** |
| **Commune（本拠）** | 🏛 **Chablis `89800`・`codeCommune 89068`・座標 `47.816288 / 3.805252`（Agence Bio）** |
| **住所** | 🏛 ✅ 📄 **`21 avenue d'Oberwesel, 89800 Chablis`。**登記・Agence Bio・Ecocert・蔵の旧法務頁・fiche 脚注の 5 経路すべてで一致**（表記ゆれ 0。Leclerc Briant のような割れは起きていない） |
| 🔴 **自社畑** | ✅ 🏢 📄 **`70 hectares` / `90 parcelles distinctes`**（現行の親会社面と旧蔵サイトが一致）<br>📄 **旧サイトの歴史頁は別の時点の数字として `51 ha`（1er Cru 15,9 ha / Grand Cru 15,2 ha）を書く。⚠️ **時点が違う 2 つの数字であって矛盾ではないが、どちらの時点かは蔵が明示していない** |
| 🔴 **Grand Cru** | ✅ 🏢 **`Plus grand propriétaire de Grands Crus`（Chablis Grand Cru の最大所有者）と親会社が明言。所有 6 Grand Cru：Bougros / Bougros « Côte Bouguerots » / Les Clos / Les Preuses / Valmur / Vaudésir**<br>⚠️ **各 Grand Cru の所有 ha は、取得した資料の範囲で **0 件**（蔵の fiche は**アペラシオン全体の ha** しか書かない） |
| 🔴 **`Champs Royaux` の畑** | ✅ 📄 🔴 **自社畑ではない。**逐語「**Sélection de **37 hectares** parmi nos meilleurs **approvisionnements en raisins**」<br>🔴 **AOC Chablis 全体は `3 400 hectares`（蔵 fiche）。`Champs Royaux` の 37 ha は**そのうち蔵が買い付けている範囲**である<br>⚠️ **買い付け先の生産者名・コミューン・契約形態は蔵が**一切公表していない**（取得範囲で 0 件） |
| 🏛 **AOC Chablis の生産地域（在効 cahier des charges 逐語）** | 🏛 **Beine, Béru, Chablis, La Chapelle-Vaupelteigne, Chemilly-sur-Serein, Chichée, Collan, Courgis, Fleys, Fontenay-près-Chablis, Lignorelles, Ligny-le-Châtel, Maligny, Poilly-sur-Serein, Préhy, Villy, Viviers（**17 コミューン**・すべて Yonne 県）**<br>🏛 **区画界は 1978-01-31 の comité national の承認による** |

---

## Farming

### ✅ 🏢 親会社が現に公表している主張（`lafite.com/fr/domaines/william-fevre/lire/`）

🏢 **① 「**Premier des domaines de Chablis à être certifié **HVE3 depuis 2014**」**
🏢 **② 「**pratiques biologiques **depuis 2000** sur **50 hectares**」**
🏢 **③ 「**biodynamie **depuis 2010** sur **tous les Premiers et Grands Crus**」**
🏢 **④ 「**conversion bio totale prévue **d'ici 2025**」**

### 🔴 これらを 🏛 登録簿・📄 蔵自身の旧資料と突き合わせた結果（**4 つのうち 3 つが動く**）

| 主張 | 照合結果 | 陽性対照 |
|---|---|---|
| 🏢 **HVE3 depuis 2014** | 📄 🔴 **蔵自身の 2015-05-26 ニュースは逐語「**le domaine William Fèvre **vient d'acquérir** la mention Haute Valeur Environnementale**」、英語頁は「**has just obtained "High Environmental Value" (HVE) status … (**February 2015**)**」。→ **蔵は 2015 年 2 月と書き、親会社は 2014 年と書く。1 年ずれている**<br>🏛 🔴 **さらに **HVE 公式 annuaire（data.gouv.fr・2025-06-01 版・データ 25,445 行）に `WILLIAM FEVRE` は 0 件**。`OBERWESEL` を含む行も **0 件** | 🏛 **陽性対照：同 annuaire は commune = `CHABLIS` の HVE 認証事業体を **16 件**返す（Domaine Pinson / Jean Collet & Fils / Domaine du Chardonnay / Long Depaquit ほか）。さらに **`SCEV DOMAINE REGIS FEVRE`（Chablis・2023-11-09）** と **`SAS DOMAINE NATHALIE ET GILLES FEVRE`（Fontenay-près-Chablis・2023-04-14）** を正しく返す。**到達成功であり、Fèvre という綴りも拾える**<br>⚠️ **したがって「2025 年 6 月時点の公式 annuaire に William Fèvre は載っていない」は**言える**。ただし annuaire は**現に有効な認証**の名簿であり、**失効／別名義での掲載／収載漏れ**を排除できない。**「HVE を取ったことがない」とは言えない** |
| 🏢 **bio depuis 2000 / 50 ha** | 📄 🔴 **蔵自身の 2015 年ニュースは逐語「**Depuis **2006**, **deux tiers du domaine** sont cultivés en viticulture biologique**」。→ **年が 2000 と 2006 で食い違い、面積の表現も「50 ha」と「3 分の 2」で違う**<br>🏛 **Agence Bio の `datePremierEngagement` は **2020-07-08**。→ **認証への関与は 2020 年**であって 2000 年でも 2006 年でもない<br>🔴 **矛盾ではない可能性が高い —— 「**pratiques biologiques**（有機的な実践）」は**認証ではない**。しかし**読者には区別がつかない** | 🏛 **Agence Bio API 陽性対照：`?nom=laroche` が 24 件を SIRET つきで返す** |
| 🏢 **biodynamie depuis 2010** | 📄 **蔵の 2015 年ニュースも「**avec une approche biodynamique **depuis 2010**」と書き、**年は一致する**<br>🏛 🔴 **ただし **Demeter / Biodyvin いずれの認証も本書は確認していない**（未照会。→ §Open Questions 4）。蔵の語も `approche biodynamique`（ビオディナミ的アプローチ）であって認証の主張ではない | — |
| 🏢 **conversion bio totale d'ici 2025** | 🏛 **Agence Bio の `productions` は `Raisin de cuve` `Vins de raisin` とも **`etatProduction: AB`（`anneeReferenceControle 2026`）**。→ **2026 年の管理年において「転換中(C)」ではなく AB である**<br>🔴🔴 **しかし同じレコードが **`mixite: "Oui"`** を返す。**同一事業者の中に非有機の生産が併存している** | 🏛 **Ecocert 自社レジストリ（`certificat.ecocert.com/entreprise/B8893684-…`）が `WILLIAM FEVRE` `21 Avenue d'Oberwesel 89800 Chablis` を「Certification Agriculture biologique Europe (EU) 2018/848」として保持。活動 `Agriculteur (production végétale)` `Fabricant & Transformateur`。**Agence Bio API が返した URL 経由で到達しており自己申告ではない** |

### 🔴🔴 したがって本書の立場（OBP 1 行への当てはめ）—— `CDX-76` の発動

🔴 **① `datePremierEngagement 2020-07-08` は 2024 年産より**古い**。したがって「事業者は 2024 年時点で有機認証下にあった」は言える。**
🔴 **② しかし `Champs Royaux` は**買いブドウ**であり、かつ事業者は **`mixite: "Oui"`** である。
**買い付け先が有機認証を持つという証拠は、本書の取得範囲に 1 件も無い**（蔵は買い付け先を公表していない）。**
✅ 🔴 **③ 決定的な確認：`Champs Royaux` のラベル実画像に **AB ロゴ・EU 有機リーフ・`FR-BIO-01` のいずれも刷られていない**。
一方 EU 法上、有機ワインを名乗るならラベル表示は義務である。**
→ 🔴🔴 **判定：**「2024 `Champs Royaux` は有機である」は言ってはならない。**
Leclerc Briant（Batch 20）で買いブドウが生産者単位の主張を壊したのと**同型**である。

### ⚠️ 蔵が農法について公表していないもの（取得範囲）

⚠️ **除草剤／被覆作物／耕起の具体 **0 件** ／ 収量の実測値 **0 件**（🏛 法定は下記）／ 樹齢 **0 件** ／
台木・クローン **0 件** ／ 買い付け先の名前・コミューン・認証状態 **0 件**。**

---

## Winemaking

### ✅ 📄 `Champs Royaux` の醸造（蔵の公式 fiche 逐語・FR）

✅ **`VENDANGES : **Manuelles**`**
✅ **`VINIFICATION :` 「**Utilisation du principe de la **gravité** afin d'éviter tout pompage qui pourrait être préjudiciable
à la qualité du vin. **Pressurage pneumatique de courte durée (1h30 à 2h00)** pour une séparation délicate entre les parties
solide et liquide des raisins. **Débourbage statique très léger** afin de conserver suffisamment de **lies fines** pour que les
fermentations **alcoolique et malolactique** puissent se dérouler **de manière naturelle**. Mise des moûts en **petites cuves
inox**. **5% de la cuvée est vinifiée en fûts de chêne de France (âgés en moyenne de 6 ans)**.**」**
✅ **`ELEVAGE :` 「**10 à 12 mois**, en petites cuves inox pour conserver la fraicheur. **5% de la récolte est élevé en fûts de
chêne de France pendant 5 à 6 mois**.**」**
✅ **`TEMPÉRATURE DE SERVICE : Entre 12°C et 14°C`**

🔴 **→ 接客上いちばん効くのは 3 点：**①**マロラクティック発酵を止めない**（`de manière naturelle`）
②**樽は 5% だけ・しかも平均樽齢 6 年（＝新樽ゼロを意味する）** ③**手摘み**。**

### 🔴 姉妹キュヴェとの差（fiche を機械比較して確定）

| 銘柄 | コード | 果実の出所 | 樽比率 | 熟成 |
|---|---|---|---|---|
| 🔴 **`Chablis Champs Royaux`**（**本行**） | `6CHCRA` | 🔴 **買い（`approvisionnements`）37 ha 分** | **5%** | **10〜12 か月** |
| `Chablis Domaine` | `6CH--D` | ✅ **自社 46,8 ha**（`dans la continuité des Premiers Crus`） | **5〜10%** | **10〜12 か月** |
| `Chablis` | `6CH--A` | ⚠️ **fiche に区画欄が無い**（アペラシオン全体 3 400 ha しか書かない） | ⚠️ 記載なし | **8〜10 か月** |
| `Petit Chablis` | `6PC--A` | ⚠️ 同上（1 030 ha） | ⚠️ 記載なし | **8〜10 か月** |

🔴 **→ 蔵の階層は「**熟成期間**」と「**樽比率**」で刻まれている。`Champs Royaux` は**買いブドウでありながら
`Chablis`（無印）より 2 か月長く熟成され、樽が入る**。**単なる廉価版ではない。**

### 🏛 AOC Chablis 村名クラスの法定条件（在効 cahier des charges 逐語）

🏛 **品種：Chardonnay B のみ ／ 収量 **60 hl/ha**（butoir **75**）※premier cru は 58 / 73 ／
最低天然アルコール度数に対応する糖度 **161 g/L**、最低自然アルコール **10 %**（premier cru は 170 / 10,5%）／
補糖後の総アルコール上限 **13 %**（premier cru 13,5%）／
残糖上限 **3 g/L**（総酸 55,10 meq/L 以上なら 4 g/L）／ **木片の使用は禁止** ／
ラベルに小地名を書く場合は**地籍 lieu-dit に限り、文字高 2 mm 以下**。**

### ⚠️ 蔵が公表していないもの（取得範囲）

⚠️ **ヴィンテージ別データ **0 件** ／ アルコール度数 **0 件** ／ 残糖 **0 件** ／ 総酸・pH **0 件** ／
SO2 **0 件** ／ 酵母（天然／培養）**0 件** ／ 生産本数 **0 件** ／ 澱引き・清澄・濾過 **0 件**。**

---

## Style

✅ **蔵の公式テイスティングノート（`Champs Royaux` fiche 逐語・FR）：
「**Bouquet d'une grande fraîcheur évoluant sur des notes d'**agrumes**, de **fruits à chair blanche** et de **fleurs**.
Frais, souple, il est marqué par des **notes minérales, typiques de l'appellation**.**」**
✅ **EN 版はここに 1 語多い —— 「**with a **very slightly oaky finish**（ごく軽い樽の余韻）**」。
⚠️ 🔴 **FR 版にはこの句が無い**。5% の樽使用に対応する記述が**英語版にだけある**。**

✅ **料理：「**Poissons grillés ou en sauce légère, fruits de mer, huîtres, sushis**」／
**L'ACCORD PARFAIT : Carpaccio de Saint-Jacques**（帆立のカルパッチョ）。**

✅ **土壌の自己記述：「**Marne et calcaire argileux du **Kimméridgien**（Jurassique Supérieur, **-160 à -140 millions d'années**）
… **Riche en minéraux et fossiles d'huîtres** donnant le caractère minéral typique des vins de Chablis**」。**

🔴 **蔵全体のスタイル記述（Didier Séguier の言葉・親会社面）：
「**Notre travail est une ode à la transparence. Nous avons ici choisi une vinification qui laisse parler le sol et le terroir.**」**

---

## Important Cuvées

### 🔍 OBP 行 1 / 1 —— `obp-beverage-2026-08:967f03b045`

| 項目 | 値 |
|---|---|
| 🔍 **セクション** | `FRANCE \| WHITE > BURGUNDY`（p.12） |
| 🔍 **印字** | producer `William Fèvre` ／ wine `'Champs Royaux,' Chablis` ／ vintage **`2024`** ／ **$125** |
| 🔍 **`_parts`** | label **`Champs Royaux`** ／ appellation `chablis` ／ rank **`null`** |
| 🔍 **matcher** | `producer_state: exact` → `producer:domaine-william-fevre`（`confidence 0.9`・理由 `producer_from_wine_prefix`）／ `match_state: unresolved`・`confidence 0.0`・理由 **`producer_has_no_cuvee`** |

#### 🔴 判定

✅ 🔴 **① 銘柄は正しく特定できる。**`Chablis Champs Royaux` は蔵の現行 4 銘柄の Chablis 村名クラスのひとつであり、
親会社の現行頁と蔵の旧サイト `Cahier des vins` の**両方に同名で存在する**。**メニューの表記に瑕疵は無い。**

🏛 ✅ 🔴 **② 印字されているアペラシオンは `Chablis`（村名）で正しい。プルミエ・クリュではない。**
ラベル実読で `APPELLATION CHABLIS CONTRÔLÉE` を確認した。`_parts.rank = null` は**正しい**。
🔴 **`_parts.label = null` の 4 義（`CDX-62`/`CDX-73`）は本行では**問題にならない**——
`_parts.label` は `Champs Royaux` と**正しく埋まっている**。この行で `null` なのは `rank` であり、
その `null` は **`absent`**（プルミエ／グラン・クリュの格付けが実際に存在しない）である。**

🔴 **③ 果実の出所は**買いブドウ**である。**（§Farming / §Winemaking。`Chablis Domaine` と混同してはならない）

🔴🔴 **④ **2024 年のテクニカルシートは存在しない。**
- ✅ **本日 `api-vins.bouchard-pereetfils.com/pdf/william/6CHCRA.en.pdf` を実取得（`CreationDate D:20260807231054`、
  すなわち**昨日オンデマンド生成**された最新版）。**ヴィンテージ欄が無い。**
- 📄 **Internet Archive で回収した FR 版（`6CHCRA_FR.pdf`・2024-08-02 保存・`md5 8fe70d5e8b9e4a64eb92de9a0d2af234`）も
  **ヴィンテージ欄が無い**。
- 📄 **旧サイトのワイン詳細頁（FR/EN 両方）も**ヴィンテージを表示しない**。
- 🏢 **現行の `lafite.com` は **ワイン個別頁を 1 枚も持たない**（`page-sitemap.xml` に `chablis` / `champs` / `royaux` /
  `vin` / `wine` を含む URL が **0 件**。`deguster` 頁は銘柄名の列挙のみで、技術データも PDF リンクも無い）。
🔴 **→ この蔵の fiche は**ヴィンテージ非依存の常設シート**である。**2024 年版は「まだ無い」のではなく「そもそも作られていない」。**
🔒 **2023 年のデータで代用していない。代用できるデータ自体が存在しない。**

⚠️ 🔴 **⑤ ブリーフの問い（潤沢な資源を持つ生産者は**現行ヴィンテージ**のデータを公開するか）への答えは **NO** である。
**DBR (Lafite) という最上位の資源を持つ親会社の下でも、Chablis 村名クラスのヴィンテージ別データは公開されていない。**
それどころか、**買収後にワイン個別頁そのものが消えた**（蔵の独立サイトが 2025 年に畳まれ、
親会社側には銘柄名のリストしか無い）。**資源の量ではなく、公開方針の問題である。**

#### 🔴 canonical への含意

🔍 **本行は canonical に**何も対応しない**。生産者レコードが 0 件だからである。
昇格させる場合、最小限必要なのは：
`producer` = **`William Fèvre`**（ラベル準拠。`Domaine` を付けない）／
`name` = **`Chablis Champs Royaux`**（蔵の表記どおり。カンマもクォートも付けない）／
`appellation` = **`Chablis`（村名・premier cru ではない）**／`grapes` = **`Chardonnay 100%`**／
`region` = `Bourgogne`・`subregion` = `Chablis`／`vintage` = `2024`。
⚠️ **`Champs Royaux` を `climat` / `lieu-dit` / `vineyard` のフィールドに入れてはならない**（§Canonical Conflict ①）。

---

## Staff Notes

### ✅ 言ってよいこと（すべて出典つき）

- ✅ **「シャルドネ 100%、手摘み、圧搾は 1 時間半〜2 時間の空気圧搾。マロラクティック発酵は止めません」**（蔵 fiche 逐語）
- ✅ **「樽は 5% だけ。しかも平均樽齢 6 年のフランス産で、新樽は使いません。ステンレスで 10〜12 か月」**（蔵 fiche 逐語）
- ✅ **「土壌はキンメリジャン。牡蠣の化石を含む泥灰土と石灰質粘土です」**（蔵 fiche 逐語）
- ✅ 🏢 **「William Fèvre は Chablis のグラン・クリュを最も多く所有する生産者です。畑は 70 ha、90 区画」**（親会社逐語）
- ✅ 🏛 **「2024 年 1 月から、シャトー・ラフィット・ロートシルトと同じ Domaines Barons de Rothschild (Lafite) の傘下です」**
  （🏢 親会社の明言＋🏛 登記の 4 階層で裏づけ済み。**この 1 行はこの蔵で最も強い接客材料である**）
- ✅ **「William Fèvre は実在の人物で、1959 年に家族の 7 ha から初収穫を申告しました」**（蔵散文＋🏛 登記に生年 1929 年で実在）
- ✅ **「Champs Royaux は、蔵が選び抜いた買い付け果実 37 ha 分から造る村名シャブリです」**（蔵 fiche 逐語）
- ✅ **「グラス／ボトルの温度は 12〜14℃。帆立のカルパッチョが蔵の推す完璧な組み合わせです」**（蔵 fiche 逐語）

### ⚠️ Must-Not-Say（**言ってはならないこと**）

🔴 **① 「オーガニックです」と言ってはならない。**
事業者 `WILLIAM FEVRE` は 🏛 Ecocert/FR-BIO-01 の有機認証事業者である（`datePremierEngagement 2020-07-08`）。
**しかし `mixite: "Oui"`（非有機生産が併存）であり、`Champs Royaux` は買いブドウであり、
ラベルに AB ロゴも EU 有機リーフも無い。**この 1 本が有機である証拠はゼロである。
✅ 言い換え可：**「蔵自体は有機認証を持っていますが、このキュヴェは買いブドウを含むため、有機表示はありません」**

🔴 **② 「HVE 認証です」と言ってはならない。**
🏢 親会社は「HVE3 depuis 2014」と書くが、📄 蔵自身は「2015 年 2 月に取得」と書き、
🏛 **HVE 公式 annuaire（2025-06-01 版・25,445 行）に `WILLIAM FEVRE` は 0 件**である。
（同 annuaire は Chablis コミューンから 16 件、`DOMAINE REGIS FEVRE` `DOMAINE NATHALIE ET GILLES FEVRE` を正しく返す。）
⚠️ **「取ったことがない」とも言えない。**現在有効な公式名簿に載っていない、という事実だけを扱う。

🔴 **③ 「ビオディナミです」と言ってはならない。**
親会社は `biodynamie depuis 2010 sur tous les Premiers et Grands Crus` と書くが、
**`Champs Royaux` は Premier Cru でも Grand Cru でもなく、しかも買いブドウである。文の主語が違う。**
（Leclerc Briant の `vignoble Maison` と同型の主語すり替えである。）

🔴 **④ 「Champs Royaux という畑（クリマ／リュー・ディ）」と言ってはならない。**
🏛 **INAO の在効 cahier des charges の climat 一覧に無く、AOC Chablis 17 コミューンの地籍 lieux-dits 1,797 件にも無い。**
✅ 言い換え可：**「Champs Royaux は蔵がつけたキュヴェ名です。畑の名前ではありません」**

🔴 **⑤ 「自社畑 37 ヘクタールのワイン」と言ってはならない。**
これは**英語版 fiche の誤訳**（`approvisionnements en raisins` → `DOMAIN SURFACE`）から生まれる誤りである。
自社畑 46,8 ha のシャブリは**別銘柄 `Chablis Domaine`** である。

🔴 **⑥ 「William Fèvre はグロワー（自作農）です」と言ってはならない。**
このボトルに関する限り買い付け果実である。また蔵は同じ AOC 内で自社畑版と買いブドウ版を**別に売っている**。

🔴 **⑦ 「Henriot が売った」「Artémis から買った」と言ってはならない。**
🔒 **本書の取得範囲に、1998 年および 2024 年の**売主名**を書いた一次資料は 1 件も無い。**
言えるのは「2024 年 1 月に DBR (Lafite) が取得した」（親会社の明言）までである。

🔴 **⑧ 「チリの William Fèvre と同じ蔵です」と言ってはならない。**
🏛 **`williamfevre.cl` の登録者は `Exportadora San Luis S.A.`（チリ法人）**であり、関係は確認できていない。

🔴 **⑨ シャブリの他の Fèvre と混同してはならない。**
🏛 **Chablis 周辺には稼働中の Fèvre 系ブドウ栽培者が 7 者いる**（Nathalie et Gilles / Régis / Cécile / Jean / Jacques / Odile）。
**`Domaine Nathalie et Gilles Fèvre` は独立した別の蔵である。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

### ① 🔴 `Champs Royaux` を畑名として扱う設計は誤りである

🔍 matcher の `_parts` は `label: "Champs Royaux"` / `appellation: "chablis"` / `rank: null` と**正しく**分解している。
しかし将来 canonical に昇格させる際、`Champs Royaux` を `vineyard` / `climat` / `lieu_dit` に写すと**規制上の誤りになる**。
🏛 **証拠：INAO 在効 cahier des charges（md5 `9a2f56766dc7854caf2f864fbffe7b5e`）の climat 一覧に無く、
AOC 17 コミューンの地籍 lieux-dits **1,797 件**にも無い（陽性対照つき）。**
→ **`Champs Royaux` は `cuvee_name` にのみ入れてよい。**

### ② ⚠️ producer id `domaine-william-fevre` の文字列は、ラベルにも登記にも存在しない

✅ ラベル＝`WILLIAM FEVRE`（`Domaine` 無し・アクセント無し）／🏛 登記＝`WILLIAM FEVRE`／
🔍 OBP 印字＝`William Fèvre`（`Domaine` 無し）。
`Domaine` を含むのは**蔵の散文と fiche の本文のみ**である。
→ **id は既存で構わないが、表示名（`producer` 欄）は `William Fèvre` にすべきである。**

### ③ 🔴 「canonical にキュヴェが 0 件」の evidence 文言は正確だが、実体の場所を誤らせる

🔍 matcher evidence は逐語「**Domaine William Fèvre に canonical キュヴェが 1 件も無い**」と書く。
これは**正しい**。しかし読み手は「canonical に生産者エントリはあるが空」と理解する。
🔍 **実測では `migration/out/export/` 配下に `producer:domaine-william-fevre` は 1 件も存在しない。**
producer id は `research/store/t-01/shells.json` と `intake/store/t-btg/*.json` にのみ存在する。
→ **evidence は「canonical に生産者が存在するか」と「キュヴェが 0 件か」を区別していない。**
（`CDX-73` と同族の、evidence 文言と実体の乖離。**本書は記録するにとどめ、調査しない。**）

### ④ ⚠️ 生産者数の分母

⚠️ intake の evidence テンプレートが刷る「canonical 384 生産者」は、本日の実測で **383** である（`CDX-69`）。
**384 を引用しない。**

---

## Sources

### ✅ 現行の生産者／親会社発信面（すべて 2026-08-08 取得）

- ✅ `https://www.lafite.com/fr/domaines/william-fevre/`（HTTP 200 via WebFetch。**curl では 403**）
- ✅ `https://www.lafite.com/fr/domaines/william-fevre/lire/` — 250 年 / 1959 / **janvier 2024 取得** / 70 ha・90 区画 /
  Didier Séguier・François Ménin・Pascal Reynaud / HVE3 2014 / bio 2000・50 ha / biodynamie 2010 / 2025 全面転換
- ✅ `https://www.lafite.com/fr/domaines/william-fevre/deguster/` — 全 19 銘柄の名称と Didier Seguier の引用
- ✅ `https://www.lafite.com/fr/domaines/william-fevre/observer/` — ⚠️ **本文が空**（画像リンクのみ）
- ✅ `https://www.lafite.com/fr/domaines/william-fevre/visiter/` — 訪問条件・営業時間・2026-12-18〜2027-01-03 休業
- ✅ `https://www.lafite.com/fr/mentions-legales/` — DBR の法人情報と ToS 全文
- 🏛 `https://www.lafite.com/robots.txt`（`Disallow` **0 件**）／`sitemap_index.xml`／`domaine-sitemap.xml`（272 URL）／
  `page-sitemap.xml`（`william-fevre` のワイン個別頁 **0 件**）
- ✅ 🔴 `https://api-vins.bouchard-pereetfils.com/pdf/william/6CHCRA.en.pdf`
  （**2 557 202 B・1 頁・`md5 a7e7eab86f72dae67ac6a36b453ae14e`・`CreationDate D:20260807231054`**。
  wkhtmltopdf 生成で**テキスト層が空**のため 110 dpi でラスタライズして実読）
- ✅ 🔴 `https://s3-eu-west-1.amazonaws.com/bpfbdd/6a69f34648/4619fc3d5f12b98f570ae3601f5ff3f316fa4374.png`
  （**2350×5928 px** のボトル実画像。ラベル部分を 2 倍拡大して実読）

### 📄 生産者著作だが現行サイトから消えた資料（Internet Archive・2026-08-08 取得）

- 📄 CDX `williamfevre.fr*` **2,233 行**（最古 2006-11-24。HTTP 200 の distinct URL **1,966 件**）
- 📄 CDX `williamfevre.com*` **240 行**（最古 2001-12-01）
- 📄 **fiche PDF 20 件**を `/wp-content/themes/williamfevre/assets/wines/` から実取得（`file` で全件 PDF を確認、md5 記録済み）。
  うち **`20240802123933_6CHCRA_FR.pdf`（`md5 8fe70d5e8b9e4a64eb92de9a0d2af234`）が `Champs Royaux` の FR fiche**
- 📄 `https://www.williamfevre.fr/index/mentions-legales/`（RCS B 379 093 016 / capital 8 700 000 € / Christian Albouy）
- 📄 `https://www.williamfevre.fr/depuis-1959/un-domaine-prestigieux/`（1959 / 7 ha / 51 ha / 15,9 + 15,2）
- 📄 `https://www.williamfevre.fr/depuis-1959/lesprit-william-fevre/`
- 📄 `https://www.williamfevre.fr/de-la-nature-a-loeuvre/au-coeur-de-la-vigne/` ＋ EN `in-the-heart-of-the-vines/`
  （70 ha・90 区画・**HVE 2015 年 2 月**・フッターが `Domaines Barons de Rothschild Lafite`）
- 📄 `https://www.williamfevre.fr/actualites/le-domaine-william-fevre-obtient-la-certification-haute-valeur-environnementale/`
  （2015-05-26・**option A**・`rachat en 1998`・`depuis 2006 deux tiers en bio`・`biodynamique depuis 2010`・
  フッターが **`Maisons & Domaines Henriot`**）
- 📄 `https://www.williamfevre.fr/les-vins/cahier-des-vins/`（全銘柄一覧）
- 📄 `https://www.williamfevre.fr/les-vins/cahier-des-vins/fiche-vin/?v=6CHCRA`（FR）／
  `https://www.williamfevre.fr/en/our-wines/wine-list/wine-description/?v=6CHCRA`（EN）

### 🏛 公的登録簿・規制一次資料（すべて 2026-08-08 取得）

- 🏛 `recherche-entreprises.api.gouv.fr/search?q=william%20fevre`（**37 件**）／
  同 `?q=fevre&departement=89`（**92 件**）／同 `?q=fevre&code_naf=01.21Z`（**2,856 件**）／
  SIREN 個別照会 8 件（`379093016` `954030458` `805105194` `803821925` `824115216` `419839964` `420030256` `378970537` ほか）
- 🏛 **INAO 在効 cahier des charges「CHABLIS」**
  `https://info.agriculture.gouv.fr/boagri/document_administratif-0af98f63-b92a-431b-9640-e1d48b921720/telechargement`
  — **`file` = PDF v1.5・15 頁・`md5 9a2f56766dc7854caf2f864fbffe7b5e`**、
  **本文冒頭で AOC 名 `« CHABLIS »` を実読**（homologué 2023-12-11 / JORF 2023-12-21）
  🔴 **`D-2026-08-08-03` の 2 段チェックは本件で**実際に効いた** —— 同じ検索が返した他の 3 件は
  `file` で PDF と出たうえで**中身が別 AOC**だった：`BOURGOGNE ALIGOTÉ`（21 頁・`md5 d568c8e0…`）、
  `CHAMPAGNE`（26 頁・`md5 9d1de818…`）、`BEAUJOLAIS`（23 頁・`md5 a8b77841…`）。**本文を読まなければ 4 分の 3 で誤る。**
- 🏛 参考取得：**「CHABLIS GRAND CRU」** cahier（`md5 3d894dd1f918429158902b7053263909`・本文で AOC 名を実読）
- 🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?siret=37909301600028`（numeroBio 14512 ほか）
  ／陽性対照 `?nom=laroche`（24 件）
- 🏛 `https://certificat.ecocert.com/entreprise/B8893684-2A26-4DA3-8228-9226FF95FE64`
- 🏛 **DGFiP/etalab 地籍 lieux-dits**
  `https://cadastre.data.gouv.fr/data/etalab-cadastre/latest/geojson/communes/89/<INSEE>/cadastre-<INSEE>-lieux_dits.json.gz`
  — **AOC Chablis 17 コミューン 17/17 が HTTP 200**、distinct 地名 **1,797 件**、`ROYAU` **0 件**。
  コミューン別件数：89034=185 / 89039=88 / **89068=204** / 89081=46 / 89095=98 / 89104=129 / 89112=102 / 89123=103 /
  89168=64 / 89175=45 / 89226=88 / 89227=175 / 89242=101 / 89303=162 / 89315=61 / 89477=54 / 89482=92
- 🏛 `https://geo.api.gouv.fr/communes`（17 コミューンの INSEE コード解決）
- 🏛 **HVE 公式 annuaire** `https://static.data.gouv.fr/resources/annuaire-des-exploitations-certifiees-haute-valeur-environnementale/20250730-125900/annuaire-des-exploitations-hve-juin-2025.csv`
  （**25,445 データ行**・2025-06-01 時点。`WILLIAM FEVRE` **0 件**、`OBERWESEL` **0 件**、
  commune=`CHABLIS` **16 件**、`FEVRE` を含む名 **22 件**）
- 🏛 `https://www.nic.cl/registry/Whois.do?d=williamfevre.cl`（Titular = `Exportadora San Luis S.A.`）

### 🔴 TTB COLA —— **本 run で自分で probe した結果（何も継承していない）**

🔴 **`www.ttb.gov`（本体）は HTTP 200・118,519 B で正常。`ttbonline.gov` も TCP/TLS は成立する。**
🔴 **しかし COLA の 3 アクションすべてが、HTTP 200 を返しながら中身が F5/BIG-IP の JS ボット防御ページ
（`window["bobcmn"]` を含む TSPD インタースティシャル）であった：**

| アクション | 結果 |
|---|---|
| `publicSearchColasBasic.do?action=search`（GET） | **HTTP 200・39,060 B**（フォーム自体は返る） |
| `publicSearchColasBasicProcess.do`（**POST**・brandName=`WILLIAM FEVRE`・期間 2012-01-01〜2026-08-08） | 🔴 **HTTP 200・49,754 B だが TSPD 挑戦ページ。結果行 0。ページ内に **base64 埋め込みの CAPTCHA 画像と CAPTCHA 音声**（`id="captcha_audio"`）を確認** |
| `viewColaDetails.do?action=publicFormDisplay&ttbid=…`（新規セッション） | 🔴 **HTTP 200・43,751 B・TSPD ＋ CAPTCHA** |
| `viewColaDetails.do?action=publicDisplaySearchBasic&ttbid=…`（新規セッション） | 🔴 **HTTP 200・45,843 B・TSPD ＋ CAPTCHA** |

🔒 **CAPTCHA を検出した時点で当該経路を停止した。解決も回避も一切試みていない。**
🔴 **したがって TTB COLA は「取得できなかった（not retrieved）」。「登録が無い（not registered）」ではない。**
🔴🔴 **署名が違う：本バッチの他 2 エージェントが記録した「HTTP 000 / Connection reset by peer」とは**別の失敗形**である。
本 run は**接続は成立し、HTTP 200 が返り、CAPTCHA が提示された**。→ §Confidence 末尾の CODEX 候補。

### 🔴 意図的に取得しなかった URL（理由つき）

- 🔴 **`www.lafite.com` の EN / ES / ZH ミラー（`domaine-sitemap.xml` 上で `william-fevre` を含む残り 15 URL）**
  —— **`CDX-45` への保守側の回避**（下記）。FR 版と 🏢 情報源としては同等であり、**失ったのは翻訳差分の検証だけ**である
  （ただし fiche の FR/EN 差分は §収穫②で別経路から検出済み）
- 🔴 **輸入業者・小売・レビューサイトの URL 一切**（`CDX-27` / Moncuit / Hubert Lamy の前例に従い、
  `Champs Royaux` の年別データを持っていそうな輸入業者頁があっても**取得していない**）。
  🔴 **本件では隔離すべき URL を 1 件も収集していない**ため `IMPORTER_urls_not_ingested.txt` は作成していない
- ⚠️ **`williamfevre.cl`** —— TLS 証明書のホスト名不一致で**接続が成立しなかった**（意図的不取得ではなく到達不能）
- ⚠️ **`data.inpi.fr`（商標）** —— 未照会。前バッチで Cloudflare 403 が実測されているため優先度を下げた

### 🔴🔴 `CDX-45`（ToS が robots.txt より厳しい）—— **本件で再発した。8 バッチ中 4 件目**

🏛 **`www.lafite.com/robots.txt` の `Disallow` は **0 件**（逐語 `User-agent: *` / `Disallow:` / `Sitemap: …`）。**
🏢 **一方 `/fr/mentions-legales/` は逐語 ——
「**Il est **interdit d'utiliser, reproduire, représenter, modifier, adapter, traduire, copier, distribuer**, tout ou partie
du site quel qu'en soit le support**」「**Toute utilisation non expressément autorisée peut engager la responsabilité
civile et/ou pénale**」。さらに外部リンクも「**sans autorisation écrite préalable**」を要すると書く。**
📄 **消えた蔵サイトの `mentions-legales` も同型 ——「**toute représentation ou reproduction, intégrale ou partielle,
qui pourrait être faite sans le consentement de leurs auteurs ou de leurs ayants-droits, est illicite**」
（ただし同頁は「**les photos disponibles dans la galerie photo sont libres de droit à la condition que la mention
William Fèvre soit indiquée**」という**明示的な許諾**も持つ）。**
🔒 **本書は法的解釈を一切行わない。条項をデータとして記録し、`CDX-45` は **Akio 未決**であると述べるにとどめる。**
🔴 **運用上の措置（裁定ではなく保守側への回避）と、その実測コスト：**
**①EN/ES/ZH ミラー 15 頁を取得していない**（コスト：翻訳差分の網羅的検証を放棄）
**②長文の逐語引用を最小限にした**
**③否定的計数はすべて「取得した頁の範囲で」と明示した**
**④`lafite.com` の総頁数は `page-sitemap.xml` を数えず、`domaine-sitemap.xml` の 272 URL のみを分母として扱った。**

---

## Confidence

reached_70: YES
estimated_completeness: 84%
confidence: Medium-High

| レイヤー | 充足 | 根拠 |
|---|---|---|
| **Identity** | **95%** | 🏛 登記で SIRET 粒度まで確定。**親会社 4 階層**を登記で追跡。`CDX-43` を国内 7 者＋チリ 1 者で分離。ラベル実読でブランド表記を確定 |
| **Overview** | **90%** | 🏢 現行面と 📄 旧サイトの 2 経路が 70 ha / 90 区画で一致。全 19 銘柄を 2 経路で一致確認 |
| **History** | **70%** | 創業 1959・7 ha・51 ha は 📄 蔵散文。2024-01 の取得は 🏢＋🏛 で堅い。⚠️ **1998 年の売主が不明**のまま |
| **Location** | **85%** | 住所は 5 経路一致。🏛 AOC 17 コミューンを cahier des charges から確定。⚠️ **区画別 ha が非公開** |
| **Farming** | **80%** | 🏛 Agence Bio・Ecocert・HVE annuaire・地籍の 4 レジストリを**全部陽性対照つき**で照合。親会社の 4 主張のうち 3 つに実測の食い違いを検出 |
| **Winemaking** | **80%** | ✅ 蔵 fiche の逐語で醸造 4 段階を確定。🏛 法定条件も確定。⚠️ **ヴィンテージ別データが構造的に存在しない** |
| **Style** | **75%** | ✅ 蔵の公式ノート（FR/EN 両方）を実読。FR/EN の差分も検出 |
| **Important Cuvées** | **90%** | OBP 1 行を**完全に解決**（銘柄・アペラシオン・果実の出所・法的地位・2024 シート不在の証明） |
| **Staff Notes** | **90%** | Must-Not-Say を **9 項目**、すべて実測根拠つきで確定 |
| **Sources** | **90%** | 全 URL に取得日。不取得 URL と理由も明記 |
| **Open Questions** | **90%** | 5 件、いずれも「何を試して何が返ったか」つき |

### 判定の根拠

🔴 **本ドシエは bar を越える。**理由は、OBP の 1 行について**答えが出ない部分にも証明がついている**ことである：
`Champs Royaux` の法的地位は **1,797 件の地籍走査＋ INAO 本文で不在を証明**し、
2024 年テクニカルシートは **「無い」ではなく「そもそも作られない設計である」ことを 4 経路で証明**した。
所有関係は Bollinger 型の「未確認」に落ちず、**登記の役員連鎖 4 階層で確定**できた。

⚠️ **84% にとどまる理由は 3 つ：**
**①TTB COLA が CAPTCHA で完全に閉じた**（米国ラベル・承認履歴・輸入者名が一切取れていない）
**②1998 年の所有変更の当事者が特定できない**（蔵は `rachat` としか書かない）
**③ヴィンテージ 2024 に固有の事実が 1 つも存在しない**（生産者側が公開していないため、原理的に埋まらない）。

### 🔴 CODEX 候補（**記録のみ。調査していない**）

🔴 **`CDX-46` はエージェント単位・セッション単位で失敗形が違う。**
同一バッチ・同一日に、他 2 エージェントは `ttbonline.gov` で **HTTP 000 / Connection reset by peer** を全アクションで記録し、
本エージェントは **HTTP 200 ＋ F5 TSPD ＋ base64 埋め込み CAPTCHA（画像・音声）** を全アクションで記録した。
**「reset」と「challenge」は同じ防御装置の 2 つの出力である可能性がある**（＝ 前段で落ちるか後段で落ちるかの差）。
🔒 **本書はこれ以上調査しない。**

🔴 **生産者 fiche の配信基盤が、所有交代後も旧親会社のドメインに残っている。**
`Champs Royaux` の公式 fiche は今日なお `api-vins.bouchard-pereetfils.com` が**リクエスト時に生成**しており
（本日取得分の `CreationDate` は 2026-08-07）、ボトル画像も `bpfbdd` S3 バケットにある。
**クローラの「生産者ドメイン一致」判定では、この蔵の一次資料に到達できない。**

---

## Open Questions

1. 🔴 **2024 年ヴィンテージの `Champs Royaux` に固有の事実（アッサンブラージュ比率・アルコール度数・生産本数・
   買い付け先）は、生産者側に存在するか。** 試したこと：✅ 親会社 5 頁（`lire` `observer` `deguster` `visiter` ＋ルート）、
   `page-sitemap.xml`（ワイン個別頁 **0 件**）、✅ `api-vins` の現行 fiche（**ヴィンテージ欄なし**）、
   📄 旧サイトの fiche 20 件と詳細頁 2 件（**全件ヴィンテージ欄なし**）、🏛 TTB COLA（**CAPTCHA で閉鎖**）。
   → **公開されている形跡が無い。蔵に直接照会する以外の経路が本書からは見えない。**

2. ⚠️ **1998 年の `rachat` の当事者は誰か。** 蔵は 2015 年のニュースで `depuis son rachat en 1998` と書くだけで、
   買主名を**一度も書いていない**。🏛 登記は同年に 3 社の新設と siège 事業所開設（1998-08-10）を示すが、
   株主を公開しない。📄 フッターが `Maisons & Domaines Henriot` であった時期（〜2022 年少なくとも）は確認できるが、
   **それが 1998 年に始まったという一次証拠は取れていない。**

3. ⚠️ **HVE は現在も有効か。** 🏛 公式 annuaire（2025-06-01 版・25,445 行）に `WILLIAM FEVRE` は **0 件**である一方、
   🏢 親会社は現在も「HVE3 depuis 2014」と公表している。**失効・別名義・収載漏れのいずれかを区別できていない。**
   （陽性対照は成立：同 annuaire は Chablis の 16 事業体と 2 つの別 Fèvre 家を返す。）

4. ⚠️ **ビオディナミの認証（Demeter / Biodyvin）はあるか。** 本書は**照会していない**。
   親会社の語は `biodynamie`（実践）であって認証の主張ではなく、かつ `Champs Royaux` は
   Premier/Grand Cru でも自社畑でもないため、**本行の判定には影響しない**と判断して優先度を下げた。
   他の OBP 行が同蔵の Premier/Grand Cru を持つ場合は**必須**になる。

5. ⚠️ **`Chablis`（無印・`6CH--A`）と `Chablis Champs Royaux`（`6CHCRA`）はどう違うのか。**
   蔵は 4 つの Chablis 村名銘柄を並べているが、両者の fiche は本文がほぼ同一で、
   違いは **`Champs Royaux` にだけ 37 ha の区画欄がある**ことと **熟成が 10〜12 か月 対 8〜10 か月**であることだけである。
   **市場別の銘柄なのか、品質階層なのかを蔵は説明していない。**
