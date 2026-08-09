# Domaine Arlaud

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 3,463,414 バイト・928 要素）に `producer == "Domaine Arlaud"` を持つレコードは実測 2 件**（`arlaud-gevrey-chambertin-2023` / `arlaud-les-sentiers-2021`）。**全文字列走査（`arlaud` を小文字化して JSON 全体に対して照合）では 3 件**——3 件目は `cyprien-arlaud-oka-bourgogne-rouge-2023`（`producer: "Cyprien Arlaud"`）。⚠️ **この 3 件目は重複ではない**（§Canonical Conflict `C-2` で登記により証明）。
> 🔍 canonical の `producer` 異なり数は**実測 383**。⚠️ 384 は引用しない。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> ---
>
> 🔴🔴 **本書の中心的発見——「JOIN の正しさ」と「中身の有無」は独立した 2 軸であり、本行はその 2 軸が正反対に振れている。**
>
> | 軸 | 判定 | 実測 |
> |---|---|---|
> | **① JOIN（マッチ先そのもの）** | ✅ **正しい** | 同定に関わる 9 フィールド（`producer` / `name` / `vintage` / `country` / `region` / `subregion` / `color` / `classification` / `type`）が**すべて一次資料に支持され、矛盾 0**。`Les Sentiers` は 🏛 décret n° 2011-1545 が列挙する Chambolle-Musigny の 24 premier cru climat の 1 つであることを条項単位で確認した。 |
> | **② CONTENT（中身）** | 🔴🔴 **不良。骨格ですらなく、誤った散文を 1 本抱えている。** | 存在フィールド **17**／欠落 **13**。そして**存在する唯一の散文フィールド `description` / `description_en` は、姉妹レコード `arlaud-gevrey-chambertin-2023` と md5 バイト同一**（`f570c6ac…` / `352bd6ce…`）であり、**本文はジュヴレ・シャンベルタン村名の「ラ・ジュスティス＋レ・スーヴレの 2 リュー・ディのアッサンブラージュ」を説明している。シャンボール・ミュジニー 1er Cru レ・サンティエの記述ではない。** |
>
> 🔴 **すなわち `exact` / `1.0` は、ここでも正しさの情報を持っていない——ただし今回は「空だった」のではなく「他のワインの説明が入っていた」。**バッチ 26 で観測された「0 矛盾・8 支持のスケルトン」よりも一段悪い型である。→ `CDX-322` / `CDX-323`
>
> ---
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`domainearlaud.com` → 現行 `arlaud.com`、および造り手発行の技術フィシュ PDF） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（décret n° 2011-1545・INAO 産品頁・`recherche-entreprises`/SIRENE・`geo.api.gouv.fr`・Agence Bio opendata・TTB COLA） ／ `🏢` **機関発行者**（SIVCBD-Biodyvin・Demeter France・BIVB） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | source_row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:c39903c963` | `FRANCE \| RED > BURGUNDY` | `'Les Sentiers,' Chambolle-Musigny Premier Cru` | 2021 | $760 | `exact` **1.0**（`producer:exact` / `cuvee:exact` / `vintage:exact`） |
>
> 🔍 intake の `proposed_canonical_producer` は本行では**実際に `"Domaine Arlaud"` が入っている**（ブリーフが警告する「11/26 件の null フォールバック」型ではない。intake ファイルを自分で読んで確認した）。
> 🔴 `proposed_canonical_cuvee_id` = `cuvee:domaine-arlaud-les-sentiers` は **canonical のどの `id` にも解決しない**（実レコードは `arlaud-les-sentiers-2021`）。join キーとして使っていない。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> `matchType=domain`（`prefix` + `/*` は使わない）。**`limit` は 20000 で発行し、返却 452 が limit 値と一致しないことを確認した**——切り詰めではない。
> `https://web.archive.org/cdx/search/cdx?url=domainearlaud.com&matchType=domain&output=json&fl=timestamp,original,statuscode,mimetype,digest&collapse=urlkey&limit=20000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **452**（limit 20000 に対して 452 ＝ 非切り詰め） |
> | 日付幅 | **2004-05-28 → 2026-06-10** |
> | ステータス内訳 | 200:387 / 404:57 / 302:4 / 301:3 / `-`:1 |
> | ホスト内訳 | `www.domainearlaud.com` 404 ／ `www.domainearlaud.com:80` 29 ／ `domainearlaud.com` 17 ／ `domainearlaud.com:80` 2 |
> | 年別 | 2004:2 2010:1 2011:7 2013:3 2018:61 2019:100 2020:6 **2021:21** 2022:25 2023:22 2024:117 2025:32 2026:55 |
> | MIME 内訳 | text/html 235 ／ **application/pdf 32** ／ その他 |
> | 🔴 **OBP のヴィンテージ（2021）を挟む捕捉** | **有り。**当該キュヴェ頁だけで **2021-06-22（EN）**・**2022-06-28（FR）** の捕捉があり、いずれも 200。**2021 年収穫期を挟む造り手自身の記述が復元できる。** |
> | 🔴 **当該キュヴェの直接資料** | **3 本。**📄 `…/nos-vins/1er-cru/chambolle-musigny-1er-cru-les-sentiers/`（FR・9 捕捉 2019→2026）／📄 同 `/en/our-wines/…`（EN・8 捕捉 2019→2025）／📄 `…/wp-content/uploads/2017/05/ARLAUD_CHAMBOLLE_MUSIGNY_1ER_CRU_LES_SENTIERS.pdf`（2 捕捉・**digest `GUZHBVS6…` が両捕捉で同一**・PDF `/CreationDate` **D:20170809**） |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> ✅ **`CDX-45` の判定（辞退ゼロ・実測コスト 0）。**現行ドメイン `arlaud.com` の `robots.txt` は **HTTP 200 / `text/plain` / 106 B**、本文に `User-agent: *` を目視確認（SPA 殻ではない）。**`Disallow` 行は 1 本も存在しない。**旧ドメイン `domainearlaud.com` の `/robots.txt` は 301 で同ファイルへ転送される。`mentions-légales` にも再利用禁止条項は無く、記載は `Responsable de la publication : Cyprien Arlaud` と制作元 Vinium のみ。**辞退した URL 0 本、失われた被覆 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性——「文字列がそれらしい」では採用していない**
>
> ⚠️ **最初に踏んだ推測ルートは全滅している**: `domaine-arlaud.fr` RDAP **404**、`domainearlaud.fr` RDAP **404**。**ドメイン推測は本件でも 0 勝である。**採用したのは以下の 2 経路。
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏛 **機関の外部リンク（Agence Bio opendata）** | `?siret=41841151800016` の返す `siteWebs` に **`typeSiteWeb: "Site Officiel"` = `https://www.domainearlaud.com/`**。**公的登記側から当該ドメインへ外部リンクが立っている。**別法人 `?siret=75164679500011` も同一ドメインを刷る（二重確認） | ✅ 閉じた |
> | ③ 🏛 **RDAP × 登記 siège の突合** | RDAP `DOMAINEARLAUD.COM` **registration 2004-04-19**（NS: `DNS10.OVH.NET`）。負の対照（実在しない `.com`）は **404**。🏛 SIRENE の siège は **`RTE D'EPERNAY 21220 MOREY-SAINT-DENIS`**、✅ サイトのフッター/mentions légales は **`41 rue d'Epernay – 21220 Morey-Saint-Denis`**、📄 2021 年の 🏢 Biodyvin フィシュも **`41, rue d'Epernay 21220 MOREY SAINT DENIS` / `Tél +33 (0)3 80 34 32 65`**。🏛 Agence Bio の `telephone` も **`0380343265`**。**住所と電話が 4 系統で一致し、登録日 2004 年は依拠する全資料に先行する。** | ✅ 閉じた |
> | ⚠️ **Ecocert 「Voir le site internet」リダイレクト** | ブリーフが ✅ として推奨する経路。**本 session では機能しなかった**——有効 UUID `E7DC8395-…`／`835F1684-…` と不正 UUID `00000000-…` が**いずれも HTTP 404**。**負の対照が陽性例と区別できない以上、この経路は閉じていない。**→ §rule 12 | ❌ 閉じず |
> | 🔍 **ドメイン移転の追跡** | `https://www.domainearlaud.com/` は現在 **`https://www.arlaud.com/fr_FR/` へ転送**（200・60,278 B）。RDAP `ARLAUD.COM` **registration 2000-08-08**。⚠️ **旧ドメインの深いパス（例: `/wp-content/uploads/…LES_SENTIERS.pdf`）は移転先で 404（10,543 B の HTML マスター頁）。**旧サイトの PDF は現在 Archive 経由でしか読めない。 | 🔍 |

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Arlaud` ／ `'Les Sentiers,' Chambolle-Musigny Premier Cru` ／ 2021 ／ $760 | 🔍 OBP |
| 造り手の自称 | **`Domaine Arlaud`**（`mentions-legales` 本文の見出し・全頁のブランド表記） | ✅ |
| 法人 | **`DOMAINE ARLAUD PERE ET FILS`**（SAS・`nature_juridique` 5710） | 🏛 |
| SIREN / siège SIRET | **`418411518`** ／ **`41841151800016`** | 🏛 |
| 設立 / 状態 | **1998-03-24** ／ **`A`（活動中）・`date_fermeture` = `None`** | 🏛 |
| NAF | **`01.21Z` Culture de la vigne** | 🏛 |
| 役員 | **`ARLAUD CYPRIEN CHRISTIAN FREDERIC`（生 1976・Président de SAS）**／**`ARLAUD HERVE HENRI EDOUARD`（生 1953・Directeur Général）** | 🏛 |
| 従業員規模 | `tranche_effectif_salarie` = **11** | 🏛 |
| 住所 | **41 rue d'Epernay, 21220 Morey-Saint-Denis**（SIRENE 表記は `RTE D'EPERNAY`） | 🏛 ✅ 🏢 |
| Agence Bio 番号 | **numeroBio `108307`** | 🏛 |
| 現行ドメイン | **`arlaud.com`**（旧 `domainearlaud.com` から転送・制作/ホスティング Vinium） | ✅ |
| 米国 COLA（ブランド `ARLAUD`） | **27 件**（2014-08-29 → 2017-01-24 の範囲を確認・permit `NY-I-2088` / `CA-I-4746` / `CA-I-3223` / `CA-I-15093`） | 🏛 |

**Aliases**（canonical・メニュー・登記・機関で観測された表記）
`Arlaud`（メニュー）／`Domaine Arlaud`（canonical・造り手自称）／`DOMAINE ARLAUD PERE ET FILS`（SIRENE・Agence Bio）／`SAS DOMAINE ARLAUD PERE ET FILS`（Demeter 会員 index のスラッグ）／`SAS Domaine Arlaud`（2016 年 Biodyvin 証明書本文）／`ARLAUD`（TTB COLA の Brand Name）

⚠️ **`Cyprien Arlaud` は alias ではなく別レーベル・別法人である**（§Canonical Conflict `C-2`）。

🔴 **法人承継の危険（本バッチの主要ハザード）は、本生産者では立たない。**🏛 SIREN `418411518` は **1998-03-24 設立・現在も `A`・`date_fermeture` は `None`**。**2021 年の収穫時にも、2023 年前後の瓶詰め・出荷時にも同一法人が存在していた。**関連 3 法人（`751646795` ARLAUD `11.02B` 2012 年設立／`803273424` CYPRIEN ARLAUD `70.10Z` 2014 年設立／GFA 2 社）も全て `A`。**旧 SIRET と新 SIRET の分岐は発生していないため、両者での register 照会は不要だった。**
⚠️ **なお NAF だけで除外していない。**`751646795` は `11.02B`（vinification）、`803273424` は `70.10Z`（持株）だが、**Agence Bio の生産コードで `11.02 Vins de raisin` を持つのは `418411518` と `751646795` の両方**であり、`11.02B` の法人も実際に醸造を行う実体である。

---

## Overview

ドメーヌ・アルローは**コート・ド・ニュイのモレ・サン・ドニに本拠を置く家族経営のドメーヌ**で、✅ 造り手自身は **「Le Domaine Arlaud, depuis 1942」** と名乗り、ブルゴーニュ人 Renée Amiot とアルデシュ出身の Joseph Arlaud の結婚（1942 年）を起点とすると書いている。✅ **現在は 19 アペラシオン・17 ヘクタール**を擁し、**4 つのグラン・クリュ（Clos de la Roche／Clos Saint-Denis／Charmes-Chambertin／Bonnes Mares）**を持つ。🏛 法人としての SAS は 1998 年設立で、**Cyprien Arlaud（1976 年生）が Président、父 Hervé（1953 年生）が Directeur Général** を務める。

**農法は本書で最も証拠が厚い領域である**——🏛 Agence Bio に **numeroBio 108307・`datePremierEngagement` 2007-06-05**、🏛 Ecocert の証明書が **`ENGAGEE`（`dateEngagement` 2018-11-20）**、生産コードに **`01.21.12 Raisin de cuve`（`AB`）** と **`11.02 Vins de raisin`（`AB`）** を持つ。🏢 Biodyvin（SIVCBD）には **`Date d'entrée au sein du SIVCBD : 2010` / `Labellisé Biodyvin`** として登録され、📄 **2021-01-21・2021-04-12・2021-09-23 の 3 捕捉**でその状態が **2021 ヴィンテージの生育期を通じて継続していたことが確認できる**。🏢 Demeter France の会員 index にも **`SAS DOMAINE ARLAUD PERE ET FILS`** として在る。

⚠️ **ただし OBP 行のヴィンテージ 2021 について、造り手は当該キュヴェの技術資料を公開していない。**✅ 現行サイトの「Télécharger la fiche」は URL にヴィンテージを含む形式（`/fr_FR/winepdf/domaine-arlaud/chambolle-musigny-1er-cru-les-sentiers/<year>`）で、**実測は 2020 のみ 200（472,951 B・PDF）、2019/2021/2022/2023 はいずれも 404。2021 年産の造り手フィシュは存在しない。**本書が Les Sentiers について語る醸造記述は**すべて 2020 年産フィシュおよび区画の恒常値**であり、ヴィンテージ固有の記述ではない。

---

## History

✅ **造り手自身の記述（現行 `arlaud.com/fr_FR/histoire`、2026-08-09 実測）**

- **1942** — ブルゴーニュ人 **Renée Amiot** とアルデシュ出身 **Joseph Arlaud** の出会いに起源。婚資に畑が含まれていた。
- **1949** — Joseph が畑を買い増す。
- **1966** — **ニュイ・サン・ジョルジュの 14 世紀の cellier** を熟成用に取得。**この蔵が以後ラベルに描かれている。**
- **1983** — **Hervé Arlaud** が父を継ぐ。
- **2004–2012** — 子供たちが順次合流し、家族全員で運営。
- **2013** — **Cyprien Arlaud が単独で運営を引き継ぐ。**

⚠️ **機関側の記述と 3 点食い違う。**🏢 Biodyvin のフィシュ（📄 2021-09-23 捕捉）は **「Le domaine est fondé en 1949 par Joseph Arlaud. Son fils, Hervé lui succède en 1982.」** と書き、**創業年（1942 vs 1949）と承継年（1983 vs 1982）が異なる。**さらに同フィシュは **「Les deux frères, Romain et Cyprien cultivent la vigne … leur sœur Bertille y exerce son métier de « laboureur à cheval »」** と現在形で書いている——**造り手自身の年表では 2013 年に Cyprien の単独運営に移行済みの体制である。**
🔍 **本書の解釈**: Biodyvin フィシュは会員が過去に提出した本文がそのまま残ったもので、**2021 年に捕捉された機関頁であっても内容は 2013 年より前の状態を指している。**⚠️ **「機関の頁が vintage 内で捕捉された」ことは「その本文が vintage 時点で正しかった」ことを意味しない。**→ `CDX-326` 系の注意（本書では新規番号を立てず、方法上の注記として記録）
🔍 canonical の「1942 年創業」は ✅ 造り手の記述に一致する。🏛 SIRENE の 1998 年は SAS への法人化年であり、創業年とは別物である。

❓ **1942 年・1949 年・1966 年の各出来事を裏づける一次記録（公証・登記・地籍）は本 run では取得していない。**🏛 SIRENE に残る最古の関連法人は `GFA DU DOMAINE ARLAUD PERE ET FILS`（1974-09-18）と `HERVE ARLAUD`（EI・1984-12-31・状態 `C`）で、いずれも 1942 年には届かない。

---

## Location

🏛 **本拠**: **41 rue d'Epernay, 21220 Morey-Saint-Denis**（`geo.api.gouv.fr`: Morey-Saint-Denis = **INSEE `21442`**・CP `21220`・département **Côte-d'Or (21)**）。✅ 造り手は **「Le domaine, avec son chai plus récent et ses caves d'élevage, est situé à Morey-Saint-Denis」** と書く。✅ **歴史的 cellier はニュイ・サン・ジョルジュにあり、現在は vinothèque とイベント用**（醸造所ではない）。

🏛 **OBP 行の産地——décret n° 2011-1545 を条項単位で確認した。**
本書は姉妹ドシエを事実の出典として一切引用せず、**Chambolle-Musigny の cahier des charges を独立に導出した。**

- 🏛 **INAO 産品頁** `https://www.inao.gouv.fr/produit/chambolle-musigny-premier-cru-les-sentiers-8816`（HTTP 200 / 407,931 B / `<title>` = **`Chambolle-Musigny premier cru Les Sentiers | INAO`**）。**正の対照** `…-les-borniques-8801` = 200 / 407,937 B、**負の対照** `…-les-zzzznotreal-8801` = **404 / 49,835 B**。**両対照が効いた上での 200 である。**当該頁が引く公式テキストは **`Décret n° 2011-1545 du 14 novembre 2011 relatif à l'appellation d'origine contrôlée « Chambolle-Musigny »`（JORF n°0266 du 17 novembre 2011）**。
- 🏢 **homologué 版 cahier des charges 本文**（BIVB がホストする PDF・14 頁・43,670 字）。冒頭に **「Cahier des charges de l'appellation d'origine contrôlée « CHAMBOLLE-MUSIGNY » / homologué par le décret n° 2011-1545 du 14 novembre 2011, JORF du 17 novembre 2011」** と明記。**PNO マーカー（`Procédure nationale`）は 0 回**。
  **Chapitre Ier, II-2°/3° の `LISTE DES CLIMATS` に、24 の climat が箇条書きで列挙され、その中に《 Les Sentiers 》が含まれる。**
  🔴 **公式綴りは「Les Sentiers」**（大文字小文字・アクセント無し・複数形）。メニュー印字 `'Les Sentiers,'` および canonical の `"Les Sentiers"` は**この綴りと一致する。**
- 🏛 **Chapitre Ier, IV-1°**: 「La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Chambolle-Musigny dans le département de la Côte-d'Or.」
- 🏛 **Chapitre Ier, III**: 「L'appellation d'origine contrôlée « Chambolle-Musigny » est réservée aux vins tranquilles rouges.」→ canonical の `color: "Rouge"` を支持。
- 🏛 **Chapitre Ier, V**: 「cépage principal : pinot noir N ; cépages accessoires : chardonnay B, pinot blanc B, pinot gris G」（補助品種は混植のみ・各区画 15% 上限）。
- 🏛 **premier cru の在圃条件**（homologué 版の数値）: **richesse minimale en sucre 189 g/L**・**TAV naturel minimum 11%**・**rendement 48 hl/ha**・**rendement butoir 56 hl/ha**・**densité ≥ 9000 pieds/ha・畝間 ≤ 1,25 m**。（AOC 村名は 180 g/L・10,5%・50 hl/ha・58 hl/ha。）
- 🏛 premier cru の区画境界は **1988 年 6 月 1・2 日の comité national** で承認された特別区画に基づく（村名は 1997 年 11 月 4・5 日）。AOC 自体は **1936 年 9 月 11 日の décret** で当初認定。

⚠️ **PNO 版は使えない——「草案だから」ではなく「数値が読めないから」。**
`https://extranet.inao.gouv.fr/fichier/PNOCDC-Chambolle-Musigny.pdf`（200 / 452,356 B / 14 頁 / **`Version n° 2.2 du 17/09/2010` / `Procédure nationale d'opposition`**）を並行して抽出したところ、**改訂履歴が平坦化され、1 つの数値が隣接する 2 数として現れる**——`richesse en sucre … inférieure à **171  180** grammes`、`… inférieure à **180  189** grammes`、`rendement … est fixé à **40  50** hectolitres`。**homologué 版と突き合わせて初めて、後者が採用値だと分かる。**🔴 **PNO を単独で引用すると「171 180 g/L」という無意味な値を書くことになる。**→ `CDX-325`

⚠️ **抽出生存対照（実測。ゼロを信じる前に必ず走らせた）**
| 対照文字列 | PNO 抽出テキストでの生カウント | 判定 |
|---|---|---|
| `Chambolle-Musigny` | **20**（ハイフン正規化後 21） | 生存 |
| `Chambolle -Musigny`（空白注入型） | **0** | 本 PDF では発生せず |
| `Côte-d'Or`（`U+0027` アポストロフィ） | **0** | 🔴 **偽ゼロ** |
| `Côte-d'Or`（`U+2019` アポストロフィ） | **2** | 🔴 **実在する。`U+0027` で検索すると「無い」と誤読する** |
| `Pinot`（大文字 P） | **0** | 🔴 **偽ゼロ。CDC は `pinot noir N` と小文字で書く（小文字照合で 3 件）** |
| `Les Sentiers` | **2**（NOM DE CLIMAT 欄と LIEUDIT 欄） | 生存 |
→ `CDX-326`

---

## Farming

🔴 **本書で最も証拠が厚く、かつ 2021 ヴィンテージに対して日付が通っている唯一の領域である。**

| 項目 | 実測 | 2021 ヴィンテージとの関係 | 層 |
|---|---|---|---|
| **有機（AB）** | Agence Bio **numeroBio 108307**・`datePremierEngagement` **2007-06-05**。`certificats[0]`: **Ecocert France / `etatCertification` = `ENGAGEE` / `dateEngagement` 2018-11-20 / `dateSuspension` `None` / `dateArret` `None`** | ✅ **2021 年収穫の 2 年 9 か月前から `ENGAGEE`、以後 中断・停止の記録なし。2021 年産に有機認証が及ぶ。** | 🏛 |
| **生産コード** | `01.21.12 Raisin de cuve` → 状態 `CS` / `C2` / **`AB`**、`11.02 Vins de raisin` → **`AB`**、`01.91 Jachère` → `AB` | ✅ ブドウ・ワインの両方が `AB` | 🏛 |
| **ビオディナミ（Biodyvin）** | 🏢 SIVCBD 会員フィシュ: **`Date d'entrée au sein du SIVCBD : 2010`** / **`Label Biodyvin : Labellisé Biodyvin`**。📄 会員頁は **2016-07-11 → 2026-03-11 に 15 捕捉**、うち **2021-01-21 / 2021-04-12 / 2021-09-23** の 3 捕捉がヴィンテージ内 | ✅ **2021 年の生育期・収穫期を通じて会員頁が生きていた** | 🏢 📄 |
| **ビオディナミ（証明書実物）** | 📄 `arlaud_biodyvin_2017.pdf`（造り手サイトが自ら配布）＝ **SIVCBD の `ATTESTATION 2016`**。本文: 「L'organisme de contrôle **ECOCERT France SAS** atteste avoir procédé le **02/09/2016**, auprès de **Domaine Arlaud / SAS Domaine Arlaud / 41 rue Epernay / 21220 Morey saint denis** … **15,320 en Bio-Dynamie** / 0,000 en Conversion」・「N° de Contrôle Biologique : **AB-54176 / 33043**」・「Récolte **2016** … **BIODYVIN 15,320 hectares**」 | 🔍 **2016 年収穫に対する証明であり 2021 年産の証明ではない。**ただし会員状態の連続性（上段）と併せて、2021 年もビオディナミ実践下にあったと読める | ✅ 📄 |
| **Demeter** | 🏢 `demeter.fr/adherents-sitemap.xml`（**993 entries**・正の対照 chapoutier ×9 / pontet-canet ×1 / huet ×1 / rossignol-trapet ×1 / pommard ×1 がすべて生存）に **`https://www.demeter.fr/adherents/sas-domaine-arlaud-pere-et-fils/` が実在**。会員頁 200 / 80,327 B、**負の対照は 404 / 72,078 B**。掲載製品に **「Vin rouge chambolle-musigny 1er cru "les sentiers" 2023」** を含む | ⚠️ **掲載は 2023 年産。会員頁の Archive 捕捉は 2023-11-29 が最古で、2021 年時点の Demeter 会員状態は本 run では確認できていない** → ❓ | 🏢 |
| **具体的な農作業** | ✅ 2020 年産フィシュ本文: **「Certifié vin biologique et biodynamique. Tressage et effeuillage manuels. Labour à cheval.」**（除葉・整枝は手作業、馬耕）。🏢 Biodyvin フィシュ: 除草剤中止 **1999**、全園を有機原則へ **2004**、ビオディナミ開始・自家堆肥 **2009**、Bertille が 2 頭の馬で **6 ha を 2004 年から馬耕** | 🔍 いずれも 2021 年に固有の記述ではない | ✅ 🏢 |

⚠️ **`recherche-entreprises` の `est_bio` は本件で `True` を返すが、本書はこれを証拠に使っていない**（`est_bio` は *現在* の認証を追うフラグであり、失効・撤回を `false` として表示する）。判断は Agence Bio の `certificats[].etatCertification` のみで行った。
🔴 **本書は top-level の `etatCertification` を読んでいない**——実測でも **`None`** であり、値は `certificats[].etatCertification` にのみ在る。
⚠️ **Agence Bio の facet 検証**: `?siret=` は真正 facet（`41841151800016` → `nbTotal 1` かつ返却 `siret` が一致）、`?nom=DOMAINE ARLAUD` → `nbTotal 1`（真正）。**負の対照 `?siret=99999999999999` → `nbTotal 0`。**⚠️ **偽 facet の対照も走らせた**: `?commune=MOREY-SAINT-DENIS` → **`nbTotal 137025`（全件）**——facet として存在しない。**この 137,025 を「モレ・サン・ドニに 137,025 事業者」と読むのは誤りである。**

---

## Winemaking

⚠️ **以下はすべて ✅ 造り手発行の資料だが、対象ヴィンテージは 2020 年産、あるいは区画の恒常値である。2021 年産の造り手記述は存在しない（§Overview 参照）。**

**Les Sentiers 2020 年産フィシュ（`arlaud.com` 現行・472,951 B）**
- **収穫**: 手摘み・小箱。手作業の選果台で選別。**2/3 を除梗（破砕なし）、残り 1/3 は全房で仕込む。**重力によるタンク詰め。
- **醸造**: 開放槽。**果皮の天然酵母による自然発酵。**ゆるやかな浸漬——ルモンタージュと足によるピジャージュ。圧搾も段階的で穏やか。**醸し期間 20〜25 日。**
- **熟成**: **オーク樽で 15〜18 か月。新樽比率は 20% を超えない。**⚠️ **月の周期に合わせ、無清澄・無濾過で瓶詰め。**

📄 **旧フィシュ（`ARLAUD_CHAMBOLLE_MUSIGNY_1ER_CRU_LES_SENTIERS.pdf`・PDF `/CreationDate` D:20170809・InDesign CC 2015）との差分**——同じ造り手の資料どうしで数値が動いている:

| 項目 | 📄 2017 年版フィシュ | ✅ 2020 年産フィシュ／現行頁 | 📄 2021-06-22 捕捉頁 |
|---|---|---|---|
| 面積 | **0,16 ha** | **0.23 ha** | **0.23 ha** |
| 生産本数 | **800 bouteilles** | **1000 bouteilles** | **800 bottles** |
| 醸し | **最低 22 日** | **20〜25 日** | 記載なし |
| 熟成 | **14〜18 か月・新樽 20% max** | **15〜18 か月・新樽 20% 以下** | 記載なし |
| 除梗 | **100% 除梗・破砕なし** | **2/3 除梗・1/3 全房** | 記載なし |
| 樹齢 | **1966 年植樹** | **1966 年植樹** | 記載なし |
| 土壌 | **Argilo-calcaire** | **Argilo-calcaire** | 記載なし |

🔴 **2021 年の捕捉（0.23 ha / 800 bottles）は現行頁（0.23 ha / 1000 bottles）と面積で一致し、本数で食い違う。**⚠️ **したがって 2021 ヴィンテージについて安全に言えるのは「約 0.23 ha」までであり、本数は言えない。**❓ 0,16 → 0,23 ha が区画取得によるものか記載修正かは造り手が説明していない。

---

## Style

✅ **造り手自身の表現（📄 2021-06-22・2022-06-28 捕捉および現行頁で連続。2021 年収穫期に生きていた本文である）**
- FR: **「Les Sentiers bénéficient d'un très joli terroir. Cette parcelle donne des vins qui sont l'archétype de Chambolle-Musigny : délicat, caressant, tendu.」**
- EN（📄 2021-06-22）: **「Les Sentiers … definitely Chambolle-Musigny they are suave and the red fruit is crispy. This wine is sharp and precise. The balance and litheness make approachable young it ages as well perfectly.」**

🔍 **すなわち造り手は自ら「シャンボール・ミュジニーの原型（archétype）」と位置づけ、délicat / caressant / tendu の 3 語で要約している。**⚠️ **これは造り手の自己記述であって、2021 年産の試飲記録ではない。**❓ canonical には `tasting` が無く、本書も 2021 年産の官能記述を持たない。

✅ **climat 名の由来（造り手）**: 「Les Sentiers tirent leur nom du chemin de pied de côte qui longe la parcelle. Ce chemin rejoignait Dijon et les grands axes de communication gallo-romains.」——**斜面の裾を走り、ディジョンとガロ・ローマ期の幹線を結んでいた小径に由来する。**🔍 フロアで使える、造り手が自分で書いた唯一の物語である。

---

## Important Cuvées

🔴 **OBP 行に対応するキュヴェ**

**Chambolle-Musigny 1er Cru « Les Sentiers » 2021 — $760**
- 🏛 **アペラシオン**: Chambolle-Musigny premier cru Les Sentiers（décret n° 2011-1545。24 climat の 1 つ。commune は Chambolle-Musigny のみ）
- ✅ **区画**: 0.23 ha・土壌 argilo-calcaire・**1966 年植樹**・ピノ・ノワール 100%
- ✅ **農法**: 有機・ビオディナミ（🏛 Ecocert `ENGAGEE` 2018-11-20〜／🏢 Biodyvin 2010〜、2021 年中の会員継続を 3 捕捉で確認）
- ⚠️ **2021 年産固有の技術資料は造り手が公開していない**（`/winepdf/…/2021` → 404）
- 🔍 **canonical `arlaud-les-sentiers-2021` の `description` は本キュヴェの説明ではない**（§Canonical Conflict `C-1`）

🔍 **同じ生産者の他キュヴェ（✅ `sitemap.wine.xml` を実測。`Domaine Arlaud` レーベルだけで 21 キュヴェ／全 3 レーベル合計 38 キュヴェ ×2 言語 = 76 URL）**
- **Grands Crus 4**: Clos de la Roche / Clos Saint-Denis / Charmes-Chambertin / Bonnes Mares
- **Chambolle-Musigny 1er Cru 3**: **Les Sentiers** / Les Chatelots / Les Noirots
- **Morey-Saint-Denis 1er Cru 4**: Aux Cheseaux / Les Blanchards / Les Millandes / Les Ruchots
- **Gevrey-Chambertin 1er Cru**: Aux Combottes
- **村名 3**: Chambolle-Musigny / Gevrey-Chambertin / Morey-Saint-Denis
- **地方名**: Bourgogne Aligoté / Hautes Côtes de Nuits / Passetoutgrain / « Roncevie »
- 🔍 **別レーベル 2 つ**: **`Cyprien Arlaud`**（Échezeaux GC・Clos de Vougeot GC・Vosne-Romanée 1er Les Petits Monts・NSG 1er Les Chaignots « Cuvée Joseph » など 13 キュヴェ）／**`Scritch`**（Chablis・Mâcon・Bourgogne Chardonnay・Hautes Côtes de Beaune・Aligoté の 5 キュヴェ）

🏛 **米国流通の裏づけ（TTB COLA・本 session で稼働を確認）**: ブランド `ARLAUD` で **27 件**。うち **TTB ID `14217001000092` / permit `NY-I-2088` / 2014-08-29 / Fanciful Name `PREMIERE CRU LES SENTIERS`** ——**当該キュヴェは米国ラベル承認の実績を持つ。**⚠️ **ただし 2021 年産に対応する COLA は特定できていない**（COLA の検索結果にヴィンテージ列が無く、`ARLAUD` の 27 件は実測範囲で 2014〜2017 に集中）。

---

## Staff Notes

**core 3 — これだけ言えれば $760 のボトルを外さずに出せる**

1. 🔴 **「モレ・サン・ドニの造り手が、シャンボールに持つ 0.23 ha の 1er Cru」**。ドメーヌの本拠は Morey-Saint-Denis（41 rue d'Epernay）だが、このワインは **Chambolle-Musigny 村内の Les Sentiers 区画**のもの。🏛 décret n° 2011-1545 の 24 premier cru climat の 1 つで、**1966 年植樹・粘土石灰質・ピノ・ノワール 100%**。
2. 🔴 **農法は「言い切ってよい」数少ない項目**。🏛 Ecocert の有機認証が **2018 年 11 月から中断なく `ENGAGEE`**、🏢 Biodyvin（ビオディナミ）会員は **2010 年から**で、**2021 年中も会員頁が生きていたことを確認済み**。**「認証有機・ビオディナミの 2021 年」と言って安全。**造り手自身は **馬耕・手作業の整枝と除葉・無清澄無濾過・月の周期に合わせた瓶詰め**を明記している。
3. 🔴 **climat 名の由来は造り手自身が書いている唯一の物語**——「Les Sentiers（小径）は、区画に沿って斜面の裾を走り、**ディジョンとガロ・ローマ期の幹線道路**を結んでいた道に由来する」。造り手はこの区画を **「シャンボール・ミュジニーの原型（archétype）：délicat, caressant, tendu」** と要約する。**この 1 文は ✅ 造り手の署名層であり、2021 年の捕捉で生きていたことも確認済み。**

---

⚠️⚠️ **must-not-say list（言ってはいけないこと）**

1. 🔴🔴 **canonical のこのレコードの説明文を読み上げてはいけない。**`arlaud-les-sentiers-2021` の `description` / `description_en` は**別のワイン（Gevrey-Chambertin 村名）の説明が丸ごと入っている**（姉妹レコードと md5 バイト同一）。**「ジュヴレの 2 つのリュー・ディ、ラ・ジュスティスとレ・スーヴレのアッサンブラージュ」は、$760 のシャンボール 1er Cru について言えば端的に誤りである。**
2. 🔴 **「シプリアン・アルローが 1998 年から指揮している」と言ってはいけない。**canonical にそう書いてあるが、✅ **造り手自身の年表では Hervé が 1983 年に承継、家族全員で 2004–2012、Cyprien の単独運営は 2013 年から。**🏛 SIRENE でも Hervé は現在も Directeur Général である。
3. 🔴 **「ポンソやデュジャックと並び称される」と言ってはいけない。**canonical にあるが、**造り手も公的機関も一度もそう書いていない。**商業散文由来の序列付けであり、本書はこれを事実として採用していない。
4. 🔴 **「Les Sentiers = アルロー」と言ってはいけない。**🏛 TTB COLA 実測: Fanciful Name `SENTIERS` の 7 件のうち **7 件すべてが Michel Magnien / Stéphane Magnien**（アルローは 0 件）。**Les Sentiers は複数の造り手が分割所有する climat であり、区画名だけでは造り手を特定できない。**
5. ⚠️ **2021 年産に固有の数値（生産本数・アルコール度数・樽構成・試飲コメント）を言ってはいけない。**造り手は **2021 年産のフィシュを公開していない**（実測 404）。現行フィシュは **2020 年産**である。**「約 0.23 ha の区画」までは 2021 年の捕捉で裏が取れているが、本数（800 か 1000 か）は造り手の資料自体が食い違っている。**
6. ⚠️ **「Demeter 認証の 2021 年」と言ってはいけない。**🏢 Demeter 会員 index には在るが、**掲載製品は 2023 年産で、会員頁の最古の捕捉は 2023-11-29。2021 年時点の Demeter 状態は未確認。**有機（Ecocert）とビオディナミ（Biodyvin）なら 2021 年で言い切れる。
7. ⚠️ **「1942 年創業」は造り手の自称としてのみ言う。**✅ 造り手は「depuis 1942」と書くが、🏢 Biodyvin のフィシュは **1949 年創業・1982 年承継**と書く。🏛 登記で遡れるのは 1974 年まで。**「造り手は 1942 年に起源を置いています」と出典を付けるのが安全。**
8. ⚠️ **`Cyprien Arlaud` 名義のワインを「ドメーヌ・アルロー」として出してはいけない。**別レーベル・**別 SIREN**（`803273424`）で、13 キュヴェ（Échezeaux GC・Clos de Vougeot GC・Vosne-Romanée 1er など）を持つ。**畑も価格帯も違う。**

---

## Akio's Insight

---

## Canonical Conflict

🔴 **2 件を escalate する。いずれも本書では実行していない。canonical は読み取りのみ・無変更。**

### `C-1` — 🔴🔴 `arlaud-les-sentiers-2021` の `description` / `description_en` が、**別キュヴェの本文とバイト同一**である

① **conflicting canonical IDs**: **`arlaud-les-sentiers-2021`** ↔ **`arlaud-gevrey-chambertin-2023`**（ともに `producer: "Domaine Arlaud"`）
② **なぜ衝突に見えるか**: 🔍 **matcher は `obp-beverage-2026-08:c39903c963` を `exact` / `confidence 1.0`（`producer:exact` / `cuvee:exact` / `vintage:exact`）で `arlaud-les-sentiers-2021` に割り当てた。そして JOIN 自体は正しい。**🔴 **しかしそのレコードが持つ唯一の散文フィールドが、姉妹レコードの本文である。**
③ **証拠**:

| フィールド | `arlaud-les-sentiers-2021` の md5 | `arlaud-gevrey-chambertin-2023` の md5 | 判定 |
|---|---|---|---|
| `description`（250 字） | `f570c6acd506658587761f21f23e1503` | `f570c6acd506658587761f21f23e1503` | 🔴 **バイト同一** |
| `description_en`（489 字） | `352bd6ce30ca12d7a87558d704fd8286` | `352bd6ce30ca12d7a87558d704fd8286` | 🔴 **バイト同一** |

本文は **「このジュヴレ・シャンベルタン・ヴィラージュはジュヴレの 2 つのリュー・ディ——『ラ・ジュスティス』と『レ・スーヴレ』——のアッサンブラージュ」** と書く。**`arlaud-les-sentiers-2021` の `classification` は `Chambolle-Musigny Premier Cru`、`subregion` も同じ。自レコード内で矛盾している。**
🔴 **同じ本文に含まれる「シプリアン・アルロー（1998 年〜）」も、✅ 造り手自身の年表（Hervé 承継 1983／Cyprien 単独 2013）と矛盾する。**この誤りは**両レコードに伝播している。**

🔍 **フィールド単位の全数監査（JOIN 軸 と CONTENT 軸 を分離）——存在 17 / 欠落 13**

| フィールド | canonical の値 | 一次資料に対する判定 |
|---|---|---|
| `producer` | `Domaine Arlaud` | ✅ **支持**（造り手自称・🏛 SAS DOMAINE ARLAUD PERE ET FILS） |
| `name` | `"Les Sentiers"` | ✅ **支持**（🏛 décret の公式綴り《 Les Sentiers 》と一致） |
| `vintage` | `2021` | ⚠️ **不支持（矛盾ではない）**——造り手は 2021 年産の資料を公開していない |
| `country` / `region` | `France` / `Burgundy` | ✅ **支持**（🏛 Côte-d'Or 21・commune 21442/21133） |
| `subregion` | `Chambolle-Musigny Premier Cru` | ✅ **支持**（🏛 décret n° 2011-1545） |
| `classification` | `Chambolle-Musigny Premier Cru` | ✅ **支持**（同上） |
| `color` | `Rouge` | ✅ **支持**（🏛 CDC III：「réservée aux vins tranquilles rouges」） |
| `type` | `Wine` | ✅ 支持 |
| `id` | `arlaud-les-sentiers-2021` | 🔍 内部キー |
| **`description`** | ジュヴレ村名の説明 | 🔴🔴 **矛盾** |
| **`description_en`** | 同上（英） | 🔴🔴 **矛盾** |
| `glassware` | `Burgundy` | ⚠️ 造り手は沈黙。反証も無い |
| `serving_temp` | `14–16°C` | ⚠️ 造り手は沈黙。反証も無い |
| `obp_format` | `By the bottle` | 🔍 OBP 側。メニューと一致 |
| `indicator` | **`#c9a84c`** | ⚠️ **内部不整合**——同一生産者の他 2 レコード（ともに赤）は `#8b1a1a`。→ `CDX-324` |
| `tags` | **`["Vintage"]` の 1 件のみ** | ⚠️ 姉妹レコードは 8 件 |
| **欠落 13**: `grapes` / `farming` / `tasting` / `tasting_en` / `terroir` / `terroir_en` / `winemaking` / `winemaking_en` / `aging` / `drinking_window` / `food_pairings` / `obp_note` / `obp_note_en` | — | 🔴 **`grapes` は 🏛 CDC が `pinot noir N` を principal と定め、✅ 造り手も「Cépage Pinot noir」と刷っているのに空。`farming` は本書で最も証拠の厚い項目なのに空。** |

**→ 集計: 支持 9 ／ 矛盾 2 ／ 不支持または沈黙 6 ／ 欠落 13。JOIN は正しく、CONTENT は不良。**

④ **OBP への影響**: 🔴🔴 **高い。**$760 のボトルについて、ソムリエが **産地（ジュヴレ）・畑名（ラ・ジュスティス／レ・スーヴレ）・当主の就任年（1998）** の 3 点を誤って語ることになる。🔴 **`exact` / `confidence 1.0` という表示が「検算済み」の外観を与えるため、フロアで疑われにくい。**
⑤ **推奨（実行していない）**: **`arlaud-les-sentiers-2021` の `description` / `description_en` を削除するか、Les Sentiers 固有の本文に差し替える。**同時に **`arlaud-gevrey-chambertin-2023` 側の「シプリアン・アルロー（1998 年〜）」も 2013 年に訂正**すべきである（✅ 造り手の年表・🏛 SIRENE の役員構成が根拠）。🔴 **さらに、バイト同一の散文が他の生産者にも波及していないかの走査を推奨する。**🔒 **本書は走査していない（ブリーフの実装禁止）。**
⑥ **Confidence**: 🔴 **High**（md5 一致は機械的事実。本文と `classification` の矛盾はレコード内部で完結しており、外部資料を要しない）

### `C-2` — ⚠️ `Domaine Arlaud` と `Cyprien Arlaud` は**重複ではない**（誤統合を予防するために記録する）

① **canonical IDs**: `arlaud-les-sentiers-2021` / `arlaud-gevrey-chambertin-2023`（`producer: "Domaine Arlaud"`） ↔ `cyprien-arlaud-oka-bourgogne-rouge-2023`（`producer: "Cyprien Arlaud"`）
② **なぜ衝突に見えるか**: 姓が同一、所在地が同一（Morey-Saint-Denis）、`cyprien-arlaud-oka-…` の `description` 自体が「ドメーヌ・アルロー」に言及する。**素朴な生産者名正規化なら 1 生産者に畳まれる。**
③ **証拠（🏛 登記により分離が確定する）**:

| | Domaine Arlaud | Cyprien Arlaud |
|---|---|---|
| SIREN | **`418411518`** | **`803273424`** |
| 名称 | `DOMAINE ARLAUD PERE ET FILS` | `CYPRIEN ARLAUD` |
| 設立 | 1998-03-24 | 2014-06-25 |
| NAF | `01.21Z` Culture de la vigne | `70.10Z` |
| Agence Bio | numeroBio **108307**（Ecocert `ENGAGEE`） | **登録なし** |

さらに ✅ **造り手自身のサイトが `sitemap.wine.xml` で 3 レーベルを明確に分離している**（`/domaine-arlaud/…` 21 キュヴェ・`/cyprien-arlaud/…` 13 キュヴェ・`/scritch/…` 5 キュヴェ）。**畑も重ならない**（Échezeaux・Clos de Vougeot・Vosne-Romanée は Cyprien Arlaud 側のみ）。
④ **OBP への影響**: 🔍 **現時点では 0**（OBP に `Cyprien Arlaud` の行は無い）。**将来の統合作業に対する予防的記録である。**
⑤ **推奨（実行していない）**: **統合しない。**両者を別 producer として維持し、`Domaine Arlaud` / `Cyprien Arlaud` / `Scritch` の 3 レーベルを別建てにする。
⑥ **Confidence**: 🔴 **High**（🏛 SIREN が 2 つ・NAF が別・Agence Bio 登録の有無が別・✅ 造り手自身が分離）

---

## Sources

**✅ 造り手の署名層**
- `https://www.arlaud.com/fr_FR/`（現行サイト。旧 `www.domainearlaud.com` からの転送先。HTTP 200 / 60,278 B）
- `https://www.arlaud.com/fr_FR/histoire`（200 / 61,477 B）
- `https://www.arlaud.com/fr_FR/domaine-arlaud/chambolle-musigny-1er-cru-les-sentiers`（200 / 61,225 B）
- `https://www.arlaud.com/fr_FR/winepdf/domaine-arlaud/chambolle-musigny-1er-cru-les-sentiers/2020`（**200 / 472,951 B / application/pdf**。⚠️ **2019 / 2021 / 2022 / 2023 はいずれも 404 / 10,543 B / text/html**）
- `https://www.arlaud.com/fr_FR/mentions-legales`（200 / 50,268 B。`Responsable de la publication : Cyprien Arlaud`）
- `https://www.arlaud.com/sitemap.xml` → `sitemap.wine.xml`（200 / 14,486 B・**76 URL**）
- `https://www.arlaud.com/robots.txt`（**200 / 106 B / text/plain**・`User-agent: *`・`Disallow` 0 本）

**📄 Archive から復元した同一ドメインの旧版**
- `web.archive.org/web/20210622195401id_/…/en/our-wines/1er-cru/chambolle-musigny-1er-cru-les-sentiers/`（**2021 ヴィンテージ内**・200 / 14,000 B）
- `web.archive.org/web/20220628214411id_/…/nos-vins/1er-cru/chambolle-musigny-1er-cru-les-sentiers/`（200 / 23,545 B）
- `web.archive.org/web/20190719203633id_/…/nos-vins/1er-cru/chambolle-musigny-1er-cru-les-sentiers/`（200 / 14,318 B）
- `web.archive.org/web/20240714171741id_/…/wp-content/uploads/2017/05/ARLAUD_CHAMBOLLE_MUSIGNY_1ER_CRU_LES_SENTIERS.pdf`（200 / **237,136 B** / md5 `0cecfae4b48bb7e5f4ed5e3d0ad22b2e` / PDF 1 頁 / `/CreationDate D:20170809`）
- `web.archive.org/web/20190713130555id_/…/download/arlaud_biodyvin_2017.pdf`（200 / 187,038 B / SIVCBD ATTESTATION 2016）

**🏛 公的登記・法令**
- **Décret n° 2011-1545 du 14 novembre 2011**（JORF n°0266 du 17 novembre 2011）——AOC « Chambolle-Musigny » の cahier des charges を homologué。⚠️ `legifrance.gouv.fr` の本文は **HTTP 403 / 5,603 B / 「Enable JavaScript and cookies to continue」** で本 run では直接取得できず、**décret 番号は INAO 産品頁から確認した。**
- `https://www.inao.gouv.fr/produit/chambolle-musigny-premier-cru-les-sentiers-8816`（200 / 407,931 B。正の対照 `…-les-borniques-8801` 200 / 407,937 B、負の対照 404 / 49,835 B）
- `https://recherche-entreprises.api.gouv.fr/search?q=…`（SIREN 418411518 / 751646795 / 803273424。正の対照 `q=380512459` → 1 件）
- `https://opendata.agencebio.org/api/gouv/operateurs/?siret=41841151800016`（numeroBio 108307。負の対照 `?siret=99999999999999` → `nbTotal 0`。⚠️ 偽 facet 対照 `?commune=` → `nbTotal 137025`）
- `https://geo.api.gouv.fr/communes?nom=…`（Morey-Saint-Denis 21442 / Chambolle-Musigny 21133）
- **TTB COLA** `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（**本 session では稼働**。正の対照 `BOLLINGER` → **Total Matching Records: 292**）

**🏢 機関発行者**
- `https://www.bourgogne-wines.com/…/20204.pdf`（**homologué 版 cahier des charges 全文**・14 頁 / 43,670 字 / 169,388 B。冒頭に décret 番号を明記、PNO マーカー 0）
- `http://www.biodyvin.com/fr/nos-adherents/21-domaine-arlaud.html`（📄 2021-09-23 捕捉 74,128 B ほか 15 捕捉）／`https://www.biodyvin.com/fr/liste-des-membres-biodyvin.html`（200 / **114,521 B**・「224 adhérents en 2025」・`Domaine Arlaud` を含む）
- `https://www.demeter.fr/adherents-sitemap.xml`（200 / 130,694 B・**993 entries**）／`https://www.demeter.fr/adherents/sas-domaine-arlaud-pere-et-fils/`（200 / 80,327 B。負の対照 404 / 72,078 B）

**⚠️ 参照したが事実の出典として採用しなかったもの**
- `https://extranet.inao.gouv.fr/fichier/PNOCDC-Chambolle-Musigny.pdf`（**PNO 草案**・`Version n° 2.2 du 17/09/2010`）。**climat 一覧の照合にのみ用い、数値は一切採らなかった**（改訂履歴が平坦化され数値が 2 個 1 組で出るため）。INAO の負の対照 `…/fichier/zzzz-nonexistent-xq7.pdf` は **200 / 6,900 B / `text/html`**——**MIME でしか判別できない。**
- 商業散文・輸入業者・雑誌の一切。本書は 1 文も採用していない。

---

## Confidence

reached_70: YES

🔍 **概算 82%。**

**達成した項目**: Identity（🏛 SIREN・役員・住所が 4 系統で一致）／Overview／Location（🏛 décret n° 2011-1545 を条項単位・公式綴りまで確認）／**Farming（本書の最強部。2021 ヴィンテージに対して日付が通っている）**／Important Cuvées（OBP 行を紐づけ、38 キュヴェを ✅ sitemap から実測）／Staff Notes core 3 ／⚠️ must-not-say 8 項目。

**達成していない項目と、その理由**:
- ❓ **2021 年産固有の記述が一切無い。**造り手が公開していない（`/winepdf/…/2021` → 404 を実測）。**これは調査不足ではなく、造り手側の沈黙である。**
- ❓ **官能記述（`tasting`）が無い。**造り手の記述は区画の性格づけ（archétype / délicat / caressant / tendu）に留まり、ヴィンテージ別の試飲コメントを出していない。
- ❓ 2021 年時点の Demeter 会員状態。Archive の最古捕捉が 2023-11-29 のため確認できず。
- ❓ 面積 0,16 ha → 0,23 ha の変化の理由。
- ⚠️ **Légifrance の décret 本文そのものを読めていない**（403 / JS チャレンジ）。homologué 版 CDC は 🏢 BIVB ホストの PDF で読み、décret 番号は 🏛 INAO 産品頁で独立に確認した。**「décret を直接読んだ」とは書いていない。**

🔴 **`confidence: 1.0` / `exact` は本行でも正しさの情報を持たなかった。**JOIN は正しかったが、レコードは 13 フィールドを欠き、残る散文 2 フィールドは他キュヴェの本文だった。

---

## Open Questions

1. ❓ **2021 年産 Les Sentiers の実データ**（生産本数・アルコール度数・除梗比率・新樽比率・瓶詰め日）。造り手は 2020 年産のフィシュしか公開していない。**物理ラベル／バックラベルの確認タスクを推奨する。**
2. ❓ **生産本数が 800 か 1000 か。**📄 2017 年フィシュ 800／📄 2021-06-22 捕捉 800／✅ 2020 年産フィシュ 1000。**造り手自身の資料が割れている。**
3. ❓ **区画面積 0,16 ha（2017）→ 0.23 ha（2021 以降）の変化。**取得か、記載修正か。
4. ❓ **2021 年時点の Demeter 会員状態。**Biodyvin と Ecocert は 2021 年で確定したが、Demeter は 2023 年以降しか捕捉が無い。
5. ❓ **創業年 1942（✅ 造り手）と 1949（🏢 Biodyvin）、承継年 1983 と 1982 の食い違い。**一次記録（公証・地籍）に当たれば決着するが、本 run では未着手。
6. ❓ **2021 年産の米国輸入経路。**🏛 COLA でブランド `ARLAUD` 27 件を確認したが、実測範囲は 2014〜2017 に集中し、2021 年産に対応する承認を特定できていない。COLA の検索結果にヴィンテージ列が無いことも制約。
7. ❓ **canonical のバイト同一散文が他の生産者にも波及しているか。**🔒 ブリーフの実装禁止により本書は走査していない。**`CDX-322` として orchestrator に引き継ぐ。**
