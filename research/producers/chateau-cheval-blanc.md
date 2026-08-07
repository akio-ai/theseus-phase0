# Château Cheval Blanc

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない。**
> **928 レコードの export 全体を機械走査し、`producer` 完全一致（`Cheval Blanc` / `Château Cheval Blanc`）0 件、
> `producer` への部分一致 `cheval` も 0 件であることを実測した。OBP は 2 行。
> すなわち 2 行とも canonical の「欠落（gap）」である。**
> 🔒 **gap は conflict ではない（`CDX-23`・Abreu / Darioush / Figeac 先例）。canonical も `REGISTER.md` も intake も一切書き換えていない。**
> 🔴 **そして matcher は正しい。提案すべき候補が canonical に 1 件も無いため、提案しなかった。過剰提案（Batch 12）でも過少提案（Promontory / Geoffroy）でもない正常系である。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.chateau-cheval-blanc.com` 本体・同ドメイン配信の公式ボトル画像・
>    同ドメインの AJAX エンドポイントが返す per-vintage フィッシュ・テクニック）
> `🏛` **公的登録簿／規制一次資料** —— **Légifrance（arrêté du 29 octobre 2012 / arrêté du 15 décembre 2022）、
>    INAO（AOC「Saint-Emilion grand cru」および AOC「Saint-Emilion」の cahier des charges）、
>    `recherche-entreprises.api.gouv.fr`、Agence Bio OpenData、Verisign RDAP**
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料** —— 🔴 **本書では 0 件。この蔵は自社ドメインで完結している**
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: **`https://www.chateau-cheval-blanc.com/`**
> 走査元: **`robots.txt` → `sitemap_index.xml` → `page-sitemap.xml`（頁 22 URL）＋ `vin-sitemap.xml`（ワイン 3 URL）を全列挙。**
> **加えて蔵の per-vintage フィッシュ・テクニックは静的 HTML ではなく `wp-admin/admin-ajax.php` の
> `action=load_millesime_by_ajax&id=<post_id>` で配信されている。本書はこの経路を特定し、
> OBP 2 行に対応する 4 件（Château Cheval Blanc 2018 = `id 772` / 2014 = `id 697` /
> Le Petit Cheval 2018 = `id 1774` / 2014 = `id 1757`）＋ Le Petit Cheval blanc 2014 = `id 3417` / 2018 = `id 3411` を実取得した。**
> 🔴 **`robots.txt` は Yoast の 4 行（`User-agent: *` / `Disallow:`（空＝全許可） / `Sitemap: …`）のみ。
> ClaudeBot / GPTBot を名指しする行も、AI エージェント宛の指示文も 0 件である。**
> **（Batch 16 Chiquet の `Disallow: /`、Batch 15 Ultramarine の ClaudeBot 拒否、Batch 14 Turley の robots.txt 内購入指示 ——
> いずれもここでは再発していない。）**
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— 2 行のラベルを実読し、「メニューが印字しているのは AOC であって格付けではない」を物証で確定した。**
> ✅ 🔴 **蔵は自社ドメインでヴィンテージごとのボトルショットを配信している（`/wp-content/uploads/2023/11/<年>.png`）。
> `2018.png` と `2014.png` を取得し、可視面を 10 倍に拡大して実読した。両年とも印字は上から次のとおりである。**
>
> | 位置 | 印字（2014・2018 とも同一） |
> |---|---|
> | 最上段 | **`Château Cheval Blanc`**（金・アーチ状） |
> | 中央 | **カルトゥーシュに囲まれた `2014` / `2018`** |
> | 左右 | **金のメダイヨン 2 個**（✅ 蔵の説明では 1862 年ロンドン万博の銅メダルと 1878 年パリ万博の金メダル） |
> | リボン内 | 🔴 **`St Émilion Grand Cru`**（ゴシック体・金） ← **これが AOC** |
> | その下 | 🔴 **`1ᵉʳ GRAND CRU CLASSÉ "A"`** ← **これが格付け。AOC とは別行・別書体で刷られている** |
> | 最下段 | **`Mis en bouteille au Château`**（赤） |
>
> 🔴 **すなわちラベル上で AOC と格付けは物理的に 2 行に分かれている。**
> 🔴 **OBP が印字する `Saint-Émilion Grand Cru` は上の行、すなわち AOC の名称である。格付けではない。**
> 🔴 **これはボルドー塊で繰り返し起きている取り違えであり、本書はここで物証をもって決着させる。**
>
> 🔴 **本ドシエ最大の収穫 ② —— `Le Petit Cheval` のラベルも `St Émilion Grand Cru` と印字する。よって 2 行は分離できない。**
> ✅ 🔴 **`bouteille-Le-Petit-Cheval-2014.png` / `-2018.png` を同じく実読した。**
>
> | | Château Cheval Blanc | 🔴 Le Petit Cheval |
> |---|---|---|
> | 最上段 | `Château Cheval Blanc` | 🔴 **`LE PETIT CHEVAL`** |
> | メダイヨン | **有（2 個）** | 🔴 **無** |
> | AOC 行 | 🔴 **`St Émilion Grand Cru`** | 🔴 **`St Émilion Grand Cru`（同一・同書体）** |
> | 格付け行 | **`1ᵉʳ GRAND CRU CLASSÉ "A"`** | 🔴 **無し** |
> | 瓶詰表示 | `Mis en bouteille au Château` | 🔴 **`Mis en bouteille au Château Cheval Blanc`** |
>
> 🔴 **OBP 2 行の印字は `Cheval Blanc` ＋ `Saint-Émilion Grand Cru` ＋ 年号だけである。`_parts.label` は 2 行とも `null`。**
> 🔴 **上表のとおり、この 3 要素は Château Cheval Blanc と Le Petit Cheval の**両方**に等しく当てはまる。**
> 🔴 **しかも `Le Petit Cheval` の瓶詰表示は `au Château Cheval Blanc` であり、メニューの生産者名 `Cheval Blanc` にも一致してしまう。**
> → 🔒 **本書は 2 行を grand vin に黙って寄せない。行ごとに物理ラベル案件を立てる（→ §Important Cuvées・Open Questions 1）。
> `D-2026-08-04-02` に従い、2 行は「ソムリエが嘘をつかずに語れる行」として数え、単一のワインに帰属させない。**
>
> ⚠️ 🔴 **ただし 2014 行について、絞り込みは 1 段できる。**
> ✅ 🔴 **`Le Petit Cheval — le blanc` の初ヴィンテージは 2014 年であり、OBP の 2014 行と年が重なる。しかし蔵はこれを
> 「**le millésime 2014 signe le premier d'un Bordeaux blanc dans le giron de Cheval Blanc**」と書く —— AOC は `Bordeaux`（白）である。**
> 🏛 🔴 **INAO の cahier des charges により AOC「Saint-Emilion grand cru」は「réservée aux vins tranquilles **rouges**」。白は名乗り得ない。**
> 🔴 **OBP の section は `FRANCE | RED > BORDEAUX` であり、印字も `Saint-Émilion Grand Cru`。**
> → 🔴 **したがって 2014 行の候補は白を含まない。候補は `Château Cheval Blanc 2014` と `Le Petit Cheval 2014`（赤）の 2 つである。**
>
> 🔴 **本ドシエ最大の収穫 ③ —— 格付けは「2014 / 2018 の 2 本には適法に載っている」。2021 年の離脱は遡らない。**
> 🏛 **`Arrêté du 29 octobre 2012`（Légifrance 実取得）：「`Le présent arrêté s'applique à compter de la récolte 2012.`」
> 同 arrêté の premiers grands crus classés に **`Château Cheval Blanc (distinction A)`** が載る（distinction A は 4 軒：
> Angélus / Ausone / Cheval Blanc / Pavie）。**
> 🏛 **`Arrêté du 15 décembre 2022`（同）：第 2 条「`Le présent arrêté s'applique à compter de la récolte 2022.`」・
> 第 3 条で 2012 年の arrêté を廃止。**🔴 **その 14 軒のリストに `Château Cheval Blanc` は**存在しない**（distinction A は Figeac と Pavie の 2 軒）。**
> ✅ 🔴 **蔵自身：「**En juillet 2021, Château Cheval Blanc prend la difficile décision de se retirer du classement de
> Premier Grand Cru Classé « A ».**」**
> → 🔴 **判定：2012 年の arrêté は「récolte 2012 から」適用され、2022 年の arrêté によって「récolte 2022 から」置き換わった。
> **2014 年収穫と 2018 年収穫はいずれも 2012 年 arrêté の適用期間内にある。** よってこの 2 本の
> `1ᵉʳ Grand Cru Classé "A"` の印字は適法であり、実際にラベルに載っている（上記 ①）。**
> 🔴 **Figeac は鏡像である —— あちらは 2022 年の**昇格**が 2018 / 2010 / 2009 に遡らない事例だった。
> こちらは 2021–2022 年の**離脱**が 2014 / 2018 に遡らない事例である。同じ条文の同じ読み方が、両方向に効く。**
> 🔒 **本書は 2022 年の出来事でこの 2 本の格付けを消さない。**
>
> 🔴 **本ドシエ最大の矛盾 —— 蔵の自社資料が、畑の面積・区画数・セパージュのいずれについても単一の答えを持たない。**
> 🔴 **すべて同一ドメインの生産者著作資料である。取得経路つきで並べる。**
>
> | 取得経路 | 面積 | 区画数 | 品種構成 |
> |---|---|---|---|
> | ✅ `/vin/chateau-cheval-blanc/` 冒頭文 | **39,5 ha** | **55 parcelles** | ⚠️ 記載なし |
> | ✅ `/vin/chateau-cheval-blanc/` 埋め込み SVG（`data-*` 属性を機械抽出） | 🔴 **申告面積合計 32,5411 ha（cadastrale 35,5163 ha）** | 🔴 **ポリゴン 59 個**（うち 11 個は数値欠落） | 🔴 **CF 52,7% / Merlot 40,8% / CS 4,2% / Malbec 2,3%** |
> | ✅ `/le-vignoble/` | 🔴 **42 hectares**（と `244 989 pieds`） | 🔴 **56 parcelles** | 🔴 **CF 55% / Merlot 40% / CS 5%** |
> | ✅ `/la-vinification/` | ⚠️ 記載なし | 🔴 **「cinquante-six parcelles」** | ⚠️ 記載なし |
> | ✅ `/histoire/` | 🔴 **「parcellaire de 39 hectares」** | ⚠️ 記載なし | ⚠️ 記載なし |
> | ✅ フィッシュ 2018（`id 772`） | 🔴 **39 hectares** | 🔴 **52 parcelles** | 🔴 **Merlot 48% / CF 47% / CS 4,7%**（＝ 99,7%） |
> | ✅ フィッシュ 2014（`id 697`） | 🔴 **39 hectares** | 🔴 **51 parcelles** | 🔴 **Merlot 48% / CF 50% / CS 2%** |
>
> 🔴 **面積は 39 / 39,5 / 42 / 32,54 の 4 通り、区画数は 51 / 52 / 55 / 56 / 59 の 5 通りである。**
> 🔴 **一部は「年が違うから」で説明できる（2014→2018→2023 と改植が進んでいる）。しかし
> `/le-vignoble/` も `/la-vinification/` も `/vin/…/` 冒頭文も**日付を持たない**。読者はどの年の数字かを知る手段がない。**
> 🔴 **そしてセパージュは説明では足りない。`/le-vignoble/`（無日付）は「**essentiellement de Cabernet franc**」＝ CF 55% と書くが、
> 2018 年の畑の実測は **Merlot 48% > CF 47%** である。無日付の総論と当該ヴィンテージの実測が逆転している。**
> → 🔴 **`CDX-30` の「生産者自身の資料が単一の答えを持たない」がここでも成立する。ただし Darioush（PDF の不可視層）とは
> 発現形が違う —— **この蔵の資料は不可視層を持たない（そもそも PDF を使わず HTML で配信している）。矛盾は可視面どうしで起きている。**
>
> ⚠️ 🔴 **もうひとつの矛盾（同一頁の中）—— `Le Petit Cheval — le blanc 2018` のフィッシュは、
> 導入文で「**les 80% de sauvignon blanc et 20% de sémillon**」と書き、同じ頁の `Assemblage` 欄で
> **`Sauvignon blanc 74 % / Sémillon 26 %`** と書く。1 つの文書の中で 6 ポイント食い違う。**
> **（本行は OBP には無いが、同じ蔵の資料の内部整合性を測る材料として記録する。）**
>
> 🔴 **本ドシエ最大の実務的発見 —— 蔵は「分析値のアルコール度数」と「ラベルのアルコール度数」を別々に公表している。**
>
> | ワイン | 分析値 | 🔴 ラベル値 |
> |---|---|---|
> | **Château Cheval Blanc 2018** | **14,56°** | **14,5°** |
> | 🔴 **Le Petit Cheval 2018** | **14,36°** | 🔴 **14,5°（＝ grand vin と同じ）** |
> | **Château Cheval Blanc 2014** | **13,40°** | **13,5°** |
> | **Le Petit Cheval 2014** | **13,05°** | **13°** |
>
> 🔴 **2018 年については、grand vin と second vin のラベル表示アルコールが**同じ 14,5°**である。
> したがって 2018 行はアルコール表示でも区別できない。区別できるのは、上記 ① のメダイヨンと `1ᵉʳ GRAND CRU CLASSÉ "A"` の行だけである。**

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Cheval Blanc`** |
| **Canonical Name** | ✅ **`Château Cheval Blanc`**（蔵の表記。ラベル上も `Château Cheval Blanc`） |
| 🔴 **法人名（サイト運営者）** | ✅ 🏛 🔴 **`Château Cheval Blanc SAS`**<br>✅ **Mentions Légales 逐語：「`Information éditeur` / `Château Cheval Blanc SAS` / `Mail : contact@chateau-chevalblanc.com` / `Téléphone : +33 (0)5 57 55 55 55` / `Adresse : Château Cheval Blanc 33330 Saint-Emilion – FRANCE` / `SIREN : 781985759` / `Numéro de TVA intracommunautaire : FR67781985759`」**<br>🏛 **`recherche-entreprises.api.gouv.fr` と完全一致：`SIREN 781985759` / 本店 `SIRET 78198575900013` / `NAF 01.21Z`（culture de la vigne）/ `nature juridique 5710`（SAS）/ `état A` / **établissement は 1 つだけ** / `tranche_effectif_salarie 21`（2023 年基準）** |
| 🔴 **登記上の役員** | 🏛 🔴 **`LURTON Pierre` —— `Président de SAS`**<br>🏛 🔴 **`CLOUET Pierre-Olivier Jean-Claude Richard` —— `Directeur Général`**<br>🏛 **`DELOITTE & ASSOCIES` —— `Commissaire aux comptes titulaire`**<br>✅ **蔵の側の記述と整合：`/lequipe/`「**Pierre Lurton, en tant que directeur, incarne depuis 1991 le chef d'orchestre de Château Cheval Blanc**」／`/societe-a-mission/`「**Pierre-Olivier Clouet, directeur du Château Cheval Blanc**」／Mentions Légales の `Responsable de publication` も `Pierre-Olivier Clouet`** |
| 🔴 **所有者** | ✅ 🔴 **蔵の記述：「**Le passage de flambeau intervient à l'automne 1998. … `Bernard Arnault` et le baron `Albert Frère` deviennent propriétaires du prestigieux Château**」**<br>⚠️ 🔴 **蔵は `Bernard Arnault` と `baron Albert Frère` を**個人名**で書く。`LVMH` の語は取得した生産者資料 109,806 字の中に **0 件**である。**<br>⚠️ 🏛 🔴 **`recherche-entreprises` は役員は返すが**株主構成を公開しない**。したがって「LVMH が所有する」という命題は、本書が触れた公的登録簿では確認できていない。本書は蔵の書きぶり（個人 2 名）をそのまま記録し、法人所有への言い換えをしない**<br>⚠️ **Albert Frère 男爵は 2018 年に没しているが、蔵は現在の持分の帰属を書いていない** |
| **所在** | ✅ 🏛 **`Château Cheval Blanc, 33330 Saint-Emilion, FRANCE` ／ `+33 (0)5 57 55 55 55`**<br>🏛 **登記上の siège 表記は `CHEVAL BLANC CHATEAU DU CHEVAL BLANC 33330 SAINT-EMILION`（緯度 `44.919507` / 経度 `-0.189694`）** |
| 🔴 **ラベル上の表記** | ✅ 🔴 **`Château Cheval Blanc` / `St Émilion Grand Cru` / `1ᵉʳ GRAND CRU CLASSÉ "A"` / `Mis en bouteille au Château` ＋ 金メダイヨン 2 個。2014・2018 の公式ボトルショットを拡大実読** |
| 🔴 **混同してはいけない別事業（同一グループ内）** | 🏛 🔴 **`chevalblanc.com` = **LVMH のホテル／レストラン・ブランド「Cheval Blanc」**（Courchevel・Maldives ほか）。実取得して確認：`<title>Cheval Blanc - Hôtels, Restaurants Étoilés, Spas`、本文に `lvmh` が 266 回。**🔴 **蔵とは別事業である。同じ資本圏にあるぶん、名前の一致は**より**危険である**<br>🏛 **`chateau-chevalblanc.com`（RDAP 登録 2000-02-14）は `www.chateau-cheval-blanc.com` へ 301 リダイレクトする。蔵側の保有と読める**<br>⚠️ **`cheval-blanc.com`（RDAP 登録 2002-06-13、NS は蔵と同じ `*.NS.DOMAINOO.FR`）は 25 秒でタイムアウトし応答を得られなかった。本書はこのドメインを一切引用していない** |
| 🔴 **混同してはいけない別ワイン（同一蔵の姉妹）** | ✅ 🔴 **`Château Quinault L'Enclos`（2008 年取得・リブルヌ市内・19 ha）—— 🔴 **AOC は「Saint-Emilion」であって「Saint-Emilion grand cru」ではない**（蔵の記述「**tout en relevant de la prestigieuse appellation Saint-Emilion**」）**<br>✅ **`Cheval des Andes`（アルゼンチン・メンドーサ、1999 年〜）**<br>✅ **`Le Petit Cheval`（赤・1988 年〜）／`Le Petit Cheval — le blanc`（白・2014 年〜、AOC Bordeaux）** |
| 🔴 **canonical id** | 🔍 🔴 **無し（0 件）。**`producer` 完全一致 0 ／ `producer` 部分一致 `cheval` も 0 |
| 🏛 **ドメイン** | 🏛 **`CHATEAU-CHEVAL-BLANC.COM` —— Verisign RDAP：登録 `1997-05-28`／満了 `2027-05-27`／最終更新 `2026-03-26`／NS `A–D.NS.DOMAINOO.FR`**<br>🔴 **29 年の継続登録。なりすまし用の新規ドメインではない** |

