# Domaine Marc Sorrel

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Marc Sorrel"` を持つレコードは実測 2 件。**全文字列走査（NFKD → ASCII 化して `sorrel`）でも同じ 2 件で、他生産者の混入なし。5 locus 内訳：`producer` 2 ／ `name` 0 ／ `id` 2 ／ `cuvee` 0（フィールド自体が存在しない） ／ `appellation` 0（フィールド自体が存在しない）。
> 🔍 canonical の `producer` 異なり数は実測 **383**。⚠️ 384 は引用しない（`CDX-69`）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` 造り手の署名層 ／ `📄` Internet Archive から復元した同一ドメインの旧版 ／ `🏛` 公的登記・法令（`recherche-entreprises`/SIRENE・`geo.api.gouv.fr`・INAO・BO-AGRI・Agence Bio・TTB COLA） ／ `🏢` 機関発行者 ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:342b26cfd3` | `FRANCE \| RED > RHÔNE` | `'Le Gréal,' Hermitage` | 2017 | $800 | `exact` 1.0（`producer:exact` / `cuvee:exact` / `vintage:exact`） |
>
> 🔴🔴 **本行の結論を先に置く。JOIN 軸は正しい。CONTENT 軸は壊れている。**
> `sorrel-le-greal-2017` は **生産者・キュヴェ名・ヴィンテージのいずれでも正しいレコードに当たっている**（JOIN ✅）。しかしそのレコードの**唯一の散文フィールド `description` / `description_en` は、姉妹レコード `sorrel-hermitage-blanc`（＝白）のものと md5 バイト同一**であり、**赤の `Le Gréal` について一語も述べていない**（CONTENT ❌）。さらに `grapes` `aging` `terroir` `tasting` `winemaking` `obp_note` を含む **14 フィールドが欠落**している。**すなわち本行はブリーフの言う (a) 空スケルトン と (b) 別ワインの本文流用 の複合型である。**
>
> ---

🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`CDX-176` に従い `prefix` + `/*` は使わない）**

`https://web.archive.org/cdx/search/cdx?url=domainemarcsorrel.fr&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,mimetype&collapse=urlkey&limit=20000`

| 項目 | 実測 |
|---|---|
| ユニーク URL（`collapse=urlkey`） | **301**（`limit=20000` に対し 301 → `CDX-2xx` の「limit 丁度＝切り詰め」型ではない） |
| 日付幅 | **2019-07-19 → 2025-09-03** |
| ステータス内訳 | 200:286 / 301:9 / 404:3 / 302:2 / 405:1 |
| ホスト内訳 | `www.domainemarcsorrel.fr` 292 ／ `domainemarcsorrel.fr` 9 |
| 年別 | 2019:1 2020:51 2021:49 2022:55 2023:114 2025:31（**2024 は 0**） |
| MIME 内訳 | text/css 115 ／ application/javascript 95 ／ **text/html 37** ／ image/jpeg 13 ／ image/png 8 ／ xml 5 ／ その他フォント等 |
| **PDF** | **0 本**（`.pdf` を含む捕捉はゼロ。造り手発行の資料は Archive に存在しない） |
| 🔴 **OBP のヴィンテージ（2017）を挟む捕捉** | **無し。初捕捉が 2019-07-19 で、ドメインの RDAP registration も 2019-05-18。2017 年当時この造り手の署名層はウェブ上に存在しない。** |
| 辞退した URL（`CDX-45`） | **0 本**（下記） |

🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
✅ `https://www.domainemarcsorrel.fr/robots.txt` は **125 B / `text/plain`** で、本文に **`User-agent:`** を確認した（`CDX-156` の SPA 殻型でも、カスタム 404 型でもない）。内容は `Disallow: /wp-admin/` ／ `Allow: /wp-admin/admin-ajax.php` ／ `Sitemap: https://www.domainemarcsorrel.fr/wp-sitemap.xml` のみ。**本書が読んだ経路（`/`・`/wp-sitemap*.xml`・Archive 捕捉）は一つも禁じられていない。辞退 0 本、失われた被覆 0。**
⚠️ `mentions légales` は **存在しない**（`/mentions-legales/` は HTTP 404・22,702 B のカスタム 404 頁）。再利用条項が読めないので、本書は引用を最小限（1 文以内）にとどめる。

🔍 **サイトマップ列挙（`robots.txt` → `wp-sitemap.xml` → 子サイトマップ）＝ 造り手の公開面は実測 3 URL しかない**

| サイトマップ | 実測 |
|---|---|
| `wp-sitemap-posts-page-1.xml` | **2 URL**（`/home/`・`/`） |
| `wp-sitemap-posts-post-1.xml` | **1 URL**（`/2018/10/15/hello-world/` ＝ WordPress の既定サンプル記事） |
| 合計 | **3 URL。**⚠️ Archive 側に残る `/portfolio/giza/`・`/portfolio/london/`・`/portfolio/new-york/` 等 6 本は **WordPress テーマの既定デモ投稿**であり、造り手の記述ではない。 |

---

🔴 **【手順 0-b】ドメインの真正性（`CDX-93` / `CDX-185`）——「文字列がそれらしい」では採用していない**

**許された 3 経路のうち ①② がドメインを与え、③ が独立に閉じた。**

| 経路 | 実測 | 判定 |
|---|---|---|
| ① 🏢 **機関の外部リンク** | 🏢 Office de Tourisme **Arche Agglo（`ardeche-hermitage.com`）**のフィシュ `detail/domaine-marc-sorrel-37161/`（200 / 339,776 B）と 🏢 **CRT Auvergne-Rhône-Alpes（`auvergnerhonealpes-tourisme.com`）**のフィシュ（200 / 86,891 B）が、**いずれも `http://www.domainemarcsorrel.fr` への外部リンクを立てている。** | ✅ |
| ② 📧 **公的フィシュ本文のメールドメイン** | 上記 2 フィシュとも本文に **`contact@domainemarcsorrel.fr`** を刷る。 | ✅ |
| ③ 🏛 **RDAP registrant / 登記との一致** | `rdap.nic.fr/domain/domainemarcsorrel.fr`（200 / 7,794 B）: **registration `2019-05-18`**、registrant **`Julie AZZINARI` / `128BIS AVENUE JEAN JAURES / 26600 TAIN L'HEMRITAGE`**（原文の綴り誤りママ）、**administrative contact `SCEA MARC SORREL`（同住所）**。🏛 SIRENE の siège は **`128 B AVENUE JEAN JAURES 26600 TAIN-L'HERMITAGE`** で一致。 | ✅ |
| ③ の補強（**非自明な二者照合**） | RDAP registrant `Julie AZZINARI` は、🏛 SIRENE の `SCI JAZZOE`（SIREN `951824861`）の共同経営者 **`AZZANARI, JULIE`** ＋ **`SORREL, GUILLAUME BRUNO`** と一致する。`GUILLAUME BRUNO SORREL` は **`SCEA MARC SORREL` の現経営者**。**登記側から独立に二人が一致する。** | ✅ |
| 負の対照 | `rdap.nic.fr/domain/zzz-not-a-domain-xyz-9481.fr` → **404**（RDAP は実在/非実在を弁別する） | ✅ |

