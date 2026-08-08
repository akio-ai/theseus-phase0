# Ulysse Collin

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Ulysse Collin"` のレコードは 3 件ある。すなわち本件は Rieussec 型の `absent everywhere` ではなく、**canonical hit** である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身が現に公開している造り手署名層** —— 🔴 **本書には `✅` が 1 つも無い。ドメインを 3 本押さえたが、13 年間どれも中身を持ったことがない（§Identity で証明する）。**
> `📄` **同一ドメインの旧状態を Internet Archive から復元したもの**（本件では「空だったことの証明」にのみ使う）
> `🏛` **公的登録・法令・認証機関**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ INAO の AOC Champagne・Coteaux champenois cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ `geo.api.gouv.fr` ／ EUR-Lex 2019/33 ／ INSEE 法的カテゴリ nomenclature）
> `🏢` **業界機関が発行者として公開しているもの**（Comité Champagne ＝ `champagne.fr`。**生産者本人ではない**）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:52bf1775b4` ＝ inventory line 320）
>
> ---
>
> 🔴 **① 本件の OBP 行の `alias` 判定は正しく、しかも evidence 文字列の**理由**も今回は正しい。**
> 🔍 **evidence が主張するのは「ラベル語の完全包含（一意）: メニュー `Les Enfers` ⊆ canonical `Les Enfers Blanc de Blancs Extra Brut`」である。実測した。**
> 🔍 **Ulysse Collin の canonical キュヴェ集合は 3 つ（`Les Enfers Blanc de Blancs Extra Brut` ／ `Les Maillons Blanc de Blancs Extra Brut` ／ `Les Maillons Blanc de Noirs Extra Brut`）。`Les Enfers` を部分文字列として含むのは 1 つだけ。**
> 🔍 **さらに canonical 928 件**全体**で `Les Enfers` を `name` に含むレコードは `collin-les-enfers-2014` の 1 件のみである。包含は生産者内でも全体でも一意である。**
> → 🔴 **Batch 19 / Batch 20 が見つけた「state は正しいが evidence の理由が間違っている」型は、本行では**発生していない**。confidence 0.9 は支持される。**
>
> 🔴 **② 生産者自身の公開層は存在しない。しかも「畳んだ」のではなく「一度も持ったことがない」。**
> 🔴 **`ulysse-collin.com`（Le Relais Internet のドメイン販売プレースホルダ）／ `ulysse-collin.fr`（OVH `Site en construction`）／ `champagneulyssecollin.com`（OVH `Site en construction`）の 3 本を実取得した。3 本とも 200 を返すが、中身はレジストラの既定ページである。**
> 📄 **Internet Archive で遡ると、`ulysse-collin.com` は 2013-05-10 の時点で同じ Le Relais Internet のページ、`ulysse-collin.fr` は 2021-03-02 に LWS の「Bravo ! Votre domaine … a bien été créé」、`champagneulyssecollin.com` は 2021-11-27 に同じ LWS ページである。**
> 🔴 **3 ドメインとも CDX の総ページ数は 1（キャプチャは root・favicon・robots.txt のみ）。すなわち 13 年間、コンテンツが載ったことが一度もない。**
> → 🔴 **これは「見つけられなかった」ではなく「**無いことを陽性で証明した**」である。Batch 21 が立てた仮説「ドシエ品質を決めるのは生産者の有名さ・価格ではなく、**代弁する機関があるか**」の、最も純粋な検体である。**
>
> 🔴🔴 **③ 検索エンジンが「Official Website」として提示するドメインは、AI 生成の偽サイトであり、現に takedown されている。**
> 🔴 **`ulysse-colin.com`（**`l` が 1 つ**。正しい綴りは `Collin`）。`www` 付きは 302 → `/blocked` で `Website Takedown Notice - Lovable Trust & Safety` を返す。apex は **HTTP 451**（`error code: 1026`）を返す。`x-robots-tag: noindex, nofollow`。**
> 📄 **Wayback は同ドメインを 2 回しか持たず（2024-07-19 / 2025-07-14）、どちらも空ページ（1.7 KB、タイトル無し）である。つまり偽サイトは 2025-07 以降に建てられ、既に落とされた。**
> 🔴 **本書はこの偽サイトの記述を 1 行も採用していない。存在と状態のみを記録する。**
> → 🔴 **`CDX-43`（ドメインは生産者鍵ではない）の新種である。Rieussec では罠は「同名の役場サイト」だったが、ここでは「1 文字違いの AI 生成なりすまし」であり、検索エンジンは実際にこれを `Official Website` と題して返した。**§Staff Notes ⚠️ ⑧
>
> 🔴 **④ 認証はゼロである。しかも陽性対照つきで確定した。**
> 🏛 **Agence Bio opendata: SIRET `44762314100028` で `nbTotal 0`。陽性対照として既登録事業者の SIRET を引くと `nbTotal 1`（`SA DU CHATEAU D'YQUEM` / Ecocert France）が返る。API は生きている。**
> 🏛 **RNE 側も `est_bio: false` / `liste_id_bio: null` で一致する。**
> 🏛 **HVE 公式 annuaire（`static.data.gouv.fr`、2025-06 版、25,330 行）に `COLLIN` を含む行は 46 あるが、Congy の Collin は 1 件も無い。Congy 所在の行は 2 件（`EARL BRULFERT-LUBREZ` ＝ 穀物、`EARL ODIL MORET` ＝ Baye 所在）で、どちらも別事業者である。**
> → 🔴 **「オーガニック」「ビオディナミ」「HVE」「VDC」を Ulysse Collin の属性として言ってはならない。**§Staff Notes ⚠️ ①
>
> 🔴 **⑤ 業界機関（Comité Champagne）の生産者ディレクトリにも載っていない。**
> 🏢 **`champagne.fr` の sitemap を 3 ページ全取得し、URL を 4,947 本機械列挙した。FR 版の `annuaire-caves-champagne/` 配下は 540 件ある。**
> 🏢 **`collin` を含むのは `champagne-charles-collin`（Aube の別事業者）だけ。`congy` を含む URL は **0** 件。**
> ⚠️ **ただしこの annuaire は「**訪問できるカーヴ**」の名簿であり、生産者の網羅名簿ではない。不在は「見学を受け付けていない」を意味しうる。「Comité Champagne に登録されていない」と読み替えてはならない。**
>
> 🔴 **⑥ canonical に構造的な矛盾が 1 つある。`Les Maillons` が 2 レコードあり、片方が Blanc de Blancs、片方が Blanc de Noirs である。**
> 🏢 **Comité Champagne の定義は排他的である —— Blanc de Blancs は `des vins dans lesquels il n'y a aucun cépage noir`、Blanc de Noirs は `élaboré uniquement à partir de cépages noirs`。同一のワインが両方であることはあり得ない。**
> 🔴 **さらに id 体系も割れている（`collin-les-maillons` ／ `ulysse-collin-maillons-blanc-de-noirs`）。**
> 🔴 **本 run では造り手側の資料が 1 行も存在しないため、「2 本のキュヴェが実在する」のか「片方が誤りである」のかを決められない。**§Canonical Conflict で escalate する。**解決していない。**
>
> 🔴 **⑦ Congy は Grand Cru でも Premier Cru でもない。法令テキストで確定した。**
> 🏛 **AOC Champagne cahier des charges 第 I 章 II-b（grand cru / premier cru 17 コミューン）と II-c（premier cru 42 コミューン）を逐語で読んだ。Congy はどちらの列挙にも存在しない。CDC 全文に `Congy` の 3 文字は 1 度も現れない。**
> 🔍 **OBP の裏づけも取れている。`CHAMPAGNE | BLANC DE BLANCS` 節の 45 行のうち、`Cru` を印字しない行はわずか 4 行で、Ulysse Collin はその 1 つである。**§Staff Notes ⚠️ ②
>
> 🔴 **⑧ canonical の `subregion: "Congy — Côte de Sézanne"` は、機関側の裏づけを持たない。**
> 🏢 **Comité Champagne 自身の `le-vignoble-champenois` 頁が列挙する地区は **4 つだけ**（`La Montagne de Reims` / `La Vallée de la Marne` / `La Côte des Blancs` / `La Côte des Bar`）で、`Côte de Sézanne` は含まれない。**
> 🏛 **INAO の CDC は「最も象徴的な区域」の列挙の中に `la Côte du Sézannais` を 1 度だけ書くが、これは法的な下位区分ではない。`Coteaux du Petit Morin` は CDC にも `champagne.fr` にも **1 度も現れない**。**
> 🏛 **Congy の公的地理は `geo.api.gouv.fr` で確定した（INSEE code `51163` / 人口 257 / 面積 1,756.92 ha / EPCI `CC des Paysages de la Champagne`）。EPCI 名にも Petit Morin は入っていない。**
> ⚠️ **すなわち「コート・ド・セザンヌ」も「コトー・デュ・プティ・モラン」も、**公式に定義された区分ではない**。canonical を否定はできないが、機関の言葉として引用してもいけない。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で challenge に遭遇した。`ttbonline.gov/colasonline/publicSearchColasBasic.do?action=search` は HTTP 200 を返すが本文は F5/Shape の bot challenge（`bobcmn` / `TSPD`）で、`support ID is: 5964387807085465673`。陽性対照 `https://www.ttb.gov/` は同一 run で 200・118,521 B・`<title>Home | TTB: Alcohol and Tobacco Tax and Trade Bureau</title>` を返し、challenge マーカーを含まない。**🔴 **したがって「TTB に登録が無い」とは一切言えない。「取得できなかった」である。**`D-2026-08-08-07` に従い、他の生産者・他の agent の COLA 到達状態は継承していない。**
> ⚠️ **② 商標登録簿に到達できなかった。`data.inpi.fr` は 403、`euipo.europa.eu` と `tmdn.org`（TMview）は接続リセット。**🔴 **これは `Les Enfers` / `Les Maillons` を公的登録で裏づける唯一の残り経路だった。失敗を記録する。**
> ⚠️ **③ ラベル実物を 1 枚も取得していない。生産者サイトが存在せず、COLA が challenge、輸入業者は `CDX-45` により不取得としたためである。**🔴 **したがって `RM-xxxxx` の職業番号、ドザージュ実数、デゴルジュマン日、`Les Enfers` が lieu-dit として刷られているのかキュヴェ名として刷られているのかは、すべて **unknown** である。**
> ⚠️ **④ 2014 年産という指定に対し、造り手側の技術データは 1 つも存在しない。近接ヴィンテージも存在しない（そもそも全ヴィンテージについて 0 である）。代用していない。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Ulysse Collin`**（`producer_heading` / `producer_or_brand`）＋ `product_name: "Les Enfers"` ＋ `classification_text: "Extra Brut"` ＋ `vintage_text: "2014"` ＋ `ignored_trailing_numeric: "1800"`<br>🔍 **原文行: `2014\t\t'Les Enfers,' Extra Brut\t\t\t\t\t\t1800`（`source_line_no: 320`、`section_start_page: "8"`）** |
| **公式表記** | 🔴 **生産者自身の公表が存在しないため、**確認できない**。以下はすべて公的登録側の表記である** |
| 🔴 **法人（🏛 公的登録）** | 🏛 **`ULYSSE COLLIN` ／ SIREN `447623141` ／ TVA `FR77447623141`**<br>🏛 **`nature_juridique 6598` ＝ 🔴 **`Exploitation agricole à responsabilité limitée`（EARL）**（INSEE 法的カテゴリ nomenclature `cj_septembre_2022.xls` の実体を読んで確定）<br>🏛 **NAF `01.21Z`（`Culture de la vigne`）／ naf25 `01.21Y` ／ `etat_administratif: A`（活動中）**<br>🏛 **`date_creation`（企業）: `2003-02-01`**<br>🏛 **`tranche_effectif_salarie: "02"`（2023 年基準）／ `caractere_employeur: "O"`（雇用主である）／ `liste_idcc: ["7024"]`（農業系労働協約）**<br>🏛 **`est_bio: false` ／ `liste_id_bio: null` ／ `est_rge: false` ／ `finances: null`（財務は非開示）** |
| 🔴 **所在（🏛 SIRET 粒度）** | 🏛 **siège SIRET `44762314100028` ／ `19-21 19 RUE DES VIGNERONS 51270 CONGY` ／ `date_creation 2007-03-05` ／ `date_debut_activite 2008-01-01` ／ `est_siege: true` ／ 座標 `48.859461166, 3.8314033702`**<br>🔴 **旧 établissement SIRET `44762314100010` ／ `RUE DES PRES 51270 CONGY` ／ `date_creation 2003-02-01` ／ `date_fermeture 2007-03-05` ／ `etat_administratif: F`（閉鎖）**<br>🔴 **すなわち 2003 年に Congy 村内の rue des Prés で始まり、2007 年 3 月に同じ Congy の rue des Vignerons へ移っている。移転は村内である** |
| 🔴 **経営者（🏛 登録）** | 🏛 **`COLLIN OLIVIER RAPHAEL` ／ 生年 `1976-10` ／ `Gérant` ／ `type_dirigeant: personne physique`**<br>🔴 **登録上の役員は 1 名のみ。持株会社も監査役も存在しない。完全な個人経営体である**<br>⚠️ **屋号 `Ulysse` の由来を述べる一次資料には到達していない。推測しない** |
| 🔴 **ドメイン** | 🔴 **3 本を実取得したが、いずれも 13 年間コンテンツを持ったことがない（下表）**<br>🔴🔴 **`ulysse-colin.com`（`l` 1 個）は生産者のものではなく、takedown 済みの偽サイトである（下表）** |
| **canonical id** | 🔍 **3 件 —— `collin-les-enfers-2014` ／ `collin-les-maillons` ／ `ulysse-collin-maillons-blanc-de-noirs`**（§Canonical Conflict） |
| **matcher / store 層** | 🔍 **`research/out/t-01/mapping.json` の line 320 は `resolved_to: "research_shell"` ／ `shell_id: "rs:pro:952193a2d7964123"` ／ `canonical: {"producer": "producer:ulysse-collin"}`**<br>🔍 **shells は 2 段（`rs:pro:952193a2d7964123` product ／ `rs:rel:a3848514f3affef7` release）。producer 段の shell は存在しない**<br>⚠️ **これは異常ではない。product shell 442 件のうち 246 件が親 shell を持たない（実測）。本件はその多数派側である** |

### 🔴 ドメインの実測 —— **「畳んだ」のではなく「一度も建てなかった」**

| ドメイン | 現在（2026-08-08 実取得） | 📄 Internet Archive | 判定 |
|---|---|---|---|
| 🔴 **`ulysse-collin.com`** | **HTTP 200 / 2,415 B。`<title>Nom de domaine, prestataire référencement, hébergement de site web</title>`。frameset が `relaisweb.lerelaisinternet.com/noweb.html` を読む。A レコード `194.206.126.204`、MX は `smtp1/2.lerelaisinternet.com`** | 📄 **`20130510123027` に**同じ**Le Relais Internet ページ。CDX 総ページ数 1、キャプチャは root / favicon(404) / robots.txt(404) のみ** | 🔴 **レジストラのプレースホルダ。13 年間不変** |
| 🔴 **`ulysse-collin.fr`** | **HTTP 200 / 19,149 B。`<title>Site en construction</title>`、本文は OVH の既定テンプレート（`/__ovh/common/font/…`）。A レコード `213.186.33.5`（OVH）、MX は `mx1-3.mail.ovh.net`** | 📄 **`20210302201721` に `Bravo ! Votre domaine ulysse-collin.fr a bien été créé avec LWS !`。CDX 総ページ数 1** | 🔴 **2021 年は LWS の既定ページ、現在は OVH の既定ページ。中身は一度も無い** |
| 🔴 **`champagneulyssecollin.com`** | **HTTP 200 / 28,137 B。同じ OVH `Site en construction`** | 📄 **`20211127021825` に同じ LWS の `Bravo !` ページ。CDX 総ページ数 1** | 🔴 **同上** |
| 🔴🔴 **`ulysse-colin.com`（`l` 1 個）** | 🔴 **apex ＝ **HTTP 451** / `error code: 1026`（Cloudflare）。`www` ＝ 302 → `/blocked` → 200 / 1,713 B / `<title>Website Takedown Notice - Lovable Trust & Safety</title>` / `x-robots-tag: noindex, nofollow`** | 📄 **キャプチャ 2 件のみ（`20240719005937` / `20250714135625`）。どちらも 1.7 KB の空ページでタイトル無し** | 🔴🔴 **Lovable で生成され、Trust & Safety に落とされたなりすましサイト。検索エンジンはこれを `Official Website` と題して返す。**本書は内容を 1 行も採用していない**** |
| ❌ **`champagne-collin.fr`** | **HTTP 200 / 571,823 B。`<title>Champagne Thierry Collin Père et Fils - Champagnes Premier Cru de la Montagne de Reims</title>`** | — | ❌ **Montagne de Reims の別事業者。Congy ではない** |
| ❌ **`olivier-collin.fr`** | **DNS 解決せず** | — | ❌ |

🔴 **`D-2026-08-05-09`（サイト真正性チェック）の結果は「**通せる候補が 1 つも無い**」である。SIREN `447623141` を自称する `mentions légales` を持つドメインは、本 run で 1 本も見つからなかった。**

### ⚠️ 🏛 同姓の別事業者 —— **Congy には Collin が 4 者いる**

🏛 **`recherche-entreprises.api.gouv.fr` を `q=Collin Congy&code_postal=51270` で引くと `total_results: 4`:**

| 🏛 SIREN | 名称 | 住所 | NAF | 状態 | `date_creation` | 判定 |
|---|---|---|---|---|---|---|
| 🔴 **447623141** | 🔴 **ULYSSE COLLIN** | **19-21 rue des Vignerons, 51270 CONGY** | **01.21Z** | **A** | **2003-02-01** | 🔴 **本ドシエの対象** |
| ⚠️ **351338926** | **ALAIN COLLIN** | **51270 CONGY** | **01.21Z** | **A** | **1989-07-04** | ⚠️ **Congy のブドウ栽培者（個人事業 CJ 1000）。血縁は登録からは分からない** |
| ⚠️ **303621908** | **RENE COLLIN** | **51270 CONGY** | **01.21Z** | **C（廃止）** | ⚠️ **`1900-01-01`** | ⚠️ **`1900-01-01` は INSEE の既定値であり、設立年として扱わない（Rieussec と同じ罠）** |
| ❌ **345361190** | **GENEVIEVE COLLIN (PIERRARD)** | **51270 CONGY** | **01.11Z（穀物）** | **A** | **1988-01-01** | ❌ **ブドウではない** |

⚠️ 🔴 **登録が示すのは「Congy に Collin 姓のブドウ栽培者が複数いる／いた」ことだけである。**「代々の家系」「何年から」を登録から読み取ることはできない。血縁関係も相続関係も、フランスの企業登録は公表しない。**

---

## Overview

🔴 **本節は、造り手が 1 文字も書いていない生産者について書かれている。以下はすべて `🏛`（公的登録・法令）と `🏢`（Comité Champagne）だけで構成されており、造り手の自己記述は 1 つも含まれない。**

🏛 **Ulysse Collin は、フランス・マルヌ県 Congy（INSEE `51163`、人口 257、面積 1,756.92 ha）に本拠を置く EARL（有限責任農業経営体）である。SIREN `447623141`、NAF `01.21Z`（ブドウ栽培）、2003 年 2 月 1 日設立、経営者は Olivier Raphaël Collin（1976 年 10 月生）1 名。従業員規模区分は `02`（2023 年基準）。**

🏛 **所在地 Congy は AOC Champagne の生産地帯にあるが、cahier des charges が列挙する `grand cru` 17 コミューンにも `premier cru` 42 コミューンにも含まれない。CDC 全文に `Congy` は現れない。**

🏢 **Comité Champagne の定義では、ラベルに `RM`（Récoltant Manipulant）を刷る造り手とは「`le Vigneron assure l'élaboration dans ses locaux de ses propres vins, avec des raisins issus de sa propre récolte, et qu'il les commercialise ensuite`」である。**⚠️ **Ulysse Collin の職業番号（`RM-xxxxx`）そのものは本 run で取得できていない。NAF `01.21Z`（栽培）である事実と `RM` 区分は別物であり、混同してはならない。**

🔍 **THÉSEUS における位置づけは「canonical には**在る**が、外部の一次資料が**無い**」である。canonical は 3 レコードを持ち、OBP 1 行が `alias` 0.9 で結びついているが、それらの記述内容（樽、ソレラ、ドザージュ 3 g/L、96 点）を裏づける生産者側・機関側の資料は本 run で 1 つも見つからなかった。**§Canonical Conflict ②

---

## History

🔴 **本節は極端に薄い。造り手が沿革を公開していないためである。第三者の歴史記述（輸入業者・専門メディア・Wikipedia）は一切採用していない。したがって本節は「公的登録に日付として残っているもの」だけで構成される。**

- 🏛 **2003-02-01 —— `ULYSSE COLLIN`（SIREN `447623141`）が登録される。最初の établissement は `RUE DES PRES 51270 CONGY`（SIRET `44762314100010`）。**
  🔴 **経営者 Olivier Collin は 1976 年 10 月生まれなので、登録時点で 26 歳である。**
- 🏛 **2007-03-05 —— 旧 établissement が閉鎖され（`date_fermeture`）、同日付で siège が `19-21 rue des Vignerons, 51270 CONGY`（SIRET `44762314100028`）に開設される。`date_debut_activite` は `2008-01-01`。**
  ⚠️ **この 2 つの日付が「醸造設備を持った年」を意味するかどうかは、登録からは決められない。断定しない。**
- 🏛 **2023 年 —— `tranche_effectif_salarie` の基準年。区分は `02`。**
- 🏛 **2024-07-01 —— `date_mise_a_jour_rne`（RNE 側の最終更新）。**
- 🏛 **2025-12 —— `date_mise_a_jour_insee`（INSEE 側の最終更新）。**

⚠️ 🔴 **これ以前は空白である。**
⚠️ **Congy には他に 3 者の Collin が登録されており（`ALAIN COLLIN` 1989 年、`RENE COLLIN`（廃止・`date_creation` は既定値）、`GENEVIEVE COLLIN (PIERRARD)` 1988 年）、Collin 姓のブドウ栽培が Congy に複数世代あったこと自体は登録と整合する。しかし「1812 年から」「祖父が Congy 初の RM だった」といった具体的な年号・順位を述べる**一次資料に本 run は到達していない**。**
🔴 **検索結果の要約にはこの種の年号が現れるが、その出所は輸入業者のマーケティング散文および takedown 済みの偽サイトである。**採用しない**。**§Staff Notes ⚠️ ⑤

---

## Location

### 🏛 コミューン —— **公的地理で確定**

| 項目 | 値 | 出典 |
|---|---|---|
| コミューン | **Congy** | 🏛 `geo.api.gouv.fr/communes/51163` |
| INSEE コード | **51163** ／ SIREN `215101528` | 🏛 同上 |
| 郵便番号 | **51270** | 🏛 同上 |
| 県 / 地域圏 | **Marne (51) / Grand Est (44)** | 🏛 同上 |
| EPCI | **`CC des Paysages de la Champagne`（`200066850`、人口 20,721）** | 🏛 `geo.api.gouv.fr/epcis/200066850` |
| 人口 | **257** | 🏛 同上 |
| コミューン面積 | **1,756.92 ha** | 🏛 同上 |
| コミューン中心 | **3.8191 E, 48.8707 N** | 🏛 同上 |
| 経営体の座標 | **3.8314033702 E, 48.859461166 N** | 🏛 RNE `siege.coordonnees` |

### 🏛 AOC 上の位置 —— **Congy は cru 階級を持たない**

🏛 **AOC Champagne cahier des charges 第 I 章 II-b（`grand cru` および `premier cru` を名乗れる 17 コミューン）: `Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.`**

🏛 **同 II-c（`premier cru` のみを名乗れる 42 コミューン）: `Avenay-Val-d'Or, Bergères-lès-Vertus, Bezannes, Billy-le-Grand, Bisseuil, Chamery, Champillon, Chigny-lès-Roses, Coligny (Val-des-Marais), Cormontreuil, Coulommes-la-Montagne, Cuis, Cumières, Dizy, Ecueil, Etrechy, Grauves, Hautvillers, Jouy-lès-Reims, Ludes, Mareuil-sur-Ay, Les Mesneux, Montbré, Mutigny, Pargny-lès-Reims, Pierry, Rilly-la-Montagne, Sacy, Sermiers, Taissy, Tauxières, Trépail, Trois-Puits, Vaudemanges, Vertus, Villedommange, Villeneuve-Renneville, Villers-Allerand, Villers-aux-Nœuds, Villers-Marmery, Voipreux et Vrigny.`**

