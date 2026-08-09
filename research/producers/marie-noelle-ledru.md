# Marie-Noëlle Ledru

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素・`producer` 異なり数 実測 383）に `Marie-Noëlle Ledru` を `producer` に持つレコードは実測 1 件**（`ledru-grand-cru-2015`）。全文字列走査（`json.dumps` 全体・`ledru` 小文字化）でもヒットは同一の 1 件のみ。
> ⚠️ **matcher の evidence が刷る「canonical キュヴェ 1 件」は、本件では実測と一致した**（Batch 26 で報告された「byte 同一 `name` の折り畳み」は本行では発生していない。自分で数えた結果として 1 件）。
> 🔴 **本書は昇格前の研究記録であり、canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。matcher にも触れていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した造り手自身の旧ドメイン** ／ `🏛` **公的登記・法令**（INSEE-RNE・`recherche-entreprises`・INSEE avis de situation・INAO cahier des charges・Agence Bio opendata・TTB COLA） ／ `🏢` **機関発行者**（Comité Champagne / SGV） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:36b3afeed6` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS` | `Grand Cru Extra Brut` | 2015 | $400 | `unresolved` **0.0**（`producer_state: exact`） |
>
> 🔍 **`_parts`（intake が刷った分解）**: `label: null` ／ `appellation: ""` ／ `appellation_display: "Extra Brut"` ／ `printed_rest: "Grand Cru Extra Brut"` ／ `rank: "Grand Cru"` ／ `style: "extra brut"` ／ `varietal: null`。
> 🔴🔴 **`label = null` ＋ 素の rank+style 文字列 ＋ `unresolved` —— `CDX-135` / `-147` / `-174` の輪郭に完全一致する。本ドシエは、この輪郭が本行でも**成立している**ことを byte 単位で確定した。§Canonical Conflict を参照。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> **造り手のドメインは、許された 3 経路のいずれでも導出できなかったため、プローブの照会先が 1 本も立たなかった。**
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 機関ディレクトリの外部リンク | ❓ **得られず。** Comité Champagne のディレクトリは opt-in の œnotourisme であり、その不在は何の signal も持たない（brief 規則 10）。 |
> | ② 🏢 機関フィシュ本文のメールドメイン（`CDX-134`） | ❓ **得られず。** |
> | ③ 🏛 RDAP registrant × INSEE siège 住所（`CDX-125`） | 🔴 **起動不能**（候補ドメインが 0 本のため）。 |
> | 🔴 名前順列によるドメイン推測 | 🔴 **実行していない。**通算 **0/33** であり、2 度「実在する無関係な事業」を返している（brief 規則 3）。**推測は禁止であり、禁止に従った。** |
> | 🔴 **造り手の声が回収可能な URL 数** | 🔴 **0** |
> | 辞退した URL（`CDX-45`） | **0 本**（robots.txt / ToS による辞退は発生していない） |
>
> 🔴 **したがって本書に `✅`（造り手の署名層）は一行も無い。** 本ドシエは **`🏛` 公的登記・法令のみ**で構成される。
> ⚠️ **検索上位に立つ `champagne-de-vigneron.com` の生産者ページは、本文に mentions légales も SGV への帰属表示も持たず（WordPress / Kadence テーマのクレジットのみ）、機関発行者であることを認証できなかった。**`CDX-93` / `CDX-185` に従い、**本書はこのサイトを一次事実として一切採用していない**（同ページが述べる「1984 年に両親引退」「6ha → 2.5ha」「2016 年で引退」「キュヴェ Goulte」は、本書のどの節にも入っていない）。
>
> ---

## Identity

🏛 **アンボネの同一住所（5 place de la Croix, 51150 Ambonnay）に、Marie-Noëlle Ledru を代表者とする法人が 2 つ、現在も登記されている。**
出典: `recherche-entreprises.api.gouv.fr/search`（JSON を Python で decode。grep していない —— brief 規則 5）＋ 🏛 INSEE avis de situation PDF（`api-avis-situation-sirene.insee.fr/identification/pdf/<SIRET>`、2026-08-09 取得）。