---

## Overview

✅ **フランス、ボルドー右岸、サンテミリオン。ポムロールとの境に接する一枚岩の畑。
1832 年に Jean-Jacques Ducasse が中心部を購入して以来 190 年余、所有者の交代は 1998 年の 1 度きりである。**

✅ 🔴 **蔵の自己規定は `/vin/chateau-cheval-blanc/` の 2 文に集約される。**
✅ **「**Le domaine de Château Cheval Blanc est ancré depuis deux siècles sur la commune de Saint-Émilion.
Il couvre 39,5 hectares divisés en 55 parcelles, lesquelles présentent la particularité d'être toutes différentes,
et donc toutes uniques.**」**
✅ **「**Une vinification parcellaire permet à chacune de ces parcelles de s'exprimer pleinement avant l'assemblage,
afin d'offrir à chaque millésime une parfaite cohérence.**」**

✅ **土壌についての蔵の中心的主張：「**Cheval Blanc jouit d'un terroir unique, où graves et argiles cohabitent
à proportion à peu près égale. Un pur hasard pourtant fondamental dans son histoire.**」
さらに「**si la plupart des autres crus réputés de Saint-Emilion sont localisés sur les formations calcaires datant
du Tertiaire, Cheval Blanc se situe sur les alluvions Quaternaires de l'Isle. Il partage cette formation …
avec la plupart des crus prestigieux de Pomerol.**」**
🔴 **すなわち「サンテミリオンにありながら地質的にはポムロール側」というのが蔵自身の位置づけである。**

### 🔴 製品体系（✅ `vin-sitemap.xml`（3 URL）＋ ナビゲーションの機械列挙から確定）

| ワイン | 位置づけ | AOC |
|---|---|---|
| 🔴 ✅ **Château Cheval Blanc** | **grand vin** | 🔴 **Saint-Émilion grand cru**（ラベル実読） |
| 🔴 ✅ **Le Petit Cheval** | 🔴 **second vin。1988 年ミレジム誕生。**✅ 「**Né avec le millésime 1988**」「**produit à partir d'un quart, tout au plus, de la récolte**」 | 🔴 **Saint-Émilion grand cru**（ラベル実読・grand vin と同一表記） |
| ✅ **Le Petit Cheval — le blanc** | ✅ **白。初ヴィンテージ 2014。**「**le millésime 2014 signe le premier d'un Bordeaux blanc dans le giron de Cheval Blanc**」 | ✅ 🔴 **Bordeaux（白）。Saint-Émilion 系ではない** |
| ✅ **Château Quinault L'Enclos** | ✅ **別の城（2008 年取得・リブルヌ・19 ha）** | ✅ 🔴 **Saint-Emilion（無印。grand cru ではない）** |
| ✅ **Cheval des Andes** | ✅ **アルゼンチン・メンドーサ（1999 年〜）** | — |

🔴 **OBP 2 行は上表の 1 行目か 2 行目のどちらかである。行の情報だけでは決まらない。**

🔍 **THÉSEUS における状態は「2 行に対して 0 レコード」。canonical はこの蔵をまったく知らない。**

---

## History

⚠️ **前置き。蔵は `/histoire/` を散文で書いており、年表の形式は取っていない。本節は年が明示されている記述だけで構成する。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| **1546 / 1587** | **土地の賃貸借と分益小作の文書。「Au Cheval-Blanc」という métairie の名が現れる** | ✅ `/histoire/` |
| 🔴 **1832** | 🔴 **Jean-Jacques Ducasse（リブルヌ裁判所長）が domaine の中心部を購入。「La carrière prestigieuse de Cheval Blanc débute en 1832」** | ✅ `/histoire/` |
| 🔴 **1832〜1852 頃** | 🔴 **`Château Figeac` から区画を順次買い増して現在の parcellaire が成立。「**l'achat successif de parcelles provenant du Château Figeac permettra la constitution du domaine de Cheval Blanc dont le parcellaire de 39 hectares est pratiquement identique depuis lors**」**<br>🔴 **Batch 17 で並行調査されている Figeac と、この蔵は同一の土地から分かれている** | ✅ `/histoire/` |
| 🔴 **1852** | 🔴 **「Cheval Blanc」名での初の商業リリース。「**dès 1852, l'ancien « vin de Figeac » est commercialisé pour la première fois sous le nom de Cheval Blanc**」** | ✅ `/histoire/` |
| **1860 年代半ば〜1871** | **Jean Laussac-Fourcaud による改植。「**pour moitié de Merlot … et pour moitié de Cabernet Franc**」、1871 年完了** | ✅ `/histoire/` |
| 🔴 **1862** | 🔴 **ロンドン万博で初のメダル（銅）。**✅ 「**la représentation de cette médaille de bronze orne toujours les étiquettes**」<br>🔴 **これがラベル左右のメダイヨンの由来である。実読で 2 個確認済** | ✅ `/histoire/` |
| **1878 / 1886** | **パリ万博で金メダル（「figure elle aussi, depuis, sur la robe des flacons」）、アントワープ万博で 2 つ目の金** | ✅ `/histoire/` |
| **1888** | **Jean Laussac-Fourcaud 没。子の Albert Fourcaud-Laussac が継承、木製タンク 12 基を導入（1966 年まで使用）** | ✅ `/histoire/` |
| **1911** | **「**la proportion de Cabernet Franc avoisinait déjà 50 %**」** | ✅ `/le-vignoble/` |
| 🔴 **1954** | 🔴 **サンテミリオン初の格付けで `Premier Grand Cru Classé « A »`。「**En 1954, lors de la première classification des vins de Saint-Emilion, Cheval Blanc obtient la distinction suprême**」**<br>🏛 **INAO の cahier des charges も AOC「Saint-Emilion grand cru」を「**initialement reconnue par le décret du 7 octobre 1954**」とする。年が一致する** | ✅ `/histoire/` ／ 🏛 INAO cdc |
| 🔴 **1991** | 🔴 **Pierre Lurton が directeur に。「**Pierre Lurton … incarne depuis 1991 le chef d'orchestre**」** | ✅ `/lequipe/` |
| 🔴 **1998 秋** | 🔴 **所有者交代（190 年で唯一）。`Bernard Arnault` と `baron Albert Frère`** | ✅ `/histoire/` |
| 🔴 **2006** | 🔴 **`Château La Tour du Pin`（cru classé・約 8 ha）を取得。のちの Petit Cheval blanc の畑** | ✅ `/vin/le-petit-cheval-le-blanc/` |
| **2008** | **`Château Quinault L'Enclos` 取得（19 ha・リブルヌ）／La Tour du Pin で Sauvignon blanc への高接ぎ試験開始** | ✅ `/chateau-quinault-lenclos/` ／ `/histoire/` |
| 🔴 **2011 年 6 月** | 🔴 **Christian de Portzamparc 設計の新 chai 落成** | ✅ `/le-chai/` |
| **2012** | **La Tour du Pin の一部が Château Cheval Blanc の assiette foncière に編入** | ✅ `/vin/le-petit-cheval-le-blanc/` |
| **2013-11-20** | **chai が Chicago Athenaeum の国際建築賞を受賞** | ✅ `/le-chai/` |
| 🔴 **2014** | 🔴 **`Le Petit Cheval — le blanc` の初ヴィンテージ（2016 年 9 月に発表）** | ✅ `/histoire/` |
| 🔴 **2021 年 5 月** | 🔴 **『Manifeste pour une agriculture (anti)conventionnelle』公表** | ✅ `/societe-a-mission/` |
| 🔴 **2021 年 7 月** | 🔴 **`Premier Grand Cru Classé « A »` の classement から離脱を決定** | ✅ `/histoire/` |
| 🏛 **2022-12-15 / 22** | 🏛 **`Arrêté du 15 décembre 2022`（JORF 2022-12-22）が新 classement を homologue、récolte 2022 から適用、2012 年 arrêté を廃止。Cheval Blanc は不掲載** | 🏛 Légifrance |
| 🔴 **2025-03-05** | 🔴 **`société à mission` に移行。「Le 5 mars 2025, Château Cheval Blanc devient société à mission」**<br>⚠️ 🏛 **`recherche-entreprises` の `est_societe_mission` は **`false`** のまま。登記フラグと蔵の宣言が食い違う（→ Open Questions 5）** | ✅ `/societe-a-mission/` ／ 🏛 register |

---

## Location

| | |
|---|---|
| **Country** | **France** |
| **Region** | **Bordeaux**（🔍 canonical のボルドー・レコードは `region = 'Bordeaux'`・`subregion` に村名） |
| 🔴 **AOC** | 🏛 🔴 **`Saint-Emilion grand cru`（ラベル実読 ＋ 格付け arrêté の対象 AOC が同一であることから確定）** |
| **Commune** | ✅ **Saint-Émilion（33330）。ポムロールとの境** |
| 🔴 **蔵が主張する地質** | ✅ **「**graves et argiles cohabitent à proportion à peu près égale**」／「**les alluvions Quaternaires de l'Isle**」（＝サンテミリオンの主流である第三紀石灰岩ではない）** |

### 🏛 🔴 AOC の同定 —— **`Saint-Émilion` と `Saint-Émilion grand cru` は別々の 2 つの AOC である**

🏛 🔴 **INAO の製品ページと cahier des charges を両方とも実取得して確認した。両者は「1 つの AOC の中の品質段階」ではない。**