🔴 **Congy はどちらにも無い。CDC 25 頁の全文に `Congy` は 1 度も現れない。**

🏛 **AOC の地理的範囲そのものは 1919 年 5 月 6 日法第 17 条が定める区域であり、CDC はそこに個別の例外だけを書く方式である。CDC が「1 区画も認められなかった」と名指しするマルヌ県のコミューンは `Corfélix, Corrobert, Le Thoult-Trosnay, Verdon, Reuves, Broussy-le-Petit`（2001 年 9 月 5・6 日の全国委員会決定）で、**Congy はこの除外リストにも入っていない**。**
⚠️ **除外リストに無いことは「Congy に区画がある」ことの直接の証明ではない。ただし Ulysse Collin が Congy 所在の NAF `01.21Z` 事業者であることと矛盾しない。**

### ⚠️ 「コート・ド・セザンヌ」「コトー・デュ・プティ・モラン」 —— **どちらも公式用語ではない**

🏢 **Comité Champagne 自身の `le-vignoble-champenois` 頁が名前で挙げる地区は 4 つだけである: `La Montagne de Reims` / `La Vallée de la Marne` / `La Côte des Blancs` / `La Côte des Bar`。同頁は総面積を `34 300 hectares`（別記で `34 200 ha`）、コミューン数を `319 communes, aussi appelées « crus »` とする。**⚠️ **同一頁の中で面積が 2 通りに書かれている点も、そのまま記録する。**

