# Alex Moreau

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Alex Moreau` を `producer` に持つレコードは実測 0 件。**`name` / `classification` / `description` / `obp_note` を含む全文字列走査でも `alex moreau` は 0 ヒット。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake evidence が刷る「canonical 384 生産者に一致・別名・近似いずれも無し」の「384」は誤り（`CDX-69`、6 バッチ 6 agent が再確認）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE-RNE・`recherche-entreprises`・INSEE avis de situation・INAO cahier des charges・Agence Bio opendata・HVE annuaire (data.gouv)・TTB COLA） ／ `🏢` **機関発行者**（BIVB / Vins de Bourgogne） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:c981cc1780` | `FRANCE \| WHITE > BURGUNDY` | `Bourgogne` | 2023 | $180 | `unresolved` 0.0 |
> | `obp-beverage-2026-08:7fb93732e8` | `FRANCE \| WHITE > BURGUNDY` | `Chassagne-Montrachet Premier Cru` | 2023 | $440 | `unresolved` 0.0 |
>
> 🔍 **メニュー原文（`research/out/t-01/inventory.json`、`beverage_menu_bottles.doc` p.12、read-only）**
> `source_line_no 466`: `2023\t\tBourgogne\t\t\t\t\t\t\t\t180`
> `source_line_no 467`: `2023\t\tChassagne-Montrachet Premier Cru\t\t\t\t\t440`
> 🔴 **2 行とも `product_name` が空である。畑名（climat）は一文字も刷られていない。**
> 🔍 **同じ `FRANCE | WHITE > BURGUNDY` 節の `source_line_no 490` に `Bernard Moreau & Fils` / `2020` / `Bourgogne` / $200 が別の producer heading として立っている。**メニューはファーストネーム順（Alex Moreau → Alvina Pernot → Armand Heitz → Bachelet-Monnot → **Bernard Moreau & Fils** → Billaud-Simon）であり、**2 つを別の生産者として印字している。**
>
> ---
>
> 🔴🔴 **【本ドシエの中心】`Alex Moreau` と `Bernard Moreau & Fils` は、公的登記の上で「別の法人」であり、かつ「同じ 1 人の gérant・同じ 2 つの住所」を共有する。**
>
> **本書は、登記が述べていることだけを述べ、登記が述べていない血縁・承継・ラベル変更を一切主張しない。**（Batch 24 の Burguet 先例に準拠。）
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14`：probe は仕事を順序づけるが拒否してはならない）**
>
> 🔴 **造り手のドメインは、許された 3 経路（① 🏢 機関ディレクトリの外部リンク ② 🏢 フィシュ本文のメールアドレス・ドメイン `CDX-134` ③ 🏛 RDAP registrant と INSEE siège 住所の一致 `CDX-125`）のいずれでも導出できなかった。**
> **経路① ② は 🏢 BIVB ディレクトリに当該フィシュが存在しないことにより閉じた（下記）。経路③ は候補ドメインが得られないため起動できなかった。**
> **したがって本書に `✅`（造り手の署名層）は一行も無い。**
>
> | 項目 | 実測 |
> |---|---|
> | 🏢 **BIVB / Vins de Bourgogne 生産者ディレクトリ** | 🔴 **`Alex Moreau` のフィシュは存在しない。**検索フォーム（`comp_id=1406&action=viewResultats`）に `nom=MOREAU` を POST → **6 フィシュ**（Clos Moreau / Saint-Martin-sous-Montaigu・Christian Moreau Père et Fils / Chablis・**David Moreau / Santenay 21590**・Louis Moreau / Beine・Michel Moreau / Givry・Moreau-Naudet / Chablis）。**Chassagne-Montrachet の Moreau は 0 件**（`Alex` も `Benoît` も `Bernard` も無い）。 |
> | ✅ **同ディレクトリの陽性対照（同一パラメータ `nom=`）** | 🔴 **生存。**`nom=MOREY` → **2 フィシュ**（Domaine Vincent et Sophie Morey / Chassagne-Montrachet 21190・Morey-Blanc / Meursault 21190）。**したがって上の不在は有効な不在である**（`CDX-111`）。 |
> | 🔴 **名前順列で得た候補ドメイン** | **10 本試行。うち 8 本は CDX 0 件かつ名前解決せず。残る 2 本は「実在するが全く別の事業者」であった** → 下表。**ドメイン推測は本バッチで 0/10、通算 0/33。** |
> | 🔴 **造り手の声が回収可能な URL 数** | 🔴 **0** |
> | 📄 PDF 数 | 0 |
> | 🔴 OBP のヴィンテージ（2023）を挟む捕捉 | 🔴 **無し**（そもそも造り手のドメインが存在しない） |
> | 辞退した URL（`CDX-45`） | **0 本**（robots.txt / ToS による辞退は一度も発生していない） |
>
> 🔴🔴 **名前順列が返した「実在する別人」2 件（`CDX-103` の最も純粋な形）**
>
> | ドメイン | CDX ユニーク URL | 日付幅 | ライブ実測 | 🔴 **正体（本文を読んだ。count ではない）** |
> |---|---|---|---|---|
> | **`alexmoreau.fr`** | **313**（200:269 / 404:22 / 301:11 / 302:3 / 405:1） | **2017-03-11 → 2020-05-15** | 🔴 **名前解決しない**（`Could not resolve host`） | 📄 2019-02-20 捕捉（22,550 B）の `<title>` は **`Alex Moreau - Communication tous supports`**、本文は **`Infographiste - Développeuse web`**。**グラフィックデザイナー／Web 開発者であって、ワイン生産者ではない。** |
> | **`bernardmoreau.fr`** | **50** | **2004-09-11 → 2017-10-06** | 🔴 **HTTP 200 / 11,179 B / md5 `0ada14499489d873d4ac3a7ce4a65c16`。ただし本文テキスト長は 59 字の殻**（`<title>` = **`Les Oiseaux Jardiniers - Architectes de la Nature`**） | 📄 2004 年の捕捉は `/bureau.asp` `/entreprises.asp` `/images/realisations/…` を持つ **建築設計事務所**（`KERRIAS`・`les marines de la Teste`）。**ワインとは無関係。** |
>
> 🔴 **`bernardmoreau.fr` は `CDX-143` の形でもある —— HTTP 200・11,179 B なのに本文は 59 字。「200 が返った」ことは「サイトが在る」ことの証明にならない。**
> 🔴 **もし本調査が名前順列に頼っていたら、313 URL の Web デザイナーと 50 URL の建築事務所を「造り手のアーカイブ」として書いていた。**
>
> ---
>
> 🔴🔴 **① 登記が述べたこと —— 2 つの法人・1 人の gérant・2 つの住所（🏛 `recherche-entreprises` ＋ 🏛 INSEE avis de situation）**
>
> | | 🏛 **`ALEX MOREAU`** | 🏛 **`BERNARD MOREAU ET SES FILS`** |
> |---|---|---|
> | **SIREN** | **`420075160`** | **`443328042`** |
> | **Dénomination（INSEE avis 本文）** | **`ALEX MOREAU`** | **`BERNARD MOREAU ET SES FILS`** |
> | **Enseigne（INSEE avis 本文）** | 🔴 **記載なし** | 🔴 **`BERNARD MOREAU ET FILS`** |
> | **NAF / APE** | **`01.21Z` Culture de la vigne**（ブドウ栽培） | 🔴 **`46.34Z` Commerce de gros (commerce interentreprises) de boissons**（飲料卸 ＝ 商流側） |
> | **Catégorie juridique** | `5499` SARL（sans autre indication） | `5499` SARL |
> | **設立** | **1998-09-01** | **2002-09-01** |
> | **状態** | 🔴 **`A`（活動中）／`date_fermeture` 無し** | 🔴 **`C`（cessée）／`date_fermeture` `2023-05-02`** |
> | **Gérant（登記記載）** | 🔴 **`MOREAU ALEXANDRE PIERRE`（生 1975-09）** | 🔴 **`MOREAU ALEXANDRE PIERRE`（生 1975-09）—— 同一人物** |
> | **TVA** | `FR37420075160` | — |
> | **établissement 1** | `42007516000010`／**3 ROUTE DE CHAGNY 21190 Chassagne-Montrachet**／1998-09-01 → **閉鎖 2019-07-31** | `44332804200017`／**3 RTE DE CHAGNY 21190 Chassagne-Montrachet**／2002-09-01 → **閉鎖 2021-09-16** |
> | **établissement 2（siège）** | `42007516000028`／**21 ROUTE DE SANTENAY 21190 Chassagne-Montrachet**／**2019-07-31 開設・現在も `A`** | `44332804200025`／**21 RTE DE SANTENAY 21190 Chassagne-Montrachet**／2021-09-16 開設 → **閉鎖 2023-05-02** |
>
> 🔴🔴 **登記が述べているのは、この 4 点である。**
> **①** 2 つは**別の SIREN**であり、**別の NAF**（栽培 `01.21Z` ／ 飲料卸 `46.34Z`）を持つ。
> **②** 2 つは**同じ 2 つの住所**を、**同じ順序で**（3 route de Chagny → 21 route de Santenay）移動している。
> **③** 2 つの gérant は**同一の自然人**（`MOREAU ALEXANDRE PIERRE`・生 1975-09）である。
> **④** **`BERNARD MOREAU ET FILS` という enseigne は、閉鎖済みの SIREN `443328042` の側にのみ付いている。**`ALEX MOREAU` の 2 つの établissement は、INSEE avis de situation 本文でも `recherche-entreprises` の `liste_enseignes` / `nom_commercial` でも、**enseigne を一つも持たない。**
>
> ⚠️🔴 **登記が述べて「いない」こと（本書は主張しない）**
> - **`Alexandre Pierre Moreau` が `Bernard Moreau` の息子であること。**登記に親子関係の記載は無い。
> - **`Alex Moreau` が `Bernard Moreau et Fils` の「改名」であること。**2 つは 1998 年から 2023 年まで**並存**しており、片方が他方に改称した記録は取得していない。
> - **`Benoît Moreau`（下記）が `Alexandre` の兄弟であること。**
> - **2023 年産のボトルにどのラベル名が刷られているか。**→ `❓` Open Questions 1
>
> 🔴 **`CDX-129` の型がここに立っている。**`BERNARD MOREAU ET SES FILS`（SIREN `443328042`）は **2023-05-02 に消滅**している。**2023 年の収穫（同年 8–9 月）は、この法人が存在しなくなった後に行われた。**
> 🔍 **一方 canonical / OBP の `Bernard Moreau & Fils` は 2020 年産である。2020 年時点でこの法人は存在した（`A`）。**
> ⚠️ **ただし「どの法人が瓶詰めしたか」は登記からは決まらない。NAF は統計上の分類にすぎない**（INSEE avis 本文の警告: `A l'exception des informations relatives à l'identification de l'entreprise, les renseignements figurant dans ce document, en particulier le code APE, n'ont de valeur que pour les applications statistiques`）。→ `❓` Open Questions 2
>
> 🔴 **② `21190` にはもう一人、別の Moreau の栽培法人がいる。混同禁止。**
> 🏛 **`BENOIT MOREAU`／SIREN `883235822`／SAS（`5710`）／NAF `01.21Z`／設立 `2020-04-30`／`A`／siège SIRET `88323582200029`／`ZAC DU PRE FLEURY 5 RUE ALIGOTE 21190 CHASSAGNE-MONTRACHET`／Président `MOREAU BENOIT JEAN-BAPTISTE`（生 1980-03）。**
> 🏛 **同住所に `L'ARLESIENNE`／SIREN `894093798`／NAF `01.21Z`／設立 `2021-02-12`。**
> 🔴🔴 **住所が違う（`ZAC du Pré Fleury, rue Aligoté` ≠ `21 route de Santenay`）。しかし郵便番号は同じ `21190` である。**`CDX-103` の教訓どおり、**郵便番号だけでは判別できない。**
> 🔴🔴 **そして決定的な差がある —— `Benoît Moreau` は有機認証を持ち、`Alex Moreau` は持たない。**→ §Farming
>
> 🔴 **③ 政府ホストの URL slug が、閉鎖法人の enseigne を活動中の法人に溶接している（新規・未採番の欠陥）**
> 🔴 **`annuaire-entreprises.data.gouv.fr` は SIREN `420075160` を `entreprise/alex-moreau-domaine-bernard-moreau-et-fils-420075160` という slug で公開している。**
> 🔴 **しかし権威ある 🏛 INSEE avis de situation（`42007516000028`・PDF 181,234 B）は `ALEX MOREAU` に enseigne 欄を持たず、`recherche-entreprises` API は同社の 2 établissement 両方で `liste_enseignes: null` / `nom_commercial: null` を返す。**
> 🔴 **さらに `recherche-entreprises` を `q=domaine bernard moreau et fils` で照会しても `420075160` は返らない**（返るのは無関係な 3 社）。
> 🔴🔴 **`CDX-140`（URL slug からファクトを読むな）が、本ワークストリームで最も信頼度の高いホスト種別＝ `.gouv.fr` の上で再現した。しかも刺さった先が、本ドシエが存在する理由そのものの問いである。**
> ⚠️ **本書はこの slug を「両者が同一である証拠」としても「slug が誤りである証拠」としても使わない。**annuaire-entreprises は SIRENE と INPI-RNE を統合表示しており、RNE 側に `nom commercial` として登録されている可能性は排除できない。**その本体ページは HTTP 200 / 212 B の JS シェル（md5 `3149679e672590711c96f03330be1f86`、本文 1 字）で、2 つの異なる slug が完全に同一バイトを返した。本文を読めなかった。** → `❓` Open Questions 3
>
> ---
>
> 🔴 **④ メニューの `Chassagne-Montrachet Premier Cru`（畑名なし）は、法令上 2 通りに正しい。🏛 本文で確認した。**
> 🏛 `extranet.inao.gouv.fr/fichier/PNOCDC-Chassagne-Montrachet.pdf`（**500,694 B**・md5 `be11beb8c54ba15ade4c535f2d8bc5ea`・`pdftotext -layout` で **60,720 字**抽出）。
> **抽出の生存証明（`CDX-132` 対策）**: 文書内対照語 `CHASSAGNE-MONTRACHET` 3 / `premier cru` 13 / `climat` 15 / `Remigny` 1 / `Chardonnay` 1。**`\s*-\s*` 正規化の前後で全カウントが不変**、かつ **`CHASSAGNE - MONTRACHET`（ハイフン前後の空白注入）は 0 件**。**抽出は生きている。**
>
> 🏛 **II.- Dénominations géographiques et mentions complémentaires**:
> `« Le nom de l'appellation d'origine contrôlée peut être complété d'un nom de climat d'origine ou de la mention « premier cru » ou de l'un et de l'autre pour les vins répondant aux conditions de production fixées pour ces mentions dans le présent cahier des charges. »`
> 🔴 **「climat 名 **または** premier cru **または** その両方」。したがって畑名を伴わない `premier cru` 単独表示は法令が明示的に許している。**
>
> 🏛 **IV.-2° c)**:
> `« Les vins issus des vignes situées dans l'aire parcellaire délimitée des appellations d'origine contrôlée « Montrachet », « Bâtard-Montrachet » et « Criots-Bâtard-Montrachet » peuvent également prétendre à l'appellation d'origine contrôlée « Chassagne-Montrachet » complétée de la mention « premier cru » sans nom du climat d'origine. »`
> 🔴🔴 **すなわち「畑名なしの Chassagne-Montrachet 1er Cru」には、少なくとも 2 つの中身がありうる ——（a）複数の 1er Cru climat のアッサンブラージュ、（b）グラン・クリュ区画（Montrachet / Bâtard / Criots-Bâtard）から格下げされた葡萄。**
> 🔴 **メニューがどちらであるかは、本調査では決まらない。**→ `❓` Open Questions 4 ／ §Staff Notes ⚠️ ⑤
>
> 🏛 **1er Cru の区画承認根拠（IV.-2° a）**: `« l'aire parcellaire de production telle qu'approuvée par l'Institut national de l'origine et de la qualité lors des séances du comité national compétent des 9 et 10 février 1977 et des 2 et 3 novembre 1978. »`
> ⚠️ **取得した版は `Version n° 2.2 du 15/09/2010`、2010-07-22 の commission permanente の意見に続く procédure nationale d'opposition 文書である。**本文中に `40 50 hectolitres` のような新旧併記が残る箇所があるが、**本書が引用した II・IV-2°c・IX-5°a の各節には新旧併記も取り消し線も無い。** それでも **2023 年収穫を支配した homologué 版と同一であることは証明していない。** → `❓` Open Questions 5
>
> 🔴 **⑤ 2023 年産は、法令上すでに販売可能である。🏛 本文で確認した。**
> 🏛 **IX.-1° i) Elevage**: `« Les vins font l'objet d'un élevage au minimum jusqu'au 15 juin de l'année qui suit celle de la récolte. »`
> 🏛 **IX.-5° a) Date de mise en marché à destination du consommateur**: `« A l'issue de la période d'élevage, les vins ne sont mis en marché à destination du consommateur qu'après le 30 juin de l'année qui suit celle de la récolte. »`
> 🔴 **2023 年収穫 → 熟成は最低 2024-06-15 まで、消費者向け販売は 2024-07-01 以降。2026-08 のリストに 2023 が載っていることは法令と整合する。**
> ⚠️ **これは「このボトルが実在する」ことの証明ではなく、「法令が禁じていない」ことの確認である。**
>
> ---
>
> 🔴 **⑥ 使えなかった層 —— 🏛 TTB COLA はブロックされた。不在を報告してはならない。**
> **`https://ttbonline.gov/colasonline/publicSearchColasBasic.do` → HTTP 200 / 51,842 B。しかし本文に `Your support ID is:` が 2 回出現する（`CDX-133` の判別子）。`<title>` は空。**
> 🔴 **すなわち検索フォームではなくチャレンジ本文である。COLA 照会は本 run で一度も実行できていない。**
> 🔴 **したがって本書は「COLA に登録が無い」とは書かない**（`CDX-111`）。
> 🔴 **COLA が使えていれば、本ドシエ最大の 2 つの `❓`（2023 のラベル名義／1er Cru の climat）は一度に解けた可能性が高い。これが本 run で失われた最大の情報である。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | **`Alex Moreau`**（🔍 `producer_heading` / `producer_or_brand` とも同一） |
| **Canonical Name（本書の推奨）** | **`Alex Moreau`** ⚠️ **ただし §Canonical Conflict の `P-1` を読むまで登録してはならない** |
| 🏛 **法人名（Dénomination）** | **`ALEX MOREAU`**（INSEE avis de situation 本文） |
| 🏛 **SIREN** | **`420075160`** ／ **TVA `FR37420075160`** |
| 🏛 **SIRET（siège・現行）** | **`42007516000028`** |
| 🏛 **旧 SIRET** | **`42007516000010`**（3 route de Chagny・1998-09-01 → 2019-07-31 閉鎖） |
| 🏛 **法形態 / NAF** | **SARL（`5499`）／ `01.21Z` Culture de la vigne** |
| 🏛 **設立 / 状態** | **1998-09-01 ／ `A`（活動中）・`date_fermeture` 無し**（`CDX-141` に従い一件レコードの `date_fermeture` を読んだ） |
| 🏛 **Gérant** | **`MOREAU ALEXANDRE PIERRE`（生 1975-09）** |
| 🏛 **Enseigne** | 🔴 **無し**（INSEE avis 本文・`liste_enseignes: null`） |
| ✅ **公式サイト** | 🔴 **本調査では導出できなかった。**名前順列は禁止（`D-2026-08-08-14`）、🏢 BIVB にフィシュ無し、🏛 RDAP 経路は候補ドメイン不在で起動不能 |
| 🏛 **有機事業者登録** | 🔴 **無し**（Agence Bio・4 SIRET すべて 0。陽性対照は生存） |
| 🔍 **canonical id** | 🔴 **無し**（928 レコード全文走査 → `alex moreau` 0 件） |

