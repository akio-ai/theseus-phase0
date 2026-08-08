# Domaine Jamet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Jamet"` のレコードは 0 件である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.cote-rotie-jamet.com`。真正性は §Sources で登記照合済み）
> `📄` **同一ドメインの旧版を Internet Archive から復元したもの**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Côte Rôtie cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ TTB）
> `🏢` **機関発行者**（Inter Rhône ＝ ヴァレ・デュ・ローヌの職業間組織）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:96ed4242ee` ＝ inventory `source_line_no` 1113）
>
> ---
>
> 🔴 **① canonical 上の形は「どこにも無い」である —— しかも collision すら 1 件も無い。**
> 🔍 **canonical 928 件を全フィールド JSON 文字列化して `jamet`（大小無視）に当てた。**ヒット 0 件**。第三者評言の散文の中にも 1 度も現れない。**
> 🔍 **matcher 側も空である。`research/out/t-01/mapping.json` 768 行のうち非空 `canonical` を持つ 434 行が参照する `producer:` id は 112 種で、その中に Jamet は無い。`source_line_no 1113` の `canonical` は `{}` である。**
> 🔍 **`research/store/t-01/shells.json`（1047 shell）には producer / product / release の 3 段が立っているが、3 者とも `canonical: {}` である。**
> → 🔴 **すなわち Batch 21 の Rieussec が「名前としては 2 度書かれているが生産者としては 0 件」だったのに対し、本件は**名前としても 0 件**である。本バッチで最も清潔な absent-everywhere 事例。**
> 🔍 **ただし canonical は Côte-Rôtie 自体は持っている —— `Domaine Clusel-Roch` 3 件（`Côte-Rôtie — Verenay` 系）と `E. Guigal (Maison Guigal)` 2 件（`La Mouline` / `La Turque` 2020）の計 5 件。すなわち canonical の Côte-Rôtie 表現は 2 生産者しかない。**
>
> 🔴 **② `_parts.label = null` はラベル実物で決着した —— ただし 4 分類の枠組みが本件には合わない。**
> 🔴 **造り手のラベル画像 4 枚を実体取得して読んだ。ベースの `Côte-Rôtie` は `DOMAINE Jamet` → `Côte-Rôtie` → `Appellation Côte-Rôtie Protégée` → `Mise en bouteille à la propriété` → `Corinne, Jean-Paul & Loïc JAMET` → `« Le Vallin » - AMPUIS - France` の 6 要素で、**キュヴェ行は空**である。**
> 🔴 **ところが同じテンプレートの `Côte-Brune` は `Appellation Côte-Rôtie Protégée` の直下に赤字で `Côte-Brune` を、`La Landonne` は同じ位置に赤字で `La Landonne` を、`Fructus Voluptas` は紫字で `Fructus Voluptas` を刷る。**このラベル書式にはキュヴェ行が設計上存在する**。**
> → 🔴 **したがって「造り手のラベル・テンプレートにキュヴェ行が無い」という `absent` の定義は本件では**偽**である。本件の null は**ワイン単位で** `absent`（ベースの Côte-Rôtie にはキュヴェ名が無い）だが、**生産者単位では template にキュヴェ行が在る**。分類枠組みが生産者スコープであることの直撃例である。** → §Canonical Conflict ③
> 🔴 **決定的な絞り込みが 1 つ効いた —— ✅ 造り手自身が `La Landonne` について `was bottled only for vintage 2018, 2019 and 2022` と書いている。**OBP の 2023 は La Landonne ではありえない**。残る候補は `Côte-Rôtie`（ベース）・`Côte-Brune`・`Fructus Voluptas` の 3 本。**
> 🔍 **メニュー側の陽性対照も取れている。`FRANCE | RED > RHÔNE` 節 18 行のうち 6 行（Beaurenard `Le Boisrenard`／Marc Sorrel `Le Gréal`／Thierry Allemand `Chaillot`×2・`Reynard`×2／Alléno & Chapoutier `Croix de Chabot`）は `product_name` にキュヴェを現に持つ。**同じ節の転記経路はキュヴェを運べる**。運ばれなかったのは、運ぶものが無かったからである蓋然性が高い。**
>
> 🔴 **③ `_collision_risk: LOW` は実測で誤りである。`Jamet` はローヌ北部で最も危険な同名群の 1 つである。**
> 🏛 **企業登録の `Jamet` は `total_results: 4 486`。ブドウ栽培（NAF `01.21Z`）に絞ってなお 21 件。**
> 🔴 **うち Ampuis（Côte-Rôtie の中心コミューン）に 2 件 —— `CHRISTIAN JAMET`（791712052）と `VIGNOBLE JEAN-LUC JAMET`（883903536）。**
> 🔴🔴 **ところが本ドシエの対象である `GAEC JAMET`（340409259）は **NAF `01.24Z`（仁果・核果栽培）で登録されており、`01.21Z` フィルタに一切かからない**。すなわち「ブドウ栽培で絞り込む」という定石が、Côte-Rôtie で最も有名な Jamet を**取りこぼしたうえで別の Jamet を 2 件返す**。** → §Canonical Conflict ⑤(a)
>
> 🔴 **④ 認証は 1 つあり、それは 2023 年産のこのボトルに届かない。**
> 🏛 **HVE 公式 annuaire（実測 25 329 行）: `GAEC JAMET ; 4600 ROUTE DU RECRU - LE VALLIN ; 69420 ; AUVERGNE-RHONE-ALPES ; RHONE ; AMPUIS ; ; ; Viticulture ; OUI ; 14/05/2025`。**
> 🔴 **2023 年の収穫は 2025-05-14 の認証より前である。「HVE のワイン」と言ってはならない。** → §Staff Notes ⚠️ ①
> 🏛 **Agence Bio: 4 つの Jamet 系 SIRET すべてで `nbTotal: 0`。陽性対照（`?siret=47120450300018` → `nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC`）は通っている。すなわち経路は生きていて、登録が無い。**
>
> 🔴 **⑤ INAO の decoy を 1 本掴んだ（`D-2026-08-08-03` の直撃）。**
> 🔴 **検索が返した 2 つの BO-AGRI PDF は**どちらも 11 頁・どちらも `Publié au BO du MASA le 18 juillet 2024`・どちらも `homologué par arrêté du 4 juillet 2024`** である。`file` でも頁数でも公開日でも区別できない。本文の AOC 名を読んで初めて、一方が **CONDRIEU** であることが判った。**
> ⚠️ **なお Jamet は Condrieu も造っているので、この decoy は捨てずに参考として保存した。だが Côte-Rôtie の規定として引用してはならない。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で challenge に遭遇した。停止した。**not retrieved であって not registered ではない。** → §Sources
> ⚠️ **② 🏢 Inter Rhône の `CHIFFRES CLES 2025` PDF は取得できたが、AOC 別の認証比率テーブルが抽出時に列ずれを起こしており、`CÔTE ROTIE` の行に対応する数値を安全に特定できなかった。**推測で割り当てていない**。** → §Open Questions 6
> ⚠️ **③ ドメーヌの栽培面積（ha）はどの層からも取れていない。造り手も、登記も、機関発行者も数字を出していない。**近隣生産者の値を代入していない。**
> ⚠️ **④ 2023 年の分析値（度数・収量・収穫日・セパージュ比率）はどこからも取れていない。ラベル画像に `13% vol.` の印字はあるが、これは造り手サイト上の**汎用ボトル画像**であってヴィンテージ表示が無いため、2023 の度数として扱わない。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Jamet`**（`producer_heading` / `producer_or_brand`）＋ `classification_text: "Côte-Rôtie"` ＋ `vintage_text: "2023"` ＋ `ignored_trailing_numeric: "660"`。**`product_name` は空文字列** |
| **公式表記** | ✅ **`Domaine Jamet`**（`cote-rotie-jamet.com`）／ ✅ **連絡先頁の署名は `Domaine JAMET ／ Corinne, J-Paul, Fanny & Loïc Jamet`** |
| 🔴 **ラベル実物の文字列**（実体取得・`file` で PNG 検証済み） | 🔴 **ベース: `DOMAINE` ／ `Jamet` ／ `Côte-Rôtie` ／ `Appellation Côte-Rôtie Protégée` ／ `Mise en bouteille à la propriété` ／ `Corinne, Jean-Paul & Loïc JAMET` ／ `« Le Vallin » - AMPUIS - France` ／ `75cl`**<br>🔴 **`Côte-Brune`: 上と同一書式＋アペラシオン行の直下に**赤字の `Côte-Brune`**<br>🔴 **`La Landonne`: 同位置に**赤字の `La Landonne`**<br>🔴 **`Fructus Voluptas`: **書式が違う** —— 白／銀のラベルと銀キャップ、肩書が `DOMAINE` ではなく `J. PAUL & LOÏC`、瓶詰め文言が `Mise en bouteille à Ampuis`（`à la propriété` ではない）、キュヴェ行は**紫字** |
| 🔴 **法人（🏛 公的登録）** | 🔴 🏛 **`GAEC JAMET` ／ SIREN `340409259` ／ `nature_juridique 6533`（GAEC）／ TVA `FR52340409259`**<br>🏛 **siège SIRET `34040925900017` ＝ `LE VALLIN 4600 ROUTE DU RECRU 69420 AMPUIS`（commune INSEE `69007`、`45.5158, 4.7930`）**<br>🔴 **`activite_principale: 01.24Z`（`naf25 01.24Y`）** ⚠️ **＝「仁果・核果の栽培」。ブドウ栽培 `01.21Z` ではない**<br>🏛 **`date_creation 1986-12-22` ／ `date_debut_activite 2008-01-01` ／ `etat_administratif: A` ／ `nombre_etablissements: 1` ／ `tranche_effectif_salarie: 02`（2023 年基準）／ `liste_idcc: ["7024"]` ／ `est_bio: false`**<br>⚠️ **`finances` は `null`（GAEC は公示義務が無い）** |
| 🔴 **役員（🏛 登録）** | 🏛 **`JEAN PAUL JAMET`（1959-07）— Gérant**<br>🏛 **`CORINNE JAMET (BONNARD)`（1969-10）— Gérant**<br>🏛 **`LOIC JOSEPH JAMET`（1993-02）— Gérant**<br>🏛 **`FANNY MARIE JAMET`（1995-01）— Gérant**<br>🏛 **`SORHOGECO`（SIREN 404971830）— Commissaire aux comptes titulaire** |
| 🔴 **同一家族の別法人（🏛 登録）** | 🔴 🏛 **`JAMET JEAN PAUL ET LOIC` ／ SIREN `794406892` ／ NAF `46.34Z`（飲料卸）／ 同一住所 ／ `date_creation 2013-08-01` ／ Gérant = Jean-Paul・Corinne**<br>🔴 🏛 **`GROUPEMENT FONCIER AGRICOLE JEAN-PAUL JAMET` ／ SIREN `791737968` ／ NAF `68.20B`（農地保有）／ 同一住所 ／ `date_creation 2013-03-01` ／ Gérant = Jean-Paul、他 4 名（Corinne・Loïc・Fanny・`DORIAN DYLAN JAMET` 1998-07）** |
| **ドメイン** | ✅ **`www.cote-rotie-jamet.com`**（真正性は §Sources で登記照合）<br>⚠️ **`domainejamet.fr` は連絡先頁がメールドメインとして刷るが、HTTP では応答しない（web サイトは無い）** |
| **canonical id** | 🔴 **0 件**（§Canonical Conflict） |
| **store 層 shell** | 🔍 **`rs:pro:cd35ce02a2191b02`（producer）／ `rs:pro:2aeb6d1d55d56f39`（product）／ `rs:rel:939b43c91ea4e09e`（release）の 3 段。3 者とも `canonical: {}`、`identity_basis: source_exact`、`source_lines` は 1113 の 1 本のみ。`first_seen`/`last_seen` = 2026-07-29** |

### 🔴 🏛 3 法人の役割分担 —— **登記だけで読み取れる範囲**

🏛 **同一住所（`4600 Route du Recru - Le Vallin, 69420 Ampuis`）に 3 つの法人が同居している:**

| 法人 | 🏛 SIREN | NAF | 設立 | 読み取れること |
|---|---|---|---|---|
| 🔴 **`GAEC JAMET`** | **340409259** | 🔴 **01.24Z** | **1986-12-22** | 🔴 **営農主体。HVE 認証の名義人。役員 4 名がすべて Jamet 家** |
| **`GROUPEMENT FONCIER AGRICOLE JEAN-PAUL JAMET`** | **791737968** | **68.20B** | **2013-03-01** | **農地保有主体（GFA）。子 4 人（Loïc・Fanny・Dorian・および Corinne）が `Autre` 資格で連名** |
| 🔴 **`JAMET JEAN PAUL ET LOIC`** | **794406892** | 🔴 **46.34Z（飲料卸）** | 🔴 **2013-08-01** | 🔴 **卸／ネゴス系の別主体。`Fructus Voluptas` のラベルが `DOMAINE` ではなく `J. PAUL & LOÏC` を冠し、`Mise en bouteille à Ampuis` と刷ることと形が符合する** |

