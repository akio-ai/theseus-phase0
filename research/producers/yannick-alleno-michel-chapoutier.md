# Yannick Alléno & Michel Chapoutier

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に本生産者のレコードは実測 0 件。**下記 5-locus 走査を自分で実行した結果であり、intake の `proposed_canonical_producer: null` を根拠にしていない。
> 🔍 canonical の `producer` 異なり数は実測 **383**。⚠️ 384 は引用しない（`CDX-69`）。⚠️ intake `evidence` が刷る「canonical 384 生産者」の文言も引用しない。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`alleno-chapoutier.com`） ／ `📄` **Internet Archive から復元した同一ドメインの旧版**（`alleno-chapoutier.com` / `chapoutier.com`） ／ `🏛` **公的登記・法令**（`recherche-entreprises`/SIRENE・`geo.api.gouv.fr`・`cadastre.data.gouv.fr`・`api-adresse.data.gouv.fr`・INAO・BO-AGRI・Agence Bio opendata・TTB COLA） ／ `🏢` **機関発行者**（Ecocert 証明書ポータル・Demeter France・Biodyvin） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:2be46dd8eb` | `FRANCE \| RED > RHÔNE` | `'Croix de Chabot,' Saint-Joseph` | 2022 | $125 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔍 **intake 実測値（プロンプトではなくファイルから取得）**: `source_producer_raw = "Yannick Alléno & Michel Chapoutier"` ／ `proposed_canonical_producer = null` ／ `proposed_canonical_producer_id = null` ／ `_parts.label = "Croix de Chabot"` ／ `_collision_risk = "LOW"`。
>
> ---
>
> 🔴 **【手順 0-a】canonical 5-locus 走査（GAP か取り落としかの決着）**
>
> **まず locus の PRESENCE を測る**（存在しない locus の 0 は情報を持たないため）。
>
> | locus | 非 null / 非空のレコード数（/928） |
> |---|---|
> | `producer` | **928** |
> | `name` | **928** |
> | `classification` | **856** |
> | `description` | **854** |
> | `tags` | **928** |
>
> **走査結果**（`unicodedata` で NFD 分解 → 結合記号除去 → lowercase。ダイアクリティカル・ハイフン・語順すべて変化させた）
>
> | 検索語 | `producer` | `name` | `classification` | `description` | `tags` | **全レコード全文** |
> |---|---|---|---|---|---|---|
> | `chabot` | 0 | 0 | 0 | 0 | 0 | **0** |
> | `croix de chabot` | 0 | 0 | 0 | 0 | 0 | **0** |
> | `alleno`（`Alléno` を畳んだ形） | 0 | 0 | 0 | 0 | 0 | **0** |
> | `chapoutier` | 0 | 0 | 0 | 0 | 0 | **1** |
> | `saint-joseph` | 0 | 6 | 6 | 0 | 3 | **6** |
>
> 🔴 **`chapoutier` の全文 1 件はフィールド分解で否定される。**唯一のヒットは `chevillard-mondeuse-2021`（`producer = "Domaine de Chevillard"`）の **`description_en` と `obp_note_en`** にある **修業歴の散文**（"Trained at Chapoutier, Jaboulet, and Jasper Hill"）であり、当該レコードの `producer` は本生産者ではない。⚠️ **「散文ヒットは自動的に偽」ではないという訂正に従い、ヒットレコードの `producer` を 1 件ずつ読んで判定した**（`CDX-196` の型）。
>
> 🔴 **二人名の連言なので、両者を別々にも走査した。**`alleno` 単独 = **0**、`chapoutier` 単独 = **1（上記の他生産者散文）**、連言 = **0**。**canonical はどちらのパートナー名義でもこのワインを保持していない。**
>
> 🔍 **参考：canonical の Saint-Joseph 6 件**は `Pierre Gonon` ×2 / `Domaine Jean-Louis Chave` ×3 / `Jean-Louis Chave Sélections` ×1 であり、**本生産者は含まれない。**
>
> ✅ **結論：GAP（canonical 未収載）。matcher の取り落としではない。**matcher の `unresolved` は正しい。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`）**
>
> | ドメイン | ユニーク URL | 日付幅 | 年別（抜粋） | 当該キュヴェの URL |
> |---|---|---|---|---|
> | `alleno-chapoutier.com` | **159**（`limit=20000`・上限未達＝真の値） | **2015-01-30 → 2025-01-26** | 2015:26 2016:74 2017:19 2018:4 2019:20 2025:16 | ✅ 有り（下記） |
> | `chapoutier.com` | **104,782**（`limit=200000`） | **1998-02-12 → 2026-02-18** | — | **`croix-de-chabot` を含む URL 68 本** |
> | `croixdechabot.com` | **0 行**（CDX 応答 3 B） | — | — | 無し |
>
> 🔴 **`CDX-192` の truncation を実際に踏んだ。**`chapoutier.com` を `limit=20000` で引くと **ちょうど 20,000 行**が返る。**これは件数ではなく打ち切りである。**`limit=200000` に上げて再取得した実測値が **104,782**。⚠️ **本書が引用するのは 104,782 のみ。**
>
> 🔍 **`chapoutier.com` の `croix-de-chabot` URL 68 本の内訳**（📄 層の在庫）
> - 旧 URL 体系: `…/saint-joseph-rouge,croix-de-chabot-2012,vin,257.html`（2015-03-07 捕捉）、`…/saint-joseph-rouge,croix-de-chabot-alleno-et-chapoutier,vin,257.html`（2016–2018）、白は `…,396.html`。
> - 新 URL 体系: `/fr/boutique/croix-de-chabot/<millésime>/158`（赤）・`/159`（白）。**捕捉されたミレジム: 2016, 2017, 2018, 2019, 2020, 2021。**
> - 🔴 **OBP のヴィンテージ 2022 の商品ページは Archive に捕捉されていない。**加えて `croix-de-chabot/2022/158` は **live で HTTP 403**（下記）。**したがって 2022 ヴィンテージ固有の造り手記述は本書では回収できていない。**
> - 🔍 同一体系に **`couronne-de-chabot`**（2013–2021）が併存する。**別キュヴェである。**
>
> 🔍 **`CDX-45` の判定（辞退 0 本・コスト 0）**
> ✅ `alleno-chapoutier.com/robots.txt` は **24 B・`text/plain`**、本文に `User-agent: *` を確認（`CDX-156` の SPA 殻型でも、カスタム 404 型でもない）。**`Disallow:`（空）＝ 何も禁じていない。**
> ✅ `chapoutier.com/robots.txt` は **345 B**、`User-agent: *` を確認。禁止は `/login.html` `/password_forgotten.html` `/shopping_cart.html` `?order=` のみで、**本書が読んだ商品ページ経路は禁止されていない。**
> 🔴 **にもかかわらず `chapoutier.com` の live ページは `403`（`/fr/mentions-legales` 5,487 B・`/fr/boutique/croix-de-chabot/2022/158` 5,581 B）。**これは **robots による辞退ではなく bot 遮断**である。**辞退した URL は 0 本。**失われた被覆は「2022 ヴィンテージの Chapoutier 側商品ページ」だが、**同キュヴェの記述は `alleno-chapoutier.com` に無制限で在り、しかも 2022 年窓でバイト同一である**（下記 md5 対照）→ **実測コストはほぼ 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 「文字列がそれらしい」で採用していない**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 機関の外部リンク | 🏢 Ecocert 証明書ポータル・🏛 Agence Bio・🏢 Demeter France のいずれも **ウェブサイト URL を publish していない。** | **不成立** |
> | ② 機関フィシュ本文のメールドメイン | 上記 3 機関のフィシュ本文に **メールアドレスの記載なし。** | **不成立** |
> | ③ **印字された SIRET/TVA・住所と SIRENE の一致** | ✅ `alleno-chapoutier.com/mentions-legales` 本文: **`Chapoutier S.A. / 18 avenue du Docteur Paul Durand / 26600 Tain l'Hermitage / SA au capital de 4 749 250 euros / RCS Romans : B 435 580 477 00014`**。🏛 SIRENE: **SIREN `435580477` = `M CHAPOUTIER`／siège SIRET `43558047700014`／`18 AVENUE DU DOCTEUR PAUL DURAND 26600 TAIN-L'HERMITAGE`。印字 14 桁が siège SIRET とバイト一致、住所も一致。** | ✅ **成立** |
> | ③ 補強（フッター） | ✅ 全ページのフッター: **`Alléno & Chapoutier - 18 av Dr Paul Durand - 26600 Tain L'Hermitage - 04 75 08 28 65`**。🏛 SIRENE: **SIREN `522668649` = `SARL ALLENO & CHAPOUTIER`／siège `18 AVENUE DU DOCTEUR PAUL DURAND 26600 TAIN-L'HERMITAGE`。住所一致。** | ✅ **成立** |
> | RDAP 併用（`CDX-221` 対策） | 🏛 `alleno-chapoutier.com`: **registration `2014-01-16T13:11:17Z`**／expiration 2027-01-16／registrar Gandi SAS。**登記日は本書が依拠する全資料（最古捕捉 2015-01-30）に先行する。**`chapoutier.com`: registration **1996-10-22**。**両ドメインとも「失効 → 別人が再取得」の窓は CDX 上に現れない**（`alleno-chapoutier.com` は 2019→2025 に捕捉の空白があるが、2025 年の 16 行はすべて `.well-known/*` `ads.txt` 等への **302**＝クローラの定型プローブであり、別テナントの本文ではない。2026 年 6 月の本文捕捉は 2022 年捕捉と digest 同一）。 | ✅ |
>
> 🔴🔴 **重要な非対称：`alleno-chapoutier.com` の法的発行者は `Chapoutier S.A.`（SIREN 435580477）であって、`SARL ALLENO & CHAPOUTIER`（SIREN 522668649）ではない。**サイトは真正だが、**「合弁法人の署名層」ではなく「Chapoutier 本体が運営する合弁ブランドのサイト」**である。本書は `✅` を付すが、この帰属を Identity に明記する。
>
> 🔴 **`CDX-224` に相当する対照（アーカイブ vs live の md5 日付対照）を 2 ページで実行し、両方で 2022 年窓が閉じた。**
>
> | ページ | live の md5 | 一致した捕捉 | **最古の散文捕捉** |
> |---|---|---|---|
> | `/saint-joseph-rouge-croix-de-chabot` | `b6b859b344b9caee5f417c52e084618b`（9,863 B） | **`2022-11-29 08:26:21` と `2026-06-07` が live とバイト同一。**CDX digest `5MU4WQAWHX3BQ3OAHEU7FDOD7GM6RL5K` は **2022-11-29 / 2023-03-26 / 2024-07-22 / 2026-06-07** で同一。 | **2017-01-08**（本文は `Boutique` ナビ 1 語を除き現行と同文） |
> | `/les-vignes-…-crozes-hermitage` | `52e2090f8e640dab1c314db49abe99d1`（9,127 B） | **`2022-10-06 21:25:36` が live とバイト同一**（digest `X2A5R5PK2NP2BB4OAEGQZ4SWN7JY6D5G`、2022-10-06 → 2026-06-07）。 | **2015-01-31** |
>
> 🔴 **ただしこの対照が証明するのは「テキストが 2022 年に存在した」ことだけであり、「テキストが 2022 年産のワインを記述している」ことではない。**むしろ**2017 年から 2026 年まで一字も変わっていない**という事実は、**この記述がヴィンテージ非依存の恒常文であることを示す。**→ §Staff Notes ⚠️

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字（生産者欄） | `Yannick Alléno & Michel Chapoutier` | 🔍 OBP |
| ブランドの自称 | **`Yannick Alléno & Michel Chapoutier`**（サイト `<title>`・全ページ見出し） | ✅ |
| **ぶどう栽培を行う登記法人** | **`SARL ALLENO & CHAPOUTIER`** | 🏛 |
| SIREN / siège SIRET | **`522668649`** ／ **`52266864900018`** | 🏛 |
| 設立 / 状態 | **2010-04-15** ／ **`A`（活動中）・`date_fermeture` = `null`・établissement 1（開設 1）** | 🏛 |
| NAF | **`01.21Z` Culture de la vigne**（NAF2025: `01.21Y`） | 🏛 |
| 法形態コード | **`5499`**（SARL） | 🏛 |
| **Gérant（唯一の登記役員）** | **`CHAPOUTIER MICHEL GEORGES MARIUS`（生 1964-04）** | 🏛 |
| TVA | **`FR86522668649`** | 🏛 |
| 住所 | **18 avenue du Docteur Paul Durand, 26600 Tain-l'Hermitage（Drôme）** | 🏛 ✅ 🏢 |
| Agence Bio | **numeroBio `173588` / `denominationcourante: ALLENO ET CHAPOUTIER`** | 🏛 |
| Demeter France 会員スラッグ | **`sarl-chapoutier-et-alleno`**（表示名 `SARL CHAPOUTIER ET ALLENO`） | 🏢 |
| サイトの法的発行者 | **`Chapoutier S.A.` / RCS Romans B `435 580 477 00014` / 資本金 4,749,250 €** | ✅ 🏛 |
| 別法人（親） | **`M CHAPOUTIER`** SIREN `435580477`／NAF **`11.02B`**（Vinification）／設立 1955-01-01／`A`／siège 同住所／Michel Chapoutier は **Président du conseil d'administration** | 🏛 |
| 米国輸入者（2023 承認） | **`Sera Wine Imports LLC`（NY-I-21450, New York NY）** | 🏛 COLA |
| 米国輸入者（2016 承認） | **`Domaine Select Wine & Spirits LLC`（NY-I-21283）** | 🏛 COLA |