🏛 **INAO の CDC は第 X 章で「最も象徴的な区域」を列挙する中に `la Côte du Sézannais` を 1 度だけ書く（`la Montagne de Reims, la vallée de la Marne …, la Côte des Blancs et la Côte du Sézannais pour les secteurs les plus emblématiques`）。これは法的な下位区分ではなく、地形の説明である。**

🔴 **`Coteaux du Petit Morin` は、CDC 全文にも `champagne.fr` の 4,947 URL にも **1 度も現れない**。**

⚠️ 🔍 **したがって canonical の `subregion: "Congy — Côte de Sézanne"` は、機関側の言葉と一致しない。否定する材料も無い（Congy がどの慣用区域に属するかを述べる公的文書に到達していない）。**「コート・ド・セザンヌの生産者です」と機関の言葉であるかのように言ってはならない。**§Staff Notes ⚠️ ③

### ❓ 区画（lieu-dit）

❓ **`Les Enfers` / `Les Maillons` が地籍上の lieu-dit なのか、造り手の付けたキュヴェ名なのかは、本 run では決着していない。**
🏛 **決着に必要な法的枠組みは分かっている —— CDC 第 XII 章 b が定めるのは「ラベルに書ける、より小さな地理単位は `un lieu-dit cadastré` か `une commune` の 2 つだけ」「`Le lieu-dit revendiqué ou le nom de la commune revendiquée figure sur la déclaration de récolte`」「`Tous les raisins mis en œuvre pour l'élaboration des vins de base sont des raisins provenant de la commune ou du lieu-dit considéré`」である。**
🔴 **すなわち、もしラベルが `Les Enfers` を lieu-dit として刷っているなら、それは収穫申告に載った地籍名であり、全ブドウがその区画由来であることが法的に要求される。**しかしラベル実物も収穫申告も本 run では取得できていない**（収穫申告は非公開）。**
❓ **`Les Enfers` がキュヴェ名として刷られている可能性も、同程度に残る。**§Open Questions 1

---

## Farming

🔴 **本節は「認証が 1 つも無い」という否定的事実で構成される。これは調査の失敗ではなく、陽性対照つきで確定した観測結果である。**

### 🏛 有機（Agence Bio）—— **登録なし**

| 照会 | 結果 |
|---|---|
| 🏛 `opendata.agencebio.org/api/gouv/operateurs/?siret=44762314100028` | 🔴 **`{"nbTotal":0,"items":[]}`** |
| 🏛 **陽性対照** `…?siret=38480928100015` | ✅ **`nbTotal 1` ／ `SA DU CHATEAU D'YQUEM` ／ 認証機関 `Ecocert France` ／ `numeroBio 175057`** |
| 🏛 `…?nom=collin` | **`nbTotal 124`**。マルヌ県の Collin は Ludes / Sillery の 4 者で、**Congy は 0 件** |
| 🏛 RNE 側の整合 | **`est_bio: false` ／ `liste_id_bio: null`** |

🔴 **API は生きており、既登録事業者は正しく返る。Ulysse Collin は Agence Bio に登録されていない。**

### 🏛 HVE —— **公式 annuaire に不在**

🏛 **`static.data.gouv.fr` の `annuaire-des-exploitations-hve-juin-2025.csv`（3,240,226 B）を取得。`file` は `Non-ISO extended-ASCII text` と判定する。**

🔴 **`CDX-78` の手順に従い、`grep` を使わず Python で明示デコードした。UTF-8 は `position 43` で失敗、**latin-1 で成功**。`csv` で `;` 区切りとして読み、**25,330 行**（ヘッダ 1 行を含む）を得た。**

**陽性対照（3 段）:**
- 🏛 **アクセント付き文字を含む行が 8,502 行存在する（デコードが実際に効いている証明）。**
- 🏛 **`FARGUES` を含む行が 13 件（Rieussec ドシエで検証済みの既知の地名で当たりが出る）。**
- 🏛 **`CONGY` を含む行が 2 件（`EARL BRULFERT-LUBREZ`（Congy・`Grandes cultures`）と `EARL ODIL MORET`（Baye 所在・`1 ROUTE DE CONGY`・`Viticulture`））。**すなわち Congy という文字列自体は当たる**。**

🔴 **`COLLIN` を含む 46 行のうち、Congy 所在は 0 件。マルヌ県の Collin は `COLLIN CECILE (EI)` / `COLLIN SOPHIE (EI)` / `SARL THIERRY COLLIN ET FILS`（いずれも Ludes 51500）と `SCEV COLLIN-GUILLAUME`（Sillery 51500）の 4 件で、いずれも別事業者である。**

