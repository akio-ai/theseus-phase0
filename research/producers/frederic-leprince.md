# Frédéric Leprince

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Frédéric Leprince` を `producer` に持つレコードは実測 2 件**（`leprince-garenne-2022` / `leprince-volnay-2020`）。OBP 2 行はいずれも `exact` **1.0** で解決済み。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake が刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE/RNE・`recherche-entreprises`・INAO cahier des charges・BO-Agri・Agence Bio opendata・HVE annuaire・RDAP・TTB COLA） ／ `🏢` **機関発行者**（BIVB・INAO 製品頁） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:2279132faa` | `FRANCE \| WHITE > BURGUNDY` | `'Garenne,' Puligny-Montrachet Premier Cru` | 2022 | $400 | `exact` **1.0** |
> | `obp-beverage-2026-08:069d96a016` | `FRANCE \| RED > BURGUNDY` | `Volnay Premier Cru` | 2020 | $340 | `exact` **1.0** |
>
> ---
>
> 🔴🔴 **本書の結論を先に置く —— 2 行の `exact` 1.0 は「生産者の同定」としては正しい。しかし 2 行のうち片方はメニューの刷った等級が法令上支持されず、もう片方は canonical の散文が丸ごと別のワインのものである。**
>
> 1. 🔴🔴 **赤（$340）: メニューの `Volnay Premier Cru` は支持されない。canonical の `Volnay Village` の側が正しい。** 🏛 現行の homologué 版 AOC Volnay cahier des charges の premier cru climat 一覧 28 名に、造り手が自分の Volnay の産地として挙げる **`Les Grands Champs`・`Les Vaux` はどちらも入っていない**。✅ 造り手自身のフィシュも `APPELLATION: Volnay` と刷るだけで `1er cru` を刷らない —— **しかも同じ造り手は別のキュヴェで `BEAUNE 1ER CRU LES CENT VIGNES` と刷る**（生きた陽性対照）。
> 2. 🔴🔴 **白（$400）: メニューの `Premier Cru` は正しい。だが canonical レコードの中身は全部ヴォルネーの話である。** 🏛 `« La Garenne »` は Puligny-Montrachet の premier cru climat として法令本文に実在し、しかも **CDC の表で「白のみ」**と限定されている。メニューの主張は法令に適合する。ところが canonical `leprince-garenne-2022` の `description` / `description_en` は **ヴォルネー・ピノ・ノワール・2020 年**について書かれており、**アペラシオン・色・品種・ヴィンテージの 4 つすべてが当該レコードと食い違う**（`CDX-146` の再現）。
> 3. 🔴🔴 **身元: この造り手は「ドメーヌ」ではない。ブドウを買う négociant-éleveur である。** 🏛 関係する法人は**全て NAF `46.34Z`（Commerce de gros de boissons）で、`01.21Z`（Culture de la vigne）の法人は 1 つも存在しない**。✅ 造り手自身も「ブルゴーニュで畑を持つのは相続した者以外ほぼ不可能」「仲間の造り手が畑を数ウーヴレ貸してくれる」と書く。canonical の「小規模生産者 / small producer」という書きぶりは、栽培家を想像させる点で floor では誤解を招く。
> 4. 🔴 **2020 年と 2022 年の収穫を支配した個人事業は既に存在しない**（`date_fermeture: 2023-01-01`・`CDX-129`）。
> 5. 🔴🔴 **決定的な空白: 造り手の署名層に Puligny-Montrachet は 1 文字も存在しない。** ✅ サイト内検索は陽性対照 `volnay` で 2 件返しながら、`puligny` と `garenne` で **0 件**（本文サイズも 57,540 B で同一）。FR/EN のサイトマップ計 29 キュヴェ頁にも、30 本の PDF フィシュにも、Puligny は無い。**$400 のボトルそのものは、本書が到達し得たどの公式層にも現れなかった。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-13` / `-14`）**
>
> | 項目 | 実測 |
> |---|---|
> | ドメイン | `frederic-leprince.com`（🔴 **推測で作っていない。**発見経路は ✅ **造り手自身の PDF フィシュ**（`/wp-content/uploads/sites/11/2021/03/BOURGOGNE-CHARDONNAY.pdf`）が検索結果に現れたこと。帰属の確定は 🏛 **`mentions-legales` の éditeur 表記 `Maison Frédéric Leprince, Hameau de Grandmont, Rue du Château 21360 MONTCEAU-ET-ÉCHARNANT` が、INSEE の siège 住所 `HAMEAU DE GRANDMONT RUE DU CHATEAU 21360 MONTCEAU-ET-ECHARNANT`（SIREN `499401859` / `880978374`）と文字列一致すること**による。⚠️ **RDAP は使えなかった** —— `.com` の registrant は秘匿（`rdap.verisign.com` は registrar `83` と NS のみ返す）。`CDX-125` の住所照合は法令頁経由で成立した） |
> | 📄 CDX ユニーク URL 数（`matchType=domain`・`collapse=urlkey`） | **881**（HTTP 200: **800** ／ 404: 10 ／ 301: 7 ／ 400: 2 ／ 405: 1 ／ `-`（warc/revisit）: 61） |
> | 📄 うち `text/html` | **86** |
> | 日付幅 | **2014-08-19 00:39:44 → 2026-05-29 17:19:37** |
> | PDF 数 | 🔴 **30**（うち 28 が `2021/03/` のキュヴェ・フィシュ。**本書の `Winemaking` の一次根拠**） |
> | キュヴェ頁の有無 | 🔴 **有。独立 URL として FR 14 本・EN 15 本**（`/vin/volnay/`・`/en/vin/volnay-2/` を含む） |
> | 🔴 **OBP のヴィンテージ（2020・2022）を挟むか** | 🔴🔴 **捕捉は挟む（2020・2021・2022・2023・2025・2026 に捕捉あり）が、本文は挟まない。** サイトの `vintages` タクソノミーは **`2019` の 1 語のみ**。`/actualites/` は live で `Sorry, no posts matched your criteria.`。**この造り手のサイトはヴィンテージを一切名指ししない構造で、2020 も 2022 も本文に存在しない。** |
> | 現況（**count でなく body を読んだ**・`CDX-126`） | ✅ **生きている。殻ではない。** ルート HTTP 200 / **96,759 B** / md5 `ae998b50a36ee60e3f5e615d9717a9bd`、`<title>Frederic Leprince – Vins de Bourgogne`、本文にナビ・年齢確認・実コンテンツ。陰性対照 `/zzz-no-such-page-xyz123` は **HTTP 404 / 56,415 B** で明確に別物。⚠️ **`/fr/` は 404（56,398 B）**。この сайт は FR が素のルート、EN が `/en/`。「`/fr` を試す」型の探索は本件では 404 を返す |
>
> 🔴 **凍結の実測（`CDX-140`）: 造り手の Volnay フィシュ本文は 5 年 4 か月 1 字も変わっていない。**
>
> | 捕捉 | 本文ブロック長 | md5(先頭 1,127 字) | 判定 |
> |---|---|---|---|
> | 📄 2021-04-12 13:37:12 (`id_` 生取得) | 1,127 | `cbe0ec72562d` | — |
> | ✅ 2026-08-09 ライブ | 1,127 | `cbe0ec72562d` | 🔴 **完全同一** |
>
> 🔴 **したがって ✅ 層の記述は「2020 年ヴィンテージについての記述」ではない。キュヴェ一般についての凍結した記述である。**本書はこれを 2020 年の説明として引用しない。
>
> ---
>
> 🔴 **① 赤（$340）—— `Volnay Premier Cru` は法令で支持されない。3 系統すべてが同じ方向を指す。**
>
> **(a) 🏛 現行 homologué 版の climat 一覧に無い。**
> 🏢 INAO 製品頁 `inao.gouv.fr/produit/volnay-24736` が掲げる outbound から 🏛 **BO-Agri バンドル**（`info.agriculture.gouv.fr/boagri/document_administratif-3c0ee7f6-…/telechargement`・HTTP 200 / 271,108 B / 14 頁）を取得し、`pdftotext -layout` で本文を読んだ。**タイトルブロックで対象 AOC を確認済み**:
> 🏛 `Cahier des charges de l'appellation d'origine contrôlée « VOLNAY » homologué par arrêté du 20 février 2026, publié au JORF du 25 février 2026`（BO AGRI du MASA du jeudi 5 mars 2026）
> 🏛 **`LISTE DES CLIMATS`（premier cru を名乗り得る climat、28 名）**:
> `Carelle sous la Chapelle / Champans / Clos de l'Audignac / Clos de la Barre / Clos de la Bousse-d'Or / Clos de la Cave des Ducs / Clos de la Chapelle / Clos de la Rougeotte / Clos des 60 Ouvrées / Clos des Chênes / Clos des Ducs / Clos du Château des Ducs / Clos du Verseuil / En Chevret / Frémiets / Frémiets - Clos de la Rougeotte / La Gigotte / Lassolle / Le Ronceret / Le Village / Les Angles / Les Brouillards / Les Caillerets / Les Lurets / Les Mitans / Pitures Dessus / Robardelle / Santenots / Taille Pieds`
> 🔴 **`Les Grands Champs` も `Les Vaux` も入っていない。**
> **抽出が生きていることを文書内対照語で証明した**（ハイフン・ダイアクリティカル正規化後）: `volnay` 17 ／ `premier cru` 14 ／ `climat` 17 ／ `pinot noir` 3 ／ `nantoux` 1 ／ 陰性対照 `zzzznotaword` 0。
>
> **(b) ✅ 造り手が挙げる 2 つの区画は、そもそも premier cru の名前ではない。**
> ✅ **Volnay フィシュ `PRÉSENTATION`: `Sols argileux et peu profonds, brun calcaire pour les Grands Champs et blancs presque crayeux pour les Vaux.`**
> 🏛 **`Les Grands Champs` は 2010 年の PNO 版 CDC の対照表に「premier cru climat `Les Mitans` を構成する地籍 lieu-dit の 1 つ」として `Les Grands Champs (en partie)` と現れる。**すなわち **Grands Champs の一部だけが Mitans の 1er cru 区画に入っており、残りは村名格**である。
> 🏛 **`Les Vaux` は Volnay の CDC に一切現れない。**（`vaux` の 10 ヒットはすべて Beaujolais / Saône-et-Loire のコミューン名 —— `Vaux-en-Beaujolais`・`Vauxrenard` 等。**カウントだけ見て「10 件ヒット」と読んだら真逆の結論になる**）
> 🔴 **「一部だけ 1er cru の区画」と「1er cru でない区画」を混ぜた赤は、村名 Volnay に落ちる。**
>
> **(c) ✅ 造り手自身が `1er cru` を刷っていない —— しかも陽性対照が生きている。**
> ✅ `FT-VOLNAY.pdf`（live HTTP 200 / 190,687 B / md5 `dfc81c358c91eed203a34c0f60e75d49`）の見出しは **`VOLNAY`**、`INFOS CLÉS` は `Région : Bourgogne / Cépage : Pinot Noir / Couleur : rouge` のみ。
> ✅ 同じ 2021/03 のフィシュ群のうち `FT-BEAUNE-1ER-CRU-CV.pdf` の見出しは **`BEAUNE 1ER CRU LES CENT VIGNES`**。EN サイトには `st-aubin-1er-cru-sur-gamay` 頁もある。
> 🔴🔴 **すなわち「この造り手は 1er cru のときは 1er cru と刷る」ことが同一文書ファミリー内で実証されている。Volnay に刷られていないのは、様式の欠落ではなく等級の表明である。**（`CDX-111` の要求を満たす陽性対照）
>
> ⚠️ **ただし本書は「メニューが嘘をついている」とは書かない。** ✅ 層は 2021 年で凍結しており、**2020 年に限って別区画（Mitans など）の 1er cru を仕込んだ可能性を、造り手の署名層は肯定も否定もしていない。**言えるのは「造り手が公開しているすべての層に premier cru の Volnay は存在せず、canonical の `Volnay Village` を支持する証拠だけがある」までである。 → §Open Questions 1
>
> ---
>
> 🔴 **② 白（$400）—— `Premier Cru` の主張は法令に適合する。だが綴りは 2 つの climat の間で曖昧である。**
> 🏢 INAO 製品頁 `puligny-montrachet-premier-cru-la-garenne-blanc-8100` が掲げる 🏛 BO-Agri 文書（`document_administratif-437a4e9a-…`・HTTP 200 / 1,032,818 B）を取得。
> 🔴🔴 **⚠️ この BO-Agri 文書は単一 AOC ではなく 7 AOC の束である**（冒頭は `BORDEAUX SUPÉRIEUR`。以下 `GRAVES DE VAYRES` / `BARSAC` / `MERCUREY` / `BRULHOIS` / `MAZOYERES-CHAMBERTIN` / `PULIGNY-MONTRACHET`）。**該当 AOC のタイトルブロック位置（offset 431,324）を特定してからでなければ、他の AOC の climat 一覧を読んでしまう。** → §Sources「新規欠陥」
> 🏛 `Cahier des charges de l'appellation d'origine contrôlée « PULIGNY-MONTRACHET » homologué par le décret n° 2011-1298 du 12 octobre 2011, JORF du 14 octobre 2011`
> 🏛 **`LISTE DES CLIMATS`（17 名）**: `Champ Canet / Champ Gain / Clavaillon / Clos de la Garenne / Clos de la Mouchère / Hameau de Blagny / La Garenne / La Truffière / Le Cailleret / Les Chalumaux / Les Combettes / Les Demoiselles / Les Folatières / Les Perrières / Les Pucelles / Les Referts / Sous le Puits`
> 🔴 **`« La Garenne »` は実在する premier cru climat である。メニューの `Puligny-Montrachet Premier Cru` は正しい。**
> 🔴🔴 **さらに CDC の色別表が決定的**: 🏛 `« La Garenne » | Vins tranquilles blancs`（**白のみ**）に対し 🏛 `« Clos de la Garenne » | Vins tranquilles blancs ou rouges`。**メニューが白セクションに置いたことも整合する。**
> 🔴 **しかし「Garenne」という裸の綴りは、この AOC の中で 2 つの別 climat（`La Garenne` と `Clos de la Garenne`）に一致し得る。**法令上の正しい表記は **`La Garenne`**（定冠詞込み）。⚠️ 正規化後の実測で `les garennes`（複数形）は CDC に **0 件** —— 複数形で書くのは誤り。
> 🔴 canonical の `name` は `"\"Garenne\""`（**値の中に二重引用符が埋め込まれている**）で、定冠詞も落ちている。 → §Canonical Conflict ③
>
> ---
>
> 🔴 **③ 身元 —— 🏛 登記に `01.21Z` の法人が 1 つも無い。全国照会で確認した。**
>
> | SIREN | 名称 | 法形式 | NAF | 設立 | 状態 | `date_fermeture` | siège |
> |---|---|---|---|---|---|---|---|
> | `499401859` | **`FREDERIC LEPRINCE`**（entreprise individuelle） | Entrepreneur individuel | **`46.34Z`** | 2007-08-20 | **`C`（cessée）** | 🔴 **`2023-01-01`** | Hameau de Grandmont, Rue du Château, 21360 Montceau-et-Écharnant |
> | `881382139` | `LEPRINCE` | **`5499` — Société à responsabilité limitée** | **`46.34Z`** | 2020-02-05 | `A` | `null` | 4 Rue du Château, 21360 Montceau-et-Écharnant |
> | `880978374` | `HOLDING FREDERIC LEPRINCE` | `5710` — SAS | `70.22Z` | 2020-01-24 | `A` | `null` | Hameau de Grandmont, 21360 Montceau-et-Écharnant |
>
> 🏛 **役員はいずれも `LEPRINCE FRÉDÉRIC MARY GÉRARD`（生 1979-01）。同一人物である。**
> 🏛 **`499401859` の établissement `49940185900024` には enseigne `DOMAINE LEPRINCE FREDERIC MAISON` が登録されている**（INSEE avis de situation 本文で確認・`CDX-141` に従い個票の `date_fermeture` を読んだ。一覧の `date_cessation` は使っていない）。⚠️ **enseigne に `DOMAINE` の語があるが、NAF は `46.34Z` である。語と業態が一致しない典型例。**
> 🔴🔴 **`CDX-129`: 2020 年と 2022 年の収穫を扱った個人事業 `499401859` は 2023-01-01 に閉鎖されている。**現在も生きているのは SARL `881382139`（2020-02-05 設立・2020 年収穫時点で既に存在）と持株会社。**「このヴィンテージを造った法人」と「今ラベルに名前がある事業」は同一ではない。**
> 🔴 **全国スイープで同名の紛れを排除した。** NAF `01.21Z`（culture de la vigne）で `leprince` を**全国**照会 → **1 件のみ**、`EARL DOMAINE LEPRINCE`（`894153501`・**27310 BOURG-ACHARD＝ノルマンディー**・2021-02-11 設立）。
> 🔴🔴 **これは極めて危険なデコイである** —— 名称が literally `DOMAINE LEPRINCE`、NAF が「ブドウ栽培」、そして **Frédéric Leprince 自身がノルマンディー出身**（✅ `histoire`: `originaire de Normandie`）。🏛 **役員で切った: gérant は `PIEDNOEL (BIERRE) AXELLE NATHALIE`（生 1988）で別人。無関係。**
> 🏛 NAF `11.02A` / `11.02B`（ワイン製造）の `leprince` は**全国 0 件**。`46.34Z` は 4 件で、うちブルゴーニュは上記 2 件のみ。
>
> ---

## Identity

- **Canonical Name（本書の推奨）**: `Frédéric Leprince`（🔍 canonical・OBP メニューと一致。変更を要さない）
- ✅ **自称の正式名**: **`Maison Frédéric Leprince`**（`mentions-legales` の éditeur 表記）。サイトのヘッダー／フッターは `MAISONS FRÉDÉRIC LEPRINCE`（複数形）と刷る。⚠️ **`Domaine Frédéric Leprince` は造り手の署名層に存在しない表記である。**
- 🏛 **法人**: 3 法人（上表）。**2026-08-09 現在の稼働体は SARL `LEPRINCE`（SIREN `881382139`）。**
- 🏛 **NAF は 3 法人とも `46.34Z`（`70.22Z` の持株会社を除き 2 法人）**。**`01.21Z`（Culture de la vigne）の法人はブルゴーニュに 1 件も無い。**
- 🔴 **業態: négociant-éleveur（買いブドウ）。** ✅ 造り手自身が `savoir-faire` で明言する:
  ✅ `avoir des vignes en Bourgogne est aujourd'hui quasi impossible pour qui n'en a pas hérité`
  ✅ `d'autres vignerons qui sont prêts à vous vendre de quoi élaborer quelques pièces chaque année`
  ✅ `Ils me prêtent, le temps d'un millésime ou plusieurs car ils sont fidèles, quelques ouvrées de leurs vignes.`
  🔴 **すなわち区画は「借りる／ブドウを買う」であり、所有ではない。年ごとに変わり得る。**