🔴🔴 **本件で新たに測れた罠 —— RDAP registrant が刷るメールドメインを真正性の根拠にしてはならない。**
上の RDAP registrant レコードが刷るメールは **`contact@marcsorrel.fr`** であって `domainemarcsorrel.fr` ではない。**その `marcsorrel.fr` を実測すると別物である：**

| `marcsorrel.fr` の実測 | 値 |
|---|---|
| RDAP | 200 / 7,759 B。**registration `2024-05-23`**、registrant/administrative は **`Ano Nymous`（住所欄すべて空）**、registrar **Hosting Concepts B.V. / Openprovider（ロッテルダム）**、technical **`Petar Ivanov` / `Gomotartsi 3772`（ブルガリア） / `domains@tool-domains.com`** |
| ライブ取得 | `curl` **exit code 000 / 0 バイト / ファイル生成なし** |

⚠️ **すなわち、造り手（またはその代理）が登記情報に刷ったメールドメインは、いまは無関係の匿名保持者の手にある。**ブリーフの「② フィシュ本文のメールドメイン」は**機関フィシュ本文**でしか成立せず、**RDAP 内のメール欄に適用すると誤ったドメインを掴む。**→ 新規欠陥 `CDX-393`。
🔴 なお `curl` の exit 000 / 0 バイトで **ファイルが生成されなかった**ことを `ls` で確認済み（ブリーフの「隣接エージェントの古いファイルを読む」事故を回避）。

🔍 **md5 による年代づけ対照（ブリーフ推奨の統制）——「移転したか？」の前提条件も満たしている（同一ドメイン・移転なし）**

| 捕捉 | バイト | 本文文字数 | 本文 md5 | Gréal | Méal | Rocoule |
|---|---|---|---|---|---|---|
| 📄 `2019-07-19` `/` | 14,529 | **153** | `04377c286d0e`(HTML) | 0 | 0 | 0 |
| 📄 `2021-01-28` `/home/` | 17,021 | **166** | `ee9060a62fe5`(HTML) | 0 | 0 | 0 |
| 📄 `2025-08-12` `/accueil-en-travaux/` | 44,490 | **3,855** | 本文 `b0f870fd…` | 0 | 2 | 1 |
| ✅ ライブ `/`（2026-08-09 取得） | 45,391 | **3,828** | 本文 `6833b2de…` | 0 | 2 | 1 |

🔴 **`<title>` 文字列（`Accueil en travaux – ` の 22 文字）を正規化して除くと、2025-08-12 の捕捉本文とライブ本文の md5 は `6833b2de3ea6edb41d3da2002b492c94` で完全に一致する（`equal == True`）。**
✅ **したがって「造り手のいまの散文は 2025-08-12 以降まったく変わっていない」は証明済みである。**
🔴🔴 **しかしそれは 2017 年のボトルには適用できない。**2019 年と 2021 年の捕捉は**連絡先カード 153/166 文字のみで、散文は一語も無い。**造り手の散文が Archive に現れる初出は **2025-08-12**、ヴィンテージの **8 年後**である。**本書のサイト由来の記述はいずれも「2025 年以降に造り手がそう書いている」であって、「2017 年当時そうだった」ではない。**

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Marc Sorrel` ／ `'Le Gréal,' Hermitage` ／ 2017 ／ $800 | 🔍 OBP |
| 造り手の自称 | **`Domaine Marc Sorrel`**（`<title>` および本文見出し `Le Domaine`） | ✅ |
| 現・法人 | **`MARC SORREL`**（SIRENE `nom_complet`）／ **`SCEA MARC SORREL`**（RDAP 管理連絡先の `org`）。`nature_juridique` **6597 ＝ SCEA（société civile d'exploitation agricole）** | 🏛 / ✅ |
| SIREN ／ siège SIRET | **`503805954`** ／ **`50380595400016`** | 🏛 |
| NAF | **`01.21Z`（Culture de la vigne）**、NAF2025 `01.21Y` | 🏛 |
| 登記住所 | **`128 B AVENUE JEAN JAURES 26600 TAIN-L'HERMITAGE`**（commune INSEE **`26347`**、座標 `45.069263, 4.840233`） | 🏛 |
| 造り手が刷る住所 | **`128 bis, avenue Jean-Jaurès 26600 Tain-l'Hermitage`** ／ `Tel : +33 4 75 07 10 07` ／ `contact(a]domainemarcsorrel.fr` | ✅ |
| 設立 ／ 状態 | **`2007-08-31`** ／ **`A`（活動中）・`date_fermeture` 無し**・雇用者（`caractere_effectif` 有・`tranche_effectif_salarie` 01）・IDCC **7024** | 🏛 |
| 経営者 | **`SORREL, MARC JEAN MARIE`** ＋ **`SORREL, GUILLAUME BRUNO`**（2 名連記） | 🏛 |
| 前身法人 | **`MARC SORREL`** SIREN **`332295229`**、`nature_juridique` **1000 ＝ entreprise individuelle**、同一住所、**`1985-01-01` 設立 → `2007-08-31` 閉鎖（`etat_administratif: C`）** | 🏛 |
| 別名（実測） | `MARC SORREL`（TTB COLA の BRAND 欄）／ `DOMAINE MARC SORREL`（TTB COLA の BRAND 欄、2024 年 1 件） | 🏛 |
| ⚠️ 使ってはいけない別名 | **`marcsorrel.fr`**（造り手のドメインではない。上記 `CDX-393` 参照） | ⚠️ |

🔴 **【生産者同定 — 世代分裂の切り分け】ブリーフの警告どおり、Tain-l'Hermitage には Sorrel 姓の登記が複数ある。どの軸で何を排除したかを分けて書く。**

🏛 `recherche-entreprises`（SIRENE）で **`q=sorrel` × `activite_principale=01.21Z`（全フランス）** を実測 → **total 6 件**。うち Tain-l'Hermitage は 3 件、他 3 件は Vaucluse / Médoc。