🔴 **「二人の名前」問題の決着（登記ベース）**
- 🏛 **`Yannick Alléno` 個人名義の viticulture 法人は SIRENE に存在しない。**`recherche-entreprises` で `YANNICK ALLENO` は 9 件（`total_results: 9`）ヒットするが、いずれも Paris の `70.10Z` / `74.10Z` 等で **すべて `etat_administratif: C`（廃止）またはワインと無関係**。
- 🏛 **連言 `ALLENO CHAPOUTIER` の検索は `total_results: 2` を返し、うち 1 件が `SARL ALLENO & CHAPOUTIER`（もう 1 件は Avignon の不動産業 `RHONE FILIERE INVEST`、無関係）。**
- 🔴 **その `SARL ALLENO & CHAPOUTIER` の登記役員は Michel Chapoutier 一人であり、Yannick Alléno は `dirigeants` に現れない。**⚠️ **これは「Alléno が関与していない」という意味ではない**（社員＝出資者は RNE の `dirigeants` に出ない）。**登記が語るのは「業務執行者は Chapoutier である」ことだけである。**→ §Open Questions
- ⚠️ **NAF だけで排除していない**（`D-2026-08-09` の訂正 1 に従う）。`01.21Z` は栽培だが、🏢 **Ecocert の活動欄も `Agriculteur (production végétale)` のみ**であり、**2 つの独立系統が一致して「栽培主体」を示す。**醸造・瓶詰め主体は下記のとおり登記からは特定できない。