| | 🏛 **CHAMPAGNE MARIE NOELLE LEDRU** | 🏛 **LEDRU Marie Noëlle（個人事業）** |
|---|---|---|
| **SIREN** | **`392 276 549`** | **`339 268 591`** |
| **SIRET（siège）** | `39227654900012` | `33926859100015` |
| **Dénomination / Nom（INSEE avis 本文）** | `CHAMPAGNE MARIE NOELLE LEDRU` | `LEDRU` / `MARIE NOELLE` |
| **Catégorie juridique** | **`6599 - Autre société civile`** | **`Entrepreneur individuel`**（`1000`） |
| **APE** | `01.21Z` Culture de la vigne | `01.21Z` Culture de la vigne |
| **企業の活動開始** | **1993-07-31** | **1986-01-01** |
| **établissement の活動開始（INSEE avis 本文）** | **1993-07-31** | 🔴 **2020-11-01** |
| **état / date_fermeture** | `A`（活動中）／`None` | `A`（活動中）／`None` |
| **住所** | `5 PLACE DE LA CROIX 51150 AMBONNAY` | `5 PL CROIX 51150 AMBONNAY` |
| **登記された代表者** | **`LEDRU MARIE NOELLE SIMONNE FRANCOISE`（生 1949-12）— Gérant et associé indéfiniment responsable**／**`NOIZET BERNADETTE MARIE SIMONE`（生 1948-08）— Associé indéfiniment responsable** | `LEDRU MARIE NOELLE` |

🔴🔴 **`CDX-129`（ヴィンテージを造った法人が今日も在るとは限らない）に対する本件の答え —— 2015 年収穫の時点で連続して存在していたのは、société civile `392 276 549` の側**である。
**個人事業 `339 268 591` は、企業としては 1986 年から活動中と登記されている一方、INSEE avis 本文の「Description de l'établissement」は `Etablissement actif depuis le 01/11/2020` と刷る。2015 年収穫時点でこの SIRET の établissement が開いていたことを、本書は証明できていない。**
⚠️ **`CDX-159` の警告どおり、両法人とも `date_fermeture` は `None` である。`None` は「閉じていない」の証明ではない。**ただし本件では **2 つの公的エンドポイント（`recherche-entreprises` と INSEE avis de situation）が法形態・活動状態・住所について一致した**ため、「2015 年当時 société civile が存在した」は堅い。

🔴 **同姓の近隣法人（取り違え防止 —— 全て 51150 Ambonnay）**

| SIREN | 名称 | 状態 | 備考 |
|---|---|---|---|
| `348473828` | `MARIE CHIQUE (LEDRU)` | `A`（1988-） | **3 rue des Templiers** — 別住所・別人（`MARIE CLAUDE FRANCOI`） |
| `301582490` | `MICHEL LEDRU` | 🔴 `C`（閉鎖 **2008-08-26**） | |
| `513971374` | `ELISABETH LEDRU (COUTIER)` | 🔴 `C`（閉鎖 **2019-12-25**） | |
| `451797294` | `MARIE LEDRU` | `A`（2004-） | 🔴 **REIMS 51100** — アンボネではない |

⚠️ **`Ledru` 単独を canonical の alias にしてはならない。**アンボネだけで 4 つの Ledru 名義が登記されている。

---

## Overview

🏛 **アンボネ（Ambonnay、Marne 県、51150）に本拠を置く、APE `01.21Z`（ブドウ栽培）の小規模生産体である。**
🏛 **アンボネは、INAO cahier des charges AOC「Champagne」の II b) が列挙する 17 のグラン・クリュ・コミューンの筆頭に置かれている**（本書が PDF 本文を直接読んで確認。§Location）。
🏛 **米国市場では、ブランド名 `LEDRU` の TTB COLA が 1 件だけ存在する**（2025-05-14 承認、輸入元 Greffage Imports, LLC）。**2000-01-01 → 2014-12-31 の窓では 0 件**（§Important Cuvées）。

🔴 **確定していないこと（本書が主張しないこと）**: 所有面積、区画、樹齢、年産本数、承継の経緯、引退の有無と時期、キュヴェの全ラインナップ、醸造の実践。
**造り手の署名層が 0 行であるため、これらはいずれも一次資料を持たない。**