| SIREN | 名称 | NAF | 状態 | 設立 → 閉鎖 | 住所 | **2017 年ヴィンテージとの関係** | 排除軸 |
|---|---|---|---|---|---|---|---|
| **`503805954`** | **MARC SORREL**（SCEA） | 01.21Z | **A** | **2007-08-31 →（継続）** | 128 **B** av. Jean Jaurès | ✅ **2017 年に唯一活動していたブドウ栽培法人。本行の 2017 年を申告した主体はこれである。** | — |
| `332295229` | MARC SORREL（EI） | 01.21Z | **C** | 1985-01-01 → **2007-08-31** | 128 **B** av. Jean Jaurès | ❌ **2017 年時点で既に 10 年閉鎖済み。** | **日付軸** |
| `998990501` | **SCEA R. SORREL** | 01.21Z | A | **2025-12-15 →** | 128 av. Jean Jaurès（"B" 無し） | ❌ **ヴィンテージの 8 年後に設立。2017 年を申告しえない。**経営者は `SORREL (RICHARD), MARIE-FRANCOISE` ＋ **`SORREL, ROMAIN GUILLAUME PHILIPPE`**（`MARC SORREL` の経営者 2 名とは別人） | **日付軸** |

🔴 **NAF だけでは何も排除していない**（ブリーフの補正 1 を遵守）。**排除は ①設立/閉鎖日 と ②経営者の同一性 という構造で行い**、加えて 🏛 Agence Bio（後述、`?siret=` facet を正の対照で証明済み）で 3 SIRET とも独立に照会している。

❓ **未解決 —— 「もう一方の Sorrel 家（Jean-Michel 系）」は SIRENE 上にブドウ栽培法人として存在しない。**
🏛 `q=jean-michel sorrel`（全フランス、total 11）を実測すると、Tain-l'Hermitage の該当は **`LE PETIT CEDRE`（`984772590`, NAF **68.20B**）**、**`SCI LE GRAND CEDRE`（`400101663`, **68.20B**）**、**`SCI J.M.S.`（`434072120`, **68.20B**）**、**`JEAN SORREL`（`306374828`, **68.32A**、`SORREL, JEAN MICHEL LOUIS`、**2025-12-31 閉鎖**）** のみで、**いずれも不動産の法人格であって栽培法人ではない。**🏛 `q=sorrel & departement=26`（total 22）でも 01.21Z は上表の 3 件だけ。
⚠️ **本書はこれを「Jean-Michel Sorrel のドメーヌは存在しない」とは読まない。**読めるのは「**SIRENE に、その名で登記されたブドウ栽培法人が無い**」までである。**本行（`Marc Sorrel` / `Le Gréal` / 2017）の帰属は上表で一意に決まるので、この未解決は本行の結論を動かさない。** → §Open Questions

## Overview

✅ Domaine Marc Sorrel は **Tain-l'Hermitage の町中（128 bis, avenue Jean-Jaurès）に本拠を置く**、エルミタージュ丘陵の小規模自社元詰めドメーヌである。
✅ 造り手自身の記述は「**Marc Sorrel, vigneron depuis 1984**」「**L'exploitation existe depuis 1928, date de la création du Domaine par le grand-père de Marc, Félix, notaire à Tain-l'Hermitage**」であり、**1928 年創業／1984 年から Marc の代**という 2 つの年号だけを自ら刷っている。
✅ 造り手が名指しする畑は **`Le Méal`（「le coeur du cru」、`gros galets` の土壌）** と **`les Rocoules`（白、「confidentiel, puissant et racé」）** の 2 つ。
🏛 法人としては **1985-01-01 に個人事業として登記され、2007-08-31 に SCEA へ組み替えられている**。現在の経営者は **Marc Jean Marie Sorrel と Guillaume Bruno Sorrel の 2 名連記**である。
⚠️ **OBP 行のキュヴェ名 `Le Gréal` は、造り手の現行サイト全文（本文 3,828 文字）に 0 回しか出てこない**（`Gréal`・`Greal` 双方、大文字小文字・アクセント無視で 0）。**キュヴェの記述は造り手側に存在しない。**

## History

| 年 | 事実 | 層 |
|---|---|---|
| **1928** | ✅ `L'exploitation existe depuis 1928` —— Marc の祖父 **Félix Sorrel（Tain-l'Hermitage の公証人 `notaire`）** による創設。 | ✅ |
| **1984** | ✅ `Marc Sorrel, vigneron depuis 1984`（造り手自身の表現）。 | ✅ |
| **1985-01-01** | 🏛 個人事業 `MARC SORREL`（SIREN `332295229`）の登記設立日。 | 🏛 |
| **2007-08-31** | 🏛 **同日付で個人事業が閉鎖され、SCEA `MARC SORREL`（SIREN `503805954`）が設立されている**（閉鎖日と設立日が同一日）。**法人の承継であって、事業の中断ではない。** | 🏛 |
| **2017** | 🔍 本行のヴィンテージ。申告主体は SCEA `503805954`。 | 🔍 |
| **2019-05-18** | 🏛 `domainemarcsorrel.fr` の RDAP registration。**造り手のウェブ上の署名層はこの日以降にしか存在しない。** | 🏛 |
| **2025-12-15** | 🏛 同一番地に別法人 **`SCEA R. SORREL`** が設立（経営者は Marie-Françoise Sorrel-Richard と Romain Sorrel）。**本行とは無関係だが、今後の行では取り違えの危険がある。** | 🏛 |

⚠️ **「2019 年に Marc から Guillaume へ承継された」という記述が観光系・流通系の頁に見られるが、一次資料で確認できない。**🏛 SIRENE の経営者欄は **2026-08-09 現在も Marc と Guillaume の 2 名連記**であり、単独承継を示していない。**本書はこれを事実として書かない。** → §Open Questions

## Location

| 項目 | 実測 | 層 |
|---|---|---|
| 本拠（登記・自称とも一致） | **Tain-l'Hermitage、Drôme（26）** | 🏛 ✅ |
| commune コード | **`26347`**。🏛 `geo.api.gouv.fr/communes/26347` → `Tain-l'Hermitage` / `codesPostaux: ["26600"]` / 人口 5,915。**正の対照 `26281` → `Romans-sur-Isère`（正しく別コミューン）、負の対照 `99999` → HTTP 404。**（ブリーフの「誤コードが 200 で別コミューンを返す」型を回避） | 🏛 |
| AOC Hermitage の地理的領域 | 🏛 INAO 製品頁: `L'aire de production s'étend essentiellement sur la commune de Tain-l'Hermitage et déborde légèrement sur les communes limitrophes de Crozes-Hermitage et Larnage (Drôme).` | 🏛 |
| 丘の性格 | 🏛 INAO: 花崗岩塊がローヌによって切り離された「îlot」、南向きの段丘とムレ（石積み）。**2013 年に `site classé`（国の指定景観）**。 | 🏛 |
| 造り手の自記述 | ✅ `Côtes-du-Rhône septentrionales, rive gauche du Rhône à hauteur du 45ème parallèle`／`Microclimat d'influence méditérannéenne donné par l'exposition plein sud du coteau`（綴りは原文ママ） | ✅ |
| 名指しされる区画 | ✅ **`Le Méal`**（`le coeur du cru`、`un sol de gros galets`）／ ✅ **`les Rocoules`**（白） | ✅ |