⚠️🔴 **`Alex Moreau` は「一文字違いの別の生産者」と隣り合っている。**
🔍 **同じ OBP メニューに `Bernard Moreau & Fils`（`obp-beverage-2026-08:317e09878b`・`Bourgogne` 2020・$200・`producer_state: exact`）が別行で立ち、canonical にはそれに対応する `Bernard Moreau et Fils` / `moreau-bourgogne-blanc-2020` が 1 件だけある。**
🔴 **canonical の `Moreau` を含む生産者は実測 1 件のみ（`Bernard Moreau et Fils`）。`Marie-Courtin` の説明文に `モロー` の語が出るが、これは `Dominique Moreau-Courtin`（Champagne / Polisot）であって本件と無関係である。**

---

## Overview

🔴 **本ドシエが一次資料で確定できたのは、次の 4 系統である。**

**①** 🏛 **`ALEX MOREAU` は 1998 年設立のブドウ栽培法人（NAF `01.21Z`）で、現在も活動中であり、Chassagne-Montrachet の `21 route de Santenay` に siège を置く。** → §Identity / §Location
**②** 🏛 **同じ gérant（`Alexandre Pierre Moreau`・生 1975-09）が、`BERNARD MOREAU ET FILS` という enseigne を持つ飲料卸法人（SIREN `443328042`）の gérant でもあり、その法人は 2023-05-02 に消滅している。** → 冒頭 ①
**③** 🏛 **メニューが刷る `Chassagne-Montrachet Premier Cru`（畑名なし）は cahier des charges 上 2 通りの意味で well-formed であり、2023 年産は 2024-07-01 以降 法令上販売可能である。** → 冒頭 ④⑤
**④** 🏛 **3 つの公的登録簿（Agence Bio・`recherche-entreprises` の `est_bio`・HVE annuaire）が一致して、この法人に有機／HVE の認証を記録していない。一方、同じ村の `Benoît Moreau` には記録がある。** → §Farming