- ⚠️ **自称は 2015 年と 2020 年で変わっている。** 📄 2015-02-09 の旧サイト `presentation.html` は見出しが **`Frédéric Leprince - Vigneron`**、本文も `Vigneron passionné` で始まる。✅ 2020 年以降のサイトは `Maison` と `self made wine` で統一され、`vigneron` は「仲間の造り手たち」を指す語に移っている。**登記の NAF は 2007 年から一貫して `46.34Z` である。**
- ⚠️ **法形式が出典で割れる。** 🏛 `recherche-entreprises` の `dirigeants[].qualite` は SIREN `881382139` について `Président de SAS` と刷るが、🏛 INSEE の avis de situation は同じ SIREN を **`5499 - Société à responsabilité limitée (sans autre indication)`** とする。**本書は INSEE 一次文書（SARL）を採る。** → §Sources「新規欠陥」

## Overview

- ✅ **ブルゴーニュ Hautes-Côtes de Beaune の Nantoux（21190）に本拠を置く négociant-éleveur。** 自ら畑を所有せず、10 年以上かけて築いた造り手仲間から**ブドウを買う／畝を借りる**ことで、Côte de Beaune・Côte de Nuits の村名〜1er cru を少量ずつ仕込む。
- ✅ **キュヴェ数は公開されているもので FR 14・EN 15。**（EN のみ `St-Aubin 1er Cru Sur Gamay` を持つ）
  ✅ 赤: Vosne-Romanée / Gevrey-Chambertin / **Beaune 1er Cru Cent-Vignes** / Pommard / **Volnay** / Savigny-lès-Beaune / Bourgogne Hautes Côtes de Beaune / Bourgogne Pinot Noir / Coteaux Bourguignons
  ✅ 白: Meursault / Chassagne-Montrachet / Santenay / Bourgogne Chardonnay / Bourgogne Aligoté （＋EN の St-Aubin 1er Cru）
  🔴🔴 **Puligny-Montrachet はこの一覧に無い。**
