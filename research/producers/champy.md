# Champy

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `champy` を含むレコードは 0 件である**（全フィールドを JSON 文字列化して大小無視で照合。ヒット 0）。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.maisonchampy.com`。真正性は §Sources で 3 系統照合済み）
> `📄` **同一ドメインの旧版を Internet Archive から復元したもの**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Chablis・Chablis Grand Cru cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ TTB COLA ／ RDAP）
> `🏢` **機関発行者**（BIVB ＝ Bureau Interprofessionnel des Vins de Bourgogne）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**（`obp-beverage-2026-08:2ed873b209` ＝ `source_line_no` 514 ／ `obp-beverage-2026-08:9b3b533690` ＝ `source_line_no` 515）
>
> ---
>
> 🔴 **【Step 0】Internet Archive CDX プローブ —— `D-2026-08-08-09` が要求する「一次発信がかつて存在し回収可能か」の測定**
>
> | ドメイン | 📄 CDX 実測 URL 数 | 期間 | 2023／2024 を跨ぐか | ワイン頁の有無 |
> |---|---|---|---|---|
> | 🔴 **`maisonchampy.com`**（現行） | 🔴 **683**（うち `text/html` **534**） | 🔴 **2018 → 2026**（2018:14 / 2019:40 / 2020:18 / 2021:60 / **2022:235** / **2023:62** / **2024:137** / 2025:113 / 2026:4） | 🔴 **跨ぐ（2023・2024 とも捕捉あり）** | 🔴 **有。アペラシオン別の頁が fr/en 両言語で captured** |
> | 🔴 **`champy.com`**（旧ドメイン・現在 HTTP 応答なし） | 🔴 **922** | 🔴 **2002 → 2025**（2002:75 / 2003:235 / 2005–2008 / **2012:98 / 2013:138 / 2015:161 / 2016:64** / 2017:4 / 2019:1 / 2025:14） | ❌ **跨がない**（2017 以降は実質死んでいる） | 🔴 **有。しかも `…_51-champy-2008.html` `…_389-champy-2013.html` のように **URL にヴィンテージを持つ**キュヴェ頁** |
> | 🔴 **`boutique.maisonchampy.com`**（EC） | 🔴 **338** | **2020 → 2025** | **跨ぐ** | 🔴 **有。`maison-champy-chassagne-montrachet-blanc-2020-0-75-l.html` のようにヴィンテージ入り商品頁** |
> | ❌ **`champy-wines.com`** | ❌ **0** | — | — | ❌ **存在しない** |
>
> 🔴 **合計 1 943 URL。本 Batch 23 で最も豊かな `📄` 層である。**「一度発した声」は大量に在り、かつ回収可能だった。
> 🔴 **決定的なのは 📄 `20220815193405` の `/en/wines` である。これは 2022-08-15 の造り手自身のワイン一覧であり、**現行（2026-08-08 取得）の `/les-vins` と構成が完全に一致する**。すなわち後述の「2 分類」は 2022 → 2026 の間ずっと同一であり、**OBP の 2023 年産と 2024 年産の両方を挟んでいる**。
> ⚠️ **ただし限界がある —— アペラシオン別頁の captured 時点は fr が `20220125`、en が `20220815` で、**2023・2024 年中に取られたワイン頁は 1 枚も無い**。2023／2024 の captures（62＋137）はイベント告知・ニュース・`/en/vineyard?marker=NN` に偏っている。**ヴィンテージ単位の造り手情報は、どの層にも存在しない。**
>
> ---
>
> 🔴 **① 本ドシエの主軸（`CDX-87` の négociant／domaine 分岐）は、**造り手自身が公開している 2 分類**で決着した。**
> ✅ 🔴 **`/les-vins`（および 📄 2022 年版 `/en/wines`）は、レンジを**2 つの見出し**に割っている:**
> ✅ 🔴 **`Nous sommes Vignerons`（英: `We are Winegrowers`）— 19 アペラシオン。全部が Côte de Beaune。**
> ✅ 🔴 **`Notre savoir-faire d'Artisan`（英: `Our Craftsman know-how`）— 13 アペラシオン。Côte de Nuits 中心＋ Chassagne / Puligny / Meursault。**
> 🔴🔴 **`Chassagne-Montrachet`（村名）と `Chassagne-Montrachet Premier Cru Les Chenevottes` は、**後者（Artisan 側）にある**。すなわち OBP の Chassagne-Montrachet 2023 は、造り手自身の分類で**自社栽培側ではない**。**
> ✅ 🔴 **そして造り手は Artisan 側が何であるかを 1 文で説明している —— `la Maison Champy a construit un véritable savoir-faire dans la sélection de pépites issues de crus rares et recherchés en Bourgogne. C'est notamment le cas sur la Côte de Nuits où elle bénéficie de partenariats pluriannuels de longue date qui lui permettent de suivre tout au long de l'année le travail réalisé dans les vignes jusqu'aux vendanges et de prendre le relais sur la vinification et sur l'élevage.`**
> 🔴 **＝「複数年契約の栽培パートナーから買い、収穫までは畑を見に行き、**醸造と熟成から自分が引き継ぐ**」。これがネゴス側の実務の、造り手自身による記述である。**
> ⚠️ 🔴 **ここから先は言えない —— 造り手はこの説明に `notamment sur la Côte de Nuits`（とりわけコート・ド・ニュイで）と限定を付けており、**`Chassagne-Montrachet` について個別に「買いブドウである」とは 1 語も書いていない**。分類は確定、個別のワインの調達形態は**造り手が明言していない**。** → §Open Questions 1
>
> 🔴 **② `Chablis` は造り手のどの層にも存在しない。しかし「Champy の Chablis は無い」は**誤り**である —— 🏛 TTB COLA が在ることを証明した。**
> 🔴 **不在の測定（すべて実測）: ✅ 現行サイト `/en/chablis` → **HTTP 404**。✅ EC `boutique.maisonchampy.com/chablis.html` → **HTTP 404**。📄 CDX 1 943 URL 中 `chablis` を含む URL **0 本**。🏢 BIVB fiche の「Appellations produced by the estate」20 件に **Chablis 無し**。**
> 🔴🔴 **ところが 🏛 TTB COLA は逆を返した。ブランド名 `MAISON CHAMPY` で 279 件、うち `25171001000018`（承認 **2025-06-26**、TABLE WHITE WINE、輸入者 `NY-I-15210 MASSANOIS IMPORTS`）の添付ファイル名が **`Chablis_FL.JPG` / `Chablis_BL.JPG` / `Chablis_Neck.JPG`** である。**村名 Chablis のラベルが、2025 年 6 月に米国で承認されている。**
> 🔴🔴 **さらに `20219001000025`（承認 2020-08-10）の添付ファイル名は **`Maison Champy 2008 Les Preuses White Chablis Grand Cru Front.jpg`**。ラベル画像 1 枚を実体取得して読んだ（§Sources、md5 記載）。ラベルは **`DEPUIS 1720` / `CHAMPY` / `CHABLIS GRAND CRU` / `APPELLATION CHABLIS GRAND CRU CONTRÔLÉE` / `Les Preuses` / `13% vol.` / `GRAND VIN DE BOURGOGNE` / `MIS EN BOUTEILLE PAR CHAMPY À BEAUNE, CÔTE D'OR - FRANCE`** と刷る。**
> 🔴🔴 **`MIS EN BOUTEILLE PAR CHAMPY À BEAUNE` —— `à la propriété` でも `au domaine` でもない。**ネゴスの瓶詰め表示が、造り手のラベルに現に印字されている。**
>
> 🔴 **③ その表示が合法である理由を、🏛 法令が明示している（本ドシエの法的キーストーン）。**
> 🏛 **AOC Chablis の cahier des charges（2023-12-11 homologué）`IV. 3° Aire de proximité immédiate`: `définie par dérogation pour la vinification et l'élaboration des vins, est constituée par le territoire des communes suivantes : - Département de la Côte-d'Or : … **Beaune** …`**
> 🔴 **すなわち「ボーヌの家が Chablis を醸造・熟成・瓶詰めする」ことは**法令が名指しで認めた例外**である。一方、`récolte des raisins` は Yonne 県の 17 コミューンに限定されている。**
> 🔴 **したがって: Champy が Chablis を造ることは可能、しかし **ブドウは Yonne 県産でなければならない**。🏢 BIVB は Champy の自社畑を `21 hectares … on the Côte de Beaune` と書き、🏛 Agence Bio の `SCEV DOMAINE CHAMPY` の活動地はすべて Beaune（INSEE commune `21054`）である。**Champy は Chablis に畑を持たない蓋然性が極めて高く、Chablis は買いブドウ／買いワインである。**
> ⚠️ **「極めて高い」であって「証明済み」ではない。BIVB も Agence Bio も**区画登記ではない**。Yonne 県に区画を持たないことを直接証明する一次資料には到達していない。** → §Open Questions 2
>
> 🔴 **④ 所有者は造り手自身が書いている。そして登記が裏づける。**
> ✅ 🔴 **`/3-siecles-dhistoire` の年表 `2016` の項: `Maison Champy intègre AdVini (octobre).`**（HTML 構造上、`dateAnnee = 2016` と `dateDesc` が同一 `section` に入ることを確認済み）
> ✅ 🔴 **`/lequipe`: `JEAN-BAPTISTE MOUTON, Directeur Général … qu'il préside aux destinées depuis 2023, tout comme le Domaine Laroche à Chablis.`**（＝ **同一人物が Chablis の Domaine Laroche も率いている**と造り手自身が書く）
> ✅ **サイトのフッタは全頁で `Domaine Laroche` と `AdVini` へ外部リンクする（`https://www.larochewines.com/fr` ／ `http://www.advini.com/en/`）。**📄 **2022 年版のフッタにも同じ 2 リンクがある。**
> 🔴 🏛 **登記の裏づけ: `CHAMPY`(SIREN 328221874) の `Président de SAS` は **`LECCIA ANTOINE`（生年月 `1966-06`）**。同じ **氏名かつ同じ生年月** の人物が `ADVINI PATRIMOINE`(SIREN 339635104) の `Gérant` であり、同社の他の associé は `ADVINI`(896520038) と `SAS OGIER`(572621035) である。**
> 🔴 🏛 **`JEAN-BAPTISTE LUC ALEXANDRE MOUTON`（1973-05）は `CHAMPY` の `Directeur Général` として登記されており、✅ サイトの記述と一致する。**
> ⚠️ 🔴 **ここから先は言えない —— フランスの企業登記 API は**株主を公表しない**。上記が確立するのは「同一の自然人が両社の代表者である」「造り手自身が 2016 年 10 月の AdVini 統合を公表している」までであり、**持株比率も支配の法形式も本 run では取れていない**。** → §Open Questions 3
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① `Chassagne-Montrachet` の cahier des charges は本 run で取得できなかった。**検索が返した候補は `COTEAUX BOURGUIGNONS` の decoy だった（§Location）。Chassagne の法令規定は本書に 1 行も入っていない。**
> 🔴 **② `CDX-86` の直撃 —— ラベル画像は本 session で **1 枚しか取得していない**。そのため、OBP の当該ワイン（村名 `Chablis`、COLA `25171001000018`）の**ラベル実物は読めていない**。読めていれば「mis en bouteille par …」の文字列で調達形態が 1 秒で確定した。**測定された損失である。** → §Open Questions 4
> ⚠️ **③ 2 つの決定的な COLA（`25171001000018` Chablis ／ `26205001000397` Chassagne-Montrachet）は、いずれも **`Wine Vintage` 欄が空**である。COLA からヴィンテージを縛れない。**
> ⚠️ **④ 自社畑 21 ha の**内訳（アペラシオン別の ha）**はどの層からも取れていない。`DOMAINE LALEURE-PIOT` の面積も不明。**
> ⚠️ **⑤ 2023／2024 の分析値（度数・収量・収穫日・樽構成）は造り手・機関・登記のいずれにも無い。**近接ヴィンテージで代用していない。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Champy`**（`producer_heading` / `producer_or_brand`、2 行とも同一）＋ `classification_text` = `Chablis` / `Chassagne-Montrachet`。**`product_name` は空**。`_parts.label` は 2 行とも `null` |
| **公式表記** | ✅ **`Maison Champy`**（サイト全体・`mentions-legales` の発行者名）／ ✅ **`la plus ancienne maison de Bourgogne`** を自称 |
| 🔴 **ラベル実物の文字列**（実体取得・`file` で JPEG 検証・md5 記録済み） | 🔴 **`DEPUIS 1720`（上部）／ `CHAMPY`（ブランド行・青の菱形マーク付）／ `CHABLIS GRAND CRU` ／ `APPELLATION CHABLIS GRAND CRU CONTRÔLÉE` ／ `Les Preuses`（筆記体）／ `13% vol.` ／ `750 ml` ／ `GRAND VIN DE BOURGOGNE`（帯）／ `CONTAINS SULPHITES` ／ 🔴 **`MIS EN BOUTEILLE PAR CHAMPY À BEAUNE, CÔTE D'OR - FRANCE`** ／ `PRODUCE OF FRANCE`**<br>🔴 **ブランド行は `CHAMPY` 単独である。`Maison Champy` でも `Domaine Champy` でもない。**OBP の印字 `Champy` はラベルのブランド行と完全一致する** |
| 🔴 **法人①（🏛 公的登録・ネゴス）** | 🔴 🏛 **`CHAMPY`（`nom_commercial: GRENIER ROUSSEAU`）／ SIREN `328221874` ／ `nature_juridique 5710`（SAS）／ TVA `FR10328221874`**<br>🔴 🏛 **siège SIRET `32822187400022` ＝ `3 RUE DU GRENIER A SEL 21200 BEAUNE`（commune INSEE `21054`、`47.02474, 4.84075`）、**siège の NAF は `46.34Z`（飲料卸＝ネゴス）**<br>⚠️ 🔴 **企業レベルの `activite_principale` は `64.20Z`（持株会社）で、siège 事業所の `46.34Z` と食い違う。**NAF で screen してはならない（`CDX-95`）**<br>🏛 **`date_creation 1983-09-17` ／ siège 事業所 `date_creation 1992-02-14` ／ `date_debut_activite 2013-10-01` ／ `etat_administratif: A` ／ `nombre_etablissements: 5`（開設中 4）／ `tranche_effectif_salarie: 11`（2023 年基準）／ `liste_idcc: ["0493"]` ／ `est_bio: true`（`liste_id_bio: [107855]`）／ 🔴 **`est_patrimoine_vivant: true`（EPV ラベル）**<br>🔴 **`finances 2024`: `ca 3 600 943` ／ `resultat_net −955 529`**<br>⚠️ 🔴 **`categorie_entreprise: ETI`（2023）。CA 3.6 M€・従業員区分 11 の単独企業が ETI に分類されることは通常ない。**企業グループの一部として profilage されていることを示唆する**が、これは指標であって証明ではない** |
| 🔴 **法人②（🏛 公的登録・営農）** | 🔴 🏛 **`DOMAINE CHAMPY` ／ SIREN `403578974` ／ `nature_juridique 6597` ／ NAF `01.21Z`（ブドウ栽培）／ TVA `FR06403578974`**<br>🏛 **siège SIRET `40357897400012` ＝ 同一住所 `3 RUE DU GRENIER A SEL 21200 BEAUNE` ／ `date_creation 1996-01-23` ／ `date_debut_activite 2008-01-01` ／ `etat_administratif: A` ／ `tranche_effectif_salarie: 03` ／ `liste_idcc: ["8262"]` ／ `est_bio: true`（`liste_id_bio: [107856]`）**<br>🔴🔴 **`dirigeants` は**法人 1 者のみ** —— `CHAMPY`(SIREN 328221874)、資格 `Gérant et associé indéfiniment responsable`。**すなわちネゴス法人が営農法人を無限責任で支配している。これが négociant／domaine の支配関係の登記上の姿である** |
| 🔴 **法人③（🏛 公的登録・第 2 の営農）** | 🔴 🏛 **`DOMAINE LALEURE-PIOT` ／ SIREN `802792960` ／ `nature_juridique 6597` ／ NAF `01.21Z` ／ 同一住所 `3 RUE DU GRENIER A SEL 21200 BEAUNE` ／ `date_creation 2014-06-01` ／ `etat_administratif: A`**<br>🔴 **`dirigeants`: `BAZAS DIMITRIOS`（1964-02、`Gérant et associé indéfiniment responsable`）＋ 法人 2 者 `CHAMPY`(328221874) と `DOMAINE CHAMPY`(403578974)（いずれも `Autre`）**<br>🔴 **＝ Champy 系が支配する**もう 1 つの exploitation**。Pernand-Vergelesses の 1er cru 群（Île des Vergelesses / Les Fichots / En Caradeux / Les Vergelesses）が ✅ サイトの `Nous sommes Vignerons` 側に並ぶことと形が符合する**<br>⚠️ **符合であって、造り手も登記も「Laleure-Piot の畑が Champy の Pernand を供給する」とは 1 語も書いていない** |
| 🔴 **消滅した法人（🏛 公的登録）** | 🔴 🏛 **`SA CHAMPY` ／ SIREN `378818348` ／ NAF `51.3J` ／ `5 RUE DU GRENIER A SEL 21200 BEAUNE` ／ `date_creation 1990-07-16` ／ 🔴 **`etat_administratif: C`・`date_fermeture 2006-06-30`****<br>🔴 🏛 **`CHAMPY HOLDING` ／ SIREN `520720723` ／ NAF `64.20Z` ／ `3 RUE DU GRENIER A SEL 21200 BEAUNE` ／ `date_creation 2010-03-01` ／ 🔴 **`etat_administratif: C`・`date_fermeture 2014-06-30`****<br>🔴 **`CHAMPY HOLDING` の閉鎖（2014-06-30）と `DOMAINE LALEURE-PIOT` の設立（2014-06-01）が同月である。**⚠️ **理由を述べる一次資料には到達していない。断定しない** |
| 🔴 **役員（🏛 登録・現行）** | 🏛 **`LECCIA ANTOINE`（1966-06）— `Président de SAS`（`CHAMPY`）**<br>🏛 **`MOUTON JEAN-BAPTISTE LUC ALEXANDRE`（1973-05）— `Directeur Général`（`CHAMPY`）**<br>🏛 **`BAZAS DIMITRIOS`（1964-02）— `Gérant`（`DOMAINE LALEURE-PIOT`）。**🏛 **Agence Bio は `DOMAINE CHAMPY` の `gerant` を `M. BAZAS Dimitri` と記録する（同一人物の別表記）** |
| **ドメイン** | ✅ **`www.maisonchampy.com`**（🏛 RDAP `registration 2016-12-23`、Gandi NS、Drupal 9／LiteSpeed）<br>✅ **`boutique.maisonchampy.com`**（EC・Magento）<br>⚠️ 🔴 **`champy.com`**（🏛 RDAP `registration 1997-10-24`、OVH NS、**現在 HTTP 接続不能**）＝ **旧公式ドメイン。登録は生きているが web は死んでいる** |
| **canonical id** | 🔴 **0 件**（§Canonical Conflict） |
| **store 層 shell** | 🔍 **5 shell。producer 1（`rs:pro:635eaa90cdc0c3a7`）＋ product 2（`rs:pro:44c688495deb2f39` = Chablis / `rs:pro:4c1ae5539dc74c7a` = Chassagne）＋ release 2（`rs:rel:641d0dec29c06a92` / `rs:rel:0362758761c710c1`）。全 shell が `status: research_pending`・`published: false`・`identity_basis: source_exact`**<br>🔴 **producer shell は 1 つで、2 行を正しく 1 生産者に束ねている** |