| | 🏛 **AOC `Saint-Emilion`** | 🏛 **AOC `Saint-Emilion grand cru`** |
|---|---|---|
| **INAO 製品エントリ** | `/produit/saint-emilion-17447` | `/produit/saint-emilion-grand-cru-17448` |
| 🔴 **初認定** | 🔴 **`décret du 14 novembre 1936`** | 🔴 **`décret du 7 octobre 1954`** |
| 🔴 **現行 cdc の homologation** | 🔴 **`décret n° 2011-1814 du 7 décembre 2011`**、arrêté du 22 novembre 2017 で改正 | 🔴 **`décret n° 2011-1779 du 5 décembre 2011`**、décret n°2015-659、arrêté du 22 novembre 2017 で改正 |
| **色** | **`réservée aux vins tranquilles rouges`** | **`réservée aux vins tranquilles rouges`** |
| 🔴 **補完表示** | 🔴 **「Pas de disposition particulière.」＝ 格付け表示の規定を持たない** | 🔴 **「**Le nom de l'appellation peut être complété par les mentions « grand cru classé » ou « premier grand cru classé »**」** |
| 🔴 **基準収量 / 上限収量** | 🔴 **53 hL/ha / 65 hL/ha** | 🔴 **46 hL/ha / 55 hL/ha** |
| **地理的範囲** | **同一の 9 コミューン（Saint-Christophe-des-Bardes ほか ＋ リブルヌの一部）** | **同一** |

🔴 **決定的なのは補完表示の欄である。「premier grand cru classé」という**格付けの言葉を許すのは grand cru の側の cdc だけ**であり、
無印の `Saint-Emilion` にはその規定が無い。**
🔴 **さらに `Arrêté du 29 octobre 2012` も `Arrêté du 15 décembre 2022` も、どちらも表題が
「**le classement des crus de l'appellation d'origine contrôlée « Saint-Emilion grand cru »**」である。**
→ 🔴 **格付けは AOC「Saint-Emilion grand cru」に紐づく。Cheval Blanc は 1954 年以来その格付けに載ってきたのだから、
この蔵が名乗る AOC は `Saint-Emilion grand cru` である。ラベル実読とも一致する。**
🔴 **収量からの傍証：2018 年 44,8 hL/ha ／ 2014 年 33,9 hL/ha はいずれも grand cru の基準 46 hL/ha 以内である。**

⚠️ 🔴 **注意 —— 蔵自身は `Saint-Émilion Grand Cru` という語をサイト本文で 1 度も書かない。**
🔴 **取得した生産者資料 109,806 字を機械検索した結果、`saint-émilion grand cru` / `saint-emilion grand cru` は
**大文字小文字を無視して 0 件**である。蔵が書くのは「**le territoire de l'appellation d'origine contrôlée « Saint-Emilion »**」のみ。**
🔴 **AOC 名を確定できたのは、ラベル画像の実読と INAO / Légifrance の法令からであって、蔵の散文からではない。**

### 🔴 畑（✅ 蔵が `/vin/chateau-cheval-blanc/` に埋め込む SVG の `data-*` 属性を機械抽出。**本節で最も密度の高い一次データ**）

🔴 **蔵は区画マップをインライン SVG として配信しており、各ポリゴンが
`data-chateau` / `data-nom`（区画名）/ `data-plantation`（植栽年）/ `data-prod`（実面積）/ `data-cadastre`（地籍面積）/ `data-cepage` を持つ。
本書はこれを機械抽出した。マップの見出しは「**Château Cheval Blanc en 2023**」である。**

| | 🔴 Château Cheval Blanc | 🔴 Le Petit Cheval — le blanc |
|---|---|---|
| **ポリゴン数** | 🔴 **59**（うち 11 は数値欠落） | 🔴 **17**（うち 5 は数値欠落） |
| **`prod. réelle` 合計** | 🔴 **32,5411 ha** | 🔴 **4,9747 ha** |
| **`prod. cadastrale` 合計** | 🔴 **35,5163 ha** | 🔴 **5,6268 ha** |
| **品種別（実面積）** | 🔴 **Cabernet franc 25 区画 17,1351 ha（52,7%）／Merlot 22 区画 13,2677 ha（40,8%）／Cabernet Sauvignon 3 区画 1,3789 ha（4,2%）／Malbec 1 区画 0,7594 ha（2,3%）** | 🔴 **Sauvignon Blanc 9 区画 3,9237 ha（78,9%）／Sémillon 3 区画 1,0510 ha（21,1%）** |
| **植栽年の幅** | 🔴 **1920 〜 2023（27 の異なる年）** | **1982 〜 2016** |

🔴 **区画には固有名がある（例：`11A - Les 2 journaux des Argiles`（1952 年植栽・CF・1,8638 ha）、
`4 - La Bordure`（2014 年植栽・**Malbec**）、`10A - La Médoquine de la Conseillante`（2018 年植栽・CF）、
`32A - La Tour du Pin Est`）。区画名に隣接シャトー名（`la Conseillante`・`La Tour du Pin`）が現れる。**
⚠️ 🔴 **`Malbec` は 2023 年マップに 1 区画（2014 年植栽）あるが、2014 年・2018 年のフィッシュの畑構成比には Malbec が現れない。
`3 - Les Malbecs de St Martin` は 2023 年植栽である。すなわち Malbec は近年の導入であり、OBP 2 本には関係しない。**

⚠️ 🔴 **上記の面積合計（32,54 ha）は、蔵が同じ頁の冒頭で書く「39,5 ha」とも `/le-vignoble/` の「42 ha」とも一致しない。
数値欠落 11 区画があるため単純合計は下限値である。本書はどれも「蔵の数字」として併記し、1 つに決めない。**

❓ **公式に無い**: 総作付面積の確定値、区画数の確定値（年ごとに 51/52/55/56/59）、台木、植栽密度（cdc の下限 5 500 pieds/ha は
AOC 全体の規定であって蔵の実数ではない）、灌漑、区画ごとの土壌の詳細な対応、Le Petit Cheval 専用区画（✅ 蔵は「**Aucune parcelle
n'est dédiée à sa production**」と明記＝存在しない）。

---

## Farming

### ✅ 蔵の総論（`/lagroecologie/` ／ `/la-viticulture/`）

✅ 🔴 **この蔵は「有機」や「ビオディナミ」を名乗らない。名乗るのは `agroécologie` である。取得資料中の出現回数は `agroécolog*` が 29 回、
`bio` が 8 回（ただし後述のとおり `biodiversité` などの語中を含む）、`HVE` が 0 回、`Demeter` が 0 回である。**

✅ **「**Pour Cheval Blanc, l'agroécologie peut se résumer ainsi : une agriculture qui s'occupe d'écologie.
Une agriculture non pas de réparation, mais de préservation.**」**

✅ **蔵が挙げる 3 本の柱：**
1. ✅ 🔴 **`L'arrêt du labour`（不耕起）。**「**Nous prônons une viticulture sur un sol vivant, c'est-à-dire toujours couvert**」。
   ✅ **収穫後にイネ科＋マメ科の混播を畝間に播き、冬に「couchées-roulées」して緑肥にする。
   ⚠️ **例外を蔵自身が書いている：「**nous avons tout de même conservé un léger chaussage-déchaussage sur une bande de
   30 centimètres en-dessous de chaque pied**」。すなわち完全な不耕起ではない。**
   ✅ **被覆作物の内訳を図で明示：`White radish – cruciferous` / `Wild rye - grasses` / `Clover - carnations - legumes` / `White mustard – cruciferous`。**
2. ✅ 🔴 **`L'agroforesterie`。**「**Trois mille arbres forestiers et fruitiers ont été plantés sur l'ensemble du domaine,
   autour des parcelles mais aussi en leur sein, dans les rangs de vigne.**」
3. ✅ **`La polyculture`。**✅ **畜産・野菜栽培・果樹園・花畑・養蜂が畑と同居する（`/histoire/`：「**la viticulture côtoie l'élevage,
   le maraîchage, les potagers, les vergers, les jardins de fleurs et les ruches**」）。**

✅ **葡萄栽培の細部も公表されている：区画ごとに専任の剪定者（「**chaque parcelle possède son tailleur attitré**」）、
畝は南北向きで東側のみ除葉（「**il s'agit d'effeuiller les plantes du côté Est**」）、7 月と véraison 後の 2 回のグリーンハーベスト。**

### 🏛 🔴 Agence Bio による照合（**本節でもっとも価値のある部分。陽性対照つき**）

🏛 🔴 **`opendata.agencebio.org/api/gouv/operateurs/?siret=78198575900013` を実取得した。結果は
「登録されている。ただし葡萄と葡萄酒は入っていない」である。**

| 項目 | 値 |
|---|---|
| **`raisonSociale`** | 🏛 **`CHATEAU CHEVAL BLANC`** |
| **`siret`** | 🏛 **`78198575900013`**（登記の siège と完全一致） |
| **`numeroBio`** | 🏛 **`60268`** |
| **`gerant`** | 🏛 **`Pierre Olivier CLOUET`**（登記の DG と一致） |
| 🔴 **`datePremierEngagement`** | 🔴 **`2024-03-12`** |
| 🔴 **認証機関** | 🏛 🔴 **`Ecocert France`（`FR-BIO-01`）／`etatCertification: ENGAGEE`／`dateEngagement 2024-03-12`／停止・中止なし** |
| 🔴 **`productions`（20 件）** | 🔴 **Plants et semences potagers ／ Légumes frais ／ Fleurs coupées ／ Semences florales ／ Figues ／ Mandarines et clémentines ／ Pommes de table ／ Coings ／ Cerises ／ Pêches ／ Nectarines ／ Prunes ／ Autres fruits à pépins ／ Framboises ／ Fraises ／ Autres baies ／ Autres fruits à coque ／ Plantes aromatiques et médicinales ／ Jachère ／ Autres légumes à racine** |
| 🔴 **`Raisin de cuve` / `Vins de raisin`** | 🔴 **0 件（1 つも無い）** |
| **`annuaireActivites`** | 🏛 **`Maraîchage` / `Culture de pommes de terre`** |
| **`mixite`** | 🏛 **`Oui`**（＝有機と非有機の混在経営） |

🔴 **陽性対照（同じクエリ形式が「葡萄が入っている生産者」に対してどう答えるかを実測した）：**

| 生産者 | `datePremierEngagement` | 🔴 `Raisin de cuve` / `Vins de raisin` | 認証機関 |
|---|---|---|---|
| 🏛 **Château Pontet-Canet**（`33515866300013`） | **2005-11-02** | 🔴 **両方あり** | Ecocert France |
| 🏛 **Société Civile du Château Palmer**（`78186342800012`） | **2011-09-08** | 🔴 **両方あり** | Ecocert France |
| 🏛 **Château Guiraud**（`32251954700010`） | **2006-03-06** | 🔴 **両方あり** | Bureau Veritas |

🔴 **したがって「Cheval Blanc の記録に `Raisin de cuve` が無い」は API の取りこぼしではない。同じ API・同じクエリが
3 件の対照でいずれも葡萄を返している。**

🔴 **本書の判定（2 段構え）：**
1. 🔴 **`datePremierEngagement` が **2024-03-12** である以上、**2014 年および 2018 年の収穫は、いかなる有機認証の射程にも入らない**。
   Batch 15 の Gonon 型（現行の EU 2018/848 証明書が過去ヴィンテージを品目別に担保する）経路は、engagement が 2024 年である本件では成立しない。**
2. 🔴 **さらに、2024 年以降についても、有機の対象は**野菜・果樹・花・香草・休耕地**であって**葡萄ではない**。
   `mixite: Oui` はこれと整合する（蔵は葡萄を非有機、多品目農業を有機として運営している）。**

⚠️ 🔴 **名前の部分一致の罠（`D-2026-08-05-08`）が Agence Bio 側にも実在する。**
🏛 **`?nom=cheval blanc` は 6 件を返す：`CHATEAU CHEVAL BLANC`（本件）／`CHEVAL BLANC (EARL)`（SIRET `88086988800011`）／
`CHEVAL BLANC EARL ARNAUD Carla`（SIRET 空欄）／`GAEC DU CHEVAL BLANC`（`42373735200017`）／
`L'ATELIER DU CHEVAL BLANC`（`93385384800010`）／`OP LES FRUITS DE CHEVAL BLANC`（`79822112300010`）。**
🔴 **本書は SIRET 完全一致でしか同定していない。**

### 🏛 ⚠️ cahier des charges 側の環境要件（**ただし本 2 本には適用されない**）

🏛 **INAO の cdc（2023 年 2 月 7 日の comité national が採択した**変更案**）第 VI 章は
「**Les produits bénéficiant du SIQO … sont issus soit : d'exploitations certifiées en agriculture biologique … ；
d'exploitations certifiées de niveau 3 de la certification environnementale … ；de niveau 2 …**」を課す。**
⚠️ 🔴 **これは PNO（procédure nationale d'opposition）にかけられた**変更案**であり、冒頭に
「**Cette modification du cahier des charges ne saurait préjuger de la rédaction finale**」という AVERTISSEMENT が付いている。
🔴 **本書はこれを 2014 年・2018 年の要件として適用しない。**（現行 cdc の homologation は 2011 年の décret ＋ 2017 年の arrêté である。）

⚠️ 🔴 **未実施：HVE（Haute Valeur Environnementale）年鑑の照合。蔵は HVE を 1 度も名乗っておらず（`HVE` の出現 0 件）、
本書は照合していない。**⚠️ **「照合していない」は「不在」ではない。**
✅ **なお `/le-chai/` の `HQE` は**建物**の認証（Haute Qualité Environnementale）であって農法の認証ではない。混同しない。**

❓ **公式に無い**: 銅・硫黄の使用量、防除の実際（⚠️ ただし蔵は 2014・2018 とも「**forte pression de mildiou**」＝
ベト病の強い圧力を明記しており、無防除ではありえない）、堆肥、家畜の頭数、葡萄畑を有機に転換する計画の有無。

---

## Winemaking

### 🔴 ✅ OBP 2 行の per-vintage データ（**蔵の AJAX フィッシュを実取得。取得経路つき**）

🔴 **取得経路：`POST https://www.chateau-cheval-blanc.com/wp-admin/admin-ajax.php`
`action=load_millesime_by_ajax&id=<post_id>`（2026-08-07 取得）。
`id 772` = Château Cheval Blanc 2018 ／ `id 697` = 同 2014 ／ `id 1774` = Le Petit Cheval 2018 ／ `id 1757` = 同 2014。**
🔴 **`CDX-30` に対する本件の状況：この蔵は per-vintage データを PDF ではなく HTML で配信している。
したがって Darioush 型の「PDF の不可視層」ハザードは構造的に発生しない。可視面＝取得したテキストである。**