🔴🔴 **canonical の位置記述はここで反証される。**canonical 2 件が共有する `description` は **「マルク・ソレルは**クロゾ＝エルミタージュ**のドメーヌ」**と書くが、🏛 SIRENE の siège も ✅ 造り手自身が刷る住所も **Tain-l'Hermitage** である。**Crozes-Hermitage は隣接する別コミューンかつ別 AOC 名であり、この記述は誤り。**（AOC Hermitage の領域が Crozes-Hermitage コミューンに「わずかにはみ出す」ことは INAO が述べているが、それは**ドメーヌの所在**の話ではない。）→ §Canonical Conflict ④

## Farming

🔴 **本節は「造り手が沈黙し、登記が陰性」という測定結果そのものである。埋めていない。**

| 照会先 | 対照 | 実測 | 判定 |
|---|---|---|---|
| 🏛 **Agence Bio opendata**（`opendata.agencebio.org/api/gouv/operateurs/`） | **正の対照**: `?nom=chapoutier` → `nbTotal 19`（`M.CHAPOUTIER` 等、`datePremierEngagement` 付き）。**facet 証明**: Agence Bio 自身が返した `siret=43558047700147` を投げ返す → `nbTotal 1`、返却 `siret` も一致（＝`?siret=` は実在する facet）。**負の対照**: `?siret=99999999999999` → `nbTotal 0` | `?siret=50380595400016`（現 SCEA）→ **`nbTotal 0`**／`?siret=33229522900014`（旧 EI）→ **`nbTotal 0`**／`?siret=99899050100012`（SCEA R. SORREL）→ **`nbTotal 0`** | 🏛 **有機認証の登録なし（新旧両 SIRET で照会済み）** |
| 🏛 Agence Bio `?nom=sorrel` | 上記と同一セッション | **`nbTotal 4`** ——`SORREL GEORGES FELIX`(35020871600018, Upie 26120, ARRETEE)／`MONSIEUR JACQUES SORREL`／`MONSIEUR VIVIEN SORREL`／`SORREL-WEIHRETER Félice`(82074642800011, Upie)。**いずれも SIRET が一致せず、Tain-l'Hermitage のブドウ栽培者でもない。** | 🏛 **同姓の他人。取り違え注意** |
| 🏛 **Demeter France** `adherents-sitemap.xml` | 会員 **993 件**。正の対照 `chapoutier` **9**／`pontet-canet` **1**／`huet` **1**／`rossignol` **2** | `sorrel` **0**／`marc-sorrel` **0** | ⚠️ **「見つからない」であって「認証されていない」ではない**（Demeter は登記社名スラッグで索引するため） |
| 🏛 **Biodyvin** `/fr/liste-des-membres-biodyvin.html`（200 / 114,521 B） | 正の対照 `zind` **1**／`trapet` **2**／`huet` **1** | `sorrel` **0** | ⚠️ 同上（対照は生存） |
| 🏛 `recherche-entreprises` `complements.est_bio` | — | `503805954` → **`false`** | ⚠️ **単独では有機不在の証拠にならない**（ブリーフの既知の罠）。**上の Agence Bio 実測と合わせて初めて言える。** |
| ✅ 造り手の署名層 | 全文 3,828 文字 | **`bio`・`biologique`・`biodynam`・`HVE`・`lutte raisonnée` いずれも本文に現れない** | ✅ **造り手は農法について一言も書いていない** |

✅ **したがって言えるのは：栽培の考え方については造り手自身が公表しておらず、公的な有機・ビオディナミの登録も（新旧両法人で）存在しない。それだけである。**
⚠️ **検索エンジンの要約や観光系・小売系の頁が「organic options」等と書く例があるが、これは一次資料に対応がない。フロアで言ってはならない。** → §Staff Notes

## Winemaking

⚠️ **造り手は醸造について一切公表していない。**サイト本文（3,828 文字）に樽・新樽比率・除梗・MLF・熟成期間の記述は無い。Archive 側にも造り手発行の PDF は **0 本**。
🏛 AOC の枠として言えるのは 2024-12-10 homologué の cahier des charges から確認できる範囲のみ（下記 §Important Cuvées）。
🔴 **canonical の `winemaking` は本行のレコード（`sorrel-le-greal-2017`）には存在しない**（欠落 14 フィールドの一つ）。白の姉妹レコードにある `「マルサンヌ100%。木樽での発酵・熟成。長期間の澱熟成。」` は**別ワインの記述であり、赤の Le Gréal に転用してはならない。**

## Style

⚠️ **造り手は自社ワインのテイスティング記述を公表していない。**サイトが述べるのは品種一般論とエルミタージュ史のみである。
🏛 INAO 製品頁の AOC 一般記述（**造り手固有ではない**）: 赤は `une couleur intense, des arômes riches, expressifs, complexes, généralement de fruits mûrs, d'épices, de sous bois. En bouche, ils sont puissants et tanniques. Cet équilibre leur confère une bonne capacité de garde.`
✅ 造り手が Syrah について述べる一般論: `parfums de violette, de cuir, de cassis` と `une structure parfaitement équilibrée`、`une lenteur d'évolution`。**これは品種論であって Le Gréal の味の記述ではない。**
✅ 造り手が `Le Méal` について述べる唯一の性格づけ: `le vin le plus velouté et le plus parfumé de l'appellation`（アペラシオン中もっともビロード状で香り高い）。**Le Gréal は Le Méal を含むと流通では言われるが、造り手はそう書いていない** → §Open Questions
🔴 canonical の `tasting` / `tasting_en` は本行のレコードに **存在しない**。白のレコードのそれ（白桃・アプリコット・蜂蜜・アーモンド）は **白の記述であり、$800 の赤に流用すると虚偽になる。**

## Important Cuvées

### `Le Gréal`, Hermitage rouge 2017 —— OBP 行そのもの（`obp-beverage-2026-08:342b26cfd3` / $800）

🔴 **法令上の位置づけ（homologué テキストで節ごとに確認した。PNO は引用していない）**