→ 🔴 **Ulysse Collin は HVE 公式 annuaire（2025 年 6 月版）に**載っていない**。**

#### 🔴🔴 `CDX-78` の機序を本 run で再現した —— **latin-1 ではなく `grep` のバイナリ判定である**

| コマンド | 結果 |
|---|---|
| `grep -c "" hve_annuaire.csv` | 🔴 **出力なし・exit 1**（純粋な行数カウントすら落ちる＝**陽性対照も同じ経路で無効化される**） |
| `grep -ac "" hve_annuaire.csv` | ✅ **25446** |
| `grep -c "CONGY" hve_annuaire.csv` | 🔴 **出力なし・exit 1** |
| `grep -ac "CONGY" hve_annuaire.csv` | ✅ **2**（Python の latin-1 デコード結果と完全一致） |
| `LC_ALL=C grep -c "CONGY" hve_annuaire.csv` | 🔴 **出力なし・exit 1**（**ロケール変更では直らない**） |

🔴 **すなわち原因は文字コードの解釈ではなく、`grep` が当該ファイルをバイナリと判定して黙って降りることである。`-a` を付ければ Python と完全に一致する。**「登録簿に到達できない」と結論する前に、必ず `grep -c ""` が通るかを確認すること。**

### 🏢 VDC（Viticulture Durable en Champagne）—— **照会先が公開されていない**

🏢 **Comité Champagne の `objectif-100-certifie` 頁は、業界の環境認証として `Viticulture Durable en Champagne`（VDC）、`Haute Valeur Environnementale`（HVE）、`Agriculture biologique`、`ISO 14001` の 4 つを挙げ、`D'ici 2030, le vignoble vise une certification environnementale pour 100% de ses exploitations.`、2022 年時点で `plus de 60% des surfaces sont d'ores et déjà certifiées`、`25% de la production est par ailleurs certifiée ISO 14001` とする。VDC は `99 critères`（うち `59 critères sont spécifiques aux ambitions champenoises`）から成る。**

⚠️ 🔴 **しかし `champagne.fr` の 4,947 URL に **VDC 認証事業者の名簿は存在しない**（`vdc` を含む URL は 0 件）。したがって「Ulysse Collin が VDC を持っていない」とは言えない。**照会先そのものが公開されていない**という状態である。「持っている」とも「持っていない」とも言わないこと。**

### ❓ 栽培の実務

❓ **耕作面積、区画数、品種構成、樹齢、植栽密度、剪定方式、除草・防除の方針、馬耕の有無 —— **すべて unknown** である。造り手が公開しておらず、公的登録は栽培の実務を記録しない。**
🏛 **法令から言えるのは AOC 全体の枠だけである（CDC 第 V 章の主要品種 `Arbane B, Chardonnay B, Meunier N, Petit meslier B, Pinot blanc B, Pinot gris G` 等、CDC 第 VIII 章の剪定規定 `taille Chablis` 他）。これは Ulysse Collin の実務ではない。**混同してはならない。**

---

## Winemaking

🔴 **本節には造り手由来の情報が 1 つも無い。以下はすべて AOC の法定枠であり、この造り手の実務ではない。**

### 🏛 法定枠（AOC Champagne / 2014 年産に適用される種類のもの）

- 🏛 **瓶内二次発酵。`Le tirage en bouteilles dans lesquelles s'effectue la prise de mousse ne peut avoir lieu qu'à partir du 1er …`（CDC 第 IX 章）。**
- 🏛 **熟成義務: `Les vins ne sont mis en marché à destination du consommateur qu'à l'issue d'une période d'élevage de quinze mois minimum à compter de la date du tirage en bouteille.`**
- 🔴 🏛 **ヴィンテージ表示品はより長い: `Les vins susceptibles d'être présentés avec l'indication du millésime (millésimés) ne sont mis en marché à destination du consommateur qu'à l'issue d'une période d'élevage de trente-six mois minimum à compter de la date du tirage en bouteille.`**
- 🏢 **Comité Champagne も同じ数字を一般向けに書く（millésimé は `a minimum of 36 months in cellar and often much more`）。**
- 🏛 **残糖の上限（プリーズ・ド・ムース後、リキュール添加前）: `une teneur en sucres fermentescibles (glucose et fructose) inférieure ou égale à 10 grammes par litre`。**

🔍 **2014 年収穫 → 通常なら翌 2015 年春の tirage → 36 か月の義務熟成 → 市場投入は最短でも 2018 年である。**⚠️ **実際の tirage 日・デゴルジュマン日は unknown なので、これは「最短でもこれ以降」という下限にすぎない。**

### ⚠️ canonical が書いている醸造情報について

⚠️ 🔍 **canonical の `collin-les-enfers-2014` は `旧バーガンディ樽での一次発酵・熟成（セロス哲学）。自然酵母。マロラクティック発酵あり（一部）。5年以上のシュール・リー熟成。手作業デゴルジュマン、ドザージュ3 g/L。低SO₂。` と書き、`ulysse-collin-maillons-blanc-de-noirs` は `デゴルジュマン2016年2月18日` `ドザージュ2 g/L` `マロラクティック発酵なし` と書く。**
🔴 **本 run はこれらの**どの数値についても裏づけを得ていない**。造り手の公開が存在せず、COLA が challenge で、商標登録簿にも到達できなかったためである。**
🔴 **`Les Enfers` の「マロラクティックあり（一部）」と `Les Maillons BdN` の「マロラクティックなし」は互いに矛盾しないが（別キュヴェである）、どちらも出典不明である。**
⚠️ **これらを「造り手が言っている」として卓上で述べてはならない。**§Staff Notes ⚠️ ④

---

## Style

🔴 **本節は書けない。**

🔴 **官能的な記述の一次資料が 0 である。造り手の公開が無く、第三者のテイスティング・メディア・スコアは本プロジェクトでは事実の根拠にならない（`official_sources_only`）。canonical の `tasting`（`スモーキーなスパイス、金柑、洋梨…`）と `points: 96` の出所は本 run では特定できていない。**

🏛 **法定表示から言えるのは、ラベルの `Extra Brut` が何を意味するかだけである。EU 委任規則 (UE) 2019/33 附属書 III A 部（`Liste des mentions visées à l'article 47, paragraphe 1`）は、`extra brut` を `Si sa teneur en sucre se situe entre 0 et 6 grammes par litre.` と定める。参考として `brut nature` は 3 g/L 未満かつプリーズ・ド・ムース後に糖を加えていないもの、`brut` は 12 g/L 未満。**

🏢 **`Blanc de Blancs` の定義は Comité Champagne が与える: `On parle de Champagne "Blanc de Blancs" pour désigner des vins dans lesquels il n'y a aucun cépage noir.`（該当品種は chardonnay, arbane, petit meslier, pinot blanc, pinot gris）。**
🏢 **`Blanc de Noirs`: `Le nom "Blanc de Noirs" désigne un Champagne élaboré uniquement à partir de cépages noirs tels que le pinot noir et/ou le meunier.`**

🔍 **OBP の節が `CHAMPAGNE | BLANC DE BLANCS` であることから、この 1 本が黒ブドウを含まないことは menu 側の主張としては読める。**⚠️ **ただしラベル実物を読んでいないので、`Blanc de Blancs` がラベルに刷られているかどうかは unknown である。**

⚠️ 🔴 **すなわち、卓上で言える味の話は「Extra Brut ＝ 残糖 0〜6 g/L の範囲」までである。それ以上の官能表現は、本ドシエは供給しない。**

---

## Important Cuvées

### 🔍 OBP 掲載分（1 本）—— 印字そのまま

| 項目 | 値 |
|---|---|
| `source_row_id` | **`obp-beverage-2026-08:52bf1775b4`** |
| `source_section` | **`FRANCE | SPARKLING > CHAMPAGNE | BLANC DE BLANCS`**（`section_start_page: "8"`） |
| `source_producer_raw` | **`Ulysse Collin`** |
| `source_wine_raw` | **`'Les Enfers,' Extra Brut`** |
| `source_vintage_raw` | **`2014`** |
| `source_price_raw` | **`1800`** |
| `_parts.label` | 🔴 **`"Les Enfers"`**（null ではない） |
| `_parts.appellation_display` / `printed_rest` | **`Extra Brut`** |
| `_parts.style` / `rank` / `varietal` | **`extra brut`** / **`null`** / **`null`** |
| `_collision_risk` | **`LOW`** |
| `match_state` / `confidence` | **`alias`** / **`0.9`** |

### 🔍 `_parts.label` の分類 —— **`printed`（本行はそもそも欠落していない）**

🔴 **本行の `label` は実在する（`"Les Enfers"`）ので、Batch 21 が定めた 4 分類（`absent` / `unprinted` / `section_carried` / `overloaded`）の判定対象ではない。分類は `printed` である。**

🔍 **節内の対照は取ってある。`CHAMPAGNE | BLANC DE BLANCS` 節は 45 行あり、うち **41 行が `label` を持ち、4 行が null**（Doyard `Grand Cru Extra Brut` 2015 ／ Dunoyer de Segonzac `Premier Cru Extra Brut` 2015 ／ Frédéric Savart `Premier Cru Extra Brut` ／ Pol Roger `Brut` 2016）。**転記経路はキュヴェ名を確実に運べる**節であり、Ulysse Collin 行は運ばれた側である。**

🔍 **代わりに本行で欠けているのは `rank` である。同節 45 行のうち `Cru` を印字しない行は 4 行しかなく、その内訳は Michel Gonet `'Vindey-Montgueux,' Extra Brut` ／ Michel Gonet `'Les Hautes Mottes,' Brut Nature` ／ Pol Roger `Brut` ／ **Ulysse Collin `'Les Enfers,' Extra Brut`** である。**
🔴 **そしてこれはメニューの欠落ではなく、法令どおりである（Congy は grand cru / premier cru のいずれのリストにも無い）。`rank: null` は正しい。**

### 🔍 canonical への結びつき —— **`alias` は正しく、理由も正しい**

🔍 **`proposed_canonical_cuvee_id: "cuvee:ulysse-collin-les-enfers-blanc-de-blancs-extra-brut"` ／ `proposed_canonical_producer_id: "producer:ulysse-collin"`。**