### 🔴 🏛 6 法人の役割分担 —— **登記だけで読み取れる範囲**

🏛 **`3 rue du Grenier à Sel, 21200 Beaune`（および隣接する 5 番地）に、現行 3 法人＋消滅 2 法人が同居している:**

| 法人 | 🏛 SIREN | NAF | 設立 | 状態 | 読み取れること |
|---|---|---|---|---|---|
| 🔴 **`CHAMPY`（SAS）** | **328221874** | 🔴 **siège `46.34Z`／企業 `64.20Z`** | **1983-09-17** | **A** | 🔴 **ネゴス本体。他 2 社の支配者。EPV ラベル保持。Président = Leccia、DG = Mouton** |
| 🔴 **`DOMAINE CHAMPY`** | **403578974** | 🔴 **`01.21Z`** | **1996-01-23** | **A** | 🔴 **営農主体。Gérant は**法人 `CHAMPY` 単独**（無限責任）** |
| 🔴 **`DOMAINE LALEURE-PIOT`** | **802792960** | 🔴 **`01.21Z`** | **2014-06-01** | **A** | 🔴 **第 2 の営農主体。Gérant = Bazas、associé に `CHAMPY` と `DOMAINE CHAMPY` の両法人** |
| ❌ **`SA CHAMPY`** | **378818348** | **51.3J** | **1990-07-16** | 🔴 **C（2006-06-30 閉鎖）** | **旧ネゴス法人。現行の法人格ではない** |
| ❌ **`CHAMPY HOLDING`** | **520720723** | **64.20Z** | **2010-03-01** | 🔴 **C（2014-06-30 閉鎖）** | 🔴 **持株会社。2014 年 6 月に閉鎖** |

🔴 **この表が本ドシエの主軸に対して与える答え —— **Champy は「ネゴスでもあり、ドメーヌでもある」のではない。**「1 つのネゴス法人（`CHAMPY` SAS）が、2 つの営農法人（`DOMAINE CHAMPY` / `DOMAINE LALEURE-PIOT`）を支配している」**という縦の構造である。**
🔴 **🏛 Agence Bio がこの分業を独立に確認する（`CDX-85` に従い SIRET で照会）:**

| 🏛 SIRET | 法人 | `activites` | `productions` |
|---|---|---|---|
| 🔴 **32822187400022** | 🔴 **`SAS CHAMPY - MAISON CHAMPY`** | 🔴 **`Préparation`, `Stockage`** | 🔴 **`Vins de raisin`** |
| 🔴 **40357897400012** | 🔴 **`SCEV DOMAINE CHAMPY`** | 🔴 **`Production`** | 🔴 **`Raisin de cuve`** |

🔴 **＝ ネゴス法人は「ワインを**調製・保管**する」、営農法人は「**醸造用ブドウを生産**する」。国の有機登録簿が、négoce／exploitation の分業を業務区分として刻んでいる。名前でも NAF でもなく、**申告された活動内容**で分岐が読める。**

### ⚠️ 🔴 同名・近名の別事業者（`CDX-43` / `CDX-87`）—— **`Champy` は姓としてありふれている**

🏛 **企業登録の `Champy` は `total_results: 1 232`。うち Beaune（21200）に関係するのは上表の 5 法人のみ。**

| 🏛 SIREN | 名称 | 住所 | NAF | 判定 |
|---|---|---|---|---|
| 🔴 **328221874 / 403578974 / 802792960** | 🔴 **Champy 系 3 法人** | 🔴 **21200 BEAUNE** | 🔴 **46.34Z / 01.21Z / 01.21Z** | 🔴 **本ドシエの対象** |
| ❌ **830717294** | **FLORENCE CHAMPY** | **51530 MANCY** | **01.21Z** | ❌ **マルヌ県（シャンパーニュ）のブドウ栽培者。ワイン業だが無関係** |
| ❌ **431115427** | **ODILE CHAMPY** | **21220 BROCHON** | **01.11Z** | ⚠️ 🔴 **コート・ドール県 Brochon（Gevrey-Chambertin の隣）。**同じ県の農業者**。NAF は穀物。混同注意** |
| ❌ **497501692** | **BAILLY-CHAMPY** | **77000 MELUN** | **01.11Z** | ❌ **無関係** |
| ❌ **421581372** | **CAVE DE CHAMPY** | **54210 SAINT-NICOLAS-DE-PORT** | **46.19B** | ⚠️ 🔴 **「CAVE DE CHAMPY」という酒類関連の商号。ムルト＝エ＝モゼル県。**名前だけで採ると直撃する** |
| ❌ **530640945 / 909070666 / 478993108 / 484801832 ほか** | **CHAMPY（各地）** | **22730 / 93160 / 94500 / 94550 ほか** | **68.20A / 52.4C / 46.19B ほか** | ❌ **姓・地名としての同名。ワインと無関係** |

🔴🔴 **機関発行者の層にも同名の罠がある —— 🏢 BIVB の sitemap には Champy の fiche が **2 本** ある:**

| 🏢 BIVB fiche | 実体 | 判定 |
|---|---|---|
| 🔴 ✅ **`champy-beaune-21200,2507,9363.html`**（`id=VINBOU000020018 8`） | 🔴 **`Maison Champy` / `5, rue du grenier à sel, 21200 BEAUNE`** | 🔴 **本ドシエの対象** |
| 🔴 ❌ **`champy-boris-nantoux-21190,2507,9363.html`**（`id=VINBFC000V50LUND`） | 🔴 **`Champy Boris` / `21190 Nantoux`** | 🔴 ❌ **コート・ド・ボーヌ（Nantoux）の**別の生産者**。姓が Champy。**同じ県・同じ機関の同じ名簿の中で分岐している** |

🔴 **🏛 HVE 公式 annuaire にも 3 件の同名がある: `EARL DE LA VOGE`（88220、住所が `7 rue du docteur CHAMPY`）／ `LA MAISON CARDINALE`（33300、住所が `48 Chemin de Champy`）／ 🔴 **`SCEV POMPON CHAMPY`（51700 FESTIGNY、`Viticulture`、2024-04-26）＝ シャンパーニュの実在のブドウ栽培者**。**
🔴 **すなわち `Champy` は、企業登記・機関名簿・農業認証簿の**3 層すべてで**分岐する。`_collision_risk: LOW` はこの実測と整合しない。** → §Canonical Conflict ②

---

## Overview

✅ 🔴 **Maison Champy はブルゴーニュ・ボーヌ市街の中心、`rue du Grenier à Sel` にある négociant-éleveur であり、同時に 2 つの営農法人を通じて自社畑を持つ。造り手は自らを `la plus ancienne maison de Bourgogne`（ブルゴーニュ最古のワイン商）と称し、創業年を **1720** とする。**🔴 **ラベルにも `DEPUIS 1720` が刷られている（実物確認済み）。**🏢 **BIVB も独立に `Founded in 1720, Maison Champy is the oldest wine house in Burgundy` と書く。**

✅ **造り手が自分の言葉で述べる構え（原文）:**

- ✅ 🔴 **`Propriétaire de 21 hectares de vignes sur la Côte de Beaune, notamment à Pernand-Vergelesses, la Maison Champy exploite une grande partie de ses vignes en Agriculture biologique afin de préserver et magnifier le parcellaire de ses terroirs d'exception.`**
- ✅ **`L'engagement de la Maison Champy est dédié à une viticulture de précision.`**
- ✅ 🔴 **`Forte de trois siècles d'Histoire et d'Expérience, la Maison Champy a construit un véritable savoir-faire dans la sélection de pépites issues de crus rares et recherchés en Bourgogne.`**
- ✅ 🔴 **`… elle bénéficie de partenariats pluriannuels de longue date qui lui permettent de suivre tout au long de l'année le travail réalisé dans les vignes jusqu'aux vendanges et de prendre le relais sur la vinification et sur l'élevage.`**
- ✅ 🔴 **`Il s'agit d'un travail à l'échelle « haute couture », avec des élevages longs (pouvant aller jusqu'à 16 mois) qui n'excèdent pas 2 pièces par vin en moyenne.`**
- ✅ **`Vosne-Romanée, Gevrey-Chambertin, Clos Vougeot Grand cru, Echezeaux Grand Cru, Charmes-Chambertin, Mazis Chambertin ... Quelques-uns des grands noms qu'élève avec soin la Maison Champy dans ses caves historiques en plein cœur de Beaune.`**

🔴 **本メゾンの核は「2 つの顔を、造り手自身が分けて表示していること」である。**🔴 **`Nous sommes Vignerons`（自社 21 ha、Côte de Beaune、Pernand-Vergelesses 中心）と `Notre savoir-faire d'Artisan`（買い付け＋醸造・熟成、Côte de Nuits 中心）。**この 2 分類は 📄 2022 年の archive と ✅ 2026 年の現行サイトで一致しており、OBP の 2 ヴィンテージを挟んで安定している。**

🏢 **BIVB fiche が公表する規模と輸出先:**

| 項目 | 🏢 BIVB（公式 fiche） |
|---|---|
| 🔴 **自社畑** | 🔴 **`Champy owns 21 hectares of vineyards on the Côte de Beaune, particularly around Pernand-Vergelesses, and a large proportion of its vines are farmed organically.`** |
| 🔴 **生産アペラシオン数** | 🔴 **20**（下表・§Important Cuvées） |
| **住所** | **`5, rue du grenier à sel, 21200 BEAUNE`**（🏛 INSEE siège は `3 rue…`。**3 番地と 5 番地の両方が使われている**。🏛 Agence Bio は `3-5 rue du grenier à Sel` と書く） |
| **サイト** | **`http://www.maisonchampy.com`** |
| **区分** | ⚠️ 🔴 **`Viticulteur`（栽培者）と表示される。**しかし fiche 末尾は `A complete list of négociants` への導線も持ち、掲載アペラシオンには自社畑のない Côte de Nuits の Grands Crus が含まれる。**BIVB の区分表示を「ネゴスではない」の根拠にしてはならない** |
| 🔴 **輸出先（22 か国）** | 🔴 **`Singapore, Australia, Czech Republic, Germany, Belgium, United States, Japan, Netherlands, United Kingdom, Switzerland, Canada, Denmark, Luxembourg, Russia, Hong Kong, China, Monaco, Norway, United Arab Emirates, Sweden, Lebanon, Mexico`** |
| **近隣** | **`170 m, Maison Bouchard Père et Fils` / `250 m, Maison Patriarche` / `260 m, La maison Jaffelin`（ボーヌのネゴス街の中） |

🔍 **THÉSEUS における状態は「完全な不在」である。canonical は `champy` という文字列を 1 度も持たず（928 件全走査）、matcher の `mapping.json`（768 行）にも 1 行も無い。**⚠️ **一方 store 層 `shells.json`（1 047 shell）には 5 shell が立っている。**store には在って matcher には無い**という非対称がある。** → §Canonical Conflict ④

---

## History

🔴 **本節は造り手の年表頁 `/3-siecles-dhistoire`（✅）を骨格とし、🏛 登記の設立・閉鎖日と 🏛 RDAP のドメイン登録日で補強した。**⚠️ **第三者の歴史記述は採用していない（Wikipedia は開いていない）。**
⚠️ 🔴 **年表頁は左右交互レイアウトで、年と本文が視覚的にずれる。**HTML の `<div class="section date dateNN">` 単位で `dateAnnee` と `dateDesc` の対応を確認したうえで採録した**（例: `2016` と `Maison Champy intègre AdVini (octobre).` が同一 section 内にあることを実測）。**

- ✅ 🔴 **1720 年 —— 創業。**✅ **`Date de création de la Maison Champy, la plus ancienne maison de Bourgogne.`**🏢 **BIVB も `Founded in 1720` と独立に書く。**🔴 **ラベルの `DEPUIS 1720` とも一致（3 系統一致）。**
- ✅ **1770 年 —— 創業 50 周年。`autour de son expertise sur la tonnellerie et de son activité de négoce en vin.`**（🔴 **樽づくりとワイン**商**が原点であると造り手自身が書いている**）
- ✅ **1779 年 —— `La famille Champy commence à rechercher des terres à acquérir autour de Beaune … et elle y parviendra lors de la Révolution française.`**（＝ **畑の取得はフランス革命期**）
- ✅ **1812 年 —— `Acquisition par soumission cachetée de la quasi-totalité de la récolte des Hospices.`**
- ✅ 🔴 **1866 年 —— Louis Pasteur が `ÉTUDES SUR LE VIN` を刊行。協力したボーヌのネゴスの 1 人が `CLAUDE CHAMPY`（4 代目）。**✅ **別頁は `En 1865, après avoir mené plusieurs recherches et expérimentations au sein de la Maison Champy, Pasteur dépose un brevet pour un procédé de conservation du vin par chauffage` と書く。**⚠️ **これは造り手の自己記述であり、本 run では第三者の一次資料で裏を取っていない。**
- ✅ **1883 年 —— アムステルダム国際植民地博覧会で金賞（`Maison Champy Père & Cie`）。**
- ✅ 🔴 **1889 / 1890 年 —— パリ万博で金賞。`Construction de la cuverie de style Eiffel de la Maison Champy Père & Cie`。**✅ **`Une cuverie, des chais et des caves de style Eiffel sont construites en 1890, dans la continuité des bâtiments de la rue du Grenier à Sel`。**
- ✅ **1890 年 —— `fait partie des plus importants exportateurs de vins vers New York`。**
- ✅ **1891 年 —— モスクワ・ウィーンでの受賞。1900 年パリ万博で自社パビリオン。1904 年セントルイス万博で金賞。1910 年ブリュッセル万博で Grand Prix。**
- ✅ **1904 年 —— 6 代目 `ALEXANDRE JOSSERAND` が `COMITÉ DE DÉFENSE DU VIN DE BOURGOGNE` の創設メンバー（2 月 22 日）。**（🔴 **姓が Champy から Josserand に変わっている。家系は男系直系ではない**）
- ✅ **1912 年 —— `Le vignoble de la Maison compte près de 87% DE VIGNES DE CRUS.`**
- ✅ **1938 年 —— アペラシオン別収穫量の記録（Savigny-Dominaudes 1 816 kg ／ Beaune-Avaux 4 071 kg ／ Clos de Vougeot 3 050 kg）。**
- ✅ **1954 / 1957 / 1965 / 1979 年 —— 見学受け入れ開始、Clos Vougeot 1952 のヴァチカン献上、欧州向け増産、農業サロン出品。**
- ✅ 🔴 **1990 年 —— `PIERRE MEURGEY prend la direction générale de la Maison Champy Père & Cie et modernise l'outil de travail.`**
- 🏛 **1990-07-16 —— `SA CHAMPY`(378818348) 設立（登記）。**🔴 **✅ の「1990 年に Meurgey が総支配人に」と同年である。**⚠️ **両者を結ぶ一次資料には到達していない。**
- 🏛 **1992-02-14 —— `CHAMPY`(328221874) の siège 事業所の設立日（登記）。**⚠️ **企業自体の `date_creation` は 1983-09-17 で 9 年ずれる。**
- 🏛 **1996-01-23 —— `DOMAINE CHAMPY`(403578974) 設立（登記）。**🔴 **＝ ネゴスの傘下に**営農法人が初めて立つ**のがこの年である。**
- 🏛 **2006-06-30 —— `SA CHAMPY`(378818348) 閉鎖（登記）。**
- 🏛 🔴 **2007-10-24 —— `DOMAINE CHAMPY` の有機認証 engagement（Agence Bio、FR-BIO-10 / Bureau Veritas）。**
- ✅ 🔴 **2005 年 —— `La Maison Champy débute sa conversion à L'AGRICULTURE BIODYNAMIQUE sur quelques parcelles.`**⚠️ 🔴 **造り手は「ビオディナミ」と書くが、🏛 Agence Bio に記録されているのは **AB（有機）** の engagement のみで、Demeter / Biodyvin は本 run で照会していない。** → §Farming
- 🏛 🔴 **2009-12-30 —— `CHAMPY`(SAS) 側の有機認証 engagement（Agence Bio）。**🔴 **営農側（2007）より 2 年遅い。ネゴスは `Préparation / Stockage` の認証なので、順序として自然である。**
- ✅ **2010 年 —— 1890 年の建物群が `MONUMENTS HISTORIQUES` に登録（Drac、9 月 15 日）。**
- 🏛 **2010-03-01 —— `CHAMPY HOLDING`(520720723) 設立（登記）。**
- 🏛 **2013-10-01 —— `CHAMPY` siège 事業所の `date_debut_activite`（登記）。**
- 🏛 🔴 **2014-06-01 —— `DOMAINE LALEURE-PIOT`(802792960) 設立（登記）。**🏛 🔴 **2014-06-30 —— `CHAMPY HOLDING` 閉鎖（登記）。同じ月である。**⚠️ **理由は不明。** → §Open Questions 5
- ✅ 🔴🔴 **2016 年 10 月 —— `Maison Champy intègre AdVini (octobre).`**
- 🏛 🔴 **2016-12-23 —— `maisonchampy.com` のドメイン登録（RDAP、Gandi）。**🔴 **AdVini 統合の 2 か月後である。**
- 📄 🔴 **2016–2017 年 —— 旧ドメイン `champy.com` の archive 捕捉が崩落する（2015:161 → 2016:64 → 2017:4 → 2019:1）。**🔴 **すなわち「造り手の声の器」が旧ドメインから新ドメインへ移った時期が、✅ 年表・🏛 RDAP・📄 archive の**3 層で 2016 年後半に収束する**。**
- ✅ **2017 年 —— Hospices de Beaune の正面に新しい試飲空間を開設。2018 年 —— ロゴと外装を創業期の意匠に戻す／史跡の改修着手（2019 年に 360° 見学路）。**
- ✅ 🔴 **2023 年 —— `JEAN-BAPTISTE MOUTON … préside aux destinées depuis 2023, tout comme le Domaine Laroche à Chablis.`**🏛 **登記上も `CHAMPY` の `Directeur Général`。**
- ✅ 🔴 **2024 年初 —— `TANGUY ZANABONI, Maître de Chai … Il a hérité des clés de la cave depuis le début de l'année 2024.`**🔴 **醸造長の交代が、OBP の Chassagne 2023（2023 年秋収穫）と Chablis 2024（2024 年秋収穫）の**間**に入っている。**
- 🏛 🔴 **2024-05-02 —— `SCEA Domaine Laleure Piot` の HVE 認証日（公式 annuaire）。**