⚠️ **`Chapoutier` を alias / 正規化キーにしてはならない。**canonical 上の `producer` に `Chapoutier` は 0 件だが、SIRENE には `CHAPOUTIER` を含む法人が **170 件**、TTB COLA には brand 先頭一致で **20 件** ある。**大きな屋号であり、部分一致は必ず他法人を巻き込む。**

## Overview

🔍 **`Croix de Chabot` は、三つ星料理人 Yannick Alléno と Rhône の造り手 Michel Chapoutier の連名ブランドが出す Saint-Joseph である。**🏛 **その背後にある登記実体は 2010-04-15 設立の `SARL ALLENO & CHAPOUTIER`（SIREN 522668649、NAF 01.21Z、gérant は Michel Chapoutier のみ、siège は Tain-l'Hermitage）。**✅ ブランド自身の説明では出発点は **2010 年 10 月の `Couronne de Chabot`**（Saint-Joseph）で、`Croix de Chabot` はそれに続く。✅ **畑は Tournon-sur-Rhône の北、`Chabot` という lieu-dit にある。**🏛 **ただし `Croix de Chabot` そのものは lieu-dit ではない**（下記 Location の実測）。⚠️ **合弁の成り立ちや両者の役割分担について、公的資料と造り手の署名層が語る以上のことは記録に無い。**トレード記事・インタビューは本書では出典として採らない。

## History

✅ **造り手の署名層が述べる唯一の日付**: 「C'est ensuite l'histoire d'un premier vin. **Octobre 2010. Couronne de Chabot.** Un Saint-Joseph issu de parcelles de syrah trentenaires, à Tournon.」（`/la-rencontre-…`、live）。
🏛 **これは登記と整合する。**`SARL ALLENO & CHAPOUTIER` の `date_creation` は **2010-04-15**、`date_debut_activite` も同日。**2010 年 4 月に法人が立ち、同年 10 月に最初のワインが出た。**
📄 **`Croix de Chabot` の Archive 上の初出は 2015-03-07 捕捉の `chapoutier.com` 商品ページで、そこで販売されていたのは 2012 ヴィンテージ。**
⚠️ **これ以上の沿革（誰がどの畑を持ち込んだか、契約形態、Alléno 側の関与の始期）は、公的登記・造り手の署名層のいずれにも記載が無い。**記録は沈黙している。

## Location

🏛 **AOC Saint-Joseph の法的枠組み**（homologated text。PNO 草案は引用しない）
- **décret n° 2011-1375 du 25 octobre 2011**（AOC「Saint-Joseph」に関する décret）。
- 現行 cahier des charges は **arrêté du 4 juillet 2024** により homologué、**JORF n°0160 du 7 juillet 2024, texte n°55**、**BO-AGRI n°29 du 18 juillet 2024** 掲載。
- 取得経路: 🔴 **INAO 製品ページ `/produit/saint-joseph-rouge-20103` のリンクから uuid を得た**（推測していない）。`info.agriculture.gouv.fr/boagri/document_administratif-20ed76a6-b4c3-43a1-8cfd-e8b40379c325/telechargement` → `application/pdf` 495,528 B / 12 頁 / 抽出 39,680 字。
- 🔴 **束ね PDF ではないことを検証した。**文書頭は `Cahier des charges de l'appellation d'origine contrôlée « SAINT-JOSEPH » homologué par arrêté du 4 juillet 2024`。`saint-joseph` 15 回。`Hermitage` 7 / `Condrieu` 5 / `Cornas` 2 / `Saint-Péray` 2 の出現はすべて **X章（歴史的経緯・隣接 AOC の位置関係）の散文**であり、**兄弟 AOC の `Cahier des charges de …` 見出しは 1 つも存在しない。**
- ⚠️ **抽出偽ゼロの 4 原因すべてを変化させて対照した**：ハイフン（`saint -joseph` = 0）、ダイアクリティカル（NFD 畳み込み）、タイポグラフィ・アポストロフィ（本文は **U+2019 が 266 回、U+0027 が 3 回**）、ゼロ埋め（本節では非該当）。