| 項目 | 実測 | 層 |
|---|---|---|
| 参照した文書 | `https://info.agriculture.gouv.fr/boagri/document_administratif-44a11782-ba80-4c0e-85ef-6acd35675371/telechargement` —— **INAO 製品頁 `hermitage-…-rouge-21961` 自身が張っているリンク**（ドメイン推測ではない）。HTTP 200 / **359,829 B** / `application/pdf` / 14 頁 / 抽出 40,438 文字 | 🏛 |
| **束ね（バンドル）検査** | 見出し `Cahier des charges de l'appellation d'origine contrôlée « … »` の出現は **`HERMITAGE` の 1 回のみ**。文中の他アペラシオン語数は `CROZES` 2・`CORNAS` 1（いずれも隣接コミューン／隣接 AOC への言及箇所）で、**`POMEROL` 0・`BOURGOGNE` 0・`JURANÇON` 0・`SAINT-JULIEN` 0・`CASSIS` 0・`SAINT-JOSEPH` 0。単一アペラシオン文書であることを確認した。** | 🏛 |
| **homologation ヘッダ** | `Cahier des charges de l'appellation d'origine contrôlée « HERMITAGE » ou « L'HERMITAGE » ou « ERMITAGE » ou « L'ERMITAGE »` / **`Homologué par l'arrêté du 10 décembre 2024, publié au JORF du 12 décembre 2024`** / `Publié au BO agri du MASAF le 19 décembre 2024`（＝ PNO ドラフトではない） | 🏛 |
| AOC の由来 | `initialement reconnue comme appellation d'origine par le jugement du tribunal de Valence en date du 25 juin 1936 et reconnue comme appellation contrôlée par le décret du 4 mars 1937` | 🏛 |
| 🔴 **2017 年ヴィンテージに適用された法文** | **上記 2024 年の arrêté ではない。**🏛 Légifrance `JORFTEXT000028266908` は **`Décret n° 2013-1095 du 29 novembre 2013 modifiant le décret n° 2011-1806 du 6 décembre 2011 relatif à l'appellation d'origine contrôlée « Hermitage » …`** であり、その第 1 条は `Le 3° du X du chapitre Ier du cahier des charges … homologué par le décret du 6 décembre 2011 susvisé, est remplacé par …` と述べる。**すなわち 2017 年収穫時に効力を持っていたのは「décret n° 2011-1806 du 6 décembre 2011 が homologué した cahier des charges（décret n° 2013-1095 du 29 novembre 2013 等により改正）」である。** | 🏛 |
| ⚠️ **本書の限界（明示）** | **下に引く XII 条の文言は 2024-12-10 homologué 版から取ったものであり、2011/2013 版の同条を逐語で照合できていない。**INAO 製品頁は 2024 年の arrêté しか本文表示せず、2011 年版 CDC の本文への稼働経路を本セッションでは得られなかった。**「2017 年当時も同一文言だった」とは書かない。** | ⚠️ |

🔴 **「lieu-dit か、キュヴェ名か」——CDC を節ごとに読んだ結果**

CDC 第 I 章 **XII 条「Règles de présentation et étiquetage」2°** の実測（2024 年版）:

> `b) - L'étiquetage des vins bénéficiant de l'appellation d'origine contrôlée peut préciser le nom d'une unité géographique plus petite, sous réserve : - qu'il s'agisse d'un lieu-dit cadastré; - que celui-ci figure sur la déclaration de récolte.`

🔍 **本文全体の語数を、ハイフン・ダイアクリティカル・アポストロフィ・詰まりの 4 変形すべてで振って実測した**（`lieu-dit` 1 ／ `lieu -dit` 0 ／ `lieudit` 0 ／ `unité géographique` 2 ／ `unite geographique` 0 ／ `étiquetage` 3 ／ `etiquetage` 0）:

| 語 | CDC 内出現数 |
|---|---|
| `cuvée` | **0** |
| `Gréal` / `Greal` | **0 / 0** |
| `Méal` / `Meal` | **0 / 0** |
| `lieu-dit` | **1**（上記 XII-2°-b のみ） |

✅ **したがって節ごとの結論は 2 つに割れる。**
1. **ラベルに小地名（lieu-dit）を刷ることは、AOC Hermitage の CDC が明示的に許している** —— ただし **① 地籍登録された lieu-dit であること ② 収穫申告に載っていること** の 2 条件付き。**décret は上記のとおり（2017 年ヴィンテージ＝2011-1806 系、現行＝2024-12-10 の arrêté）。**
2. 🔴 **`Le Gréal` は CDC のどこにも現れず、CDC は `cuvée` という語自体を 0 回しか使わない（＝一度も使わない）。**つまり **`Le Gréal` は CDC が規律する「小地名表示」ではなく、CDC の外にある商業的キュヴェ名（nom de fantaisie）である。**🔴 **「Le Gréal は AOC が認めた lieu-dit だ」と言ってはならない。**（TTB COLA 側でも `Le Gréal` は **Fanciful Name 欄**に入っており、Brand 欄ではない —— 下表。）
⚠️ **`Le Gréal` が `Le Méal` と `Les Greffieux` の 2 つの mas の縮約である、という流通で広く流布した説明は、造り手の署名層にも CDC にも根拠が無い。**本書は採らない。 → §Open Questions

🔴 **【この造り手は赤のエルミタージュを何本詰めているか】——「1 本ではない」ことが測定で出た**

🏛 **TTB COLA**（`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search`、`searchCriteria.productOrFancifulName` ＋ `searchCriteria.productNameSearchType`、期間 `01/01/2012`–`08/09/2026`）
✅ **正の対照は生存**: `BOLLINGER` → **B=292 / F=3 / E=295**。✅ **負の対照**: `ZZQQXX9481` → **B/F/E とも count 行なし・本文 12,548 B（3 型でバイト同一）**。
🔴 **B/F/E は入れ子でない**（ブリーフ通り再現）: `SORREL` → **B=1 / F=7 / E=8**、`MARC SORREL` → **B=13 / F=count なし / E=13**、`GREAL` → **B=count なし / F=1 / E=1**。**3 型すべてを走らせなければ 0 は偽である。**

BRAND = `MARC SORREL` の承認（`MARC SORREL` / B・13 件、実行取得した全行）:

| Completed | Fanciful Name | Class/Type Desc | 許可番号 |
|---|---|---|---|
| 2015-02-04 | *(なし)* | TABLE RED WINE | NY-I-15547 |
| 2018-07-25 | *(なし)* | TABLE RED WINE | CA-I-16655 |
| 2020-04-16 | *(なし)* | DESSERT/PORT/SHERRY/(COOKING) WINE | NY-I-1335 |
| 2020-04-16 | *(なし)* | DESSERT/PORT/SHERRY/(COOKING) WINE | NY-I-1335 |
| 2020-04-16 | *(なし)* | TABLE WHITE WINE | NY-I-1335 |
| 2020-04-16 | *(なし)* | TABLE RED WINE | NY-I-1335 |
| 2020-04-16 | **LE GREAL** | DESSERT/PORT/SHERRY/(COOKING) WINE | NY-I-1335 |
| 2020-04-16 | **LES ROCOULES** | DESSERT/PORT/SHERRY/(COOKING) WINE | NY-I-1335 |
| 2023-06-05 | **LE GRÉAL** | DESSERT/PORT/SHERRY/(COOKING) WINE | CA-I-15220 |
| 2023-12-04 | *(なし)* | TABLE RED WINE | GA-I-21116 |
| 2023-12-19 | *(なし)* | TABLE RED WINE | CA-I-23488 |
| 2024-07-31 | **LE GREAL** | DESSERT/PORT/SHERRY/(COOKING) WINE | IL-I-15117 |
| 2025-11-20 | **LES ROCOULES** | DESSERT/PORT/SHERRY/(COOKING) WINE | CA-I-23488 |