🔴 **`✅`（造り手自身の言葉）は本書に一行も無い。**
⚠️ **したがって栽培の実践・醸造・スタイル・区画・面積・樹齢については、本書は何も主張しない。**

---

## History

🔴 **本書の「歴史」は、すべて 🏛 登記の日付である。造り手が語った沿革は一行も取得していない。**

| 🏛 日付 | 出来事（**登記が述べたことのみ**） |
|---|---|
| **1900-01-01** | `MARCEL MOREAU`（SIREN `307679845`・NAF `01.1G`・`ROUTE DE SANTENAY 21190 CHASSAGNE-MONTRACHET`）の登記上の création 日付。⚠️ **これは INSEE の既定値であり、実際の創業年ではない。**同社の唯一の établissement `30767984500015` は **1994-06-08 に閉鎖**されている。 |
| **1998-09-01** | 🔴 **`ALEX MOREAU`（SIREN `420075160`）設立。**最初の établissement は **`3 route de Chagny`**。 |
| **1999-12-10** | `BERNARD MOREAU`（SIREN `307888123`・自然人企業・NAF `68.20B` 不動産賃貸・`ROUTE DE CHAGNY`）登記。 |
| **2002-09-01** | 🔴 **`BERNARD MOREAU ET SES FILS`（SIREN `443328042`・NAF `46.34Z` 飲料卸）設立。**établissement は **`3 rte de Chagny`** —— `ALEX MOREAU` と同じ通り。 |
| **2019-06-30** | `BERNARD MOREAU`（SIREN `307888123`）**閉鎖**（`date_fermeture`）。 |
| **2019-07-31** | 🔴 **`ALEX MOREAU` が `3 route de Chagny` を閉じ、`21 route de Santenay` に siège を移す。** |
| **2020-04-30** | `BENOIT MOREAU`（SIREN `883235822`・SAS・NAF `01.21Z`）設立。**住所は `ZAC du Pré Fleury, 5 rue Aligoté`** —— 別の場所。 |
| **2021-02-12** | `L'ARLESIENNE`（SIREN `894093798`・NAF `01.21Z`）設立。**`BENOIT MOREAU` と同住所。** |
| **2021-09-16** | `BERNARD MOREAU ET SES FILS` も `3 rte de Chagny` を閉じ、**`21 rte de Santenay` に移る**（enseigne `BERNARD MOREAU ET FILS`）。 |
| **2023-05-02** | 🔴🔴 **`BERNARD MOREAU ET SES FILS` 消滅**（`date_fermeture`）。**2023 年の収穫より前である。** |
| **2026-08-08 現在** | 🔴 **`ALEX MOREAU` は `A`。`date_fermeture` 無し。**（`date_mise_a_jour` `2026-08-08T09:17:30`、`date_mise_a_jour_rne` `2026-07-18T14:46:04`） |