---

## History

🏛 **登記が述べる日付だけを、時系列で置く。血縁・承継・引退を本書は主張しない。**

| 年 | 🏛 登記事象 |
|---|---|
| **1986-01-01** | 個人事業 `LEDRU Marie Noëlle`（SIREN `339268591`）の企業活動開始日 |
| **1988-01-01** | `MARIE CHIQUE (LEDRU)`（SIREN `348473828`、3 rue des Templiers）の活動開始 |
| **1993-07-31** | 🔴 **société civile `CHAMPAGNE MARIE NOELLE LEDRU`（SIREN `392276549`）の設立および siège établissement の開設。以後 2026-08-09 現在まで `A`。** |
| **2008-08-26** | `MICHEL LEDRU`（`301582490`）閉鎖 |
| **2015**（収穫年） | 🔴 **société civile `392276549` は活動中。OBP の 2015 年ヴィンテージを説明できる唯一の連続法人。** |
| **2019-12-25** | `ELISABETH LEDRU (COUTIER)`（`513971374`）閉鎖 |
| **2020-11-01** | 🔴 **個人事業 `339268591` の établissement 活動開始日（INSEE avis 本文）** |
| **2025-05-14** | 🏛 **TTB COLA `25127001000164`（brand `LEDRU`）承認** |

⚠️ **1980 年代の経営引継ぎ、6ha → 2.5ha の縮小、2016 年での引退といった記述は、認証できない出版者（§手順 0）にしか見つからなかった。本書は採用しない。**
❓ **造り手自身が語った沿革は 0 行。**

---

## Location

🏛 **siège: 5 place de la Croix, 51150 Ambonnay（Marne）。INSEE コミューンコード `51007`**（`geo.api.gouv.fr/communes?nom=Ambonnay` で実測）。
⚠️ **`recherche-entreprises` の `code_commune` facet に誤ったコード（`51009`）を渡すと、エラーではなく `total_results: 0` が返る。**同一クエリの `q=` のみでは 6 件が返る。**この 0 を「アンボネに Ledru は登記されていない」と読めば、自信ある誤答になっていた**（→ `CDX-197`）。

### 🏛 AOC「Champagne」の grand cru 表示規定（本書が PDF 本文を読んだ）

**規則 11b に従い、二次情報に頼らず cahier des charges 本文を直接読んだ。**
取得: `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（928,728 B・25 頁）および `https://extranet.inao.gouv.fr/fichier/PNOCDCChampagne.pdf`（244,863 B・28 頁）。抽出は `pdfminer.six`。

**抽出の生存確認（規則 6）**: 前者で `Champagne` 28 / `appellation` 62 / `vendange` 10 / `Ambonnay` 1 / `Verzenay` 1、後者で `Champagne` 34 / `appellation` 67。**CID フォントによる沈黙は起きていない。**

**II b) 本文（空白正規化後、2 文書で同一）:**

> b) En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions “grand cru” et “premier cru” **pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne** : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.

🔴🔴 **これが 3 点を同時に確定する。**
**①** **`CDX-186`（規則 11b）は正しい。**Champagne の CDC は**コミューンを列挙する**。「1919 年法 17 条に委任しているのでコミューン一覧テストは 0 を返す」という旧 `CDX-165` は誤りである。**本書は独立した 2 文書で再現した。**
**②** **`CDX-152` は本文で裏付けられた。**条文は **`raisins récoltés`（収穫された果実）** に結び付けており、登記 siège には一切言及しない。**したがって「siège がどこか」から grand cru 表示の適否を推論してはならない。**
**③** **Ambonnay は 17 コミューンの筆頭にある。**アンボネで収穫された果実からの Champagne が `Grand Cru` を表示することは、条文どおり適法である。

⚠️ **`CDX-153` の再現**: 条文は **`Ay`**（トレマ無し）と刷る。生産者側の表記 `Aÿ` で全文検索すると **0 ヒット**（実測: `Ay,` 1 / `Aÿ` 0）。同様に 2022 版は **`Arbane`**（`Arbanne` は 0）。
🔴 **さらに本バッチで新たに測った落とし穴（→ `CDX-198`）**: 2 文書は**引用符の形が違う**。`PNOCDCChampagne.pdf` は `“grand cru”` と刷るが、`3-CDC-Champagne-PNO.pdf` は **`“ grand cru “`**（開き引用符が両側・内側に空白）と刷る。**カーリー引用符ごと検索した照会は、後者で 0 を返す。**引用符と内部空白を剥がしてから照合すること。