⚠️ 🔴 **ここから先は言えない —— 登記は「`Fructus Voluptas` を 794406892 が瓶詰めしている」とは 1 語も書いていない。**
⚠️ **上表が確立するのは「同一住所に営農／土地保有／卸の 3 主体があり、卸主体は 2013 年に設立された」ことだけである。ラベル書式との対応は**形の一致**であって、証明ではない。** → §Open Questions 4
🔴 **同様に、2013 年に GFA と卸主体が相次いで設立されたという事実は登記から確実だが、**その理由**を述べる一次資料には到達していない。** → §Open Questions 3

### ⚠️ 🔴 同名・近名の別事業者（`CDX-43`）—— **`Jamet` は Ampuis で分岐している**

🏛 **企業登録の `Jamet` は `total_results: 4 486`。`activite_principale=01.21Z` で 21 件。Ampuis で全文検索すると 13 件。**

| 🏛 SIREN | 名称 | 住所 | NAF | 判定 |
|---|---|---|---|---|
| 🔴 **340409259** | 🔴 **GAEC JAMET** | 🔴 **LE VALLIN 4600 ROUTE DU RECRU 69420 AMPUIS** | 🔴 **01.24Z** | 🔴 **本ドシエの対象** |
| 🔴 **883903536** | 🔴 **VIGNOBLE JEAN-LUC JAMET** | 🔴 **ROUTE DU RECRU 69420 AMPUIS** | **01.21Z** | 🔴 ❌ **Côte-Rôtie の**別の生産者**。Gérant = `JEAN-LUC JAMET`（1963-08）／ `BENOIT JAMET`（1999-01）。`date_creation 2020-06-01`。**同じ通りの、別の造り手** |
| ⚠️ **390144509** | **JEAN-LUC JAMET**（個人事業） | **ROUTE DU RECRU 69420 AMPUIS** | **68.20B** | ⚠️ **上の前身にあたる個人登録（`date_creation 1993-01-01`）。土地保有 NAF** |
| 🔴 **791712052** | 🔴 **CHRISTIAN JAMET** | 🔴 **TARTARAS 69420 AMPUIS** | **01.21Z** | 🔴 ❌ **Ampuis のもう 1 人のブドウ栽培者。**`Tartaras` は Domaine Jamet が Côte-Rôtie・Côtes du Rhône の両方で名指しする lieu-dit でもある**ため、住所と区画名が衝突する |
| 🔴 **451954630** | 🔴 **EARL CATHERINE ET PASCAL JAMET** | 🔴 **20 PLACE DU MARCHE 07370 ARRAS-SUR-RHONE** | **01.21Z** | 🔴 ❌ **アルデシュ県の別の生産者。**`est_bio: true`（Agence Bio `numeroBio 23610`）**。**🔴 **しかも `Arras-sur-Rhône` は AOC Côte Rôtie の cahier des charges が「aire de proximité immédiate」として名指しするコミューンである** |
| ❌ **431109412 / 340409259 以外の 07370 群** | **MARCELLE JAMET (DARNAUD) ほか** | **07370 ARRAS-SUR-RHONE** | **01.21Z** | ❌ **同地の `Jamet` 姓の栽培者群** |
| ❌ **483467395 / 343433504 / 440662377 / 430569228 ほか** | **JAMET（Saint-Nicolas-de-Bourgueil）／ JEAN-CHRISTOPHE・MARIE JAMET（Saint-Pey-d'Armens）ほか** | **37140 / 33330 ほか** | **01.21Z** | ❌ **ロワール・ボルドーの同姓栽培者。ローヌとは無関係** |
| ❌ **482894961** | **JEAN JAMET** | **42410 CHAVANAY** | **01.21Z** | ❌ **`etat_administratif: C`（廃止）。Chavanay は Condrieu の aire に含まれる。混同しないこと** |

🔴 **ドメインの罠:**

| ドメイン | 実体 | 根拠 |
|---|---|---|
| ✅ **`cote-rotie-jamet.com`** | ✅ **Domaine Jamet 本体** | **§Sources の真正性チェック参照** |
| ⚠️ **`domainejamet.fr`** | ⚠️ **HTTP 応答なし（DNS/接続いずれも失敗）** | 🔴 **にもかかわらず ✅ 連絡先頁は `contact@domainejamet.fr` を刷る。メールドメインと web サイトは別物である** |
| ❌ **`jamet.fr`** | 🔴 **`www.communication-jamet.fr`（コミュニケーション会社）へ 301** | **HTTP 200・213 940 B。ワインと無関係** |
| ❌ **`jean-lucjamet.com` / `domaine-jamet.com` / `cote-rotie-jamet.fr`** | **本 run では接続できず** | ⚠️ **「存在しない」ではなく「本 run で到達できなかった」** |

---

## Overview

✅ 🔴 **Domaine Jamet は AOC Côte Rôtie の中心コミューン Ampuis（ローヌ県 69420）にある家族経営のドメーヌである。Jean-Paul Jamet が父 Joseph の下で 1976 年に醸造を始め、現在は妻 Corinne と長男 Loïc（および Fanny）とともに営む。**

✅ **造り手自身が要点として書くもの（原文）:**

- ✅ **`From the village of Ampuis, drive four kilometres towards the hills until you reach Domaine Jamet.`**
- ✅ **`The Domaine Jamet lies on a plateau, known as "Le Vallin", with a fabulous view where Mont Blanc and the Alps can be seen in good weather.`**
- ✅ **`Grown on steep hillsides and terraces set out on terraces in what are commonly called "chayets", the vines evolve on a sub-soil mainly composed of schist and to a lesser extent granite.`**
- ✅ **`Bottles with character, such as those of Domaine Jamet, are the result of work on a terroir and especially by a man.`**
- ✅ **`he vinified the wines of Domaine Jamet for the fortieth year`**
- ✅ **`The assemblage, a key word for Jean-Paul, makes it possible to access the Côte Rôtie of the Domaine Jamet.`**

🔴 **本ドメーヌの核は「区画の多さと、その assemblage」である。**✅ **ベースの Côte-Rôtie は `20 parcels of which 15 are in different locations` から造られる。**🏢 **Inter Rhône によれば AOC Côte-Rôtie 全体で `342 HA` ／ `73 officially-registered lieux-dits` であるから、1 軒が 15 の異なる lieu-dit に散らばるのは、この AOC の規模に照らして極端な分散である。**

🔍 **THÉSEUS における状態は「完全な不在」である。canonical は `jamet` という文字列を 1 度も持たず、matcher の producer id にも無い。canonical が持つ Côte-Rôtie は Clusel-Roch 3 件と E. Guigal 2 件の計 5 件のみである。**

⚠️ 🔴 **面積（ha）は本 run のどの層からも取れていない。造り手は書かず、登記は面積を持たず、Inter Rhône は AOC 単位でしか出さない。**近隣の値で代用していない。** → §Open Questions 1

---

## History

⚠️ 🔴 **本節は薄い。造り手が公開している沿革が 2 段落しかなく、第三者の歴史記述を採用していないためである（Wikipedia は使用していない）。年表の骨格は 🏛 登記の設立日で補っている。**

- ✅ **1976 年 —— Jean-Paul Jamet が父 Joseph とともに醸造を始めた。**✅ **`Jean-Paul Jamet began making wine alongside his father Joseph in 1976.`**✅ **`He left school to start working with his parents in the family business. Together, they developed the vine-growing and wine-making work, but Jean-Paul quickly took the initiative and made decisions.`**
- 🔴 ✅ **1976 年 —— `Côte-Brune` の初ヴィンテージ。**✅ **キュヴェ頁の `First vintage` は `1976`。すなわち Jean-Paul の最初の年と一致する。**
- 🏛 **1986-12-22 —— `GAEC JAMET` の設立（登記上）。**⚠️ **`date_debut_activite` は `2008-01-01` で、設立日と 22 年ずれる。INSEE 側の再登録日である可能性が高いが、断定しない。**
- ⚠️ **1990 年代前半 —— Corinne が加わる。**✅ **`Corinne joined the operation in the early 1990s and manages customer relations and tastings.`**⚠️ **年は「early 1990s」であって特定年ではない。**
- 🔴 🏛 **2013-03-01 —— `GROUPEMENT FONCIER AGRICOLE JEAN-PAUL JAMET`（791737968）設立。**
- 🔴 🏛 **2013-08-01 —— `JAMET JEAN PAUL ET LOIC`（794406892、飲料卸）設立。**
  🔴 **同一年に土地保有会社と卸会社が相次いで設立されている。**⚠️ **理由を述べる一次資料には到達していない。造り手サイトは 2013 年について 1 語も書いていない。** → §Open Questions 3
- ✅ **2015 年 —— Loïc が父の支えのもとで Condrieu の醸造を担当し始める。**✅ **`Since 2015, Loïc Jamet, supported by his father Jean-Paul, is vinified the Condrieu of Domaine Jamet.`**
- ✅ **2015 年 —— `Équivoque`（Côtes du Rhône）の初ヴィンテージ。**✅ **`Equivoque is made for the first time on 2015 vintage.`**
- ✅ **2015 年 —— `Les Plaisirs d'Harys`（Vin de France、マグナム）の初年。**✅ **`Cuvée elaborated on the 2015, 2016, 2017 and 2023 vintages`**
- 🔴 ✅ **2018 年 —— `La Landonne` の初ヴィンテージ。**✅ **`was bottled only for vintage 2018, 2019 and 2022`**
- 🏛 **2020-06-01 —— **別法人** `VIGNOBLE JEAN-LUC JAMET`（883903536）が同じ Route du Recru に設立される。**⚠️ **本ドメーヌとの関係を述べる一次資料には到達していない。両者を同一視しないこと。**
- 🔴 🏛 **2025-05-14 —— `GAEC JAMET` の HVE 認証日（公式 annuaire）。**

⚠️ 🔴 **`founded_year` に相当する年を造り手は 1 つも明示していない。**✅ **サイトが押す年は `1976`（＝ Jean-Paul の就業年）であり、ドメーヌの創業年ではない。**🏛 **登記上の最古は `1986-12-22` である。**🔴 **「1976 年創業」と書かないこと。** → §Staff Notes ⚠️ ③

---

## Location

### 🏛 AOC Côte Rôtie の cahier des charges —— **2 段チェック（`D-2026-08-08-03`）を実施した。1 本は別 AOC だった**

🔴 **BO-AGRI の候補 2 件を落として `file` → 本文の AOC 名 → md5 の順に検分した。結果:**

| ファイル | `file` の判定 | 🔴 **本文冒頭の AOC 名** | md5 | 採否 |
|---|---|---|---|---|
| 🔴 **`document_administratif-dceb7462-aee6-4db6-a6f7-a7d5cb91349e`** | **PDF 1.5・11 頁・479 752 B** | 🔴 **`contrôlée « Côte Rôtie », initialement reconnue par le décret du 18 octobre 1940`／`« CÔTE RÔTIE » homologué par arrêté du 4 juillet 2024, publié au JORF du 7 juillet 2024`／`Publié au BO du MASA le 18 juillet 2024`** | **`56a909f0fe983fe21326ddc8f4221690`** | 🔴 **採用** |
| 🔴 ❌ **`document_administratif-babefc65-b6a8-4533-a502-3cf8e7469cb6`** | **PDF 1.5・11 頁・672 562 B** | 🔴 **`« CONDRIEU » homologué par arrêté du 4 juillet 2024, publié au JORF du 7 juillet 2024`／`contrôlée « Condrieu », initialement reconnue par le décret du 27 avril 1940`** | **`7fce642b17f6446ce768c4fe6fd26f2a`** | 🔴 ❌ **別 AOC。Côte-Rôtie の規定としては不採用**⚠️ **ただし Jamet は Condrieu も造るので参考として保存** |

🔴 **注目すべき点 —— この 2 本は `file` の判定（PDF 1.5）も頁数（11）も**公布日も公開日も完全に同一**である（`arrêté du 4 juillet 2024` / `BO du MASA le 18 juillet 2024`）。バイト数だけが違う。`D-2026-08-08-03` が要求する「本文で AOC 名を読む」を省いていたら、本ドシエは Condrieu（白ワインの規定）を Côte-Rôtie として書いていた。**
⚠️ **なお PDF 本文のフッタは `1/12`〜`9/12` と刷るが、`file` は 11 頁と報告する。両者は一致しない。頁数を識別子として使わないこと。**