⚠️ 🔴 **`founded_year` の扱い —— ✅ 造り手・🏢 BIVB・🔴 ラベルの 3 者が `1720` で一致する。**しかし 🏛 登記上の最古の現存法人は `CHAMPY`(328221874) の `1983-09-17` である。**「1720 年創業の会社」ではなく「1720 年に始まった商号を、1983 年設立の SAS が継いでいる」。卓上で「300 年続く同じ会社」と言わないこと。** → §Staff Notes ⚠️ ③

---

## Location

### 🏛 AOC Chablis の cahier des charges —— **2 段チェック（`D-2026-08-08-03` / `CDX-92`）を実施した**

🔴 **BO-AGRI の候補 3 件を落として `file` → 本文の AOC 名 → md5 の順に検分した。結果:**

| ファイル | `file` の判定 | 🔴 **本文冒頭の AOC 名** | md5 | 採否 |
|---|---|---|---|---|
| 🔴 ✅ **`document_administratif-0af98f63-b92a-431b-9640-e1d48b921720`** | **PDF 1.5・15 頁・666 894 B** | 🔴 **`Cahier des charges de l'appellation d'origine contrôlée « CHABLIS » homologué par l'arrêté du 11 décembre 2023 publié au JORF du 21 décembre 2023`／`initialement reconnue par le décret du 13 janvier 1938`** | **`9a2f56766dc7854caf2f864fbffe7b5e`** | 🔴 **採用** |
| 🔴 ✅ **`document_administratif-a7483330-14bc-43ce-8ecf-73c452b19a11`** | ⚠️ 🔴 **PDF 1.6・**0 頁**・463 300 B** | 🔴 **`« CHABLIS GRAND CRU » homologué par le décret n° 2011-1583 du 17 novembre 2011, JORF du 20 novembre 2011`** | **`3d894dd1f918429158902b7053263909`** | 🔴 **採用**（`Les Preuses` ラベルの AOC） |
| 🔴 ❌ **`document_administratif-c0994b17-a8d3-43fa-bcf3-e5b7aecd01b3`** | **PDF 1.5・23 頁・800 953 B** | 🔴 ❌ **`Cahier des charges de l'appellation d'origine contrôlée « COTEAUX BOURGUIGNONS » homologué par l'arrêté du 12 janvier 2024`** | **`9a236d63cb4b0e0fbadbf04ee07f9f6a`** | 🔴 ❌ **別 AOC。**`Chassagne-Montrachet` の検索結果として返ってきたが、中身は Coteaux Bourguignons だった**。不採用** |

🔴 **`D-2026-08-08-03` が本 run でも 1 本捕まえた —— 検索エンジンは「Chassagne-Montrachet の cahier des charges」という問いに `COTEAUX BOURGUIGNONS` を返した。**`Chassagne-Montrachet` は他 AOC の「aire de proximité immédiate」のコミューン列挙に頻出するため、全文検索が別 AOC の CDC を上位に押し上げる**。本文の AOC 名を読むまで区別できない。**
⚠️ 🔴 **さらに `file` の頁数が壊れる例を得た —— `cdc_C.pdf` を `file` は **`0 pages`** と報告するが、`pdftotext` は全文を正常に抽出する。**Jamet の「頁数を識別子に使わない」を一段強める実測である（誤るのではなく **0 になる**）。** → §Canonical Conflict ⑤(b)
🔴 **`Chassagne-Montrachet` の CDC は本 run で到達できなかった。BO-AGRI の検索・INAO の produit 頁（HTTP 404）・INAO の検索（HTTP 404）をいずれも試した。**Chassagne の法令規定は本書に 1 行も入っていない。** → §Open Questions 6

### 🔴🔴 🏛 AOC Chablis CDC の、**このボトルに決定的に効く 1 条**

| 項目 | 🏛 CDC の規定（原文） |
|---|---|
| **初回承認** | **`initialement reconnue par le décret du 13 janvier 1938`** |
| **色・タイプ** | **`« Chablis » est réservée aux vins tranquilles blancs.`** |
| 🔴 **地理的呼称** | 🔴 **`premier cru` の付記が可能。さらに climat 名を付すことができる。**列挙された climat は `Beauroy`・`Côte de Savant`・`Troesmes`・`Berdiot`・`Beugnons`・`Butteaux`・`Chapelot`・`Chatains`・`Chaume de Talvat`・`Côte de Bréchain`・`Côte de Cuisy`・`Côte de Fontenay`・`Côte de Jouan`・`Côte de Léchet`・`Côte de Vaubarousse`・`Côte des Prés-Girots`・**`Fourchaume`**・`L'Homme Mort`・`Les Beauregards`・`Les Fourneaux`・`Les Lys`・`Mélinots`・`Mont de Milieu`・`Montée de Tonnerre`・`Montmains`・`Morein`・`Pied d'Aloup`・`Roncières`・`Sécher`・`Vaillons`・`Vau de Vey`・`Vau Ligneau`・`Vaucoupin`・`Vaugiraut`・`Vaulorent`・`Vaupulent`・`Vaux Ragons`・`Vosgros` ほか** |
| 🔴 **収穫地（限定）** | 🔴 **`La récolte des raisins, la vinification et l'élaboration des vins sont assurées sur le territoire des communes suivantes du département de l'Yonne : Beine, Béru, Chablis, La Chapelle-Vaupelteigne, Chemilly-sur-Serein, Chichée, Collan, Courgis, Fleys, Fontenay-près-Chablis, Lignorelles, Ligny-le-Châtel, Maligny, Poilly-sur-Serein, Préhy, Villy et Viviers.`**（**17 コミューン、すべて Yonne 県**） |
| 🔴🔴 **近接地域（**本ドシエの法的キーストーン**）** | 🔴🔴 **`3°- Aire de proximité immédiate — L'aire de proximité immédiate, définie par dérogation pour la vinification et l'élaboration des vins, est constituée par le territoire des communes suivantes : - Département de la Côte-d'Or : Agencourt, Aloxe-Corton, Ancey, Arcenant, Argilly, Autricourt, Auxey-Duresses, Baubigny, **Beaune**, Belan-sur-Ource, Bévy, …`** |
| **品種** | **`Chardonnay B`（唯一）** |
| **収量** | **`AOC « Chablis » 60 hl/ha`**（`premier cru` の最低果汁糖度 `170 g/L`・最低自然アルコール `10,5 %`） |
| **déclassement** | **`Tout opérateur effectuant un déclassement … adresse … une déclaration mensuelle`**（⚠️ **`CDX-92` の注意どおり、déclassement 条項は他 AOC への言及を含みうる。本 CDC が言及する他名はすべて Chablis 内部の climat か地質名であり、別 AOC の混入は無いことを実測で確認した**） |

🔴 **この 1 条が説明すること —— ラベルの `MIS EN BOUTEILLE PAR CHAMPY À BEAUNE, CÔTE D'OR` は、規則違反でも紛らわしい表示でもない。**Beaune は AOC Chablis が醸造・熟成の dérogation を認めたコミューンとして名指しで列挙されている**。**
🔴 **同時にこの 1 条が閉じること —— `récolte des raisins` は Yonne 県 17 コミューンに限定される。**Côte-d'Or の Beaune で収穫された Chablis は存在しえない。**🏢 BIVB が Champy の自社畑を `21 hectares … on the Côte de Beaune` と書く以上、**Champy の Chablis は自社栽培ではありえない**。**
⚠️ **「ありえない」と言い切れるのは「Champy が Yonne 県に畑を持たない」場合に限る。🏢 BIVB（21 ha / Côte de Beaune）と 🏛 Agence Bio（`DOMAINE CHAMPY` の活動地はすべて Beaune・commune `21054`）が支持するが、**両者とも区画登記ではない**。** → §Open Questions 2

### 🏛 AOC Chablis Grand Cru（`Les Preuses` ラベルの AOC）

🏛 **`« CHABLIS GRAND CRU » homologué par le décret n° 2011-1583 du 17 novembre 2011, JORF du 20 novembre 2011`。**
🔴 **重要な区別 —— `Chablis` と `Chablis Grand Cru` は**別の AOC** である。COLA とラベルで実証された `Les Preuses` は **Chablis Grand Cru** であり、**OBP が刷る村名 `Chablis` とは別のワインである**。** → §Staff Notes ⚠️ ⑦

### 🔴 造り手が公表する所在地 —— **3 つの住所が併存する**

| 出典 | 住所 |
|---|---|
| 🏛 **INSEE siège（`CHAMPY` / `DOMAINE CHAMPY` / `DOMAINE LALEURE-PIOT` 3 社とも）** | **`3 RUE DU GRENIER A SEL 21200 BEAUNE`** |
| 🏛 **Agence Bio `SAS CHAMPY`（`Siège social`・`Lieux de vente`・`Lieux d'activité`）** | **`5 RUE DU GRENIER SEL 21200 BEAUNE CEDEX`** |
| 🏛 **Agence Bio `SCEV DOMAINE CHAMPY`（`Siège social` ほか）** | **`3-5 rue du grenier à Sel 21200 BEAUNE`** |
| 🔴 🏛 **Agence Bio `SCEV DOMAINE CHAMPY`（`Lieux d'activité`）** | 🔴 **`39 route de Pommard 21200 BEAUNE`**（`47.024731, 4.841113`。**醸造・保管の第 2 拠点**） |
| 🔴 ✅ **`mentions-legales` の発行者住所** | 🔴 **`12, place de la Halle, 21 200 Beaune`** |
| 🏛 **Agence Bio `SAS CHAMPY`（`Lieux de vente`）** | 🔴 **`12 Place de la Halle 21200 Beaune`（`47.022814, 4.836854`）＝ **上と完全一致**。ブティック（Hospices 正面の試飲空間）である** |
| 🏢 **BIVB fiche** | **`5, rue du grenier à sel 21200 BEAUNE` ／ GPS `47.0247515, 4.8407033`** |
| 🏛 **HVE annuaire（`SCEA Domaine Laleure Piot`）** | **`3 rue du grenier à sel 21200 Beaune`** |

🔴 **`mentions-legales` が刷るのが**ブティックの住所**（12 place de la Halle）であって登記 siège（3 rue du Grenier à Sel）ではない、という食い違いは、**🏛 Agence Bio が同じ 12 place de la Halle を `SAS CHAMPY` の `Lieux de vente` として登録している**ことで解消した。**別法人ではない。** → §Sources の真正性チェック

---

## Farming

### 🔴 🏛 Agence Bio —— **両法人とも有機認証 `ENGAGEE`。日付は 2023／2024 の収穫に届く**

🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?siret=<SIRET>`（`CDX-85` に従い **SIRET で照会**。名前照会は使っていない）:

| 🏛 SIRET | 法人 | numeroBio | 認証機関 | 🔴 **etatCertification** | 🔴 **dateEngagement** | 🔴 **dateSuspension / dateArret** |
|---|---|---|---|---|---|---|
| 🔴 **32822187400022** | 🔴 **`SAS CHAMPY - MAISON CHAMPY`** | **107855** | **`FR-BIO-10` / Bureau Veritas Certification France** | 🔴 **`ENGAGEE`** | 🔴 **`2009-12-30`**（notification `2010-02-02`） | 🔴 **いずれも `null`** |
| 🔴 **40357897400012** | 🔴 **`SCEV DOMAINE CHAMPY`** | **107856** | **`FR-BIO-10` / Bureau Veritas** | 🔴 **`ENGAGEE`** | 🔴 **`2007-10-24`**（notification `2007-10-11`） | 🔴 **いずれも `null`** |

🔴 **`CDX-76` / `CDX-90` のチェック —— **`dateArret` も `dateSuspension` も `null` であり、engagement 日（2007 / 2009）は OBP の 2023 年収穫・2024 年収穫のいずれよりも**十分に前**である。**Jamet の HVE（認証がヴィンテージに届かなかった）とは**逆の結論**になる。**
🔴 **ただし決定的な留保がある —— `SCEV DOMAINE CHAMPY` の `productions` は `Raisin de cuve` 1 系列に対し **3 つの状態が同時に立っている**:**

🔴 🏛 **`etatProductions: [{AB, anneeReferenceControle 2025}, {C2, 2025}, {C1, 2025}]`**

🔴 **＝ 2025 年の管理年において、同じ営農体の中に **AB（有機認定済）・C2（転換 2 年目）・C1（転換 1 年目）** の区画が併存している。**すなわち「Domaine Champy は有機である」と平板に言うことはできない。**一部の区画は 2025 年時点でまだ転換中である。**
🔴 **これは ✅ 造り手の書き方とも整合する —— `exploite **une grande partie** de ses vignes en Agriculture biologique`（**大部分**を有機で）。造り手自身が「全部」とは書いていない。**
⚠️ 🔴 **どの区画がどの状態かは 🏛 登録簿も ✅ 造り手も公表していない。**したがって「この Chassagne の畑が有機かどうか」は答えられない。**しかも当該 Chassagne は自社畑側ですらない（§Important Cuvées）。** → §Staff Notes ⚠️ ④

🔴 **ネゴス側（`SAS CHAMPY`）の認証は `activites: [Préparation, Stockage]` / `productions: [Vins de raisin]`（état `AB`、2025）である。**🔴 **＝ これは「畑が有機である」認証ではなく「有機ワインを**調製・保管**する事業者である」認証である。**買いブドウ／買いワインが有機であることを意味しない。**両者を混ぜてはならない。** → §Staff Notes ⚠️ ⑤
🔴 **陽性対照: 同 API を `?siret=47120450300018` で引いて `nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC` を得た。経路は生きている。**
🏛 **企業登録側も一致する —— 両社とも `complements.est_bio: true`、`liste_id_bio` は `[107855]` / `[107856]`。**

### 🔴 🏛 HVE —— **Champy 本体は載っていない。載っているのは支配下の Laleure-Piot である**

🏛 **出典 = `data.gouv.fr` の公式データセット `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`、リソース `annuaire-des-exploitations-hve-juin-2025.csv`（`2025-06-01` 時点、latin-1、3 240 226 B、md5 `19eb9c2c48978f71f08eee0b1898e5ae`）。**
🔴 **`CDX-78` / `D-2026-08-08-10` に従い、**`grep` を一切使わず Python の明示 `decode('latin-1')` で読んだ**。**

🔴 **該当行（原文のフィールド順）:**
🔴 🏛 **`SCEA Domaine Laleure Piot ; 3 rue du grenier à sel  ; 21200 ; BOURGOGNE-FRANCHE-COMTE ; COTE-D'OR ; Beaune ; ; ; VITICULTURE ; NON ; 02/05/2024`**