さらに `GREAL` / E で **BRAND = `DOMAINE MARC SORREL` / Fanciful = `GREAL`（2024-08-09、CA-I-3734）** が 1 件。

✅ **読み取れること（これ以上は読まない）**
- **`Le Gréal` と `Les Rocoules` は Fanciful Name 欄に入る名前つきキュヴェである。**
- 🔴 **`Fanciful Name` 欄が空の `TABLE RED WINE` が 5 件あり、`LE GREAL` の承認と同じ年（2020）にも並存する。つまりこの造り手は米国流通に、キュヴェ名を持たない赤も別途出している。**
- ⚠️ **COLA の `Class/Type Desc` は appellation を持たない。**`LE GRÉAL` が `DESSERT/PORT/SHERRY/(COOKING) WINE` に分類されているのは **TTB 側のコード運用の産物であって、ワインの性質ではない。フロアで絶対に引用してはならない。** → §Staff Notes
- 🔴 **`GREAL`（アクセント無し）と `GRÉAL`（U+00E9）が同一登録簿内に併存する。**綴り 1 種で検索した 0 は偽である（実測：`GREAL`/B は count 行なし、`GREAL`/E は 1 件）。

🔍 **本行が「もう 1 本の赤」と取り違えられる危険はあるか —— 結論：本行については無い。**
メニューは **`'Le Gréal,' Hermitage`** と**キュヴェ名を印字している**ため、名前を持たない赤とは印字だけで分離できる。**ブリーフが警告した「メニューデータで分離できない 2 本」の型には該当しない。**
⚠️ **ただし将来 OBP が `Hermitage` とだけ印字した Marc Sorrel の赤を載せた場合、canonical には受け皿レコードが存在しない**（canonical の Sorrel は白 1・Le Gréal 1 の計 2 件のみ）。そのときは分離不能になる。→ §Open Questions（物理ラベル確認タスク）

### `Les Rocoules`, Hermitage blanc

✅ 造り手が名指しする 2 つ目の畑。`A deux pas du Méal, les Rocoules donnent un blanc confidentiel, puissant et racé, d'une incontournable finesse.`
🏛 TTB COLA に Fanciful Name として 2 件（2020-04-16 / 2025-11-20）。
🔍 **canonical の `sorrel-hermitage-blanc`（`vintage: "NV"`）はこの白に対応する可能性が高いが、その `name` は `"Hermitage Blanc"` で `Les Rocoules` を含まず、OBP 行も存在しない。**⚠️ **その `terroir` フィールドは区画名を `Torbes, L'Écueil` と綴るが、造り手が刷るのは `Le Méal` と `les Rocoules` である。**照合できていない。

## Staff Notes

**core 3（この 3 つだけは言い切ってよい）**
1. ✅ **「Tain-l'Hermitage の町中にある、1928 年創業の小さな家族ドメーヌです。Marc Sorrel は 1984 年から造り手です」** —— 造り手自身が刷っている 2 つの年号と本拠地。🏛 登記の住所・commune（26347）とも一致。
2. 🏛 **「エルミタージュは丘そのものが AOC で、産地はほぼ Tain-l'Hermitage 一村に収まります。1936 年のヴァランス裁判所判決を経て 1937 年に AOC になった、ローヌ北部の 17 crus のひとつです」** —— INAO の記述と CDC 第 I 章 I の文言に一致。
3. ✅ **「造り手が自ら名を挙げる畑は 2 つだけ ——『le coeur du cru』と呼ぶ `Le Méal`（大きな丸石の土壌）と、白の `Les Rocoules` です」** —— サイト本文そのまま。

⚠️ **must-not-say —— 本ドシエは薄い。薄いドシエほどここが効く。**

1. 🔴🔴 **「クロゾ＝エルミタージュのドメーヌです」と言ってはならない。**canonical がそう書いているが、🏛 登記の siège も ✅ 造り手の刷る住所も **Tain-l'Hermitage** である。
2. 🔴🔴 **canonical の白のコメント（白桃・アプリコット・蜂蜜・アーモンド／マルサンヌ 100%／木樽発酵・澱熟成）を、この $800 の赤に使ってはならない。**それは `sorrel-hermitage-blanc` の記述が **md5 バイト同一で流用されているだけ**で、`Le Gréal` について書かれた文章ではない。**`Le Gréal` は赤（Syrah）である。**
3. 🔴 **「Le Gréal は AOC が認めた lieu-dit（畑名）です」と言ってはならない。**2024-12-10 homologué の CDC 全文に `Gréal` は 0 回、`cuvée` も 0 回。CDC が許すのは「地籍登録された lieu-dit かつ収穫申告に記載」という条件付きの小地名表示であり、`Le Gréal` はそれに当たらない商業的キュヴェ名である（TTB でも Fanciful Name 欄）。
4. 🔴 **「Le Gréal は Le Méal と Les Greffieux のブレンドで、名前はその 2 つの縮約です」と言ってはならない。**広く流布しているが、造り手の署名層にも公的文書にも根拠が無い。言うなら「そう言われていますが、造り手自身は公表していません」まで。
5. 🔴 **「ビオ／ビオディナミです」「オーガニック認証を取っています」と言ってはならない。**🏛 Agence Bio を **新旧両 SIRET**（`50380595400016` / `33229522900014`）で照会して `nbTotal 0`（`?siret=` facet は Agence Bio 自身が返した SIRET を投げ返して実在を証明済み、負の対照 `99999999999999` → 0）。Demeter 993 会員・Biodyvin 会員一覧にも 0（両者とも正の対照は生存）。**造り手は農法について一言も書いていない。**
6. 🔴 **「デザートワイン／甘口です」と絶対に言ってはならない。**TTB COLA が `LE GRÉAL` を `DESSERT/PORT/SHERRY/(COOKING) WINE` に分類しているのは **TTB のコード運用の産物**である。
7. ⚠️ **「2019 年に息子の Guillaume が継ぎました」と断定してはならない。**🏛 SIRENE の経営者欄は 2026-08-09 現在も **Marc と Guillaume の 2 名連記**である。
8. ⚠️ **「公式サイトにこう書いてあります」を 2017 年の話として使ってはならない。**造り手のドメインは **2019-05-18 登録**、散文が Archive に現れる初出は **2025-08-12**（2019・2021 の捕捉は連絡先カード 153/166 文字のみ）。**2017 年産のボトルと同時代の造り手の記述は、この世に見つからなかった。**
9. ⚠️ **`marcsorrel.fr` を「公式」として案内してはならない。**匿名保持者名義（2024-05-23 登録、ブルガリアの技術連絡先）で、ライブ取得は 0 バイト。公式は **`domainemarcsorrel.fr`**。
10. ⚠️ **Tain-l'Hermitage の同番地に `SCEA R. SORREL`（2025-12-15 設立）が別に存在する。**別法人・別経営者であり、2017 年のボトルとは無関係。