⚠️ **取得した 2 文書はいずれも PNO（procédure nationale d'opposition）文書であり、2015 年収穫を支配した homologué 版そのものではない。**ただし II b) の本文は 2 文書間で一字も違わない。

---

## Farming

🏛 **Agence Bio opendata（`opendata.agencebio.org/api/gouv/operateurs/`）に、`LEDRU` を名に含む有機認証事業者は Marne 県に 1 件も無い。**
実測: `nom=LEDRU` → **nbTotal 3**、内訳は `Bio c' Bon PARIS LEDRU ROLLIN`（33610）／`017521 - PARIS LEDRU ROLLIN LA VIE CLAIRE`（75011）／`M.S LEDRU ROLLIN - NATURALIA`（75011）。**3 件すべてパリの Ledru-Rollin 通りの小売店であり、アンボネの生産者ではない。**

✅ **陽性対照（同一エンドポイント・同一パラメータ名 —— brief 規則 4 / `CDX-111`）**: `nom=LECLAPART` → **nbTotal 2**、`Champagne david Leclapart`（TRÉPAIL 51380）＋ `COSMOS LECLAPART David`（TRÉPAIL 51380）。**シャンパーニュの造り手を、村と郵便番号まで正しく返す。したがって上の不在は有効な不在である。**

🔴🔴 **本バッチで測った新しい沈黙（→ `CDX-199`）**: **この API は未知の facet 名をエラーにせず、コーパス全体を返す。**
実測: `?zzznotafacet=xyz` → **`nbTotal: 137025`**（＝全件）。`?lieu=Ambonnay` も **同じ 137025** を返す ——**`lieu` は facet として存在しない。**
🔴 **`CDX-188`（COLA に誤フィールド名を投げると 140,344 の未フィルタ件数が返る）と同型である。「件数が返った」ことは「絞り込みが走った」ことの証明にならない。**逆に `departements=51` を付けた照会は **0** を返したが、これも facet 名が有効である証明が無いため、**本書はその 0 を根拠に使っていない。**採用したのは、陽性対照で生存を証明した `nom` facet のみである。

⚠️ **有機認証の不在は「有機的に栽培していない」を意味しない。**Agence Bio は認証登録簿であり、未認証の実践を記録しない。
❓ **栽培の実践（被覆作物、耕起、処理、収量管理、樹齢、区画）については一次資料が 0 行。本書は一行も書かない。**
⚠️ **HVE annuaire は本 run で照会していない**（`CDX-45` による辞退ではなく、単に未実施）。**未実施を不在として報告しない。**

---

## Winemaking

🔴 **造り手の署名層が 0 行であるため、実践については何も確定していない。**
書けるのは、🏛 cahier des charges が AOC「Champagne」全体に課す下限だけであり、**それはこの造り手について何も語らない。**

❓ **未確定（canonical が主張している項目を含む）**: 圧搾、発酵容器（木樽の有無）、酵母、マロラクティック発酵の有無、シュール・リー期間、デゴルジュマン方法、ドザージュ量。
🔴 **canonical の `winemaking` / `aging` / `dosage` フィールドは、本書が確認できた一次資料と対応していない**（§Canonical Conflict `C-2`）。

---

## Style

🔴 **0%。一行も無い。**
**造り手のテイスティングノートも、機関発行者による官能記述も、1 件も回収できていない。**
🔴 **一般論で埋めていない**（brief「Never invent. Never pad.」／`D-2026-08-08-14` の先例に準拠）。

---

## Important Cuvées

### 🍾 `Grand Cru Extra Brut` 2015 — $400（OBP `36b3afeed6`）