⚠️🔴 **上の表を「一族の物語」として読んではならない。**
**登記は、①同じ通りに複数の Moreau 名義の法人があったこと ②うち 2 社の gérant が同一人物であること ③その 2 社が同じ順序で住所を移したこと しか述べていない。**
**「分割」「相続」「世代交代」「Bernard の息子たち」は、いずれも本調査が一次資料で確認していない語である。** → §Staff Notes ⚠️ ②③

---

## Location

| | |
|---|---|
| **Country** | France 🏛 |
| **Region** | Bourgogne — Côte de Beaune 🏛 |
| 🏛 **Commune** | **Chassagne-Montrachet（21190・INSEE commune code `21150`）** |
| 🏛 **住所（siège）** | **21 ROUTE DE SANTENAY, 21190 CHASSAGNE-MONTRACHET** |
| 🏛 **座標（INSEE）** | **`46.93633908, 4.7324755978`** |
| 🏛 **旧住所** | **3 ROUTE DE CHAGNY, 21190 CHASSAGNE-MONTRACHET**（`46.936597893, 4.7324464178`・1998–2019） |

### 🏛 AOC `Chassagne-Montrachet` の法的定義（INAO cahier des charges v2.2 / 15-09-2010）

| | |
|---|---|
| **初回認定** | **`décret du 31 juillet 1937`** |
| **色と種類** | **tranquille の白または赤** |
| **地理的範囲** | **Côte-d'Or 県 `Chassagne-Montrachet` ＋ Saône-et-Loire 県 `Remigny`** |
| **補足呼称** | 地理的呼称 `Côte de Beaune` は**赤の tranquille に限る** |
| **白の cépage** | 🏛 **`chardonnay B` と `pinot blanc B`**（`Les vins blancs sont issus des cépages chardonnay B et pinot blanc B.`） |
| **赤の cépage** | 主要品種 `pinot noir N`／補助品種 `chardonnay B` `pinot blanc B` `pinot gris G`（区画ごとに合計 15 % まで、混植のみ） |
| **1er Cru 区画の承認** | **INAO 全国委員会 1977-02-09/10 および 1978-11-02/03 の会合** |
| **植栽密度（法定下限）** | 🏛 **9,000 pieds/ha 以上。畝間 ≤ 1.25 m、株間 ≥ 0.50 m** |
| **収量（1er Cru・白）** | 🏛 **55 hl/ha**（butoir **62 hl/ha**）／村名白は 57 hl/ha（butoir 64 hl/ha） |
| **最低天然アルコール（1er Cru・白）** | 🏛 **11.5 % vol.**（果汁糖度 187 g/L 以上） |
| **熟成 / 販売** | 🏛 **収穫翌年 6/15 まで熟成／消費者向け販売は収穫翌年 7/1 以降** |

🏛 **1er Cru climat 一覧に実在を確認した名（抜粋・法令表記のまま）**: `Les Grands Clos` / `La Boudriotte` / `Abbaye de Morgeot` / `Morgeot (en partie)` / `La Chapelle (en partie)` / `Bois de Chassagne` / `Les Embazées` / `La Romanée` / `En Virondot` / `Les Baudines` / `La Grande Montagne` / `Les Grandes Ruchottes` / `La Roquemaure` / `Champs Jendreau` / `Les Chaumes` / `Les Fairendes` / `Les Petites Fairendes` / `En Cailleret` / `Les Champs gain` / `Tonton Marcel` / `Vigne Blanche` / `Ez Crottes` / `Guerchère` / `Tête du Clos` / `Les Petits Clos`。
🔴 **メニューは畑名を刷っていないため、この一覧との突合は行えない。**→ `❓` Open Questions 4

⚠️ **`Alex Moreau` の所有区画・面積・樹齢は、本調査で一つも確定していない。上表は AOC の法的枠であって、この造り手の畑ではない。**

---

## Farming

🔴 **この節は 3 つの公的登録簿だけで構成されている。造り手の実践については何も主張しない。**
🔴 **`CDX-138` に従い、認証を「生産者レベルの真偽値」として扱わない。以下はすべて 機関 × 期間 × scope × 法人 の 4 軸で書いてある。**

### 🏛 ① Agence Bio 事業者レジストリ（`opendata.agencebio.org`）

| 照会（**同一パラメータ `siret=`**） | 対象 | 結果 |
|---|---|---|
| `siret=42007516000028` | `ALEX MOREAU` siège（2019-07-31 以降） | 🔴 **`nbTotal: 0`** |
| `siret=42007516000010` | `ALEX MOREAU` 旧 établissement（1998–2019） | 🔴 **`nbTotal: 0`** |
| `siret=44332804200025` | `BERNARD MOREAU ET SES FILS` siège（2021–2023） | 🔴 **`nbTotal: 0`** |
| `siret=44332804200017` | 同 旧 établissement（2002–2021） | 🔴 **`nbTotal: 0`** |
| ✅ **陽性対照（同一パラメータ `siret=`）** | `88323582200029`（`BENOIT MOREAU`） | 🔴 **`nbTotal: 1`。生存。** |

🔴 **`CDX-137` に従い、siège だけでなく登記が挙げる `nombre_etablissements` 分の SIRET をすべて引いた（`ALEX MOREAU` は 2、`BERNARD MOREAU ET SES FILS` は 2）。**
🔴 **`CDX-137` の逆の罠（`departement=` で取った対照で `siret=` の不在を支えること）も避けた。上の対照は `siret=` である。**

**追加照会（別パラメータ・独自の対照つき）**: `departements=21&nom=MOREAU` → **`nbTotal: 2`**。
- `numeroBio 29334` **`MOREAU Benoit`**／SIRET `88323582200029`／CHASSAGNE-MONTRACHET／`datePremierEngagement 2021-06-01`／**Ecocert France `FR-BIO-01`**／`etatCertification: ENGAGEE`
- `numeroBio 26136` **`L'ARLESIENNE MOREAU Benoit`**／SIRET `89409379800029`／CHASSAGNE-MONTRACHET／`datePremierEngagement 2021-04-21`

🔴🔴 **Chassagne-Montrachet の Agence Bio 登録 Moreau は 2 件あり、その 2 件とも `Benoît Moreau` の法人である。`Alex Moreau` は無い。**

### 🏛 ② `recherche-entreprises` の `complements.est_bio`