### 🏛 採用版（2024-07-04 homologué）の、このボトルに効く規定

| 項目 | 🏛 CDC の規定（原文） |
|---|---|
| **初回承認** | **`initialement reconnue par le décret du 18 octobre 1940`** |
| **色・タイプ** | **`contrôlée « Côte Rôtie » est réservée aux vins tranquilles rouges.`** |
| 🔴 **地理的呼称・補足表示** | 🔴 **`II. - Dénominations géographiques et mentions complémentaires — Pas de disposition particulière.`**（＝**法定の下位呼称は存在しない**） |
| 🔴 **コミューン（3 つ・全列挙）** | 🔴 **`Ampuis, Saint-Cyr-sur-le-Rhône et Tupin-et-Semons`**（ローヌ県、`code officiel géographique 2023`） |
| **区画界定** | **INAO 全国委員会 `12 février 1969`** |
| **近接地域** | **アルデシュ県 `Andance, Ardoix, Arras-sur-Rhône, Champagne, Charnas, Châteaubourg, Cornas, Félines, Glun, Guilherand-Granges, Lemps, Limony, Mauves, Ozon, Peyraud, Saint-Désirat, Saint-Etienne-de-Valoux, Saint-Jean-de-Muzols, Saint-Péray, Sarras, Sécheras, Serrières, Talencieux, Toulaud, Tournon-sur-Rhône, Vion` ほかドローム・イゼール・ロワール・ローヌ各県** |
| 🔴 **品種** | 🔴 **`cépage principal : syrah N ; cépage accessoire : viognier B.`** |
| 🔴 **品種比率** | 🔴 **`La proportion du cépage syrah N est supérieure ou égale à 80%`**／**`La présence du cépage accessoire est autorisée en mélange de plants dans les parcelles plantées en cépage syrah N, dans la limite [de] 20 % des pieds`** |
| **植栽密度** | **最低 `6000 pieds par hectare`／1 株あたり最大 `1,70 m²`／畝間 `≤ 2 mètres`** |
| **剪定** | **`un maximum de 10 yeux francs par pied`（gobelet ≤5 coursons／cordon de Royat 1〜2 本腕／Guyot simple）。摘芽は `au plus tard le 1er juillet`** |
| **仕立て** | 🔴 **`Les vignes sont conduites soit sur échalas, soit en « palissage plan relevé »`**（＝**杭仕立てが法令上の選択肢として明記されている**） |
| **最大負荷** | **`8000 kilogrammes par hectare`** |
| 🔴 **他の栽培規定** | 🔴 **`les murets, terrasses, banquettes... sont entretenus selon les usages`**／🔴 **`la maîtrise de la végétation spontanée est réalisée, du 1er septembre au 1er février, soit par un travail du sol, soit par des matériels assurant une localisation précise des produits de traitement`** |
| 🔴 **収穫** | 🔴 **`Les vins sont issus de raisins récoltés manuellement.`**／🔴 **`Les grappes de raisin sont transportées entières [au] lieu de vinification.`** |
| **最低果汁糖度** | **`171 grammes par litre de moût`** |
| **最低自然アルコール** | **`10,5 %`** |
| **収量** | **`40 hectolitres par hectare`／`rendement butoir 46 hectolitres par hectare`** |
| **MLF** | **`teneur en acide malique inférieure ou égale à 0,4 gramme par litre`（瓶詰め時）** |
| **残糖** | **`≤ 3 g/L`（自然アルコール ≤13,5%）／`≤ 4 g/L`（>13,5%）** |
| 🔴 **禁止** | 🔴 **`L'utilisation de morceaux de bois est interdite`（木片の使用禁止）**／**`Les pressoirs continus sont interdits`**／**補糖後の総アルコールは `13 %` を超えない** |
| 🔴 **表示（XII 章）** | 🔴 **義務は AOC 名の記載のみ。**任意で `nom [d'une] unité géographique plus petite` を刷れるが、条件は **`qu'il s'agisse d'un lieu-dit cadastré`** かつ **`que celui-ci figure sur la déclaration de récolte`**。**<br>🔴 **より大きい地理的単位として `« Cru des Côtes du Rhône »` または `« Vignobles de la Vallée du Rhône »` を刷れるが、文字寸法は AOC 名の 2/3 以下** |

### 🔴 これがラベルのキュヴェ行を法的に説明する

🔴 **`Côte-Brune` と `La Landonne` は、法令上「キュヴェ名」ではなく **lieu-dit cadastré**（XII 章 2°a）である。CDC は II 章で「dénominations géographiques は無し」と明言しているので、これらは**法定の下位呼称ではない**。**
🔴 **一方 `Fructus Voluptas` はラテン語の創作名であり、lieu-dit ではない。すなわち Jamet のラベルの同じ行が、**法的性質の異なる 2 種類の文字列**を運んでいる。** → §Canonical Conflict ③
🔴 **CDC の terroir 記述は `Côte brune` を地名として自ら書いている: 🏛 `Dans le vallon dit de « Côte brune » ou dans des secteurs où les parcelles présentent des sols équivalents caractérisés par une couleur sombre, la matrice argileuse plus importante permet davantage de stabilité. Le coteau est alors aménagé en étroites terrasses ou « chaillées »`。**
⚠️ **なお造り手は同じ地形語を `chayets` と綴り（✅ `terraces ... in what are commonly called "chayets"`）、CDC は `chaillées` および `cheys` と綴る。**綴りが 3 通りある。どれか 1 つに丸めない。**

### 🏢 Inter Rhône が公表する AOC の規模

| 項目 | 🏢 Inter Rhône（公式） |
|---|---|
| **栽培面積** | **`342 HA`** |
| **生産量** | **`9 411 HL`** |
| 🔴 **登録 lieu-dit 数** | 🔴 **`73 officially-registered lieux-dits`** |
| **標高** | **`between 180 and 325m above sea level`** |
| **傾斜** | **`gradients of over 60°`** |
| **土壌** | **`mica schist to the north, gneiss to the south and migmatite in the extreme south east`** |
| **承認年** | **`1940`** |

⚠️ **Inter Rhône の土壌 3 分類（mica schist / gneiss / migmatite）と、造り手の言い方（`schist ... and to a lesser extent granite`）は同じではない。**造り手は自分の区画について、Inter Rhône は AOC 全体について述べている。混ぜない。**

---

## Farming

### 🔴 🏛 HVE —— **公式 annuaire に載っている。ただし 2025 年である**

🏛 **出典 = `data.gouv.fr` の公式データセット `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`、リソース `annuaire-des-exploitations-hve-juin-2025.csv`（`2025-06-01` 時点、latin-1、実測 **25 329 行**＋ヘッダ 1 行、md5 `19eb9c2c48978f71f08eee0b1898e5ae`）。**

🔴 **該当行（原文のフィールド順）:**
🔴 🏛 **`GAEC JAMET ; 4600 ROUTE DU RECRU - LE VALLIN ; 69420 ; AUVERGNE-RHONE-ALPES ; RHONE ; AMPUIS ; ; ; Viticulture ; OUI ; 14/05/2025`**

🔴 **住所は 🏛 INSEE の siège（`LE VALLIN 4600 ROUTE DU RECRU 69420 AMPUIS`）および ✅ 造り手サイトの `4600 Route du Recru - Le Vallin, 69420 Ampuis` と完全一致する。同一の営農主体である。**
🔴 **`Site internet` 欄は**空**である。**⚠️ **同じ annuaire で Guigal は `www.guigal.com`、Domaine de Bonserine は `https://domainedebonserine.fr/`、Domaine Billon は `www.domainebillonchristophe.com` を申告している。すなわち「登録簿に site が無い」は「site が無い」を意味しない —— Jamet は現に `cote-rotie-jamet.com` を持つ。**登録簿の空欄を不在の証拠にしないこと。**

🔴 **陽性対照（経路が生きていること）: 同じ annuaire の Ampuis は 7 行（`GAEC JAMET`・`EARL JASMIN`・`EARL HERARD PAUL ET FILS`・`DOMAINE DE BONSERINE (SA)`・`DOMAINE GUIGAL ET FILS`・`EI BARGE JEAN-PIERRE`・`EARL DOMAINE BILLON CHRISTOPHE`）。アクセント付きの陽性対照として `CHÂTEAU` を含む行は 923 行あり、正しくデコードされている。**
🔴 **陰性対照: `VIGNOBLE JEAN-LUC JAMET` は annuaire に**無い**。「Ampuis の Jamet」で最初の行を採っても取り違えは起きないが、逆に「Jamet は Ampuis で HVE を持つ」から Jean-Luc 側に波及させてはならない。**
🔴 **同名の非ワイン行 3 件を分離した: `EI JEAN PAUL JAMET`（14410 VALDALLIERE、ノルマンディーの肉牛・穀物、2024-05-31）／`EARL GUILLAUME`・`GAEC GILMAIRE`（いずれも `55600 JAMETZ`＝ムーズ県のコミューン名 `Jametz`）。**🔴 **`Jean Paul Jamet` という**まったく同じ人名**の農業者がノルマンディーに実在する。名前一致だけで採らないこと。**

### 🔴 🏛 Agence Bio —— **登録が無い。陽性対照つきで確認した**

🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?siret=<SIRET>` を 4 つの SIRET で引いた:

| SIRET | 法人 | 結果 |
|---|---|---|
| **34040925900017** | **GAEC JAMET** | 🔴 **`nbTotal: 0`** |
| **79440689200016** | **JAMET JEAN PAUL ET LOIC** | 🔴 **`nbTotal: 0`** |
| **88390353600018** | **VIGNOBLE JEAN-LUC JAMET** | 🔴 **`nbTotal: 0`** |
| **79171205200012** | **CHRISTIAN JAMET** | 🔴 **`nbTotal: 0`** |

🔴 **陽性対照: 同 API を `?siret=47120450300018`（Château Rieussec）で引いて `nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC` を得た。経路は生きている。**
🏛 **企業登録側も一致する —— `GAEC JAMET` の `complements.est_bio` は `false`、`siege.liste_id_bio` は `null`。**
⚠️ 🔴 **`?nom=jamet` で引くと 11 件返り、その筆頭が `EARL CATHERINE ET PASCAL JAMET`（`numeroBio 23610`、`45195463000013`、`07370 ARRAS-SUR-RHONE`）である。**これはアルデシュ県の別の生産者であり、有機認証を持つ**。名前検索の 1 行目を採ると、Ampuis の Jamet に他人の有機認証を付けてしまう。** → §Staff Notes ⚠️ ④

### ✅ 造り手自身の栽培の言明 —— **1 文しかない**

✅ **`In order to benefit from all that nature can offer, Jean-Paul considers that he and his team practise sustainable viticulture.`**
✅ **`Respectful of the vines and the soil`／`a minimum of intervention`**
✅ **`A man totally committed to growing grapes sustainably.`**

🔴 **これが造り手が栽培について書いている全部である。**🔴 **有機・ビオディナミ・Demeter・Biodyvin のいずれについても、造り手は 1 語も主張していない。**

### 🏛 法令側の下限（Jamet だけの美点ではない部分）

🏛 **AOC Côte Rôtie の CDC は全生産者に次を課している:**
- 🏛 **`Les vins sont issus de raisins récoltés manuellement.`**（**手摘みは法令要件**）
- 🏛 **`Les grappes de raisin sont transportées entières [au] lieu de vinification.`**（**房のまま搬送も法令要件**）
- 🏛 **`les murets, terrasses, banquettes... sont entretenus selon les usages`**（石積み・テラスの維持義務）
- 🏛 **`la maîtrise de la végétation spontanée est réalisée, du 1er septembre au 1er février, soit par un travail du sol, soit par des matériels assurant une localisation précise des produits de traitement`**
- 🏛 **`L'utilisation de morceaux de bois est interdite`**

🔴 **すなわち「Jamet は手摘み」「房ごと運ぶ」は正しいが、**それは Côte-Rôtie の全生産者に共通の下限**である。差別化として語らないこと。** → §Staff Notes ⚠️ ⑤

---

## Winemaking

🔴 **本節は造り手のキュヴェ頁の記載のみ。第三者の記述は採用していない。**