🏛 **CDC の要点（本ワインに効く条項のみ）**
| 条項 | 内容 |
|---|---|
| II | **「Dénominations géographiques et mentions complémentaires : Pas de disposition particulière.」——Saint-Joseph には補完的地理名称が無い。** |
| IV-1° | 産地は **Ardèche 23 コミューン + Loire 3 コミューン**（2018-01-01 の COG 準拠）。 |
| IV-3° | **醸造・熟成の近接区域（aire de proximité immédiate）に Drôme 県 `Tain-l'Hermitage` が含まれる。** |
| V-1°a | 赤の主要品種 **syrah N**、補助品種 marsanne B / roussanne B。 |
| V-2°a | 赤は **syrah N が畑の 90% 以上**。 |
| VII-1°b | **手摘み義務。** 房は**全房のまま**醸造場へ運ぶ（VII-1°c）。 |
| VII-2° | 赤の**最低糖度 171 g/L**、**最低自然アルコール 10.5%**。 |
| VIII | **基準収量 40 hL/ha**、**butoir 46 hL/ha**、**50 hL/ha 超過で AOC 全損。** |
| IX-1°d | **木片（morceaux de bois）の使用は禁止。**補糖後の総アルコールは 13% を超えない。 |
| IX-1°e | **連続式圧搾機は禁止。** |
| **XII-2°a** | **「L'étiquetage … peut préciser le nom d'une unité géographique plus petite, sous réserve : - qu'il s'agisse d'un lieu-dit cadastré ; - que celui-ci figure sur la déclaration de récolte.」** |

🔴🔴 **`Croix de Chabot` は cadastred lieu-dit ではない —— 実測で確定した。**
🏛 **AOC Saint-Joseph の 26 コミューン全部**について、`geo.api.gouv.fr` で **26/26 のコミューンコードを名前から解決**（⚠️ **自前でハードコードしたコードは 26 件中 18 件が別コミューンを指しており、危うく別のコミューン群を測るところだった。`geo.api.gouv.fr` に戻して修正した** → `CDX-401`）、`cadastre.data.gouv.fr` の `cadastre-<code>-lieux_dits.json.gz` を **26/26 取得成功・失敗 0**、**異なり lieu-dit 名 1,617 件**を走査した（空白・ハイフン・アポストロフィ・ダイアクリティカルを畳み込み）。

| 検索 | 結果 |
|---|---|
| `croix de chabot`（完全一致・正規化後） | **0 件 / 1,617** |
| `chabot` を含む lieu-dit | **1 件 — `CHABOT`（Tournon-sur-Rhône, 07324）** |
| `croix` を含む lieu-dit | **9 件**（`CROIX DE CORMES` Ardoix / `LA CROIX DES RAMEAUX` Félines / `LA CROIX DE MEYRE` Guilherand-Granges / `PETITE CROIX`・`LA CROIX` Peyraud / `CROIX DE BARBOIS` Saint-Désirat / `LA CROIX` Serrières / `LA CROIX DE PEYGROS`・`LA CROIX` Tournon-sur-Rhône） |
| 陽性対照 | Tournon の lieux-dits に **`SAINT  -  JOSEPH`** が実在（⚠️ 抽出上は語中に空白が入る＝ハイフン分断の実例） |
| BAN（`api-adresse.data.gouv.fr`, `type=locality`）で `Croix de Chabot` | **全国 0 件**。陰性対照 `zzzqqqxyz-not-a-place` = 0、陽性対照（`Mauves` municipality）= 生存 |

✅ **そして造り手自身が同じことを言っている。**`/les-vignes-…`（live、2022-10-06 捕捉とバイト同一）: **「Saint-Joseph. Des Syrahs âgées de 20 à 25 ans. **Un lieu-dit, Chabot, au nord de Tournon.** Une altitude de 240 à 310 m.」**
🏛 **TTB COLA も同じ側に立つ。**`CROIX DE CHABOT` は **Fanciful Name 欄**に、`YANNICK ALLENO & MICHEL CHAPOUTIER` が **Brand Name 欄**に入っている。

✅ **結論**: **lieu-dit は `Chabot`。`Croix de Chabot`（および姉妹の `Couronne de Chabot`）は、その lieu-dit 名を核にした造語のキュヴェ名である。**したがって **CDC XII-2°-a の「lieu-dit cadastré」表記には該当しない。**⚠️ **ただし CDC はキュヴェ名（fanciful name）自体を禁じてはいない**——XII-2°-a が規律するのは「より小さな地理的単位の名称」の表示であって、商標的キュヴェ名ではない。**「CDC 違反」とは言えない。条項ごとに判定した。**

🏛 **テロワール（造り手の署名層、`✅`。2015-01-31 が最古の散文捕捉、2022-10-06 → 2026 でバイト同一）**
- Saint-Joseph: **Tournon 北の lieu-dit `Chabot`**、**標高 240–310 m**、**syrah 樹齢 20〜25 年**。
- 土壌: **鉄質鉱物に乏しい花崗岩と gneiss（片麻岩）の岩盤が互層をなす**。造り手はこれを **Mauves 一帯・Hermitage・Cornas・Saint-Péray に露出する「Tournon の花崗岩」とは組成が明確に異なる**と説明する。
- ⚠️ **樹齢は資料間で割れる。**✅ 現行サイトのキュヴェ頁は **「Vignes de 30 ans」**、同サイトの畑頁は **「20 à 25 ans」**、📄 2016 年捕捉の `chapoutier.com` 英語版も **「30 year old vines」**。🔴 **いずれの数字も 2017 年以前から一字も変わらずに刷られ続けている恒常文であり、2022 年時点の樹齢としては読めない。**