🔍 **evidence 3 行を 1 つずつ検証した:**

| evidence 行 | 検証 | 判定 |
|---|---|---|
| `正規化トークン集合一致: 'Ulysse Collin' ≡ 'Ulysse Collin'` | canonical 3 件の `producer` はすべて `Ulysse Collin` で完全一致 | ✅ **正しい** |
| `ラベル語の完全包含（一意）: メニュー 'Les Enfers' ⊆ canonical 'Les Enfers Blanc de Blancs Extra Brut'` | 🔍 **生産者内 3 キュヴェ中、`Les Enfers` を含むのは 1 つ。canonical 928 件全体でも `name` に `Les Enfers` を含むのは `collin-les-enfers-2014` の 1 件のみ** | 🔴 ✅ **一意性が実測で成立** |
| `canonical に vintage 2014 実在（保有: 2014）` | `collin-les-enfers-2014` の `vintage` は `"2014"` | ✅ **正しい** |

🔴 **ただし evidence の但し書き「`canonical 側がスタイル語（Brut / Grand Cru 等）を名称に含むだけの表記差`」は、本件では**やや不正確**である。canonical が余分に持つのは `Blanc de Blancs`（色の表示）と `Extra Brut`（ドザージュ区分）であり、`Grand Cru` のような等級語ではない。むしろ Congy は等級を持てないコミューンなので、`Grand Cru` がここに現れることはあり得ない。**
⚠️ 🔴 **これは判定を変えない（`alias` 0.9 は妥当）が、evidence がテンプレート文を貼っており生産者ごとの実態と一致していない、という形の欠陥である。**§Canonical Conflict 工学的所見 ①

### ❓ 造り手のキュヴェ全体像

❓ **Ulysse Collin が何本のキュヴェを出しているかを述べる一次資料は存在しない。canonical は 3 本を持つが、それが全部なのか一部なのかも分からない。**
🔴 **「レンジは 3 本です」「単一畑だけを造ります」といった全体像の主張は、本ドシエでは裏づけられない。**§Staff Notes ⚠️ ⑥

---

## Staff Notes

### ゲストへの説明の芯（3 点）

🔴 **① 「マルヌ県コニー村の、たった一人の造り手です。」**
🏛 **公的登録で確実に言える最も強い事実がこれである —— EARL、経営者 1 名（Olivier Collin、1976 年生）、2003 年設立、村の人口は 257 人。持株会社も親会社も無い。**
🔴 **これは「小さい」という印象論ではなく、登録簿に書いてある構造である。**

🔴 **② 「グラン・クリュでもプルミエ・クリュでもありません。コニーはその 59 コミューンに入っていないからです。」**
🏛 **AOC Champagne の cahier des charges が grand cru 17／premier cru 42 を名指しで列挙しており、Congy はどちらにも無い。**
🔴 **リストの並びを見ればわかる —— この節の 45 本のうち 41 本が `Grand Cru` か `Premier Cru` を刷っているのに、この 1 本だけが刷っていない。ゲストが「なぜここだけ格付けが無いの？」と訊いたときの答えがこれである。欠落ではなく、法令どおりである。**

🔴 **③ 「2014 年のヴィンテージ・シャンパーニュなので、法律上、瓶詰めから最低 36 か月は寝ています。」**
🏛 **CDC: `les vins millésimés … trente-six mois minimum à compter de la date du tirage en bouteille`。**
🏛 **`Extra Brut` は EU 規則で残糖 0〜6 g/L。**
🔴 **この 2 つは法令で保証されているので、造り手の資料が無くても安全に言える。逆に言えば、**この 3 点以外に安全に言えることはほとんど無い**。**

### ⚠️ 現時点で言ってはいけないこと

⚠️ **① 「オーガニック」「ビオ」「ビオディナミ」「HVE」「サステナブル認証」と言ってはならない。**
🏛 **Agence Bio は SIRET 完全一致で `nbTotal 0`（陽性対照は 1 を返す）。RNE も `est_bio: false`。HVE 公式 annuaire 25,330 行に Congy の Collin は無い。**
⚠️ **VDC については「持っていない」とも言わないこと。Comité Champagne は VDC 認証者の名簿を公開していないので、照会そのものが不可能である。**

⚠️ **② 「グラン・クリュ」「プルミエ・クリュ」と言ってはならない。**
🏛 **Congy は CDC の両リストに無い。これは断定的に間違いになる種類の誤りである。**

⚠️ **③ 「コート・ド・セザンヌの生産者です」と、業界の公式区分であるかのように言ってはならない。**
🏢 **Comité Champagne 自身は地区を 4 つ（Montagne de Reims / Vallée de la Marne / Côte des Blancs / Côte des Bar）しか列挙しない。**
🏛 **INAO の CDC には `la Côte du Sézannais` が地形の説明として 1 度出るだけで、`Coteaux du Petit Morin` は CDC にも `champagne.fr` にも 1 度も出ない。**
🔴 **canonical の `subregion` にはそう書いてあるが、それは THÉSEUS 内部の値であって機関の言葉ではない。**

⚠️ **④ 「古樽で発酵させています」「ソレラです」「ドザージュ 3 g/L です」「セロスの弟子です」と言ってはならない。**
🔴 **これらは canonical の記述だが、本 run で裏づけが 1 つも取れていない。造り手は何も公開しておらず、TTB COLA には到達できず、商標登録簿もブロックされた。**
🔴 **特にドザージュの実数は危険である。法令が保証するのは「0〜6 g/L の範囲」だけであり、3 g/L という点の値は保証していない。**

⚠️ **⑤ 「1812 年から続く家系」「祖父がコニー初の RM」といった年号・順位を言ってはならない。**
🏛 **登録簿は Congy に Collin 姓の栽培者が複数いること（`ALAIN COLLIN` 1989 年、`RENE COLLIN` 廃止済み、`GENEVIEVE COLLIN (PIERRARD)` 1988 年）しか示さない。血縁も相続も年号も公表されない。**
🔴 **これらの年号が載っているのは輸入業者のマーケティング散文と、takedown 済みの偽サイトである。**

⚠️ **⑥ 「全部が単一畑」「レンジは 3 本」といった全体像を言ってはならない。**
🔴 **造り手のラインアップを述べる一次資料が存在しない。canonical の 3 件が全部である保証は無い。**

⚠️ **⑦ 「レ・ザンフェールという畑（リュー・ディ）から」と断定してはならない。**
🏛 **CDC 第 XII 章 b が定めるとおり、ラベルに書ける小地理単位は `lieu-dit cadastré` か `commune` に限られ、しかも収穫申告に載っていなければならない。**
🔴 **`Les Enfers` がその意味の lieu-dit なのか、単にキュヴェ名なのかを、本 run は決められていない。**「レ・ザンフェールという名前のキュヴェです」までにとどめること。**

⚠️ **⑧ 🔴🔴 「公式サイトを見ました」と言ってはならない。公式サイトは存在しない。**
🔴 **検索すると `ulysse-colin.com`（`l` が 1 つ）が `Official Website` として出てくるが、これは AI 生成のなりすましで、既に Lovable Trust & Safety に takedown されている（apex は HTTP 451）。**
🔴 **綴りの正しい 3 ドメインはいずれもレジストラの「工事中」ページで、13 年間中身を持ったことがない。**
🔴 **スタッフがこの生産者を検索して情報を補おうとすると、最初に当たるのが偽サイトである。これは実測された危険であって、仮定の話ではない。**

⚠️ **⑨ 「TTB に登録が無い」と言ってはならない。**
🔴 **本 run で COLA は bot challenge に遭遇して停止した（`support ID is: 5964387807085465673`）。同 run の `www.ttb.gov` は正常に 200 を返しているので、これはサイト全体の障害ではなく COLA 側の challenge である。「取得できなかった」であって「登録が無い」ではない。**

⚠️ **⑩ Les Maillons について「ブラン・ド・ブランです」とも「ブラン・ド・ノワールです」とも言ってはならない。**
🔍 **canonical に両方が別レコードとして存在し、機関の定義上これは排他的である。どちらが正しいか（あるいは両方実在するか）は未決着である。**§Canonical Conflict
🔴 **なお OBP に載っているのは `Les Enfers` 1 本だけなので、卓上で Les Maillons の話をする必要はそもそも無い。**

⚠️ **⑪ 「96 点」「95 点」を言ってはならない。**
🔍 **canonical の `points` フィールドの出所は本 run で特定できていない。第三者スコアは本プロジェクトでは事実の根拠にならない。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

🔍 **`producer == "Ulysse Collin"` は **3 件**（hit）:**

| id | `name` | `vintage` | `color` | `grapes` | `subregion` |
|---|---|---|---|---|---|
| **`collin-les-enfers-2014`** | `Les Enfers Blanc de Blancs Extra Brut` | `2014` | `Blanc de Blancs` | `Chardonnay 100%` | `Congy — Côte de Sézanne` |
| **`collin-les-maillons`** | `Les Maillons Blanc de Blancs Extra Brut` | `NV` | `Blanc de Blancs` | `Chardonnay 100%` | `Congy — Côte de Sézanne` |
| **`ulysse-collin-maillons-blanc-de-noirs`** | `Les Maillons Blanc de Noirs Extra Brut` | `NV` | `Blanc de Noirs` | `Pinot Noir 100%` | `Congy — Côte de Sézanne` |

🔍 **collision（生産者としてではなく第三者散文の中に名前が現れるもの）の走査結果:**
- 🔍 **`Congy` を含む他レコードは `a-bergere-origine`（`A. Bergère`）1 件。`subregion: "Vallée du Petit Morin — Fèrebrianges / Étoges / Congy"` および `description_en` の `45 hectares across three historic villages: Fèrebrianges, Étoges, and Congy`。**⚠️ **同じ村を別の生産者が別の呼称（`Vallée du Petit Morin`）で持っている。canonical 内で Congy の地理呼称が 2 通りある。**
- 🔍 **`Collin` の文字列一致は `kirwan-1855`（`John Collingwood` ＝ 人名の一部）と `geoffroy-lieu-dit-les-collinardins-2019`（`Les Collinardins` ＝ 区画名）の 2 件。どちらも本生産者とは無関係の偶然一致であり、**collision ですらない**（再走査時に拾わないこと）。**