| 項目 | 🔴 **Château Cheval Blanc 2018** | 🔴 **Château Cheval Blanc 2014** |
|---|---|---|
| 🔴 **アッサンブラージュ** | ✅ 🔴 **Merlot 54% ／ Cabernet Franc 40% ／ Cabernet Sauvignon 6%** | ✅ 🔴 **Merlot 55% ／ Cabernet Franc 45%**（🔴 **CS ゼロ**） |
| 🔴 **畑の状態（当年）** | ✅ **39 ha / 52 parcelles。うち生産中 32,3 ha（43 区画）、休耕 1,9 ha（2 区画）、若木 4,9 ha（7 区画）**<br>**畑の構成比 Merlot 48% / CF 47% / CS 4,7%** | ✅ **39 ha / 51 parcelles。うち生産中 33 ha（42 区画）、休耕 4,4 ha（6 区画）、若木 1,7 ha（3 区画）**<br>**畑の構成比 Merlot 48% / CF 50% / CS 2%** |
| 🔴 **収穫** | ✅ **9 月 10 日 〜 10 月 11 日、摘み取り 14 日** | ✅ **9 月 19 日 〜 10 月 10 日** |
| 🔴 **収量** | ✅ 🔴 **44,8 hL/ha** | ✅ 🔴 **33,9 hL/ha** |
| 🔴 **酵母** | ✅ 🔴 **`levures indigènes (sélectionnées sur le domaine)` と明記** | ⚠️ 🔴 **2014 年のフィッシュには酵母の記述が無い**（2018 年にはある。→ Staff Notes ⑦） |
| **醸造** | ✅ **区画別醸造・穏やかな抽出・長期マセラシオン・手作業のルモンタージュ・4 週間の cuvaison 中に délestage 1 回。マロラクティックはタンクで** | ✅ **同左（酵母の記述を除き文言はほぼ同一）** |
| 🔴 **樽熟** | ✅ 🔴 **16 か月・**新樽 100%** | ✅ 🔴 **16 か月・**新樽 100%** |
| 🔴 **生産本数** | ✅ 🔴 **127 701 本** | ✅ 🔴 **78 747 本** |
| 🔴 **瓶詰日** | ✅ 🔴 **2020 年 7 月 8 日** | ✅ 🔴 **2016 年 7 月 6 日** |
| 🔴 **収穫の配分** | ✅ 🔴 **Château Cheval Blanc 74% ／ Vrac 16% ／ Le Petit Cheval 10%** | ✅ 🔴 **Château Cheval Blanc 66% ／ Le Petit Cheval 23% ／ Vrac 11%** |
| 🔴 **アルコール（分析値 / ラベル）** | ✅ 🔴 **14,56° / 14,5°** | ✅ 🔴 **13,40° / 13,5°** |
| **総酸（g/L H₂SO₄）** | ✅ **2,76** | ✅ **3,39** |
| **pH** | ✅ **3,77** | ✅ **3,59** |
| ⚠️ **樽の産地・製樽業者** | ⚠️ **フィッシュには記載なし**（✅ `/la-vinification/` に総論あり。下記） | ⚠️ **同左** |

🔴 **同じ 2 年の `Le Petit Cheval`（＝取り違え先）：**

| 項目 | 🔴 **Le Petit Cheval 2018** | 🔴 **Le Petit Cheval 2014** |
|---|---|---|
| 🔴 **アッサンブラージュ** | ✅ 🔴 **Merlot 70% ／ Cabernet Franc 30%** | ✅ 🔴 **Merlot 59% ／ Cabernet Franc 41%** |
| 🔴 **樽熟** | ✅ 🔴 **16 か月・**新樽 50% ＋ 1 回使用 50%**（「issues des mêmes tonneliers」＝ grand vin と同じ製樽業者）** | ✅ 🔴 **同左** |
| 🔴 **生産本数** | ✅ 🔴 **21 274 本** | ✅ 🔴 **27 226 本** |
| 🔴 **瓶詰日** | ✅ 🔴 **2020 年 7 月 6 日**（grand vin の 2 日前） | ✅ 🔴 **2016 年 7 月 5 日**（grand vin の 1 日前） |
| 🔴 **アルコール（分析値 / ラベル）** | ✅ 🔴 **14,36° / **14,5°**（＝ grand vin と同じラベル値）** | ✅ 🔴 **13,05° / 13°** |
| **総酸 / pH** | ✅ **2,61 / 3,79** | ✅ **3,36 / 3,63** |

🔴 **気候・生育サイクル・収量の記述は、grand vin と second vin のフィッシュで**逐語同一**である
（同じ畑・同じ年なので当然だが、機械的にはこの 2 件は本文の大半が重複する）。**
🔴 **区別できるのは ①アッサンブラージュ ②新樽比率 ③生産本数 ④瓶詰日 ⑤分析値 の 5 項目だけである。**

### ✅ 蔵全体の醸造（`/la-vinification/` ／ `/le-chai/`）

| 項目 | 蔵の記述 |
|---|---|
| 🔴 **タンク** | ✅ 🔴 **`soixante-sept cuves`（67 基）を 6 列に配置。コンクリート製・一体成形・**14 種類の容量**で `12 à 113 hectolitres`**<br>🔴 **各タンクは毎年 1 区画専用に割り当てられ、側面に 2 枚のプレート（固定＝タンク番号と容量／着脱式＝区画番号・品種・植栽年）を掲げる** |
| **仕込み** | ✅ **選果台 → 450 kg の cuvon → 重力で充填（`sans pompage`）、タンクは 3/4 まで** |
| **発酵** | ✅ **2 日目に自家培養の野生酵母で開始。ルモンタージュは 1 日 3 回、手作業で marc に散布** |
| 🔴 **日々の官能検査** | ✅ 🔴 **「**Cette dégustation quotidienne des cinquante-six parcelles du domaine s'étend sur un mois et demi.**」<br>⚠️ 🔴 **ここでも区画数は「56」である（フィッシュの 51/52 とも、マップの 59 とも違う）** |
| **後発酵** | ✅ **28〜30 ℃ で数日置いてから écoulage。プレスワインは全体の 10%、🔴 **grand vin にも second vin にも使わない**（「**écartés du grand vin comme du second, étant considérés comme trop rustiques**」）** |
| **マロラクティック** | ✅ **タンクで 20 ℃。3 週間〜数か月。終了後に最小限の SO₂** |
| 🔴 **樽熟** | ✅ 🔴 **16〜18 か月、地下 14 ℃ 一定。**各ミレジムは 300〜450 樽に分かれる**。樽はすべて番号管理され毎年入れ替え。
樽材は **180 年・200 年・350 年**のフランス産オーク** |
| 🔴 **アッサンブラージュ** | ✅ 🔴 **3 か月の熟成後に初めて区画どうしが出会う。「**entre quinze et trente-cinq parcelles participent à l'élaboration du grand vin,
le nombre de parcelles « élues » variant d'une année à l'autre**」** |
| 🔴 **`Le Petit Cheval` の設計** | ✅ 🔴 **専用区画は無い（「**Aucune parcelle n'est dédiée à sa production**」）。全区画が候補。「**produit à partir d'un quart, tout au plus, de la récolte**」** |
| ⚠️ **chai** | ✅ **Christian de Portzamparc 設計、2011 年 6 月落成。**HQE 認証を受けた最初の chai**。2013-11-20 に Chicago Athenaeum の国際建築賞** |

⚠️ 🔴 **ブリーフが前提としていた「52 parcels / 52 vats」は、実測では成立しない。**
🔴 **タンクは **67 基**（`/le-chai/`）。区画数は年により 51 / 52 / 55 / 56 / 59 と揺れる。
「52 区画」は **2018 年ミレジムに限った数字**であって、蔵の恒常的な構成ではない。**

---

## Style

🔴 **蔵は 4 本すべて（grand vin と second vin の 2014・2018）に公式テイスティングノートを付けている。以下はすべて蔵の逐語。第三者の評は 1 件も使っていない。**

### 🔴 Château Cheval Blanc 2018

✅ **年の性格：「**2018 restera gravé dans les mémoires pour la très forte pression du mildiou observée au vignoble.
Heureusement le temps a totalement basculé sur les mois d'août, septembre et octobre assurant ainsi une matière première
d'une qualité remarquable.**」**
✅ **「**Robe profonde, d'un rouge intense. Nez dominé par une note florale et fruitée, framboise, violette.
A l'aération, arômes de cerises noires, mûres, cassis, rose, lilas. Notes balsamiques et épicées, arômes de fèves de cacao,
de poivre noir. Attaque somptueuse, volumineuse et pleine. Richesse tannique qui impressionne par sa puissance et son onctuosité.
Trame continue, profonde, longue, ferme, parfaitement enveloppante et raffinée. La structure racée se prolonge sur une finale
interminable, croquante, qui conserve sa fraicheur.**」**

### 🔴 Château Cheval Blanc 2014

✅ **年の性格：「**2014 est une année humide jusqu'à fin août. Les précipitations de l'été favorisent le grossissement des baies
et donc une certaine dilution, en particulier sur le cépage Merlot. Cependant, une très belle arrière-saison permet d'atteindre
une bonne maturité, avec une absence totale de goûts herbacés. **Les Cabernets profitent particulièrement de ces conditions.**」**
✅ **「**Belle couleur de la robe d'un rubis profond. Nez riche, aérien, signe d'une forte intensité. Arômes de fruits noirs
(mûre, cassis) et de fruits rouges (framboise, cerise). Arôme floral de rose fruitée et capiteuse. Attaque franche et puissante,
texture onctueuse et volontiers grasse en milieu de bouche témoignant de tanins parfaitement mûrs. Finale fraiche, élégante,
de longueur remarquable.**」**

🔴 **造りとの対応（帰結であって、蔵が味を説明したものではない。卓上ではこの区別を守る）：**
🔴 **2014 は収量 33,9 hL/ha・アルコール 13,40°・総酸 3,39・pH 3,59。2018 は 44,8 hL/ha・14,56°・2,76・3,77。**
🔴 **数値の上では 2014 のほうが低アルコール・高酸・低 pH である。蔵が 2014 を「dilution（希釈）」と書いて悲観していないのは、
「**Les Cabernets profitent particulièrement**」＝ カベルネ・フランが救ったという読みによる。実際 2014 のアッサンブラージュは CF 45%、
2018 は CF 40% である。**

### 🔴 Le Petit Cheval 2018 / 2014（**取り違えたときに何を言ってしまうか**）

✅ **2018：「**Reflet de sa belle jeunesse, la robe est rouge rubis. Nez marqué par des notes balsamiques, cacao, caramel,
gousse de vanille, arômes de fruits. Arômes de cerise et fraise à l'aération. … Attaque ample et soyeuse, tanins délicats,
bien enrobés, sans creux en milieu de bouche.**」**
✅ **2014：「**Robe concentrée au cœur foncé. 1ᵉʳ nez intense, mentholé exhalant des arômes de cassis, de violette et un floral
poudré d'amande. L'attaque est ronde, concentrée … Le milieu de bouche, velouté et délicat, se poursuit sur une finale allongée,
aérienne et élégante.**」**
✅ **蔵の位置づけ：「**Petit Cheval incarne … une excellente introduction à Cheval Blanc, dont il est en quelque sorte une
interprétation plus accessible. Il en possède la typicité et s'ouvre légèrement plus rapidement vers l'élégance et la finesse.**」**

🔴 **4 本のノートは互いに明確に違う。したがって「どちらの行か分からないまま、grand vin のノートを読み上げる」ことには実害がある。**

---

## Important Cuvées

### 🔴 まず論点を決着させる —— `Saint-Émilion Grand Cru` とは何か

| 検証 | 結果 |
|---|---|
| 🔴 **これは蔵のキュヴェ名か** | 🔴 **違う。**🏛 **INAO の cahier des charges が定める AOC の名称そのものである（`décret du 7 octobre 1954` で初認定）** |
| 🔴 **これは格付けか** | 🔴 **違う。**🏛 **格付けは同じ cdc の第 II 章「**Le nom de l'appellation peut être complété par les mentions « grand cru classé » ou « premier grand cru classé »**」が定める**別の表示**である**<br>🔴 **ラベル実読でも、AOC 行（`St Émilion Grand Cru`・ゴシック体・リボン内）と格付け行（`1ᵉʳ GRAND CRU CLASSÉ "A"`・ローマン体・その下）は物理的に別の行である** |
| 🔴 **ではメニューの `Saint-Émilion Grand Cru` は誤りか** | 🔴 **誤りではない。ラベルの逐語である。**🔴 **誤りが起きるのは、これを「グラン・クリュに格付けされたワイン」と読むときである** |
| 🔴 **この印字で grand vin と second vin を分けられるか** | 🔴 **分けられない。**🔴 **`Le Petit Cheval` のラベルも同じ `St Émilion Grand Cru` を刷る。実読で確認済** |
| 🔴 **`_parts.rank = "Grand Cru"` は正しいか** | ⚠️ 🔴 **意味論的に誤りである。**🔴 **`Grand Cru` はここでは AOC 名の後半であって、ブルゴーニュ的な階級ではない。matcher は `Saint-Émilion Grand Cru` を `appellation = "saint emilion"` ＋ `rank = "Grand Cru"` に分割したが、**この 2 語で 1 つの AOC 名**である**（→ §Canonical Conflict ②） |
| **判定** | 🔴 **① `Saint-Émilion Grand Cru` は AOC。② 格付けは別行に別途印字される。③ この印字は grand vin と second vin を区別しない。④ したがって 2 行はどちらも単一のワインに確定できない** |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 2 行。2 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` すべて `unresolved`・`confidence 0.0`**）

**2 行に共通する事実**
🔍 **`source_section` `FRANCE | RED > BORDEAUX`／`source_producer_raw` `Cheval Blanc`／`source_wine_raw` `Saint-Émilion Grand Cru`／
`normalized_producer` `cheval blanc`／`normalized_cuvee` `Saint-Émilion`（2 行とも同一）／`_collision_risk` `LOW`／
`source_quality_flags` 空／`proposed_canonical_*` はすべて `null`。**
🔍 **`_parts` は 2 行とも同型：**

```
{"label": null, "appellation": "saint emilion", "appellation_display": "Saint-Émilion",
 "printed_rest": "Saint-Émilion Grand Cru", "varietal": null, "style": null,
 "rank": "Grand Cru", "parens": [], "flags": []}