🔴 **住所は 🏛 INSEE の `DOMAINE LALEURE-PIOT`(802792960) の siège（`3 RUE DU GRENIER A SEL 21200 BEAUNE`）と完全一致する。同一の営農主体である。**
🔴 **一方、`CHAMPY`・`DOMAINE CHAMPY` はこの annuaire に**1 行も無い**。すなわち **Champy 系で HVE を持つのは Laleure-Piot だけ**である。**
🔴 **ヴィンテージ照合（`CDX-76` / `CDX-90`）:**
- 🔴 **Chassagne-Montrachet **2023**（2023 年秋収穫）は認証日 `2024-05-02` より**前**。**HVE は届かない。**
- 🔴 **Chablis **2024**（2024 年秋収穫）は認証日より**後**だが、🔴 **Laleure-Piot は Pernand-Vergelesses の営農体であり Chablis を作らない。**しかも当該 Chablis は自社栽培ではない（§Location）。**したがって HVE は 2 本のどちらにも届かない。**
🔴 **＝ 「Champy は HVE」と言ってはならない。** → §Staff Notes ⚠️ ⑥

🔴 **陽性対照（経路が生きていること）: 同じ annuaire に `21200` の行が 18 件あり、`Beaune` / `Chorey-lès-Beaune` の実在ドメーヌ（`SCEA DOMAINE GOUD DE BEAUPUIS`・`SAS DOMAINE MAILLARD PÈRE & FILS`・`DOMAINE GEORGES ROY ET FILS`・`GFA EMILE DUVAL`・`SAS T.P.A.`（`www.lOUIsjadot.com`）・`SCEA DOMAINE GAGEY-MISTRAL`・`SCEA DOMAINE PRIEUR-BRUNET` ほか）が並ぶ。アクセント付きの陽性対照として `CHÂTEAU` を含む行は **737 行**あり、正しくデコードされている。**
🔴 **陰性対照 / 同名分離: `CHAMPY` を含む行は 3 件あり、**いずれもブルゴーニュのワインではない** —— `EARL DE LA VOGE`（88220、住所が `7 rue du docteur CHAMPY`）／ `LA MAISON CARDINALE`（33300、住所が `48 Chemin de Champy`、`www.fleurcardinale.com`）／ 🔴 **`SCEV POMPON CHAMPY`（51700 FESTIGNY、`Viticulture`、`26/04/2024`）＝ シャンパーニュの実在の栽培者**。**名前一致だけで採ると、シャンパーニュの他人の HVE をボーヌのメゾンに付けてしまう。**

### 🔴🔴 【工学】この annuaire の**行数は陽性対照として使えない**（新規実測）

🔴 **同一ファイル（md5 `19eb9c2c48978f71f08eee0b1898e5ae`、3 240 226 B）に対し、3 つの正しく見える読み方が**3 つの異なる行数**を返した:**

| 読み方 | 行数 |
|---|---|
| 🔴 **`bytes.decode('latin-1').splitlines()`** | 🔴 **25 446** |
| 🔴 **`bytes.decode('latin-1').split('\r\n')`** | 🔴 **25 331** |
| 🔴 **`csv.reader(..., delimiter=';')`（正しい値）** | 🔴 **25 330** |

🔴 **原因は実測した —— このファイルには `CRLF` が 25 330 個と、**フィールド内部に埋め込まれた裸の `LF` が 116 個**ある。`splitlines()` は後者でも分割するため 116 行水増しする。**
🔴 **Batch 22 の Jamet ドシエは同一ファイル（md5 一致）を「25 329 行＋ヘッダ 1」と記録した。これは `csv.reader` 値（25 330 レコード＝ヘッダ 1 ＋データ 25 329）と一致し、**正しい**。本 run が `splitlines()` で得た 25 446 が誤りである。**
🔴 **`CDX-78` / `D-2026-08-08-10` は「`grep` を使うな、Python で明示デコードせよ」と定めた。**本 run はその通りにしたうえで、なお 116 行ずれた。**「Python で読んだ」だけでは足りず、**CSV は CSV パーサで読まねばならない**。**行数は陰性主張の陽性対照として不安定である。** → §Canonical Conflict ⑤(a)

### ✅ 造り手自身の栽培の言明

- ✅ 🔴 **`Propriétaire de 21 hectares de vignes sur la Côte de Beaune, notamment à Pernand-Vergelesses, la Maison Champy exploite une grande partie de ses vignes en Agriculture biologique`**
- ✅ **`L'engagement de la Maison Champy est dédié à une viticulture de précision. La place importante accordée à l'environnement signifie que tous les traitements dans les vignes du domaine correspondent à ceux utilisés en lutte raisonnée et en agriculture biologique.`**
- ✅ 🔴 **年表 2005 年: `La Maison Champy débute sa conversion à L'AGRICULTURE BIODYNAMIQUE sur quelques parcelles.`**
- ✅ **`Il a contribué à l'essor du vignoble qui s'étend sur 21 hectares aujourd'hui et à la conversion en agriculture biologique d'une grande partie.`**（Bazas について）

⚠️ 🔴 **造り手は 2005 年について「**ビオディナミ**への転換」と書くが、🏛 Agence Bio に登録されているのは **AB（有機）** のみである。**🔴 **Demeter・Biodyvin のいずれにも本 run では照会していない。**「ビオディナミ認証を持つ」と言ってはならない。造り手が言っているのは「一部区画で 2005 年に転換を始めた」までである。** → §Open Questions 7
🔴 **`notamment à Pernand-Vergelesses` は 🏢 BIVB の `particularly around Pernand-Vergelesses` と一致し、🏛 `DOMAINE LALEURE-PIOT`（Pernand の名を冠する営農法人）の存在とも符合する。3 系統が同じ場所を指している。**

### ✅ 造り手が名指しする自社の区画

- ✅ 🔴 **`Le Beaune 1er cru « Aux Cras » — La Maison Champy est l'un des producteurs majeurs de ce climat qui s'illustre pour avoir été une Tête de Cuvée du Docteur Laval en 1855`**
- ✅ 🔴 **`Le Clos de Bully en Pernand-Vergelesses — L'un des lieux-dits les plus anciens de la Bourgogne viticole. Plantée en 1158 par les moines de l'Abbaye de Maizières, cette parcelle recèle de trésors cachés avec sa source et son puit romain.`**
- ✅ **`Le Corton Charlemagne Grand Cru — L'un des plus beaux crus de Bourgogne magnifié par son panorama époustouflant.`**

---

## Winemaking

🔴 **本節は造り手のサイトと 🏢 BIVB のみ。第三者の記述は採用していない。**

✅ 🔴 **メゾン全体の熟成方針（造り手の唯一の定量記述）:**
✅ 🔴 **`Il s'agit d'un travail à l'échelle « haute couture », avec des élevages longs (pouvant aller jusqu'à 16 mois) qui n'excèdent pas 2 pièces par vin en moyenne.`**
🔴 **＝ ① 熟成は長く、最長 16 か月。② **1 ワインあたり平均 2 樽（pièce）を超えない**。後者は「多数の極小ロット」というメゾンの構造を数字で示す、本 run で得られた最も具体的な醸造情報である。**
⚠️ 🔴 **「16 か月」は上限（`pouvant aller jusqu'à`）であって標準ではない。個別のワインの熟成月数は 1 本も公表されていない。**

✅ 🔴 **ネゴス側（`Notre savoir-faire d'Artisan`）の実務:**
✅ 🔴 **`… elle bénéficie de partenariats pluriannuels de longue date qui lui permettent de suivre tout au long de l'année le travail réalisé dans les vignes jusqu'aux vendanges et de prendre le relais sur la vinification et sur l'élevage.`**
🔴 **＝ 収穫までは栽培者、**醸造と熟成は Champy**。買いブドウ（raisin）であって買いワイン（vin fini）ではないと読めるが、**造り手は `raisin` とも `moût` とも書いていない**。「vinification から引き継ぐ」という語からは買いブドウが自然だが、断定しない。** → §Open Questions 1

✅ **自社畑側の熟成場所:**
✅ **`Quelques-uns des grands noms qu'élève avec soin la Maison Champy dans ses caves historiques en plein cœur de Beaune.`**（🔴 **1890 年の Eiffel 様式の cuverie / chais / caves。2010 年に Monuments Historiques 登録**）

### 🔴 OBP の 2 本について造り手が公表している醸造情報

| ワイン | ✅ 品種 | ✅ 醸し | ✅ 熟成 | ✅ ヴィンテージ別データ |
|---|---|---|---|---|
| 🔴 **`Chassagne-Montrachet`（村名）** | 🔴 **`100% Chardonnay`** | ⚠️ 🔴 **記載なし** | ⚠️ 🔴 **記載なし** | ⚠️ 🔴 **無し（頁にヴィンテージの概念が無い）** |
| 🔴 **`Chablis`** | ⚠️ 🔴 **頁が存在しない（HTTP 404）** | ⚠️ **—** | ⚠️ **—** | ⚠️ **—** |

🔴 **`Chassagne-Montrachet` の頁と、そこからリンクされる `fiche produit` PDF（`/pdf/46`、`PDF 1.4`・1 頁・389 387 B・md5 `f5f7e123f10332ad61ad1a7b63c2992b`）の全文を取得したが、**両者の内容は同一**であり、書かれているのは以下だけである:**

- ✅ **`CÉPAGE : 100% Chardonnay`**
- ✅ 🔴 **`VIGNOBLE : Situé au sud de la Côte de Beaune, Chassagne Montrachet est renommé surtout pour ses vins blancs prestigieux. Les sols convenant à la production des vins blancs sont essentiellement des calcaires bruns. Le vignoble est divisé en 22 climats différents pour les 1er Crus blancs sur 70 hectares et environ 3 300 hl de production. Exposition : est et sud-est.`**
- ✅ **`DESCRIPTION : Robe or pâle. D'une belle intensité, son nez frais et élégant, finement beurré dévoile des notes citronnées. En bouche, une grande richesse et onctuosité, des notes de fruits jaunes e d'agrumes. Une finale gourmande avec une subtile note saline.`**（⚠️ **原文に誤字 `fruits jaunes e d'agrumes` がある。原文ママ**）

🔴🔴 **決定的に重要な読み取り —— `VIGNOBLE` 欄は **Champy の畑ではなく AOC 全体**を説明している（`22 climats`・`70 hectares`・`3 300 hl` は Chassagne-Montrachet 1er cru 白の AOC 規模）。**造り手は、このワインについて自分の区画を 1 つも挙げていない。**🔴 **これは自社畑のワイン（`Aux Cras`・`Clos de Bully`・`Corton-Charlemagne` は区画の由来を語る）との書き分けとして際立っている。** → §Staff Notes 芯 ②

⚠️ 🔴 **発酵温度・酵母・樽の新旧比率・バトナージュ・SO2・瓶詰め日は、全レンジについて 1 つも公開されていない。**🔴 **2023 年・2024 年の分析値（度数・収量・収穫日）もどの層にも無い。**唯一の度数情報はラベル画像の `13% vol.` だが、これは 2008 年の Chablis Grand Cru Les Preuses のものであり、OBP の 2 本とは無関係である。** → §Open Questions 8

---

## Style

🔴 **本節は造り手が自ら公開している言葉のみ。評点・評論媒体は一切採用していない。**

✅ **造り手が `Chassagne-Montrachet`（OBP の 1 本）について書く官能記述 —— これが唯一の該当記述である:**
✅ 🔴 **`Robe or pâle. D'une belle intensité, son nez frais et élégant, finement beurré dévoile des notes citronnées. En bouche, une grande richesse et onctuosité, des notes de fruits jaunes e d'agrumes. Une finale gourmande avec une subtile note saline.`**
⚠️ 🔴 **これは**ヴィンテージ非依存の常設記述**である。2023 年について書かれたものではない。卓上で「2023 年は…」と接続してはならない。** → §Staff Notes ⚠️ ②

✅ **メゾンの構えとして述べられる位置づけ:**
- ✅ **`donner la plus belle expression du Chardonnay et du Pinot Noir sur chaque terroir unique de la Bourgogne, notamment de la Côte de Beaune.`**（Bazas について）
- ✅ **`la sélection de pépites issues de crus rares et recherchés en Bourgogne`**
- ✅ **`Un élevage des vins « Haute-couture »`**

🔴 ⚠️ **`Chablis` については、造り手の官能記述が**1 語も存在しない**（頁自体が無い）。**近隣アペラシオンや姉妹ハウス（Domaine Laroche）の記述で代用していない。**
🔴 ⚠️ **2023 年・2024 年のテイスティングノートは、造り手のどの層（現行・archive・EC・PDF）にも存在しない。**

---

## Important Cuvées

### 🏢 BIVB が公表する「生産アペラシオン」20 件 —— **institutional な全列挙**

🏢 **`Appellations produced by the estate`（fiche の見出し。⚠️ **BIVB 自身が `An automatic translator is used for this page` と注記する自動翻訳である**）:**

🏢 **`BEAUNE 1ER CRU - Champs Pimont`(赤) ／ `BEAUNE 1ER CRU - Aux Cras`(赤) ／ `BEAUNE`(赤) ／ `CORTON-CHARLEMAGNE`(白) ／ 🔴 **`CHASSAGNE-MONTRACHET 1ER CRU - Les Chenevottes`(白)** ／ 🔴 **`CHASSAGNE-MONTRACHET`(白)** ／ `CHOREY-LES-BEAUNE`(赤) ／ `MAZIS-CHAMBERTIN`(赤) ／ `PERNAND-VERGELESSES 1ER CRU - En Caradeux`(白) ／ `PERNAND-VERGELESSES`(白) ／ `PERNAND-VERGELESSES`(赤) ／ `PERNAND-VERGELESSES 1ER CRU - Ile des Vergelesses`(赤) ／ `PERNAND-VERGELESSES 1ER CRU - Les Fichots`(赤) ／ `PERNAND-VERGELESSES 1ER CRU - Vergelesses`(赤) ／ `POMMARD`(赤) ／ `PULIGNY-MONTRACHET`(白) ／ `SAVIGNY-LES-BEAUNE`(赤) ／ `VOLNAY`(赤) ／ `VOSNE-ROMANEE 1ER CRU - Les Beaux Monts`(赤)`**

🔴 **① `CHASSAGNE-MONTRACHET`（村名）は載っている。**
🔴🔴 **② `CHABLIS` は載っていない。**
⚠️ 🔴 **③ ただしこの一覧を「自社畑のワイン」と読んではならない —— `MAZIS-CHAMBERTIN`（Gevrey）と `VOSNE-ROMANEE 1ER CRU`（Côte de Nuits）が含まれるが、同じ fiche が自社畑を `21 hectares … on the Côte de Beaune` と書いている。**この一覧はネゴスと自社畑の**両方**を混ぜた「生産アペラシオン」である。**自動翻訳の `by the estate` に引きずられないこと。**
🏢 **Cave de Prestige 選出: `Pernand-Vergelesses, Pernand-Vergelesses, Blanc, 2019, MAISON CHAMPY`。**

### ✅ 造り手のレンジ —— **32 アペラシオン。2 分類に割られている**

✅ 🔴 **`/les-vins`（現行）および 📄 `/en/wines`（`20220815193405` の archive）—— **両者は完全に一致する**:**

| 🔴 **`Nous sommes Vignerons`（自社栽培・全 19 件）** | 🔴 **`Notre savoir-faire d'Artisan`（全 13 件）** |
|---|---|
| **【Régionales】** Bourgogne Chardonnay `Cuvée Edme` ／ Bourgogne Pinot Noir `Cuvée Edme` | **【Villages】** Chambolle-Musigny ／ 🔴 **Chassagne-Montrachet** ／ Gevrey-Chambertin ／ Meursault ／ Nuits-Saint-Georges ／ Puligny-Montrachet ／ Vosne-Romanée |
| **【Villages】** Aloxe-Corton ／ Beaune ／ Chorey-les-Beaune ／ Côte de Beaune ／ Pernand-Vergelesses ／ Pernand-Vergelesses `Clos de Bully` ／ Pommard ／ Savigny-les-Beaune ／ Volnay | **【1ers Crus】** 🔴 **Chassagne-Montrachet 1er Cru `Les Chenevottes`** ／ Gevrey-Chambertin 1er Cru ／ Puligny-Montrachet 1er cru `Les Folatières` ／ Vosne-Romanée 1er Cru `Les Beaumonts` ／ Vosne-Romanée 1er Cru `Les Suchots` |
| **【1ers Crus】** Beaune 1er cru ／ Beaune 1er cru `Aux Cras` ／ Pernand-Vergelesses 1er cru `En Caradeux` ／ `Île des Vergelesses` ／ `Les Fichots` ／ `Les Vergelesses` ／ Savigny-les-Beaune 1er cru `Les Vergelesses` | **【Grands Crus】** Charmes-Chambertin ／ Clos de Vougeot ／ Echézeaux ／ Mazis-Chambertin |
| **【Grands Crus】** Corton `Le Rognet` ／ Corton-Charlemagne | |