🏛 **法人所在地と AOC の関係**: siège の **Tain-l'Hermitage は Saint-Joseph の産地 26 コミューンには含まれないが、CDC IV-3° の醸造・熟成の近接区域（Drôme 県リスト）に明記されている。**したがって **Tain 拠点での醸造・熟成は AOC 上、適法に成立しうる。**⚠️ **どこで醸造されたかを示す一次資料は無い**（下記）。

## Farming

🏛 **Agence Bio（`?siret=` ファセットは Agence Bio 自身が返した siret を投げ返して実在を証明した。陰性対照 `siret=99999999999999` → `nbTotal 0`）**

| 項目 | 実測 |
|---|---|
| 照合 | `?siret=52266864900018` → **`nbTotal 1`**、返却 `siret` が **投入値とバイト一致** |
| numeroBio / 名称 | **`173588` / `ALLENO ET CHAPOUTIER`** |
| **`datePremierEngagement`** | **2019-04-18** |
| 認証機関 | **Ecocert France（`FR-BIO-01`）** |
| **`certificats[].etatCertification`** | **`ENGAGEE`**（`dateEngagement` 2019-04-18 / `dateNotification` 2019-04-18 / **`dateSuspension: null` / `dateArret: null`**） |
| `productions[]` | **`01.21.12 Raisin de cuve`** ほか。`etatProductions[].etatProduction` = **`AB`**、`anneeReferenceControle` = **2026** |
| 住所 | `18 AV DU DOCTEUR PAUL DURAND, 26600 TAIN L'HERMITAGE`（`codeCommune 26347`）＝ SIRENE 一致 |
| `recherche-entreprises` の `est_bio` | **`true`**、`liste_id_bio: [173588]`（⚠️ 参考値。`est_bio: false` を不在の証拠に使わないという規則の裏返しとして、`true` も Agence Bio 本体で裏を取ってある） |

🔴 **2022 ヴィンテージへの当てはめ（日付合わせ）**
- **engagement は 2019-04-18 で、2022 年の収穫に先行する。**この 1 点は確実である。
- ⚠️ **しかし Agence Bio が publish する `etatProduction: AB` は `anneeReferenceControle: 2026` のものであり、当 API は年次ごとの状態を返さない。**ぶどう畑の転換期間を考えると **2019 年 4 月 engagement から AB 表示に至る年**は 2022 年前後になるが、**それは推論であって登記の記述ではない。**→ **「2022 年産が AB 認証ワインである」とは本書は言わない。** ❓
- 🔴 **`SIRET join のドリフト対策**: この法人は 1990 年代から siège を移していない（`nombre_etablissements: 1`、`date_creation` = `date_debut_activite` = 2010-04-15、`date_fermeture: null`）。**旧 SIRET は存在しない**ので、`CDX-208` 型の取り落としは起きない。

🏢 **Ecocert 証明書ポータル**（`certificat.ecocert.com/entreprise/893B22FC-7B6E-4FB5-8F74-204B19D054EE`、URL は Agence Bio が返した値。陰性対照 = 全ゼロ UUID → **404**）
- 名称 **`ALLENO ET CHAPOUTIER`**、住所 `18 Avenue du Docteur Paul Durand, BP 38, 26600 Tain l'Hermitage`。
- **`Activités : Agriculteur (production végétale)`** —— **栽培のみ。`Transformateur` / `Préparateur` の表示は無い。**
- 認証 **`Certification Agriculture biologique Europe (EU) 2018/848 [FR]`**。

🏢 **Demeter France**（`adherents-sitemap.xml`、**993 会員**。陰性対照 `/adherents/zzz-not-a-member-xyz/` → **404**）
- 🔴 **`https://www.demeter.fr/adherents/sarl-chapoutier-et-alleno/` が実在する（HTTP 200 / 75,909 B）。**フィシュ表示名 **`SARL CHAPOUTIER ET ALLENO`**、住所 **`18 Avenue Dr Paul Durand 26600 TAIN L HERMITAGE`**。
- ⚠️ **`CDX-190` の型をそのまま踏んだ：スラッグは登記の raison sociale 側で、しかも語順が逆（`chapoutier-et-alleno`）。**ラベル上の名前（`Alléno & Chapoutier`）で引いていたら **偽の「非会員」** になっていた。
- ⚠️ 同 sitemap には `Chapoutier` を含む会員が **9 件**（`s-a-chapoutier`, `s-a-chapoutier-2/-3`, `s-c-e-v-chapoutier`, `sa-m-chapoutier-2`, `scea-chapoutier-et-lucidi`, `s-a-michel-chapoutier`, `s-a-m-chapoutier`, および上記）。**別法人が並ぶので、会員資格は法人単位で読む。**
- 🔴 **Demeter のフィシュには加入日も証明書番号も載っていない。**したがって **「2022 年産が Demeter 認証である」とは言えない。** ❓

🏢 **Biodyvin**（`https://www.biodyvin.com/fr/liste-des-membres-biodyvin.html`、200 / 114,521 B。**陽性対照が生きている**: `zind` 1 / `trapet` 2 / `huet` 1）
- **`chapoutier` 0 件・`alleno` 0 件・`chabot` 0 件 → 会員ではない。**

✅ **造り手の署名層が言う栽培**: `/la-rencontre-…`「Un vignoble à flanc de coteau, choisi ensemble, **travaillé traditionnellement et en conversion biodynamique**」。⚠️ **これは 2010 年の最初のワイン（`Couronne de Chabot`）を語る文脈の中の記述であり、日付も対象範囲も書かれていない。2022 年の `Croix de Chabot` に当てて読んではならない。**

## Winemaking

📄 **📄 2016-09-05 捕捉の `chapoutier.com` 英語版 `Croix de Chabot – Alléno et Chapoutier` 商品ページ（2013 ヴィンテージ）** —— **これは 2013 年産の記述である。**
- Harvest: **By hand.**（🏛 CDC VII-1°b の手摘み義務と整合）
- Winemaking: **「In wooden tank. With three weeks in vat. Traditional vinification. Gentle extraction by pumping over.」**
- Maturing: **「Aging is carried out in concrete vats to fully preserve the mineral expression of this wine from selected vineyards.」**
- Alcohol degree: **13%**（2013 年産）。