🏛 **表示の適法性は確定した。** アンボネは CDC II b) の grand cru コミューンであり、条文は**収穫地**に結び付ける。**アンボネで収穫された果実からの Champagne が `Grand Cru` を表示することは適法である。**
🏛 **`Extra Brut` は EU/仏の残糖表示区分であり、`Grand Cru` と併記可能。**
🔍 **メニューは `label`（キュヴェ固有名）を刷っていない。**`_parts.label` は `null`、`printed_rest` は `Grand Cru Extra Brut` ——**印字は格 + 残糖区分だけで構成されており、固有名を持たない。**

### 🏛 TTB COLA（brand `LEDRU`）

**正しい照会手順で実測した**（後述 `CDX-200`）。

| 窓 | 照会 | 実測 |
|---|---|---|
| **2015-01-01 → 2026-12-31** | `productOrFancifulName=LEDRU`, `productNameSearchType=E` | 🔴 **`Total Matching Records: 1`** |
| **2000-01-01 → 2014-12-31** | 同上 | 🔴 **`No results were found that match the search criteria specified.`**（明示ゼロ） |
| ✅ **陽性対照** `BOLLINGER` 2015-2019 | 同一パラメータ | **`Total Matching Records: 107`** |

**唯一の COLA（🏛 `viewColaDetails.do?ttbid=25127001000164`、25,128 B / md5 `528d08592969c7cbe3cb2fdd3c7411cb`）:**

| 項目 | 値 |
|---|---|
| TTB ID | `25127001000164` ／ Serial `25J524` ／ Vendor `15346` |
| Status | **APPROVED**、**Approval Date 2025-05-14** |
| Class/Type | **SPARKLING WINE/CHAMPAGNE** ／ Origin **FRANCE** |
| Brand Name | **`LEDRU`** |
| Fanciful Name | 🔴 **空** |
| Grape Varietal(s) | 🔴 **`N/A`** |
| Permit holder | **`NY-I-21274` — Greffage Imports, LLC, 9 Skyline Dr Unit G, Hawthorne, NY 10532** |

🔴 **COLA も `Fanciful Name` を空で刷っている。**メニューの `label = null` は、intake の欠落ではなく、**このラベルが固有名を持たないという事実の反映である可能性が高い**（証明ではない）。
⚠️ **ラベル画像は取得していない**（`CDX-86`: 画像 endpoint はセッション内で前回の画像を返す。1 セッション 1 枚 + checksum が要る）。

### ⚠️ Special Club（Club Trésors de Champagne）

🔴 **本行に Special Club は関与しない。**メニュー印字にも canonical の `name` / `classification` にも `Special Club` / `Club Trésors` の文字列は 1 字も無い。
⚠️ **`CDX-187`（会員資格は時変であり、今日の名簿だけでも、アーカイブ名簿だけでも自信ある誤答になる）に従い、本書は Ledru の会員資格について肯定も否定もしない。**関与しない以上、日付つき会員窓を確定する作業は行っていない。**沈黙は意図的である。**

---

## Staff Notes

**フロアで言ってよいこと（🏛 で裏付けがある）**

1. **アンボネのグラン・クリュ。**INAO の cahier des charges が Ambonnay をグラン・クリュ 17 コミューンの筆頭に挙げており、ラベルの `Grand Cru` は法的に正しい。
2. **アンボネ村の中心、5 place de la Croix に登記された小さな造り手。**代表者は Marie-Noëlle Ledru（1949 年生）。法人は 1993 年設立の société civile。
3. **米国に入っているのは 1 つの輸入元経由（Greffage Imports, NY）で、ラベル承認は 2025 年 5 月。**2000–2014 年には米国ラベル承認が 1 件も無い。**流通量が極めて限られていることの、事実に基づく言い方はこれである。**

🔴🔴 **言ってはいけないこと（本書が裏を取れなかった）**

4. ⚠️ **「年産数千本」「カルト的」「引退した」「6ha から 2.5ha に減った」「1984 年に両親から継いだ」—— 全て一次資料が無い。**canonical の散文と、認証できない出版者にしか無い。
5. ⚠️ **「マロラクティック発酵なし」「古樽で発酵」「5 年以上シュール・リー」「ドザージュ 2–3 g/L」「樹齢 40 年以上」—— 全て canonical の記述であり、本書は一次資料で確認できなかった。**
6. ⚠️ **「ピノ・ノワール 75% / シャルドネ 25%」も同様。**🏛 COLA は `Grape Varietal(s): N/A` を刷る。
7. 🔴 **`Ledru` 単独で呼ばない。**アンボネだけで 4 つの Ledru 名義が登記されており、うち 2 つは既に閉鎖している。
8. ⚠️ **有機認証は無い**（🏛 Agence Bio、陽性対照つき）。「ビオ」と言ってはいけない。