🔴🔴 **左列は**全部が Côte de Beaune**である（🏢 BIVB の `21 hectares on the Côte de Beaune` と完全に整合）。右列は Côte de Nuits 中心＋ Chassagne / Puligny / Meursault。**
🔴🔴 **`Chablis` は左右どちらにも無い。**
📄 **この 2 分類と 32 件の内訳は 2022-08-15 の archive と 2026-08-08 の現行で**一致する**。OBP の 2023／2024 を挟んで安定している。**

### 🔴🔴 ところが 🏛 TTB COLA は、**造り手の公表レンジより広い実際の瓶詰めレンジ**を示す

🔴 **ブランド名で 2 回検索した（`CDX-87` の教訓 —— 印字 `Champy` が 1 つの法的参照先を持つとは限らない）:**

| 🏛 COLA ブランド検索 | 件数 | 期間 | 主な輸入者 |
|---|---|---|---|
| 🔴 **`CHAMPY`** | 🔴 **102** | **2015 → 2024** | **`CA-I-23488`(37)・`NY-I-21208`(19)・`IL-I-15289`(12)・`WI-I-479`(9)** |
| 🔴🔴 **`MAISON CHAMPY`** | 🔴🔴 **279** | **2015 → 2026** | 🔴 **`CA-I-15163` FOLIO WINE COMPANY(74)・`NY-I-15210` MASSANOIS IMPORTS(39)・`NY-I-15563`(25)・`CA-I-23488`(19)** |

🔴🔴 **2 つの検索は**互いに素**である（前者は `Brand Name == CHAMPY` の 102 件、後者は `Brand Name == MAISON CHAMPY` の 279 件）。**印字 `Champy` からどちらを選ぶかで、381 件のうち 102 件だけ見るか 279 件だけ見るかが決まる。**これは `CDX-87`（`Leroy` → `Domaine Leroy` を黙って選び `Maison Leroy` を取り逃した）と**同じ形**が、米国連邦登録簿の中で再現したものである。** → §Canonical Conflict ③

🔴 **COLA の `Fanciful Name` に現れる climat は、造り手のサイトに無いものを多数含む:**

| 🔴 COLA の fanciful name | 🔴 実際のアペラシオン（推定） | ✅ 造り手サイトに在るか |
|---|---|---|
| 🔴 **`LES PREUSES`**（2015 `CHAMPY` / 2019・2020 `MAISON CHAMPY`） | 🔴🔴 **Chablis Grand Cru（**ラベル実物で確定**）** | 🔴 ❌ **無い** |
| 🔴 **`LES FOURCHAUMES`**（2015 `CHAMPY`、`Wine Vintage: 2013`） | 🔴 **Chablis 1er Cru Fourchaume（🏛 CDC の climat 一覧に `Fourchaume` が在る）** | 🔴 ❌ **無い** |
| 🔴 **`LES CHENEVOTTES`**（2023-10-26） | 🔴 **Chassagne-Montrachet 1er Cru** | ✅ **在る（Artisan 側）** |
| 🔴 **`LES CHAMPS GAINS`**（2015） | **Chassagne-Montrachet 1er Cru** | ❌ **無い** |
| 🔴 **`LE CHARMOIS` / `LES MURGERS DES DENTS DE CHIEN`**（2023） | **Saint-Aubin 1er Cru** | ❌ **無い** |
| 🔴 **`BLAGNY`**（2023） | **AOC Blagny** | ❌ **無い** |
| 🔴 **`LES GRANDS EPENOTS`**（2023） | **Pommard 1er Cru** | ⚠️ **Pommard 村名のみ在る** |
| 🔴 **`LES CHALUMAUX`**（2023） | **Puligny-Montrachet 1er Cru** | ⚠️ **`Les Folatières` のみ在る** |
| 🔴 **添付名 `Vire-Clesse`**（2024-03-27） | **AOC Viré-Clessé（Mâconnais）** | ❌ **無い** |
| 🔴 **添付名 `RullyChampy`**（2025-08-20） | **AOC Rully（Côte Chalonnaise）** | ❌ **無い** |
| **`CLOS DE BULLY` / `LES FICHOTS` / `ILE DES VERGELESSES` / `AUX CRAS` / `CUVEE EDME` / `LE ROGNET` / `LES CHAMPS PIMONT`** | **自社畑側** | ✅ **在る** |

🔴🔴 **結論 —— 造り手の web サイトの 32 件は、**実際に瓶詰めしているレンジの部分集合にすぎない**。Chablis・Viré-Clessé・Rully・Saint-Aubin・Blagny はサイトに無いが COLA に在る。**「サイトに無い＝造っていない」という推論は、本件では**実測で反証された**。** → §Staff Notes ⚠️ ⑧

### 🔴🔴 OBP 2 行 —— 個別判定

🔍 **【store 層 / `shells.json`】:**
```
source_line_no 514: document beverage_menu_bottles.doc / menu WINE
  section_path ["FRANCE | WHITE", "BURGUNDY"] / section_start_page 12 / layout producer_heading
  producer_or_brand "Champy" / classification_text "Chablis" / vintage_text "2024"
  original_raw_line "2024\t\tChablis\t\t\t\t\t\t\t\t125" / ignored_trailing_numeric "125"
  → shells: rs:pro:635eaa90cdc0c3a7 (producer) / rs:pro:44c688495deb2f39 (product) / rs:rel:641d0dec29c06a92 (release)
source_line_no 515: 同 section
  producer_or_brand "Champy" / classification_text "Chassagne-Montrachet" / vintage_text "2023"
  original_raw_line "2023\t\tChassagne-Montrachet\t\t\t\t\t\t335" / ignored_trailing_numeric "335"
  → shells: rs:pro:4c1ae5539dc74c7a (product) / rs:rel:0362758761c710c1 (release)
```
🔍 **【matcher 層 / `mapping.json`（768 行）】: `champy` を含む行は **0 件**。**

| # | 行 | 価格 | 🔍 canonical | 🔴 実際に何のワインか |
|---|---|---|---|---|
| **1** | 🔴 **`2024  Chablis`**（line 514） | **$125** | 🔴 **不在（absent everywhere）** | 🔴 **AOC Chablis（村名）、2024 年、Maison Champy。**<br>🔴 **✅ 造り手サイト・📄 archive 1 943 URL・🏢 BIVB の 20 アペラシオンの**いずれにも Chablis は無い**。**<br>🔴🔴 **にもかかわらず 🏛 COLA `25171001000018`（承認 **2025-06-26**、`MAISON CHAMPY`、TABLE WHITE WINE、輸入者 `NY-I-15210` MASSANOIS IMPORTS）の添付が `Chablis_FL.JPG` / `Chablis_BL.JPG` / `Chablis_Neck.JPG` である。**村名 Chablis のラベルは実在する**。**<br>🔴 **2024 年産の白が 2025 年 6 月に米国承認されるのは時期として整合的である。**<br>🔴🔴 **調達形態: **ネゴス（買い）で確定的**。🏛 CDC が `récolte` を Yonne 県 17 コミューンに限定し、🏢 BIVB は自社畑を Côte de Beaune 21 ha と書く。さらに 🏛 CDC は Beaune を醸造の `aire de proximité immédiate` として名指しし、🔴 ラベル実物が `MIS EN BOUTEILLE PAR CHAMPY À BEAUNE` と刷る。**<br>⚠️ **`Wine Vintage` 欄は空。COLA からヴィンテージは縛れない。ラベル画像も本 session では取得していない（`CDX-86`）** |
| **2** | 🔴 **`2023  Chassagne-Montrachet`**（line 515） | **$335** | 🔴 **不在（absent everywhere）** | 🔴 **AOC Chassagne-Montrachet（村名・白）、2023 年、Maison Champy。**<br>🔴 **✅ 造り手が村名 `Chassagne-Montrachet` の頁と fiche PDF を持ち、`100% Chardonnay` と明記する。🏢 BIVB の 20 件にも在る。**同定は確実**。**<br>🔴🔴 **調達形態: **造り手自身が `Notre savoir-faire d'Artisan` 側に置いている**（自社栽培側ではない）。同じ頁の `VIGNOBLE` 欄が AOC 全体の数字（22 climats / 70 ha / 3 300 hl）であり、自分の区画を 1 つも挙げていないことも整合する。**<br>⚠️ 🔴 **ただし造り手は Chassagne について「買いブドウである」と**明言していない**。Artisan 側の説明（`partenariats pluriannuels` / `prendre le relais sur la vinification et sur l'élevage`）には `notamment sur la Côte de Nuits` の限定が付く。**分類は確定、個別の調達形態は造り手が言っていない**。**<br>🔴 **1er cru `Les Chenevottes` ではない（OBP は村名のみ、価格 $335）。ただし印字だけでは 1er cru を完全には排除できない**<br>🏛 **COLA 側の対応候補: `23131001001007`（2023-05-16、添付 `Chassagne_Montrachet_FL.jpg`）と `26205001000397`（2026-07-30、`100% Chardonnay`、MASSANOIS）。**前者は 2023 年 5 月承認なので 2023 年産ではありえない**（収穫は同年 9 月）。後者は 2026 年 7 月 30 日承認で、OBP の 2026 年 8 月版メニューに間に合う時期だが、`Wine Vintage` 欄は空** |

### 🔴 `_parts.label = null` の分類 —— **2 行とも `absent`。今回は枠組みが合っている**

🔴 **ラベル実物（Chablis Grand Cru Les Preuses、実体取得・JPEG 検証済み）を読んだうえでの判断である。**

🔴 **`absent` を支える根拠（3 点、いずれも実測）:**
1. 🔴 **ラベルのブランド行は `CHAMPY` 単独であり、その下は `CHABLIS GRAND CRU` → `APPELLATION … CONTRÔLÉE` → `Les Preuses` の順。**すなわち Champy のラベル書式では、アペラシオン行の下に来るのは **climat 名（lieu-dit）** であって創作キュヴェ名ではない。**
2. 🔴 **造り手のレンジ 32 件のうち、創作名を持つのは `Cuvée Edme`（Bourgogne 赤白）**だけ**である。残りはすべてアペラシオン名か climat 名。**🏛 **COLA の `Fanciful Name` 21 種を見ても、`SIGNATURE` と `CUVEE EDME` と `VIEILLES VIGNES` を除けばすべて climat 名である。**
3. 🔴 **OBP の 2 行はいずれもアペラシオン名のみを刷り、`_parts.printed_rest` が `appellation_display` と完全一致する（`Chablis` / `Chassagne-Montrachet`）。運ぶべきキュヴェ名が無かった。**
🔍 **メニュー側の陽性対照: 同じ `FRANCE | WHITE > BURGUNDY` 節の他行はキュヴェ名を現に運んでいる（canonical 側に `"Le Concis du Champs"`・`"Les Morgeots"`・`"Boudriotte"` 等が存在することから、この転記経路はキュヴェを運べる）。運ばれなかったのは、運ぶものが無かったからである蓋然性が高い。**

🔴 **したがって本件の `null` は、Jamet（生産者スコープでは template にキュヴェ行が在るのに `absent` と刻まれた）とは違い、**生産者スコープでも `absent` が正しい**。`Cuvée Edme` という例外が 1 つあるので「template にキュヴェ行が無い」とまでは言えないが、**当該 2 本については `absent` で矛盾しない**。**

---

## Staff Notes

### 🔴 芯 3 点

🔴 **① 「ブルゴーニュ最古のワイン商、1720 年から。ボーヌの街なかの、エッフェル様式の蔵で熟成させる。」**
✅ 🏢 🔴 **`1720` は造り手・BIVB・ラベル（`DEPUIS 1720`）の 3 系統で一致する、この卓で最も安全に出せる数字である。**1890 年建造の cuverie / chais / caves は 2010 年に Monuments Historiques に登録されている。**Pasteur が低温殺菌法の実験をこの蔵で行い、Claude Champy（4 代目）が協力したという物語も造り手が公表している（⚠️ 造り手の自己記述として紹介すること）。**

🔴 **② 「同じメゾンの中に、2 つの顔がある。造り手自身がそれを分けて表示している。」**
✅ 🔴 **`Nous sommes Vignerons` ＝ Côte de Beaune の自社畑 21 ha（Pernand-Vergelesses 中心、大部分が有機）。`Notre savoir-faire d'Artisan` ＝ 複数年契約の栽培パートナーから引き取り、**醸造と熟成を自分がやる**側。**
🔴 **今夜の 2 本は**どちらも後者側**である。Chassagne は造り手が Artisan 側に置いており、Chablis は法令上ヨンヌ県産のブドウでしかありえず、Champy の畑は 1 本もコート・ド・ボーヌにある。**これは欠点ではなく、300 年ネゴスであることの本体である。**そう言えばよい。**

🔴 **③ 「熟成は 1 ワインあたり平均 2 樽を超えない。」**
✅ 🔴 **`des élevages longs (pouvant aller jusqu'à 16 mois) qui n'excèdent pas 2 pièces par vin en moyenne`。**これが本 run で得られた唯一の定量的な醸造情報であり、メゾンの性格（多数の極小ロット）を 1 文で説明する。**造り手自身の言葉なので安全に引用できる。**

### ⚠️ 言ってはいけないこと（must-not-say）

🔴 **本ドシエはネゴス／ドメーヌの二重性と所有者交代を扱うため、この節が最も重要である。**

⚠️ **① 「この Chablis は Champy の自社畑のもの」と言ってはならない。**
🔴 **🏛 AOC Chablis CDC は収穫地を Yonne 県 17 コミューンに限定する。🏢 BIVB は Champy の自社畑を `21 hectares … on the Côte de Beaune` と書く。**Champy はシャブリに畑を持たない。**ラベルも `MIS EN BOUTEILLE PAR CHAMPY À BEAUNE` であって `à la propriété` ではない。

⚠️ **② 「この Chassagne は Champy が自分で育てたブドウ」と言ってはならない。**
🔴 **造り手自身が `Notre savoir-faire d'Artisan` の側に置いている。**⚠️ **同時に、「買いブドウです」と**断定しても**ならない —— 造り手はこの 1 本について調達形態を明言していない。安全な言い方は「造り手はこれを、自社畑ではなく、長年の栽培パートナーから引き継いで醸造・熟成する側のワインとして紹介しています」。

⚠️ **③ 「1720 年創業の、300 年続く同じ会社」と言ってはならない。**
🔴 **🏛 登記上の現存法人は `CHAMPY` SAS（SIREN 328221874、`date_creation 1983-09-17`）である。旧 `SA CHAMPY` は 2006 年に、`CHAMPY HOLDING` は 2014 年に閉鎖されている。**さらに家系も 1904 年時点で姓が `Josserand` に移っている。**「1720 年に始まった商号」と言うこと。

⚠️ **④ 「独立系の家族経営」と言ってはならない。**
✅ 🔴 **造り手自身が `Maison Champy intègre AdVini (octobre)`（2016 年）と年表に書いている。**🏛 **`CHAMPY` の Président de SAS `LECCIA ANTOINE`（1966-06）は `ADVINI PATRIMOINE` の Gérant でもある。**⚠️ **ただし「AdVini が何%を保有するか」は本 run で取れていない。**持株比率を語らないこと。**

⚠️ **⑤ 「Champy はオーガニック」と平板に言ってはならない。**
🔴 **🏛 Agence Bio の `SCEV DOMAINE CHAMPY` は 2025 年管理年に **AB・C2・C1 の 3 状態が同時に立っている**（＝ 一部区画はまだ転換中）。**✅ **造り手も `une grande partie`（大部分）としか書いていない。**🔴 **さらにネゴス法人側の認証は `Préparation / Stockage` であって、**買ったブドウが有機であることを意味しない**。今夜の 2 本はどちらもネゴス側である。**「有機のワインです」と出さないこと。**

⚠️ **⑥ 「Champy は HVE」と言ってはならない。**
🔴 **🏛 HVE 公式 annuaire（md5 `19eb9c2c…`）に載っているのは支配下の `SCEA Domaine Laleure Piot`（認証日 `2024-05-02`）**だけ**であり、`CHAMPY` も `DOMAINE CHAMPY` も 1 行も無い。**しかも 2024-05-02 は Chassagne 2023 の収穫より後であり、Laleure-Piot は Pernand の営農体で Chablis を作らない。**どちらのボトルにも届かない。**

⚠️ **⑦ 「Champy の Chablis といえばグラン・クリュのプルーズ」と、今夜のボトルに接続してはならない。**
🔴 **`Chablis` と `Chablis Grand Cru` は **別の AOC** である（前者 2023-12-11 homologué、後者 décret n° 2011-1583 du 17 novembre 2011）。**COLA とラベルで実証された `Les Preuses` は Grand Cru であり、$125 の村名 Chablis とは別物である。

⚠️ **⑧ 「公式サイトに無いから、これは Champy のワインではない／メニューの誤記だ」と言ってはならない。**
🔴 **本 run の実測がそれを反証した —— 🏛 COLA には Chablis・Viré-Clessé・Rully・Saint-Aubin・Blagny が在るが、✅ サイトの 32 件には 1 つも無い。**サイトは実際の瓶詰めレンジの部分集合である。**