✅ **現行サイト（live ＝ 2022-11-29 捕捉とバイト同一）の同キュヴェ記述**: 「Syrah. Granit et sables granitiques. Vignes de 30 ans, en gobelets et palissées de façon traditionnelle sur échalas. Coteaux exposés sud-est … Raisins vendangés manuellement, à maturité optimale. **L'élevage se fait en cuves béton afin de préserver entièrement l'expression minérale de cette sélection parcellaire.**」

🔴 **醸造・瓶詰めの主体は登記から特定できていない。**
- 🏛 栽培法人 `SARL ALLENO & CHAPOUTIER` は **NAF `01.21Z`（栽培）**、🏢 Ecocert の活動も **`Agriculteur (production végétale)` のみ**。**醸造者としての登録は現れない。**
- 🏛 親法人 `M CHAPOUTIER`（SIREN 435580477）は **NAF `11.02B`（Vinification）** で、同一住所・同一人物が会長。
- 🏛 **TTB COLA の 2023 承認は Brand と輸入者しか記載せず、フランス側の瓶詰め業者は載らない。**
- ⚠️ **したがって「Croix de Chabot 2022 を醸造・瓶詰めしたのは M CHAPOUTIER である」とは本書は断定しない。**構造として整合的だが、**それを述べた一次資料を本書は得ていない。** ❓ → §Open Questions

⚠️ **négoce 契約か、栽培法人がぶどうを供給して親法人が醸造する形かも、記録は沈黙している。**⚠️ **CDC IX は「Les vins sont vinifiés conformément aux usages locaux」以上のことを主体について定めない。**

## Style

✅ **造り手の署名層（live、2017 年から不変の恒常文）**: 「Ce Saint-Joseph exprime des nuances, de la complexité. **Un nez aux arômes de fruits noirs, aux notes minérales, sanguines puis fumées. Une bouche pleine, puissante et équilibrée par la fraîcheur. La finale enfin, agréable et persistante.**」
📄 **2016 年捕捉の英語版（2013 年産）もほぼ同義**: 黒系果実、スパイス（リコリス）、ミネラルと血のような含み、最後に煙・煤のニュアンス。コーティングされたタンニン、フレッシュさによる均衡、長い余韻。
🏛 **AOC の公式記述（INAO 製品ページ）**: Saint-Joseph 赤は「élégance と finesse に強く印されたアロマ、果実・スパイス・réglisse・sous-bois の香り。口中ではタンニンの velouté が求められる」。
⚠️ **これらはいずれもヴィンテージ非依存の恒常文である。2022 年産固有のテイスティング記述は、造り手の署名層にも公的資料にも存在しない。** ❓

## Important Cuvées

✅ **`/les-vins-…`（live）が列挙する全ラインナップ = 7 アイテム**

| キュヴェ | AOC / 色 |
|---|---|
| **`Croix de Chabot`** | **Saint-Joseph 赤** ← **OBP の 1 行はこれ** |
| `Croix de Chabot` | Saint-Joseph 白 |
| `Couronne de Chabot` | Saint-Joseph 赤（✅ **2010 年 10 月、ブランド最初のワイン**） |
| `Couronne de Chabot` | Saint-Joseph 白 |
| `Guer-Van` | Crozes-Hermitage 赤 |
| `Guer-Van` | Crozes-Hermitage 白 |
| — | Côtes du Rhône 赤 |

✅ **Crozes-Hermitage `Guer-Van` の畑**（`/les-vignes-…`）: **Gervans コミューン**、標高 230–320 m、南／南西向き、**syrah 平均樹齢 55 年**（10 / 20 / 70 年の 3 期の植栽）、**marsanne 70 年**。

🏛 **OBP の行に対応する TTB COLA（本書が確認できた唯一の「2022 年に近い」公的記録）**

| TTB ID | 承認日 | Brand Name | Fanciful Name | Class/Type Desc | 輸入者 |
|---|---|---|---|---|---|
| **`23331001000045`** | **2023-11-27** | **`YANNICK ALLENO & MICHEL CHAPOUTIER`** | **`CROIX DE CHABOT`** | `TABLE RED WINE` | **`Sera Wine Imports LLC`（NY-I-21450）** |
| `16125001000021` | 2016-05-31 | `YANNIK ALLENO & MICHEL CHAPOUTIER`（⚠️ **`YANNIK`＝COLA 側の綴り違い**） | `CROIX DE CHABOT` | `TABLE WHITE WINE` | `Domaine Select Wine & Spirits LLC`（NY-I-21283） |
| `16125001000022` | 2016-05-31 | 同上 | `CROIX DE CHABOT` | `TABLE RED WINE` | 同上 |

🔍 **2023-11-27 の赤の承認は、2022 年産の米国上陸時期として整合する。**⚠️ **ただし COLA は vintage を記録しない。**`23331001000045` が 2022 年産のためのものだと**断定はできない。** ❓
⚠️ **`Class/Type Desc` はラベリング上の分類であってスタイルではない**（`CDX` 既知）。ここでは赤＝赤で偶然一致しているが、根拠に使っていない。
📄 **参考価格（ヴィンテージ 2013、`chapoutier.com` 2016 年捕捉、フランス国内蔵出し）: 75 cl で 18,20 €。**⚠️ **10 年前・別ヴィンテージ・別市場の数字であり、$125 のメニュー価格の妥当性判断には使えない。**

## Staff Notes

**核 3 点（この 3 つだけ覚えれば OBP の行を落とさずに話せる）**

1. 🏛 **「シェフとヴィニュロンの連名ブランドで、実務を回しているのは Chapoutier 側」。**登記法人は `SARL ALLENO & CHAPOUTIER`（2010 年 4 月設立、Tain-l'Hermitage）で、**唯一の gérant が Michel Chapoutier。**Yannick Alléno はパリの三つ星シェフで、**登記上の役員には現れない。**
2. ✅🏛 **畑は Tournon-sur-Rhône の北、`Chabot` という lieu-dit。標高 240–310 m。鉄質に乏しい花崗岩と片麻岩の互層で、Mauves／Hermitage 側の「Tournon の花崗岩」とは組成が違う** ——**これは造り手自身の言葉であり、カダストルにも `CHABOT` という lieu-dit が実在する。**品種は 🏛 CDC どおり **syrah**、**手摘み義務**、**熟成はコンクリートタンク**（造り手記述）。
3. 🏛 **有機は登記されている。**Agence Bio numeroBio 173588、**Ecocert に 2019-04-18 engagement、以後 `ENGAGEE` のまま中断も終了も無い。**Demeter France の会員でもある（`SARL CHAPOUTIER ET ALLENO`）。**Biodyvin は非会員。**