---

### 🔴 UC-1 —— **`Les Maillons` が 2 レコードあり、片方が Blanc de Blancs、片方が Blanc de Noirs である**

**① 衝突する id**
🔴 **`collin-les-maillons`（`Les Maillons Blanc de Blancs Extra Brut` / NV / Chardonnay 100%）**
🔴 **`ulysse-collin-maillons-blanc-de-noirs`（`Les Maillons Blanc de Noirs Extra Brut` / NV / Pinot Noir 100%）**

**② なぜ重複／衝突に見えるか**
🔴 **同一生産者・同一区画名（`Les Maillons`）・同一ヴィンテージ表記（`NV`）・同一ドザージュ区分（`Extra Brut`）・同一 `subregion` を持ちながら、`color` と `grapes` が排他的に食い違う。**
🏢 **Comité Champagne の定義は排他的である —— Blanc de Blancs `= des vins dans lesquels il n'y a aucun cépage noir`、Blanc de Noirs `= élaboré uniquement à partir de cépages noirs`。同じ 1 本のワインが両方であることはあり得ない。**
🔴 **加えて id の命名規則が割れている（`collin-*` ／ `ulysse-collin-*`）。同一生産者の 3 レコードが 2 種類の prefix 規則で作られており、少なくとも 2 回の別々な投入があったことを示唆する。**

**③ 根拠（本 run で実際に取得したもの）**
🔍 **canonical 928 件の全走査（上表）。**
🏢 **`champagne.fr/fr/deguster-le-champagne/types-de-Champagne/blanc-de-blancs` および `…/blancs-de-noirs` の定義文（2026-08-08 取得）。**
🔴 **決着に必要な造り手側資料は**存在しない**（生産者サイト 0、COLA challenge、INPI/EUIPO/TMview 到達不能）。したがって「2 本のキュヴェが実在する」のか「片方が誤り」のかを本 run は決められない。**
⚠️ **どちらもあり得る。同一 lieu-dit にシャルドネとピノ・ノワールが両方植わっていて 2 本を出している可能性は、シャンパーニュでは珍しくない。しかし「珍しくない」は根拠ではない。**

**④ OBP への影響**
🔍 **直接の影響は無い。OBP の 1 行は `Les Enfers` であり、`Les Maillons` は 704 行のどこにも現れない。**
🔴 **間接的な影響はある。もし将来 `Les Maillons` がメニューに載った場合、matcher は 2 つの canonical 候補に等距離で当たり、`Les Maillons` 単独の包含は**一意にならない**（`Les Enfers` と違い、2 レコードに含まれる）。今回 `Les Enfers` の `alias` を支えている「包含の一意性」は、同じ生産者の兄弟キュヴェでは成立しない。**

**⑤ 推奨する解決（実行していない）**
🔴 **① 造り手側の一次資料（ラベル実物・バックラベル・COLA）が取れるまで、どちらのレコードも削除・統合しないこと。**
🔴 **② 少なくとも id 命名規則の不統一（`collin-*` ／ `ulysse-collin-*`）は、意味の判断を伴わないので単独で正規化できる。ただし本ドシエは canonical を書き換えないので提案にとどめる。**
🔴 **③ `Les Maillons` に対する matcher の一意性前提を見直すこと（④ 参照）。**

**⑥ Confidence**
🔴 **衝突の存在: High（実測）。**
🔴 **どちらが正しいか: **判定不能**（造り手資料 0）。**

---

### ⚠️ UC-2 —— **canonical の `subregion` が機関の言葉と一致しない**

**① 対象**
🔍 **`collin-les-enfers-2014` / `collin-les-maillons` / `ulysse-collin-maillons-blanc-de-noirs` の `subregion: "Congy — Côte de Sézanne"`。**
🔍 **参考: `a-bergere-origine` は同じ Congy を `"Vallée du Petit Morin — Fèrebrianges / Étoges / Congy"` と書く。**

**② なぜ問題か**
🏢 **Comité Champagne 自身が列挙する地区は 4 つ（Montagne de Reims / Vallée de la Marne / Côte des Blancs / Côte des Bar）で、`Côte de Sézanne` は含まれない。**
🏛 **INAO の CDC は `la Côte du Sézannais` を地形説明として 1 度書くのみ。`Coteaux du Petit Morin` は CDC にも `champagne.fr` の 4,947 URL にも 1 度も現れない。**
🔴 **canonical 内部でも Congy の呼称が 2 通りある。**

**③ 根拠**
🏛 **`inao_champagne_cdc.pdf`（25 頁、md5 `c0d8200339c7f377e53f7558c2424ee1`）の本文全文検索。**
🏢 **`champagne.fr/fr/decouvrir-le-champagne/un-grand-vin-d-assemblage/le-vignoble-champenois`（2026-08-08 取得）。**
🏛 **`geo.api.gouv.fr/communes/51163` および `/epcis/200066850`。**

**④ OBP への影響**
🔍 **無し（`subregion` はマッチングに使われていない）。表示層に出るときだけ問題になる。**

**⑤ 推奨（実行していない）**
⚠️ **`subregion` を機関の言葉に丸めることは推奨しない —— 機関が Congy を名指しで分類していないので、正解が存在しない。表示時に「公式区分ではない」旨を持たせるか、コミューン名 `Congy` のみに落とすかの判断が要る。Akio 判断。**

**⑥ Confidence**
⚠️ **Medium-High（否定的事実は実測。ただし「Congy がどの慣用区域に属するか」を述べる公的文書には到達していない）。**

---

### 🔧 工学的所見（記録のみ。調査しない）

🔴 **① evidence 文字列がテンプレートで、生産者の実態と噛み合わない。**
🔍 **本行の evidence は「canonical 側がスタイル語（**Brut / Grand Cru 等**）を名称に含むだけの表記差」と書くが、実際に canonical が余分に持つのは `Blanc de Blancs`（色表示）と `Extra Brut`（ドザージュ区分）である。`Grand Cru` は Congy には**法的に存在し得ない**。判定（`alias` 0.9）は正しいが、理由文が固定文言のままである。**
🔴 **形としては Batch 19 / Batch 20 が見つけた「state は正しいが evidence の理由が違う」型の**軽症版**である。あちらは理由そのものが誤りだったが、こちらは理由は当たっていて例示だけが不適切である。番号は開かない。**

🔴 **② canonical の id 命名規則が同一生産者内で 2 通りある。**
🔍 **`collin-les-enfers-2014` / `collin-les-maillons`（`collin-*`）と `ulysse-collin-maillons-blanc-de-noirs`（`ulysse-collin-*`）。**
🔍 **一方で matcher / shell 側の producer id は `producer:ulysse-collin` に統一されている。すなわち**producer id と wine id の prefix 規則が食い違っている**。番号は開かない。**

🔴 **③ 包含一意性を根拠にする alias 判定は、兄弟キュヴェが接頭辞を共有する生産者では壊れる。**
🔍 **`Les Enfers` は canonical 928 件で一意だが、`Les Maillons` は同一生産者内で 2 件に含まれる。同じ規則で `Les Maillons` の行が来れば、evidence は「一意」と書けないか、書いてしまうと誤りになる。**
🔍 **本 run では発生していない（該当行が無い）。**形だけ記録する。番号は開かない。**

🔴 **④ 公的登録簿を `grep` で読むと、否定的結論と陽性対照が同時に沈黙する。**
🔍 **HVE annuaire で実測: `grep -c ""`（純粋な行数）が出力なし・exit 1。`LC_ALL=C` でも直らない。`grep -a` は Python の latin-1 デコードと完全一致（25,446 行 / `CONGY` 2 件）。**
🔍 **すなわち原因は文字コードではなく `grep` のバイナリ判定である。既存の `CDX-78` の記述（latin-1 が原因）は機序としては不正確である。番号は開かない（既存番号の訂正提案として記録）。**

---

## Sources

**すべて 2026-08-08（JST 深夜／UTC 17:4x〜18:0x）に実取得。キャッシュは `research/producers/_sources/ulysse-collin/`。**

### ✅ 生産者自身のサイト

🔴 **0 件。存在しない。**

### 🔴 生産者名を冠するドメインの実測（✅ ではない）

| URL | HTTP | サイズ | 内容 |
|---|---|---|---|
| 🔴 `http://ulysse-collin.com/` | 200 | 2,415 B | **Le Relais Internet のドメイン販売プレースホルダ（frameset → `relaisweb.lerelaisinternet.com/noweb.html`）** |
| 🔴 `http://ulysse-collin.fr/` → `http://www.ulysse-collin.fr/` | 200 | 19,149 B | **OVH `Site en construction`** |
| 🔴 `http://champagneulyssecollin.com/` → `www.` | 200 | 28,137 B | **OVH `Site en construction`** |
| 🔴🔴 `https://ulysse-colin.com/` | **451** | 17 B | 🔴 **`error code: 1026`（Cloudflare）** |
| 🔴🔴 `https://www.ulysse-colin.com/` → `/blocked` | 302→200 | 1,713 B | 🔴 **`Website Takedown Notice - Lovable Trust & Safety`。`x-robots-tag: noindex, nofollow`** |
| `https://www.ulysse-colin.com/robots.txt` | 200 | 160 B | `Allow: /`（Googlebot / Bingbot / Twitterbot / facebookexternalhit / `*`） |
| ❌ `https://www.champagne-collin.fr/` | 200 | 571,823 B | ❌ **`Champagne Thierry Collin Père et Fils`。Montagne de Reims の別事業者** |
| ❌ `https://olivier-collin.fr/` | — | — | **DNS 解決せず** |
| DNS | — | — | `ulysse-collin.com` A `194.206.126.204` / MX `smtp1,2.lerelaisinternet.com`；`ulysse-collin.fr` A `213.186.33.5`（OVH）/ MX `mx1-3.mail.ovh.net` |

### 📄 Internet Archive（**同一ドメインの旧状態の復元にのみ使用**）