| SIREN | 法人 | `est_bio` |
|---|---|---|
| `420075160` | **ALEX MOREAU** | 🔴 **`false`** |
| `443328042` | BERNARD MOREAU ET SES FILS | 🔴 **`false`** |
| `883235822` | BENOIT MOREAU | 🔴 **`true`** |

### 🏛 ③ HVE — `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`（data.gouv、`au 01/06/2025`、CSV 3,240,226 B）

🔴 **`CDX-98` に従い、`grep` せず Python で明示 decode（`utf-8-sig` は position 43 の `0xE9` で失敗 → `latin-1`）し、`csv.DictReader`（delimiter `;`）で読んだ。実測 25,329 行。**

| 照会 | 結果 |
|---|---|
| ✅ **陽性対照 `SAS T.P.A.`**（`LEFLAIVE` は死んでいる） | 🔴 **1 行。生存。**`21 RUE EUGENE SPULLER / 21200 BEAUNE / COTE-D'OR / Viticulture / 認証日 29/03/2024` |
| `Nom ou Raison sociale` に `MOREAU`（全国） | 39 行。**うち Département `COTE-D'OR` は 0 行。** |
| `Code Postal == 21190` | **22 行。**うち Commune が `CHASSAGNE-MONTRACHET` は **2 行**（`SAS DOMAINE BACHELET-RAMONET` 22/05/2025・`SARL BADER-MIMEUR` 18/01/2024）。**`ALEX MOREAU` も `BERNARD MOREAU` も `BENOIT MOREAU` も無い。** |

⚠️ **この不在は `2025-06-01` 時点のスナップショットに対するものである。それ以前・それ以降については何も言えない（`CDX-138`）。**

### 🔴 結論（この節が主張できる最大値）

🔴 **3 つの独立した公的登録簿が一致して、`ALEX MOREAU`（SIREN `420075160`）に有機認証・HVE 認証を記録していない。陽性対照は 3 経路とも生存している。**
⚠️🔴 **これは「有機的な栽培をしていない」ことの証明ではない。認証は opt-in であり、登録の不在は実践の不在を意味しない。実践については本書は何も主張しない。**
🔴🔴 **そして最も重要なのは、この村の「Moreau」で有機認証を持つのは `Benoît Moreau` の側だという事実である。ソムリエが「シャサーニュのモローはオーガニック」と言えば、それは別の造り手のことになる。** → §Staff Notes ⚠️ ⑥

⚠️ **🏢 Demeter / Biodyvin は照会していない。**`CDX-123` により、opt-in 名簿の不在は signal ではなく、Biodyvin のアーカイブ名簿は 2018 年以降 名前を持たない（陽性対照が 0 を返す）ため不在の証拠に使えない。

---

## Winemaking

🔴 **本調査は醸造について造り手の記述を一行も取得していない。**
**全房・圧搾・発酵容器・樽・新樽比率・バトナージュ・熟成月数・SO2・瓶詰め・分析値 —— いずれも主張しない。**

🏛 **法令が課す下限だけを、法令の言葉として記録する（造り手の実践ではない）。**
- 🏛 **熟成**: `« Les vins font l'objet d'un élevage au minimum jusqu'au 15 juin de l'année qui suit celle de la récolte. »` 熟成中の容器温度は **25 °C 以下**に管理されること。
- 🏛 **販売開始**: 収穫翌年 **7/1 以降**。
- 🏛 **1er Cru 白の最低天然アルコール**: **11.5 % vol.**（果汁糖度 187 g/L 以上）。
- 🏛 **瓶詰めロット**: 事業者は `registre des manipulations`（code rural D.644-36）と分析証明を管理機関の求めに応じ提示する義務。

⚠️ **上記は AOC の全生産者に等しく課される最低条件であって、`Alex Moreau` を特徴づける情報ではない。**

---

## Style

🔴 **本ドシエはスタイルについて一切主張しない。**
**造り手のテイスティングノートが存在せず（公式サイト未発見）、🏢 機関のノートも取得できていない。**
⚠️ **`CDX-140`: 機関・造り手いずれのテイスティングノートも、ヴィンテージをまたいで逐語的に再利用される。仮に第三者ノートが見つかっても 2023 のものとは限らない。**

---

## Important Cuvées

### 🔍 OBP 掲載分（THÉSEUS intake より・**全 2 本・両方 `unresolved` 0.0・両方白**）

| # | row_id | 印字（`classification_text`） | 畑名 | VT | 価格 | 🏛 法令上の整合 |
|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:c981cc1780` | **`Bourgogne`** | 🔴 **無し** | **2023** | **$180** | ✅ **AOC `Bourgogne`。**⚠️ 本 run では AOC Bourgogne の cahier des charges 本文を取得できていない（下記） |
| 2 | `obp-beverage-2026-08:7fb93732e8` | **`Chassagne-Montrachet Premier Cru`** | 🔴 **無し** | **2023** | **$440** | 🔴 **well-formed。**cahier des charges II（`climat 名 または premier cru または両方`）および IV-2°c（`premier cru sans nom du climat d'origine`）の**2 通りで許される** |

🔴 **2 本とも 2023 年産である。**🏛 **2023 年収穫の Chassagne-Montrachet は 2024-07-01 以降 消費者向け販売が可能であり、2026-08 のリスト掲載は法令と整合する。**
🔴 **AOC `Bourgogne` の販売開始日は本 run で確認できていない**（下記の理由）。⚠️ **ただし 2 本の価格差は $180 → $440（2.44 倍）であり、格の差と整合的である。**

⚠️ **AOC `Bourgogne` の cahier des charges を取得できなかった理由（新規・未採番の罠）**
**`extranet.inao.gouv.fr/fichier/PNOCDC-Bourgogne.pdf` は HTTP 200 / `application/pdf` / 241,758 B を返し、`file` も PDF と判定する。しかし本文は 2 ページ・抽出 2,263 字の `EXTRAIT DU CAHIER DES CHARGES`（2012-02-02 の PNO）であり、中身は `IV.-3° Aire de proximité immédiate` の **Rhône 県コミューン一覧だけ**である。**
🔴 **同じホスト・同じ命名規則の `PNOCDC-Chassagne-Montrachet.pdf` は 18 ページの完全な CDC（60,720 字）を返す。**
🔴🔴 **`PNOCDC-<AOC>.pdf` パターンは「その AOC の cahier des charges」を返すとは限らない。返るのは「その AOC について最後に走った PNO 文書」であり、それは全文のこともあれば 1 条項の抜粋のこともある。本文の対照語で中身を確かめない限り、`Bourgogne` の CDC を読んだつもりで Rhône のコミューン一覧を読むことになる。**
✅ **本書はこの罠に落ちなかった。**対照語 `BOURGOGNE` は 2 件ヒット（抽出は生きている）が、`Encépagement` `mise en marché` はいずれも **0 件** —— 「抽出が死んでいる」のではなく「その条項が文書に無い」ことを区別できた。

🔴🔴 **本調査では、この 2 本のいずれについても「造り手が何と呼んでいるか（キュヴェ名）」を確定できていない。**
🔴 **`Chassagne-Montrachet Premier Cru` の climat は `❓` である。**
**COLA（ラベル名義と表示を同時に決められる唯一の 🏛 経路）はチャレンジでブロックされ、造り手のサイトは導出できず、🏢 BIVB にフィシュが無い。**→ `❓` Open Questions 4 / 6

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① シャサーニュ＝モンラッシェの造り手。今夜の 2 本はどちらも白の 2023 年。**
「**シャサーニュ＝モンラッシェの造り手**です。**今夜は 2 本、どちらも白の 2023 年**で、**広域のブルゴーニュ**と、**村のプルミエ・クリュ**という組み立てです。」

**② 同じリストの『ベルナール・モロー・エ・フィス』とは、メニュー上も登記上も別の名義である。**
「**同じページに『ベルナール・モロー・エ・フィス』もございますが、リストは 2 つを別の造り手として載せています。**
**フランスの商業登記でも、この 2 つは別の登録番号を持つ別法人です。**
**それ以上の関係については、こちらから確かなことは申し上げられません。**」