---

⚠️⚠️ **must-not-say —— 言ってはならないこと（このドシエで最も重要な節）**

1. ⛔ **「Croix de Chabot は畑（lieu-dit）の名前です」と言ってはならない。**🏛 **AOC Saint-Joseph の 26 コミューン全部・カダストル lieu-dit 名 1,617 件を走査して 0 件。**🏛 **TTB は Fanciful Name 欄に入れている。**✅ **造り手が lieu-dit と呼んでいるのは `Chabot` の方。**正しくは **「lieu-dit `Chabot` に由来するキュヴェ名」。**
2. ⛔ **「Yannick Alléno が造っている／所有している／醸造している」と言ってはならない。**🏛 登記の `dirigeants` は Michel Chapoutier 一人。⚠️ **同時に「Alléno は名前を貸しているだけ」とも言ってはならない** —— 出資者は RNE に出ないので、**登記は彼の役割について沈黙しているだけである。**安全な言い方は **「連名のブランドで、業務執行者として登記されているのは Chapoutier」。**
3. ⛔ **「2022 年産はビオディナミ（Demeter）認証です」と言ってはならない。**🏢 Demeter のフィシュには**加入日が無い**。✅ サイトの「en conversion biodynamique」は **2010 年の最初のワインを語る文脈の、日付の無い恒常文**である。
4. ⛔ **「2022 年産はオーガニック認証ワインです」と断定してはならない。**🏛 engagement 2019-04-18 は 2022 年収穫に先行するが、**Agence Bio が publish している `AB` 状態は `anneeReferenceControle: 2026` のもの**であり、年次別の状態は公開されていない。安全な言い方は **「この生産者は 2019 年 4 月から Ecocert に有機で登録されており、以後中断がない」。**
5. ⛔ **サイトのテイスティング記述を「2022 年のノート」として読んではならない。**🔴 **live のページは 2022-11-29 の Archive 捕捉と md5 バイト同一で、最古の散文捕捉 2017-01-08 からも実質不変。**つまり**ヴィンテージ非依存の恒常文**である。同じ理由で **「樹齢 30 年」も 2022 年時点の樹齢ではない**（同じサイトの別頁は「20〜25 年」と書いており、両方が 2017 年から不変）。
6. ⛔ **「Chapoutier のワインです」と一言で片付けてはならない。**🏛 **`M CHAPOUTIER`（SIREN 435580477、NAF 11.02B）と `SARL ALLENO & CHAPOUTIER`（SIREN 522668649、NAF 01.21Z）は別法人。**サイトの mentions légales の発行者は前者、ぶどうを育て有機認証を持つのは後者。**誰が醸造・瓶詰めしたかは公的資料に無い。**
7. ⛔ **アルコール度数「13%」を 2022 年産の数字として言ってはならない。**📄 それは **2013 年産**の Chapoutier 商品ページの数字である。🏛 CDC が定めるのは **最低自然アルコール 10.5%** と **補糖後の総アルコール上限 13%** であって、実測値ではない。
8. ⛔ **TTB の `TABLE RED WINE` をスタイルとして語ってはならない**（ラベリング上の分類）。また **2023-11-27 の COLA を「2022 年産の承認」と断定してはならない** —— COLA は vintage を記録しない。
9. ⛔ **「Saint-Joseph の畑名を名乗れる」と一般化してはならない。**🏛 CDC XII-2°-a は **カダストルに載った lieu-dit** かつ **déclaration de récolte に記載**という 2 条件でしか小地理単位名を認めず、🏛 CDC II は **「Dénominations géographiques … : Pas de disposition particulière」**である。⚠️ **ただし「だからこのラベルは違法」とも言ってはならない** —— XII-2°-a が規律するのは地理名称の表示であって、商標的キュヴェ名ではない。

## Akio's Insight

## Canonical Conflict

**なし。**

🔍 **競合ではなく GAP である。**canonical 928 件に対する 5-locus 走査（本書冒頭）で、`chabot` / `croix de chabot` / `alleno` は **全 locus・全文とも 0 件**、`chapoutier` の全文 1 件は `producer = "Domaine de Chevillard"` のレコードの修業歴散文であり本生産者ではない。**同一生産者を指す重複 ID が存在しないため、①〜⑥ を報告すべき対象が無い。**
🔍 **したがって OBP 行 `obp-beverage-2026-08:2be46dd8eb` は canonical に対応レコードを持たない新規登録候補である。**⚠️ **本書は canonical に一切書き込んでいない。**登録の可否は本書の判断事項ではない。