⚠️ **⑨ 「Domaine Laroche と同じもの／姉妹ワイン」と言ってはならない。**
✅ 🔴 **造り手が書いているのは `JEAN-BAPTISTE MOUTON … préside … depuis 2023, tout comme le Domaine Laroche à Chablis`（**同じ人物が両方を率いている**）までである。**Champy の Chablis が Laroche 由来だとは、造り手も登記も 1 語も述べていない。**推測を卓上に持ち込まないこと。

⚠️ **⑩ ボーヌの別の Champy／シャンパーニュの Champy と混同してはならない。**
🔴 **🏢 BIVB の名簿には `Champy Boris`（21190 Nantoux）の fiche が別に在る。🏛 HVE には `SCEV POMPON CHAMPY`（51700 Festigny、シャンパーニュ）が在る。🏛 企業登記には `FLORENCE CHAMPY`（51530 Mancy、01.21Z）と `ODILE CHAMPY`（21220 Brochon）が在る。**すべて別人である。**

⚠️ **⑪ 2023 年・2024 年について、造り手の言葉として何かを語ってはならない。**
🔴 **✅ 造り手のヴィンテージ別情報は、現行サイト・📄 archive 1 943 URL・EC・fiche PDF の**どこにも存在しない**。`Chassagne-Montrachet` の官能記述はヴィンテージ非依存の常設文である。**「2023 年は…」と接続しないこと。**

⚠️ **⑫ ラベルの `13% vol.` を今夜のボトルの度数として言ってはならない。**
🔴 **本 run が読んだラベルは **2008 年産の Chablis Grand Cru Les Preuses** のものである。OBP の 2 本の度数はどの層からも取れていない。**

⚠️ **⑬ 「Maison Champy と Domaine Champy は別の造り手」と言ってはならない（逆も同様）。**
🔴 **🏛 登記上、`DOMAINE CHAMPY`(403578974) の唯一の `Gérant et associé indéfiniment responsable` は法人 `CHAMPY`(328221874) である。**別会社だが、別の造り手ではない。**同時に、ラベルのブランド行は `CHAMPY` 単独であり、`Domaine Champy` と刷られたボトルを見たわけではない。**「ドメーヌ・シャンピー」という呼称を卓上で使わないこと。**

---

## Akio's Insight

🖋 *（Akio 専用。空欄のまま残すこと。）*

---

## Canonical Conflict

🔴 **本節は escalation のみである。canonical・`REGISTER.md`・`mapping.json`・`shells.json` を一切書き換えていない。**

### ① 🔴 canonical に `Champy` は**どこにも無い**（absent everywhere）

🔍 **canonical 928 件を全フィールド JSON 文字列化して `champy`（大小無視）に当てた。**ヒット 0 件**。第三者評言の散文の中にも 1 度も現れない。`grenier a sel` / `grenier à sel` も 0 件。**
🔍 **`producer` 異なり数は実測 383（`CDX-69`。384 ではない）。**
🔍 **matcher `mapping.json`（768 行）にも `champy` は **0 行**。**
🔍 **一方 store `shells.json`（1 047 shell）には **5 shell** が立っている（producer 1・product 2・release 2）。**
🔴 **すなわち Jamet（canonical 0・matcher 0・store 3 段）と同じ「absent everywhere」だが、本件は **OBP 2 行が 1 つの producer shell に正しく束ねられている**点で store 層の挙動が良い。**

### ② 🔴 `_collision_risk: LOW` は実測で誤りである

🔴 **`Champy` は 3 つの独立した層で分岐する:**
- 🏛 **企業登記 `?q=Champy` → `total_results: 1 232`。うち Beaune の Champy 系は 5 法人（現存 3・消滅 2）。ワイン業の同名別人として `FLORENCE CHAMPY`(51530 Mancy, 01.21Z)・`ODILE CHAMPY`(21220 Brochon)・`CAVE DE CHAMPY`(54210) が在る。**
- 🏢 **BIVB の producer fiche が **2 本**（`champy-beaune-21200` と `champy-boris-nantoux-21190`）。同じ機関の同じ名簿の中で分岐している。**
- 🏛 **HVE annuaire に `CHAMPY` を含む行が 3 件、**うち 1 件はシャンパーニュの実在栽培者 `SCEV POMPON CHAMPY`**。**
🔴 **さらに Champy 系の内部でも `CHAMPY`(46.34Z ネゴス) / `DOMAINE CHAMPY`(01.21Z 営農) / `DOMAINE LALEURE-PIOT`(01.21Z 営農) の 3 法人に分岐する。**`LOW` は成り立たない。**

### ③ 🔴🔴 `CDX-87` が米国連邦登録簿の中で再現した —— **ブランド文字列の選択で 381 件が 102 / 279 に割れる**

🔴 **🏛 TTB COLA をブランド名で 2 回叩いた:**
- 🔴 **`Brand Name = CHAMPY` → 102 件（2015–2024）。**
- 🔴 **`Brand Name = MAISON CHAMPY` → 279 件（2015–2026）。**
🔴 **2 つの結果集合は互いに素である（前者の全 102 件の `Brand Name` は `CHAMPY`、後者の全 279 件は `MAISON CHAMPY`）。COLA のブランド検索は部分一致ではない。**
🔴 **OBP の印字は `Champy` である。素直に `CHAMPY` で引くと **279 件を丸ごと取り逃す** —— そしてその 279 件の側にこそ、OBP の 2 本に対応する COLA（`25171001000018` Chablis / `26205001000397` Chassagne-Montrachet）と、Chablis Grand Cru を証明したラベル（`20219001000025`）がある。**
🔴 **`CDX-87` は「曖昧な生産者一致に `exact` が刻印される」問題だった。本件はその**外部登録簿版**であり、matcher の問題ではなく **調査手順の問題**である。**生産者名の照会は、少なくとも「素の商号」と「Maison/Domaine 冠つき」の 2 通りを叩くこと**を手順に固定すべきである。CTO に上げる。**

### ④ 🔴 store には在って matcher には無い

🔍 **`shells.json` に 5 shell（`source_line_no` 514 / 515）が在るのに、`mapping.json` 768 行には `champy` が 1 行も無い。**
⚠️ **`mapping.json` の 768 行が OBP intake 704 行とどう対応するのかは本 run の範囲外であり、調査していない（`D-2026-08-05-13`: 変更範囲のみ検証）。**両者の被覆関係が設計どおりかを確認する必要がある。**escalate のみ。**

### ⑤ 工学的所見（**新規 2 件・いずれも本 run の実測**）

🔴 **(a) 公的 CSV の**行数は陽性対照として使えない**（`CDX-78` / `D-2026-08-08-10` の続き）。**
🔴 **HVE annuaire（md5 `19eb9c2c48978f71f08eee0b1898e5ae`、同一ファイル）に対し、`splitlines()` → 25 446、`split('\r\n')` → 25 331、`csv.reader` → 25 330 と、**3 つの正しく見える読み方が 3 つの値を返した**。原因はフィールド内部に埋め込まれた裸の `LF` が 116 個あることである（`CRLF` は 25 330 個）。**
🔴 **Batch 22 は同一ファイルを「25 329 行」と記録しており、これは `csv.reader` 値と一致する（正しい）。本 run が最初に得た 25 446 が誤りである。**
🔴 **`D-2026-08-08-10` は「`grep` を使わず Python で明示デコードせよ」と定めた。本 run はその通りにして、なお 116 行ずれた。**「Python で読んだ」だけでは不十分で、CSV は CSV パーサで読む必要がある。**そして行数は「陰性主張の陽性対照」として不安定である —— 2 つの run が同じファイルについて違う行数を報告しうる。CTO に上げる。**

🔴 **(b) `file` の PDF 頁数が **0** になることがある。**
🔴 **AOC Chablis Grand Cru の CDC（`document_administratif-a7483330-…`、md5 `3d894dd1f918429158902b7053263909`、463 300 B）に対し `file` は `PDF document, version 1.6, 0 pages` と報告するが、`pdftotext -layout` は全文を正常に抽出する。**
🔴 **Batch 22（Jamet）は「`file` の頁数と PDF 本文のフッタが一致しない」ことを記録した。本件はそれを一段強める —— **頁数が誤るのではなく 0 になる**。頁数を PDF の同定・健全性判定に使ってはならない。**

🔴 **(c) `D-2026-08-08-03` の decoy が再発した（形は既知だが、**トリガが新しい**）。**
🔴 **`Chassagne-Montrachet` の cahier des charges を探すと、`COTEAUX BOURGUIGNONS` の CDC が返る。原因は、`Chassagne-Montrachet` が**他 AOC の `aire de proximité immédiate` のコミューン列挙に頻出する**ことである。すなわち「AOC 名で全文検索する」という手順は、**コミューン名と一致する AOC 名（Chassagne-Montrachet, Pommard, Volnay, Chablis …）については構造的に decoy を返す**。ブルゴーニュはこの形の AOC が大半である。CTO に上げる。**

### ⑥ 🔴 canonical のブルゴーニュ白は「ボーヌのネゴス」を 1 軒しか持たない

🔍 **canonical の `chablis` を含むレコードは 19 件、`chassagne` を含むレコードは 14 件ある。**
🔍 **Chablis 側の生産者: `Bessin-Tremblay`(2)・**`Domaine Drouhin-Vaudon`**(1)・`Domaine Laroche`(2)・`Domaine Billaud-Simon`(2)・`Domaine François Raveneau`(1)（他はシャンパーニュ／サンセールの散文一致）。**
🔍 **Chassagne 側の生産者: `Jean-Claude Ramonet`・`Bernard Moreau et Fils`・`Domaine Hubert Lamy`・`Maison Chanterêves`・`Pierre Girardin`・`Armand Heitz` ほか。**
🔴 **注目すべき 2 点:**
1. 🔴 **canonical は既に **`Domaine Laroche`**（Champy と同じ AdVini 傘下、Chablis）を 2 件持っている。**姉妹ハウスは在るが Champy は無い。**
2. 🔴 **canonical の Chablis 生産者のうち、**ボーヌ拠点のネゴスの Chablis 部門**は `Domaine Drouhin-Vaudon`（Maison Joseph Drouhin の Chablis 名義）1 件のみである。**すなわち canonical は「ボーヌのネゴスが造る Chablis」という形をすでに 1 件だけ知っている。Champy はその 2 例目になる。**
⚠️ **canonical にネゴスの Chablis をどう入れるか（生産者名を `Champy` とするか `Maison Champy` とするか、ネゴスと営農を 1 生産者に畳むか）は方針判断である。**本書は決めない。** → §Open Questions 9

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09` / `CDX-93`）

🔴 **Champy は「創業 300 年」「所有者交代あり」「薄い一次情報」という、`CDX-93`（捏造 AI 公式サイト）が最も出やすい条件を 3 つとも満たす。したがって**造り手サイトを 1 行も使う前に**真正性を閉じた。**

| ドメイン | 判定 | 根拠（**ハード識別子 4 系統の収束**） |
|---|---|---|
| ✅ 🔴 **`www.maisonchampy.com`** | ✅ 🔴 **採用（造り手署名層）** | 🔴 **(1) 🏛 Agence Bio（国の有機登録簿）が SIRET `32822187400022`（`SAS CHAMPY - MAISON CHAMPY`）の `typeSiteWeb: Site Officiel` として **`https://www.maisonchampy.com/`** を登録している。**公的登録簿がこのドメインを公式と宣言している**。**<br>🔴 **(2) 🏢 BIVB の公式 fiche が連絡先として `http://www.maisonchampy.com` を掲げる。**<br>🔴 **(3) ✅ `mentions-legales` の発行者住所 `12, place de la Halle, 21 200 Beaune` が、🏛 Agence Bio の `SAS CHAMPY` の `Lieux de vente` `12 Place de la Halle 21200 Beaune`（緯度経度まで登録）と**完全一致**する。**<br>🔴 **(4) 🏛 RDAP: `registration 2016-12-23`（**9 年 8 か月**）、Gandi NS。✅ 造り手年表の `2016 … intègre AdVini (octobre)` の 2 か月後にあたり、所有者交代のタイミングと整合する。**<br>🔴 **(5) ✅ 役員名の一致 —— サイトが名指しする `Jean-Baptiste Mouton`（DG）・`Dimitri Bazas`（技術部長）は、🏛 登記の `MOUTON JEAN-BAPTISTE`（`CHAMPY` の Directeur Général）・`BAZAS DIMITRIOS`（`DOMAINE LALEURE-PIOT` の Gérant、Agence Bio では `DOMAINE CHAMPY` の gerant）と一致する。**<br>⚠️ **頁上に SIREN / RCS / TVA の記載は**無い**（フランス法の要求を満たしていないが、これは不備であって偽装の証拠ではない）。照合は上記 5 系統で行った。**<br>⚠️ **`Création technique: Agence Talky Walky` / `Création graphique: Atelier XY` / `Hébergement: PlanetHoster` を明記しており、AI 生成サイトに典型的な「制作者不明」ではない。** |
| ✅ **`boutique.maisonchampy.com`** | ✅ **採用（同一事業者の EC）** | **同一登録ドメインのサブドメイン。`mentions-legales` の連絡先 `boutique.champy@maisonchampy.com` と整合。Magento。**⚠️ **商品価格・在庫は事実源として使用していない** |
| ⚠️ 🔴 **`champy.com`** | ⚠️ 🔴 **旧公式ドメイン。現在は web として不在** | 🔴 **🏛 RDAP `registration 1997-10-24`（**28 年 9 か月**）、`expiration 2026-10-23`、OVH NS。**登録は生きている**。**<br>🔴 **しかし HTTPS 接続は `Recv failure: Connection reset by peer`。**<br>📄 **CDX 922 URL（2002–2016 が本体）。旧サイトのキュヴェ頁は URL にヴィンテージを持っていた（例 `clos-de-vougeot-grand-cru_389-champy-2013.html`）。**<br>🔴 **本 run はこのドメインの archive を `📄` として扱い、`✅` とは混ぜていない。** |
| ❌ **`champy-wines.com`** | ❌ **存在しない** | **CDX 0 件。**⚠️ **「存在しない」と書けるのは archive 上の話であり、現在の DNS を確認したわけではない** |
| 🔴 ❌ **小売・評論・アグリゲータ** | 🔴 **事実源として全面却下** | 🔴 **検索結果に現れたが 1 つも開いていない。本ドシエに 1 語も入っていない。**<br>🔴 **Wikipedia は使用していない（プロジェクト全体で禁止）** |

### ✅ 造り手が現に公開しているもの（すべて 2026-08-08 取得）

- ✅ `https://www.maisonchampy.com/robots.txt` → 🔴 **Drupal 標準。`Disallow` は `/core/`・`/profiles/`・`/admin/`・`/comment/reply/`・`/search/`・`/user/*`・`/media/oembed`・`/index.php/*` 等の**管理系のみ**。**コンテンツ頁（`/les-vins`・`/nos vins の個別頁`・`/3-siecles-dhistoire` 等）はすべて許可されている**。本 run の取得は許可パスに限定した**
- ⚠️ `https://www.maisonchampy.com/sitemap.xml` → 🔴 **`Simple XML Sitemap` が生成しているが **URL は 2 本のみ**（`/` と `/en`、`lastmod 2022-06-15`）。**サイト構造の列挙には使えない**。列挙は 📄 CDX と HTML のリンク抽出で行った**
- ✅ `/` および `/en`（トップ。🔴 **フッタが `Domaine Laroche` と `AdVini` に外部リンク**）
- ✅ 🔴 `/les-vins` および `/en/wines`（🔴 **2 分類 `Nous sommes Vignerons` 19 件／`Notre savoir-faire d'Artisan` 13 件の全列挙**）
- ✅ 🔴 `/la-philosophie-de-la-maison`（🔴 **`21 hectares`・`une grande partie … en Agriculture biologique`・`partenariats pluriannuels`・`prendre le relais sur la vinification et sur l'élevage`・`élevages longs (pouvant aller jusqu'à 16 mois) qui n'excèdent pas 2 pièces par vin en moyenne`・Aux Cras / Clos de Bully / Corton-Charlemagne**）
- ✅ 🔴 `/3-siecles-dhistoire`（🔴 **1720 → 2018 の年表。`2016 … intègre AdVini (octobre)` を含む。HTML の `section date dateNN` 単位で年と本文の対応を検証済み**）
- ✅ 🔴 `/lequipe`（🔴 **Bazas（技術部長・約 20 年）／Zanaboni（醸造長・**2024 年初から**）／Mouton（DG・**2023 年から、Domaine Laroche も**）**）
- ✅ `/lempreinte-des-grands-hommes`（Eiffel 様式の 1890 年建造、Pasteur と Claude Champy、1889/1900 パリ・1904 セントルイスの金賞）
- ✅ `/le-vignoble` および `/en/vineyard`（区画マップ。⚠️ **Côte de Beaune と Côte de Nuits のみ。Chablis は無い**）
- ✅ 🔴 `/chassagne-montrachet` および `/en/chassagne-montrachet`（🔴 **`100% Chardonnay`・AOC 全体の `22 climats / 70 ha / 3 300 hl`・官能記述**）
- ✅ 🔴 `/pdf/46`（🔴 **`Chassagne-Montrachet` の fiche produit。`PDF 1.4`・1 頁・389 387 B・md5 `f5f7e123f10332ad61ad1a7b63c2992b`。内容は web 頁と同一**）
- ✅ `/mentions-legales` および `/en/legal-notice`（発行者同定。⚠️ **SIREN / RCS / TVA の記載なし**）
- 🔴 ❌ `/en/chablis` → **HTTP 404**（実測）
- 🔴 ❌ `boutique.maisonchampy.com/chablis.html` → **HTTP 404**（実測）
- ✅ `boutique.maisonchampy.com/robots.txt` および `/chassagne-montrachet.html`（HTTP 200・73 480 B）