---

## Akio's Insight

---

## Canonical Conflict

🔒 **記録のみ。canonical を書き換えていない。matcher に触れていない。調査もここで止めている。**

### 🔴🔴 `C-1` — `CDX-135` / `-147` / `-174` の **6 例目**。本行は byte 完全一致である。

**matcher は `unresolved` / `confidence 0.0` を刷り、evidence に「`'Marie-Noëlle Ledru'` の canonical キュヴェ 1 件に一致無し: `'Grand Cru Extra Brut'`」と書いた。**
**しかし、その「1 件」の中に、探している文字列がそのまま入っている。**

| フィールド | canonical `ledru-grand-cru-2015` の値 | メニュー `Grand Cru Extra Brut` との関係 |
|---|---|---|
| `classification` | **`Grand Cru Extra Brut`** | 🔴🔴 **byte 完全一致**（UTF-8 `4772616e64204372752045787472612042727574` / `4772616e64204372752045787472612042727574`。Python で `.encode('utf-8')` 同士を比較して `True`） |
| `name` | `Grand Cru Extra Brut Ambonnay` | 🔴 **メニュー文字列を前方一致で完全に含む** |
| `subregion` | `Ambonnay Grand Cru — Montagne de Reims` | 部分一致（`Grand Cru`） |
| `vintage` | **`2015`** | 🔴 **OBP `source_vintage_raw` `2015` と一致** |
| `producer` | `Marie-Noëlle Ledru` | 🔴 **`producer_state: exact` が既に立っている** |

🔴🔴 **生産者が `exact`、ヴィンテージが一致、`classification` が byte 単位で完全一致していて、なお `confidence 0.0` である。**
**理由は既知**: matcher は `classification` も `name` も `subregion` も読まず、`proposed_canonical_cuvee` の探索を「キュヴェ名」フィールドに限定している。**本行は、この欠陥の最も純粋な形である ——「部分集合」でも「表記ゆれ」でもなく、完全な同一文字列が落ちている。**
✅ **`CDX-149` の境界は本件でも成立**: canonical 928 件のうち `source_section` を持つレコードは **実測 0 件**（Python で全件走査）。**キュヴェ名の `source_section` への繰り上がりは、本件では発生していない**（メニュー側 `source_section` は `FRANCE | SPARKLING > CHAMPAGNE | BLENDS` という節見出しであり、キュヴェ名ではない）。
🔒 **修正はしていない。正解は既に canonical に在る。**

### ⚠️ `C-2` — canonical の散文が、本書が一次資料で裏を取れた範囲を大きく超えている。

`ledru-grand-cru-2015` は `description` / `tasting` / `terroir` / `winemaking` / `obp_note` に、年産本数（「数千本」）、樹齢（「40 年以上」）、マロラクティック発酵の不実施、シュール・リー 5 年以上、ドザージュ 2–3 g/L、セパージュ比率（PN 75 / CH 25）、`points: 95` を書いている。
🔴 **本書は、これらのいずれについても一次資料を得られなかった。**🏛 COLA は `Grape Varietal(s): N/A` を刷る。
⚠️ **`CDX-167` の逆パターンである。**`exact`/`1.0` が「散文の不在」を隠すのに対し、**本行は `unresolved`/`0.0` でありながら、canonical 側に豊富だが未検証の散文が付いている。**「一致しなかった」ことは「canonical の中身が正しい」ことの検査を一度も走らせない。
🔒 **記録のみ。canonical の散文を削除・修正していない。**

### ⚠️ `C-3` — alias 設計への注意（昇格時）