```

🔍 **matcher の evidence は 2 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Cheval Blanc'`」。**
→ 🔴 **これは正しい挙動である**（→ §Canonical Conflict ①）。

#### 🔴 行 1 —— `obp-beverage-2026-08:0c4b0732de`（**2018** / $2,920）

| | 結果 |
|---|---|
| 🔴 **単一のワインに確定できるか** | 🔴 **できない。**候補は **`Château Cheval Blanc 2018`** と **`Le Petit Cheval 2018`** の 2 つ。両者のラベルはともに `St Émilion Grand Cru` を刷り、`Mis en bouteille au Château **Cheval Blanc**` により生産者名も一致する |
| 🔴 **物理ラベルでの識別点** | 🔴 **① 最上段が `Château Cheval Blanc` か `LE PETIT CHEVAL` か ② 金のメダイヨン 2 個の有無 ③ `1ᵉʳ GRAND CRU CLASSÉ "A"` の行の有無**<br>🔴 **④ アルコール表示では区別できない —— 2018 は両方とも `14,5°`** |
| ✅ **候補 A：Château Cheval Blanc 2018** | ✅ **Merlot 54 / CF 40 / CS 6 ／ 新樽 100%・16 か月 ／ 127 701 本 ／ 瓶詰 2020-07-08 ／ 14,56°(分析) ／ TA 2,76 ／ pH 3,77 ／ 収穫の 74%** |
| ✅ **候補 B：Le Petit Cheval 2018** | ✅ **Merlot 70 / CF 30 ／ 新樽 50% ＋ 1 回使用 50%・16 か月 ／ 21 274 本 ／ 瓶詰 2020-07-06 ／ 14,36°(分析) ／ TA 2,61 ／ pH 3,79 ／ 収穫の 10%** |
| 🏛 **格付け** | 🏛 🔴 **2018 年収穫は `Arrêté du 29 octobre 2012` の適用期間内（récolte 2012 〜 récolte 2021）。候補 A なら `1ᵉʳ Grand Cru Classé "A"` は適法かつ実際に印字されている。候補 B には印字されない** |
| ⚠️ **共通する年の事実（どちらでも言える）** | ✅ **ベト病の強い圧力／8〜10 月の好転／収穫 9/10–10/11・14 日／収量 44,8 hL/ha／自家培養の野生酵母** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |
| 🔒 **本書の処置** | 🔴 **物理ラベル案件（行 1）。**`D-2026-08-04-02` に基づき「ソムリエが嘘をつかずに語れる行」として 1 行を計上し、単一ワインへは帰属させない |

#### 🔴 行 2 —— `obp-beverage-2026-08:899aeeeb90`（**2014** / $2,320）

| | 結果 |
|---|---|
| 🔴 **単一のワインに確定できるか** | 🔴 **できない。**候補は **`Château Cheval Blanc 2014`** と **`Le Petit Cheval 2014`（赤）** の 2 つ |
| 🔴 **`Le Petit Cheval — le blanc 2014` は候補から外れる** | 🔴 **外れる。**✅ **蔵は同ワインを「**un Bordeaux blanc**」と書く（AOC Bordeaux）**／🏛 **AOC Saint-Emilion grand cru は「réservée aux vins tranquilles **rouges**」で白を許さない**／🔍 **OBP の section も `RED`**<br>🔴 **すなわち「2014 年は Petit Cheval が赤と白の 2 本ある」という事実は、この行の曖昧さを**増やさない**。ここは明示的に潰しておく価値がある** |
| 🔴 **物理ラベルでの識別点** | 🔴 **行 1 と同じ 3 点（最上段の名前／メダイヨン／格付け行）。**🔴 **加えて 2014 はアルコール表示が違う —— grand vin `13,5°` / Petit Cheval `13°`** |
| ✅ **候補 A：Château Cheval Blanc 2014** | ✅ 🔴 **Merlot 55 / CF 45（**Cabernet Sauvignon ゼロ**）／ 新樽 100%・16 か月 ／ 78 747 本 ／ 瓶詰 2016-07-06 ／ 13,40°(分析) ／ TA 3,39 ／ pH 3,59 ／ 収穫の 66%** |
| ✅ **候補 B：Le Petit Cheval 2014** | ✅ **Merlot 59 / CF 41 ／ 新樽 50% ＋ 1 回使用 50% ／ 27 226 本 ／ 瓶詰 2016-07-05 ／ 13,05°(分析) ／ TA 3,36 ／ pH 3,63 ／ 収穫の 23%** |
| 🔴 **数量の含意** | 🔴 **2014 は Petit Cheval が収穫の 23%（2018 は 10%）。本数でも 27 226 本 > 21 274 本。**🔴 **すなわち 2014 のほうが、Petit Cheval である事前確率は高い。**⚠️ **これは確率であって証拠ではない。本書はこれで決めない** |
| 🏛 **格付け** | 🏛 🔴 **2014 年収穫も 2012 年 arrêté の適用期間内。候補 A なら `1ᵉʳ Grand Cru Classé "A"` は適法かつ実際に印字されている（2014 年ボトルショットで実読）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |
| 🔒 **本書の処置** | 🔴 **物理ラベル案件（行 2）。単一ワインへは帰属させない** |

---

## Staff Notes

⚠️ ① 🔴 **`Saint-Émilion Grand Cru` は AOC の名前である。格付けではない。**
🔴 **客が「グラン・クリュなんですね」と言ったら、「サンテミリオン・グランクリュというのは原産地呼称の名前で、
サンテミリオンには『サンテミリオン』と『サンテミリオン・グランクリュ』という別々の 2 つの呼称があります」と返す。**
🔴 **格付けはラベルの別の行に `1ᵉʳ Grand Cru Classé "A"` として刷られている。呼称と格付けは違う。**

⚠️ ② 🔴 **このメニューの行は、シュヴァル・ブランのグラン・ヴァンとは限らない。**
🔴 **`Le Petit Cheval`（セカンド）のラベルにも `St Émilion Grand Cru` と `Mis en bouteille au Château Cheval Blanc` が刷られる。
メニューの印字（生産者 `Cheval Blanc` ＋ ワイン `Saint-Émilion Grand Cru` ＋ 年号）は、両方に等しく当てはまる。**
🔴 **抜栓前に現物を見て確認する。見分け方は 3 つ：①最上段が `Château Cheval Blanc` か `LE PETIT CHEVAL` か
②金のメダイヨン 2 個があるか（グラン・ヴァンにはある。ヴァン・スゴンには無い）
③`1ᵉʳ GRAND CRU CLASSÉ "A"` の行があるか。**
🔴 **2018 年はアルコール表示が両方 `14,5°` なので、そこでは見分けられない。**

⚠️ ③ 🔴 **「2014 年はプティ・シュヴァルの白かもしれない」とは考えなくてよい。**
🔴 **プティ・シュヴァル・ブラン（白）の初ヴィンテージは確かに 2014 年だが、蔵はそれを「ボルドー・ブラン」と呼んでいる。
サンテミリオン・グランクリュは法令上**赤専用**なので、白がこの呼称を名乗ることはない。メニューの区分も RED である。**

⚠️ ④ 🔴 **「2021 年に格付けを抜けたから、このボトルには A が付かない」は間違い。**
🔴 **格付けの効力はアレテ（省令）の適用開始収穫年で決まる。2012 年 10 月 29 日のアレテは「récolte 2012 から」適用され、
2022 年 12 月 15 日のアレテが「récolte 2022 から」置き換えた。**
🔴 **2014 年と 2018 年の収穫はどちらも 2012 年アレテの期間内である。実際、両年のラベルに `1ᵉʳ GRAND CRU CLASSÉ "A"` が刷られている。**
🔴 **正確な言い方：「2021 年 7 月に蔵は格付けから降りることを決め、2022 年収穫分から一覧に載らなくなりました。
このボトルはそれより前の年なので、A の表示が付いています」。**

⚠️ ⑤ 🔴 **「オーガニックのワインです」と言わない。**
🔴 **蔵が掲げるのは `agroécologie`（アグロエコロジー）であって有機認証ではない。有機やビオディナミを 1 度も名乗っていない。**
🏛 🔴 **公的な裏づけ：この蔵はアジャンス・ビオに登録されているが、① 登録の開始は 2024 年 3 月 12 日 ② 対象は野菜・果樹・花・香草であって
**葡萄と葡萄酒は 1 つも含まれていない**。2014 年・2018 年とは何の関係もない。**
🔴 **言ってよい：「不耕起で、畝間に緑肥を播き、畑の中に 3000 本の樹を植えています。畜産や野菜作りも同じ敷地でやっています。
ただしワインに有機の認証はありません」。**
🔴 **⚠️ 「無農薬」とも言わない。蔵自身が 2014・2018 とも『ベト病の強い圧力』と書いている。**

⚠️ ⑥ 🔴 **「カベルネ・フランが主体の畑です」は、この 2 本については正確でない。**
🔴 **蔵の総論頁（`/le-vignoble/`、日付なし）は「CF 55% / メルロー 40% / CS 5%」と書く。
しかし当該年の畑の実測は 2014 年が **メルロー 48% / CF 50%**、2018 年が **メルロー 48% / CF 47%** である。**
🔴 **さらにアッサンブラージュは 2014 年が **メルロー 55% / CF 45%**、2018 年が **メルロー 54% / CF 40% / CS 6%** ——
どちらもメルロー主体である。**
🔴 **言ってよい：「シュヴァル・ブランはカベルネ・フランの比率が右岸としては異例に高い蔵です。ただしこの年のブレンドは
メルローが 5 割強で、カベルネ・フランが 4 割です」。**

⚠️ ⑦ 🔴 **2014 年について「自家培養の野生酵母です」と言わない。**
🔴 **蔵の 2018 年のフィッシュには `levures indigènes (sélectionnées sur le domaine)` と明記があるが、
**2014 年のフィッシュには酵母の記述がまったく無い**。同じ蔵の同じ書式で、片方だけ落ちている。**
🔴 **（総論頁 `/la-vinification/` には「levain préparé par nos soins avec des levures indigènes」とあるが、
これは無日付の総論であって 2014 年についての言明ではない。）**

⚠️ ⑧ 🔴 **新樽比率を聞かれたら年とワインを確認してから答える。**
🔴 **グラン・ヴァンは 2014・2018 とも **新樽 100%・16 か月**。プティ・シュヴァルは **新樽 50% ＋ 1 回使用樽 50%・16 か月**
（樽屋は同じ）。ここは 2 本を最も明確に分ける造りの差である。**

⚠️ ⑨ 🔴 **アルコール度数は「ラベルの値」と「分析値」が違う。蔵が両方を公表している。**
🔴 **2018 グラン・ヴァン：分析 14,56° / ラベル 14,5°。2014 グラン・ヴァン：分析 13,40° / ラベル 13,5°。**
🔴 **客がラベルを見て「13.5 度ですね」と言ったら、それは正しい。矛盾ではなく、EU の表示許容差の範囲内で丸められている。**

⚠️ ⑩ 🔴 **畑の広さと区画数は、蔵の資料でも一つに決まっていない。数字を断言しない。**
🔴 **面積は 39 / 39,5 / 42 ha の 3 通り、区画数は 51 / 52 / 55 / 56 / 59 の 5 通りが、すべて蔵の公式資料に載っている。**
🔴 **言ってよい：「およそ 39 ヘクタール、50 数区画です。区画ごとにタンクを分けて醸します」。**
🔴 **タンクの数は 67 基（コンクリート、14 種類の容量、12〜113 hL）。これは `/le-chai/` の 1 か所にしか書かれておらず、ぶれていない。**

⚠️ ⑪ 🔴 **姉妹ワインを取り違えない。**
🔴 **`Château Quinault L'Enclos`（2008 年取得・リブルヌ市内 19 ha）は、AOC が **`Saint-Emilion`（無印）** であって
`Saint-Emilion grand cru` ではない。同じ蔵の持ち物だが呼称が違う。**
🔴 **`Cheval des Andes` はアルゼンチン・メンドーサ。フランスのワインではない。**
🔴 **そして 🔴 **`Cheval Blanc` というホテル・レストランのブランドが LVMH にあるが、これはこの蔵とは別事業である。**

⚠️ ⑫ **蔵の歴史で 1 つだけ押さえておくと効く事実。**
✅ **1832 年以降、シュヴァル・ブランの畑は **シャトー・フィジャックから買い増して**構成された。
1852 年まで、このワインは「vin de Figeac」として売られていた。**
✅ **所有者の交代は 190 年で 1 度だけ（1998 年、ベルナール・アルノーとアルベール・フレール男爵）。**
✅ **ラベルの 2 つの金メダイヨンは 1862 年ロンドン万博の銅メダルと 1878 年パリ万博の金メダルの図像である。**

---

## Akio's Insight

<!-- Akio 専用。他者は書かない・書き換えない -->

---

## Canonical Conflict

### 🔴 ① 本件は gap である。conflict ではない。そして matcher の挙動は正しい。