- ✅ **自称のコンセプトは `Self Made Wine`。** ✅ `Un ami m'a dit un jour : tu es un self made man qui fait des self made wines, des vins qui se font tout seuls.`
- ✅ **目標を本人が 1 文で書いている**: ✅ `Plaisir et finesse sont mon objectif dans chaque cuvée de terroir.`
- ⚠️ **生産本数・取扱面積は公式層から取れなかった。**流通業者・専門メディアには数字があるが `official_sources_only` に反するため採らない。 → §Open Questions 3

## History

- ✅ **ノルマンディー出身。ブルゴーニュの家系ではない。** ✅ `On ne devient pas « faiseur de vin » par hasard. Surtout quand on est comme moi originaire de Normandie!`
- ✅ **理系（生物学）の学位ののち、研修と職を渡り歩いて約 20 年学んだ。** ✅ `Après une formation scientifique en biologie, mon histoire vigneronne commence par le hasard des rencontres… Durant une petite vingtaine d'années, j'ai ainsi découvert toutes les facettes du métier.`
- ✅ **修業の 3 本柱を本人が挙げる**: ✅ `Travail de la vigne dans les crus du Beaujolais, art de l'assemblage à la bordelaise, achat de raisins et vinification de grands terroirs en Bourgogne…`
  🔴 **3 本目に `achat de raisins`（ブドウの購入）が最初から入っている。**買いブドウは後年の妥協ではなく、修業の内容そのものである。
- ✅ **自分のワインを造り売り始めたのは 2007 年。** ✅ `Si j'ai commencé à créer et vendre mes vins en 2007…`
  🔴 **🏛 登記と独立に一致する: entreprise individuelle `FREDERIC LEPRINCE`（SIREN `499401859`）の設立は `2007-08-20`。**
- ✅ **2019 年が転換点。** ✅ `Depuis le millésime 2019… On accélère! Ce millésime en « neuf » est un point de bascule… il aura fallu 12 ans pour que je me sente enfin prêt à prendre le large… Depuis 2019, je consacre toute mon énergie à mes vins.`
  🔴 **🏛 登記と独立に一致する: SARL `LEPRINCE` の設立は `2020-02-05`、持株会社は `2020-01-24`。サイトの `vintages` タクソノミーの唯一の項も `2019`。3 系統が同じ年を指す。**
- ✅ **Nantoux 移住は「10 年ほど前」（2020 年前後の記述）。** ✅ `Je suis installé depuis une dizaine d'années à Nantoux, petit village viticole des Hautes-Côtes de Beaune.`
- ✅ **買った建物は古い農家。** ✅ `un vieux corps de ferme… Une étable transformée en chai, une cave fraîche… un vieux four à pain`。✅ 敷地は **Natura 2000 指定区域内**（`son emplacement au coeur d'une zone préservée classée Natura 2000`）。
- ✅ **醸造所を他の造り手に貸している。** ✅ `je prête depuis les premiers jours quelques mètres carrés, pour quelques mois ou quelques années, à des jeunes ou moins jeunes talents, d'horizons et pays variés.`
- 📄 **2014–2016 に別サイトが存在した**（静的 HTML・`vins.html` / `presentation.html` / `photos.html` / `contact.html`、1,868–3,223 B）。📄 **2015 年時点の品揃えは Bourgogne Aligoté / Bourgogne Blanc Chardonnay / Meursault / Chassagne-Montrachet / Hautes-Côtes de Beaune rouge / Mercurey "La Vigne du Chapitre" の 6 種で、Volnay も Puligny も無い。**
  🔴 **すなわち Volnay は 2015 年以降・2020 年までの間に品揃えに入った。**

## Location

- ✅ **実務の本拠（醸造・熟成・試飲）: `Grande Rue, 21190 Nantoux`。**フィシュの脚注はより具体的に ✅ `Cuverie et espace dégustation (sur RDV) — 7 Grande Rue, 21 190 NANTOUX`。
- 🏛 **登記上の siège は別のコミューン: `Hameau de Grandmont, Rue du Château, 21360 Montceau-et-Écharnant`**（`499401859` / `880978374`）／ `4 Rue du Château, 21360 Montceau-et-Écharnant`（`881382139`）。
  ⚠️ **✅ サイトの連絡先（Nantoux）と 🏛 登記の siège（Montceau-et-Écharnant）は異なるコミューンである。**両者は直線約 10 km。🏛 `mentions-legales` の éditeur 住所は **登記側**を刷る。**「本拠地はどこか」と聞かれたら Nantoux と答えるのが実務上正しく、登記上の答えは Montceau-et-Écharnant である。**
- ✅ **Nantoux の位置づけを本人が書いている**: ✅ `A la fois à vol d'oiseau des plus grands terroirs du monde et dans une autre Bourgogne. Celle des collines vallonnées… des céréales et plateaux calcaires.`
- ✅ ✅ `dans un contexte de réchauffement climatique, l'altitude des Hautes-Côtes est un atout pour conserver des degrés raisonnables`
- 🔴🔴 **法令上、Nantoux に拠点を置くことが Volnay と Puligny-Montrachet の両方を仕込める理由である。** 🏛 **`Nantoux` は AOC Volnay の `3°- Aire de proximité immédiate`（醸造・熟成の例外区域）の Côte-d'Or 側コミューン一覧に列挙されている**（2026 年 homologué 版本文・実測 1 件）。🏛 **AOC Puligny-Montrachet の同項にも `Nantoux` が列挙されている**（2011 年 décret 版・当該 AOC セクション内で実測 1 件）。
  🔴 **一方、ブドウの収穫地（`1°- Aire géographique`）は Volnay では `Meursault et Volnay` の 2 コミューンに限られる。**Nantoux で仕込めるが、Nantoux のブドウで Volnay は造れない。**買いブドウでしか成立しない構図である。**

## Farming

🔴 **本節の核心は「この造り手は自分で農業をしていない」ことである。したがって農法を彼の名で語ってはならない。**

- 🔴🔴 **2020 年 Volnay・2022 年 Puligny のブドウを育てたのは、Frédéric Leprince ではなく、彼にブドウを売った／畝を貸した別の造り手たちである。** ✅ 上記 `savoir-faire` の記述による。**彼らの農法は公表されていない。造り手ごとに違い、年ごとに変わり得る。**
- 🏛 **有機認証は無い。** Agence Bio opendata を **登記が挙げる全 SIRET** で照会（`CDX-137` 対応）:
  | 照会 | 結果 |
  |---|---|
  | 🏛 `siret=88138213900023`（SARL 現 siège） | `nbTotal` **0** |
  | 🏛 `siret=49940185900024`（旧 EI siège） | `nbTotal` **0** |
  | 🏛 `siret=88097837400010`（持株会社） | `nbTotal` **0** |
  | 🏛 `siret=881382139` / `siret=499401859`（SIREN 直） | `nbTotal` **0** |
  | ✅ **陽性対照 `siret=48996079900018`（同一パラメータ `siret=`）** | 🔴 **`nbTotal` 1・`datePremierEngagement 2016-08-30`** |
  🔴 **対照は照会と同じパラメータで生きている（`D-2026-08-08-15`・`CDX-111`）。よって「不在」を報告してよい。**
  🏛 `recherche-entreprises` の `complements.est_bio` も 3 法人すべて `false`。