| URL | 結果 |
|---|---|
| 📄 `web.archive.org/cdx/…?url=ulysse-collin.fr*` | **3 行（root / favicon / robots.txt）。`showNumPages` = 1** |
| 📄 `web.archive.org/cdx/…?url=champagneulyssecollin.com*` | **3 行。`showNumPages` = 1** |
| 📄 `web.archive.org/cdx/…?url=ulysse-collin.com*` | **3 行。`showNumPages` = 1。最古 `20130510123027`** |
| 📄 `web.archive.org/cdx/…?url=ulysse-colin.com*` | 🔴 **2 行のみ（`20240719005937` / `20250714135625`）** |
| 📄 `web/20210302201721/http://ulysse-collin.fr` | 200 / 20,116 B / `Bravo ! Votre domaine ulysse-collin.fr a bien été créé avec LWS !` |
| 📄 `web/20211127021825/http://champagneulyssecollin.com/` | 200 / 20,146 B / 同じ LWS ページ |
| 📄 `web/20130510123027/http://ulysse-collin.com` | 200 / 4,202 B / 同じ Le Relais Internet ページ |
| 📄 `web/20240719005937/https://www.ulysse-colin.com/` ／ `web/20250714135625/http://ulysse-colin.com/` | 200 / 1,735・1,751 B / **空。タイトル無し** |

🔴 **`CDX-45` に関する本 run の立場（明示する）: Internet Archive は**生産者自身のドメインの旧状態を復元する目的にのみ**使用した。ToS が複製を禁じる第三者サイトのアーカイブ層は 1 件も参照していない。したがって Batch 21（Rieussec）がアーカイブ層に大きく依存したのとも、もう 1 人の Batch 22 agent がアーカイブ層を全面的に見送ったのとも、**どちらとも異なる中間の運用**である。**本件では判断が容易だった —— アーカイブ対象が生産者本人のドメインしか無かったためである。一般規則としては未解決のまま Akio の裁定を待つ。**

### 🏛 公的登録簿・法令

| URL / クエリ | HTTP | 結果 |
|---|---|---|
| 🏛 `recherche-entreprises.api.gouv.fr/search?q=Collin%20Congy&code_postal=51270` | 200 | **`total_results: 4`**（Ulysse / Alain / René / Geneviève） |
| 🏛 `…?q=447623141&minimal=false` | 200 | 🔴 **全レコード。CJ `6598` / NAF `01.21Z` / gérant `COLLIN OLIVIER RAPHAEL`（1976-10）/ TVA `FR77447623141` / `est_bio false`** |
| 🏛 `…?q=%22ULYSSE%20COLLIN%22` | 200 | 7 件（うちワイン関連は 1 件） |
| 🏛 `…&limite_matching_etablissements=10&include=matching_etablissements` | 200 | 🔴 **établissement 2 件（`…0028` 現行 / `…0010` 2007-03-05 閉鎖）** |
| 🏛 `…?q=351338926` / `303621908` / `345361190` | 200 | 同村の他 Collin 3 者 |
| 🏛 `geo.api.gouv.fr/communes/51163` ／ `/epcis/200066850` | 200 | **Congy 人口 257 / 面積 1,756.92 ha / EPCI `CC des Paysages de la Champagne`** |
| 🏛 `opendata.agencebio.org/api/gouv/operateurs/?siret=44762314100028` | 200 | 🔴 **`nbTotal 0`** |
| 🏛 **陽性対照** `…?siret=38480928100015` | 200 | ✅ **`nbTotal 1`（`SA DU CHATEAU D'YQUEM` / Ecocert France / `numeroBio 175057`）** |
| 🏛 `…?nom=collin` ／ `…?nom=p%C3%A9ters`（アクセント対照） | 200 | `nbTotal 124` ／ `nbTotal 8`（**アクセント付きクエリも通る**） |
| 🏛 `static.data.gouv.fr/…/annuaire-des-exploitations-hve-juin-2025.csv` | 200 | **3,240,226 B。latin-1 で明示デコードし 25,330 行。Congy の Collin は 0 件** |
| 🏛 `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf` | 200 | 🔴 **928,728 B / PDF 25 頁 / md5 `c0d8200339c7f377e53f7558c2424ee1`。本文冒頭で `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTROLÉE « CHAMPAGNE »` を確認（`D-2026-08-08-03`）** |
| 🏛 `extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf` | 200 | **568,833 B / PDF 28 頁。本文で `« CHAMPAGNE »` を確認。**⚠️ **同じ AOC について頁数の違う PNO が 2 版存在する** |
| 🏛 `extranet.inao.gouv.fr/fichier/CDCPNOCoteauxChampenois20240911.pdf` | 200 | **727,815 B / PDF 18 頁。本文で `« COTEAUX CHAMPENOIS »` を確認** |
| 🏛 `extranet.inao.gouv.fr/fichier/PNOCDCAOCcoteauxchampenois.pdf` | 200 | **366,461 B / PDF 16 頁。本文で `« COTEAUX CHAMPENOIS »` を確認** |
| ⚠️ 🏛 `extranet.inao.gouv.fr/fichier/CDC-CoteauxChampenois.pdf`（推測 URL） | **200** | 🔴 **`content_type: text/html`・6,899 B。`file` は `HTML document text`。**`D-2026-08-08-03` の別型 —— 200 を返しながら PDF ですらない**。本文で弾いた** |
| 🏛 `eur-lex.europa.eu/legal-content/FR/TXT/HTML/?uri=CELEX:32019R0033` | 200 | **611,940 B。附属書 III A 部を逐語取得（`extra brut … entre 0 et 6 grammes par litre`）** |
| 🏛 `www.insee.fr/fr/statistiques/fichier/2028129/cj_septembre_2022.xls` | 200 | **38,400 B。実体を読んで `6598 = Exploitation agricole à responsabilité limitée` を確定** |

⚠️ **INAO の 4 本はいずれも `Procédure nationale d'opposition`（意見公募）版であり、本文に `Cette modification du cahier des charges ne saurait préjuger de la rédaction finale` と明記されている。**本書は「homologué された現行版そのもの」を取得できていない**。ただし引用した条項（grand cru / premier cru のコミューン列挙、36 か月、ラベル規定 XII-b / XII-h）はいずれも取り消し線・太字による改訂対象になっていない箇所である。**

### 🏢 業界機関（Comité Champagne ＝ 生産者本人ではない）

| URL | HTTP | 結果 |
|---|---|---|
| 🏢 `www.champagne.fr/robots.txt` | 200 | 2,418 B。`Disallow` は管理・検索・トラッキング系のみ |
| 🏢 `www.champagne.fr/sitemap.xml` ＋ `?page=1..3` | 200 | **10,743,060 B。URL 4,947 本を機械列挙** |
| 🔴 🏢 FR 版 `annuaire-caves-champagne/` | — | **540 件。`collin` は `champagne-charles-collin`（Aube）のみ。`congy` は 0 件** |
| 🏢 `…/approfondir/filiere-champagne/les-vignerons-champagne` | 200 | **`RM` の定義（`le Vigneron assure l'élaboration dans ses locaux de ses propres vins, avec des raisins issus de sa propre récolte, et qu'il les commercialise ensuite`）／`plus de 16 000` vignerons ／ `près de 90%` の畑を所有 ／ SGV は `plus de 99 %` を代表（1904 年創設）** |
| 🔴 🏢 `…/un-grand-vin-d-assemblage/le-vignoble-champenois` | 200 | 🔴 **地区は 4 つのみ。`34 300 hectares`（同頁に `34 200 ha` の別記）／ `319 communes, aussi appelées « crus »`** |
| 🏢 `…/deguster-le-champagne/types-de-Champagne/blanc-de-blancs` ／ `…/blancs-de-noirs` | 200 | **両定義を逐語取得（排他的）** |
| 🏢 `…/types-de-Champagne/champagne-millesime` | 200 | **`a minimum of 36 months in cellar and often much more`** |
| 🏢 `…/la-filiere-champagne-s-engage/objectif-100-certifie` | 200 | **VDC / HVE / bio / ISO 14001。`D'ici 2030 … 100% de ses exploitations` ／ `plus de 60% des surfaces` ／ VDC は `99 critères`（`59 critères … ambitions champenoises`）** |
| ⚠️ 🏢 `…/decouvrir-le-champagne/le-terroir-champenois` | 200 | **地区名の列挙なし（気候・土壌・地形の一般記述のみ）** |
| ⚠️ 🏢 `…/elaboration-du-champagne/l-habillage` | 200 | ⚠️ **義務表示の列挙に**職業番号（RM 等）が含まれていない**（`appellation Champagne, teneur en sucre, marque, titre alcoométrique, volume nominal, nom ou raison sociale de l'élaborateur, nom de sa commune et le nom "France"`）。**RM 番号の法的根拠は CDC XII-h 側にある** |

🏛 **職業番号の法的根拠（CDC 第 XII 章 h、逐語）: `Les étiquetages et documents commerciaux comportent les immatriculations prescrites par le Comité interprofessionnel du Vin de Champagne permettant d'identifier les opérateurs.`**
🔴 **すなわち「ラベルに CIVC の職業番号が刷られている」ことは法令で確定するが、**その番号の値**は本 run で取得できていない。**

### 🔒 到達できなかった公的経路

| URL | HTTP | 結果 |
|---|---|---|
| 🔒 `ttbonline.gov/colasonline/publicSearchColasBasic.do?action=search` | **200** | 🔒 **本文は bot challenge（`bobcmn` / `TSPD`）。`support ID is: 5964387807085465673`。CAPTCHA は解かず放棄** |
| ✅ **陽性対照** `https://www.ttb.gov/` | **200** | ✅ **118,521 B。`<title>Home | TTB: Alcohol and Tobacco Tax and Trade Bureau</title>`。challenge マーカー無し** |
| 🔒 `data.inpi.fr/search`（商標） | **403** | Cloudflare 系のブロック頁 |
| 🔒 `euipo.europa.eu/eSearch/api/…` | **000** | 接続リセット |
| 🔒 `www.tmdn.org/tmview/api/search/results` | **000** | 接続リセット |
| ⚠️ `opendata.agencebio.fr`（`.fr`） | **DNS 不可** | 正しいホストは `.org` |
| ⚠️ `annuaire-entreprises.data.gouv.fr/entreprise/447623141` | 200 | **SPA のため本文抽出不能。RNE API 側で代替済み** |

### 🚫 意図的に取得しなかった URL（`CDX-45` ／ 本プロジェクトの出典規則）