| ワイン | ✅ 醸し | ✅ 熟成 |
|---|---|---|
| 🔴 **`Côte Rôtie`（ベース）** | 🔴 **`Whole bunches, maceration for about three weeks`** | 🔴 **`22 months in barrels of which 15% are new`** |
| 🔴 **`Côte Rôtie Côte-Brune`** | 🔴 **`100 % whole bunches, maceration for about three weeks`** | 🔴 **`24 months in barrels, [30%] new barrels`** |
| **`Côte Rôtie La Landonne`** | **`100% whole bunches, maceration for about three weeks`** | **`24 months in barrels`** |
| 🔴 **`Côte Rôtie Fructus Voluptas`** | 🔴 **`Harvest mostly destemmed`**（**除梗が主体 —— 他の Côte-Rôtie と逆**） | 🔴 **`16 months in oak barrels used for several earlier vintages`**（**新樽なし**） |
| **`Côtes du Rhône` 赤** | **`Grapes destemmed and macerated for a fortnight`** | **`12 months in oak barrels used for 4 to 5 earlier vintages`** |
| **`Côtes du Rhône` 白** | **`Alcoholic and malolactic fermentation partly in barrels and partly in tanks`** | **`50 % oak barrels and 50 % stainless steel tanks`** |
| **`Équivoque`（Côtes du Rhône）** | **`Partially destemmed with macerations of about 20 days`** | **`Twenty-two months in barrels`** |
| **`IGP Collines Rhodaniennes`** | **`Grapes destemmed and macerated for a fortnight`** | **`12 months in oak barrels used for 5 to 6 earlier vintages`** |
| **`Condrieu Vernillon`** | ⚠️ **記載なし** | **`10 months in jars`**（⚠️ **`jars` の語のまま。素材・容量は書かれていない**） |
| **`Vin de France Les Plaisirs d'Harys`** | **`Destemmed with macerations of about 15 days`** | **`Twelve months in old barrels`** |
| **`Vin de France Viognier`** | ⚠️ **記載なし** | **`Inox tank`** |

🔴 **読み取れる方針は 1 つ —— 「Côte-Rôtie は全房、それ以外は除梗」である。**🔴 **唯一の例外が `Fructus Voluptas` で、これだけが Côte-Rôtie でありながら `mostly destemmed` かつ新樽ゼロである。ラベル書式も 1 本だけ違う（§Identity）。**⚠️ **造り手はこの例外の理由を「`more immediate pleasure from the fruit while preserving its ageing potential`」としか説明していない。**

🔴 **新樽比率は造り手が明記する 3 つの値だけを使う（ベース `15%`、Côte-Brune `30%`、それ以外は「使い古し」）。**⚠️ **`La Landonne` の新樽比率は書かれていない。Côte-Brune の 30% を流用しない。**

⚠️ 🔴 **発酵温度・酵母・ピジャージュ／ルモンタージュ・SO2・瓶詰め日など、これ以上の醸造の細部は造り手が 1 つも公開していない。**🏛 **CDC が定めるのは上限・下限（MLF 後の malic ≤0,4 g/L、木片禁止、連続式圧搾機禁止、補糖後の総アルコール ≤13%）だけであり、これは Jamet の実務ではない。** → §Open Questions 5

---

## Style

🔴 **本節は造り手が自ら公開している言葉のみ。評点・評論媒体は一切採用していない。**

✅ **造り手のトップ頁は、**自分の言葉ではなく他人の言葉**を掲げている（造り手が選んで載せている引用として扱う。事実の根拠としては使わない）:**
✅ **`« Ici, les vins possèdent un "cachet" très personnel, reconnaissable, du chic. Et ça, c'est miraculeux. On reconnait les Côtes-Rôties de Jean-Paul par leurs robes profondes, les notes d'olives noires, légèrement fumées. Les bouches sont amples, denses dans certains millésimes, des notes camphrées ou mentholées peuvent apparaître lors d'années plus fraîches. »` — Eric Beaumard (Les Vins de Ma Vie, 2015)**
⚠️ **これは第三者の官能評であり、造り手が自分のサイトに掲げているという事実だけが `✅` である。内容そのものは造り手の主張ではない。卓上で「造り手が言っている」と紹介しない。**

✅ **造り手が自分の言葉で述べる位置づけ:**
- ✅ **ベース `Côte Rôtie`: `The variety of terroirs, exposure and the age of the vines are complementary elements that combine their strengths.`／熟成ポテンシャル `15 - 25 years`**
- ✅ **`Côte-Brune`: `express the character of this very typical locality`／熟成ポテンシャル `20-30 years`**
- ✅ **`La Landonne`: 熟成ポテンシャル `20 - 30 years`**
- ✅ **`Fructus Voluptas`: `more immediate pleasure from the fruit while preserving its ageing potential`／熟成ポテンシャル `12 - 18 years`**
- ✅ **`some parcels provide elegance, while others determine the structure: it is the assemblage that makes everything bigger`**

🔴 ⚠️ **2023 年のテイスティングノートは、造り手のどの層にも存在しない。ヴィンテージ別の頁そのものが存在しない。**
🔴 **近接ヴィンテージのノートで代用していない（そもそも存在しない）。**

---

## Important Cuvées

### ✅ 造り手のレンジ —— **11 本。うち Côte-Rôtie は 4 本**

✅ **`/en/wine` が掲げる順（原文）:**

| # | ✅ ラベル上のワイン名 | ✅ アペラシオン | 🔴 2023 が在りうるか | 🔴 ラベルのキュヴェ行 |
|---|---|---|---|---|
| 1 | **`Les Plaisirs d'Harys`** | **Vin de France** | ✅ **在る**（`2015, 2016, 2017 and 2023 vintages`。マグナムのみ） | **有（創作名）** |
| 2 | **`Collines Rhodaniennes`** | **IGP Syrah** | ⚠️ **不明** | **有** |
| 3 | **`Côtes du Rhône` 赤** | **Côtes du Rhône** | ⚠️ **不明** | **無** |
| 4 | **`Équivoque`** | **Côtes du Rhône** | ⚠️ **不明**（初年 2015） | **有（創作名）** |
| 5 | 🔴 **`Fructus Voluptas`** | 🔴 **Côte Rôtie** | ⚠️ **除外できない** | 🔴 **有（紫字・創作名）** |
| 6 | 🔴 **`Côte Rôtie`（付記なし）** | 🔴 **Côte Rôtie** | 🔴 **在る（基幹キュヴェ）** | 🔴 **無** |
| 7 | 🔴 **`Côte Brune`** | 🔴 **Côte Rôtie** | ⚠️ **除外できない**（初年 1976、年の限定記載なし） | 🔴 **有（赤字・lieu-dit）** |
| 8 | 🔴 **`La Landonne`** | 🔴 **Côte Rôtie** | 🔴 **在りえない**（`only for vintage 2018, 2019 and 2022`） | 🔴 **有（赤字・lieu-dit）** |
| 9 | **`Vernillon`** | **Condrieu** | ⚠️ **不明** | **有（lieu-dit の縮約）** |
| 10 | **`Côtes du Rhône` 白** | **Côtes du Rhône** | ⚠️ **不明** | **無** |
| 11 | **`Viognier`** | **Vin de France** | ✅ **在る**（`Produced on 2016 and 2023' vintages`） | **有（品種名）** |

⚠️ **`Vernillon` について造り手は `Vernon is a contraction of both lieux-dits`（区画は `Vernon and Côte Chatillon`）と書く。**ラベルが `Vernillon`、本文が `Vernon` で綴りが揺れている。**⚠️ **どちらが正しいかを述べる資料に到達していない。**

⚠️ 🔴 **造り手内部の矛盾を 1 つ記録する —— `Côte-Brune` 頁は自らを `the domaine's only plot selection wine` と呼ぶが、`La Landonne` も同じく単一 lieu-dit の区画選抜である（初年 2018）。**Côte-Brune 頁の文面が La Landonne 導入前のまま更新されていない蓋然性が高いが、断定しない。両論を保存する。**

### ✅ ベースの `Côte Rôtie` の区画 —— **20 区画・15 lieu-dit**

✅ **`20 parcels of which 15 are in different locations: Fongeant, Côte Blonde, Landonne, Côte Rozier, Plomb, Chavaroche, Moutonnes, Lésardes, Gerine, Truchet, Leyat, Bonnivières, Côte Bodin, Tartaras, Rochins`**

🔴 **注意 —— この列挙には `Landonne` が含まれる。すなわち **`La Landonne` の区画の一部はベースの Côte-Rôtie に入っている**。La Landonne が単独で瓶詰めされたのは 2018 / 2019 / 2022 の 3 年だけであり、それ以外の年は assemblage に戻っていると読むのが自然である。**⚠️ **ただし造り手はそう明言していない。断定しない。**
🔴 **`Côte Blonde` も列挙に含まれる。すなわち Jamet のベース Côte-Rôtie は **Côte Blonde と Côte Brune の両方**を含む assemblage である。「Jamet ＝ Côte Brune の造り手」という単純化は誤りである。** → §Staff Notes ⚠️ ⑥
⚠️ **`Tartaras` は Domaine Jamet の区画名であると同時に、🏛 別法人 `CHRISTIAN JAMET`（791712052）の登記住所でもある（`TARTARAS 69420 AMPUIS`）。混同しないこと。**

### 🔴 OBP 1 行 —— `obp-beverage-2026-08:96ed4242ee`

🔍 **【store 層 / `research/out/t-01/inventory.json`】`source_line_no` 1113:**
```
document: beverage_menu_bottles.doc / menu: WINE / section_path: ["FRANCE | RED", "RHÔNE"]
section_start_page: 18 / layout: producer_heading
producer_heading: "Jamet" / producer_or_brand: "Jamet"
product_name: ""            ← 空文字列
classification_text: "Côte-Rôtie"
vintage_text: "2023" / ignored_trailing_numeric: "660"
original_raw_line: "2023\t\tCôte-Rôtie\t\t\t\t\t\t\t\t660"
flags: []
```
🔍 **【store 層 / `mapping.json`】`resolved_to: "research_shell"` / `shell_id: "rs:pro:2aeb6d1d55d56f39"` / `canonical: {}`。**
🔍 **【store 層 / `shells.json`】3 段の shell（producer `rs:pro:cd35ce02a2191b02` / product `rs:pro:2aeb6d1d55d56f39` / release `rs:rel:939b43c91ea4e09e`）がいずれも `canonical: {}`。**

| # | 行 | 価格 | 🔍 canonical | 🔴 実際に何のワインか |
|---|---|---|---|---|
| **1** | **`2023  Côte-Rôtie`**（line 1113） | **$660** | 🔴 **不在（absent everywhere）。producer レコード 0 件・collision 0 件・matcher の producer id 無し** | 🔴 **AOC Côte Rôtie、2023 年、Domaine Jamet（GAEC JAMET、Ampuis）のワイン。**<br>🔴 **`La Landonne` は**排除できる** —— 造り手が `only for vintage 2018, 2019 and 2022` と明記しているため。**<br>⚠️ **`Côte Brune` と `Fructus Voluptas` は印字だけでは排除できない。3 本とも AOC Côte Rôtie・同一生産者である。**<br>🔴 **ベースの `Côte Rôtie` である蓋然性が最も高い（下記）が、断定しない** |

### 🔴 `_parts.label = null` の分類 —— **ワイン単位で `absent`。ただし枠組みが合っていない**

🔴 **ラベル実物 4 枚を実体取得して読んだうえでの判断である。根拠と、その限界を分けて書く。**

🔴 **`absent` を支える根拠（3 点、いずれも実測）:**

1. 🔴 **ベース `Côte Rôtie` のラベルにキュヴェ行が無い。**🔴 **`DOMAINE Jamet` → `Côte-Rôtie` → `Appellation Côte-Rôtie Protégée` → `Mise en bouteille à la propriété` → `Corinne, Jean-Paul & Loïc JAMET` → `« Le Vallin » - AMPUIS - France` の 6 要素で、アペラシオン行の直下は**空白**である。**
2. 🔍 **メニュー節内の対照。**🔍 **`FRANCE | RED > RHÔNE` 節 18 行のうち 6 行がキュヴェを `product_name` に現に持つ（`Le Boisrenard` / `Le Gréal` / `Chaillot` ×2 / `Reynard` ×2 / `Croix de Chabot`）。**転記経路はキュヴェを運べる**。**
3. 🔴 **同節内の**同型の陽性対照**がさらに強い —— Thierry Allemand の 4 行は `Chaillot` と `Reynard` という **lieu-dit 名**を現に刷っている。すなわちこのメニューは「ローヌ北部の lieu-dit キュヴェ」をまさに刷る書式を持っている。Jamet 行にそれが無いのは、書式の限界ではない。**

🔴 **`absent` の限界（消せない残差）:**