## Akio's Insight

## Canonical Conflict

🔴 **1 件。`exact` / `1.0` の行でありながら、JOIN 軸は正しく CONTENT 軸が壊れているという型である。**

### CC-1 `sorrel-le-greal-2017` が `sorrel-hermitage-blanc` の散文をバイト同一で保持している

① **衝突する canonical ID** —— `sorrel-le-greal-2017`（本行のマッチ先）と `sorrel-hermitage-blanc`。
② **重複に見える理由** —— 両者は別のワイン（赤 `Rouge` / 白 `Blanc`）だが、**`description` と `description_en` が md5 バイト同一**である。フィールド単位の md5 実測:

| フィールド | `sorrel-hermitage-blanc` | `sorrel-le-greal-2017` | 判定 |
|---|---|---|---|
| `producer` | `c7d73d41` | `c7d73d41` | 同一（正しい） |
| `description` | `35258da6` | `35258da6` | 🔴 **バイト同一** |
| `description_en` | `9bee92ce` | `9bee92ce` | 🔴 **バイト同一** |
| `color` | `b2ab8bfa`（Blanc） | `e057b86b`（Rouge） | 差異あり |
| `name` | `Hermitage Blanc` | `"Le Gréal"` | 差異あり |
| `vintage` | `NV` | `2017` | 差異あり |

③ **証拠** ——
- 🔍 **散文の全 928 件走査**: この `description` 文字列を持つレコードは **2 件・1 生産者**（＝両者のみ。他生産者へのボイラープレート拡散は **無し**）。`description_en` も同じ 2 件。`aging` / `terroir` / `winemaking` / `tasting` は白のレコードにしか無く、**それぞれ 1 件・1 生産者**（＝ブリーフが警告した「4 レコード / 3 生産者 / 4 アペラシオンで同一の `aging` 文字列」型のボイラープレートは、**この生産者では検出されなかった**）。
- 🔴 **流用された本文は白の話しかしていない。**「エルミタージュ・ブランはマルサンヌ主体（時にルーサンヌを混醸）の白ワインで…」。**赤の `Le Gréal` について一語も無い。**
- 🔴 **同時に空スケルトンでもある。**`sorrel-le-greal-2017` は 17 フィールドしか持たず、白のレコードに対して **`grapes` `aging` `dosage` `drinking_window` `food_pairings` `obp_note` `obp_note_en` `points` `tasting` `tasting_en` `terroir` `terroir_en` `winemaking` `winemaking_en` の 14 フィールドを欠く。**🔴 **`grapes` すら無い。**
- 🔴 **流用本文の頭の主張が一次資料と矛盾する。**「クロゾ＝エルミタージュのドメーヌ」——🏛 SIRENE siège・✅ 造り手の刷る住所とも **Tain-l'Hermitage**。
- 🔍 `classification` の実測: 白 `"Hermitage AOC"` ／ 赤 `"Hermitage"`（`subregion` と md5 同一 `0198af6d`）。**同一 AOC の 2 レコードで表記が割れている。**
④ **OBP への影響** —— 本行は **$800 の 1 本**。フロア担当が canonical をそのまま読むと、**赤の高額ボトルに白の品種（マルサンヌ）と白の香り（蜂蜜・アーモンド）を語り、所在地を Crozes-Hermitage と誤って述べる。**すなわち**「何も偽を言わずに語れる」という 70% の定義を、canonical だけでは満たせない。**
⑤ **推奨（実行しない）** —— (a) `sorrel-le-greal-2017` の `description` / `description_en` を**削除して空にする**（赤の記述が用意できるまで、白の文章を残すより空の方が安全）。(b) `description` 内の「クロゾ＝エルミタージュのドメーヌ」を **Tain-l'Hermitage** に訂正する（白のレコード側にも同じ誤りが在る）。(c) `classification` を 2 レコードで統一する。**いずれも本書は実行していない。**
⑥ **確信度** —— **高**。md5 のバイト同一は機械測定であり、所在地の反証は 🏛 登記 と ✅ 造り手の署名層の 2 独立源で一致する。

🔴 **本行から出る一般的な教訓（`CDX-392`）**: **`match_state: exact` / `confidence: 1.0` は、JOIN が正しいことすら保証していないが、本件では JOIN は正しかった。壊れていたのは CONTENT である。両軸を必ず分けて測ること。**

## Sources

**✅ 造り手の署名層（`domainemarcsorrel.fr`、真正性は §手順 0-b で 3 経路確認）**
- ✅ `https://www.domainemarcsorrel.fr/`（2026-08-09 取得・200 / 45,391 B / 本文 3,828 文字）—— `Le Domaine`・品種・`Histoire de l'Hermitage`・`Contact`。**サイトの実質的なページはこれ 1 枚のみ**（サイトマップ実測 3 URL）。
- ✅ `https://www.domainemarcsorrel.fr/robots.txt`（200 / 125 B / `text/plain`、本文に `User-agent:` を確認）
- ✅ `https://www.domainemarcsorrel.fr/wp-sitemap.xml` → `-posts-page-1.xml`（2 URL）／`-posts-post-1.xml`（1 URL）
- 📄 `web.archive.org/web/20250812212107id_/…/accueil-en-travaux/`（200 / 44,490 B）—— **本文 md5 がライブと一致**（`<title>` 正規化後）
- 📄 `web.archive.org/web/20190719122312id_/…/`（200 / 14,529 B・本文 153 文字）／ 📄 `…/20210128010547id_/…/home/`（200 / 17,021 B・本文 166 文字）—— **いずれも連絡先カードのみ**