- 🏛 **HVE 認証も無い。** `annuaire-des-exploitations-hve-juin-2025.csv`（HTTP 200 / 3,240,226 B / md5 `19eb9c2c48978f71f08eee0b1898e5ae`）を **`latin-1` で明示 decode し `csv.DictReader` で解析**（🔴 **`utf-8` は byte 43 で落ちる**。`grep` は使っていない —— `CDX-98` / `CDX-78`）。**25,329 行。**
  | 照会 | 結果 |
  |---|---|
  | ✅ **陽性対照 `SAS T.P.A.`** | 🔴 **1 行（`21200 BEAUNE`・`Site internet: www.lOUIsjadot.com`・大小混在も既知どおり）** |
  | ⚠️ 対照 `LEFLAIVE` | **0 行（既知の死んだ対照。使わない）** |
  | 🏛 `leprince` | **0 行** |
  | 🏛 `montceau-et` | **0 行** |
  | ⚠️ `nantoux` | **1 行 —— ただし `DOMAINE CHARLES FRANCOIS ET FILS (EARL)`（9 Rue de Pichot・認証 2024-12-02）。別法人である。** |
  🔴 **同じ村の別の造り手を取り違えれば `CDX-103` そのものになる。役員名でも社名でも一致しない。**
  ⚠️ **注記: HVE annuaire は「exploitations agricoles（農業経営体）」の名簿である。畑を持たない négociant がそもそも収載され得るかは自明でない。したがって HVE の 0 行は「認証を取っていない」より弱い証拠である。**
- ✅ **彼が管理する畝についての自称は「culture raisonnable」であって有機ではない。** ✅ フィシュ `VITICULTURE`: `Vignes plantées à 10 000 pieds par hectare, taille en Guyot simple, culture raisonnable, interventions réfléchies et rendements maîtrisés.`
  ⚠️ **EN 版はこれを `sustainable growing` と訳す。**`sustainable`＝持続可能／`raisonnable`＝減農薬的な「合理農法」で、**有機でも認証でもない。**⚠️ **この文はキュヴェをまたいで完全に同一である**（Volnay と Beaune 1er Cru のフィシュで一字も違わない）。**特定の畑の農法の記述として読んではならない。**
- 📄 **より強い農法記述は 2015 年の旧サイトにしか無く、しかも当時の彼の状況の記述である。**
  📄 2015-02-09 `presentation.html`: `La culture est respectueuse de l'environnement: labours mécaniques des vignes, aucun herbicide n'est utilisé, ni engrais chimique de synthèse.`
  🔴🔴 **これを 2020 年 Volnay・2022 年 Puligny に接続してはならない（`CDX-138` の期間軸）。**① 記述は 2015 年のもの ② 当時の品揃えに Volnay も Puligny も無い ③ 2020 年以降の彼のモデルは買いブドウであり、除草剤を使うか否かを決めるのは彼ではない。
- 🔍 **結論として floor で言える農法は「認証は無い（有機・HVE とも 🏛 登記簿で実測 0、陽性対照は生存）」「造り手自身は `culture raisonnable` と称する」「ただしこの 2 本のブドウを育てたのは彼ではない」の 3 点のみ。**

## Winemaking

⚠️ **前置き: 以下は ✅ 造り手の記述だが、`savoir-faire` 頁は全キュヴェ共通の総論であり、キュヴェ・フィシュの `VINIFICATION` 段落も Volnay と Beaune 1er Cru で完全に同一の定型文である。したがって「2020 年 Volnay に固有の造り」としては読めない。**

- ✅ **赤の総論**（`savoir-faire`）: 手摘み → 木製槽で 15 日〜3 週間のマセラシオン／発酵 → **野生酵母による自然発酵**（`La fermentation a lieu spontanément, les levures naturellement présentes sur les baies de raisin sont préférées`） → ピジャージュ（✅ `Nous n'hésitons pas à le pratiquer à l'ancienne au pied`＝足で踏む） → 圧搻後、**澱と共に 12〜18 か月の樽熟**。
- ✅ **白の総論**: 手摘み → 直接圧搾 → 24 時間デブルバージュ → **樽の中でアルコール発酵**（`les jus de raisin sont logés en fûts de chêne pour leur fermentation alcoolique, qui aura lieu spontanément`）。✅ `Elle peut être plus longue que celle des rouges, parfois plusieurs mois.`
- ✅ **セラーが冷たいことを意図的な武器にしている。** ✅ `La température de ma cave d'élevage est plus froide que la moyenne. Faut-il faire contre l'état des choses et la climatiser? Au contraire, j'en fais un atout. Des fermentations lentes, voire très lentes…`
- ✅ **樽はフランス中央部、主に Tronçais。** ✅ `Je privilégie des fûts de chêne issus des forêts du centre de la France, de Tronçais majoritairement.`
- ✅ **マロラクティックは自然に任せる。**✅ **無濾過。** ✅ `mes vins ne sont jamais filtrés et parfois légèrement collés avant la mise en bouteille`
- ✅ **Volnay フィシュの `VINIFICATION`（定型文）**: 手摘み・**振動選果台**での選果／伝統的醸造（ピジャージュ＋ルモンタージュ）／**野生酵母**／**全房 15%**（`une petite partie de la vendange (15%) est conservée en grappes entières`）／**15 日超のマセラシオン**／アルコール発酵終盤の温度管理／**重力によるエントナージュ**／**樫樽 10〜12 か月・新樽 25%**／ステンレスでアッサンブラージュ／**無濾過瓶詰め**。
  🔴🔴 **canonical `leprince-volnay-2020` の `aging: "14 months barrel"` は造り手の `élevage en fûts de chêne pendant 10/12 mois, 25% de fûts neufs` と月数が食い違い、新樽比率が欠落している。** → §Canonical Conflict ④

## Style

- ✅ **Volnay のキュヴェ・タグラインは `Finesse et Délicatesse`**（EN `Finesse and delicacy`）。
- ✅ **Volnay の造り手自身のテイスティング・ノート**: `Parfums délicats de cerise, griotte, structuré en bouche avec des tanins présents mais fins.`（EN: `Delicate aromas of red and black cherries, well-structured on the palate with pronounced yet fine tannins.`）
  ✅ **合わせ**: `fricassée de poulet de Bresse aux champignons`（ブレス鶏ときのこのフリカッセ）。
- ✅ **土壌**: `Sols argileux et peu profonds, brun calcaire pour les Grands Champs et blancs presque crayeux pour les Vaux.`（浅い粘土質。Grands Champs は褐色石灰、Vaux はほぼ白亜に近い白）
- ✅ **メゾン全体の狙い**: `Plaisir et finesse sont mon objectif dans chaque cuvée de terroir.` ／ 高標高由来の `une fraîcheur et une buvabilité excellente`。
- 🔴 **Puligny-Montrachet / La Garenne については造り手のスタイル記述が 1 行も存在しない。**（サイト内検索 `garenne` = 0 件。陽性対照 `volnay` = 2 件）**白の総論（樽発酵・長い澱熟・無濾過）以上のことは言えない。**
- ⚠️ **第三者スコアは採っていない**（`official_sources_only`）。canonical の `points: 89` の出所は本書の到達範囲では不明。 → §Open Questions 4

## Important Cuvées

### 1. Volnay（赤・Pinot Noir 100%） — OBP `069d96a016` / 2020 / $340

- 🔴🔴 **等級: 村名（Village）。`Premier Cru` ではない。** 根拠 3 系統は上記 §① のとおり（🏛 現行 CDC の climat 一覧 28 名に不在 ／ 🏛 `Les Vaux` は CDC に不在・`Les Grands Champs` は `Les Mitans` の「一部」構成 lieu-dit ／ ✅ 造り手が `1er cru` を刷らない・同一文書群に `BEAUNE 1ER CRU` の陽性対照あり）。
- ✅ **区画: `Les Grands Champs` と `Les Vaux`。**（造り手が土壌説明の中で名指ししている 2 つの lieu-dit）
- ✅ **品種 Pinot Noir 100%／色 rouge。** ✅ 全房 15%・野生酵母・15 日超のマセラシオン・**樫樽 10〜12 か月・新樽 25%**・無濾過。
- 🔴 **2020 年ヴィンテージそのものを裏づける公式層の記述は無い。** ✅ フィシュは 2021-04-12 から 2026-08-09 まで**バイト同一**で、ヴィンテージを一切書かない。🏛 TTB COLA は challenge で取得できず（§Sources）。**「2020 年について造り手が何と言ったか」は取れていない。**
- 🔴 **2020 年収穫を扱った法人 `FREDERIC LEPRINCE`（EI・SIREN `499401859`）は `2023-01-01` に閉鎖済み。**

### 2. Puligny-Montrachet 1er Cru « La Garenne »（白・Chardonnay） — OBP `2279132faa` / 2022 / $400