🔴 **`absent` の定義は「造り手のラベル・テンプレートにキュヴェ行が**設計上存在しない**」である。Jamet にはそれが**存在する** —— `Côte-Brune`・`La Landonne`・`Fructus Voluptas` の 3 枚が同じ位置に現に刷っている。**
🔴 **したがって本件で成立するのは「**このワイン（ベースの Côte-Rôtie）には**キュヴェ名が無い」というワイン単位の `absent` であって、生産者単位の `absent` ではない。**
🔴 **`unprinted`（キュヴェが在るのに刷られなかった）を完全には排除できていない。排除できたのは `La Landonne` だけであり、それは**ラベルではなく造り手のヴィンテージ限定記載**によって排除された。**
🔴 **`section_carried` ではない（識別情報は `source_section` ではなく `producer_heading` にある）。`unknown` でもない（ラベル 4 枚を実際に読んだ）。**
⚠️ **価格 `$660` はベースを示唆する（Côte-Brune / Fructus Voluptas はいずれもより希少）が、価格は証拠として弱い。断定に使っていない。**

→ 🔴 **結論: **`absent`（ワイン単位）**。ただし枠組みが生産者スコープであるため、この判定は「ボトルがベースの Côte-Rôtie である」ことを前提として初めて閉じる。前提は物理ラベルで 1 秒で検証できる。** → §Open Questions 2・§Canonical Conflict ③

### 🔴 2023 の造り手データ —— **存在しない。近接ヴィンテージで代用していない**

| 経路 | 結果 |
|---|---|
| ✅ **造り手サイト全体（sitemap 実測 41 URL）** | 🔴 **ヴィンテージ頁 0・テクニカルシート PDF 0。年号が出るのは「初年」「限定年」の記載のみ** |
| ✅ **ベース `Côte Rôtie` 頁** | 🔴 **2023 について 1 語も無い（そもそも年別記載が無い）** |
| 📄 **Internet Archive（`cote-rotie-jamet.com*` の CDX 実測 131 行、最古 2016-09-04）** | 🔴 **キャプチャは薄く、ヴィンテージ頁は 1 本も無い。旧版に per-vintage が在った形跡が無い** |
| 🏢 **Inter Rhône の 2023 ヴィンテージ公式頁** | 🔴 **AOC 単位。Domaine Jamet への言及は無い** |
| 🔴 **TTB COLA** | 🔴 **challenge により停止（§Sources）。*not retrieved* であって *not registered* ではない** |

🔴 **したがって 2023 について言えるのは、**AOC 単位の公式所見**だけである:**
🏢 **`Marcel GUIGAL, Co-President of AOC Côte-Rôtie: "The weather conditions demanded a lot of work in the vineyards. This is why the result is all the more exceptional for AOC Côte-Rôtie. This year, we were very lucky, and we are fully satisfied, in terms of quality as well as in terms of quantity."`**
🏢 **`Spring [2023] [was] particularly rainy [with] stormy episodes, especially in the northern part, sometimes accompanied by very localized hailstorms`／`a large diurnal range, allowing the vines to rest thanks to cool nights`**
⚠️ **これは AOC の共同代表（Guigal）の言明であって、Jamet の 2023 についての言明ではない。**Jamet に帰属させて語らないこと。** → §Staff Notes ⚠️ ②

---

## Staff Notes

### 🔴 芯 3 点（これだけ言えば、嘘をつかずに卓上で話せる）

🔴 **① 「Ampuis の丘の上、Le Vallin にある家族のドメーヌ。Jean-Paul が 1976 年に父 Joseph と始め、いま妻 Corinne と息子 Loïc が一緒にやっている」で固定する。**
✅ **`The Domaine Jamet lies on a plateau, known as "Le Vallin"`／`Jean-Paul Jamet began making wine alongside his father Joseph in 1976.`**
🏛 **登記も一致する: `GAEC JAMET`（SIREN 340409259、`LE VALLIN 4600 ROUTE DU RECRU 69420 AMPUIS`）の Gérant は Jean-Paul・Corinne・Loïc・Fanny の 4 名。**
🔴 **「1976 年創業」とは言わない（それは Jean-Paul の就業年である）。**

🔴 **② このワインの本質は「区画の多さと assemblage」である。ここが Jamet の唯一無二の点である。**
✅ **`Produced from twenty parcels [of] which 15 are in different locations: Fongeant, Côte Blonde, Landonne, Côte Rozier, Plomb, Chavaroche, Moutonnes, Lésardes, Gerine, Truchet, Leyat, Bonnivières, Côte Bodin, Tartaras, Rochins`**
🏢 **AOC 全体で `342 HA` / `73 lieux-dits` しかない中で、1 軒が 15 の lieu-dit に散らばっている。**
✅ **`some parcels provide elegance, while others determine the structure: it is the assemblage that makes everything bigger`**

🔴 **③ 造りで言えるのは「全房・約 3 週間の醸し・22 か月樽熟・新樽は 15%」である。数字はこの 4 つだけ。**
✅ **`Whole bunches, maceration for about three weeks`／`22 months in barrels of which 15% are new`／`100% Syrah`／土壌は `Mainly various types of schist`**
🏛 **ただし**手摘みと房ごとの搬送は AOC の法令要件**であり、Jamet だけの美点ではない（`récoltés manuellement`／`transportées entières`）。**
✅ **熟成ポテンシャルは造り手自身が `15 - 25 years` と書いている。**

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ 🔴 **① 2023 について「HVE のワイン」と言わない。同時に「認証を持っていない」とも言わない。**
🏛 **`GAEC JAMET` の HVE 認証日は公式 annuaire で `14/05/2025`。2023 年の収穫はそれより前である。**
🏛 **有機（Agence Bio）は 4 つの関連 SIRET すべてで登録が無い（`nbTotal: 0`、陽性対照済み）。だが造り手は `sustainable viticulture` と自称している。**
**認証の話をするなら現在形だけを言い、必ずヴィンテージから切り離す。**

⚠️ 🔴 **② 2023 の度数・収量・収穫日・セパージュ比率・テイスティングノートを言わない。数字が 1 つも公表されていない。**
🔴 **造り手サイトにヴィンテージ頁は 1 本も存在しない（sitemap 41 URL 実測）。Internet Archive にも無い。**
⚠️ **ラベル画像に `13% vol.` の印字があるが、これはサイト上の**汎用ボトル画像**でヴィンテージ表示が無い。2023 の度数として言わない。**
⚠️ **Inter Rhône の 2023 評（Marcel Guigal の言葉）は **AOC 全体**についてのものである。「Jamet の 2023 は…」と言い換えない。**

⚠️ 🔴 **③ 「1976 年創業」「4 代目」などと言わない。**
✅ **サイトが書くのは `Jean-Paul Jamet began making wine alongside his father Joseph in 1976` だけである。創業年も世代数も、造り手は 1 つも述べていない。**
🏛 **登記上の最古は `GAEC JAMET` の `1986-12-22` である。**

⚠️ 🔴 **④ 「Jamet」だけで生産者が決まると思わない。Ampuis に 2 軒、北ローヌにもう 1 軒ある。**
🔴 🏛 **`VIGNOBLE JEAN-LUC JAMET`（SIREN 883903536、`ROUTE DU RECRU 69420 AMPUIS`、2020 年設立、Gérant = Jean-Luc / Benoît Jamet）は、**同じ通りにある別の Côte-Rôtie 生産者**である。**
🔴 🏛 **`CHRISTIAN JAMET`（791712052、`TARTARAS 69420 AMPUIS`）も Ampuis のブドウ栽培者である。**
🔴 🏛 **`EARL CATHERINE ET PASCAL JAMET`（451954630、`07370 ARRAS-SUR-RHONE`）はアルデシュ県の別の生産者で、**有機認証を持つ**（`numeroBio 23610`）。「Jamet はオーガニック」と言うと、この人たちの認証を借りることになる。**
🔴 **卓上では必ず `Domaine Jamet`（Jean-Paul & Corinne & Loïc、Le Vallin）とフルネームで言う。**

⚠️ 🔴 **⑤ 「手摘みだから丁寧」「房ごと運ぶのがこだわり」と言わない。**
🏛 **AOC Côte Rôtie の cahier des charges が `Les vins sont issus de raisins récoltés manuellement.` と `Les grappes de raisin sont transportées entières` を全生産者に課している。**
🔴 **Jamet 固有なのは「**全房で発酵させる**」（`Whole bunches, maceration`）ほうであって、手摘みではない。**

⚠️ 🔴 **⑥ 「Jamet ＝ Côte Brune の造り手」と単純化しない。**
✅ **ベースの Côte-Rôtie の区画列挙には `Côte Blonde` も `Landonne` も含まれている。Jamet の基幹キュヴェは Brune と Blonde の両方を含む assemblage である。**
🔴 **`Côte-Brune` は別のボトル（1976 年初年）であり、ラベルにその名が刷られる。**

⚠️ 🔴 **⑦ 「これはベースの Côte-Rôtie です」と断定しない。**
🔴 **メニューが刷るのは `Jamet / Côte-Rôtie / 2023` の 3 要素だけで、Jamet は 2023 年に在りうる Côte-Rôtie を最大 3 本持つ（ベース／`Côte Brune`／`Fructus Voluptas`）。**
🔴 **排除できるのは `La Landonne` だけである（✅ 造り手が `only for vintage 2018, 2019 and 2022` と明記）。**
🔴 **ラベルのアペラシオン行の直下を見れば 1 秒で決まる —— 空白ならベース、赤字なら `Côte-Brune`、紫字なら `Fructus Voluptas`。**

⚠️ 🔴 **⑧ `Côte-Brune` や `La Landonne` を「特級」「上位アペラシオン」と説明しない。**
🏛 **CDC の II 章は `Dénominations géographiques et mentions complémentaires — Pas de disposition particulière.` と明言する。**Côte-Rôtie に法定の下位呼称は存在しない**。**
🏛 **これらはラベル表示規定（XII 章 2°a）が許す **`lieu-dit cadastré`** にすぎない。条件は「地籍上の lieu-dit であること」と「収穫申告に記載されていること」の 2 つだけである。**
🔴 **一方 `Fructus Voluptas` は lieu-dit ですらなく創作名である。同じ行に刷られていても法的性質が違う。**

⚠️ **⑨ ドメーヌの畑の面積を言わない。**🔴 **造り手も登記も機関発行者も、Jamet の ha を 1 つも公表していない。**🏢 **`342 HA` は **AOC 全体**の面積であって Jamet の面積ではない。**

⚠️ **⑩ `Fructus Voluptas` を他の Côte-Rôtie と同じ造りとして説明しない。**✅ **これだけが `Harvest mostly destemmed`（除梗主体）で、樽も `used for several earlier vintages`（新樽ゼロ）である。**🔴 **ラベルの書式も 1 本だけ違う（銀キャップ・白ラベル・`Mise en bouteille à Ampuis`・`J. PAUL & LOÏC`）。**

⚠️ 🔴 **⑪ 「THÉSEUS の DB に載っています」と言わない。**
🔍 **canonical 928 件に `jamet` という文字列は**1 度も現れない**（生産者としても、第三者評言の散文の中でも）。matcher の 112 producer id にも無い。DB が持つ Côte-Rôtie は Clusel-Roch と E. Guigal の 5 件だけである。**

⚠️ **⑫ `jamet.fr` を「公式サイト」として案内しない。**🔴 **そのドメインは `communication-jamet.fr`（コミュニケーション会社）へリダイレクトする。**✅ **公式は `www.cote-rotie-jamet.com` の 1 つだけである。**⚠️ **`domainejamet.fr` はメールアドレスには現れるが web サイトは無い。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

| 走査 | 結果 |
|---|---|
| 🔴 **`producer` に `Jamet` を含むレコード** | 🔴 **0 件** |
| 🔴 **全レコードの全フィールドを JSON 文字列化して `jamet`（大小無視）に当てる** | 🔴 **0 件。**hit も collision も無い** |
| 🔍 **`Côte-Rôtie` / `rotie` を含むレコード** | 🔍 **10 件。うち Côte-Rôtie の生産者は 5 件（`Domaine Clusel-Roch` 3 ＝ `Côte-Rôtie — Verenay` 系、`E. Guigal (Maison Guigal)` 2 ＝ `La Mouline` / `La Turque` 2020）。残り 5 件は Champagne / California の別レコードでの部分一致** |
| 🔍 **`mapping.json` の非空 `canonical` を持つ 434 行が参照する `producer:` id** | 🔍 **112 種。Jamet は含まれない。ローヌでは `producer:domaine-jean-louis-chave` と `producer:pierre-gonon` のみ** |
| 🔍 **`shells.json`（1047 shell）で Jamet を持つ shell** | 🔍 **3 件（producer / product / release）。3 件とも `canonical: {}`** |
| 🔍 **`inventory.json`（768 行）** | 🔍 **1 行（`source_line_no` 1113）** |

---

### 🔴 ① **absent everywhere —— collision すら 1 件も無い**