**③ プルミエ・クリュに畑名が刷られていないのは、間違いではない。**
「**シャサーニュ＝モンラッシェの法令は、『畑名』と『プルミエ・クリュ』のどちらか一方だけを名乗ることを認めています。**
**ですので『畑名なしのプルミエ・クリュ』は正しい表記です。**
**ただし、どの畑のものかは、こちらでは確認できておりません。**」

### 追加で使える一手

- **格の説明**: 「**プルミエ・クリュの区画は、1977 年 2 月と 1978 年 11 月に INAO の全国委員会が承認したもの**です。**AOC シャサーニュ＝モンラッシェ自体は 1937 年 7 月の政令で認められています。**」
- **範囲の話に逃がす**: 「**AOC シャサーニュ＝モンラッシェは白でも赤でも造れます**が、**産地はコート・ドール県のシャサーニュ＝モンラッシェ村と、ソーヌ・エ・ロワール県のルミニー村の 2 つ**にまたがります。**白はシャルドネとピノ・ブランです。**」
- **2023 年について**: 「**2023 年産は、法令上は 2024 年 7 月 1 日以降に販売できるようになったものです。**（**熟成は最低でも 2024 年 6 月 15 日まで**と決められています。）」
- **価格差の説明**: 「**$180 の広域ブルゴーニュと、$440 のプルミエ・クリュ**。**同じ造り手・同じ年で、格だけが違う 2 本**です。」

### ⚠️ 言ってはいけないこと（**一次資料の裏が無い／出典が沈黙している**）

1. 🔴🔴 **「アレックス・モローはベルナール・モローの息子だ」と言わない。**
   **登記に親子関係の記載は無い。**確認できているのは、**`ALEX MOREAU`（SIREN `420075160`）と `BERNARD MOREAU ET SES FILS`（SIREN `443328042`）の gérant が同一人物（`MOREAU ALEXANDRE PIERRE`・生 1975-09）である**という点だけである。
2. 🔴🔴 **「ドメーヌ・ベルナール・モローがアレックス・モローに改名した」と言わない。**
   **2 つの法人は 1998 年から 2023 年まで並存しており、改称の記録を本調査は取得していない。**
3. 🔴🔴 **「兄弟でドメーヌを分割した」と言わない。**
   **`BENOIT MOREAU`（SIREN `883235822`）は登記上まったく別の法人・別の住所（`ZAC du Pré Fleury, 5 rue Aligoté`）であり、`Alexandre` との血縁を述べる一次資料を本調査は持っていない。**
4. 🔴 **創業年・面積・区画数・年産・樹齢を言わない。**
   **`1998-09-01` は「法人の設立日」であって「ドメーヌの創業年」ではない。**⚠️ **`MARCEL MOREAU` の登記が `1900-01-01` 設立と刷っているが、これは INSEE の既定値である。**
5. 🔴🔴 **「このプルミエ・クリュは○○という畑だ」と言わない。**
   **メニューに畑名は無く、本調査でも特定できていない。**
   ⚠️ **さらに法令上、畑名なしの `premier cru` には「複数プルミエ・クリュの混醸」と「モンラッシェ／バタール／クリオ・バタールからの格下げ」の 2 通りがありうる。どちらかを推測して語ってはならない。**
6. 🔴🔴 **「オーガニック」「ビオ」「ビオディナミ」と言わない。**
   **Agence Bio（4 SIRET すべて 0・陽性対照生存）、`recherche-entreprises` の `est_bio: false`、HVE annuaire（2025-06-01 版・陽性対照生存）—— 3 つの登録簿が一致して記録を持たない。**
   🔴 **とりわけ危険なのは、同じ村の `Benoît Moreau` が Ecocert の有機登録（`numeroBio 29334`・2021-06-01 engagement）を持っていることである。「シャサーニュのモローはオーガニック」は別人の話になる。**
   （**登録が無いことは実践していないことの証明ではない。実践については何も言わない。**）
7. 🔴 **醸造（樽・新樽比率・熟成期間・バトナージュ・全房）を語らない。** **一次資料が一つも無い。**
8. 🔴 **テイスティングノートを造り手の言葉として語らない。** **公式の記述が一行も無い。**
9. 🔴 **第三者点数を言わない。**
10. ⚠️ **`alexmoreau.fr` / `bernardmoreau.fr` を「造り手のサイト」として案内しない。**
    **前者は `Alex Moreau - Communication tous supports`（グラフィックデザイナー／Web 開発者。現在は名前解決しない）、後者は `Les Oiseaux Jardiniers`（本文 59 字の殻。2004 年の実体は建築設計事務所）である。**
11. ⚠️ **「輸入元/公式サイトに載っている」と言わない。** **本調査は造り手の公式サイトを一つも確認していない。**
12. ⚠️ **「2023 年はまだリリースされていない」と言わない。** 🏛 **法令上は 2024-07-01 以降 販売可能である。**

---

## Akio's Insight

---

## Canonical Conflict

🔴 **3 件を escalate する。いずれも本書では実行していない。**

### `C-1` — 🔴🔴 `Alex Moreau` が `Bernard Moreau et Fils` に吸収される危険（`CDX-87` の生きた形）

① **canonical ID**: `moreau-bourgogne-blanc-2020`（`producer: "Bernard Moreau et Fils"`）。**`Alex Moreau` 側の canonical レコードは存在しない（0 件）。**
② **なぜ衝突に見えるか**: 🔍 **OBP は同じ `FRANCE | WHITE > BURGUNDY` 節に `Alex Moreau` の `Bourgogne` 2023（$180）と `Bernard Moreau & Fils` の `Bourgogne` 2020（$200）を別 producer heading で刷っている。canonical はそのうち 1 件しか持たない。**生産者名の差は先頭の名前だけであり、appellation（`Bourgogne` 白）も commune も一致する。**ヴィンテージだけが 2023 と 2020 で違う。**
③ **証拠**: 🏛 **SIREN `420075160`（`ALEX MOREAU`・NAF `01.21Z`・活動中）と SIREN `443328042`（`BERNARD MOREAU ET SES FILS`・NAF `46.34Z`・2023-05-02 閉鎖）は別法人。**🏛 **enseigne `BERNARD MOREAU ET FILS` は後者にのみ付き、前者は enseigne を持たない。**🔍 **canonical 928 レコード全文走査で `alex moreau` は 0 ヒット。**
④ **OBP への影響**: 🔴 **matcher がヴィンテージ許容幅を広げるか producer 名を部分一致にした瞬間、`Alex Moreau` の 2 行が `Bernard Moreau et Fils` に `exact` として吸い込まれる。**`CDX-87` が実際に起こしたのは `Leroy` → `Domaine Leroy` の黙った選択であり、本件はそれより名前が近い。
⑤ **推奨（未実行）**: **`Alex Moreau` を独立した producer として登録し、`Bernard Moreau et Fils` の alias に `Moreau` 単独・`Moreau et Fils`・`Alex Moreau` のいずれも入れないこと。**⚠️ **登録前に Open Questions 1（2023 のラベル名義）を解くこと。**
⑥ **Confidence**: 🔴 **High**（登記 2 件・canonical 実測・OBP 実測が一致）

### `C-2` — ⚠️ `moreau-bourgogne-blanc-2020` の説明文が、登記が示す状態と食い違う（`CDX-146` 型・軽度）