### 📄 Internet Archive（同一ドメイン。`✅` とは混ぜない）

- 📄 🔴 **CDX 3 ドメイン計 **1 943 URL**（`maisonchampy.com` 683 ／ `champy.com` 922 ／ `boutique.maisonchampy.com` 338）。詳細は header 表。**
- 📄 🔴 **`https://web.archive.org/web/20220815id_/https://www.maisonchampy.com/en/wines`（17 236 B）→ 🔴 **2 分類・32 アペラシオンの構成が現行と完全一致**。`Chablis` の出現 0。フッタの `Domaine Laroche` / `AdVini` リンクも 2022 年時点で既に存在。**
- 📄 🔴 **CDX 全 1 943 URL に対する `chablis` の一致 —— **0 本**。**
- 📄 **`champy.com` の旧サイトはキュヴェ頁を URL にヴィンテージ付きで持っていた（`…_51-champy-2008.html` / `…_273-champy-2011.html` / `…_389-champy-2013.html`）。**⚠️ **いずれも 2008–2013 年産であり、OBP の 2023／2024 には届かない。**
- ⚠️ 🔴 **`CDX-45` に関連する論点（**判断せず記録のみ**）: ✅ `mentions-legales` の「Propriété intellectuelle et industrielle」条項は **`Tous les droits de reproduction sont réservés … La reproduction de tout document publié sur ce site est uniquement autorisée pour un usage personnel. Toute reproduction et utilisation de copies réalisées à d'autres fins étant expressément interdites.`** と定める。これは**複製**の制限であって**自動取得**の禁止ではなく、`robots.txt` はコンテンツ頁を明示的に許可している。**厳密には `CDX-45` の型（ToS が自動取得を禁じ robots.txt が許す）には**該当しない**。**⚠️ **ただし「研究目的の引用が `usage personnel` に当たるか」は本書が決める問題ではない。**本 run は事実データと最小限の原文引用に留め、頁の複製・再配布は行っていない。Akio の裁定待ちとして記録する。** → §Open Questions 10
- ⚠️ **📄 archive 層についても同様に、2022 年版の頁に独自の ToS は無く、`mentions-legales` の同条項が当時から掲示されていたと推定されるが、**archive 上の `mentions-legales` を取得して確認してはいない**。**推定であることを明示する。**