🔍 🔴 **canonical（`migration/out/export/db_wine_canonical.json`、928 レコード）を機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Cheval Blanc` / `Château Cheval Blanc`（case-insensitive, strip）** | 🔴 **0 件** |
| 🔴 **`producer` フィールドへの部分一致 `cheval`** | 🔴 **0 件** |
| 🔴 **レコード全文（JSON 全体）への部分一致 `cheval blanc`** | ⚠️ 🔴 **10 件。**🔴 **ただし 10 件すべてが `producer = 'Bordeaux'` の**ヴィンテージ・ガイド参照レコード**である（`bordeaux-vintage-1970-guide` `-1971-` `-1972-` `-1976-` `-1977-` `-1980-` `-1982-` `-1983-` `-1985-` `-1991-`）。ボトルではない。**🔴 **Batch 12 が測定した「canonical 約 130 件はボトルでない」の一部であり、Figeac が観測したのと同一現象である** |
| 🔴 **レコード全文への部分一致 `cheval`** | ⚠️ 🔴 **31 件。**🔴 **上記 10 件に加え、`Chevalier-Montrachet`（Armand Heitz）／`Meursault 'Les Chevalieres'`（Rémi Jobard）／Champagne の散文中の語 など、**すべて偽陽性**。`Cheval Blanc` を指すレコードは 1 件も無い** |
| 🔴 **レコード全文への部分一致 `petit cheval`** | 🔴 **0 件** |
| **参考：`producer` の distinct（非空）** | 🔴 **383**（→ ⑤） |

🔴 **したがって `Cheval Blanc` は canonical にまったく存在しない。2 行とも gap である。**
🔒 **gap は conflict ではない（`CDX-23`）。canonical にも `REGISTER.md` にも intake にも触れていない。**

🔴 **かつ matcher はこれを正しく処理している。**
🔍 **evidence は 2 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Cheval Blanc'`」であり、
`proposed_canonical_producer = null`・`confidence 0.0`・4 状態すべて `unresolved`。**
🔴 **`unresolved` ＋ `0.0` には複数の原因があり `evidence` 文字列を読まなければ判別できない（Batch 15 の確立）。
本件の原因は明確に「**canonical に候補が 1 件も存在しないため、提案すべきものが無かった**」である。**
🔴 **Batch 12 型の過剰提案でも、Batch 14 Promontory / Batch 16 Geoffroy 型の過少提案でもない。本 2 行は matcher の正常系である。**
🔒 **matcher に対して本書が求める修正は無い。**

### 🔴 ② `_parts` —— `Saint-Émilion Grand Cru` を `appellation` ＋ `rank` に割ったのは意味論的に誤りである

🔍 🔴 **2 行の `_parts` は `appellation: "saint emilion"` ＋ `rank: "Grand Cru"` ＋ `printed_rest: "Saint-Émilion Grand Cru"`。**

🏛 🔴 **しかし INAO の cahier des charges を実取得した結果、`Saint-Emilion` と `Saint-Emilion grand cru` は
**別々の 2 つの AOC** である（初認定が 1936 年と 1954 年、homologation の décret が 2011-1814 と 2011-1779、
基準収量が 53 と 46 hL/ha、補完表示の規定の有無も違う）。**
🔴 **したがって `Saint-Émilion Grand Cru` は「Saint-Émilion という appellation の Grand Cru という rank」ではない。
**2 語で 1 つの appellation 名**である。**
🔴 **この分割のまま canonical に昇格させると、Cheval Blanc（AOC Saint-Émilion grand cru）と
同じ蔵の Quinault L'Enclos（AOC Saint-Émilion）が `appellation` フィールド上で同一になり、
両者を分ける唯一の手がかりが `rank` という別フィールドに移る。**
🔴 **さらに `rank: "Grand Cru"` はブルゴーニュの Grand Cru（畑の階級）と同じ文字列であり、
canonical 上でボルドーとブルゴーニュの意味の異なる 2 概念が同一値に潰れる。**
🔒 **スキーマ／正規化の設計判断であり本書では決めない。** → Open Questions 4

### 🔴 ③ `normalized_cuvee` が 2 行とも `Saint-Émilion` —— **AOC 名がキュヴェキーに入っている**

🔍 🔴 **2 行の `normalized_cuvee` は `Saint-Émilion` である。**
🔴 **すなわち「呼称の名前」がそのまま「キュヴェの名前」として正規化されている。**
🔴 **これは `CDX-20`（産地を正当に含む製品名の過剰分割）とは逆向きの現象である —— 分割しすぎたのではなく、
**キュヴェ名が存在しない行に、呼称名をキュヴェ名として詰めた**。**
🔴 **帰結：この蔵を昇格させると、`Château Cheval Blanc` の下に `Saint-Émilion` というキュヴェが 1 つでき、
`Le Petit Cheval` は（OBP に行が無いため）現れない。実際には同じ AOC で 2 本が存在するのに、キーが 1 つしか立たない。**
🔒 **昇格ルールの判断であり本書では決めない。**

### 🔴 ④ `CDX-30` の新しい発現形 —— **不可視層ではなく、可視面どうしの矛盾**

🔴 **Batch 16（Darioush）は「PDF のテキスト層に別ワインのデータが隠れている」という形だった。
本件はそれとは違う形の同じ問題である。**
🔴 **この蔵は PDF を 1 件も使わず、すべて HTML で配信している。したがって不可視層は構造的に存在しない。
にもかかわらず、面積（39 / 39,5 / 42 ha）・区画数（51 / 52 / 55 / 56 / 59）・畑のセパージュ
（CF 55% と Merlot 48% > CF 47%）が、**すべて可視面どうしで**食い違う。**
🔴 **原因は「日付の欠落」である。総論頁（`/le-vignoble/` `/la-vinification/` `/vin/…/` 冒頭）はいずれも
どの年の数字かを書かない。一方 per-vintage フィッシュには年がある。読者は両者を突き合わせられない。**
→ 🔴 **取り込みへの含意：**
🔴 **① 生産者資料には「値」だけでなく「その値がどの年のものか」を要求しなければならない。
② 無日付の総論と有日付のフィッシュが衝突したとき、当該ヴィンテージについてはフィッシュを採るべきである。
③ canonical には現在、値の**基準年**を格納するフィールドが無い。**
🔒 **本書はこれを 1 度記録するにとどめ、実装調査には入らない。**

### ⚠️ ⑤ **matcher の生産者母数と canonical export の実測値が 1 件ずれる（再現）**

🔍 **matcher の evidence は「`canonical 384 生産者`」と書く。**
🔍 🔴 **`db_wine_canonical.json`（928 レコード）の `producer` フィールドを実測すると、空白を除いた distinct は **383** である。**
→ ⚠️ **Batch 12 以降 5 バッチ連続で同じ 1 件のずれが観測されている。本書も 384 を引用しない。**
🔒 **記述にとどめる。**

### ⚠️ ⑥ 🔴 **法令の一次資料の側にも複製ミスがある（`SIQO` の取り違え）**

🏛 🔴 **INAO が配信する AOP「Saint-Emilion」の cahier des charges（2023 年 2 月 7 日 comité national 採択の変更案、
`extranet.inao.gouv.fr/fichier/CDCSaint-Emilion-PNO2023.pdf`、15 頁）の第 VI 章「Conduite du vignoble」冒頭は、
**「Les produits bénéficiant du SIQO « Saint-Emilion `grand cru` » sont issus soit : …」**と書かれている。**
🔴 **これは AOP「Saint-Emilion」の cdc であって、grand cru の cdc ではない。文書内での参照先が誤っている。**
🔴 **検証手順：`pypdf` と `pdftotext -layout` の 2 系統でテキスト抽出して同一結果を得たうえ、
**3 頁目を 110 dpi で PNG にレンダリングして可視面を目視確認した**（`_sources/.../cdc-se-p3-03.png`）。抽出アーティファクトではない。**
→ 🔴 **含意：`CDX-30` は「生産者の資料が単一の答えを持たない」だったが、**規制当局の一次資料も同様の複製ミスを持つ**。
`🏛` を貼ったからといって、内容の整合性が保証されるわけではない。条文も可視面まで確認する。**
🔒 **本書はこれを記録するにとどめる。THÉSEUS 側に修正すべきものは無い。**

### ⚠️ ⑦ **登記フラグと生産者の宣言が食い違う（`société à mission`）**

✅ **蔵は「Le 5 mars 2025, Château Cheval Blanc devient société à mission」と明記し、
Raison d'Être と 3 つの目的、第三者機関（OTI）の意見書の存在まで公表している。**
🏛 ⚠️ 🔴 **`recherche-entreprises.api.gouv.fr`（2026-08-07 時点、`date_mise_a_jour 2026-08-07T10:18`）の
`complements.est_societe_mission` は **`false`** である。**
⚠️ **どちらが誤りかを本書は決めない。登記の反映遅れ、フラグの取得元の違い、宣言の未登記のいずれもありうる。**
→ **`société à mission` を canonical の属性として使わない。** → Open Questions 5

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

| 検証項目 | 結果 |
|---|---|
| 🔴 **(a) 公的登録簿に実在の運営者名** | 🏛 🔴 **合格。**Mentions Légales の `Château Cheval Blanc SAS` / `SIREN 781985759` / `TVA FR67781985759` が、`recherche-entreprises.api.gouv.fr` の `SIREN 781985759` / `SIRET 78198575900013` / `NAF 01.21Z`（culture de la vigne）/ `nature juridique 5710`（SAS）/ `état A` と完全一致する<br>🔴 **役員も一致：登記の `Président de SAS = Pierre LURTON` は蔵の `/lequipe/` の記述と、登記の `Directeur Général = Pierre-Olivier CLOUET` は Mentions Légales の `Responsable de publication` および `/societe-a-mission/` の肩書きと一致する**<br>🏛 🔴 **第三の経路：Agence Bio の登録も `siret 78198575900013` / `gerant Pierre Olivier CLOUET` を返す。3 つの独立した公的経路が同一の事業体を指す** |
| **(b) 非関連の免責表示が無い** | ✅ **合格。**「ファンサイト」「非公式」の類は 0 件。`Réalisation: Milk Digital / Studio Pomelo`、`Hébergement: OVH Cloud`（2 rue Kellermann, 59053 Roubaix）と制作・ホスティングを明示<br>✅ **アフィリエイト表示・比較サイトへの誘導は 0 件。EC は存在しない（`Où trouver nos vins` は流通への案内のみ）** |
| 🔴 **(c) メール・ドメインの整合** | ⚠️ 🔴 **注意すべき点あり。**Mentions Légales の連絡先は `contact@**chateau-chevalblanc.com**` であり、サイトのドメイン `chateau-**cheval-blanc**.com` とハイフンの位置が違う<br>🏛 🔴 **RDAP で `chateau-chevalblanc.com` を probe：登録 `2000-02-14` / 満了 `2027-02-14`。実際に `https://www.chateau-chevalblanc.com/` を叩くと `https://www.chateau-cheval-blanc.com/` へ 301 リダイレクトする。**🔴 **すなわち蔵が両方を保有している。なりすましではない**<br>🔴 **Agence Bio の登録メールも `contact@chateau-chevalblanc.com` であり、公的登録簿の側が同じ表記を持つ** |
| **(d) 商業・法務フッターの整合** | ⚠️ 🔴 **1 点だけ不備がある。**`/mentions-legales/` と `/politique-de-confidentialite/` は実体を持つが、**`/conditions-dutilisation/` は見出しだけで本文が空である**（取得して確認）。年齢確認ゲートは「**Vous reconnaissez avoir pris connaissance des conditions d'utilisation du site**」と述べるが、その頁に読むべき内容が無い<br>⚠️ **真正性を疑わせる種類の欠落ではない（偽サイトはむしろ長い定型文を置く）が、記録する** |
| 🏛 **(e) ドメイン登録** | 🏛 **合格。**Verisign RDAP：`CHATEAU-CHEVAL-BLANC.COM` / 登録 `1997-05-28` / 満了 `2027-05-27` / 最終更新 `2026-03-26` / NS `A–D.NS.DOMAINOO.FR`<br>🔴 **29 年の継続登録** |
| 🔴 **(f) 近接ドメインの罠** | 🏛 🔴 **重要な罠が 1 件実在する。**`chevalblanc.com`（RDAP 登録 `2003-06-14`、NS に Akamai を含む）は **LVMH のホテル／レストラン・ブランド「Cheval Blanc」**（Courchevel・Maldives ほか）である。実取得して確認：`<title>Cheval Blanc - Hôtels, Restaurants Étoilés, Spas`、本文に `lvmh` 266 回・`Courchevel` 35 回・`Maldives` 11 回<br>🔴 **同一資本圏にあるため「関係ない他人のサイト」ではない。だからこそ、蔵の一次資料として引用してはならない。本書は 1 行も引用していない**<br>⚠️ **`cheval-blanc.com`（RDAP 登録 `2002-06-13`、NS は蔵と同じ `*.NS.DOMAINOO.FR`）は 25 秒でタイムアウト。実体を確認できていないため一切引用していない**<br>🏛 **`chateaucheval-blanc.com` は RDAP `404`（.com に未登録）** |
| **(g) 年齢ゲート／bot 検出** | ⚠️ **年齢ゲートは存在するが、`curl` に対しては本文を返す（JS ゲート）。CAPTCHA・チャレンジには一度も遭遇していない**<br>⚠️ **`recaptcha` は問い合わせフォーム専用に読み込まれるのみ。本調査はフォームに一切触れていない** |
| 🔴 **(h) `robots.txt`（`D-2026-08-06-12` に基づく必須確認）** | 🔴 **合格。全文：**<br>`# START YOAST BLOCK` / `User-agent: *` / `Disallow: `（空＝全パス許可） / `Sitemap: https://www.chateau-cheval-blanc.com/sitemap_index.xml` / `# END YOAST BLOCK`<br>🔴 **`Disallow` は空。ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件。**<br>🔴 **Batch 16 Chiquet（`Disallow: /`）、Batch 15 Ultramarine（ClaudeBot 拒否）、Batch 14 Turley（robots.txt 内の購入指示）のいずれの再発も無い。本書は `robots.txt` を指示ではなくデータとして扱っている**<br>🏛 **INAO の `robots.txt` も確認（`Disallow` は `/core/` `/admin/` `/search/` 等の管理系のみ。取得した `/produit/…` と `extranet.inao.gouv.fr/fichier/…` は許可範囲内）。Agence Bio の `robots.txt` は `Disallow:` 空（全許可）** |

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイトは 1 件：`chevalblanc.com`（LVMH ホテル）。**
🔴 **`IMPORTER_*` として保存した資料は 0 件。輸入元・小売・オークション・評論家サイトを 1 件も開いていない。**
🔴 **蔵の SNS（`D-2026-08-06-13`）は 1 件も開いていない。**

### ✅ 一次資料（**`www.chateau-cheval-blanc.com` 本体および同ドメイン配信の公式画像・AJAX 応答**）

🔴 **取得した生産者著作テキストの総量：22 頁 ＋ AJAX 応答 6 件で **109,806 字**（FR）。加えて EN 版 3 頁を対照用に取得。**