① **canonical ID**: `moreau-bourgogne-blanc-2020`
② **なぜ衝突に見えるか**: `description_en` が現在形で `« Bernard Moreau et Fils is a respected family estate in Chassagne-Montrachet, Bernard farming alongside his sons. »` と書く。
③ **証拠**: 🏛 **enseigne `BERNARD MOREAU ET FILS` を持つ SIREN `443328042` は `2023-05-02` に消滅しており、その時点の登記上の gérant は `MOREAU ALEXANDRE PIERRE` であって `Bernard` ではない。**また同法人の NAF は `46.34Z`（飲料卸）であって `01.21Z`（栽培）ではない。
⚠️ **ただし本書は「この記述が誤りだ」とは言わない。**「family estate」「Bernard farming alongside his sons」は登記が肯定も否定もしない語であり、**登記が述べるのは法人の状態のみである。**（`CDX-146` が想定する「別の生産者のキュヴェを描いている」型ではない。**appellation `Bourgogne`・色 `Blanc`・vintage 2020 はレコード自身と整合している。**）
④ **OBP への影響**: 低。**2020 年産の紐付けそのものは妥当**（当該法人は 2020 年時点で活動中）。**ただしソムリエがこの英文をそのまま読み上げると、2026 年現在の実態と食い違う可能性がある。**
⑤ **推奨（未実行）**: **記述を過去形／ヴィンテージ時点の記述に改めるか、`confidence_note` を付す。**⚠️ **`Bernard Moreau et Fils` のドシエ担当者に引き渡すべき事項であり、本書の担当範囲外。**
⑥ **Confidence**: **Medium**（登記事実は High だが、prose の当否判断には造り手の一次資料が要る）

### `C-3` — ⚠️ `Moreau` を正規化キー／alias にしてはならない

① **canonical ID**: 該当なし（将来のリスク）
② **なぜ衝突に見えるか**: 🔍 **canonical には `Bernard Moreau et Fils` が既にあり、`Marie-Courtin` の説明文には `Dominique Moreau-Courtin`（Champagne・Polisot）が現れる。**🏛 **実世界の Chassagne-Montrachet には少なくとも `ALEX MOREAU` `BENOIT MOREAU` `BERNARD MOREAU` `BERNARD MOREAU ET SES FILS` `MARCEL MOREAU` の 5 法人が登記されている。**🏢 **BIVB ディレクトリには Moreau 姓の生産者が別に 6 軒（Chablis 3・Santenay・Givry・Saint-Martin-sous-Montaigu）ある。**
③ **証拠**: 上記すべて実測。
④ **OBP への影響**: 🔴 **`Moreau` 単独を alias にすると、Chablis の `Christian Moreau` / `Louis Moreau` / `Moreau-Naudet`、Santenay の `David Moreau`、Champagne の `Moreau-Courtin` と衝突する。**
⑤ **推奨（未実行）**: **`Moreau` 単独を alias / 正規化キーにしない。**`Caroline Morey` のドシエが記録した `P-1`（`Morey` 単独禁止）と同種の措置。
⑥ **Confidence**: **High**

---

## Sources

🔴 **`✅`（造り手自身の一次資料）は 0 件。以下はすべて 🏛 公的登記・法令、または 🏢 機関。**

| 資料 | 発行者 | 実測 | 取得した情報 |
|---|---|---|---|
| 🏛 `recherche-entreprises.api.gouv.fr/search?q=moreau&code_postal=21190` | DINUM / INSEE-RNE | `total_results: 26` | 21190 の Moreau 系 5 法人の特定 |
| 🏛 同 `q=420075160` / `q=alex moreau chassagne&limite_matching_etablissements=100` | 同 | — | `ALEX MOREAU` の SIREN・NAF・設立・`date_fermeture: None`・gérant・TVA・**2 SIRET 全件** |
| 🏛 同 `q=bernard moreau et ses fils` / `q=443328042` | 同 | — | **`date_fermeture: 2023-05-02`**（`CDX-141` に従い一件レコードから）・**2 SIRET 全件**・同一 gérant |
| 🏛 同 `q=benoit moreau chassagne` / `q=883235822` / `q=307679845` / `q=307888123` | 同 | — | `BENOIT MOREAU`（`est_bio: true`）・`MARCEL MOREAU`（siège `date_fermeture 1994-06-08`）・`BERNARD MOREAU`（`date_fermeture 2019-06-30`） |
| 🏛 `api-avis-situation-sirene.insee.fr/identification/pdf/42007516000028` | **INSEE** | **181,234 B PDF** | **Dénomination `ALEX MOREAU`／enseigne 欄なし**／`5499` SARL／`01.21Z`／active depuis 01/09/1998 |
| 🏛 同 `/44332804200025` | INSEE | **190,324 B PDF** | 🔴 **`Enseigne: BERNARD MOREAU ET FILS`**／`46.34Z`／`Entreprise cessée depuis le 02/05/2023` |
| 🏛 同 `/42007516000010`・`/44332804200017` | INSEE | 181,224 B・182,573 B | 旧 établissement（3 route de Chagny）の開閉日 |
| 🏛 `extranet.inao.gouv.fr/fichier/PNOCDC-Chassagne-Montrachet.pdf` | **INAO / 農業省** | **500,694 B**・md5 `be11beb8c54ba15ade4c535f2d8bc5ea`・`pdftotext -layout` 60,720 字 | **AOC 定義・1937 政令・cépage・1er Cru 承認（1977/1978）・`premier cru` 単独表示の適法性・IV-2°c の畑名なし条項・climat 一覧・植栽密度・収量・熟成/販売開始日** |
| ⚠️ 🏛 `extranet.inao.gouv.fr/fichier/PNOCDC-Bourgogne.pdf` | INAO | **241,758 B**・抽出 **2,263 字**・2 頁 | 🔴 **AOC Bourgogne の CDC ではなく `IV.-3° Aire de proximité immédiate` の Rhône 県一覧のみ。使用していない。** |
| 🏛 `opendata.agencebio.org/api/gouv/operateurs/?siret=…` ×5 | **Agence Bio** | 0/0/0/0 ＋ **陽性対照 1** | 有機登録の不在（4 SIRET）と `BENOIT MOREAU` の存在 |
| 🏛 同 `?departements=21&nom=MOREAU` | Agence Bio | `nbTotal: 2` | Chassagne の Moreau 有機登録は Benoît の 2 法人のみ |
| 🏛 HVE `annuaire-des-exploitations-hve-juin-2025.csv` (static.data.gouv.fr) | 農業省 / data.gouv | **3,240,226 B**・**25,329 行**（latin-1・`csv.DictReader`・delimiter `;`） | **陽性対照 `SAS T.P.A.` 生存**／`MOREAU` 39 行中 Côte-d'Or 0 行／CP 21190 は 22 行 |
| 🏢 `vins-bourgogne.fr` 生産者ディレクトリ（`comp_id=1406&action=viewResultats` に POST） | **BIVB** | `nom=MOREAU` → 6 フィシュ／**陽性対照 `nom=MOREY` → 2 フィシュ（生存）** | 🔴 **`Alex Moreau` のフィシュは存在しない** |
| 📄 `web.archive.org/cdx` × 10 ドメイン ＋ `…id_/https://alexmoreau.fr/`（2019-02-20・22,550 B） | Internet Archive | 313 / 50 / 他 8 本 0 | 🔴 **名前順列候補 2 本の正体が別事業者であることの確認**（使用は「別人である」証明のみ） |

**🔴 ブロックされた／使用しなかった資料（記録として残す）**
- 🔴 **🏛 TTB COLA `ttbonline.gov/colasonline/publicSearchColasBasic.do`** — **HTTP 200 / 51,842 B だが本文に `Your support ID is:` が 2 回。チャレンジ本文であり検索は一度も実行できていない。**→ **不在は報告しない**（`CDX-111`）。
- 🔴 **`annuaire-entreprises.data.gouv.fr/entreprise/…-420075160`（2 slug）** — **HTTP 200 / 212 B / md5 `3149679e672590711c96f03330be1f86` / 本文 1 字。2 つの異なる slug が同一バイト。本文を読めていない。**
- 🔴 **`inao.gouv.fr/produit/6122`** — **HTTP 404 が 49,786 B の HTML として返る**（`CDX-145` の再現。同 CDX が記録した 49,833 B とほぼ同サイズ）。
- 🔴 **`alexmoreau.fr` / `bernardmoreau.fr`** — **いずれも別事業者。造り手の資料としては使用していない。**
- 🚫 **小売・輸入元・アグリゲータ・ブログ** — 検索結果に多数現れたが、**一件も使用していない**（`official_sources_only`）。