### 🏛 公的登録・法令一次資料（すべて 2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Champy&per_page=25`** | 🔴 **`total_results: 1 232`。姓・地名として全国に分布。ワイン業の同名別人 3 件を分離** |
| 🏛 **同 `?q=CHAMPY&code_postal=21200`** | 🔴 **22 件。Beaune の Champy 系 5 法人（328221874 / 403578974 / 802792960 / 378818348 / 520720723）を摘出** |
| 🔴 🏛 **同 `?q=328221874`** | 🔴 **`CHAMPY` 全項目。SAS(5710) / siège SIRET `32822187400022` / siège NAF `46.34Z`・企業 NAF `64.20Z` / TVA `FR10328221874` / `date_creation 1983-09-17` / `nombre_etablissements 5` / `categorie_entreprise ETI` / `est_bio true`・`liste_id_bio [107855]` / `est_patrimoine_vivant true` / `finances 2024: ca 3 600 943, resultat_net −955 529` / Président `LECCIA ANTOINE`(1966-06)・DG `MOUTON JEAN-BAPTISTE`(1973-05)** |
| 🔴 🏛 **同 `?q=403578974`** | 🔴 **`DOMAINE CHAMPY` 全項目。`nature_juridique 6597` / NAF `01.21Z` / SIRET `40357897400012` / `date_creation 1996-01-23` / `est_bio true`・`[107856]` / 🔴 **`dirigeants` は法人 `CHAMPY`(328221874) 単独、資格 `Gérant et associé indéfiniment responsable`** |
| 🔴 🏛 **同 `?q=802792960`** | 🔴 **`DOMAINE LALEURE-PIOT`。`6597` / `01.21Z` / 同一住所 / `date_creation 2014-06-01` / Gérant `BAZAS DIMITRIOS`(1964-02) ＋ 法人 `CHAMPY`・`DOMAINE CHAMPY`** |
| 🏛 **同 `?q=378818348` / `?q=520720723`** | 🔴 **`SA CHAMPY`（`etat C`・`date_fermeture 2006-06-30`）／ `CHAMPY HOLDING`（`etat C`・`date_fermeture 2014-06-30`）** |
| 🔴 🏛 **同 `?q=ADVINI` / `?q=339635104`** | 🔴 **`ADVINI`(896520038, 46.34Z, ETI, Saint-Félix-de-Lodez) ／ `ADVINI PATRIMOINE`(339635104) の Gérant が **`LECCIA ANTOINE`（生年月 `1966-06`）**、associé に `ADVINI` と `SAS OGIER`(572621035)。**`CHAMPY` の Président と氏名・生年月が一致する** |
| 🔴 🏛 **`opendata.agencebio.org/api/gouv/operateurs/?siret=32822187400022`** | 🔴 **`nbTotal 1` / `SAS CHAMPY - MAISON CHAMPY` / numeroBio `107855` / `FR-BIO-10` Bureau Veritas / `ENGAGEE` / `dateEngagement 2009-12-30` / `dateArret null` / activites `[Préparation, Stockage]` / productions `[Vins de raisin (AB, 2025)]` / 🔴 **`siteWebs[0] = https://www.maisonchampy.com/ (Site Officiel)`** / 住所 `5 RUE DU GRENIER SEL` ＋ `12 Place de la Halle`(Lieux de vente)** |
| 🔴 🏛 **同 `?siret=40357897400012`** | 🔴 **`nbTotal 1` / `SCEV DOMAINE CHAMPY` / `107856` / `ENGAGEE` / `dateEngagement 2007-10-24` / `dateArret null` / activites `[Production]` / 🔴 **productions `Raisin de cuve` の état が `AB` + `C2` + `C1`（いずれも anneeReferenceControle 2025）** / gerant `M. BAZAS Dimitri` / 住所 `3-5 rue du grenier à Sel` ＋ `39 route de Pommard`(Lieux d'activité)** |
| 🏛 **同 `?siret=47120450300018`（陽性対照）** | **`nbTotal 1` / `SOCIETE DU CHATEAU RIEUSSEC`。経路が生きていることの確認** |
| 🔴 🏛 **`static.data.gouv.fr/.../annuaire-des-exploitations-hve-juin-2025.csv`** | 🔴 **md5 `19eb9c2c48978f71f08eee0b1898e5ae`、3 240 226 B、**csv.reader で 25 330 レコード**（`splitlines()` は 25 446 を返す＝誤り、§Canonical Conflict ⑤(a)）。🔴 **`SCEA Domaine Laleure Piot / 3 rue du grenier à sel / 21200 / Beaune / VITICULTURE / NON / 02/05/2024`**。`CHAMPY`・`DOMAINE CHAMPY` は**不在**。陽性対照 `21200` 18 行・`CHÂTEAU` 737 行。同名の非ブルゴーニュ 3 行を分離**<br>🔴 **`CDX-78`/`D-2026-08-08-10` に従い `grep` を一切使わず Python の明示 `decode('latin-1')` で読んだ** |
| 🔴 🏛 **`info.agriculture.gouv.fr/boagri/document_administratif-0af98f63-b92a-431b-9640-e1d48b921720/telechargement`** | 🔴 **AOC **Chablis** CDC。`PDF 1.5`・15 頁・666 894 B・md5 `9a2f56766dc7854caf2f864fbffe7b5e`。**本文で AOC 名を確認済み**。`homologué par l'arrêté du 11 décembre 2023`。🔴 **`aire de proximité immédiate` に `Beaune` を含む**。収穫は Yonne 県 17 コミューン。déclassement 条項に別 AOC の混入が無いことを実測確認** |
| 🔴 🏛 **同 `-a7483330-14bc-43ce-8ecf-73c452b19a11`** | 🔴 **AOC **Chablis Grand Cru** CDC。`PDF 1.6`・⚠️ **`file` は 0 頁と報告**・463 300 B・md5 `3d894dd1f918429158902b7053263909`。`décret n° 2011-1583 du 17 novembre 2011`** |
| 🔴 ❌ **同 `-c0994b17-a8d3-43fa-bcf3-e5b7aecd01b3`** | 🔴 ❌ **`PDF 1.5`・23 頁・800 953 B・md5 `9a236d63cb4b0e0fbadbf04ee07f9f6a`。本文は **COTEAUX BOURGUIGNONS**。`Chassagne-Montrachet` の検索結果として返った decoy。不採用** |
| ⚠️ 🏛 **`Chassagne-Montrachet` の CDC** | ⚠️ 🔴 **本 run で到達できず。BO-AGRI 検索・`inao.gouv.fr/produit/…`（HTTP 404）・`inao.gouv.fr/Rechercher`（HTTP 404）をいずれも試した。**Chassagne の法令規定は本書に 1 行も入っていない** |
| 🔴 🏛 **RDAP `rdap.verisign.com/com/v1/domain/maisonchampy.com`** | 🔴 **`registration 2016-12-23T13:06Z` / `expiration 2026-12-23` / NS Gandi** |
| 🔴 🏛 **同 `/champy.com`** | 🔴 **`registration 1997-10-24T04:00Z` / `expiration 2026-10-23` / NS OVH** |

### 🔴🔴 TTB COLA —— **本 run で完全に通った。challenge に遭遇しなかった**

🔴 **`D-2026-08-07-04` / `D-2026-08-08-02` / `CDX-46` に従い、他の生産者・他の agent・他の batch から何も継承せず、本 session で自分で叩いた。**

| probe | エンドポイント | 結果 |
|---|---|---|
| 🔴 **陽性対照** | **`GET https://www.ttb.gov/`** | 🔴 **HTTP 200 / 118 518 B / `file` = `HTML document text, UTF-8`。TTB 本体は生きている** |
| 🔴 **A（検索フォーム）** | **`GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 39 060 B / md5 `7b4d20759d67d61beb26f457bbed087f`。🔴 **`TSPD` / `captcha` / `bobcmn` の一致は 0**。検索フォームの実体（`searchCriteria.*` の input）に到達** |
| 🔴 **B（検索実行・`CHAMPY`）** | **`POST publicSearchColasBasicProcess.do?action=search`（`productNameSearchType=B`）** | 🔴 **HTTP 200 / md5 `22e6f82dda0b922b1b063b0558eb9d06` / **`Total Matching Records: 102`** |
| 🔴 **C（検索実行・`MAISON CHAMPY`）** | **同上** | 🔴 **HTTP 200 / md5 `af4a29879135fcab5c093050bbefc8e9` / **`Total Matching Records: 279`** |
| 🔴 **D（結果一括保存）** | **`GET publicSaveSearchResultsToFile.do?path=/publicSearchColasBasicProcess`** | 🔴 **CSV 2 本を取得。`all102.txt`（8 919 B / md5 `330f213369ef4af71f9eb8a04f2b4a90`）・`all279.txt`（26 292 B / md5 `5e5bfc33d74a4be8d51fb41f3e77fb44`）** |
| 🔴 **E（明細 HTML）** | **`viewColaDetails.do?action=publicDisplaySearchBasic&ttbid=…`** | 🔴 **17 件取得。`Wine Vintage` / `Brand Name` / `Fanciful Name` / 輸入者を読んだ** |
| 🔴 **F（フォーム表示・添付ファイル名）** | **`viewColaDetails.do?action=publicFormDisplay&ttbid=…`** | 🔴 **17 件取得。**添付画像の**ファイル名**からアペラシオンを読んだ**（画像そのものは取得していない） |
| 🔴🔴 **G（ラベル画像・**本 session で 1 枚のみ**）** | **`publicViewAttachment.do?filename=Maison Champy 2008 Les Preuses White Chablis Grand Cru Front.jpg&filetype=l`** | 🔴🔴 **HTTP 200 / **29 739 B** / `file` = `JPEG image data, JFIF 1.01, 507x349, 3 components` / 🔴 **md5 `2660ac201758b01a6690752c86cb2f44`** |

🔴 **`CDX-46` / `D-2026-08-08-02`（action-scoped）に整合する観測 —— Batch 21・22 では基点の `publicSearchColasBasic.do` そのものが F5/BIG-IP TSPD の challenge を返したが、**本 session では同じ URL が素通しで 39 060 B の実フォームを返した**。「COLA は使えない」という一般化は成り立たない。**毎 session・毎 action で自分で叩くこと。**

🔴🔴 **`CDX-86` の遵守と、その**測定された代償**:**
🔴 **ラベル画像は**本 session を通じて 1 枚しか要求していない**。それが上表 G であり、**session 内で最初かつ唯一の画像要求**であるから、`CDX-86` の故障モード（「直前の画像が返る」）は原理的に発生しえない。md5 `2660ac201758b01a6690752c86cb2f44` は当該ファイルのものである。**
🔴 **代償: OBP の当該ワインに対応する COLA `25171001000018` の添付 `Chablis_FL.JPG` を**読めていない**。読めていれば、村名 Chablis のボトルの `mis en bouteille par …` 表示・度数・輸入者表示が 1 枚で確定した。**次 session の最優先取得対象である。** → §Open Questions 4

🔴 **本 run が COLA から確定させた事実:**
- 🔴 **ブランド `CHAMPY` 102 件（2015:25 / 2016:10 / 2017:28 / 2022:1 / 2023:37 / 2024:1）。ブランド `MAISON CHAMPY` 279 件（2015:20 / 2017:11 / 2018:52 / 2019:58 / 2020:45 / 2021:18 / 2022:9 / 2023:36 / 2024:14 / 2025:8 / 2026:8）。**
- 🔴 **現在の主要輸入者は `NY-I-15210` **MASSANOIS IMPORTS, Massanois, LLC / 443 Park Ave Ste 501, New York, NY 10016**（担当 NATHAN WASHBURN）。2024–2026 の記録はほぼすべてこの permit。**過去には `CA-I-15163` FOLIO WINE COMPANY (Napa)・`NY-I-21208` IMPERIAL WINE & SPIRITS (New York)。**
- 🔴 **`25171001000018`（2025-06-26・MASSANOIS・TABLE WHITE WINE）添付 = `Chablis_FL.JPG` / `Chablis_BL.JPG` / `Chablis_Neck.JPG`。**
- 🔴 **`26205001000397`（2026-07-30・MASSANOIS・TABLE WHITE WINE・`Grape Varietal(s): 100% Chardonnay`）添付 = `Chassagne_Montrachet_FL.jpg` ほか。**
- 🔴 **`23131001001007`（2023-05-16・MASSANOIS）添付 = `Chassagne_Montrachet_FL.jpg` ほか。**
- 🔴 **`20219001000025`（2020-08-10・FOLIO）添付 = `Maison Champy 2008 Les Preuses White Chablis Grand Cru Front/Back/Neck.jpg`。**
- 🔴 **`15062002000026`（2015-03-25・IMPERIAL・`Fanciful Name: LES FOURCHAUMES`・`Wine Vintage: 2013`）／ `15062003000002`（2015-03-17・`LES PREUSES`・`Wine Vintage: 2010`）。**
- ⚠️ 🔴 **`25171001000018` と `26205001000397` はいずれも `Wine Vintage` 欄が**空**である。COLA からヴィンテージを縛れない。**
- ⚠️ 🔴 **ヴィンテージが添付**ファイル名**にしか現れない例がある（`Maison Champy **2008** Les Preuses …`）。これは申請者が付けた文字列であって TTB のフィールドではない。**ファイル名のヴィンテージを TTB のデータとして引用しないこと。**

### 🏢 機関発行者（BIVB）

- 🏢 🔴 `https://www.bourgogne-wines.com/sitemap.xml` → 🔴 **HTTP 200・1 387 087 B・**`<loc>` 実測 4 194 件**。**Batch 22 が測定した 4 194 と完全一致する（陽性対照として有効）**
- 🏢 `https://www.bourgogne-wines.com/robots.txt` → **`Disallow` は `/gallery_files/*`・`/Light/`・`/accueil/l-agenda/`・`/accueil/actualites/`・`/espace-prive/`・`/service/`・`/*PHPSESSID=` 等。**producer fiche のパスは許可されている**
- 🏢 🔴 `…/winegrowers-and-expertise/passionate-men-and-women/champy-beaune-21200,2507,9363.html?…id=VINBOU000020018 8` → 🔴 **HTTP 200・95 065 B。`Founded in 1720…`・`21 hectares … Côte de Beaune … Pernand-Vergelesses`・生産アペラシオン 20 件・輸出 22 か国・住所・GPS・Cave de Prestige 選出**
- ⚠️ 🏢 **仏語版 URL（`/vignerons-et-savoir-faire/des-hommes-et-des-femmes-passionnes/…`）も取得したが、**同一バイト数（95 065 B）で英語コンテンツが返った**。言語切替が URL では効かない。仏語原文は取得できていない。**英訳（BIVB 自身が自動翻訳と注記）に依拠している**
- 🏢 🔴 **同 sitemap 内の `champy-boris-nantoux-21190,2507,9363.html`（`id=VINBFC000V50LUND`）＝ **別生産者**。開いていないが、URL の存在自体を同名分岐の証拠として記録した**

### 🔴 意図的に取得しなかった URL

| URL | 理由 |
|---|---|
| 🔴 **`en.wikipedia.org` / `fr.wikipedia.org` の Champy・Chablis・Chassagne-Montrachet 関連頁** | 🔴 **Wikipedia はプロジェクト全体で禁止。検索結果に現れたが 1 つも開いていない** |
| 🔴 **`www.advini.com`（親会社サイト）** | 🔴 **造り手署名層でも公的登録でもない。**所有関係は 🏛 登記と ✅ 造り手年表だけで論じ、親会社の自己申告を使っていない**（`D-2026-08-05-09` の精神） |
| 🔴 **`www.larochewines.com`（姉妹ハウス）** | 🔴 **別生産者の署名層。Champy の Chablis の根拠にならない。開いていない** |
| 🔴 **`certifie.bureauveritas.fr/organisme/64180` / `/55250`（Agence Bio が示す認証書 URL）** | ⚠️ **認証機関の個社頁。Agence Bio の opendata で `ENGAGEE` と日付が取れているため、追加取得の必要が無かった。**未取得であることを明示する** |
| 🔴 **`facebook.com/champywines` / `instagram.com/maisonchampy`** | 🔴 **SNS。造り手の署名層ではあるが、改変履歴が追えず引用の同定ができないため使用しない** |
| ⚠️ **`maisonchampy.com/core/`・`/admin/`・`/user/*`・`/comment/reply/`・`/search/`・`/index.php/*`** | 🔴 **造り手自身の `robots.txt` が `Disallow` している。**取得していない** |
| ⚠️ **`boutique.maisonchampy.com/index.php/*`・`/catalog/`・`/customer/`・`/checkout/`・`/*?`** | 🔴 **EC の `robots.txt` が `Disallow` している。**取得していない**。そのため EC 側の全商品一覧は列挙できていない（sitemap.xml も HTTP 404）** |
| 🔴 **`publicViewAttachment.do` の 2 枚目以降のラベル画像** | 🔴🔴 **`CDX-86` により **1 session 1 枚** に制限した。`Chablis_FL.JPG` を含む残りすべてを取得していない。**測定された損失として §Open Questions 4 に記録** |

**キャッシュ先**: `research/producers/_sources/champy/`（gitignored）
（`cdx/`＝`full_champy.com.txt` `full_maisonchampy.com.txt` `full_boutique.txt` `arch_wines_2022.html` ／ `insee/`＝`q_champy.json` `siren_*.json` `beaune.json` `q_ADVINI.json` ／ `agencebio/siret_*.json` ／ `hve/hve.csv` ／ `inao/cdc_A.pdf` `cdc_A.txt` `cdc_B.pdf` `cdc_B.txt` `cdc_C.pdf` `cdc_C.txt` ／ `bivb/sitemap.xml` `robots.txt` `fiche_champy.html` `fiche_champy_fr.html` ／ `site/`＝`fr_*.html` `en_*.html` `resp_*.html` `fiche_chassagne.pdf` `.txt` `rdap_*.json` ／ `cola/`＝`probeA.html` `ttb_home.html` `search_brand.html` `search_maison.html` `all102.txt` `all279.txt` `detail/*.html` `fd/*.html` ／ `labels/preuses_front.jpg`）

---

## Confidence

reached_70: YES
estimated_completeness: 86%
confidence: High

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **6 法人を SIREN で確定し、**ネゴス 1・営農 2・消滅 2** の縦の支配構造を登記だけで組み立てた。`DOMAINE CHAMPY` の唯一の Gérant が法人 `CHAMPY` であることが、négoce／domaine の関係を法形式として確定させた。**🔴 **🏛 Agence Bio の `activites`（`Préparation/Stockage` vs `Production`）が同じ分業を独立に裏づけた。**🔴 **ラベル実物でブランド行が `CHAMPY` 単独であることを確認した。**🔴 **`CDX-95` に従い NAF で screen せず、企業 NAF `64.20Z` と siège NAF `46.34Z` の食い違いを摘出した。**⚠️ **持分・議決権はフランスの登記が公表しないため unconfirmed** |
| 🔴 **Overview** | 🔴 **High** | ✅ **2 分類・21 ha・有機の程度・熟成方針を造り手の現行文で取得。**🏢 **BIVB fiche が規模・アペラシオン 20 件・輸出 22 か国を独立に与えた。**⚠️ **21 ha のアペラシオン別内訳は不明** |
| 🔴 **History** | 🔴 **High** | ✅ **1720 → 2018 の年表を造り手から全取得し、HTML 構造で年と本文の対応を検証した。**🏛 **登記の 1983/1990/1996/2006/2010/2014 と RDAP の 1997/2016 で骨格を補強。**🔴 **AdVini 統合（2016 年 10 月）が ✅ 年表・🏛 RDAP（2016-12-23）・📄 旧ドメインの崩落の 3 層で収束した。**⚠️ **Pasteur の逸話は造り手の自己記述のみで第三者裏づけなし。1720–1770 の一次資料も無い** |
| 🔴 **Location** | 🔴 **High** | 🔴 **AOC Chablis CDC を本文の AOC 名で検証して採用し、**`aire de proximité immédiate` に Beaune が在る**という本ドシエの法的キーストーンを原文で押さえた。**🔴 **Chablis Grand Cru CDC も別途取得。**🔴 **`COTEAUX BOURGUIGNONS` の decoy を摘出した（`D-2026-08-08-03`）。**⚠️ 🔴 **Chassagne-Montrachet の CDC は到達できず。本節に Chassagne の法令規定は 1 行も無い** |
| 🔴 **Farming** | 🔴 **High** | 🔴 **Agence Bio を 2 SIRET ＋陽性対照で引き、engagement 日（2007/2009）・`dateArret null` を確定し、**`AB`+`C2`+`C1` の同時併存**という平板化を許さない事実を摘出した（`CDX-76`/`CDX-90` の逆パターン）。**🔴 **HVE を公式 annuaire で確認し、載っているのが Laleure-Piot だけ・認証日 2024-05-02 が 2 本のどちらにも届かないことを確定した。**🔴 **同名 3 件（うちシャンパーニュの実在栽培者）を分離した。**⚠️ **Demeter / Biodyvin は未照会。耕起・被覆・処理内容も不明** |
| ⚠️ **Winemaking** | ⚠️ **Medium** | ✅ **`élevages longs (jusqu'à 16 mois)` と `n'excèdent pas 2 pièces par vin en moyenne` という定量記述、ネゴス側の `prendre le relais sur la vinification et sur l'élevage` を取得。**🔴 **Chassagne の fiche PDF を実体取得し、`VIGNOBLE` 欄が AOC 全体の記述であることを摘出した。**⚠️ 🔴 **しかし個別ワインの醸し・樽・発酵の細部は 1 つも公開されておらず、2023／2024 の数値は皆無** |
| ⚠️ **Style** | ⚠️ **Low-Medium** | ✅ **Chassagne の官能記述を原文で取得（本 run 唯一の該当記述）。**🔴 **ただしヴィンテージ非依存の常設文である。**🔴 **Chablis については造り手の記述が頁ごと存在しない。第三者評は不使用のため個別ノートを書いていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **✅ の 2 分類 32 件と 🏢 BIVB の 20 件を突き合わせ、**Chassagne が Artisan 側にあること**と **Chablis が両者に無いこと**を確定した。**🔴 **📄 2022 年 archive で同じ構成を確認し、2023／2024 を挟んで安定であることを示した。**🔴🔴 **さらに 🏛 COLA 381 件で「サイトは実際の瓶詰めレンジの部分集合」であることを実測で示し、OBP の 2 本に対応する COLA を特定した。**⚠️ **COLA の `Wine Vintage` 欄が空でヴィンテージが縛れない** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 件全走査で absent everywhere（`champy` 0 件）を確定し、matcher 0 行／store 5 shell の非対称を摘出した。**🔴 **`_collision_risk: LOW` が 3 層で誤りであることを示した。**🔴🔴 **`CDX-87` の外部登録簿版（`CHAMPY` 102 / `MAISON CHAMPY` 279 が互いに素）を新たに発見した。**🔴 **工学的所見を 3 件（CSV 行数の不安定・`file` の 0 頁・コミューン名 AOC の構造的 decoy）記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say **13 項目**。自社畑と買いブドウの取り違え、有機の平板化（AB/C2/C1）、ネゴス認証と栽培認証の混同、HVE のヴィンテージ越え、創業年と法人年齢の混同、`Chablis` と `Chablis Grand Cru` の混同、「サイトに無い＝無い」の誤推論、Laroche への飛躍、同名 4 者との混同、2023/2024 の捏造、他ヴィンテージの度数流用、Maison/Domaine の呼称、の**12 経路を塞いだ** |
| **総合** | 🔴 **High — staff-usable。reached_70: YES（~86%）。** | 🔴 **本ドシエは Batch 23 の主軸（négociant／domaine 分岐）を、**造り手・機関・登記・法令・ラベルの 5 層すべてで決着させた**。**<br>🔴 **OBP 2 行はどちらも「ネゴス側」で答えが出ている —— Chassagne は**造り手自身の分類**により、Chablis は**法令（収穫地の限定）とラベル（`MIS EN BOUTEILLE PAR CHAMPY À BEAUNE`）**により。**<br>🔴 **所有者（AdVini・2016 年 10 月）は造り手の年表と登記の役員照合で確定した。**<br>**欠けているのは ① Chassagne の cahier des charges、② 当該 Chablis のラベル画像（`CDX-86` により本 session では取得不可）、③ 2023/2024 の造り手データ全般、④ 21 ha のアペラシオン別内訳、⑤ AdVini の持株比率、⑥ Demeter/Biodyvin の照会。**<br>🔴 **①〜⑥ はすべて「言わない」で回避でき、目の前の 2 本の同定と説明はすでに閉じている。**<br>🔴 **`D-2026-08-08-09` の予測は正しかった —— `champy.com` が 1997 年から、`maisonchampy.com` が 2016 年から声を発し続けており、その声は 1 943 URL として回収可能だった。沈黙する生産者ではなかった。** |

---

## Open Questions

1. 🔴 **`Notre savoir-faire d'Artisan` は、買いブドウか、買いモストか、買いワインか。**
   ✅ **造り手が書くのは `partenariats pluriannuels de longue date` と `prendre le relais sur la vinification et sur l'élevage` までである。「醸造から引き継ぐ」なら買いブドウが自然だが、造り手は `raisin` とも `moût` とも `vin` とも書いていない。**
   🏛 **Agence Bio の `SAS CHAMPY` の activites は `Préparation, Stockage`／productions は `Vins de raisin` であり、**ブドウではなくワインの区分**で登録されている。**⚠️ **ただし有機登録の区分表記は商流の記述ではない。**
   🔴 **とりわけ `Chassagne-Montrachet` については、造り手は Artisan 側に置く以外に何も述べていない。**個別の調達形態は未解決である。**

2. 🔴 **Champy（および支配下 2 社）は Yonne 県に区画を持たないと言い切れるか。**
   🏢 **BIVB は `21 hectares … on the Côte de Beaune` と書く。**🏛 **Agence Bio の `SCEV DOMAINE CHAMPY` の `Lieux d'activité` は `3-5 rue du grenier à Sel` と `39 route de Pommard`（いずれも Beaune・commune `21054`）のみ。**🏛 **`DOMAINE LALEURE-PIOT` も Beaune 登記。**
   ⚠️ 🔴 **しかし 3 者とも**区画登記ではない**。フランスには `déclaration de récolte` / CVI（casier viticole informatisé）という区画台帳があるが、本 run では照会経路を確立していない。**
   🔴 **これが閉じれば「Champy の Chablis は買い」が推定から証明に変わる。**

3. 🔴 **AdVini は Champy をどの法形式・どの比率で保有しているか。**
   ✅ **造り手は `Maison Champy intègre AdVini (octobre)`（2016）としか書かない。**
   🏛 **登記は `LECCIA ANTOINE`(1966-06) が `CHAMPY` の Président de SAS かつ `ADVINI PATRIMOINE` の Gérant であることを示すが、**株主は公表されない**。**
   ⚠️ 🔴 **`categorie_entreprise: ETI`（CA 3.6 M€ の単独企業には通常付かない区分）はグループ profilage を示唆するが、指標であって証明ではない。**
   ⚠️ **`finances 2024` が `resultat_net −955 529`（赤字）であることの解釈も本書は行っていない。**

4. 🔴🔴 **【最優先・次 session】COLA `25171001000018` の `Chablis_FL.JPG` を読むこと。**
   🔴 **`CDX-86` により本 session では 1 枚（`Les Preuses` 2008）しか取得できず、**OBP の当該ワインそのもののラベルは読めていない**。**
   🔴 **読めれば確定するもの: ① `mis en bouteille par …` の正確な文言（調達形態の最終確認）、② 度数、③ 輸入者表示、④ ブランド行が `CHAMPY` か `MAISON CHAMPY` か（→ `_parts` の分類と `CDX-87` の運用に直結）。**
   🔴 **同様に `26205001000397` の `Chassagne_Montrachet_FL.jpg` も次 session の対象。**1 session 1 枚なので最低 2 session を要する。**

5. ⚠️ **2014 年 6 月に `CHAMPY HOLDING` が閉鎖され、同月 `DOMAINE LALEURE-PIOT` が設立されたのはなぜか。**
   🏛 **登記は日付と NAF と役員しか述べない（閉鎖 2014-06-30 / 設立 2014-06-01）。**
   ✅ **造り手の年表は 2010 年（Monuments Historiques）の次が 2016 年（AdVini）で、**2014 年について 1 語も書いていない**。**
   ⚠️ **`Laleure-Piot` は Pernand-Vergelesses の既存ドメーヌ名でもある。取得なのか新設なのか、一次資料に到達していない。**🔴 **推測を書いていない。**

6. ⚠️ **AOC Chassagne-Montrachet の cahier des charges をどう取得するか。**
   🔴 **BO-AGRI の全文検索は、`Chassagne-Montrachet` が他 AOC の `aire de proximité immédiate` に頻出するため decoy（Coteaux Bourguignons）を返す。INAO の `produit/` と `Rechercher` はいずれも HTTP 404。**
   🔴 **これはブルゴーニュの AOC 全般に効く構造的問題である（コミューン名＝ AOC 名）。**BO-AGRI の安定した検索経路（AOC コード・INAO の produit ID 体系）を確立する必要がある。CTO に上げる。**

7. ⚠️ **2005 年に始めた「ビオディナミ転換」は今どうなっているか。**
   ✅ **造り手は年表で `L'AGRICULTURE BIODYNAMIQUE sur quelques parcelles` と書く。**
   🏛 **Agence Bio に記録されているのは **AB（有機）** のみで、ビオディナミの記載は無い。**
   ⚠️ **Demeter・Biodyvin のいずれにも本 run で照会していない。**「ビオディナミ認証」と言えるかどうかは未解決。**

8. ⚠️ **`AB` / `C2` / `C1` の区画別の内訳はどこで取れるか。**
   🏛 **Agence Bio は `SCEV DOMAINE CHAMPY` の `Raisin de cuve` に 3 状態を並べるが、**面積も区画も出さない**。**
   🔴 **これが取れないと「このアペラシオンのブドウは有機か」に一切答えられない。**卓上では「大部分が有機、一部は転換中」という造り手の言い方をそのまま使うのが唯一安全である。**

9. 🔴 **canonical に Champy をどう入れるか（生産者名の粒度）。**
   🔍 **canonical の `producer` は 383 種。Champy は 0 件。**
   🔴 **候補は `Champy`（ラベルのブランド行・OBP 印字と一致）／ `Maison Champy`（造り手の自称・COLA の 279 件側）／ `Domaine Champy`（営農法人名）の 3 つ。**🔴 **🏛 COLA が `CHAMPY` と `MAISON CHAMPY` の**両方**を実在のブランド文字列として持つため、単一の正解が無い。**
   🔍 **canonical は既に `Domaine Laroche`（同グループ）と `Domaine Drouhin-Vaudon`（ボーヌのネゴスの Chablis 名義）を持っており、後者は「ネゴスの別名義」を canonical がどう扱ってきたかの先例である。**
   ⚠️ **方針判断。本書は決めない。**

10. ⚠️ **【`CDX-45` 派生・Akio 裁定待ち】`mentions-legales` の複製制限条項をどう扱うか。**
    🔴 **✅ `Toute reproduction et utilisation de copies réalisées à d'autres fins [que l'usage personnel] étant expressément interdites.`**
    🔴 **一方 `robots.txt` はコンテンツ頁を明示的に許可しており、**自動取得の禁止ではない**。厳密には `CDX-45` の型（ToS が取得を禁じ robots が許す）に該当しない。**
    ⚠️ **しかし「研究記録に原文を引用して保存する」ことが `usage personnel` の範囲かは本書が決める問題ではない。**本 run は事実データと最小限の原文引用に留めた。**
    🔴 **測定された影響: **本 run では coverage の損失は発生していない**（必要な情報はすべて取得済み）。判断が「不可」に振れた場合に失うのは、`## Overview` / `## Winemaking` / `## Style` の造り手原文引用であり、**2 分類の存在自体（＝ OBP 2 行の答え）は失われない**（構造は事実であって表現ではない）。