🔴 **Batch 21 の Rieussec は「canonical が名前としては 2 度書いているが生産者としては 0 件」という形だった。本件はそれより一段清潔である。**

| 層 | Jamet の有無 |
|---|---|
| **canonical（`db_wine_canonical.json`、928 件）** | 🔴 **無し（producer レコード 0・文字列一致 0）** |
| **matcher（`mapping.json` の `canonical.producer`、112 種）** | 🔴 **無し** |
| **store shell（`shells.json`、1047 shell）** | 🔍 **3 shell 有り。ただし `canonical: {}`** |
| **inventory 転記（`inventory.json`、768 行）** | 🔍 **1 行有り（line 1113）** |

🔴 **intake の evidence 文字列（`canonical 384 生産者に一致・別名・近似いずれも無し: 'Jamet'`）は、**この点では完全に正しい**。**⚠️ **ただし分母が誤っている —— 実測 383（`CDX-69`）。**
🔴 **`D-2026-08-05-14`（Abreu 先例）に従い、これは conflict ではなく **gap** として記録する。番号は開かない。**

🔴 **gap の性質を 1 つ付け加える —— canonical の Côte-Rôtie 表現は現在 **2 生産者（Clusel-Roch と E. Guigal）** だけである。🏢 Inter Rhône によれば AOC は `342 HA` / `73 lieux-dits` の規模を持つ。canonical はその一部しか持っていない。**

---

### 🔴 ② **`_collision_risk: LOW` は実測で誤りである**

🔴 **intake は本行に `_collision_risk: LOW` を付与している。実測はこれを支持しない。**

🔴 **形の記述:**
> **`_collision_risk` の算定が、**canonical 内部の衝突可能性**だけを見て、**現実世界の同名生産者**を見ていない。canonical に `Jamet` が 0 件なので「衝突しない ＝ LOW」となるが、現実には同一コミューン（Ampuis 69420）・同一通り（Route du Recru）に別の Côte-Rôtie 生産者 `VIGNOBLE JEAN-LUC JAMET` が存在する。canonical が空であることは、名前が一意であることを意味しない。むしろ **canonical が空なほど、外部の同名を人手で分離する必要が高い**。**

🔴 **本件の具体:** 🏛 **`Jamet` の企業登録は `total_results: 4 486`。`01.21Z` で 21 件。Ampuis に 2 件（Christian / Jean-Luc）、アルデシュ県に有機認証を持つもう 1 軒（Catherine et Pascal）。そして本命の `GAEC JAMET` は `01.21Z` に**含まれない**（§③(a)）。**
⚠️ **`unnumbered — CTO's call`。本ドシエは `_collision_risk` を書き換えていない。**

---

### 🔴 ③ **`_parts.label` の 4 分類が「生産者スコープ」であること —— 未採番の形**

🔴 **形の記述:**
> **`absent` の判定基準は「造り手のラベル・テンプレートにキュヴェ行が設計上存在しない」という**生産者単位**の性質である。ところが実際には、同一生産者が「キュヴェ名を持たない基幹ワイン」と「キュヴェ名を持つ区画選抜」を同じテンプレートで併売する場合がある。この場合、テンプレートを検分しても `absent` か `unprinted` かは決まらない —— 決まるのは**ボトル単位**でしか無い。4 分類は「なぜ label が null なのか」を生産者の書式から説明する枠組みだが、答えが書式ではなくボトルに依存するケースがある。**

🔴 **本件の具体:** 🔴 **Jamet のラベルはアペラシオン行の直下にキュヴェ行を持つ（`Côte-Brune` 赤字／`La Landonne` 赤字／`Fructus Voluptas` 紫字）。ベースの `Côte-Rôtie` だけがその行を空にしている。したがって「テンプレートにキュヴェ行が無い」は偽であり、`absent` の定義を満たさない。にもかかわらず、ボトルがベースであれば label が null なのは正しい。**
🔴 **Batch 21 が提案した第 5 型 `overloaded`（Zind-Humbrecht：法定表示が label 欄に融合）や、Rieussec の `producer_carried`（producer 欄の過積載）とは別の軸である。あちらは**欄の意味**の問題、こちらは**分類のスコープ**の問題である。仮称 `bottling_scoped`。**

🔴 **さらに副次的な形が 1 つ —— **同じキュヴェ行が法的性質の異なる 2 種を運んでいる**:**
> 🏛 **CDC の XII 章 2°a は `lieu-dit cadastré` の表示のみを許す。`Côte-Brune` と `La Landonne` はこれに当たる（法令が許した地理的表示）。ところが `Fructus Voluptas` は lieu-dit ではなく創作名であり、XII 章の許可条項の対象外である（＝一般食品表示法の側で規律される別種の文字列）。ラベル上の**同じ位置・同じ役割に見える行**が、法的には 2 種類ある。`label` フィールドはこの区別を持たない。**

⚠️ **`unnumbered — CTO's call`。本ドシエは修正を実行していない。**

---

### 🔴 ④ **`activite_principale` フィルタが生産者を取りこぼす —— 未採番の形**

🔴 **形の記述:**
> **フランスの生産者同定で慣用されている「NAF `01.21Z`（Culture de la vigne）で絞る」という手順が、**現に営むワイン生産者を取りこぼす**。NAF は申告制であり、混合農業や歴史的経緯で別コードのまま運用されている法人が実在する。しかも取りこぼしは静かに起きる —— フィルタは 0 件を返すのではなく、**同名の別の生産者を返す**ため、操作者は「見つかった」と誤認する。**

🔴 **本件の具体:** 🔴 **`?q=Jamet&activite_principale=01.21Z` は 21 件を返し、Ampuis の 2 件（`CHRISTIAN JAMET`・`VIGNOBLE JEAN-LUC JAMET`）を含むが、**本命の `GAEC JAMET`（340409259）は含まない**。同社の NAF は `01.24Z`（`naf25 01.24Y`）＝「仁果・核果の栽培」である。**
🔴 **もしフィルタ結果だけで判断していたら、本ドシエは `VIGNOBLE JEAN-LUC JAMET`（2020 年設立の別ドメーヌ）を対象として書いていた。**住所（`4600 Route du Recru - Le Vallin`）の完全一致で照合したから避けられた。**
🔴 **運用上の含意: **NAF フィルタは絞り込みに使ってよいが、否定の証拠には使えない**。同定は住所または SIRET の完全一致で行うこと。**
⚠️ **`unnumbered — CTO's call`。**

---

### 🔴 ⑤ 工学的所見（記録のみ。調査しない）

🔴 **(a) `CDX-78` の再現、および機序の訂正。**
🔍 **HVE 公式 annuaire（`annuaire-des-exploitations-hve-juin-2025.csv`、25 329 行、latin-1、CRLF/LF 混在、`file` の判定は `Non-ISO extended-ASCII text`）に対し `grep -ic "jamet"` は **exit 1・出力なし** を返した。**
🔴 **`CDX-78` は原因をエンコーディング（latin-1）と記述しているが、本 run の実測はそれより広い —— **`grep -c ""`（単に行数を数えるだけ）も exit 1 で無出力**であった。`LC_ALL=C` を付けても変わらない。すなわち locale でも文字集合でもなく、**grep がこのファイルをバイナリと判定して全出力を抑止している**。**
🔴 **`-a`（バイナリをテキストとして扱う）を付けると直る: `LC_ALL=C grep -aic "jamet"` → `4`、`... -aic "ampuis"` → `7`。Python の `csv` + `encoding='latin-1'` の結果（JAMET 4 行・AMPUIS 7 行）と完全に一致する。**
🔴 **運用上の含意の訂正: 「latin-1 だから grep が落ちる」ではなく「**非 UTF-8 の公的登録に対して `grep` は無音で全滅しうる**」。しかも**行数カウントという最も素朴な陽性対照すら同じく無音で落ちる**ため、対照が対照にならない。`-a` を付けるか、明示デコードのパーサで読むこと。**
⚠️ **CODEX 候補として記録する。調査はしていない。**

🔴 **(b) BO-AGRI の decoy が `file`・頁数・公布日・公開日のすべてで一致した。**
🔴 **`document_administratif-dceb7462-…`（Côte Rôtie）と `-babefc65-…`（Condrieu）は、どちらも `PDF 1.5`、どちらも 11 頁、どちらも `homologué par arrêté du 4 juillet 2024, publié au JORF du 7 juillet 2024`、どちらも `Publié au BO du MASA le 18 juillet 2024` である。差はバイト数（479 752 / 672 562）と md5 と、**本文の AOC 名**だけ。**
🔴 **Batch 21 の Sauternes/Barsac decoy（サイズ差 26 バイト）は「サイズが近い」ことが罠だったが、本件は「**メタデータが完全一致する**」形である。サイズ差での識別すら成り立たない。`D-2026-08-08-03` の要求（本文で AOC 名を読む）は、本件では**唯一の**識別手段だった。**
⚠️ **さらに副次的な癖 —— PDF 本文のフッタは `1/12`〜`9/12` と刷るのに `file` は 11 頁と報告する。頁数を識別子に使わないこと。**

🔴 **(c) 公的登録簿の「サイト欄が空」を不在の証拠にできない。**
🏛 **HVE annuaire の `Site internet` 欄について、`GAEC JAMET` は空、同じ Ampuis の `DOMAINE GUIGAL ET FILS` は `www.guigal.com`、`DOMAINE DE BONSERINE (SA)` は `https://domainedebonserine.fr/`、`EI BARGE JEAN-PIERRE` は `--` を申告している。**
🔴 **Jamet は現に `www.cote-rotie-jamet.com` を持つ。すなわち**空欄・`--`・URL の 3 状態が混在する申告欄**であり、空欄から「サイトが無い」を導けない。Batch 21 の Rieussec では Agence Bio の `siteWebs: []` が「サイトを持たない」という結論と整合したが、それは偶然の一致だった可能性がある。**
⚠️ **CODEX 候補として記録する。調査はしていない。**

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09`）

| ドメイン | 判定 | 根拠 |
|---|---|---|
| ✅ **`www.cote-rotie-jamet.com`** | ✅ **採用（造り手署名層）** | 🔴 **`/en/mentions` が `Domaine JAMET` ／ `4600 Route du Recru - Le Vallin, 69420 AMPUIS - France` ／ Directeurs de la publication `Corinne, Jean-Paul & Loïc Jamet` を名乗る。**<br>🔴 🏛 **企業登録の `GAEC JAMET`（SIREN 340409259）の siège `LE VALLIN 4600 ROUTE DU RECRU 69420 AMPUIS` と**番地まで完全一致**し、Gérant 3 名の氏名とも一致する。**<br>🔴 🏛 **HVE 公式 annuaire の `GAEC JAMET ; 4600 ROUTE DU RECRU - LE VALLIN ; 69420 ; ... ; AMPUIS` とも一致する。3 系統一致で真正性が閉じた。**<br>⚠️ **ただし頁上に SIREN / RCS / TVA の記載は**無い**。照合は住所と氏名で行った** |
| ❌ **`jamet.fr`** | ❌ **却下（別事業者）** | 🔴 **`https://www.communication-jamet.fr/` へ 301（HTTP 200・213 940 B）。コミュニケーション会社。ワインと無関係** |
| ⚠️ **`domainejamet.fr`** | ⚠️ **web サイトとしては不在** | 🔴 **HTTP 接続不能。**にもかかわらず ✅ `/en/mentions` は `domainejamet@wanadoo.fr`、✅ `/en/contact` は `contact@domainejamet.fr` を刷る。メールドメインと web サイトは別物** |
| ⚠️ **`jean-lucjamet.com` / `domaine-jamet.com` / `cote-rotie-jamet.fr`** | ⚠️ **本 run で到達できず** | ⚠️ **接続失敗。「存在しない」とは書かない** |
| 🔴 ❌ **小売・評論・アグリゲータ・観光局** | 🔴 **事実源として全面却下** | 🔴 **`worldwebwines.ch` / `thewinecellarinsider.com` / `auvergnerhonealpes-tourisme.com` / `lapassionduvin.com` / `email-gourmand.com` / `chapoutier.com`。**<br>🔴 **これらの記述は本ドシエに 1 語も入っていない。**<br>🔴 **Wikipedia は使用していない（検索結果に現れたが開いていない）** |

### ✅ 造り手が現に公開しているもの（すべて 2026-08-08 取得）