- ✅/🏛 **climat の実在と等級は法令で確認済み**: 🏛 `« La Garenne »` は Puligny-Montrachet の 17 premier cru climat の 1 つで、**CDC の表で「白のみ」**。**メニューの表記は法令上正しい。**
- 🔴🔴 **しかしこのワイン自体は、造り手のいかなる公開層にも存在しない。** 実測:
  | 照会 | 結果 |
  |---|---|
  | ✅ サイト内検索 `?s=volnay`（**陽性対照**） | **2 件**（`/vin/volnay/`・`/en/vin/volnay-2/`）・58,488 B |
  | 🔴 ✅ サイト内検索 `?s=puligny` | **0 件**・57,540 B |
  | 🔴 ✅ サイト内検索 `?s=garenne` | **0 件**・57,540 B（puligny と同一サイズ） |
  | 🔴 ✅ FR サイトマップ `wp-sitemap-posts-vin-1.xml` | 14 キュヴェ・**Puligny 無し** |
  | 🔴 ✅ EN サイトマップ | 15 キュヴェ・**Puligny 無し** |
  | 🔴 📄 CDX 全 881 URL | **`puligny` / `garenne` を含む URL 0 本** |
  | 🔴 ✅/📄 PDF フィシュ 30 本 | **Puligny のフィシュ無し** |
  | 🔴 📄 2026-02-08 捕捉の EN キュヴェ一覧 2 頁目 | 2021 年当時と同じ 15 種。**Puligny 無し** |
- 🔍 **したがって本書が言えるのは「climat と等級は法令に適合する」までであり、「Frédéric Leprince が 2022 年に La Garenne を瓶詰めした」ことを公式層で確認できていない。**⚠️ **これは「存在しない」ではない。造り手のサイトが 2021 年で凍結しており、2022 年以降に加わったキュヴェは構造的に載り得ないからである。** → §Open Questions 2
- 🔴 **綴りの注意: 法令上の正しい表記は `La Garenne`。**同 AOC には別 climat `Clos de la Garenne`（赤白両方可）があるため、**裸の `Garenne` は 2 つの 1er cru の間で曖昧**。複数形 `Les Garennes` は CDC に 0 件で誤り。
- ⚠️ **canonical にこのレコードの `grapes` フィールドが無い。**AOC Puligny-Montrachet の白は Chardonnay だが、**canonical はそれを持っていない。**

## Staff Notes

**核心 3 点**

1. **「ドメーヌ」ではなく「メゾン」。畑を持たず、仲間の造り手からブドウを買い／畝を借りて仕込む négociant-éleveur である。**🏛 登記の NAF は 3 法人とも `46.34Z`（酒類卸）で、ブルゴーニュに `01.21Z`（ブドウ栽培）の法人は 1 つも無い。本人も「ブルゴーニュで畑を持つのは相続者以外ほぼ不可能」と書いている。
2. **ノルマンディー出身の「自作の人」。**生物学を修め、Beaujolais の畑・Bordeaux のアッサンブラージュ・Bourgogne の買いブドウ醸造を約 20 年渡り歩いて 2007 年に独立、2019 年を転換点として専業化した。拠点は Côte d'Or 本体ではなく高台の **Nantoux（Hautes-Côtes de Beaune）**の古い農家で、醸造所の一角を若い造り手に貸している。
3. **造りは「触らない」方向に振り切っている。**野生酵母の自然発酵、足でのピジャージュ、冷たいセラーでの非常に遅い発酵をあえて武器にし、**無濾過**で瓶詰め。赤の Volnay は全房 15%・樫樽 10〜12 か月・新樽 25%。本人の言葉で `Self Made Wine`、狙いは `plaisir et finesse`。

⚠️⚠️ **【言ってはいけないこと】**

1. 🔴🔴 **赤を「ヴォルネー・プルミエ・クリュ」と言ってはいけない。** メニューは `Volnay Premier Cru` と刷っているが、**現行の AOC Volnay cahier des charges の premier cru climat 一覧 28 名に、造り手が挙げる `Les Grands Champs` も `Les Vaux` も入っていない**。造り手自身も自分の Volnay に `1er cru` を刷らない（同じ造り手は Beaune では `BEAUNE 1ER CRU LES CENT VIGNES` と刷る）。**「ヴォルネーの村名」と言うこと。**メニュー表記を客に読み上げられたら「表記に premier cru とありますが、造り手の資料では村名格のヴォルネーです」と訂正できるようにしておく。
2. 🔴 **「ドメーヌ・ルプランス」「自社畑」「彼が畑を耕している」と言ってはいけない。**畑は所有していない。ブドウは仲間の造り手から買うか、畝を借りている。**「メゾン」「ネゴシアン＝エルヴール」が正しい。**
3. 🔴 **「オーガニック」「ビオ」「ビオディナミ」「サステナブル認証」と言ってはいけない。**🏛 Agence Bio・HVE annuaire とも実測 0 件（陽性対照は生存）。造り手の自称は `culture raisonnable`（合理農法）まで。英語版サイトがこれを `sustainable growing` と訳しているが、**認証ではない**。
4. 🔴 **これら 2 本のブドウの農法を彼の名で語ってはいけない。**育てたのは彼ではなく、彼に売った造り手たちである。2015 年の旧サイトにある「除草剤も化学肥料も使わない」という記述は **2015 年の彼自身の畝**についてのもので、2020/2022 のこの 2 本には接続できない。
5. 🔴 **白を「ガレンヌ」とだけ言うと 2 つの畑の間で曖昧になる。**Puligny-Montrachet には `La Garenne`（白のみ）と `Clos de la Garenne`（赤白）という**別々の 1er cru** がある。**「ラ・ガレンヌ」と定冠詞込みで言うこと。**複数形「レ・ガレンヌ」は誤り。
6. 🔴 **白について「造り手はこう言っている」と語ってはいけない。**Puligny-Montrachet は造り手の公開資料に一切登場しない（サイト内検索 0 件・PDF フィシュ 30 本に無し・アーカイブ 881 URL に無し）。**白の造りは「メゾンの白の総論（樽発酵・長い澱熟・無濾過）」として語り、キュヴェ固有の話はしないこと。**
7. ⚠️ **「ヴォルネーに拠点がある」と言ってはいけない。**拠点は Nantoux（Hautes-Côtes de Beaune）。登記上の本社はさらに別の Montceau-et-Écharnant。**Nantoux が AOC Volnay と AOC Puligny-Montrachet の両方の「aire de proximité immédiate」に法令で列挙されているから、そこで醸造・熟成できる** —— これは話として強い。
8. ⚠️ **canonical の白レコードの説明文をそのまま読み上げてはいけない。**2022 年の白ピュリニーのレコードに、ヴォルネー・ピノ・ノワール・2020 年の文章が入っている（§Canonical Conflict ①）。
9. ⚠️ **樽熟成を「14 か月」と言わない。**造り手は「10〜12 か月・新樽 25%」と書いている（§Canonical Conflict ④）。
10. ⚠️ **本数・面積の数字を言わない。**公式層から取れていない。

## Akio's Insight

## Canonical Conflict

### ① `leprince-garenne-2022` の `description` / `description_en` が別のワインの文である（`CDX-146` の再現）

| 項目 | 内容 |
|---|---|
| ① canonical ID | `leprince-garenne-2022` |
| ② なぜ衝突に見えるか | 当該レコードは `subregion: "Puligny-Montrachet Premier Cru"` / `classification: "Puligny-Montrachet Premier Cru"` / `color: "Blanc"` / `vintage: "2022"` の**白**である。しかし `description` は「ヴォルネーはコート・ド・ボーヌを代表するピノ・ノワールのアペラシオン…2020年の豊かな成熟度。」、`description_en` は `Volnay is Côte de Beaune's premier red appellation… Rich 2020 vintage.` で、**アペラシオン・色・品種・ヴィンテージの 4 つすべてが当該レコードと食い違う**。しかも文面は `leprince-volnay-2020` の `description` / `description_en` と**完全に同一文字列**である。 |
| ③ evidence | 🔍 canonical 実測（2 レコードの `description` 比較） ／ 🏛 AOC Puligny-Montrachet CDC（décret n° 2011-1298）の climat 表で `« La Garenne » | Vins tranquilles blancs`（白のみ）を確認 ／ 🏛 AOC Volnay CDC（arrêté du 20 février 2026）`III. - Couleur et types de produit`: `L'appellation d'origine contrôlée « Volnay » est réservée aux vins tranquilles rouges.`（**Volnay に白は存在しない**） |
| ④ OBP への影響 | 🔴 **$400 の行。**floor 向け散文がまるごと別アペラシオン・別色・別ヴィンテージ。そのまま読み上げれば客に対して 4 重に誤る。**`exact` 1.0 の下にある。** |
| ⑤ 推奨（**未実行**） | `leprince-garenne-2022` の `description` / `description_en` を無効化し、Puligny-Montrachet 1er Cru La Garenne（白・Chardonnay・2022）の記述に差し替える。あわせて欠落している `grapes`（Chardonnay 100%）を補う。**本書は一切書き換えていない。** |
| ⑥ confidence | **High** |

### ② メニューの `Volnay Premier Cru` と canonical の `Volnay Village` が割れており、canonical の側が正しい