**🏛 公的登記・法令**
- 🏛 `recherche-entreprises.api.gouv.fr/search` —— SIREN `503805954` / `332295229` / `998990501`、および `q=sorrel&activite_principale=01.21Z`（total 6）、`q=sorrel&departement=26`（total 22）、`q=jean-michel sorrel`（total 11）、`activite_principale=01.21Z&code_postal=26600`（total 193）
- 🏛 `geo.api.gouv.fr/communes/26347`（正の対照 `26281`、負の対照 `99999` → 404）
- 🏛 `info.agriculture.gouv.fr/boagri/document_administratif-44a11782-ba80-4c0e-85ef-6acd35675371/telechargement` —— **AOC Hermitage cahier des charges、`Homologué par l'arrêté du 10 décembre 2024`**（359,829 B / 14 頁 / 40,438 文字、単一アペラシオン文書であることを検査済み）
- 🏛 `www.legifrance.gouv.fr/jorf/id/JORFTEXT000028266908` —— `Décret n° 2013-1095 du 29 novembre 2013 modifiant le décret n° 2011-1806 du 6 décembre 2011 …`（**2017 年ヴィンテージに適用された法文の同定に使用**）
- 🏛 `www.inao.gouv.fr/produit/hermitage-ou-ermitage-ou-lhermitage-ou-lermitage-rouge-21961`（200 / 441,526 B）—— 地理的領域・`site classé` 2013・CDC への稼働リンク
- 🏛 `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（B / F / E の 3 型すべて、正の対照 `BOLLINGER` 生存、負の対照 `ZZQQXX9481`）
- 🏛 `opendata.agencebio.org/api/gouv/operateurs/`（`?siret=` facet を投げ返しで証明、負の対照 `99999999999999` → 0）
- 🏛 `www.demeter.fr/adherents-sitemap.xml`（993 会員、正の対照 4 件生存）／ 🏛 `www.biodyvin.com/fr/liste-des-membres-biodyvin.html`（114,521 B、正の対照 3 件生存）
- 🏛 `rdap.nic.fr/domain/domainemarcsorrel.fr` ／ `rdap.nic.fr/domain/marcsorrel.fr`（負の対照 → 404）

**🏢 機関発行者（ドメイン真正性の経路 ① にのみ使用。事実の出典としては使っていない）**
- 🏢 `www.ardeche-hermitage.com/fr/catalogue/detail/domaine-marc-sorrel-37161/`（Office de Tourisme Arche Agglo）
- 🏢 `www.auvergnerhonealpes-tourisme.com/en/fiches/winery-marc-sorrel/`（CRT Auvergne-Rhône-Alpes）

**⚠️ 使わなかったもの** —— 小売・輸入元・雑誌の散文は本書に一切採っていない。検索エンジンの要約が述べた「4 世代」「2019 年に Guillaume が承継」「organic options」はいずれも一次資料に対応が無く、**事実として書いていない**（§Open Questions に落とした）。

**🔍 THÉSEUS 内部**
- `migration/out/export/db_wine_canonical.json`（928 要素・`producer` 異なり 383・読み取りのみ）
- `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行・読み取りのみ）

## Confidence

reached_70: YES

🔍 **根拠（節ごと）**

| 70% の要件 | 状態 | 根拠 |
|---|---|---|
| Identity | ✅ | 現・前身の 2 法人を SIREN/SIRET/設立日/経営者まで同定。2017 年の申告主体を一意に決定。 |
| Overview | ✅ | 造り手の署名層 2 文＋登記。 |
| Location | ✅ | commune コードを正負の対照つきで証明。canonical の所在地誤りを反証。 |
| Farming | ✅ | **「造り手が沈黙し、公的登録が新旧両 SIRET で陰性」を、facet 実在証明つき・正の対照生存下で測定した。**埋めていない。 |
| Important Cuvées（OBP 行の結び付け） | ✅ | CDC を homologué テキストで節ごとに読み、`Le Gréal` の法令上の位置を確定。TTB COLA 13 件でラベル群を実測。 |
| Staff Notes core 3 | ✅ | 3 つとも一次資料の直引き。 |
| ⚠️ must-not-say | ✅ | **10 項目。**うち 2 項目は canonical の内容そのものを止めている。 |
| Canonical Conflict | ✅ | 6 点すべて記載。実行はしていない。 |

⚠️ **70% を超えたが、超え方は「造り手について多くを言える」ではなく「言ってはならないことを正確に列挙できる」側である。**造り手の署名層は本文 3,828 文字・実ページ 1 枚しかなく、**醸造・農法・自社ワインの味は一切公表されていない。**そしてそのわずかな散文すら **2025 年以降のもの**で、2017 年のボトルとは同時代でない。

## Open Questions

1. ❓ **`Le Gréal` の畑構成。**「`Le Méal` と `Les Greffieux` の縮約」という説明は流通で広く流布しているが、✅ 造り手の署名層にも 🏛 CDC にも根拠が無い（CDC 内 `Gréal` 0 回・`Méal` 0 回）。**造り手に直接確認するか、ラベル現物を読む以外に closure の経路が見当たらない。**
2. 🔴 **【物理ラベル確認タスク】この造り手が詰める赤の本数。**🏛 TTB COLA に **Fanciful Name 欄が空の `TABLE RED WINE` が 5 件**（2015 / 2018 / 2020 / 2023 ×2）あり、`LE GREAL` の承認と同年に並存する。**COLA は appellation を持たないため、それが Hermitage rouge（無名キュヴェ）なのか Crozes-Hermitage なのかを登記側から決められない。**→ **現物のラベル（AOC 表示とキュヴェ名）を 1 本確認すれば決着する。**⚠️ **本行そのものは `'Le Gréal,'` と印字されているので分離できており、この未解決は本行の結論を変えない。**
3. ❓ **もう一方の Sorrel 家（Jean-Michel 系）の法人。**🏛 SIRENE に NAF 01.21Z で登記されたブドウ栽培法人は Tain-l'Hermitage に **`MARC SORREL`(503805954) / `SCEA R. SORREL`(998990501) / 閉鎖済み `MARC SORREL`(332295229)** の 3 件しかなく、`SORREL, JEAN MICHEL LOUIS` が名を連ねるのは **68.20B / 68.32A の不動産法人のみ**である。**「Jean-Michel Sorrel のドメーヌが存在しない」ではなく「登記からその実体を同定できない」が本書の到達点。**
4. ❓ **`SCEA R. SORREL`（2025-12-15 設立、同番地）と本ドメーヌの関係。**経営者は `SORREL (RICHARD), MARIE-FRANCOISE` ＋ `SORREL, ROMAIN GUILLAUME PHILIPPE` で、`MARC SORREL` の経営者 2 名と重ならない。**同番地・同 NAF での新設が分割なのか併存なのかを登記だけでは決められない。今後の Sorrel 行では取り違えの主因になる。**
5. ❓ **2011/2013 版 CDC 第 I 章 XII 条の逐語。**2017 年ヴィンテージに適用された法文は `décret n° 2011-1806 du 6 décembre 2011`（`décret n° 2013-1095` 等で改正）と同定できたが、**その本文への稼働経路が本セッションで得られず、étiquetage 条項を 2024 年版でしか読めていない。**本書は「2017 年当時も同文だった」とは書いていない。
6. ❓ **承継の実態。**「2019 年に Guillaume が承継」という記述が観光・流通側に見られるが、🏛 SIRENE は 2026-08-09 現在も Marc と Guillaume の 2 名連記であり、`domainemarcsorrel.fr` の RDAP registration が 2019-05-18 であること以外に 2019 年の節目を裏づける一次資料が無い。
7. ❓ **canonical `sorrel-hermitage-blanc` の `terroir` が綴る区画名 `Torbes, L'Écueil`。**✅ 造り手が刷るのは `Le Méal` と `les Rocoules` であり、🏛 CDC にもこれらの語は無い。**出所不明。**本書は照合できていない（当該レコードは OBP 行を持たないため escalate はしていない）。