- ✅ `https://www.cote-rotie-jamet.com/robots.txt` → 🔴 **`Sitemap: http://www.cote-rotie-jamet.com/sitemap.php`／`User-Agent: *`／`Disallow:` は `/de/ /es/ /it/ /cn/ /jp/ /dk/ /co/`・`/mobile/`・`/404/`・画像ディレクトリ・`*.swf`。**🔴 **`/en/` と `/fr/` は明示的に許可されている（Disallow に無い）。本 run の取得はすべて許可パスに限定した**
- ✅ `https://www.cote-rotie-jamet.com/sitemap.php` → 🔴 **全 41 URL（fr/en 2 言語）。ワイン 11 本 × 2 言語＋ philosophie 4 節 × 2＋ domaine / contact / mentions / vin 一覧。**🔴 **ヴィンテージ頁は 1 本も無い**
- ✅ `/en/domaine`（Le Vallin・chayets・schist と granite・`fortieth year`）
- ✅ `/en/philosophie`（`Strong convictions since 1976...`・Joseph・1976）
- ✅ `/en/philosophie/un-passionne`（🔴 **`sustainable viticulture`・`a minimum of intervention`**）
- ✅ `/en/philosophie/un-equilibre`（🔴 **assemblage のみ。栽培の記述は 0**）
- ✅ `/en/philosophie/de-pere-en-fils`（Corinne は `early 1990s`・Loïc の南アフリカ研修・Fanny / Dorian）
- ✅ `/en/wine`（🔴 **11 本の全レンジ**）
- ✅ `/en/vin/2/cote-rotie`（🔴 **20 区画 / 15 lieu-dit の全列挙・`22 months` / 新樽 `15%`・`15 - 25 years`**）
- ✅ `/en/vin/6/cote-rotie-cote-brune`（🔴 **初年 `1976`・`24 months` / 新樽 `30%`・`20-30 years`・`the domaine's only plot selection wine`**）
- ✅ `/en/vin/12/cote-rotie-la-landonne`（🔴 **`was bottled only for vintage 2018, 2019 and 2022`**）
- ✅ `/en/vin/1/cote-rotie-fructus-voluptas`（🔴 **`Harvest mostly destemmed`・`16 months in oak barrels used for several earlier vintages`**）
- ✅ `/en/vin/3/cotes-du-rhone`・`/4/cotes-du-rhone`・`/5/igp-syrah`・`/7/condrieu-vernillon`・`/9/vin-de-france`・`/10/cotes-du-rhone-equivoque`・`/11/vin-de-france-viognier`
- ✅ `/en/contact`（`4600 Route du Recru - Le Vallin, 69420 Ampuis`・`+33 4 74 56 12 57`・`Open on appointment only from Monday to Friday.`）
- ✅ `/en/mentions`（発行者同定。⚠️ **SIREN / RCS / TVA の記載なし**）
- ✅ 🔴 **ラベル画像（実体取得・`file` で `PNG image data` を検証済み。sitemap の `<image:loc>` から）:**
  - 🔴 `/image/vin/2/bouteille-fiche-cote-rotie.png`（177×650、42 783 B）→ **`DOMAINE / Jamet / Côte-Rôtie / Appellation Côte-Rôtie Protégée / Mise en bouteille à la propriété / Corinne, Jean-Paul & Loïc JAMET / « Le Vallin » - AMPUIS - France`。**キュヴェ行なし**
  - 🔴 `/image/vin/6/bouteille-fiche-cote-rotie-cote-brune.png`（180×622、38 368 B）→ **上と同一書式＋赤字 `Côte-Brune`**
  - 🔴 `/image/vin/12/bouteille-fiche-cote-rotie-la-landonne.png`（180×574、38 222 B）→ **赤字 `La Landonne`**
  - 🔴 `/image/vin/1/bouteille-fiche-cote-rotie-fructus-voluptas.png`（180×573、41 599 B）→ **白／銀ラベル・`J. PAUL & LOÏC Jamet`・紫字 `Fructus Voluptas`・`Mise en bouteille à Ampuis`**
  - **（残り 7 本のラベルも同時に取得しキャッシュ済み）**

### 📄 Internet Archive（同一ドメイン。`✅` とは混ぜない）

- 📄 `web.archive.org/cdx/search/cdx?url=cote-rotie-jamet.com*` → 🔴 **実測 131 行。最古キャプチャは `20160904222903 http://www.cote-rotie-jamet.com:80/`。**
- 🔴 **CDX にヴィンテージ別 URL は 1 本も無い。捕捉されている実質ページは `/fr/`・`/en/`・`/fr/philosophie`・`/fr/vin`・`/en/philosophie/*` 4 節・`/en/vin/5`・`/en/vin/12` 程度で、残りはフォント・favicon・`.well-known/*`・`ads.txt` 等のプローブである。**
→ 🔴 **すなわち「造り手がヴィンテージ情報の公開をやめた」のではない。**一度も公開していなかった**。Rieussec 型（旧サイトに per-vintage が在って消えた）とは別の形である。**

### 🏛 公的登録・法令一次資料（すべて 2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Jamet&per_page=25`** | 🔴 **`total_results: 4 486`。姓として全国に広く分布** |
| 🏛 **同 `?q=Jamet&activite_principale=01.21Z&per_page=25`** | 🔴 **21 件。**`GAEC JAMET` は含まれない**（NAF `01.24Z` のため）。Ampuis の 2 件と Arras-sur-Rhône の 1 件を分離** |
| 🏛 **同 `?q=Jamet Ampuis&per_page=25`** | 🔴 **13 件。`GAEC JAMET`・`JAMET JEAN PAUL ET LOIC`・`GFA JEAN-PAUL JAMET`・`JEAN-LUC JAMET`・`VIGNOBLE JEAN-LUC JAMET`・`CHRISTIAN JAMET` ほか** |
| 🔴 🏛 **同 `?q=340409259`** | 🔴 **`GAEC JAMET` の全項目。SIREN / SIRET `34040925900017` / `nature_juridique 6533` / NAF `01.24Z` / TVA `FR52340409259` / `date_creation 1986-12-22` / `date_debut_activite 2008-01-01` / 座標 `45.5158, 4.7930` / `est_bio: false` / Gérant 4 名＋ CAC `SORHOGECO`** |
| 🏛 **同 `?q=794406892` / `?q=791737968` / `?q=883903536` / `?q=390144509` / `?q=791712052`** | 🔴 **同居 3 法人と Ampuis の別 Jamet 2 者の全項目** |
| 🏛 **同 `?q=Ampuis&activite_principale=01.21Z`** | **Ampuis 周辺の 01.21Z 102 件（`DOMAINE GUIGAL ET FILS - CHATEAU D'AMPUIS`・`DOMAINE ROSTAING`・`DOMAINE BURGAUD`・`DOMAINE DE BONSERINE` ほか）。`GAEC JAMET` は**ここにも現れない** |
| 🏛 **同 `?q=45195463000013`** | **`EARL CATHERINE ET PASCAL JAMET` / `07370 ARRAS-SUR-RHONE` / `01.21Z` / `est_bio: true`** |
| 🔴 🏛 **`opendata.agencebio.org/api/gouv/operateurs/?siret=34040925900017`** | 🔴 **`nbTotal: 0`**（他 3 SIRET も同じ） |
| 🏛 **同 `?siret=47120450300018`（陽性対照）** | **`nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC`。経路が生きていることの確認** |
| ⚠️ 🏛 **同 `?nom=jamet`** | ⚠️ **11 件。筆頭が `EARL CATHERINE ET PASCAL JAMET`（`numeroBio 23610`）。名前検索は同名を拾う（`CDX-43`）** |
| 🔴 🏛 **`static.data.gouv.fr/.../annuaire-des-exploitations-hve-juin-2025.csv`** | 🔴 **md5 `19eb9c2c48978f71f08eee0b1898e5ae`、3 240 226 B、25 329 行。`GAEC JAMET / 4600 ROUTE DU RECRU - LE VALLIN / 69420 / AMPUIS / Viticulture / OUI / 14/05/2025`。Ampuis 7 行（陽性対照）、アクセント付き `CHÂTEAU` 923 行（デコード対照）。⚠️ 同名の非ワイン 3 行を分離** |
| 🔴 🏛 **`info.agriculture.gouv.fr/boagri/document_administratif-dceb7462-aee6-4db6-a6f7-a7d5cb91349e/telechargement`** | 🔴 **AOC Côte Rôtie CDC。`PDF 1.5`・11 頁・479 752 B・md5 `56a909f0fe983fe21326ddc8f4221690`。**本文で AOC 名を確認済み** |
| 🔴 ❌ **同 `-babefc65-b6a8-4533-a502-3cf8e7469cb6`** | 🔴 **`PDF 1.5`・11 頁・672 562 B・md5 `7fce642b17f6446ce768c4fe6fd26f2a`。本文は AOC **CONDRIEU**。メタデータ完全一致の decoy。Côte-Rôtie の規定としては不採用** |

### 🏢 機関発行者（Inter Rhône）

- 🏢 `https://www.vins-rhone.com/en/cotes-du-rhone-cru-aoc-cote-rotie` → **`342 HA` / `9 411 HL` / `73 officially-registered lieux-dits` / `180–325m` / `over 60°` / `mica schist … gneiss … migmatite` / `1940`**
- 🏢 `https://www.vins-rhone.com/en/2023-vintage` → **Marcel GUIGAL（Co-President of AOC Côte-Rôtie）の 2023 についての言明、北部ローヌの春の降雨・雹・日較差**
- ⚠️ 🏢 `https://www.vins-rhone.com/sites/vignoble/files/documentation/2025-04/INTER-RHONE-CHIFFRES-CLES-2025-FR-BAT.pdf`（`PDF 1.6`・17 頁・3 481 607 B・md5 `18caba53d68b9f88850e171fbc92930b`）→ 🔴 **AOC 別の bio / HVE3 / conventionnel 比率テーブルを含むが、テキスト抽出で**列がずれ**、`CÔTE ROTIE` の行に対応する数値を安全に特定できなかった。**数値を 1 つも引用していない** → §Open Questions 6

### 🔴 TTB COLA —— **本 run で probe した。challenge に遭遇したので停止した**

🔴 **`D-2026-08-07-04` / `D-2026-08-08-02` / `D-2026-08-08-07` に従い、他の生産者・他の agent・他の batch から何も継承せず、本 session で自分で叩いた。**