**canonical / OBP（🔍 THÉSEUS DB。読み取りのみ・無変更）**
🔴 **canonical 生産者レコード: 存在しない**（928 レコード・383 生産者を全文走査 → `alex moreau` 0 件）／canonical キュヴェ **0 件**／OBP **2 本**（両方 `unresolved` 0.0・両方 `FRANCE | WHITE > BURGUNDY`・両方 2023）。
🔍 **`CDX-135` の点検**: canonical には `source_section` フィールドが**1 レコードも存在しない**（実測 0/928）。したがって「キュヴェ名が `source_section` に繰り上がる」機構は本件に適用されない。**`classification` も走査した**（`Chassagne-Montrachet Premier Cru` を持つのは `ramonet-boudriotte-2020` と `chantereves-morgeots-2020` の 2 件で、いずれも別生産者・別ヴィンテージ）。
🔍 **`CDX-136` の点検**: 🔴 **2 行は「同じ理由」で `unresolved` である。**どちらも「実在するのに取りこぼした」型ではなく、**両方とも canonical に真に不在**である。（`Bourgogne` 2023 は `moreau-bourgogne-blanc-2020` と appellation・色は一致するが、**生産者も vintage も違う**。同レコードは既に OBP の別行 `317e09878b` に `exact` で割り当てられている。）

---

## Confidence

| 節 | % | Confidence | 理由 |
|---|---|---|---|
| **Identity** | **95%** | **High** | 🏛 SIREN・4 SIRET・NAF・法形態・設立日・状態・gérant・TVA・enseigne の有無まで INSEE 本文で確定 |
| **Overview** | **80%** | **Medium-High** | 確定した 4 系統を明示し、確定していない領域を明示している |
| **History** | **60%** | **Medium** | 🏛 登記の日付 11 件を時系列で確定。⚠️ **造り手が語った沿革は 0 行**。血縁・承継は主張しない |
| **Location** | **90%** | **High** | commune・住所 2 件・INSEE 座標・AOC の法的定義（範囲・cépage・密度・収量・熟成/販売）・climat 一覧。❓ **区画・面積は 0** |
| **Farming** | **65%** | **Medium** | 🏛 **3 登録簿 × 陽性対照 3 本すべて生存**。不在は有効。⚠️ **実践については 0**。`Benoît Moreau` との判別が最大の価値 |
| **Winemaking** | **15%** | 🔴 **Low** | 🏛 **法令の下限のみ**。造り手の実践は 0 |
| **Style** | **0%** | 🔴 **None** | 一行も無い |
| **Important Cuvées** | **70%** | **Medium** | 🏛 2 行の格を法令と突合し、`premier cru` 単独表示の適法性と 2023 の販売可能性を確定。❓ **climat とキュヴェ名は未確定** |
| **Staff Notes** | **90%** | **High** | 芯 3 点 ＋ ⚠️ 12 項目。**⚠️ の 1・2・3・5・6 が本ドシエの実質** |
| **Canonical Conflict** | **95%** | **High** | 3 件・6 フィールド完備 |
| 🔴 **総合** | 🔴 **72%** | **Medium-High** | **reached_70: YES** |

🔴 **バー（「ソムリエがフロアで嘘を言わずに語れる」）は超えた。ただし超え方が特殊である ——**
**本ドシエの価値の大半は「語れること」ではなく「語ってはいけないことを、公的登記の根拠つきで確定したこと」にある。**
**`Alex Moreau` は、一文字違いの `Bernard Moreau & Fils`（同じメニュー・同じ節・同じアペラシオン）と、有機認証を持つ `Benoît Moreau`（同じ村・同じ郵便番号）に挟まれている。この 3 者を取り違えないことが、このリストで最も価値のある一点である。**

⚠️ **`Winemaking` 15% ／ `Style` 0% は、埋めていない。**
**`D-2026-08-08-14`（Brochet が `Winemaking` `Style` 各 5% で 72% を通した）に従い、一般論で水増ししていない。**
🔴 **不足はすべて「造り手の署名層が 1 行も回収できなかった」ことに由来する。輸入元のテクニカルシートが最短の解決路である。**

---

## Open Questions

1. 🔴🔴 **2023 年産のボトルには、どの名義が刷られているか。**
   🏛 **`ALEX MOREAU`（SIREN `420075160`）は 2023 年に活動中、`BERNARD MOREAU ET SES FILS`（SIREN `443328042`・enseigne `BERNARD MOREAU ET FILS`）は 2023-05-02 に消滅している。**
   **メニューが `Alex Moreau` と刷ることは登記と整合するが、ラベル実物を確認していない。**
   → **🏛 TTB COLA が使えれば一度に解ける。本 run ではチャレンジでブロックされた。**
2. 🔴 **2023 年産を瓶詰め・出荷した法人はどれか。**
   ⚠️ **NAF は統計上の分類にすぎず（INSEE avis 本文の明示的警告）、`01.21Z` の法人が瓶詰めしないとは言えない。登記からは決まらない。**
3. 🔴🔴 **`annuaire-entreprises.data.gouv.fr` が SIREN `420075160` に `domaine-bernard-moreau-et-fils` を含む slug を付けているのは、INPI-RNE 側に `nom commercial` として登録があるからか、それとも統合表示の誤りか。**
   **本体ページは 212 B の JS シェルで本文を読めず、`recherche-entreprises` API は `liste_enseignes: null` を返し、INSEE avis は enseigne 欄を持たない。**
   → **INPI-RNE の直接照会（要認証）が必要。**🔴 **本ドシエの中心的な問いに直結するため、優先度が高い。**
4. 🔴 **`Chassagne-Montrachet Premier Cru` 2023 の climat は何か。**
   **メニューは畑名を刷らず、法令は畑名なしを 2 通りで許している（1er Cru の混醸／グラン・クリュ区画からの格下げ）。**
   → **輸入元テクニカルシートまたは COLA。**
5. ⚠️ **取得した cahier des charges は `Version n° 2.2 du 15/09/2010` の PNO 文書である。2023 年収穫を支配した homologué 版と本書の引用箇所が同一であることは証明していない。**
   （引用した II・IV-2°c・IX-5°a には新旧併記も取り消し線も無いが、それは十分条件ではない。）
6. 🔴 **AOC `Bourgogne` の cahier des charges 本文を取得できていない。**
   **`PNOCDC-Bourgogne.pdf` は 2 頁の抜粋（Rhône コミューン一覧）だった。**→ **BO-Agri バンドルまたは eAmbrosia 経由の再取得が要る。**
7. 🔴 **`Alex Moreau` の公式サイトは存在するか。**
   **許された 3 経路すべてが閉じた（🏢 BIVB にフィシュ無し → 外部リンクもメールドメインも無い／候補ドメイン不在で RDAP 起動不能）。**
   → **輸入元への照会が最短。**
8. ⚠️ **`Alexandre Pierre Moreau`（生 1975-09）と `Benoît Jean-Baptiste Moreau`（生 1980-03）の関係。**
   **登記は 2 人が別法人の代表であることしか述べない。**→ **一次資料が出るまで語らない。**
9. 🔴 **区画・面積・樹齢・年産は 1 件も確定していない。**
10. 🔴 **`Alex Moreau` を canonical に登録する際、`Moreau` 単独を alias にしてはならない**（§Canonical Conflict `C-3`）。**登録は canonical への書き込みであり、本書では行っていない。**