| 項目 | 内容 |
|---|---|
| ① canonical ID | `leprince-volnay-2020`（`classification: "Volnay Village"`） vs OBP `obp-beverage-2026-08:069d96a016`（`classification_text: "Volnay Premier Cru"`） |
| ② なぜ衝突に見えるか | メニューが刷る等級と canonical の等級が一段違う。にもかかわらず matcher は `exact` **1.0** を返した。 |
| ③ evidence | 🏛 AOC Volnay cahier des charges（arrêté du 20 février 2026・JORF 2026-02-25・BO AGRI 2026-03-05）`LISTE DES CLIMATS` 28 名に `Les Grands Champs`・`Les Vaux` は**不在**（ハイフン・ダイアクリティカル正規化後に照合。文書内陽性対照 `volnay` 17 / `premier cru` 14 / `climat` 17、陰性対照 0 で抽出の生存を確認） ／ 🏛 2010 年 PNO 版 CDC の対照表で `Les Grands Champs (en partie)` は premier cru climat `Les Mitans` の構成 lieu-dit（**「一部」**） ／ ✅ 造り手フィシュ `FT-VOLNAY.pdf` の見出しは `VOLNAY`・`APPELLATION: Volnay`、対して `FT-BEAUNE-1ER-CRU-CV.pdf` は `BEAUNE 1ER CRU LES CENT VIGNES`（**生きた陽性対照**） |
| ④ OBP への影響 | 🔴🔴 **$340 の行。**客に対して等級を一段高く述べることになる。**canonical を直す話ではなく、メニュー表記を直す話である。** |
| ⑤ 推奨（**未実行**） | canonical `Volnay Village` を維持。OBP メニュー側の `Volnay Premier Cru` を `Volnay` に訂正することを店舗に提起する。**ただし造り手の署名層は 2021 年で凍結しており、2020 年に限って別区画で 1er cru を仕込んだ可能性を排除しきれていない（§Open Questions 1）。訂正の前に造り手への直接照会を推奨する。** |
| ⑥ confidence | **Medium-High**（法令側は High、造り手の 2020 年固有の沈黙のみが留保） |

### ③ `leprince-garenne-2022` の `name` が `"\"Garenne\""` で、法令表記と一致せず 2 つの climat の間で曖昧

| 項目 | 内容 |
|---|---|
| ① canonical ID | `leprince-garenne-2022`（`name: "\"Garenne\""`） |
| ② なぜ衝突に見えるか | 値の**中に二重引用符が埋め込まれている**（メニューの `'Garenne,'` のクォートが値として取り込まれた形）。加えて法令上の climat 名は `La Garenne` で定冠詞が落ちており、同一 AOC 内に `Clos de la Garenne` という別の 1er cru が存在するため、裸の `Garenne` は一意に決まらない。 |
| ③ evidence | 🏛 AOC Puligny-Montrachet CDC `LISTE DES CLIMATS`（17 名）に `« La Garenne »` と `« Clos de la Garenne »` が**別項として並存**。色別表では `La Garenne` = 白のみ、`Clos de la Garenne` = 白または赤 ／ 正規化後実測: `la garenne` 4 件・`les garennes` **0 件** ／ ✅ 造り手の署名層にはどちらの表記も存在しない（サイト内検索 0 件） |
| ④ OBP への影響 | 表示名の品質。将来 climat 単位で名寄せする際、`"Garenne"` は 2 つの 1er cru に一致し得る。 |
| ⑤ 推奨（**未実行**） | `name` を `La Garenne` に正規化し、埋め込みクォートを除去。⚠️ **ただし造り手がラベルに何と刷っているかは未確認**であり、正規化は造り手の実ラベル確認後に行うべき。 |
| ⑥ confidence | **Medium-High** |

### ④ `leprince-volnay-2020` の `aging` が造り手の記述と食い違う

| 項目 | 内容 |
|---|---|
| ① canonical ID | `leprince-volnay-2020`（`aging: "14 months barrel"` / `winemaking: "ピノ・ノワール100%。穏やかな抽出。14ヶ月樽熟成。"`） |
| ② なぜ衝突に見えるか | 造り手のフィシュは **10〜12 か月・新樽 25%** と書く。月数が違い、新樽比率が欠落している。また canonical の「穏やかな抽出」に対し造り手は `macération plutôt longue (plus de 15 jours)` ＋ 足でのピジャージュ ＋ ルモンタージュ と書いており、**抽出の強さの方向も一致しない**。 |
| ③ evidence | ✅ `FT-VOLNAY.pdf`（live HTTP 200 / 190,687 B / md5 `dfc81c358c91eed203a34c0f60e75d49`）`VINIFICATION`: `élevage en fûts de chêne pendant 10/12 mois, 25% de fûts neufs` ／ ✅ 同 `macération plutôt longue (plus de 15 jours)` ／ ✅ `mise en bouteille sans filtration`（canonical に無濾過の記載が無い） |
| ④ OBP への影響 | 🔴 $340 の行のテクニカル。⚠️ **ただし造り手のこの段落はキュヴェ間で同一の定型文であり、2020 年 Volnay に固有の値である保証は無い。** |
| ⑤ 推奨（**未実行**） | `aging` を `10–12 months barrel, 25% new oak` に修正、`winemaking` に `whole bunch 15%` と `unfiltered` を追加、「穏やかな抽出」を削除。**造り手への直接照会で 2020 年固有値を得るのが望ましい。** |
| ⑥ confidence | **Medium-High** |

### ⑤ 生産者像そのもの —— canonical の「小規模生産者 / small producer」が業態を取り違えさせる

| 項目 | 内容 |
|---|---|
| ① canonical ID | `leprince-volnay-2020`・`leprince-garenne-2022`（共通の `description` / `description_en`。および `terroir`: 「ヴォルネー村名区画。」） |
| ② なぜ衝突に見えるか | 「フレデリック・ルプランスはヴォルネーの伝統的スタイルを守る小規模生産者」「a small producer maintaining Volnay's traditional style」は、畑を持つ栽培家（domaine）を強く示唆する。実際は買いブドウの négociant-éleveur である。`terroir` の「ヴォルネー村名区画」も、彼が所有する区画であるかのように読める。 |
| ③ evidence | 🏛 SIREN `499401859` / `881382139` / `880978374` の NAF はすべて `46.34Z`（Commerce de gros de boissons）。🏛 NAF `01.21Z` で `leprince` を全国照会した結果は 1 件のみで、それは無関係なノルマンディーの `EARL DOMAINE LEPRINCE`（gérant 別人） ／ ✅ `savoir-faire`: `d'autres vignerons qui sont prêts à vous vendre de quoi élaborer quelques pièces chaque année` ／ ✅ éditeur 表記は `Maison Frédéric Leprince` |
| ④ OBP への影響 | floor での生産者説明の根幹。「小規模ドメーヌ」と説明すると事実に反する。 |
| ⑤ 推奨（**未実行**） | 両レコードの生産者記述を「Hautes-Côtes de Beaune の Nantoux に拠を置く négociant-éleveur（Maison Frédéric Leprince）」に改める。`terroir` から所有を示唆する語を外す。 |
| ⑥ confidence | **High** |

### ⑥ matcher が `classification` を読まずに `exact` 1.0 を刻んでいる（`CDX-135` ファミリー・**実装は触っていない**）

| 項目 | 内容 |
|---|---|
| ① canonical ID | `leprince-volnay-2020` ← `obp-beverage-2026-08:069d96a016` |
| ② なぜ衝突に見えるか | メニューの `classification_text` は `Volnay Premier Cru`、canonical の `classification` は `Volnay Village`。**等級が一段違うのに `exact` 1.0。** matcher は producer と cuvée 名（`Volnay`）と vintage しか比較していないと見られる。⚠️ 白の行も `product_name: "Garenne"` と canonical `name: "\"Garenne\""` が**引用符の有無で異なる**のに `exact` 1.0 である。 |
| ③ evidence | 🔍 `research/out/t-01/inventory.json` の 2 行（`source_line_no` 560 / 897）と canonical 2 レコードの実測比較 |
| ④ OBP への影響 | 🔴 **等級の不一致という、金額に直結する差分が信頼度 1.0 の下で沈黙している。** `CDX-97`/`-101`/`-124`/`-130`/`-135` と同じ「matcher が読まないフィールド」系の欠陥だが、**こちらは取りこぼしではなく誤った満点**である。 |
| ⑤ 推奨（**未実行**） | `exact` 判定に `classification` の照合を加え、不一致時は信頼度を下げるか `conflict` フラグを立てる。**本書は matcher に一切触れていない。番号は orchestrator が付与すること。** |
| ⑥ confidence | **High** |

## Sources