| probe | エンドポイント | 結果 |
|---|---|---|
| 🔴 **陽性対照** | **`GET https://www.ttb.gov/`** | 🔴 **HTTP 200 / 118 519 B / `file` は `HTML document text, UTF-8`。本文は実体のある TTB のトップページ。**ネットワーク経路も TTB 本体も生きている** |
| **A** | **`GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 44 726 B / `file` は HTML。md5 `f0e7cfc9610bb06ee4cfeb3c62f5f849`。**🔴 **本文冒頭が `window["bobcmn"]` の F5/BIG-IP TSPD インタースティシャル（`TSPD` ×5、`captcha` ×2）。検索フォームには到達していない** |

🔒 🔴 **CAPTCHA に遭遇したため、この経路を**その時点で停止した**。解答も回避も試みていない。生産者名での検索も `publicFormDisplay`（ラベル画像への経路）も**一度も実行していない**。**
🔴 **したがって COLA については **not retrieved** と記録する。**not registered ではない。**
🔴 ⚠️ **本 session の観測 —— Batch 21 の Rieussec run と同様に、**基点の `publicSearchColasBasic.do` そのもの**が challenge を返した。バイト数 44 726 B は報告されている ~44–50 KB のレンジに収まる。**`D-2026-08-08-07` の「session-scoped」という再訂正と整合する観測であり、「basic search は開いている」という一般化は本 session でも成り立たない。**⚠️ **形として記録するのみ。調査していない。**

### 🔴 意図的に取得しなかった URL

| URL | 理由 |
|---|---|
| 🔴 **`worldwebwines.ch/en/brand/192-domaine-jamet`** | 🔴 **小売。`§2d` により事実源として使用しない。検索結果に現れたが開いていない** |
| 🔴 **`thewinecellarinsider.com/.../jamet-cote-rotie-rhone-valley-wine/`** | 🔴 **評論媒体。開いていない** |
| 🔴 **`auvergnerhonealpes-tourisme.com/en/fiches/domaine-jamet/`** | 🔴 **観光局。造り手署名層でも公的登録でもない。開いていない** |
| 🔴 **`lapassionduvin.com` / `email-gourmand.com` / `chapoutier.com`（2023 ヴィンテージ記事）** | 🔴 **メディアおよび**他社**の収穫報告。Jamet の 2023 の根拠にならない。開いていない** |
| 🔴 **`en.wikipedia.org/wiki/Côte-Rôtie_AOC`** | 🔴 **Wikipedia はプロジェクト全体で禁止。検索結果に現れたが開いていない** |
| ⚠️ **`www.cote-rotie-jamet.com/de/ /es/ /it/ /cn/ /jp/ /dk/ /co/`** | 🔴 **造り手自身の `robots.txt` が明示的に `Disallow` している。**取得していない**。内容が `/en/` と同一かどうかは未確認** |

⚠️ **`CDX-45`（ToS が robots.txt より厳しい）に該当する事例は、本 run では**発生しなかった**。造り手サイトに ToS 頁が存在せず、`robots.txt` が唯一の機械的取得規範であった。BO-AGRI・data.gouv.fr・Agence Bio・recherche-entreprises はいずれも公的オープンデータであり、再利用制限に遭遇していない。**

**キャッシュ先**: `research/producers/_sources/jamet/`（gitignored）
（`insee_*.json` ／ `agencebio_*.json` ／ `hve/hve.csv` ／ `inao/cdc_*.pdf` ＋ `cdc_cote_rotie.txt` ／ `interrhone/chiffres_cles_2025.pdf` ＋ `.txt` ／ `site_*.html` ／ `site_sitemap.xml` ／ `labels/*.png` ＋ `labels/big/*.png` ／ `cola/probeA.html` `cola/ttb_home.html` ／ `cdx/cdx_jamet.txt`）

---

## Confidence

reached_70: YES
estimated_completeness: 78%
confidence: Medium

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **営農法人を SIREN `340409259` / SIRET `34040925900017` で確定し、同居する 3 法人（営農 GAEC・土地保有 GFA・飲料卸）を登記で分離した。**🔴 **`CDX-43` を 4 486 件 → Ampuis 13 件 → 住所完全一致 1 件まで絞り、**`01.21Z` フィルタが本命を取りこぼす**ことを実測で示した。**🔴 **造り手ドメインの真正性を住所と役員氏名の 3 系統一致で閉じた。**⚠️ **持分・議決権はフランスの登記が公表しないため unconfirmed** |
| ⚠️ **Overview** | ⚠️ **Medium** | ✅ **場所・地質・家族構成・assemblage 思想は造り手の現行文で取れた。**🔴 **しかし**面積（ha）がどの層からも取れていない**。造り手が数字をほとんど出さない** |
| ⚠️ **History** | ⚠️ **Low-Medium** | ✅ **1976 年（Jean-Paul の就業）・Côte-Brune 初年 1976・Condrieu 2015・Équivoque 2015・La Landonne 2018 は造り手で取れた。**🏛 **登記で 1986 / 2013 / 2020 を補った。**🔴 **しかし創業年も世代数も造り手が述べておらず、2013 年に 2 法人が設立された理由も不明。Joseph 以前は完全な空白** |
| 🔴 **Location** | 🔴 **High** | 🔴 **AOC Côte Rôtie CDC を 2024-07-04 homologué 版で取得し、`file` → 本文 AOC 名 → md5 の 2 段チェックを実施して **Condrieu の decoy を摘出**した（メタデータ完全一致）。**🔴 **3 コミューン・品種比率・仕立て・収量・表示規定（lieu-dit の条件）を原文で押さえた。**🏢 **Inter Rhône の AOC 規模も取れた** |
| ⚠️ **Farming** | ⚠️ **Medium** | 🔴 **HVE を公式 annuaire 25 329 行で確認し（認証日 `14/05/2025`）、2023 に届かないことを確定した。**🔴 **Agence Bio 不在を 4 SIRET ＋陽性対照で証明した。**🔴 **同名別法人の有機認証（Arras-sur-Rhône）を分離した。**⚠️ **しかし造り手自身の栽培記述が `sustainable viticulture` の 1 文しかなく、耕起・被覆・処理内容は不明。Demeter / Biodyvin / Terra Vitis は照会していない** |
| ⚠️ **Winemaking** | ⚠️ **Medium** | ✅ **全 11 本の醸し・熟成・新樽比率が造り手の頁で取れ、「Côte-Rôtie は全房、それ以外は除梗」という方針まで読めた。**🔴 **`Fructus Voluptas` だけが例外であることも押さえた。**⚠️ **しかし発酵の細部（温度・酵母・抽出・SO2）は皆無で、2023 の数値は 1 つも無い** |
| ⚠️ **Style** | ⚠️ **Low** | ✅ **造り手自身の官能記述は熟成ポテンシャルの年数と `more immediate pleasure from the fruit` 程度しかない。**⚠️ **トップ頁の Beaumard 引用は第三者の言葉であり、事実として使えない。**🔴 **2023 のノートは存在しない。第三者は使えないので個別のノートを書いていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **11 本の全レンジを sitemap と `/en/wine` で確定し、Côte-Rôtie が 4 本あることを摘出した。**🔴 **ラベル画像 4 枚を実体取得して読み、キュヴェ行の有無と色を確認した。**🔴 **`La Landonne` を造り手のヴィンテージ限定記載で 2023 から排除した。**🔴 **`Côte-Brune` / `La Landonne` が法令上 `lieu-dit cadastré` であり `Fructus Voluptas` がそうでないことを CDC の XII 章で確定した。**⚠️ **残る 3 択（ベース / Côte-Brune / Fructus Voluptas）は印字だけでは閉じない** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 件全走査で「absent everywhere・collision 0」を確定し、matcher 112 producer id にも無いことを確認した。**🔴 **`_collision_risk: LOW` が実測で誤りであることを示した。**🔴 **`_parts.label` 4 分類のスコープ不整合を切り分けた。**🔴 **`CDX-78` の機序を「latin-1」から「grep のバイナリ判定」へ訂正した（`-a` で再現・解消）。**🔴 **工学的所見 3 件を記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say 12 項目。認証をヴィンテージに結ばせない、2023 の数値を言わせない、創業年を捏造させない、Ampuis のもう 1 軒の Jamet と混同させない、法令要件を美点として語らせない、`Côte-Brune` を格付けと誤解させない、の 6 経路を塞いだ** |
| **総合** | ⚠️ **Medium — staff-usable。reached_70: YES（~78%）。** | **卓上で嘘をつく経路は塞いである。言えるのは「Ampuis の Le Vallin にある家族のドメーヌ、1976 年に Jean-Paul が父 Joseph と始めた、20 区画 15 lieu-dit の assemblage、100% シラー、全房で 3 週間、22 か月樽・新樽 15%、片岩土壌」までで、ここはすべて造り手か法令か機関発行者で裏づけがある。**<br>**欠けているのは ① ドメーヌの面積、② 2023 の造り手データ全般、③ 発酵の細部、④ Joseph 以前の沿革と 2013 年の法人再編の理由、⑤ COLA。**<br>🔴 **①〜⑤ はすべて「言わない」で回避でき、目の前のボトルの同定はラベル 1 行で決着する。**<br>⚠️ **80% に届かない主因は、この造り手が**もともと情報をほとんど公開しない**ことにある。サイトは 41 URL しかなく、Internet Archive にも per-vintage が一度も存在しない。証明された不在であって、調査の手抜きではない。** |

---

## Open Questions

1. 🔴 **ドメーヌの栽培面積は何 ha か。**
   🔴 **造り手サイト（41 URL 全走査）にも、🏛 企業登録にも、🏛 HVE annuaire にも、🏢 Inter Rhône にも、Jamet の ha は 1 つも無い。**
   🏢 **AOC 全体は `342 HA` である。**⚠️ **これを Jamet の面積として使わないこと。**
   ⚠️ **`GAEC JAMET` の `tranche_effectif_salarie: 02`（2023 年基準）から従業員規模の目安は取れるが、面積の代理指標にはならない。**

2. 🔴 **【物理ラベル・タスク】目の前のボトルはベースの `Côte-Rôtie` か、`Côte-Brune` か、`Fructus Voluptas` か。**
   🔴 **メニューの `Jamet / Côte-Rôtie / 2023` はこの 3 本すべてと整合する（`La Landonne` のみ造り手の記載で排除済み）。**
   🔴 **`Appellation Côte-Rôtie Protégée` の直下を見れば 1 秒で決まる —— 空白ならベース、赤字 `Côte-Brune` なら Côte-Brune、紫字 `Fructus Voluptas` かつ白／銀ラベルなら Fructus Voluptas。**
   🔴 **`$660` はベースを示唆するが、価格は証拠として弱い。**

3. 🔴 **2013 年に `GFA JEAN-PAUL JAMET`（3 月）と `JAMET JEAN PAUL ET LOIC`（8 月・飲料卸）が相次いで設立されたのはなぜか。**
   🏛 **登記は日付と NAF と役員しか述べない。**
   ✅ **造り手サイトは 2013 年について 1 語も書いていない。**
   ⚠️ **同じ Route du Recru に `VIGNOBLE JEAN-LUC JAMET` が 2020 年に設立されていることとの関係も不明である。**🔴 **推測を書いていない。**

4. ⚠️ **`Fructus Voluptas` の瓶詰め主体はどれか。**
   🔴 **ラベルは `J. PAUL & LOÏC Jamet` を冠し `Mise en bouteille à Ampuis` と刷る（他の Côte-Rôtie は `DOMAINE Jamet` ＋ `Mise en bouteille à la propriété`）。**
   🏛 **同一住所に `JAMET JEAN PAUL ET LOIC`（NAF `46.34Z` 飲料卸）が存在する。**
   ⚠️ **形は符合するが、両者を結びつける一次資料に到達していない。**🔴 **`à la propriété` でないことが「買いブドウ」を意味するかどうかも、造り手は述べていない。**

5. ⚠️ **発酵の実務（容器・温度・抽出・SO2）はどうか。**
   ✅ **造り手が書くのは `whole bunches, maceration for about three weeks` までである。**
   🏛 **CDC が定めるのは上限・下限（MLF 後の malic ≤0,4 g/L、木片禁止、連続式圧搾機禁止）だけで、Jamet の実務ではない。**
   ⚠️ **Condrieu の `10 months in jars` の `jars` が何を指すか（アンフォラ／ジャー／土器）も不明である。**

6. ⚠️ **【工学】Inter Rhône の AOC 別 bio / HVE 比率を、どう安全に読むか。**
   🏢 **`CHIFFRES CLES 2025` PDF には AOC 別の bio / HVE3 / conventionnel / biodynamie の 4 系列が載っているが、抽出すると AOC 名の列と数値の列が分離し、`CÔTE ROTIE` の行に対応する 4 つの数値を特定できない。**
   🔴 **本 run は数値を 1 つも引用しなかった。**⚠️ **レイアウト保持型の抽出が要るか、Inter Rhône に別形式（CSV / API）があるかは未調査である。**

7. 🔴 **【工学】非 UTF-8 の公的登録に対する陰性主張を、どう保証するか（`CDX-78` の続き）。**
   🔍 **HVE 公式 annuaire に対し `grep -ic "jamet"` は exit 1・無出力を返したが、`grep -a` と Python はいずれも 4 行を返した。**
   🔴 **本 run の実測は `CDX-78` の記述を 1 点訂正する —— 原因は latin-1 ではなく **grep のバイナリ判定**である。`grep -c ""`（行数カウント）すら無音で落ちるので、**行数による陽性対照も無効化される**。**
   🔴 **`-a` を必須にするか、明示デコードのパーサを必須にするかは運用設計である。CTO に上げる。**

8. ⚠️ **【工学】公的登録簿の申告欄の空白を、どう扱うか。**
   🏛 **HVE annuaire の `Site internet` 欄で、`GAEC JAMET` は空欄だが実際にはサイトを持つ。同じ列に `--` を入れる事業者もいる（`EI BARGE JEAN-PIERRE`）。**
   🔴 **すなわち空欄・`--`・URL の 3 状態が混在し、空欄から不在を導けない。**⚠️ **Batch 21 の Rieussec では Agence Bio の `siteWebs: []` が結論と整合したが、それは偶然だった可能性がある。**

9. 🔴 **canonical に Côte-Rôtie を何軒入れるか。**
   🔍 **canonical の Côte-Rôtie は Clusel-Roch 3 件と E. Guigal 2 件の計 5 件、2 生産者のみである。**
   🏢 **AOC は `342 HA` / `73 lieux-dits` の規模を持つ。**
   🔴 **Jamet は OBP が現に売っている Côte-Rôtie であり、canonical にも matcher にも無い。**⚠️ **AOC の実勢を基準に埋めるのか OBP の在庫を基準に埋めるのかは方針判断である。**

10. ⚠️ **`Vernillon` と `Vernon` の綴りはどちらが正しいか。**
    ✅ **ラベルとページ見出しは `Vernillon`、本文は `Vernon is a contraction of both lieux-dits`（区画は `Vernon and Côte Chatillon`）。**
    ⚠️ **`Vernillon` が `Vernon` ＋ `Chatillon` の縮約であるという読みは自然だが、造り手はそう明言していない。**🔴 **Côte-Rôtie の OBP 行には直接影響しないが、同じドメーヌの別の行が将来入ってきたときに効く。**