| 資料 | 取得した情報 |
|---|---|
| **`robots.txt` → `sitemap_index.xml` → `page-sitemap.xml` / `vin-sitemap.xml`** | **頁 22 URL ＋ ワイン 3 URL の全列挙。🔴 サイト構造の機械的確定。ワインが 3 本しかないこと（Château Cheval Blanc / Le Petit Cheval / Le Petit Cheval — le blanc）が確定する** |
| 🔴 ✅ **`/vin/chateau-cheval-blanc/`** | 🔴 **39,5 ha / 55 parcelles ／ 区画別醸造の説明 ／ 🔴 **インライン SVG に 76 区画分の `data-*` 属性**（区画名・植栽年・実面積・地籍面積・品種）／ 土壌図の凡例（PEYROSOL / BRUNISOL / PLANOSOL / REDOXISOL / ARENOSOL / LUVISOL / COLLUVIOSOL）／ ミレジム一覧 1919–2022 と各年の `post_id`** |
| 🔴 ✅ **`/vin/le-petit-cheval/`** | 🔴 **「Né avec le millésime 1988」／「Aucune parcelle n'est dédiée à sa production」／「produit à partir d'un quart, tout au plus, de la récolte」／ ミレジム一覧（1988–2021。⚠️ **2015 年が欠落**）／ 各年のボトル画像 URL** |
| 🔴 ✅ **`/vin/le-petit-cheval-le-blanc/`** | 🔴 **2006 年の La Tour du Pin 取得（cru classé 約 8 ha）／ ミレジム一覧 2014–2023（⚠️ **2017 年が欠落**）** |
| 🔴 ✅ **AJAX `action=load_millesime_by_ajax&id=772`** | 🔴 **Château Cheval Blanc **2018** のフィッシュ全文。**Merlot 54 / CF 40 / CS 6 ／ 新樽 100%・16 か月 ／ 127 701 本 ／ 瓶詰 2020-07-08 ／ 14,56°(ラベル 14,5°) ／ TA 2,76 ／ pH 3,77 ／ 収量 44,8 hL/ha ／ 39 ha・52 parcelles ／ 配分 CB 74% / Vrac 16% / PC 10% ／ 公式ノート** |
| 🔴 ✅ **同 `id=697`** | 🔴 **Château Cheval Blanc **2014**。**Merlot 55 / CF 45 ／ 新樽 100%・16 か月 ／ 78 747 本 ／ 瓶詰 2016-07-06 ／ 13,40°(ラベル 13,5°) ／ TA 3,39 ／ pH 3,59 ／ 収量 33,9 hL/ha ／ 39 ha・51 parcelles ／ 配分 CB 66% / PC 23% / Vrac 11%** |
| 🔴 ✅ **同 `id=1774` / `id=1757`** | 🔴 **Le Petit Cheval **2018** / **2014**。Merlot 70/30 と 59/41 ／ 新樽 50%＋1 回使用 50% ／ 21 274 本 と 27 226 本 ／ 瓶詰 2020-07-06 と 2016-07-05 ／ 14,36°(ラベル 14,5°) と 13,05°(ラベル 13°)** |
| ✅ **同 `id=3417` / `id=3411`** | **Le Petit Cheval — le blanc 2014 / 2018。🔴 **2014 =「le premier d'un `Bordeaux blanc`」・SB 100%・4558 本 ＋ マグナム 254 本**／2018 = SB 74% + Sém 26%（⚠️ **同頁の導入文は 80/20**）・6,6 ha・13 parcelles・24 122 本 ＋ マグナム 634 本** |
| 🔴 ✅ **公式ボトル画像 4 点**<br>`/uploads/2023/11/2014.png`・`2018.png`（各 142×550 / 141×550）<br>`/uploads/2023/12/bouteille-Le-Petit-Cheval-2014.png`・`-2018.png`（各 205×800 / 206×800） | 🔴 **フロントラベル実読（10 倍拡大 → 可視面を目視）。**<br>🔴 **grand vin：`Château Cheval Blanc` / 年 / **金メダイヨン 2 個** / `St Émilion Grand Cru` / **`1ᵉʳ GRAND CRU CLASSÉ "A"`** / `Mis en bouteille au Château`**<br>🔴 **second vin：`LE PETIT CHEVAL` / 年 / **メダイヨン無** / `St Émilion Grand Cru` / **格付け行無** / `Mis en bouteille au Château Cheval Blanc`** |
| 🔴 ✅ **`/histoire/`** | 🔴 **1832 / 1852 / 1862 / 1878 / 1886 / 1888 / 1954 / 1998 / 2006 / 2011 / 2014 / 2021 の各年。**🔴 **`Figeac` からの区画買い増しと「vin de Figeac」からの改称。**🔴 **2021 年 7 月の格付け離脱の逐語** |
| 🔴 ✅ **`/le-vignoble/`** | 🔴 **42 ha / 56 parcelles / 244 989 pieds ／ CF 55% + Merlot 40% + CS 5% ／ 1911 年に既に CF が約 50%** |
| 🔴 ✅ **`/la-vinification/`** | 🔴 **区画別醸造・重力充填・自家培養野生酵母・1 日 3 回の手作業ルモンタージュ・プレスワインは grand vin にも second vin にも不使用・MLF はタンク 20 ℃ ・樽熟 16〜18 か月／300〜450 樽／180・200・350 年のフレンチオーク・アッサンブラージュは 15〜35 区画** |
| 🔴 ✅ **`/le-chai/`** | 🔴 **Christian de Portzamparc / 2011 年 6 月落成 / **67 cuves**・6 列・14 種類の容量・12〜113 hL / 1 タンク＝1 区画・プレート 2 枚 / HQE 認証（chai としては初）/ 2013-11-20 Chicago Athenaeum 賞** |
| ✅ **`/la-viticulture/`** | **区画別の専任剪定者、東側のみの除葉（畝は南北向き）、7 月と véraison 後の 2 回のグリーンハーベスト、冬の「couchées-roulées」、30 cm 幅の chaussage-déchaussage** |
| 🔴 ✅ **`/lagroecologie/`** | 🔴 **3 本柱（不耕起・アグロフォレストリー 3000 本・ポリカルチャー）／被覆作物 4 種の内訳／2021 年 Manifeste** |
| ✅ **`/societe-a-mission/`** | ✅ **2025-03-05 の移行、Pierre-Olivier Clouet の肩書き `directeur du Château Cheval Blanc`、Raison d'Être 逐語、3 つの statutory objectives、OTI 意見書の存在** |
| ✅ **`/lequipe/`** | ✅ **「une cinquantaine de collaborateurs」／Pierre Lurton が 1991 年から directeur** |
| ✅ **`/mentions-legales/`** | ✅ **法人名・SIREN・TVA・住所・電話・責任者・制作・ホスティング・2026 年の男女平等指数 85/100** |
| ✅ **`/chateau-quinault-lenclos/` `/cheval-des-andes/`** | 🔴 **姉妹ワインの同定。**🔴 **Quinault L'Enclos は 19 ha・リブルヌ・**AOC Saint-Emilion（無印）**。Cheval des Andes はメンドーサ・1999 年〜** |
| ✅ **EN 版 `/en/vin/chateau-cheval-blanc/` `/en/the-vineyard/` `/en/history/`** | ✅ **対照用。**🔴 **数値・事実は FR と一致する（39.5 ha / 55 plots、42 hectares / 56 plots、55% CF・40% Merlot・5% CS、2021 年 7 月の離脱）。**🔴 **翻訳による乖離は検出されなかった。すなわち FR と EN の食い違いは本件では発生していない（Batch 14 Chappellet 型の再発なし）** |
| ✅ **`/conditions-dutilisation/`** | ⚠️ 🔴 **本文が空である（見出しとフッターのみ）。年齢ゲートが参照を求める文書に内容が無い** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🏛 🔴 **Légifrance『Arrêté du 29 octobre 2012』**<br>`JORFTEXT000026585161` | 🔴 **表題「portant homologation du classement des crus de l'appellation d'origine contrôlée « Saint-Emilion grand cru »」／「`Le présent arrêté s'applique à compter de la récolte 2012.`」／premiers grands crus classés に **`Château Cheval Blanc (distinction A)`**／distinction A は Angélus・Ausone・Cheval Blanc・Pavie の 4 軒**<br>⚠️ **Figeac 同様、Légifrance は `curl` に HTTP `403` を返す。WebFetch のリーダー経由で読んだ** |
| 🏛 🔴 **Légifrance『Arrêté du 15 décembre 2022』**<br>`JORFTEXT000046772378` | 🔴 **第 2 条「`Le présent arrêté s'applique à compter de la récolte 2022.`」／第 3 条で 2012 年 arrêté を廃止／premiers grands crus classés 14 軒（Beau-Séjour Bécot / Beauséjour Héritiers Duffau Lagarrosse / Belair-Monange / Canon / Canon la Gaffelière / **Figeac (distinction A)** / Larcis Ducasse / **Pavie (distinction A)** / Pavie Macquin / Troplong Mondot / Trottevieille / Valandraud / Clos Fourtet / La Mondotte）**<br>🔴 **`Château Cheval Blanc` は文書中のどのリストにも現れない** |
| 🏛 🔴 **INAO 製品エントリ 2 件**<br>`inao.gouv.fr/produit/saint-emilion-17447`<br>`inao.gouv.fr/produit/saint-emilion-grand-cru-17448` | 🔴 **2 つの独立した AOC として登録されていることの直接の証拠。両方とも `Vin tranquille`** |
| 🏛 🔴 **AOC「Saint-Emilion grand cru」cahier des charges**<br>`extranet.inao.gouv.fr/fichier/CDCSaint-Emilion-Grand-cru-PNO2023.pdf`（16 頁） | 🔴 **「initialement reconnue par le `décret du 7 octobre 1954`」／homologué par `décret n° 2011-1779 du 5 décembre 2011`、`décret n°2015-659 du 10 juin 2015`、`arrêté du 22 novembre 2017`／**「Le nom de l'appellation peut être complété par les mentions « grand cru classé » ou « premier grand cru classé »」**／「réservée aux vins tranquilles **rouges**」／基準収量 **46 hL/ha**・上限 55 hL/ha／主要品種 cabernet franc N, cabernet-sauvignon N, carmenère N, cot N (ou malbec), merlot N ＋ 補助 petit verdot N（10% 上限）／9 コミューン＋リブルヌの一部** |
| 🏛 🔴 **AOC「Saint-Emilion」cahier des charges**<br>`extranet.inao.gouv.fr/fichier/CDCSaint-Emilion-PNO2023.pdf`（15 頁） | 🔴 **「initialement reconnue par le `décret du 14 novembre 1936`」／homologué par `décret n° 2011-1814 du 7 décembre 2011`／**「Dénominations géographiques et mentions complémentaires : Pas de disposition particulière.」**／基準収量 **53 hL/ha**・上限 65 hL/ha／地理的範囲は grand cru と同一**<br>⚠️ 🔴 **第 VI 章に複製ミス（「SIQO « Saint-Emilion **grand cru** »」）。2 系統のテキスト抽出＋3 頁目の PNG レンダリングで確認（→ Canonical Conflict ⑥）** |
| 🏛 🔴 **`recherche-entreprises.api.gouv.fr/search?q=781985759`** | 🔴 **`SIREN 781985759` / `nom_complet CHATEAU CHEVAL BLANC` / `nature_juridique 5710`（SAS） / `activite_principale 01.21Z` / `état A` / 本店 `SIRET 78198575900013`・`CHEVAL BLANC CHATEAU DU CHEVAL BLANC 33330 SAINT-EMILION`・`date_debut_activite 2008-01-01` / **établissement 1 つのみ** / `tranche_effectif_salarie 21`（2023） / 役員 `LURTON Pierre`(Président de SAS)・`CLOUET Pierre-Olivier`(DG)・`DELOITTE & ASSOCIES`(CAC)**<br>🔴 **`complements.est_bio: true`（Agence Bio と整合）／⚠️ `est_societe_mission: false`（蔵の 2025-03-05 宣言と食い違う）／`egapro_renseignee: true`（男女平等指数 85/100 と整合）**<br>⚠️ **`date_creation` は `1900-01-01`（INSEE のプレースホルダ）。設立年としては使えない**<br>🔴 **株主構成は返らない。LVMH / Arnault / Frère の持分はこの経路では確認できない** |
| 🏛 🔴 **Agence Bio OpenData**<br>`opendata.agencebio.org/api/gouv/operateurs/?siret=78198575900013` | 🔴 **登録あり。`numeroBio 60268` / `Ecocert France`(`FR-BIO-01`) / `ENGAGEE` / **`datePremierEngagement 2024-03-12`** / `mixite: Oui`**<br>🔴 **`productions` 20 件はすべて野菜・果樹・花・香草・休耕地。**`Raisin de cuve` と `Vins de raisin` は 0 件**<br>🔴 **陽性対照 3 件（Pontet-Canet 2005-11-02 / Palmer 2011-09-08 / Guiraud 2006-03-06）はいずれも `Raisin de cuve` ＋ `Vins de raisin` を返す。不在は取得失敗ではない**<br>⚠️ **`?nom=cheval blanc` は 6 件を返す（うち 5 件は無関係の別事業体）。本書は SIRET 完全一致でのみ同定した** |
| 🏛 **Verisign RDAP** | **`CHATEAU-CHEVAL-BLANC.COM`（1997-05-28 登録）／`CHATEAU-CHEVALBLANC.COM`（2000-02-14）／`CHEVAL-BLANC.COM`（2002-06-13）／`CHEVALBLANC.COM`（2003-06-14、LVMH ホテル）／`CHATEAUCHEVAL-BLANC.COM` は `404`** |

### 取得できなかったもの / 読めなかったもの（**到達できなかったことは不在の証拠ではない**）

- ⚠️ 🔴 **2014・2018 の実ボトル（表ラベル・裏ラベル）。**読めたのは蔵が自社ドメインで配信する
  ボトルショット 4 点（最大 206×800 px）のみ。**裏ラベル・アルコール表示の実物・ロット番号・輸入者表示は 1 つも未確認。**
  → 🔴 **OBP 2 行の同定がこれで止まっている。** → Open Questions 1