| 層 | 出典 | 実測 |
|---|---|---|
| ✅ | `https://www.frederic-leprince.com/` | HTTP 200 / **96,759 B** / md5 `ae998b50a36ee60e3f5e615d9717a9bd`。`<title>Frederic Leprince – Vins de Bourgogne`。⚠️ **`/fr/` は HTTP 404（56,398 B）** —— FR が素のルート、EN が `/en/`。陰性対照 `/zzz-no-such-page-xyz123` は 404 / 56,415 B |
| ✅ | `/histoire/`（131,189 B）・`/savoir-faire/`（107,457 B）・`/esprit/`（102,062 B）・`/vins/`（98,828 B）・`/mentions-legales/`（66,869 B）・`/actualites/`（57,036 B） | 🔴 **本書の `History`・`Winemaking`・`Identity` の主根拠。**`/actualites/` は `Sorry, no posts matched your criteria.` |
| ✅ | `/vin/volnay/`（61,913 B）・`/en/vin/volnay-2/`（62,148 B） | 🔴 `APPELLATION: Volnay`（1er cru の記載なし）・区画 `Les Grands Champs` / `Les Vaux` |
| ✅ | `FT-VOLNAY.pdf` | HTTP 200 / **190,687 B** / md5 `dfc81c358c91eed203a34c0f60e75d49`。見出し `VOLNAY` |
| ✅ | `FT-BEAUNE-1ER-CRU-CV.pdf` | HTTP 200 / 192,225 B。見出し `BEAUNE 1ER CRU LES CENT VIGNES` 🔴 **「1er cru なら 1er cru と刷る」ことの陽性対照** |
| ✅ | `wp-sitemap.xml` 系（`robots.txt` が明示） | FR キュヴェ **14**・EN キュヴェ **15**・`vintages` タクソノミーは `2019` の 1 語のみ |
| ✅ | サイト内検索 `?s=volnay` / `?s=puligny` / `?s=garenne` | 🔴 **2 件（58,488 B） / 0 件（57,540 B） / 0 件（57,540 B）。陽性対照が生きた上での 0 件である** |
| 📄 | Wayback CDX `frederic-leprince.com`（`matchType=domain`・`collapse=urlkey`） | **881 URL**・HTTP 200 800 本・PDF 30 本・html 86 本・2014-08-19 → 2026-05-29 |
| 📄 | `20210412133712id_/…/vin/volnay/` | 60,727 B。🔴 **本文ブロック 1,127 字がライブと完全同一（5 年 4 か月凍結）** |
| 📄 | `20150209112015/presentation.html`（8,478 B）・`20150209084014/vins.html`（7,577 B） | 🔴 旧サイト。自称 `Vigneron`・農法記述・**Volnay も Puligny も無い 6 種の品揃え** |
| 📄 | `20260208194250/en/vin/page/2/`（91,090 B） | 🔴 **2026-02-08 時点でもキュヴェ一覧は 2021 年当時のまま。Puligny 無し** |
| 🏛 | `recherche-entreprises.api.gouv.fr`（`q=leprince&departement=21`・全国 NAF 別スイープ・SIREN 個票） | 3 法人＋全国デコイ 1 件。**個票の `date_fermeture` を読んだ（`CDX-141`）** |
| 🏛 | INSEE avis de situation PDF ×3（`api-avis-situation-sirene.insee.fr`） | 168,395 / 181,356 / 181,902 B。🔴 **`Enseigne: DOMAINE LEPRINCE FREDERIC MAISON` と `Catégorie juridique 5499 - SARL` はここでしか取れない** |
| 🏛 | BO-Agri AOC **Volnay** CDC（`document_administratif-3c0ee7f6-…`） | HTTP 200 / **271,108 B** / 14 頁 / `arrêté du 20 février 2026` / タイトルブロックで AOC 確認済み |
| 🏛 | BO-Agri AOC **Puligny-Montrachet** CDC（`document_administratif-437a4e9a-…`） | HTTP 200 / **1,032,818 B**。🔴 **7 AOC の束。該当セクションは offset 431,324 から（décret n° 2011-1298）** |
| 🏛 | `extranet.inao.gouv.fr/fichier/PNOCDC-Volnay.pdf` | HTTP 200 / 492,031 B / 真正 PDF / `Version n° 2.2 du 21/09/2010`（PNO 版）。**2010 年の lieu-dit 対照表はここにしか無い** |
| 🏢 | INAO 製品頁 `volnay-24736`（461,769 B）・`puligny-montrachet-premier-cru-la-garenne-blanc-8100`（409,108 B） | **BO-Agri への正規リンクの入手経路**（`CDX-145`） |
| 🏛 | Agence Bio opendata `operateurs/?siret=…` ×5 | 全 0。**陽性対照 `siret=48996079900018` は 1 件・同一パラメータ** |
| 🏛 | HVE annuaire CSV（juin 2025） | 3,240,226 B / md5 `19eb9c2c48978f71f08eee0b1898e5ae` / 25,329 行。**`latin-1` 明示 decode ＋ `csv.DictReader`。`grep` 不使用** |
| 🏛 | RDAP `rdap.verisign.com/com/v1/domain/frederic-leprince.com` | HTTP 200 / 2,731 B。registration `2012-10-25`・NS は `UI-DNS`（1&1）。⚠️ **registrant 秘匿。住所照合には使えず** |
| 🏛 | TTB COLA `publicSearchColasBasic.do` | 🔴 **HTTP 200 / 46,518 B だが body に `Your support ID is:` が 2 回。challenge shell（`CDX-133`）。→ 「unretrieved」であって「unregistered」ではない** |
| 🏢 | BIVB 生産者ディレクトリ POST 照会 | 🔴 **失敗。§「新規欠陥 E」参照。`CDX-111` により BIVB の不在は報告しない** |

### `CDX-45` — 辞退した URL

🔴 **辞退 1 本: `https://www.instagram.com/vinsfredleprince/`**（✅ サイトのヘッダー・フッターが `Suivez-nous @fredleprince` として掲げる唯一の外部チャネル）。
**失われたもの（実測に基づく評価）**: ✅ **公式サイトは 2021 年 4 月から本文がバイト単位で凍結し、`/actualites/` は空である。**すなわち **2021 年以降のこの造り手の生きた声は Instagram にしか無い。** 本書が確定できなかった 2 点 —— ①**2022 年 Puligny-Montrachet 1er Cru La Garenne の実在**（$400 の行そのもの） ②**2020 年 Volnay の等級が例外的に 1er cru でなかったか** —— は、いずれも**辞退した層にしか答えが無い可能性が高い**。
🔴🔴 **これは Léclapart（辞退した層が唯一の声だった）の型の再現である。ただし今回は「唯一の声」であることを実測（凍結の md5 一致・空の news・881 URL のアーカイブ）で示せている。** → Akio 判断待ち `CDX-45`。

### `robots.txt` / ToS の扱い（**立場を明示する。§4 に従い措置を求める**）

- ✅ `frederic-leprince.com/robots.txt` は **HTTP 200 / 213 B の真正なポリシーファイル**（本文を読んで確認した・`CDX-142`）。`Disallow: /wp-admin/` と `wpo-plugins-tables-list.json` の 2 つのみ。**本書が取得した全パスは許可されている。**`Sitemap: https://www.frederic-leprince.com/wp-sitemap.xml` を明示。
- ⚠️🔴 **しかし `mentions-legales` の知財条項は広い**: 🏛 `Toute reproduction, représentation, modification, publication, transmission, dénaturation, totale ou partielle du site ou de son contenu, par quelque procédé que ce soit, et sur quelque support que ce soit, est interdite.`
- **本書の立場**: ① 機械可読のアクセスポリシー（`robots.txt`）は取得を全面的に許可している ② 当該条項は**アクセス制限ではなく複製・再公開に関する著作権留保**である ③ 本書は `published: false` の内部研究記録であり、事実の検証のために短い原文を出典明示で引用しているにとどまる ④ **この条項は制作会社（MONOGRAMME）の共通テンプレート由来であることが実証できる**（下記「新規欠陥 A」—— 同じ条項の直後に**別の生産者のドメイン**が残っている）。**よって取得・短文引用を行った。辞退したのは Instagram の 1 本のみである。**
- 🔴 **もしこの条項を厳格に適用して ✅ 層の引用を一切断念した場合の実測コスト**: `History` 85% → 約 10%、`Winemaking` 80% → 約 5%、`Style` 55% → 約 5%、`Overview` 85% → 約 40%、`Farming` 78% → 約 55%（🏛 登記簿だけは残る）。**総合は 79% から概ね 45% 前後に落ち、バーを大きく割る。** → **Akio 判断待ち（`CDX-45` の派生問題として flag）**
- その他の取得先（`web.archive.org`・`info.agriculture.gouv.fr`・`extranet.inao.gouv.fr`・`inao.gouv.fr`・`opendata.agencebio.org`・`static.data.gouv.fr`・`recherche-entreprises.api.gouv.fr`・`api-avis-situation-sirene.insee.fr`・`rdap.verisign.com`）はいずれも制限に抵触しない。`bourgogne-wines.com` の `robots.txt` は `/search/` 等を Disallow するため、**`/search/` 経路は使わずディレクトリのフォーム経路のみを叩いた。**

### 🔴 本バッチで見つけた新規の欠陥・罠（**番号なし。orchestrator が採番すること**）

**A. 🔴🔴 造り手自身の `mentions légales` に、別の生産者のドメインが埋まっている。**
✅ `frederic-leprince.com/mentions-legales/` の cookie 条項本文: 🏛 `La navigation sur le site Internet www.domainephilippeviet.fr est susceptible de provoquer l'installation de cookies…`
**同じ頁の他の箇所は正しく `www.frederic-leprince.com` を刷る。**制作会社 MONOGRAMME の共通テンプレートの流用漏れであり、アップロードパスが `/wp-content/uploads/**sites/11/**` である（WordPress マルチサイトの 11 番目）ことと整合する。
🔴 **`CDX-134`（フィシュ／法令頁の本文からドメインを読む）を機械的に適用すると、この頁からは 2 つのドメインが取れ、片方は別人のものである。**法令頁からドメインを取る際は**出現回数と文脈**で重み付けが要る。