| URL 群 | 理由 |
|---|---|
| 🔴 **輸入業者・小売・専門メディア 9 URL**（`louisdressner.com/producers/ulysse collin` ／ `souverainewine.com/champagne-ulysse-collin` ／ `bowlerwine.com/producer/ulysse-collin` ／ `worldoffinewine.com/tasting-notes/ulysse-collin-champagne` ／ `fytwine.com/en/collections/ulysse-collin` ／ `callmewine.com/en/winery/collin-ulysse-B409.htm` ／ `barberry.io/producers/7e4259a0-…` ／ `moonimport.it/ulysse-collin-2` ／ `perrineswine.com/products/nv-champagne-ulysse-collin-les-maillons-blancs-de`） | 🔴 **輸入業者のマーケティング散文は事実を確定しない（Moncuit・`CDX-27`・Hubert Lamy・Pommery 先例）。**1 件も HTTP リクエストしていない**。**🔴 **実測コスト: この生産者では、ラベル写真・`RM` 番号・デゴルジュマン日・沿革年号のすべてがこの層にしか無い可能性が高い。すなわち `CDX-45` の保守運用が本ドシエを直接に薄くしている。Rieussec（153 頁中 21 頁）や Bollinger と違い、ここでは**代替経路が 1 本も存在しない**ため、コストは 100% である。** |
| 🔴 **`ulysse-colin.com` の内容（takedown 前の Lovable 生成頁）** | 🔴 **なりすましサイトであり、かつ現に takedown されている。存在と HTTP 状態のみ記録し、記述内容は 1 行も採用していない。** |
| 🔒 `ttbonline.gov` の残り全アクション | 🔒 **challenge 検出時点でこのホストへの追加リクエストを停止した。** |

---

## Confidence

reached_70: **NO**
estimated_completeness: **52%**
confidence: **Low-Medium**

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 **SIREN `447623141` / EARL（CJ 6598 を INSEE nomenclature の実体で確定）/ NAF 01.21Z / gérant Olivier Raphaël Collin（1976-10）/ établissement 2 件と移転日まで下りた。**🔴 **ドメイン 4 本を実測し、うち 3 本が 13 年間プレースホルダであること、1 本が takedown 済みのなりすましであることを archive つきで確定した。**「公式サイトが無い」を**証明**できている** |
| ⚠️ **Overview** | ⚠️ **Medium** | 🏛 **登録と法令だけで構成でき、嘘は 1 つも無い。**🔴 **しかし造り手の自己記述が 0 なので、「この造り手が何を目指しているか」は 1 行も書けていない** |
| 🔴 **History** | 🔴 **Low** | 🏛 **2003 / 2007 / 2008 の登録日しか無い。**🔴 **それ以前は完全な空白。第三者の年号（1812・1930 等）は出所が輸入業者と偽サイトなので採用していない。**正しく空白のままにした**が、薄いことに変わりはない** |
| 🔴 **Location** | 🔴 **Medium-High** | 🏛 **コミューン・EPCI・座標・面積・人口を公的地理で確定。**🔴 **grand cru 17 / premier cru 42 の列挙を逐語で読み、Congy が両方に無いことを確定した（卓上で最も効く事実）。**⚠️ **一方で `Côte de Sézanne` / `Coteaux du Petit Morin` はどちらも公式用語ではないと分かっただけで、Congy の正しい慣用区域名は**依然 unknown**。区画（lieu-dit）は完全に unknown** |
| 🔴 **Farming** | 🔴 **Medium-High（否定的事実として）** | 🏛 **Agence Bio 0 件（陽性対照 1 件）、HVE annuaire 25,330 行に不在（`CONGY` 2 件・`FARGUES` 13 件・アクセント行 8,502 件の 3 段対照つき）。**🔴 **`CDX-78` の機序を `grep -c ""` の失敗として再現した。**⚠️ **VDC は照会先が非公開のため「無い」と言えない。栽培の実務は 100% unknown** |
| 🔴 **Winemaking** | 🔴 **Low** | 🏛 **法定枠（36 か月・15 か月・残糖 10 g/L）しか書けない。**🔴 **造り手の実務は 1 行も無い。canonical の記述（樽・ソレラ・3 g/L・低 SO₂）は**すべて裏づけ 0** であり、そう明記した** |
| 🔴 **Style** | 🔴 **Low** | 🏛 **`Extra Brut = 0〜6 g/L`（EU 2019/33）と BdB / BdN の定義（Comité Champagne）だけ。**🔴 **官能記述は 1 語も書いていない。第三者スコアを使わないという規則の直接の帰結である** |
| 🔴 **Important Cuvées** | 🔴 **Medium-High** | 🔍 **OBP 1 行を canonical `collin-les-enfers-2014` に結び、evidence 3 行を 1 つずつ実測検証した。包含一意性は生産者内でも canonical 928 件全体でも成立する。**🔍 **`rank: null` が法令どおりであることを節内 45 行の対照で裏づけた。**⚠️ **ラベル実物を読んでいないので、`Les Enfers` が lieu-dit かキュヴェ名かは未決着** |
| 🔴 **Canonical Conflict** | 🔴 **High（escalation として）** | 🔴 **`Les Maillons` の BdB / BdN 二重登録を機関の定義で「排他」と示し、解決せずに 6 項目で上げた。**🔍 **collision と偶然の文字列一致（`Collingwood` / `Les Collinardins`）を分離した。工学的所見 4 件を番号を開かずに記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | 🔴 **芯 3 点はすべて法令・登録で保証されている。must-not-say は 11 項目で、うち ⑧（偽の「公式サイト」）は本 run で実測された固有の危険である。**🔴 **薄いドシエほど must-not-say が重要という原則どおり、本節が本ドシエで最も価値がある** |
| **総合** | 🔴 **Low-Medium — reached_70: NO（~52%）** | 🔴 **卓上で言えるのは「コニー村の一人の造り手（2003 年設立の EARL）」「グラン・クリュでもプルミエ・クリュでもない（法令で確認）」「2014 ヴィンテージなので最低 36 か月熟成」「Extra Brut は 0〜6 g/L」の 4 点である。**これらは全部裏づけがある**。**<br>🔴 **欠けているのは ① 造り手の言葉（0 行）、② 畑（面積・区画・品種）、③ 醸造の実務、④ 官能、⑤ 沿革、⑥ ラベル実物と `RM` 番号、⑦ `Les Maillons` の正体。**<br>🔴 **70% に届かない。ただしこれは**予告どおりの測定結果**である。Batch 21 の仮説「ドシエ品質を決めるのは有名さ・価格ではなく、代弁する機関があるか」に対し、Ulysse Collin は「有名で高価（$1,800）だが、代弁する機関が 1 つも無い」検体だった。**Comité Champagne は業界を代弁するが、この生産者を代弁しない**（annuaire 540 軒に不在）。結果は 52%。仮説と整合する。**<br>🔴 **不在は陽性で証明してある（ドメイン 4 本 ＋ archive ＋ Agence Bio 陽性対照 ＋ HVE 3 段対照 ＋ champagne.fr 4,947 URL の列挙）。水増しはしていない。** |

---

## Open Questions

1. 🔴 **【物理ラベル・タスク／最優先】ボトルの `RM` 番号と、`Les Enfers` の刷られ方。**
   🏛 **CDC XII-h により、ラベルには必ず CIVC の職業番号が刷られている。`RM-xxxxx` なら récoltant-manipulant、`NM-` なら négociant-manipulant である。**
   🔴 **店に現物があるなら、裏ラベルを 1 枚撮るだけで ①職業区分 ②ドザージュ実数（刷られていれば）③デゴルジュマン日 ④`Les Enfers` が `lieu-dit` の書式で刷られているか（CDC XII-b の条件つき表示）が一挙に決まる。**
   🔴 **本 run が到達できなかった情報の大半が、この 1 枚で埋まる。**

2. 🔴 **`Les Maillons` は Blanc de Blancs か Blanc de Noirs か、それとも両方実在するのか。**
   🔍 **canonical は 2 レコードを持ち、機関の定義上これは排他的である。**
   🔴 **決着には造り手の資料か COLA が要る。どちらも本 run では取れていない。**
   ⚠️ **OBP には載っていないので営業上の緊急性は無いが、canonical の健全性の問題として残る。**

3. ❓ **Congy はどの慣用区域に属するのか。**
   🏢 **Comité Champagne は 4 地区しか挙げず、Congy はどれにも明示的に属さない。**
   🏛 **INAO は `la Côte du Sézannais` を地形説明として 1 度書くのみ。`Coteaux du Petit Morin` はどちらにも無い。**
   ❓ **「Congy がどこに属するか」を述べる公的文書に到達していない。canonical 内でも A. Bergère は `Vallée du Petit Morin`、Ulysse Collin は `Côte de Sézanne` と、同じ村を 2 通りに書いている。**

4. ⚠️ **TTB COLA の再試行。**
   🔴 **本 run は challenge で停止した（`support ID is: 5964387807085465673`）。`D-2026-08-08-07` により、この結果は本 session 限りであり、次の run に継承してはならない。**
   🔴 **COLA が開けば、US 輸入されているキュヴェのラベル画像から `RM` 番号・ドザージュ・BdB/BdN の別が一挙に取れる可能性が高い。**⚠️ **その際は Batch 22 で報告された「同一 session 内でラベル画像エンドポイントが**前のリクエストの画像**を返す」事故に注意し、画像 1 枚ごとに新しい session を張り、チェックサムを取ること。**

5. ⚠️ **商標登録簿への到達経路。**
   🔒 **`data.inpi.fr`（403）、EUIPO（接続リセット）、TMview（接続リセット）がすべて塞がった。**
   ⚠️ **`Les Enfers` / `Les Maillons` / `Ulysse Collin` が登録商標なら、出願人名義（SIREN 一致）でキュヴェ名を公的に確定できる。代替経路（INPI の一括オープンデータ、BOPI）は本 run では試していない。**

6. 🔴 **【運用の問い】この生産者について、スタッフが検索したときに最初に当たるのが偽サイトである、という状態をどう扱うか。**
   🔴 **`ulysse-colin.com` は現在 takedown されているが、同種のものが再び建つのを止める手段は THÉSEUS 側に無い。**
   🔴 **「代弁する機関を持たない造り手」ほど、この種の空白を埋める偽情報が発生しやすい、という一般則が成り立つかどうかは、他の sub-bar 生産者でも確認する価値がある。**§Staff Notes ⚠️ ⑧