**`Ledru` 単独を alias にしてはならない。**🏛 51150 Ambonnay に `MARIE LEDRU`（`339268591`）・`MARIE CHIQUE (LEDRU)`（`348473828`）・`MICHEL LEDRU`（閉鎖）・`ELISABETH LEDRU (COUTIER)`（閉鎖）、51100 Reims に `MARIE LEDRU`（`451797294`）が登記されている。
🔒 **登録は canonical への書き込みであり、本書では行っていない。**

---

## Sources

| 層 | 出典 | 実測 |
|---|---|---|
| 🏛 | `recherche-entreprises.api.gouv.fr/search`（JSON / Python decode） | `q=ledru ambonnay` → 6 件。SIREN `392276549`・`339268591`・`348473828`・`301582490`・`513971374` |
| ✅ | 同 API の陽性対照 | `q=bollinger` → **263 件**、`CHAMPAGNE BOLLINGER`（`334594777`, AY-CHAMPAGNE）を含む |
| 🏛 | INSEE avis de situation PDF `39227654900012` | 180,932 B。`6599 - Autre société civile`、entreprise/établissement とも 1993-07-31 から active |
| 🏛 | INSEE avis de situation PDF `33926859100015` | 158,536 B。`Entrepreneur individuel`、**établissement は 2020-11-01 から active** |
| 🏛 | `geo.api.gouv.fr/communes?nom=Ambonnay` | INSEE code **`51007`**、CP `51150` |
| 🏛 | INAO `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf` | 928,728 B / 25 頁。II b) の 17 コミューンを本文で読了 |
| 🏛 | INAO `extranet.inao.gouv.fr/fichier/PNOCDCChampagne.pdf` | 244,863 B / 28 頁。II b) の本文が上と一字一句同一 |
| 🏛 | Agence Bio opendata `nom=LEDRU` | nbTotal **3**（全てパリの小売店） |
| ✅ | 同 API の陽性対照 `nom=LECLAPART` | nbTotal **2**（TRÉPAIL 51380 の 2 事業者） |
| 🏛 | TTB COLA 検索（`publicSearchColasBasicProcess.do?action=search`） | `LEDRU` 2015-2026 → **`Total Matching Records: 1`**／2000-2014 → **明示ゼロ** |
| ✅ | 同エンドポイントの陽性対照 | `BOLLINGER` 2015-2019 → **`Total Matching Records: 107`** |
| 🏛 | TTB COLA 詳細 `ttbid=25127001000164` | 25,128 B / md5 `528d08592969c7cbe3cb2fdd3c7411cb` |
| 🔍 | `migration/out/export/db_wine_canonical.json`（read-only） | 928 件・producer 異なり **383**・`ledru` 全文ヒット **1**・`source_section` 保持 **0** |
| 🔍 | `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（read-only） | 704 行中、当該生産者は **1 行** |
| ⚠️ | `champagne-de-vigneron.com/growers/marie-noelle-ledru/` | 🔴 **不採用。**mentions légales も SGV 帰属も無く、機関発行者として認証できない（`CDX-93` / `CDX-185`） |
| ✅ | **造り手自身の署名層** | 🔴 **0 行。**許された 3 経路すべてが閉じた |
| 📄 | **Internet Archive** | 🔴 **0 URL。**照会先ドメインが導出できず、名前順列は禁止（規則 3） |

---

## Confidence

| 節 | % | Confidence | 理由 |
|---|---|---|---|
| **Identity** | **95%** | **High** | 🏛 2 SIREN・2 SIRET・法形態・APE・設立日・établissement 開始日・代表者 2 名（生年月）まで、2 つの公的エンドポイントの一致で確定。同姓 5 法人の判別も完了 |
| **Overview** | **65%** | **Medium** | 確定した範囲だけを述べ、確定していない領域（面積・年産・承継）を明示している |
| **History** | **55%** | **Medium** | 🏛 登記の日付 8 件を時系列で確定。⚠️ **造り手が語った沿革は 0 行**。1984 年承継・2016 年引退は不採用 |
| **Location** | **92%** | **High** | commune・INSEE コード・住所・CDC II b) 本文（2 文書で同一）・grand cru 表示の法的根拠を確定。❓ 区画・面積は 0 |
| **Farming** | **50%** | **Medium** | 🏛 Agence Bio の不在を**陽性対照つき**で有効化。⚠️ facet の沈黙も測って回避した。**実践については 0 行** |
| **Winemaking** | **10%** | 🔴 **Low** | 法令の下限のみ。造り手の実践は 0。canonical の記述は裏が取れず |
| **Style** | **0%** | 🔴 **None** | 一行も無い。埋めていない |
| **Important Cuvées** | **72%** | **Medium-High** | 🏛 `Grand Cru` 表示の適法性を条文本文で確定。🏛 COLA を 1 件特定し、輸入元・承認日・`Fanciful Name` 空・`Varietal N/A` まで確定。❓ セパージュ・ドザージュは未確定 |
| **Staff Notes** | **90%** | **High** | 言ってよい 3 点と、言ってはいけない 5 点を根拠つきで分離 |
| **Canonical Conflict** | **98%** | **High** | 🔴 **byte 単位の完全一致を Python で証明。`CDX-135` 系の最も純粋な実例** |
| 🔴 **総合** | 🔴 **71%** | **Medium-High** | |

reached_70: YES

🔴 **バーは超えた。ただし超え方は Alex Moreau 型である ——**
**本ドシエの価値の大半は「造り手について語れること」ではなく、①`Grand Cru` 表示が法的に正しいと条文本文で確定したこと ②2015 年収穫を説明できる法人を 2 つの公的エンドポイントの一致で特定したこと ③canonical に正解が byte 単位で在るのに matcher が落としている、という最も純粋な実例を確定したこと、にある。**

⚠️ **`Style` 0% / `Winemaking` 10% は埋めていない。**一般論で水増ししていない。
🔴 **不足はすべて「造り手の署名層が 1 行も回収できなかった」ことに由来する。輸入元 Greffage Imports, LLC のテクニカルシートが最短の解決路である。**

---

## Open Questions

1. 🔴🔴 **`ledru-grand-cru-2015` の散文（年産数千本・樹齢 40 年以上・MLF なし・シュール・リー 5 年以上・ドザージュ 2–3 g/L・PN 75/CH 25・`points: 95`）の出所はどこか。**本書はいずれも一次資料で確認できなかった。🏛 COLA は `Grape Varietal(s): N/A` を刷る。**昇格前に出所を確定する必要がある。**
2. 🔴 **2015 年産を瓶詰め・出荷したのは société civile `392276549` か。**登記は同法人が 2015 年に活動中であったことしか述べない。⚠️ APE は統計分類にすぎない（INSEE avis 本文の明示的警告）。**ラベル実物または輸入元書類が要る。**
3. 🔴 **個人事業 `339268591` の établissement が 2020-11-01 開始と刷られる理由は何か。**移転・再開・登記整理のいずれかを、`recherche-entreprises` と INSEE avis は区別しない。**INPI-RNE の直接照会（要認証）が要る。**
4. ❓ **`Grand Cru Extra Brut` は固有のキュヴェ名を持つか。**メニューの `label` は `null`、🏛 COLA の `Fanciful Name` も空。**2 つの独立した出所が同じ沈黙を返している**が、これは「固有名が無い」の証明ではない。**ラベル画像 1 枚で解ける**（`CDX-86` に従い 1 セッション 1 枚 + checksum）。
5. 🔴 **造り手の公式サイトは存在するか。**許された 3 経路すべてが閉じた。**輸入元 Greffage Imports への照会が最短。**
6. ⚠️ **`NOIZET BERNADETTE MARIE SIMONE`（生 1948-08、associé indéfiniment responsable）と Marie-Noëlle Ledru の関係。**登記は 2 人が同一 société civile の無限責任社員であることしか述べない。**一次資料が出るまで語らない。**
7. ⚠️ **引用した cahier des charges 2 文書はいずれも PNO であり、2015 年収穫を支配した homologué 版そのものではない。**II b) 本文が 2 文書間で同一であることは確認したが、homologué 版との同一性は証明していない（`CDX-157`: BO-Agri の束から節 offset を特定する作業が要る）。
8. ❓ **区画・面積・樹齢・年産本数は 1 件も確定していない。**
9. ⚠️ **HVE annuaire を照会していない。**未実施であり、不在ではない。