**B. 🔴 `extranet.inao.gouv.fr/fichier/PNOCDC-<AOC>.pdf` は AOC によって存在せず、404 を `.pdf` 拡張子の HTML として返す。**
実測: `PNOCDC-Volnay.pdf` → HTTP 200 / **492,031 B / 真正 PDF**。`PNOCDC-Puligny-Montrachet.pdf` → HTTP 200 / **6,905 B / HTML**。
`file` は正しく `HTML document text` と判定し、`pdftotext` は `May not be a PDF file` を吐いた。**HTTP ステータスと拡張子だけでは検出できない。**（`CDX-145` の別形態）

**C. 🔴🔴 BO-Agri の `document_administratif-<uuid>` は単一 AOC とは限らず、複数 AOC の束である。**
Puligny-Montrachet の INAO 製品頁が指すリンクは、**冒頭が `BORDEAUX SUPÉRIEUR`、全体で 7 AOC（Bordeaux supérieur / Graves de Vayres / Barsac / Mercurey / Brulhois / Mazoyères-Chambertin / Puligny-Montrachet）を含む 1,032,818 B の束**だった。
🔴 **束を全文検索して climat 名を探すと、別 AOC の `LISTE DES CLIMATS` を掴む。**実際 `LISTE DES CLIMATS` の最初の出現は **Mercurey のもの**である。**必ず該当 AOC のタイトルブロック offset を特定してから切り出すこと。**「タイトルブロックで AOC を確認する」（`D-2026-08-08-03`）は**文書の先頭だけを見る運用では不十分**で、**目的の節の直前を見なければならない。**

**D. 🔴🔴 同じ AOC の 2 つの公式版が、同じ問いに逆の答えを返す。**
`Les Grands Champs` は Volnay の premier cru か？
- 🏛 2010 年 PNO 版（`PNOCDC-Volnay.pdf`）: 対照表に `Les Grands Champs (en partie)` が**ある**（premier cru climat `Les Mitans` の構成 lieu-dit として）。正規化後ヒット **1**。
- 🏛 2026 年 homologué 版（BO-Agri）: `LISTE DES CLIMATS` は**climat 名だけ**を並べ、`Les Grands Champs` は**無い**。正規化後ヒット **0**。
🔴 **2010 年版だけを引いた調査は「Grands Champs は 1er cru」と結論し、2026 年版だけを引いた調査は「lieu-dit の情報が無い」と結論する。両方を読んで初めて「Grands Champs の一部だけが Mitans の 1er cru 区画に入る」という正しい答えが出る。**版の新旧では解決しない —— **旧版のほうが情報が多い。**

**E. 🔴 BIVB の生産者ディレクトリ POST 検索は、クエリを無視した本文を HTTP 200 で返す。**
`.../vignerons-et-maisons-de-bourgogne,3203,14760.html?&args=…` に `nom=leprince` と `nom=petitot`（**既知でフィシュを持つ陽性対照**）を POST した結果、**112,507 B と 112,508 B**、どちらの本文にも該当名が現れず、フィシュリンクは 0 本。
🔴 **COLA の `Please enter at least one search criterion.` と同型の「検索が走らないまま 200 が返る」罠が、別の機関で起きた。**`CDX-111` に従い、**本書は BIVB におけるこの造り手の不在を報告しない。**

**F. ⚠️ `recherche-entreprises` の `dirigeants[].qualite` と INSEE の法形式が矛盾する。**
SIREN `881382139`: 🏛 `recherche-entreprises` は `qualite: "Président de SAS"`、🏛 INSEE avis de situation は `Catégorie juridique 5499 - Société à responsabilité limitée (sans autre indication)`。**RNE 由来の役職テキストを法形式の根拠にしてはならない。**

**G. 🔴 造り手のフィシュの定型文は、ヴィンテージだけでなく「キュヴェをまたいで」同一である。**
`FT-VOLNAY.pdf` と `FT-BEAUNE-1ER-CRU-CV.pdf` の `VITICULTURE` 段落と `VINIFICATION` 段落は**一字も違わない**（`Vignes plantées à 10 000 pieds par hectare…` / `Récolte manuelle en caisses… 25% de fûts neufs…`）。異なるのは `PRÉSENTATION` と `DÉGUSTATION` だけ。
🔴 **`CDX-140` は「ヴィンテージ間の使い回し」だったが、ここでは「キュヴェ間の使い回し」である。**「このワインの醸造は 10〜12 か月・新樽 25%」と特定のキュヴェについて断定すると、それがそのキュヴェ固有の値である保証は無い。

**H. ⚠️ 「`/fr` を試す」という Petitot 由来の対処が、この生産者では 404 を返す。**
`domaine-petitot.com` はルートが 500 で `/fr` が生きていた。`frederic-leprince.com` は**逆で、ルートが FR、`/fr/` が HTTP 404（56,398 B）**。**パスの当て推量ではなく `robots.txt` の `Sitemap:` 行から辿るのが唯一の確実な経路だった。**

## Confidence

| セクション | % | 根拠 |
|---|---|---|
| Identity | **92%** | 🏛 登記 3 法人の個票＋enseigne＋閉鎖日＋全国 NAF スイープでデコイ排除＋🏛 法令頁住所と INSEE siège の文字列一致＋✅ 自称。⚠️ 法形式が出典で割れる点のみ減点 |
| Overview | **85%** | ✅ 造り手の一次発信で業態・キュヴェ構成・理念が揃う。❓ 生産規模・面積が公式層に無い |
| History | **85%** | ✅ 本人の自伝的記述が濃く、**2007 年と 2019 年の 2 点が 🏛 登記と独立に一致**。📄 2015 年の旧サイトで品揃えの変遷も取れた |
| Location | **90%** | ✅ 2 住所（Grande Rue / 7 Grande Rue）＋🏛 登記 siège＋🔴 **Nantoux が両 AOC の aire de proximité immédiate に列挙されていることを法令本文で確認** |
| **Farming** | **78%** | 🏛 Agence Bio・HVE とも陽性対照付きで 0 を確定。✅ 自称 `culture raisonnable`。📄 2015 年の農法記述とその**接続不能性**まで示せた。🔴 減点は「実際に育てた造り手が誰か分からない」構造的欠落 |
| Winemaking | **80%** | ✅ `savoir-faire` 総論＋フィシュの詳細（全房 15%・15 日超・10/12 か月・新樽 25%・無濾過・Tronçais）。⚠️ 定型文問題で減点 |
| Style | **55%** | ✅ Volnay のみ造り手のノートあり。🔴 **Puligny は 0** |
| **Important Cuvées** | **58%** | 🔴 赤は等級を法令で決着させ高い。白は **climat と等級を法令で確定できた一方、ワイン自体が公式層に不在** |
| Staff Notes | **90%** | 核心 3 点＋「言ってはいけないこと」10 項目。すべて実測に裏づけ |
| Canonical Conflict | **95%** | 6 件を 6 フィールドで escalate |

**総合: 79%（実測 9 セクション平均 78.9%） / Confidence: Medium-High**
🔴 **バーは超えた。** ソムリエはこの造り手について、業態・出自・拠点・造り・認証の有無を誤りなく話せる。**そして最も重要なことに、メニューの $340 の行の等級表記が支持されないことと、$400 の行の canonical 散文が別のワインのものであることを、floor に出す前に言える。**
⚠️ **Style と Important Cuvées が 55–58% にとどまるのは、白について造り手の声が一切存在しないためである。パディングはしていない。**

## Open Questions

1. ❓🔴 **2020 年の Volnay は本当に村名だったか。**法令・造り手の公開層・canonical の 3 つが村名を指すが、造り手の署名層は 2021 年 4 月でバイト単位に凍結しており、**2020 年に限って別区画（例えば `Les Mitans`）の premier cru を仕込んだ可能性を積極的に否定する証拠は無い。**決着には造り手への直接照会か、辞退した Instagram 層、あるいは復旧した TTB COLA が要る。**$340 の行の等級表記を訂正する前に確認すべき。**
2. ❓🔴🔴 **2022 年 Puligny-Montrachet 1er Cru « La Garenne » は実在するか。**🏛 climat と等級は法令で確定した。しかし**造り手のいかなる公開層（サイト・PDF フィシュ 30 本・アーカイブ 881 URL）にも Puligny-Montrachet は存在しない。**サイトが 2021 年で凍結しているため「載っていない＝造っていない」とは言えないが、**$400 のボトルの実在を公式層で確認できていないことは記録に残す。**
3. ❓ **生産規模（本数・キュヴェ数・取扱面積）。**公式層に数字が無い。流通・専門メディアには数字があるが `official_sources_only` により採らない。
4. ❓ **canonical `leprince-volnay-2020` の `points: 89` の出所。**本書の到達範囲では特定できず。
5. ❓ **BIVB に生産者フィシュがあるか。**ディレクトリ検索が陽性対照ごと失敗したため（新規欠陥 E）、`CDX-111` により不在を報告できない。**未取得。**
6. ❓ **TTB COLA。**challenge により未取得。**「未登録」ではなく「未取得」。**
7. ❓ **2020/2022 のブドウを育てた造り手が誰か。**✅ 造り手は「仲間の造り手」としか書かない。**したがって畑の農法は原理的に不明である。**
8. ⚠️ **ToS 判断（`CDX-45` 派生）。**広い知財条項を持つ造り手サイトから ✅ 層を引用してよいか。本書は立場と実測コスト（総合 79% → 約 45%）を示した。**Akio の裁定待ち。**