- ⚠️ 🔴 **`cheval-blanc.com` の実体。**RDAP では登録済み（蔵と同じ NS）だが HTTP がタイムアウトした。**引用していない。**
- 🏛 ⚠️ **株主構成（LVMH / Arnault / Frère の持分）。**`recherche-entreprises` は役員のみを返す。
  INPI の RNE 詳細・BODACC・定款は本調査では取得していない。
- 🏛 ⚠️ **HVE（Haute Valeur Environnementale）年鑑の照合。**蔵は HVE を名乗っておらず（出現 0 件）、照合していない。
- 🏛 ⚠️ **`Arrêté du 14 mai 2020`（classement の règlement）。**離脱の手続き上の位置づけ（候補申請を出さなかったのか、
  取り下げたのか）を条文で確認していない。蔵の記述（「se retirer du classement」）以上のことは言えない。
- ⚠️ **`Manifeste pour une agriculture (anti)conventionnelle`（2021）と OTI 意見書の PDF 本体。**
  `/lagroecologie/` と `/societe-a-mission/` にダウンロード導線があるが、本調査では PDF 本体を取得していない。
- ⚠️ 🔴 **区画データの欠落 16 件。**SVG の `data-*` 属性のうち、Château Cheval Blanc 側 11 区画・
  Le Petit Cheval blanc 側 5 区画は面積・植栽年・品種が空である。したがって面積合計は下限値である。
- ⚠️ **`Le Petit Cheval` の 2015 年、`Le Petit Cheval — le blanc` の 2017 年。**蔵のミレジム一覧から欠落している。
  **生産されなかったのか、頁が未作成なのかは判別できない。**（OBP には該当行が無いため本件には影響しない。）

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Cheval Blanc'` / `'Château Cheval Blanc'`（正規化後）は **0 件**、`producer` への部分一致 `cheval` も **0 件**。**
🔍 🔴 **レコード全文への部分一致：`cheval blanc` **10 件**（全件が `producer='Bordeaux'` のヴィンテージ・ガイド参照レコード）／
`cheval` **31 件**（全件偽陽性）／`petit cheval` **0 件**。**
🔍 **`producer` の distinct（空白除去後・非空）は **383**。matcher の evidence が言う「384 生産者」と 1 件ずれる。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 2 行。
`source_row_id` = `obp-beverage-2026-08:0c4b0732de`（2018 / $2,920）／`:899aeeeb90`（2014 / $2,320）。
2 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` が `unresolved`・`confidence 0.0`・
`source_quality_flags = []`・`_collision_risk = LOW`・`proposed_canonical_*` はすべて `null`・
`normalized_cuvee = "Saint-Émilion"`・`_parts.label = null`・`_parts.rank = "Grand Cru"`・
`evidence = ["canonical 384 生産者に一致・別名・近似いずれも無し: 'Cheval Blanc'"]`。**
🔍 🔴 **704 行全体に対する機械走査：`petit cheval` **0 件**／`petit-cheval` **0 件**／`petitcheval` **0 件**（raw 層・正規化層のいずれでも）。
`cheval` は 5 件で、うち 3 件は `Chevalier-Montrachet`（Armand Heitz / Leflaive / Louis Latour）の偽陽性、
残り 2 件が本件の 2 行である。**
→ 🔴 **すなわちメニューに `Le Petit Cheval` という行は存在しない。にもかかわらず 2 行は Petit Cheval でありうる。
「メニューに second vin の行が無いこと」は「この行が grand vin であること」の証拠にならない。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~88%)
confidence: High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 **法人名 `Château Cheval Blanc SAS`・`SIREN 781985759`・`SIRET 78198575900013`・NAF・役員（Lurton / Clouet）が、Mentions Légales・企業登記・Agence Bio の**3 つの独立経路**で一致。**🏛 **RDAP で 29 年の継続登録と近接ドメイン 5 件の実体を確認し、LVMH ホテルの罠を特定した**<br>⚠️ **株主構成（所有者）は公的登録簿では確認できず、蔵の散文（個人 2 名）に依っている** |
| 🔴 **Overview** | 🔴 **High** | 🔴 **`vin-sitemap.xml` の機械列挙により製品が 3 本しかないことを構造的に確定。姉妹（Quinault L'Enclos / Cheval des Andes）も蔵の頁で同定し、AOC の違いまで押さえた** |
| 🔴 **History** | 🔴 **High** | ✅ **1832 / 1852 / 1862 / 1878 / 1888 / 1954 / 1991 / 1998 / 2006 / 2011 / 2014 / 2021 / 2025 が年つきで取れた。**🏛 **1954 年は INAO の cdc（「décret du 7 octobre 1954」）が独立に裏づける。**🔴 **Figeac との土地の由来という、Batch 17 内で交差する事実も取れた**<br>⚠️ **蔵は年表形式を持たず散文である。畑の取得年（区画単位）は不明** |
| 🔴 **Location** | 🔴 **High** | 🏛 🔴 **本節の核心である「Saint-Émilion と Saint-Émilion grand cru は別々の 2 AOC」を、INAO の cdc 2 本を実取得して 6 項目（初認定年・homologation・色・補完表示・収量・範囲）で対比し確定した。**🔴 **さらに区画マップの SVG から 76 区画分の一次データを機械抽出した**<br>⚠️ 🔴 **ただし面積・区画数が蔵の資料内で 4〜5 通りに割れる。これは減点ではなく本節の主要な発見である** |
| ⚠️ **Farming** | ⚠️ **Medium-High** | 🏛 🔴 **Agence Bio を**陽性対照 3 件つき**で照合し、「登録はあるが 2024 年開始・かつ葡萄は対象外」という精密な結論を得た。これは「オーガニックです」という卓上の誤りを直接塞ぐ**<br>✅ **蔵のアグロエコロジーの記述は具体的（被覆作物 4 種・3000 本の樹・30 cm の例外）**<br>⚠️ **HVE 年鑑を照合していない。防除の実際・銅硫黄の使用量は不明。2014 / 2018 当時の農法が現在と同じかを示す資料が無い** |
| 🔴 **Winemaking** | 🔴 **High** | 🔴 **本ドシエで最も強い節。**✅ **OBP 2 行に対応する per-vintage フィッシュが 4 件（grand vin と second vin の 2014・2018）すべて存在し、組成・新樽比率・熟成月数・生産本数・**瓶詰日**・**アルコール分析値とラベル値の両方**・TA・pH・収量・収穫日・収穫の配分まで確定した。ボルドーの生産者としては例外的な開示量である**<br>⚠️ **樽の製樽業者名・区画別の詳細は非公表** |
| 🔴 **Style** | 🔴 **High** | 🔴 **4 本すべてに蔵の公式テイスティングノートがあり、逐語で取れた。年の性格（2018 のベト病、2014 のカベルネ）も蔵の言葉で取れた**<br>🔴 **第三者の評は 1 件も使っていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **4 本のフロントラベルを公式ボトルショットで実読し、`St Émilion Grand Cru`（AOC）と `1ᵉʳ GRAND CRU CLASSÉ "A"`（格付け）が別行であること、および second vin も同じ AOC 行を刷ることを物証で確定した。**🔴 **これによりブリーフが要求した 2 点（「AOC であって格付けではない」「second vin から分離できない」）が推測ではなく実読で決着した**<br>⚠️ **裏ラベル未確認。実物との照合が残っている** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **gap を 928 レコードの機械走査で確定し、10 件の全文一致がすべて `producer='Bordeaux'` の非ボトル参照レコードであることまで特定（Batch 12 の測定と Figeac の観測を再現）。**🔴 **OBP 704 行に対する `petit cheval` 0 件も 3 表記で実測。**🔴 **matcher の正常系判定、`rank` 分割の意味論的誤り、`normalized_cuvee` への AOC 名混入、法令 PDF 側の複製ミスを実測で記録** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **12 項目。🔴「グランクリュ格付けです」「これはグラン・ヴァンです」「2014 年は白かも」「2021 年に抜けたから A は無い」「オーガニックです」「カベルネ・フラン主体です」「2014 も野生酵母です」「新樽は 100% です」の 8 つの誤りを塞いだ** |
| **総合** | 🔴 **High — staff-usable。** | 🔴 **言えること：この蔵が何者か（法人・役員・1832 年以来の来歴・Figeac からの由来）、AOC が何であって格付けが何であるか（法令と実ラベルの両方で）、2014 と 2018 の両ヴィンテージについて grand vin と second vin の**両方**の組成・樽・本数・瓶詰日・分析値、ラベルに何と印字されているか、そして有機認証の正確な射程。**<br>🔴 **言えないこと：この 2 行がどちらのワインなのか（実ボトル案件）、畑の確定面積と区画数（蔵の資料が割れている）、株主構成、2014/2018 当時の農法が現在と同じか。**<br>🔴 **本ドシエの性格は Figeac の**裏返し**である —— あちらは 3 行のうち 2 行について造り手の資料が存在せず（404 で確定）、格付けは「A より前」だった。こちらは 4 本すべてのフィッシュが存在し、格付けは「A の期間内」である。しかし**同定できない**という一点は完全に共通する。**<br>🔴 **そして本ドシエ最大の価値は、ラベル実読によって「印字は正しい／曖昧さは物理ラベルにこそ存在する」ことを物証で示した点にある。`Le Petit Cheval` が `St Émilion Grand Cru` を刷るという 1 つの事実が、この 2 行を推測で解くことを最終的に禁じている。** |

---

## Open Questions

1. 🔴 **OBP 2 行の現物同定（最優先・実ボトル案件）。**
   🔴 **2 行はいずれも `Château Cheval Blanc` か `Le Petit Cheval` かを確定できない。メニューの印字（生産者・ワイン名・年）は
   両者に等しく当てはまり、`_parts.label` は null である。**
   🔴 **現物での確認手順（順に見れば 5 秒で決まる）：**
   **① フロントラベル最上段が `Château Cheval Blanc` か `LE PETIT CHEVAL` か
   ② 左右に金のメダイヨンが 2 個あるか（grand vin にはある）
   ③ `1ᵉʳ GRAND CRU CLASSÉ "A"` の行があるか（grand vin にはある）
   ④ 2014 のみ、アルコール表示 `13,5°`（grand vin）／`13°`（Petit Cheval）でも分かれる。
   🔴 **2018 は両方 `14,5°` なので ④ は使えない。**
   → 🔴 **確定するまで、卓上では「シュヴァル・ブランのサンテミリオン・グランクリュ」以上を言わない。**

2. ⚠️ 🔴 **`Le Petit Cheval` がメニューに 1 行も無いことの意味。**
   🔍 🔴 **OBP 704 行に `petit cheval` は 0 件（3 表記で実測）。**
   ⚠️ **これは「店が second vin を扱っていない」証拠にも「この 2 行が grand vin である」証拠にもならない。
   メニュー起票時に second vin が grand vin の表記で入力された可能性が残る（`_parts.label` が null なのはその形と整合する）。**
   → **店側への確認案件。**

3. ⚠️ 🔴 **蔵の資料内の数値の不一致（面積・区画数・セパージュ）。**
   🔴 **面積 39 / 39,5 / 42 ha、区画数 51 / 52 / 55 / 56 / 59、畑のセパージュ CF 55% と Merlot 48% > CF 47%。**
   🔴 **総論頁（`/le-vignoble/` `/la-vinification/` `/vin/…/` 冒頭）が日付を持たないことが原因である可能性が高い。**
   → **蔵に「これらの数字はそれぞれ何年基準か」を照会する案件。**
   ⚠️ **併せて `Le Petit Cheval — le blanc 2018` の 1 頁内の矛盾（導入文 SB 80/Sém 20 と Assemblage 欄 SB 74/Sém 26）も。**

4. ⚠️ 🔴 **canonical 昇格時の `appellation` / `rank` の設計。**
   **① `Saint-Émilion Grand Cru` は 1 つの AOC 名である。`appellation="Saint-Émilion"` ＋ `rank="Grand Cru"` に割ると、
   同じ蔵の `Château Quinault L'Enclos`（AOC Saint-Émilion 無印）と `appellation` が同一になる。**
   **② `rank="Grand Cru"` はブルゴーニュの畑階級と同じ文字列である。異なる概念が 1 つの値に潰れる。**
   **③ `1ᵉʳ Grand Cru Classé "A"` という**格付け**を格納する場所が canonical に無い。しかも格付けはヴィンテージ依存
   （2014/2018 には付き、2022 以降には付かない）であり、生産者単位の属性にできない。**
   → 🔒 **スキーマの判断であり本書では決めない。**

5. ⚠️ 🏛 **`société à mission` のフラグ不一致。**
   ✅ **蔵は 2025-03-05 に移行したと明記し、OTI 意見書の存在まで示す。**
   🏛 **`recherche-entreprises` の `est_societe_mission` は `false`。**
   → **登記の反映遅れか、フラグの取得元の差か、宣言の未登記かを判別できていない。この属性を canonical に持ち込まない。**

6. ⚠️ 🔴 **所有構造。**
   ✅ **蔵は「1998 年秋に `Bernard Arnault` と `baron Albert Frère` が所有者になった」と個人名で書く。
   `LVMH` の語は蔵の資料に 0 件である。**
   🏛 **企業登記は役員のみを返し、株主を公開しない。Albert Frère 男爵の没後の持分の帰属も不明。**
   → 🔴 **「LVMH 所有」と書かない。書くなら「アルノー家とフレール家が 1998 年から」までである。**
   → **INPI RNE の詳細・BODACC・定款の取得案件。**

7. ⚠️ **2014 年の酵母。**
   🔴 **2018 年のフィッシュは `levures indigènes (sélectionnées sur le domaine)` と明記するが、
   2014 年のフィッシュには酵母の記述がまったく無い。同じ書式の同じ欄で片方だけ落ちている。**
   → **記述漏れか、当時は違ったのかを蔵に照会する案件。**

8. ⚠️ 🏛 **格付け離脱の手続き上の性質。**
   ✅ **蔵は「se retirer du classement」と書くが、`Arrêté du 14 mai 2020`（classement の règlement）に照らして
   これが「候補申請の不提出」なのか「取り下げ」なのかを本書は条文で確認していない。**
   ⚠️ **2014 / 2018 の 2 本への結論（2012 年 arrêté の適用期間内）は、この区別に依存しない。
   依存するのは 2019–2021 年ミレジムの扱いである。**