## Sources

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr`（SIRENE/RNE）: `SARL ALLENO & CHAPOUTIER` SIREN `522668649`（照会 `q=522668649`、`total_results: 1`）／`M CHAPOUTIER` SIREN `435580477`／`q=ALLENO CHAPOUTIER` `total_results: 2`／`q=YANNICK ALLENO` `total_results: 9`／`q=CHAPOUTIER` `total_results: 170`／`q=CHABOT` `total_results: 5,536`。
- `geo.api.gouv.fr/communes`: AOC Saint-Joseph 26 コミューンのコードを名称から解決（26/26）。
- `cadastre.data.gouv.fr` etalab-cadastre（2026-06-01 版）: 26 コミューンの `lieux_dits` GeoJSON、異なり名 1,617 件。
- `api-adresse.data.gouv.fr`（BAN）: `type=locality` 走査、陰性対照付き。
- INAO 製品ページ `https://www.inao.gouv.fr/produit/saint-joseph-rouge-20103`（および `…/saint-joseph-blanc-20102`）。⚠️ `https://www.inao.gouv.fr/Rechercher?texte=…` は **HTTP 404 で 49,796 B** を返す（機関の 404 が正常頁より大きい実例）。
- BO-AGRI 版 homologated cahier des charges: `info.agriculture.gouv.fr/boagri/document_administratif-20ed76a6-b4c3-43a1-8cfd-e8b40379c325/telechargement`（`application/pdf` 495,528 B / 12 頁）。**arrêté du 4 juillet 2024 / JORF n°0160 du 7 juillet 2024 texte n°55 / BO n°29 du 18 juillet 2024。**基礎法令 **décret n° 2011-1375 du 25 octobre 2011**。
- ⚠️ **`https://extranet.inao.gouv.fr/fichier/PNO2023SaintJoseph.pdf` は INAO 製品ページからリンクされているが PNO（異議手続き草案）であり、本書は一切引用していない。**
- `opendata.agencebio.org/api/gouv/operateurs/`: `?siret=52266864900018` → `nbTotal 1`。陰性対照 `?siret=99999999999999` → `nbTotal 0`。`?nom=chapoutier` → `nbTotal 19`。**認証状態は `certificats[].etatCertification` から読んだ**（トップレベル `etatCertification` は使用していない）。
- TTB COLA `ttbonline.gov`（`curl` 経由、HTTP 200）: **陽性対照 `BOLLINGER`/B = `Total Matching Records: 292` 生存。**検索は `productOrFancifulName` × `productNameSearchType` ∈ {B, F, E} を全て実行。期間 `01/01/2012`–`08/09/2026`（15 年以内）。

**✅ 造り手の署名層 / 📄 Archive**
- ✅ `https://www.alleno-chapoutier.com/`（および `/la-rencontre-…`, `/les-vignes-…`, `/les-vins-…`, `/saint-joseph-rouge-croix-de-chabot`, `/mentions-legales`, `/robots.txt` 24 B, `/sitemap.xml` 25 URL）。
- 📄 `https://web.archive.org/web/20221129082621id_/…/saint-joseph-rouge-croix-de-chabot`（live と md5 同一）、`…/20170108031400id_/…`（最古の散文捕捉）、`…/20221006212536id_/…/les-vignes-…`（live と md5 同一）。
- 📄 `https://web.archive.org/web/20160905114133id_/http://www.chapoutier.com/saint-joseph-red,croix-de-chabot-alleno-et-chapoutier,wine,257.html`（2013 ヴィンテージの技術記述）。
- ⚠️ `https://www.chapoutier.com/fr/boutique/croix-de-chabot/2022/158` は **live で HTTP 403**（bot 遮断。robots.txt は当該経路を禁じていない）。

**🏢 機関発行者**
- Ecocert 証明書ポータル `certificat.ecocert.com/entreprise/893B22FC-7B6E-4FB5-8F74-204B19D054EE`（陰性対照: 全ゼロ UUID → 404）。
- Demeter France `adherents-sitemap.xml`（993 会員）＋ `/adherents/sarl-chapoutier-et-alleno/`（陰性対照 → 404）。
- Biodyvin `https://www.biodyvin.com/fr/liste-des-membres-biodyvin.html`（陽性対照 `zind`/`trapet`/`huet` 生存）。

**採用しなかったもの**
- ⚠️ **トレード誌・輸入元・インタビュー記事は一切引用していない。**合弁の経緯や両者の役割について語るのは主にそれらだが、**本書の規約では出典にならない。**該当箇所は「記録は沈黙している」と書いた。

## Confidence

reached_70: YES

🔍 **到達度の自己評価: おおよそ 80%。**
- ✅ **満たしたもの**: Identity（登記実体を SIREN/SIRET/gérant/日付まで特定し、2022 ヴィンテージに対して日付合わせ済み）／Overview／Location（CDC を homologated text で条項ごとに確認し、`Croix de Chabot` の lieu-dit 該当性を 1,617 件の走査で決着）／Farming（Agence Bio・Ecocert・Demeter・Biodyvin の 4 系統、陰陽対照付き）／Important Cuvées（全 7 アイテム＋OBP 行を COLA に接続）／Staff Notes 核 3 ＋ **9 項目の must-not-say**。
- ⚠️ **満たせなかったもの**: **2022 ヴィンテージ固有の記述がどの層にも存在しない**（造り手の署名層は 2017 年から不変の恒常文、Chapoutier 側の 2022 商品ページは 403、COLA は vintage を記録しない）。**醸造・瓶詰め主体が登記から特定できない。**Alléno 側の法的関与が不明。
- 🔴 **`confidence` フィールドの値（0.0）は本書の評価と無関係である。**`vintage_state != exact` が 0.0 を強制する既知の AND ゲートであり、**この行の 0.0 は矛盾の証拠ではない。**

## Open Questions

1. ❓ **`Croix de Chabot 2022` を醸造・瓶詰めした法人はどこか。**栽培法人は NAF `01.21Z`・Ecocert 活動も `Agriculteur (production végétale)` のみで、醸造能力の登記が無い。親法人 `M CHAPOUTIER`（`11.02B`）が担っている構造が整合的だが、**それを述べた一次資料が無い。**→ **物理ラベル確認タスク**（瓶詰め業者表示 `Mis en bouteille par …` と有機ロゴ／認証機関コードの実物確認）を推奨。
2. ❓ **Yannick Alléno の法的地位。**`SARL ALLENO & CHAPOUTIER` の associé（社員）名簿は RNE の公開範囲外。**BODACC / Infogreffe の定款・持分公告を当たれば決着しうる。**
3. ❓ **2022 年産に有機認証表示があるか。**Agence Bio の engagement（2019-04-18）は収穫に先行するが、年次別の認証状態は公開されていない。**上記の物理ラベル確認で同時に解決する。**
4. ❓ **Demeter 会員資格の加入日。**フィシュに日付が無く、2022 年に当てられない。
5. ❓ **TTB `23331001000045`（2023-11-27 承認）が 2022 年産のものか。**COLA は vintage を持たない。ラベル画像を取得できれば確定する。
6. ❓ **`Couronne de Chabot` と `Croix de Chabot` の畑・造りの違い。**両方とも lieu-dit `Chabot` 由来で、造り手の署名層は両者の関係を説明していない。**メニューが `Croix` を刷っている以上、実害は無いが、staff が混同しやすい。**
7. ❓ **canonical への登録可否。**本行は GAP であり、登録するか否かは本書の判断事項ではない。
