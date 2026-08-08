# Château Rieussec

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Château Rieussec"` のレコードは 0 件である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **親会社が現に公開している造り手署名層**（`lafite.com/domaines/rieussec/…`。⚠️ **Rieussec 自身のドメインは存在しない** → §Identity）
> `📄` **同一ドメインの旧サイトを Internet Archive から復元したもの**（`lafite.com/eng/Bordeaux-Estates/Chateau-Rieussec/…`。`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Sauternes cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ Conseil des Grands Crus Classés en 1855）
> `🏢` **親会社（DBR Lafite）が発行者として公開しているもの**
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:aaeac4458c` ＝ inventory line 714）
>
> ---
>
> 🔴 **① 本件の canonical 上の形は「どこにも無い」である（`unreachable` でも `matcher 側だけ有る` でもない）。**
> 🔍 **canonical 928 件を全文走査した。`rieussec` に当たるのは 2 件だけで、いずれも `producer == "Bordeaux"` の `bordeaux-vintage-<年>-guide` レコードである。**
> 🔴 **ただしオーケストレーターの前提は半分外れている —— 当たっている場所は `subregion` の地域列挙ではない。**
> 🔴 **`bordeaux-vintage-1975-guide` の `obp_note` / `obp_note_en`（`甘口：Climens / Coutet / Fargues / Raymond-Lafon / Rieussec / Yquem`）と、`bordeaux-vintage-1988-guide` の `description_en`（`Yquem, Climens, Rieussec, Suduiraut, Raymond-Lafon produced some of the greatest sweet wines ever made`）という、第三者評言の散文の中である。**
> 🔴 **すなわち canonical は Rieussec を「名前としては 2 度書いている」が「生産者としては 1 度も持っていない」。これは衝突ではなく collision であり、§Canonical Conflict で hit と分けて記録する。**
> 🔴 **さらに matcher 側も空である。`research/out/t-01/mapping.json` で非空 `canonical` を持つ 434 行が参照する `producer:` id は 112 種あり、その中に Rieussec は無い。line 714 の `canonical` は `{}` である。**
> → 🔴 **Batch 21 の William Fèvre 型（matcher 側に producer id があり canonical に対応物が無い）とは**別の形**である。本件は **absent everywhere**。
>
> 🔴 **② `_parts.label = null` は `absent` である。ラベルで決着した。**
> 🔴 **決め手はシャトー自身のラベル・テンプレートである。`Carmes de Rieussec` のボトル画像（📄 `lafite.com/wp-content/uploads/2013/12/6_Carmes-de-Rieussec.png`、163×572 PNG、実体取得済み）を実際に読んだ。刷られているのは上から `CARMES DE RIEUSSEC` → 王冠 → `SAUTERNES` → `MIS EN BOUTEILLE A LA PROPRIÉTÉ` の 4 要素だけで、**キュヴェ行は存在しない**。**
> 🔴 **`« R » de Rieussec` のラベル（📄 同 `8_R-de-Rieussec.png`、実体取得済み）も `R` → `RIEUSSEC` → `BORDEAUX BLANC SEC` の 3 要素で、やはりキュヴェ行が無い。**
> 🔴 **すなわちこのシャトーのラベル書式は「ワインの固有名＋アペラシオン」の 2 段であり、キュヴェを刷る欄が設計上存在しない。グラン・ヴァンにキュヴェ名は無い。→ `absent`。**
> 🔴 **メニュー側の対照も取れている。`FRANCE | WHITE > BORDEAUX` 節の 9 行（Cos d'Estournel 2・D'Yquem 6・Rieussec 1）は**全行 `product_name == ""`** である。一方すぐ次の節（Ganevat、line 719–721）は `Les Grands Teppes` / `Les Varrons` / `Les Survivants` を現に刷っている。転記経路はキュヴェを運べる。運ぶものが無かっただけである。**
> → 🔴 **`unprinted`（キュヴェが在るのに刷られなかった）でも `section_carried`（`source_section` に逃げている）でもない。名前から推論したのではなく、造り手のラベル 2 枚とメニュー節内 9 行の対照で決めた。**
>
> 🔴 **③ ただし別の欠陥が 1 つ残る —— `producer` 欄が「生産者」と「ワインの固有名」を兼ねている。**
> 🔴 **ボルドーではワインの固有名がシャトー名そのものなので、メニューはそれを `producer_heading` に入れ、ワイン欄にアペラシオンを入れた。結果として `Rieussec` + `Sauternes` + `2020` という行は、**`Château Rieussec` と `Carmes de Rieussec` のどちらとも整合してしまう**（Carmes も AOC Sauternes であり、ラベルは `CARMES DE RIEUSSEC / SAUTERNES` である）。**
> 🔴 **これは Batch 21 で提案された第 5 型 `overloaded`（法定表示がラベル欄に融合＝Zind-Humbrecht）の**鏡像**である。あちらは label 欄が過積載、こちらは **producer 欄が過積載** である。仮称 `producer_carried` として形だけ記述し、番号は開かない。** → §Canonical Conflict ③
>
> 🔴 **④ 認証は 3 つあり、そのどれも 2020 年産のこのボトルには届かない（`CDX-76`）。**
> 🏛 **Agence Bio: `numeroBio 27675` / Ecocert France / `ENGAGEE` / `datePremierEngagement 2021-08-13`。**
> 🏛 **HVE 公式 annuaire（25,445 行）: `SAS CHÂTEAU RIEUSSEC / 34 Route de Villandraut / 33210 / FARGUES DE LANGON / VITICULTURE`、**認証日 `10/07/2024`**。**
> 🏢 **B Corp: `Rieussec joined the B Corp community in December 2023.`**
> 🔴 **2020 年の収穫（9〜11 月）は 3 つすべてより前である。したがって「オーガニック」「HVE」「B Corp」を 2020 のボトルの属性として言ってはならない。** → §Staff Notes ⚠️ ①
>
> 🔴 **⑤ 2020 ヴィンテージの造り手数値は、現行にも過去にも存在しない。代用しない。**
> ✅ **現行 `lafite.com` の Rieussec 頁は 6 URL（EN）で、ヴィンテージ頁もフィッシュ PDF も 0 件。`domaine-sitemap.xml` 全 534 URL のうち `rieussec` を含むのは 21（4 言語）。**
> 📄 **旧サイトには per-vintage 頁が実在した —— グラン・ヴァン `1996–2010`、Carmes `2002–2011`、R `1999–2012`。**🔴 **2020 は無い。**
> 🔴 **すなわち「DBR 買収でデータが痩せた」のではない（買収は 1984 年で、per-vintage 公開はその後 20 年以上続いた）。**痩せたのは 2023 年のサイト刷新である。** → §Open Questions 3
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で challenge に遭遇した。停止した。** → §Sources
> ⚠️ **② `lafite.com` は `robots.txt` が全許可（`Disallow:` 空）だが、Akamai が非ブラウザ UA を 403 で拒否する。`robots.txt` 自体すら curl では読めない。取得はすべて WebFetch 経由に限定し、UA 偽装による突破は行っていない。** → §Sources
> ⚠️ **③ 2020 の分析値・収穫日・セパージュはどこからも取れていない。近接ヴィンテージの値を代入していない。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Rieussec`**（`producer_heading` / `producer_or_brand`）＋ `classification_text: "Sauternes"` ＋ `vintage_text: "2020"` ＋ `ignored_trailing_numeric: "430"`。**`product_name` は空文字列** |
| **公式表記** | ✅ 🏢 **`Château Rieussec`**（`lafite.com/domaines/rieussec/`） |
| 🔴 **ラベル実物の文字列** | 🔴 📄 **グラン・ヴァン画像は取得できず（404）。ただし同一テンプレートの 2 本は取得済み:**<br>📄 **`CARMES DE RIEUSSEC` ／ 王冠 ／ `SAUTERNES` ／ `MIS EN BOUTEILLE A LA PROPRIÉTÉ`**<br>📄 **`R` ／ `RIEUSSEC` ／ `BORDEAUX BLANC SEC`**<br>🔴 **どちらにもキュヴェ行が無い。R は `Château` を冠さず `RIEUSSEC` と刷る** |
| 🔴 **法人（🏛 公的登録）** | 🏛 **`SOCIETE DU CHATEAU RIEUSSEC` ／ SIREN `471204503` ／ `nature_juridique 5710`（SAS）／ TVA `FR26471204503`**<br>🏛 **siège SIRET `47120450300042`（`40-50 40 COURS DU MEDOC 33300 BORDEAUX`、`date_creation 2021-07-01`）／ NAF `01.21Z`（naf25 `01.21Y`）／ `etat_administratif: A`**<br>🏛 **`nombre_etablissements: 4`（開設中 3）／ `tranche_effectif_salarie: 12`（2023 年基準）／ `liste_idcc: ["9331"]` ／ `est_bio: true`**<br>🏛 **`finances 2018`: `ca 4 481 742` / `resultat_net 2 291 704`**<br>⚠️ **`date_creation: 1900-01-01` は INSEE の既定値であり、設立年として扱わない** |
| 🔴 **生産の実体（SIRET 粒度）** | 🔴 🏛 **SIRET `47120450300018` ／ `33210 FARGUES` ／ `liste_id_bio: [27675]`**<br>🏛 **Agence Bio 側の住所 2 件 = `34 ROUTE DE VILLANDRAUT`（Lieux d'activité）／ `IMP THIBAUT`（Siège social）、いずれも `33210 FARGUES`、`codeCommune 33164`**<br>🔴 **すなわち登記上の siège はボルドー市内（親会社と同一住所）で、栽培・醸造は Fargues の別 SIRET にある。層を混ぜないこと** |
| 🔴 **役員（🏛 登録）** | 🏛 **`DBR (LAFITE) DOMAINES & CHATEAUX`（SIREN `805105194`）— `Président de SAS`**<br>🏛 **`ERNST & YOUNG AUDIT`（SIREN `344366315`）— Commissaire aux comptes titulaire**<br>🏛 **Agence Bio の `gerant` 欄は `JEAN DE ROQUEFEUIL`** ⚠️ **企業登録の `dirigeants` には現れない（Agence Bio 側の申告値）** |
| **ドメイン** | 🔴 **Rieussec 自身のドメインは存在しない。**§同名別事業者を参照 |
| **canonical id** | 🔴 **0 件**（§Canonical Conflict） |
| **store 層 shell** | 🔍 **`rs:pro:527def173476a878`（producer）／ `rs:pro:266bbd0a999dbc17`（product）／ `rs:rel:38fae60b47178fe8`（release）の 3 段。3 者とも `canonical: {}`、`identity_basis: source_exact`、`source_lines` は 714 の 1 本のみ** |

### 🔴 🏢 所有連鎖 —— **登録で 3 階層まで閉じた。ただし「議決権」ではなく「代表者」の連鎖である**

🏛 **`recherche-entreprises.api.gouv.fr` の `dirigeants` を 3 回引いて連結した:**

| 階層 | 🏛 SIREN | 名称 | 法形態・住所 | 上位との関係 |
|---|---|---|---|---|
| **① 瓶詰め主体** | 🔴 **471204503** | **SOCIETE DU CHATEAU RIEUSSEC** | **SAS（5710）／ 40-50 cours du Médoc 33300 Bordeaux** | — |
| **② 中間持株** | 🔴 **805105194** | **DBR (LAFITE) DOMAINES & CHATEAUX** | **NAF 64.20Z（持株会社）／ 同住所 ／ `date_creation 2014-09-24`** | 🏛 **① の `Président de SAS`** |
| **③ グループ本体** | 🔴 **308382928** | **DOMAINES BARONS DE ROTHSCHILD (LAFITE)** | **NAF 64.20Z ／ 同住所 ／ `date_creation 1974-01-01`** | 🏛 **② の `Président de SAS`** |
| **④ 個人** | — | 🏛 **`CARACCIOLO DI FORINO DE ROTHSCHILD (DE ROTHSCHILD) ANNA SASKIA ESTHER MARIA` — `Gérant`** | — | 🏛 **③ の Gérant。監査役会議長は `ZINSOU-DERLIN LIONEL`** |

🏢 **③ の自称（`lafite.com` mentions légales）: `Les Domaines Barons de Rothschild (Lafite), Société en commandite par actions`、資本 `12.100.320 €`、`308 382 928-RCS Bordeaux`、`40-50 cours du Médoc-33 300 Bordeaux`、ホスト `CIS-Valley`。**
🔴 **自称 RCS `308 382 928` と 🏛 登録 SIREN `308382928` が完全一致した。`D-2026-08-05-09` のサイト真正性チェックは通っている（ただし通ったのは**親会社サイト**の真正性であって、Rieussec 独自サイトのそれではない）。**

⚠️ 🔴 **ここから先は言えない —— フランスの登録は株主・議決権を公表しない。**
⚠️ **上表が確立するのは「① の代表者が ②、② の代表者が ③ である」という代表権の連鎖だけである。持分比率は **unconfirmed**。Bollinger の先例に従い、推定しない。**
🏢 **所有そのものは親会社の自称で取る: ✅ 🏢 `Rieussec became part of the Domaines Barons de Rothschild Lafite family in 1984`（`lafite.com/domaines/rieussec/read/`、取得 2026-08-08）。**
📄 **旧サイトも `Château Rieussec` を `Bordeaux Estates` の 1 つとして列挙している（取得 2026-08-08、キャプチャ 2009-06-21）。**

### ⚠️ 🔴 同名・近名の別事業者（`CDX-43`）—— **`Rieussec` は姓であり、地名であり、コミューン名であり、そして別の生産者名でもある**

🏛 **企業登録を `Rieussec` で引くと `total_results: 767`。NAF `01.21Z`（ブドウ栽培）に絞ってなお 21 件。ジロンド県はそのうち 1 件だけである。**

| 🏛 SIREN | 名称 | 住所 | 判定 |
|---|---|---|---|
| 🔴 **471204503** | 🔴 **SOCIETE DU CHATEAU RIEUSSEC** | **40-50 cours du Médoc 33300 BORDEAUX（生産は 33210 FARGUES）** | 🔴 **本ドシエの対象。ジロンド唯一** |
| 🔴 **818971368** | 🔴 **DOMAINE RIEUSSEC** | 🔴 **3 ROUTE DE NOTRE DAME 34210 LA LIVINIÈRE** | 🔴 **エロー県ミネルヴォワの別の生産者。NAF 01.21Z・活動中。**🔴 **しかも HVE 認証を持つ（後述）** |
| ❌ **337541874** | **MARIE-HÉLÈNE DELTORT** | **DOMAINE DE RIEUSSEC 34150 GIGNAC** | ❌ **エロー県。同名の「Domaine de Rieussec」** |
| ❌ **450493259 / 793491267 / 428389647 / 430865709 / 412413072 / 510020985 / 412416414 ほか** | **GÉRARD / DAMIEN / SERGE / MARIA / MICHEL / GUILLAUME / JACQUES RIEUSSEC** | **34210 FÉLINES-MINERVOIS ／ 34210 LA LIVINIÈRE** | ❌ **ミネルヴォワの `Rieussec` 姓のブドウ栽培者群（01.21Z）** |
| ❌ **213402282** | **COMMUNE DE RIEUSSEC** | **HÔTEL DE VILLE 34220 RIEUSSEC** | ❌ **エロー県のコミューン `Rieussec`（自治体）** |
| ❌ **318457553** | **CEGI CIE ETUDES & GEST INDUSTR** | **CHATEAU RIEUSSEC 33210 FARGUES** | ⚠️ **同一住所だが NAF 77.09・`etat_administratif: C`（廃止）。ワインではない** |

🔴 **ドメインの罠は現に開いていた（`CDX-43` の「ドメインは生産者鍵ではない」の直撃例）:**

| ドメイン | 実体 | 根拠 |
|---|---|---|
| 🔴 ❌ **`rieussec.fr`** | 🔴 **エロー県コミューン `Rieussec (34220)` の役場公式サイト** | **`301 → https://www.rieussec.fr/`、WordPress。本文 `Site officiel de la mairie de Rieussec (34220)`（取得 2026-08-08）** |
| ❌ **`rieussec.com`** | **GoDaddy のプレースホルダ（`Launching Soon`）** | **`Server: DPS/2.0.0-beta`、CSP に `godaddy.com`。実体無し** |
| ❌ **`chateau-rieussec.com` / `chateau-rieussec.fr`** | **DNS 解決せず** | **Wayback CDX も各 3 行のみ。サイトが存在したことがない** |

→ 🔴 **すなわち Rieussec は「サイトを畳んだ生産者」ではなく「**自分のサイトを一度も持たなかった生産者**」である。公開はすべて親会社ドメイン `lafite.com` の下で行われてきた。**

---

## Overview

✅ 🏢 **Château Rieussec は AOC Sauternes の 5 コミューンのうち Fargues（ジロンド県 33210）に本拠を置く単一のシャトーであり、1855 年格付けでソーテルヌの Premier Cru に置かれた 11 軒の 1 つである。1984 年以来 Domaines Barons de Rothschild (Lafite) の所有下にある。**

✅ 🏢 **造り手（親会社）が自ら要点として書くもの:**

- ✅ **`Rieussec is one of the most important vineyards of this appellation. It extends over 85 hectares at the junction of Fargues and Sauternes, adjacent to Château d'Yquem.`**
- ✅ **`Its sandy gravel (80%) and clay (20%) soils have been coveted by many owners since its creation.`**
- ✅ **`Harvesting takes place from September to November, over a period of 6 to 8 weeks, with several successive selections`**
- ✅ **`In addition, 100% of the Rieussec vineyard is grassed over.`**
- ✅ **`It is said here that one vine produces one glass of wine.`**
- ✅ **`Rieussec joined the B Corp community in December 2023.`**

📄 **旧サイトの同じ位置の記述（2009 年キャプチャ）は、数字が違う:**
📄 **`The Château Rieussec vineyard extends from the border of Fargues and Sauternes, adjacent to Château d'Yquem on the east. The vineyard covers 92 hectares of gravel interspersed with lime.`**
📄 **`The traditional reference is that a single vine should produce a bottle of wine. Here, though, a single vine produces about a glass of wine!`**

⚠️ 🔴 **面積は造り手の内部で 2 通りある（📄 `92 ha` ／ ✅ `85 ha`）。土壌の言い方も 2 通りある（📄 `gravel interspersed with lime` ／ ✅ `sandy gravel (80%) and clay (20%)`）。`CDX-30`（造り手のドメインは単一の真実源ではない）が本件でも成立する。どちらか 1 つに丸めない。** → §Open Questions 2

🔍 **THÉSEUS における状態は「完全な不在」である。canonical は Rieussec を生産者として持たず、matcher も producer id を持たない。canonical で `subregion == "Sauternes"` のレコードは 9 件あるが、9 件すべてが Château d'Yquem である。すなわち canonical のソーテルヌ表現は 1 生産者しかない。**

---

## History

⚠️ 🔴 **本節は薄い。造り手（親会社）が公開している沿革が短く、Rieussec 単体の年表頁が現行サイトに存在しないためである。第三者の歴史記述は採用していない（Wikipedia は使用していない）。**

- 📄 **18 世紀 —— Langon のカルメル会修道士が Rieussec を所有していた。**📄 **`Carmes de Rieussec's name is a reference to the Carmelite monks in Langon, who owned the Rieussec estate in the 18th century.`**（旧サイト Carmes 頁）
- 📄 **1855 年 —— ボルドーワインの格付け。**🏛 **AOC の cahier des charges 自身がこれを記述する（下記 §Location）。**
- 📄 **1868 年 —— `As early as 1868, Charles Cocks remarked that "Beyond any of the others, Rieussec produces…`**（旧サイト。⚠️ **引用が途中で切れており、続きは archive 側にも無い**）
- 🔴 ✅ 🏢 **1984 年 —— DBR Lafite が取得。**✅ **`Rieussec became part of the Domaines Barons de Rothschild Lafite family in 1984`**
  🔍 **THÉSEUS 内の別ドシエ（`research/producers/chateau-lafite-rothschild.md`）も同じ 1984 年を、DBR の年表由来として記録している（`Château Paradis Casseuil（Entre-deux-Mers）／ Château Rieussec（Sauternes）取得`）。**
- 🏛 **2014-09-24 —— 中間持株会社 `DBR (LAFITE) DOMAINES & CHATEAUX`（805105194）設立。**
- 🏛 **2021-07-01 —— `SOCIETE DU CHATEAU RIEUSSEC` の siège がボルドー市 40-50 cours du Médoc（＝親会社と同一住所）に置かれた日付。**⚠️ **これは「移転」を意味するとは限らない（établissement の `date_creation` である）。断定しない。**
- 🏛 **2021-08-13 —— Agence Bio への `datePremierEngagement`。**
- ✅ 🏢 **2023 年 12 月 —— B Corp コミュニティに参加。**
- 🏛 **2024-07-10 —— HVE 公式 annuaire の認証日。**

⚠️ **`founded_year` に相当する年を造り手は 1 つも明示していない。canonical に該当レコードが無いため矛盾も生じていない。**

⚠️ 🔴 **経営陣は資料の時期で違う。**
📄 **旧サイト（2009）: `The estate is managed by Charles Chevallier, Technical Director of the Domaines, together with Frédéric Magniez, Estate Manager.`**
✅ 🏢 **現行（2024 年更新の Taste 頁）: `Olivier Trégoat, Technical Director`。**
🏛 **UGCB（Union des Grands Crus de Bordeaux、機関発行者）: Technical Director `Olivier Tregoat` / Estate Manager `Mathieu Crosnier`。**
⚠️ **2020 年当時の担当者を述べる一次資料には到達していない。** → §Open Questions 4

---

## Location

### 🏛 AOC Sauternes の cahier des charges —— **2 段チェック（`D-2026-08-08-03`）を実施した。1 本は別 AOC だった**

🔴 **BO-AGRI の候補 4 件をすべて落として `file` → 本文の AOC 名 → md5 の順に検分した。結果:**

| ファイル | `file` の判定 | 🔴 **本文冒頭の AOC 名** | md5 | 採否 |
|---|---|---|---|---|
| 🔴 **`document_administratif-1d1c41fa-…`** | **PDF 1.5・12 頁・453 059 B** | 🔴 **`Cahier des charges de l'appellation d'origine contrôlée « SAUTERNES »`／`Homologué par arrêté du 12 octobre 2021`／`publié au JORF du 20 octobre 2021`／`Publié au BO du MAA le 21 octobre 2021`** | **`5ce74d76c6a60014ac88cf7c6032c06b`** | 🔴 **採用** |
| 🔴 ❌ **`document_administratif-496a5541-…`** | **PDF 1.5・14 頁・453 033 B** | 🔴 **`Cahier des charges de l'appellation d'origine contrôlée « BARSAC »`** | **`4fb2b3785694ddaefe5e9043d56169c0`** | 🔴 ❌ **別 AOC。不採用** |
| ⚠️ **`document_administratif-4bc14035-…`** | **PDF 1.4・11 頁** | **`« SAUTERNES »`／`Publié au BO-AGRI le 26 juin 2014`** | **`594024e91305e6ce68c1c5d5c8851176`** | ⚠️ **旧版。参考のみ** |
| ⚠️ **`document_administratif-022008ae-…`** | **PDF 1.4・12 頁** | **`« SAUTERNES »`／`Publié au BO-AGRI le 4 août 2016`／`homologué par décret n° 2011-1820 du 7 décembre 2011`** | **`f9737464715ebca3e30085273f4ae601`** | ⚠️ **旧版。参考のみ** |
| 🔴 ❌ **`extranet.inao.gouv.fr/fichier/CDC-Sauternes.pdf`（URL 推測）** | 🔴 **HTTP 200 だが `file` は `HTML document text`（6 891 B）** | — | **`178ece84d7cb899022865ccd28d6863c`** | 🔴 ❌ **PDF ではない。罠 (a) の再現** |

🔴 **注目すべき点 —— Sauternes 版（453 059 B）と Barsac 版（453 033 B）はサイズが 26 バイトしか違わない。`file` は両方とも「PDF 1.5」を返す。頁数（12 対 14）と本文の AOC 名でしか区別できない。**`D-2026-08-08-03` が要求する「本文で AOC 名を読む」を省いていたら、本ドシエは Barsac の規定を Sauternes として書いていた。**

### 🏛 採用版（2021-10-12 homologué）の、このボトルに効く規定

| 項目 | 🏛 CDC の規定（原文） |
|---|---|
| **初回承認** | **`initialement reconnue par le décret du 30 septembre 1936`** |
| **色・タイプ** | **`L'appellation d'origine contrôlée « Sauternes » est réservée aux vins tranquilles blancs.`** |
| 🔴 **コミューン（5 つ・全列挙）** | 🔴 **`Barsac, Bommes, Fargues, Preignac et Sauternes`**（`code officiel géographique en date du 19 mars 2021`、ジロンド県） |
| **近接地域（醸造・熟成の例外）** | **`Budos, Cadillac, Cérons, Escoussans, Gabarnac, Illats, Ladaux, Langon, Mazères, Monprimblanc, Omet, Pujols-sur-Ciron et Sainte-Croix-du-Mont`** |
| **区画界定** | **INAO 全国委員会 `19 février 1986` / `30 mai 2007` / `5 novembre 2015`** |
| 🔴 **品種** | 🔴 **`muscadelle B, sauvignon B, sauvignon gris G, sémillon B`**（この 4 つのみ） |
| **植栽密度** | **最低 `6500 pieds/ha`、株間 `≥ 0,80 m`、畝間 `≤ 1,90 m`** |
| **最大負荷** | **`8 000 kg/ha` かつ `12 grappes par pied maximum`** |
| 🔴 **栽培上の禁止** | 🔴 **`Toute application de produit phytosanitaire à action anti-botrytis spécifique est interdite.`**／**`Le désherbage chimique total des parcelles est interdit.`**／**IFT の算出・記録義務** |
| 🔴 **収穫** | 🔴 **`Les vins proviennent de raisins récoltés à surmaturité (présence de pourriture noble).`**<br>🔴 **`Les vins sont issus de raisins récoltés manuellement par tries successives.`** |
| 🔴 **最低果汁糖度** | 🔴 **`Ne peuvent être considérés comme étant à bonne maturité les raisins présentant une richesse en sucre inférieure à 221 grammes par litre de moût`** |
| 🔴 **最低自然アルコール** | 🔴 **`titre alcoométrique volumique naturel minimum de 15 %`** |
| 🔴 **最低実アルコール** | 🔴 **`titre alcoométrique volumique acquis minimum de 12 %`** |
| **収量** | **`25 hl/ha`／`rendement butoir 28 hl/ha`** |
| 🔴 **残糖（瓶詰め時）** | 🔴 **`Tout lot de vin commercialisé (en vrac) ou conditionné présente une teneur en sucres fermentescibles (glucose et fructose) supérieure ou égale à 45 grammes par litre.`** |
| **揮発酸** | **`≤ 25 meq/L`（酢酸換算 1,5 g/L）** |
| 🔴 **coefficient K** | 🔴 **`Il ne peut être revendiqué pour les vins produits sur une même superficie déterminée de vignes en production que les appellations d'origine contrôlées « Sauternes » et « Bordeaux ».`** |
| **禁止機材** | **`foulo-benne`／`égouttoir dynamique`／直径 400 mm 未満のスクリューを持つ連続式圧搾機** |
| **熟成・出荷** | **収穫翌年 `15 juin` まで最低熟成／`30 juin` 以降に消費者向け出荷** |
| 🔴 **表示（XII 章）** | 🔴 **義務は AOC 名の記載のみ。任意で認められる追加表示は `Vin de Bordeaux` / `Grand Vin de Bordeaux` の「より大きい地理的単位」だけで、その文字寸法は AOC 名の 2/3 以下に制限される。**🔴 **1855 年格付けの階級表示に関する規定は 1 文も無い** |

### 🔴 Fargues は Sauternes の 5 コミューンの 1 つである —— **法令テキストで確認済み**

🔴 🏛 **上表のとおり、cahier des charges は `Barsac, Bommes, Fargues, Preignac et Sauternes` を全列挙している。Fargues はその 1 つである。**
🏛 **Rieussec の生産 SIRET `47120450300018` の Agence Bio 住所は `33210 FARGUES`（`codeCommune 33164`）であり、列挙の内側にある。**
→ 🔴 **したがってメニューの `Sauternes` は、Fargues 産のこのワインについて**法的に完全なアペラシオン名**である。「Fargues なのに Sauternes と刷るのは誤りではないか」という疑いは、法令で消えた。**
⚠️ **なお `Château de Fargues` は同一コミューンの**別の生産者**である（🏛 `SCEA DU CHATEAU DE FARGUES` / SIREN `809264807` / `LIEU DIT CHATEAU DE FARGUES 33210 FARGUES`）。コミューン名とシャトー名を混同しないこと。** → §Staff Notes ⚠️ ⑤

### 🔴 🏛 1855 年格付け —— **法令テキストと格付け機関の両方で取れた**

🔴 🏛 **(a) AOC の cahier des charges 自身が §X（zone との関連）で 1855 年格付けを記述している:**
🏛 **`Ce succès se traduit par le classement des vins de Bordeaux de 1855, par les courtiers de la place, pour l'Exposition Universelle à l'initiative de l'empereur Napoléon III. On y dénombre 27 crus classés, seuls vins blancs de Gironde promus dans ce classement.`**
🔴 🏛 **`Le classement des vins de Bordeaux de 1855, avec le seul « premier cru supérieur » décerné au château d'Yquem, 11 premiers crus et 15 seconds crus à Sauternes, reconnaissait très largement la suprématie de cette appellation en Gironde.`**

🔴 **(b) 格付け機関の公式一覧（`gcc-1855.fr`、Conseil des Grands Crus Classés en 1855 (Médoc & Sauternes)、`1, cours du 30 Juillet, 33000 Bordeaux`）:**

🔴 🏛 **該当行 = `Château RIEUSSEC ／ Premier Cru ／ Appellation Sauternes`。**

🏛 **同一覧の Sauternes/Barsac 部分（実測）:**

| 階級 | 軒数 | 内訳 |
|---|---|---|
| **Premier Cru Supérieur** | **1** | **d'YQUEM（Sauternes）** |
| 🔴 **Premier Cru** | 🔴 **11** | **LA TOUR BLANCHE / LAFAURIE-PEYRAGUEY / Clos HAUT-PEYRAGUEY / de RAYNE-VIGNEAU / SUDUIRAUT / GUIRAUD / 🔴 RIEUSSEC / RABAUD-PROMIS / SIGALAS-RABAUD（以上 Sauternes 9）＋ COUTET / CLIMENS（Barsac 2）** |
| **Second Cru** | **15** | **d'ARCHE / FILHOT / de MALLE / ROMER / ROMER-DU-HAYOT / LAMOTHE / LAMOTHE-GUIGNARD（Sauternes 7）＋ de MYRAT / DOISY DAËNE / DOISY-DUBROCA / DOISY-VEDRINES / BROUSTET / NAIRAC / CAILLOU / SUAU（Barsac 8）** |
| | **計 27** | |

🔴 **これは THÉSEUS 内の未決着を 1 つ閉じる —— `research/producers/chateau-d-yquem.md` の Open Question 7（ソーテルヌの 2 級は 12 か 15 か。造り手の旧サイトが `twelve seconds` と書いていた）について、🏛 **AOC の法令テキスト自身が `15 seconds crus` と書いている**。法令＋格付け機関の 2 系統が 15 で一致する。** → §Canonical Conflict ④

### 🔴 メニューは階級を刷っていない。それは「不完全」であって「誤り」ではない

🔴 **OBP の当該行が刷るのは `Rieussec` / `Sauternes` / `2020` / `430` の 4 要素だけで、`Premier Cru` はどこにも無い。**
🔴 **しかし 🏛 cahier des charges の表示規定（XII 章）は、義務表示を AOC 名のみとし、格付け階級について 1 文も定めていない。すなわち `Sauternes` 単独で法的に完全である。**
🔴 **したがって本ドシエは、この省略をもってメニューを defective とは呼ばない。**`chateau-d-yquem.md` が同じ問いに与えた扱いと揃える —— あちらでは階級（`Premier Cru Supérieur`）が **canonical の中で 2 通りに割れていた**ことが問題であり、**メニューが階級を刷らないこと自体は一度も問題にされていない**。**
⚠️ **d'Yquem との対比は有用である: d'Yquem は `Premier Cru Supérieur`（1 軒だけの階級）、Rieussec は `Premier Cru`（11 軒のうちの 1 軒）。「ソーテルヌの 1 級」という日本語は両方を指しうるので、卓上では使い分ける。** → §Staff Notes

---

## Farming

### 🏛 Agence Bio —— **SIRET 完全一致で 1 件**

🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?siret=47120450300018` → `nbTotal: "1"`
🔴 **陽性対照: 同 API を `?siret=38480928100015`（Château d'Yquem）で引いて `nbTotal: 1` / `SA DU CHATEAU D'YQUEM` を得た。経路は生きている。**

| 項目 | 🏛 登録値 |
|---|---|
| **`numeroBio`** | **`27675`**（企業登録の `liste_id_bio: [27675]` と一致） |
| **`raisonSociale` / `denominationcourante`** | **`SOCIETE DU CHATEAU RIEUSSEC`** |
| **`siret`** | **`47120450300018`**（Fargues の生産 établissement） |
| **`codeNAF`** | **`01.21Z`** |
| **`gerant`** | **`JEAN DE ROQUEFEUIL`** |
| **住所** | **`34 ROUTE DE VILLANDRAUT`（Lieux d'activité）／`IMP THIBAUT`（Siège social）、`33210 FARGUES`、`codeCommune 33164`** |
| 🔴 **`datePremierEngagement`** | 🔴 **`2021-08-13`** |
| 🔴 **`certificats`** | 🔴 **`Ecocert France`／`etatCertification: ENGAGEE`** |
| **`dateMaj`** | **`2024-04-10`** |
| **`productions`（`anneeReferenceControle: 2026`）** | **`01.21.12 Raisin de cuve` = `AB` ／ `11.02 Vins de raisin` = `AB` ／ `01.19.10.11 Prairie temporaire` = `AB` ／ `01.92 Gel fixe, friche…` = `C1` ＋ `AB` ／ `ACT.Prod.Inc` = `AB` ＋（他）** |
| **`siteWebs`** | **`[]`**（空。§Identity の「自分のドメインを持たない」と整合） |

### 🔴 🏛 HVE —— **公式 annuaire に載っている。ただし 2024 年である**

🏛 **出典 = `data.gouv.fr` の公式データセット `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`、リソース `annuaire-des-exploitations-hve-juin-2025.csv`（`2025-06-01` 時点、latin-1、実測 **25 445 行** ＋ヘッダ 1 行）。**

🔴 **該当行（原文のフィールド順）:**
🔴 🏛 **`SAS CHÂTEAU RIEUSSEC ; 34 Route de Villandraut ; 33210 ; Nouvelle-Aquitaine ; Gironde ; FARGUES DE LANGON ; ; ; VITICULTURE ; OUI ; 10/07/2024`**

🔴 **住所 `34 Route de Villandraut` は Agence Bio の `Lieux d'activité` と完全一致する。同一の生産拠点である。**
⚠️ **なお annuaire 上の名称は `SAS CHÂTEAU RIEUSSEC` で、企業登録の `SOCIETE DU CHATEAU RIEUSSEC` と表記が違う。`nature_juridique 5710`（SAS）とは整合する。**

🔴 **陽性・陰性の対照（`CDX-43` の直撃）:**
🔴 🏛 **同じ annuaire に `EARL DOMAINE DE RIEUSSEC ; 3 ROUTE DE NOTRE DAME ; 34210 ; OCCITANIE ; HERAULT ; LA LIVINIERE ; Viticulture ; NON ; 01/02/2022` も載っている。**
🔴 **これはミネルヴォワの別法人（SIREN `818971368`）である。`Rieussec` で annuaire を検索して最初の行を採ると、エローの認証をソーテルヌのシャトーに付けてしまう。**
🏛 **陽性対照（経路が生きていること）: Sauternes の 5 コミューンで 34 行がヒットする（`SCEA CHÂTEAU BROUSTET`・`SC CHÂTEAU DOISY VEDRINES`・`SARL CHÂTEAU RAYMOND LAFON FAMILLE MESLIER`・`SAS SIGALAS RABAUD`・`SCEA SENDREY FRERES ET FILS`（Fargues）ほか）。ジロンド県全体では 2 132 行。**

### 🔴 温度差（temporal trap）—— **OBP の 1 本は 3 つの認証すべてより前である**

| 認証 | 🏛 発効・認証日 | 2020 年産に届くか |
|---|---|---|
| **有機（Ecocert / Agence Bio）** | **`2021-08-13`（engagement）** | 🔴 **届かない** |
| **HVE** | **`10/07/2024`** | 🔴 **届かない** |
| **B Corp** | **`December 2023`（🏢 自称）** | 🔴 **届かない。かつ B Corp は企業の認証であってワインの認証ではない** |

→ 🔴 **したがって OBP の 2020 について、「オーガニック」とも「HVE」とも「B Corp のワイン」とも言ってはならない。同時に「非オーガニックである」とも言ってはならない。**（`CDX-76`：認証はキュヴェ単位に及び、生産者単位に格納される）
→ 🔴 **Moussé・Giraud・Dauvissat・d'Yquem に続く 5 例目の温度差である。**

### ✅ 📄 栽培の実務（認証とは別の話）

- ✅ **`In addition, 100% of the Rieussec vineyard is grassed over.`**（全面草生栽培）
- ✅ **`It is said here that one vine produces one glass of wine.`**／📄 **`Production is low and left in the hands on Mother Nature.`**
- ✅ 📄 **収穫は `several successive selections` ／ `selective pickings depending on the ripeness of the grapes and evolution of botrytis cinerea (noble rot)`、`6 to 8 weeks from September to November`。**
- 🏛 **これは AOC 側の義務でもある（`récoltés manuellement par tries successives`・`surmaturité (présence de pourriture noble)`）。造り手の美点であると同時に法令要件である。**
- 🏛 **AOC は `anti-botrytis` 農薬の使用と全面化学除草を明文で禁じている。すなわち「除草剤を使わない」はこの AOC では全生産者に共通の下限である。**

⚠️ **セパージュ（植栽比率）は資料によって違う。**
📄 **旧サイト（2009）: `Sémillon dominates (90%), followed by Sauvignon (7%) and Muscadelle (3%)`**
✅ **現行: `Sémillon, planted on the majority of the vineyard. The other varieties grown are Sauvignon Blanc (17%) and Muscadelle (3%)`**
🏛 **UGCB: `Sémillon 80–81% / Sauvignon Blanc 17–18% / Muscadelle 2%`**
⚠️ **3 通りある。どれか 1 つに丸めない。**（🏛 CDC が認める 4 品種のうち `sauvignon gris G` を使うか否かは、どの資料も述べていない）

---

## Winemaking

⚠️ 🔴 **現行サイトに醸造頁は存在しない。以下は 📄 旧サイト（Internet Archive 復元）と 🏛 UGCB による。**

- 📄 **樽熟成 —— `ageing in oak barrels 18 to 26 months depending on the year, 50 to 55% in new barrels.`**（グラン・ヴァン、2014 年キャプチャ）
- 🏛 **UGCB（機関発行者）は `16–22 months in oak barrels, with 70–90% new barrels` とする。**⚠️ **📄 と数値が違う。年代差か基準差かを述べる資料に到達していない。両論を保存する。**
- 📄 **平均年産 —— `about 6,000 cases`。**🔴 📄 **`however, none was made in 1977, 1993 or 2012`（非生産年 3 年）。**
- 🏛 **UGCB は `約 50,000 本／年` とする。**（6,000 ケース ≒ 72,000 本なので一致しない。⚠️ **両論保存**）
- 📄 **提供・供出 —— `Decanting: Just before serving` ／ `Tasting temperature: 8-10°C`（グラン・ヴァンと Carmes）／ `10-12°C`（`R`）。**
- 🏛 **法令側の下限 —— 果汁 `≥ 221 g/L`、自然アルコール `≥ 15%`、実アルコール `≥ 12%`、瓶詰め時残糖 `≥ 45 g/L`、揮発酸 `≤ 25 meq/L`。**🔴 **Rieussec 2020 の実測値は公表されていないので、これは「下限として満たしているはず」という以上のことを言わない。**

⚠️ 🔴 **醸造（発酵）についての造り手の記述は取れていない。**📄 **旧サイトの `The cellar` 頁は CDX に URL があるが、本 run では本文まで到達していない。**🏛 **CDC は Sauternes 一般について `La fermentation de ces vins est lente, souvent effectuée en barriques.` と書くが、これは AOC の一般記述であって Rieussec の実務ではない。** → §Open Questions 5

---

## Style

🔴 **本節は造り手自身の言葉のみ。第三者の評点・評言は一切採用しない。**

✅ 🏢 **現行サイトにある唯一の官能的記述は、テクニカル・ディレクターの言葉として `R` について述べたものである:**
✅ **`Olivier Trégoat, Technical Director: "R" is the image of the Rieussec property: Precise and friendly, sharp, straightforward, fresh, and lively.`**

📄 **旧サイトの、グラン・ヴァンの位置づけ:**
📄 **`Château Rieussec has been a leading wine in Sauternes for several generations. Ranked as a Premier Grand Cru in 1855, it is made with a subtle blend of Sémillon, Sauvignon and Muscadelle.`**
📄 **`"Sauternes is such a wonderful wine that we wanted to have our own one and also the land is so exceptional" — Baron Eric de Rothschild`**

📄 **Carmes について: `Its character consistently reveals a beautiful aromatic range dominated by citrus flavours.`**
✅ **現行も同旨: `It expressed beautiful aromatics, with a dominant citrus palette`**

🔴 ⚠️ **2020 年のテイスティングノートは、造り手のどの層にも存在しない。**
📄 **旧サイトが持っていた「瓶詰め時ノート」は `Tasting notes (at bottling)` として per-vintage 頁にあり、確認できた最新は 2010（`Bottling began at the end of March 2013. Strong colour. Very floral, vivid nose, light, well-integrated woodiness…`）である。**
🔴 **2020 のノートを、2010 や 2009 のノートで代用していない。**

---

## Important Cuvées

### ✅ 📄 造り手のレンジ —— **4 本。うち 3 本が AOC Sauternes を名乗りうる**

| ワイン | ラベル上の文字列 | アペラシオン | 位置づけ | 出典 |
|---|---|---|---|---|
| 🔴 **`Château Rieussec`** | 🔴 **（画像未取得。テンプレートは下記 2 本と共通）** | **Sauternes** | 🔴 **グラン・ヴァン。1855 年 Premier Cru** | ✅ 📄 |
| 🔴 **`Carmes de Rieussec`** | 🔴 📄 **`CARMES DE RIEUSSEC` ／ 王冠 ／ `SAUTERNES` ／ `MIS EN BOUTEILLE A LA PROPRIÉTÉ`** | 🔴 **Sauternes** | 🔴 **セカンドワイン。`Château Rieussec's second wine is selected according to the same standards as the first wine.`** | 📄 **画像実体取得済み** |
| **`« R » de Rieussec`** | 🔴 📄 **`R` ／ `RIEUSSEC` ／ `BORDEAUX BLANC SEC`** | 🔴 **Bordeaux（辛口白）。Sauternes ではない** | **`"R" de Rieussec is produced on the Château Rieussec estate, a Sauternes Premier Cru Classé. It is partly produced from the same vines as the Sauternes. 20% of fermentation takes place in barrels.`** | 📄 **画像実体取得済み** |
| ⚠️ **`Château de Cosse`** | ⚠️ **未取得** | ⚠️ **Sauternes** | ⚠️ **📄 旧サイトが Rieussec の 4 本目として列挙（`Château de Cosse Sauternes`）。per-vintage 頁は 1999–2011 が存在。現行サイトには無い** | 📄 |

🔴 **`R` の帰属は、法令と実物ラベルの両方で閉じている ——**
🏛 **AOC Sauternes CDC の coefficient K 条項は、同一の生産面積について主張できる AOC を `« Sauternes »` と `« Bordeaux »` の 2 つに限定する。**
🔴 📄 **そして `R` のラベルは実際に `BORDEAUX BLANC SEC` と刷っている。法令が許す 2 択の、Sauternes でない方である。**
→ 🔴 **これは `chateau-d-yquem.md` の Open Question 1（`Y`（Ygrec）のラベル上の AOC 名が不明）に対する**姉妹シャトーの実例**である。同じ 2 択の中で、Rieussec 側は `Bordeaux` を選んでラベルに刷っていることが確認できた。**⚠️ **ただしこれは d'Yquem の `Y` を決定するものではない。Yquem のラベルは別途確認を要する。**

### 🔴 OBP 1 行 —— `obp-beverage-2026-08:aaeac4458c`

🔍 **【store 層 / `research/out/t-01/inventory.json`】line 714:**
```
document: beverage_menu_bottles.doc / menu: WINE / section_path: ["FRANCE | WHITE", "BORDEAUX"]
section_start_page: 17 / layout: producer_heading
producer_heading: "Rieussec" / producer_or_brand: "Rieussec"
product_name: ""            ← 空文字列
classification_text: "Sauternes"
vintage_text: "2020" / ignored_trailing_numeric: "430"
original_raw_line: "2020\t\tSauternes\t\t\t\t\t\t\t\t430"
flags: []
```
🔍 **【store 層 / `mapping.json`】`resolved_to: "research_shell"` / `shell_id: "rs:pro:266bbd0a999dbc17"` / `canonical: {}`。**
🔍 **【store 層 / `shells.json`】3 段の shell（producer / product / release）がいずれも `canonical: {}`。**

| # | 行 | 価格 | 🔍 canonical | 🔴 実際に何のワインか |
|---|---|---|---|---|
| **1** | **`2020  Sauternes`**（line 714） | **$430** | 🔴 **不在（absent everywhere）。producer レコード 0 件・matcher の producer id 無し** | 🔴 **AOC Sauternes、2020 年、Château Rieussec のワイン。**<br>🔴 **グラン・ヴァン `Château Rieussec` である蓋然性が高いが、**メニューの印字だけでは `Carmes de Rieussec` を排除できない**（Carmes も AOC Sauternes・同一生産者・ラベルは `CARMES DE RIEUSSEC / SAUTERNES`）。**<br>🔴 **排除できるのは `« R » de Rieussec` のみ —— ラベルが `BORDEAUX BLANC SEC` であり、AOC が違うから。**<br>⚠️ **2020 の分析値・セパージュ・収穫日を述べる造り手資料は存在しない（下記）** |

### 🔴 `_parts.label = null` の分類 —— **`absent`**

🔴 **`CDX-62` / `CDX-73` の 4 分類のうち `absent` である。根拠は 3 つ、いずれも実測:**

1. 🔴 **ラベル・テンプレートにキュヴェ行が無い。**📄 **`Carmes de Rieussec` の実ラベル画像は `CARMES DE RIEUSSEC` → `SAUTERNES` → `MIS EN BOUTEILLE A LA PROPRIÉTÉ` の 3 行。`« R » de Rieussec` は `R` → `RIEUSSEC` → `BORDEAUX BLANC SEC` の 3 行。**🔴 **このシャトーはワインを「別のラベル名」で分けており、「同じラベルにキュヴェ名を足す」方式を採っていない。したがってグラン・ヴァンにキュヴェ名は存在しない。**
2. 🔴 **メニュー節内の対照。**🔍 **`FRANCE | WHITE > BORDEAUX` 節の 9 行（Cos d'Estournel 2019/2018、D'Yquem 6 行、Rieussec 1 行）はすべて `product_name == ""` であり、ワイン欄にアペラシオンが入っている。ボルドー節の書式そのものである。**
3. 🔴 **転記経路の陽性対照。**🔍 **すぐ次の節（line 719–721、Ganevat）は `Les Grands Teppes` / `Les Varrons` / `Les Survivants` を `product_name` に現に持っている。転記はキュヴェを運べる。**

🔴 **これは Batch 14 が「1 つの欠陥の 3 つの顔」と呼んだ形（アペラシオンがキュヴェ位置に来る）に該当する。ただし本件では **キュヴェ位置は空**であり、アペラシオンは正しく `classification_text` に入っている。すなわち「顔」は 1 つしか出ていない。**
🔴 **`unprinted` ではない（刷られなかったキュヴェが存在しない）。`section_carried` でもない（識別情報は `source_section` ではなく `producer_heading` にある）。`unknown` でもない（ラベルで決着した）。**

### 🔴 残る欠陥 —— **`producer` 欄の過積載（仮称 `producer_carried`）**

🔴 **`absent` と判定してなお、この行は目的のワインを一意に指せない。理由は label 欄ではなく **producer 欄** にある ——**
🔴 **ボルドーではワインの固有名がシャトー名なので、`Rieussec` という 1 語が「生産者」と「ワインの名前」を同時に担う。ところがこの生産者は Sauternes を 2〜3 本出している（`Château Rieussec` / `Carmes de Rieussec` / 📄 `Château de Cosse`）。**
🔴 **`producer=Rieussec` + `appellation=Sauternes` + `vintage=2020` は、そのうち少なくとも 2 本と整合する。**
→ 🔴 **Batch 21 で提案された第 5 型 `overloaded`（Zind-Humbrecht：法定表示が label 欄に融合）と**同じ病の別の欄での発現**である。あちらは label 欄が 2 つの意味を持ち、こちらは producer 欄が 2 つの意味を持つ。**
⚠️ **本ドシエは番号を開かない。形として記述するにとどめる。** → §Canonical Conflict ③

### 🔴 2020 の造り手データ —— **存在しない。近接ヴィンテージで代用していない**

| 経路 | 結果 |
|---|---|
| ✅ **現行 `lafite.com` の Rieussec 6 頁（`/`・`read`・`observe`・`taste`・`discover`・`contact`）** | 🔴 **ヴィンテージ頁 0・フィッシュ PDF 0・分析値 0。年号は 1 つも出てこない** |
| ✅ **`domaine-sitemap.xml`（全 534 URL）** | 🔴 **`rieussec` を含むのは 21 URL（EN/FR/ES/ZH の 4 言語 × 上記 6 頁相当）。ワイン単体頁もヴィンテージ頁も 1 本も無い** |
| 📄 **旧サイトの per-vintage 頁（Wayback CDX 実測）** | 🔴 **グラン・ヴァン `1996, 1997, 1998, 2003–2010`／Carmes `2002–2011`／`R` `1999–2012`／de Cosse `1999–2011`。**🔴 **2020 は 1 本も無い** |
| 🏛 **UGCB** | 🔴 **2020 を含む per-vintage データを持たない** |
| 🔴 **TTB COLA** | 🔴 **challenge により停止（§Sources）。*not retrieved* であって *not registered* ではない** |

🔴 **したがって 2020 について言えるのは「2020 は造り手の非生産年リスト（📄 `1977, 1993, 2012`）に入っていない」ということだけである。**
🔴 **📄 が per-vintage で示すセパージュは年ごとに大きく動く（グラン・ヴァン 2010 = `92% Sémillon / 5% Sauvignon / 3% Muscadelle`、2009 = `84 / 12 / 4`、2008 = `86 / 12 / 2`）。10 ポイント近く動く軸を、隣の年から借りてはならない。** → §Staff Notes ⚠️ ②

---

## Staff Notes

### 🔴 芯 3 点（これだけ言えば、嘘をつかずに卓上で話せる）

🔴 **① 階級は「ソーテルヌの 1 級（Premier Cru）」で固定する。d'Yquem の階級とは別物である。**
🏛 **格付け機関の公式一覧の該当行は `Château RIEUSSEC / Premier Cru / Sauternes`。**
🏛 **AOC の cahier des charges 自身も 1855 年格付けを `le seul « premier cru supérieur » décerné au château d'Yquem, 11 premiers crus et 15 seconds crus` と記述する。Rieussec はその 11 のうちの 1 軒である。**
🔴 **d'Yquem は 1 軒だけの `Premier Cru Supérieur`。Rieussec は 11 軒のうちの `Premier Cru`。日本語の「ソーテルヌの 1 級」は両方を指しうるので、必ず区別して言う。**

🔴 **② 畑の位置は「Fargues と Sauternes の境、Yquem の隣」で言える。法令でも裏が取れている。**
✅ **`It extends over 85 hectares at the junction of Fargues and Sauternes, adjacent to Château d'Yquem.`**
🏛 **AOC Sauternes は `Barsac, Bommes, Fargues, Preignac et Sauternes` の 5 コミューンから成る。Fargues はその 1 つなので、Fargues 産のワインが `Sauternes` を名乗るのは正しい。**
🏛 **法令上の義務表示は AOC 名だけである。メニューに階級が刷られていないのは省略であって誤りではない。**

🔴 **③ 造り方で言えるのは「複数回の選別摘み」「全面草生」「1 本の樹からグラス 1 杯」である。**
✅ **`Harvesting takes place from September to November, over a period of 6 to 8 weeks, with several successive selections`**
✅ **`100% of the Rieussec vineyard is grassed over.` ／ `It is said here that one vine produces one glass of wine.`**
🏛 **手摘み・`tries successives`・貴腐は AOC の法令要件でもある（Rieussec だけの美点ではない）。**
📄 **樽熟は `18 to 26 months`・新樽 `50 to 55%`（旧サイト）。**⚠️ 🏛 **UGCB は `16–22 months` / 新樽 `70–90%` とする。数字を出すなら「資料によって幅がある」と添える。**

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ 🔴 **① 2020 について「オーガニック」「HVE」「B Corp のワイン」と言わない。同時に「認証を持っていない」とも言わない。**
🏛 **有機 engagement `2021-08-13`（Ecocert）／HVE 認証 `2024-07-10`／B Corp `2023 年 12 月`。2020 年の収穫は 3 つすべてより前である。**
**認証の話をするなら現在形だけを言い、必ずヴィンテージから切り離す。**

⚠️ 🔴 **② 2020 の度数・残糖・セパージュ・収穫日を言わない。数字が 1 つも公表されていない。**
**造り手の per-vintage データは 2010 年前後で止まっており、2020 は現行サイトにも Archive にも無い。**
**しかもセパージュは年で 10 ポイント近く動く（2010 = 92/5/3、2009 = 84/12/4、2008 = 86/12/2）。隣の年の数字を流用しない。**

⚠️ 🔴 **③ 「Rieussec は Yquem の隣なので Yquem に準じる」と言わない。**
**隣接は ✅ 造り手自身の記述だが、階級も所有者も造りも別である（Rieussec = DBR Lafite / Premier Cru、d'Yquem = LVMH 系 / Premier Cru Supérieur）。**

⚠️ 🔴 **④ 「これは Château Rieussec（グラン・ヴァン）です」と断定しない。**
**メニューが刷るのは `Rieussec / Sauternes / 2020` の 3 要素だけで、セカンドの `Carmes de Rieussec` も AOC Sauternes・同一生産者である。$430 という価格はグラン・ヴァンを示唆するが、印字だけでは決まらない。**
**排除できるのは `R de Rieussec` だけである（ラベルが `BORDEAUX BLANC SEC`。AOC が違う）。**

⚠️ 🔴 **⑤ `Fargues`（コミューン名）と `Château de Fargues`（別の生産者）を混同しない。**
🏛 **`SCEA DU CHATEAU DE FARGUES` / SIREN `809264807` は同一コミューンの別法人である。**
🏛 **さらに同コミューン 33164 には `CHATEAU ROMER`（442298741、1855 年 Second Cru）など 26 の 01.21Z 法人がある。「Fargues の」だけでは特定できない。**

⚠️ 🔴 **⑥ `rieussec.fr` を「公式サイト」として案内しない。**
**そのドメインはエロー県のコミューン `Rieussec (34220)` の**役場**の公式サイトである。`rieussec.com` は GoDaddy のプレースホルダである。**
**Rieussec の公開頁は `lafite.com/domaines/rieussec/` の下にしか存在しない。**

⚠️ 🔴 **⑦ `1er Grand Cru Classé` / `Premier Grand Cru` と言わない。**
🏛 **格付け機関の公式文言は `Premier Cru` の 3 語である。**
⚠️ **ただし造り手（親会社）自身が 3 通りの言い方をしている点は知っておくこと —— ✅ `Premier Cru Classé of Sauternes and Barsac`（現行 read 頁）／✅ `1er grand cru classé en 1855`（現行 taste 頁）／📄 `Ranked as a Premier Grand Cru in 1855`・`1st cru classé`（旧サイト）。**🔴 **卓上では公式文言に寄せる。**

⚠️ **⑧ 畑の面積を 1 つの数字で断定しない。**
**✅ 現行 `85 ha` ／ 📄 旧サイト `92 ha`。土壌も ✅ `sandy gravel (80%) and clay (20%)` ／ 📄 `gravel interspersed with lime` の 2 通りある。**

⚠️ **⑨ 年産を断定しない。**📄 **造り手は `about 6,000 cases`、🏛 UGCB は `約 50,000 本` とする（6,000 ケース ≒ 72,000 本で一致しない）。**

⚠️ 🔴 **⑩ 「THÉSEUS の DB に載っています」と言わない。**
🔍 **canonical 928 件に Rieussec の生産者レコードは 0 件、matcher の producer id にも無い。DB は Rieussec を「1975 年と 1988 年のボルドー・ヴィンテージ解説の散文の中で 2 度名前を挙げている」だけである。**

⚠️ **⑪ 供出温度を 1 つに固定しない。**📄 **造り手の指定はグラン・ヴァン・Carmes が `8-10°C`、`R` が `10-12°C` である。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

| 走査 | 結果 |
|---|---|
| 🔴 **`producer == "Château Rieussec"`（および `Rieussec` を含む任意の producer 値）** | 🔴 **0 件** |
| 🔴 **全レコードの全フィールドを JSON 文字列化して `rieussec`（大小無視）に当てる** | 🔴 **2 件。いずれも hit ではなく collision（下記 ①）** |
| **`subregion == "Sauternes"`** | 🔍 **9 件。全件 Château d'Yquem** |
| 🔍 **`research/out/t-01/mapping.json` の非空 `canonical` を持つ 434 行が参照する `producer:` id** | 🔍 **112 種。Rieussec は含まれない**（`producer:chateau-d-yquem` は在る） |
| 🔍 **`research/store/t-01/shells.json`（1047 shell）で Rieussec を持つ shell** | 🔍 **3 件（producer / product / release）。3 件とも `canonical: {}`** |

---

### 🔴 ① **collision であって hit ではない —— しかも当たっている場所はブリーフの想定と違う**

🔴 **本 run のオーケストレーターの前提は「2 件の vintage-guide レコードの `subregion` 文字列が地域を列挙しているだけ」だった。実測ではその半分が外れている。**

| レコード | 🔴 **`rieussec` が実際に入っているフィールド** | 内容 |
|---|---|---|
| **`bordeaux-vintage-1975-guide`** | 🔴 **`obp_note` / `obp_note_en`** | **`甘口：Climens / Coutet / Fargues / Raymond-Lafon / Rieussec / Yquem。`／`Sweet: Climens / Coutet / Fargues / Raymond-Lafon / Rieussec / Yquem."`** |
| **`bordeaux-vintage-1988-guide`** | 🔴 **`description_en`** | **`Sauternes is legendary — Yquem, Climens, Rieussec, Suduiraut, Raymond-Lafon produced some of the greatest sweet wines ever made.`** |

🔴 **`subregion` は確かに `Pomerol · Saint-Julien · Pauillac · Sauternes`（1975）／`Graves · Barsac · Sauternes · Pauillac · Saint-Julien`（1988）だが、`rieussec` はそこには無い。当たっているのは**第三者評言の散文本文**である。**
🔴 **両レコードの `producer` は `Bordeaux` である。**
→ 🔴 **これは `D-2026-08-05-08`（部分文字列の誤検出）の典型だが、性質はより悪い —— 誤検出の原因が「たまたま似た文字列」ではなく「**canonical が第三者の評言として Rieussec を実際に称賛している**」ことにあるからである。canonical は Rieussec を名前として知っているのに、生産者としては持っていない。**
🔴 **走査は必ずフィールド名まで報告すること。`subregion` に当たったと報告していたら、この事実は消えていた。**

---

### 🔴 ② **absent everywhere —— `unreachable` でも `matcher-side only` でもない**

🔴 **Batch 21 の別ドシエ（William Fèvre）は「matcher 側に `producer:` id があり canonical に対応物が無い」という形を報告している。本件はそれとは別の形である。**

| 層 | Rieussec の有無 |
|---|---|
| **canonical（`db_wine_canonical.json`、928 件）** | 🔴 **無し（producer レコード 0）** |
| **matcher（`mapping.json` の `canonical.producer`、112 種）** | 🔴 **無し** |
| **store shell（`shells.json`、1047 shell）** | 🔍 **3 shell 有り。ただし `canonical: {}`** |
| **inventory 転記（`inventory.json`、768 行）** | 🔍 **1 行有り（line 714）** |

🔴 **すなわち Rieussec は「メニューから転記され、shell まで立ったが、canonical にも matcher にも一度も到達していない」。**
🔴 **intake の evidence 文字列（`canonical 384 生産者に一致・別名・近似いずれも無し: 'Rieussec'`）はこの点では正しい。**⚠️ **ただし分母が誤っている —— 実測 383（`CDX-69`）。かつ「一致・別名・近似いずれも無し」という言い方は、上記 ① の散文中の 2 回の言及を隠してしまう。**
🔴 **`D-2026-08-05-14`（Abreu 先例）に従い、これは conflict ではなく **gap** として記録する。番号は開かない。**

🔴 **ただし本 gap の性質を 1 つ付け加える —— canonical のソーテルヌ表現は現在 **1 生産者（d'Yquem）だけ**である。🏛 1855 年格付けのソーテルヌ／バルサックは 27 軒あり、うち Premier Cru は 11 軒である。canonical はその 27 分の 1 しか持っていない。**

---

### 🔴 ③ `producer` 欄の過積載（`producer_carried`）—— **未採番の形**

🔴 **`_parts.label = null` は `absent` で正しく分類できた（§Important Cuvées）。だが行はなお一意でない。原因は label 欄ではなく producer 欄にある。**

🔴 **形の記述:**
> **ボルドー型の生産者では、`producer` 欄の 1 語が「生産者」と「ワインの固有名」を同時に担う。同一生産者が同一アペラシオンで複数のワインを出す場合（グラン・ヴァン＋セカンド）、`producer` + `appellation` + `vintage` の 3 つ組はそれらを区別できない。`label` を `absent` と正しく判定しても、この曖昧さは残る。**

🔴 **本件の具体:** **`Rieussec` + `Sauternes` + `2020` は、`Château Rieussec` とも `Carmes de Rieussec` とも整合する（📄 Carmes のラベルは `CARMES DE RIEUSSEC / SAUTERNES`）。📄 旧サイトはさらに 3 本目の Sauternes（`Château de Cosse`）も列挙していた。**

🔴 **Batch 21 で提案された第 5 型 `overloaded`（Zind-Humbrecht：法定表示が label 欄に融合）の鏡像である。あちらは label 欄の過積載、こちらは producer 欄の過積載。**
🔴 **`_parts.label` の 4 分類は「label 欄が null である理由」を分類する枠組みであり、「label が null でも行が一意でない理由」は枠組みの外にある。本件はその外側の 1 例である。**
⚠️ **`unnumbered — CTO's call`。本ドシエは修正を実行していない。**

---

### 🔴 ④ 他ドシエの未決着を 1 つ閉じる —— **ソーテルヌの Second Cru は 15 である**

🔴 **`research/producers/chateau-d-yquem.md` の Open Questions 7 は「ソーテルヌ 1855 年格付けの 2 級は 12 か 15 か」を両論保存で残していた（📄 造り手の旧サイト `twelve seconds` 対 🏛 格付け機関の一覧 15）。**
🔴 🏛 **本 run で取得した AOC Sauternes の cahier des charges（`5ce74d76c6a60014ac88cf7c6032c06b`）は、§X「zone との関連」で次のように書いている:**
🏛 **`Le classement des vins de Bordeaux de 1855, avec le seul « premier cru supérieur » décerné au château d'Yquem, 11 premiers crus et 15 seconds crus à Sauternes, reconnaissait très largement la suprématie de cette appellation en Gironde.`**
🏛 **同 §X はさらに `On y dénombre 27 crus classés, seuls vins blancs de Gironde promus dans ce classement.` とし、1 + 11 + 15 = 27 で内的に整合する。**
→ 🔴 **法令テキストと格付け機関の 2 系統が **15** で一致する。d'Yquem の旧サイトの `twelve seconds` は造り手側の誤りである可能性が高い。**⚠️ **ただし本ドシエは他ドシエを書き換えていない。escalation として記録するのみ。**

---

### 🔴 ⑤ 工学的所見（記録のみ。調査しない）

🔴 **(a) latin-1 の公式 CSV に対する `grep` が偽陰性を出した。**
🔍 **HVE 公式 annuaire（`annuaire-des-exploitations-hve-juin-2025.csv`、25 445 行、latin-1、CRLF/LF 混在、`file` の判定は `Non-ISO extended-ASCII text`）に対し、`grep -i "rieussec"` は **exit 1（該当なし）** を返した。同じファイルを Python の `csv` で latin-1 として読むと `SAS CHÂTEAU RIEUSSEC` が確かに存在する。`grep -i -c "sauternes\|fargues"` も 0 を返したが、Python では 34 行が該当した。**
🔴 **これは「陰性の証明」を `grep` で行う運用に対する直接の反例である。本プロジェクトは陰性の主張に陽性対照を義務づけているが、**対照そのものが同じ偽陰性を踏む**（同一ファイルに対する同一の grep なので）。エンコーディングを明示したパーサで読み直すまで、非 UTF-8 の公的登録に対する `grep` の 0 件は証拠にならない。**
⚠️ **CODEX 候補として記録する。調査はしていない。**

🔴 **(b) `robots.txt` が全許可なのに CDN が非ブラウザを 403 で拒む。**
✅ **`lafite.com/robots.txt` の内容は `User-agent: *` ／ `Disallow:`（空）／ `Sitemap: https://www.lafite.com/sitemap_index.xml`。すなわち機械的取得を 1 パスも禁じていない。**
🔴 **ところが Akamai が curl を UA によらず 403 で拒否し、**`robots.txt` そのものすら curl では読めない**（`Access Denied` の HTML 382 B）。`robots.txt` を読むためにブラウザ経路が要るという循環が起きている。**
🔴 **本 run の保守的措置: 取得をすべて WebFetch に限定し、UA 偽装等による突破を行わなかった。**コスト**は、ページの生 HTML を保持できず、ラベル画像の `<img>` 属性やヴィンテージ選択 UI の DOM を直接検分できなかったことである（グラン・ヴァンのラベル画像 URL を現行サイトから取れなかったのはこのため）。**
⚠️ **これは `CDX-45`（ToS が robots.txt より厳しい）とは別の形である。ここでは **ToS でも robots.txt でもなく CDN の bot 防御が、robots.txt の許可より厳しく効いている**。法的解釈は一切行っていない。**

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09`）

| ドメイン | 判定 | 根拠 |
|---|---|---|
| ✅ 🏢 **`www.lafite.com`** | ✅ **採用（親会社サイトとして）** | 🏢 **mentions légales が `Les Domaines Barons de Rothschild (Lafite), Société en commandite par actions`、資本 `12.100.320 €`、`308 382 928-RCS Bordeaux`、`40-50 cours du Médoc-33 300 Bordeaux`、ホスト `CIS-Valley` を名乗る。**<br>🏛 **企業登録の SIREN `308382928` / 住所 `40-50 COURS DU MEDOC 33300 BORDEAUX` と完全一致。**<br>🔴 **かつ同社は 🏛 登録上 `DBR (LAFITE) DOMAINES & CHATEAUX` の president であり、同社が `SOCIETE DU CHATEAU RIEUSSEC` の president である。発行者と対象生産者が登録で連結している** |
| 🔴 ❌ **`rieussec.fr`** | 🔴 **却下（別事業者）** | 🔴 **エロー県コミューン `Rieussec (34220)` の役場公式サイト（WordPress）。ワインと無関係** |
| ❌ **`rieussec.com`** | ❌ **却下（実体なし）** | **GoDaddy のプレースホルダ（`Launching Soon`）** |
| ❌ **`chateau-rieussec.com` / `chateau-rieussec.fr`** | ❌ **不存在** | **DNS 解決せず。Wayback CDX も各 3 行** |
| ✅ 🏛 **`gcc-1855.fr`** | ✅ **採用（格付け機関そのもの）** | 🏛 **`Conseil des Grands Crus Classés en 1855 (Médoc & Sauternes)`、`1, cours du 30 Juillet, 33000 Bordeaux`。**⚠️ **本 run では SIRET を頁上で確認できなかった（`chateau-d-yquem.md` が SIRET `48484166300012` で照合済みである旨を参照するにとどめる）** |
| ⚠️ 🏛 **`ugcb.net`** | ⚠️ **機関発行者として限定採用** | **Union des Grands Crus de Bordeaux。生産者団体であり、`§2` の「機関発行者は公式証拠に数える」に該当する。**⚠️ **ただし造り手署名層ではないので、造り手の数値と食い違う箇所（樽熟期間・年産）は両論保存とし、どちらも断定していない** |
| 🔴 ❌ **小売・négociant・評論・オークション** | 🔴 **事実源として全面却下** | 🔴 **`millesima.com` / `rieussec.millesima.com` / `bordeaux-tradition.com` / `wineinvestment.com` / `laywheeler.com` / `palmbay.com` / `thewinecellarinsider.com` / `commanderieusa.org` / `wine-searcher.com` / `winespectator.com` / `bordeaux.com`。**<br>🔴 **これらの記述は本ドシエに 1 語も入っていない。**<br>🔴 **Wikipedia は使用していない（検索結果に現れたが開いていない）** |

### ✅ 🏢 親会社が現に公開しているもの（すべて 2026-08-08 取得、WebFetch 経由）

- ✅ `https://www.lafite.com/robots.txt` → 🔴 **`User-agent: *` / `Disallow:`（空）/ `Sitemap: https://www.lafite.com/sitemap_index.xml`**
- ✅ `https://www.lafite.com/sitemap_index.xml` → **6 系統（post / page / domaine / category / post_tag / author）。Yoast SEO 生成**
- ✅ `https://www.lafite.com/domaine-sitemap.xml` → 🔴 **全 534 URL。うち `rieussec` を含むのは 21（4 言語）**
- ✅ `https://www.lafite.com/domaines/rieussec/`（ハブ。5 タブと `rieussec.millesima.com` への shop リンク）
- ✅ `https://www.lafite.com/domaines/rieussec/read/`（85 ha・土壌・品種・1855・1984・収穫・草生・B Corp・3 本のワイン）
- ✅ `https://www.lafite.com/domaines/rieussec/taste/`（3 本のアペラシオン表記・Olivier Trégoat の言葉）
- ✅ `https://www.lafite.com/domaines/rieussec/discover/`（🔴 **実質的に問い合わせフォームのみ。事実情報 0**）
- ✅ `https://www.lafite.com/fr/mentions-legales/`（発行者同定）

### 📄 旧サイト（同一ドメインの Internet Archive 復元。`✅` とは混ぜない。すべて 2026-08-08 取得）

- 📄 `http://www.lafite.com/eng/Bordeaux-Estates/Chateau-Rieussec`（2009-06-21 キャプチャ。4 本のワインの列挙・Eric de Rothschild の言葉・Charles Cocks 1868）
- 📄 `http://www.lafite.com/eng/Bordeaux-Estates/Chateau-Rieussec/The-vineyard`（🔴 **92 ha・`gravel interspersed with lime`・`Sémillon 90% / Sauvignon 7% / Muscadelle 3%`・6〜8 週間の選別摘み・Chevallier / Magniez**）
- 📄 `http://www.lafite.com/en/the-chateaus/chateau-rieussec/the-wines/chateau-rieussec/`（2014-07-05 キャプチャ。🔴 **`90 to 95% Sémillon, 5 to 10% Muscadelle and Sauvignon`・`18 to 26 months, 50 to 55% new barrels`・`about 6,000 cases`・`none was made in 1977, 1993 or 2012`・`8-10°C`・per-vintage 1996–2010**）
- 📄 `.../the-wines/carmes-de-rieussec`（🔴 **Carmelite monks in Langon・`80 to 90% Sémillon`・樽 18 か月・per-vintage 2002–2011**）
- 📄 `.../the-wines/r-de-rieussec`（🔴 **`20% of fermentation takes place in barrels`・`2,000 to 3,000 cases`・`10-12°C`・per-vintage 1999–2012**）
- 🔴 📄 **ラベル画像（実体取得・`PNG image data` を `file` で検証済み）:**
  - 🔴 `http://www.lafite.com/wp-content/uploads/2013/12/6_Carmes-de-Rieussec.png`（163×572 RGBA、137 918 B）→ **`CARMES DE RIEUSSEC / SAUTERNES / MIS EN BOUTEILLE A LA PROPRIÉTÉ`**
  - 🔴 `http://www.lafite.com/wp-content/uploads/2013/12/8_R-de-Rieussec.png`（163×569 RGBA、121 305 B）→ **`R / RIEUSSEC / BORDEAUX BLANC SEC`**
  - ⚠️ ❌ `.../5_Ch%C3%A2teau-Rieussec.png`（グラン・ヴァン）→ 🔴 **Wayback が 404。アクセント付きファイル名の 3 通りの綴りをすべて試した。取得できず**
- 📄 **Wayback CDX 実測（`web.archive.org/cdx/search/cdx`）:** `lafite.com*` の `rieussec` 該当 **738 行**。per-vintage 頁の年集合 = グラン・ヴァン `{1996,1997,1998,2003,2004,2005,2006,2007,2008,2009,2010}`／Carmes `{2002…2011}`／R `{1999…2012}`／de Cosse `{1999,2000,2006…2011}`。🔴 **2020 は 1 本も無い**

### 🏛 公的登録・法令一次資料（すべて 2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Rieussec&per_page=25`** | 🔴 **`total_results: 767`。姓・地名・コミューン名として広く分布** |
| 🏛 **同 `?q=Rieussec&activite_principale=01.21Z`** | 🔴 **21 件。ジロンドは 1 件のみ。ミネルヴォワの同名生産者群を分離（`CDX-43`）** |
| 🏛 **同 `?q=471204503`** | 🔴 **SIREN / SAS 5710 / TVA / siège SIRET / NAF / 役員 2（`DBR (LAFITE) DOMAINES & CHATEAUX`・E&Y）/ `est_bio: true` / `finances 2018`** |
| 🏛 **同 `?q=47120450300018`** | 🔴 **生産 établissement `33210 FARGUES` / `liste_id_bio: [27675]`** |
| 🏛 **同 `?q=805105194` / `?q=308382928`** | 🔴 **所有連鎖の 2 段目・3 段目。`ZINSOU-DERLIN LIONEL`（監査役会議長）・`Saskia de Rothschild`（Gérant）まで** |
| 🏛 **同 `?code_commune=33164&activite_principale=01.21Z`** | **Fargues の 01.21Z 法人 26 件（`SCEA DU CHATEAU DE FARGUES`・`CHATEAU ROMER`・`CHATEAU PARADIS CASSEUIL` ほか）** |
| 🏛 **同 `?q=CHATEAU RIEUSSEC`** | **4 件。うち `CEGI`（318457553、NAF 77.09、`etat: C`）が同一住所の廃止法人** |
| 🔴 🏛 **`opendata.agencebio.org/api/gouv/operateurs/?siret=47120450300018`** | 🔴 **`nbTotal: 1`。`numeroBio 27675` / Ecocert France / `ENGAGEE` / `datePremierEngagement 2021-08-13` / 住所 2 件 / `siteWebs: []`** |
| 🏛 **同 `?siret=38480928100015`（陽性対照）** | **`nbTotal: 1` / `SA DU CHATEAU D'YQUEM`。経路が生きていることの確認** |
| 🏛 **同 `?nom=rieussec`** | ⚠️ **3 件。`SOCIETE DU CHATEAU RIEUSSEC` のほか `RIEUSSEC MUEL` 姓の 2 者（Bureau Veritas）。名前検索は同名を拾う** |
| 🔴 🏛 **`static.data.gouv.fr/.../annuaire-des-exploitations-hve-juin-2025.csv`** | 🔴 **25 445 行。`SAS CHÂTEAU RIEUSSEC / 34 Route de Villandraut / 33210 / FARGUES DE LANGON / VITICULTURE / 10-07-2024`。ジロンド 2 132 行、Sauternes 5 コミューン 34 行（陽性対照）。⚠️ `EARL DOMAINE DE RIEUSSEC`（34210 LA LIVINIERE / 2022-02-01）を分離** |
| 🔴 🏛 **`info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-1d1c41fa-d838-4b2e-9d53-6392daff9d87/telechargement`** | 🔴 **AOC Sauternes CDC。`PDF 1.5`・12 頁・md5 `5ce74d76c6a60014ac88cf7c6032c06b`。本文で AOC 名を確認済み** |
| 🔴 ❌ **同 `-496a5541-…`** | 🔴 **`PDF 1.5`・14 頁・md5 `4fb2b3785694ddaefe5e9043d56169c0`。**本文は AOC **BARSAC**。サイズ差 26 B の decoy。不採用** |
| ⚠️ **同 `-4bc14035-…`（2014 版）／ `-022008ae-…`（2016 版）** | ⚠️ **いずれも Sauternes の旧版。md5 `594024e9…` / `f9737464…`。参考のみ** |
| 🔴 ❌ **`extranet.inao.gouv.fr/fichier/CDC-Sauternes.pdf`** | 🔴 **HTTP 200 だが `file` は HTML（6 891 B）。罠 (a)** |
| 🏛 **`gcc-1855.fr/the-1855-grand-cru-classification/`** | 🔴 **公式一覧。`Château RIEUSSEC / Premier Cru / Sauternes`。Sauternes・Barsac 27 軒を全列挙** |
| 🏛 **`ugcb.net/en/chateaux/chateau-rieussec-2/`** | **85 ha / `Sémillon 80–81% / Sauvignon 17–18% / Muscadelle 2%` / 樽 16–22 か月・新樽 70–90% / 約 50,000 本 / Olivier Tregoat・Mathieu Crosnier。⚠️ 2020 のデータは無い** |

### 🔴 TTB COLA —— **本 run で probe した。challenge に遭遇したので停止した**

🔴 **`D-2026-08-07-04` / `D-2026-08-08-02` に従い、何も継承せず自分で叩いた。結果は 2 経路とも同一の signature である。**

| probe | エンドポイント | 結果 |
|---|---|---|
| **A** | **`GET /colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 43 690 B / `file` は HTML。md5 `b1643ae16fe7c01e6ab6ce73bbd15a7a`。**🔴 **本文に `TSPD` ×5、`captcha` ×2、`image/png` ×3、`Audio`。可視テキスト = `Please enable JavaScript to view the page content. Your support ID is: … This question is for testing whether you are a human visitor and to prevent automated spam submission. Audio is not supported in your browser. What code is in the image?`** |
| **B** | **`POST /colasonline/publicSearchColasBasicProcess.do`（`productOrFancifulName=RIEUSSEC`、期間 2011-01-01〜2025-12-31＝15 年以内）** | 🔴 **HTTP 200 / 48 267 B。md5 `0d41a5350a90f45a4ade6c5edd0524e6`。同一の F5/BIG-IP TSPD interstitial。画像＋音声 CAPTCHA が埋め込まれている** |

🔒 🔴 **CAPTCHA に遭遇したため、この経路を**その時点で停止した**。解答も回避も試みていない。`publicFormDisplay`（ラベル画像への唯一の経路）には**一度も到達していない**。**
🔴 **したがって COLA については **not retrieved** と記録する。**not registered ではない。**
🔴 ⚠️ **Batch 21 の兄弟エージェントの報告への追加情報 —— 本 run では `publicFormDisplay` だけでなく **基点の `publicSearchColasBasic.do` そのもの**が challenge を返した。バイト数（43.7 KB / 48.3 KB）は報告された ~44–50 KB のレンジに収まる。「action 単位」という一般化は、少なくとも本時点では成り立っていない。**⚠️ **形として記録するのみ。調査していない。**

### 🔴 意図的に取得しなかった URL

| URL | 理由 |
|---|---|
| 🔴 **`rieussec.millesima.com`（✅ 現行サイトの shop リンク先）** | 🔴 **小売（Millesima）。`§2d` により事実源として使用しない。`_sources/chateau-rieussec/IMPORTER_urls_not_ingested.txt` に隔離した** |
| 🔴 **`bordeaux-tradition.com/en/vins/chateau-rieussec-3/`** | 🔴 **négociant。検索結果に現れたが開いていない。同ファイルに隔離** |
| 🔴 **`wineinvestment.com` / `laywheeler.com` / `palmbay.com` / `thewinecellarinsider.com` / `wine-searcher.com` / `commanderieusa.org` / `winespectator.com` / `bordeaux.com`** | 🔴 **小売・評論・アグリゲータ。事実源として全面却下。同ファイルに隔離** |
| 🔴 **`en.wikipedia.org/wiki/Château_Rieussec`** | 🔴 **Wikipedia はプロジェクト全体で禁止。検索結果に現れたが開いていない** |
| ⚠️ **`lafite.com` の CSR / B Corp 関連 PDF（read 頁からリンクあり）** | ⚠️ **時間内に到達できなかった。B Corp の日付は read 頁本文から取った。**🔴 **「取得しなかった」であって「存在しない」ではない** → §Open Questions 6 |

**キャッシュ先**: `research/producers/_sources/chateau-rieussec/`（gitignored）
（`insee_*.json` ／ `agencebio_*.json` ／ `hve/hve.csv` ／ `inao/cdc_*.pdf` ＋ `cdc_sauternes.txt` ／ `cdx/*.html` ＋ `cdx_*.txt` ／ `labels/*.png` ／ `cola/probeA.html` `probeB.html` ／ `rieussec_fr.html` `rieussec_com.html`）

---

## Confidence

reached_70: YES
estimated_completeness: 82%
confidence: Medium-High

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **瓶詰め法人を SIREN `471204503` で確定し、生産の établissement を SIRET `47120450300018` まで下ろした。所有連鎖を 🏛 登録の `dirigeants` で 3 階層（471204503 ← 805105194 ← 308382928 ← Saskia de Rothschild）まで閉じた。**🔴 **`CDX-43` を 767 件 → 01.21Z 21 件 → ジロンド 1 件まで絞り、`rieussec.fr` が役場サイトであることを実測した。**⚠️ **持分比率は登録が公表しないので unconfirmed のまま** |
| ⚠️ **Overview** | ⚠️ **Medium-High** | ✅ **面積・土壌・収穫・草生・所有年が造り手（親会社）の現行文で取れた。**⚠️ **ただし面積・土壌・セパージュが造り手内部で 2〜3 通りに割れており（`CDX-30`）、どれも丸められない** |
| ⚠️ **History** | ⚠️ **Low-Medium** | 📄 **18 世紀のカルメル会・1868 年 Cocks・1984 年 DBR 取得・2023 年 B Corp は取れた。**🔴 **しかし 1868〜1984 の間がほぼ空白で、造り手が Rieussec 単体の年表を公開していない。第三者の歴史記述は採用していない** |
| 🔴 **Location** | 🔴 **High** | 🔴 **AOC Sauternes CDC を consolidated 版で全面取得し、`file` → 本文 AOC 名 → md5 の 2 段チェックを 4 候補すべてに実施。うち 1 本が Barsac の decoy であることを摘出した。**🔴 **Fargues が 5 コミューンの 1 つであることを法令の列挙で確認。**🔴 **1855 年格付けを格付け機関の一覧と法令テキストの 2 系統で確定し、`Premier Cru` の 3 語に固定した** |
| 🔴 **Farming** | 🔴 **Medium-High** | 🔴 **Agence Bio を SIRET 完全一致で引き（陽性対照つき）、HVE を公式 annuaire 25 445 行で確認した。3 認証すべての日付を押さえ、2020 に届かないことを確定した。**🔴 **同名別法人の HVE 認証（ミネルヴォワ）を分離した。**⚠️ **Demeter / Biodyvin は照会していない。「持っていない」とは言っていない** |
| ⚠️ **Winemaking** | ⚠️ **Low-Medium** | 📄 **樽熟期間・新樽比率・年産・供出温度・非生産年が旧サイトで取れた。**🔴 **しかし発酵の実務についての造り手の記述に到達しておらず、樽熟期間と年産は 📄 と 🏛 UGCB で食い違う。2020 の数値は皆無** |
| ⚠️ **Style** | ⚠️ **Low** | ✅ **`R` についての技術責任者の一言と、📄 Carmes の柑橘系の記述しか無い。**🔴 **グラン・ヴァンの官能記述は 📄 の per-vintage ノート（最新 2010）しか存在せず、2020 は空である。第三者は使えないので個別のノートは書いていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **OBP 1 行を「AOC Sauternes / 2020 / Château Rieussec のワイン」まで確定し、`R de Rieussec` をラベルの `BORDEAUX BLANC SEC` で排除した。**🔴 **`_parts.label = null` を `absent` と、ラベル画像 2 枚＋メニュー節内 9 行＋隣接節の陽性対照の 3 点で決着させた。**🔴 **残る曖昧さ（Carmes と区別できない）を `producer` 欄の過積載として正しく切り分けた。**⚠️ **グラン・ヴァンのラベル画像だけ取得できていない** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 件全走査で「absent everywhere」を確定し、matcher 側 112 producer id にも無いことまで確認した（William Fèvre 型との区別）。**🔴 **collision 2 件の**実際のフィールド**を特定し、ブリーフの前提を訂正した。**🔴 **d'Yquem の未決着（2 級 12 か 15 か）を法令テキストで閉じた。**🔴 **工学的所見 2 件を記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say 11 項目。2020 の数値を言わせない、認証をヴィンテージに結ばせない、階級を d'Yquem と混同させない、Carmes と断定的に区別させない、役場サイトを公式サイトと呼ばせない、の 5 経路を塞いだ** |
| **総合** | 🔴 **Medium-High — staff-usable。reached_70: YES（~82%）。** | **卓上で嘘をつく経路は塞いである。言えるのは「Fargues と Sauternes の境、Yquem の隣の 85 ha、1855 年ソーテルヌの Premier Cru、1984 年から DBR Lafite、複数回の選別摘み、全面草生」までで、ここはすべて造り手か法令か格付け機関で裏づけがある。**<br>**欠けているのは ① 2020 の造り手データ（度数・残糖・セパージュ・収穫日・官能）、② 発酵の実務、③ 1868〜1984 の沿革、④ グラン・ヴァンのラベル実物、⑤ COLA。**<br>🔴 **①②③⑤ は「言わない」で回避でき、④ は物理ラベルで決着する。**<br>⚠️ **80% に届かない主因は Style と Winemaking と History であり、いずれも**造り手が公開をやめた**ことに起因する。証明された不在であって、調査の手抜きではない。** |

---

## Open Questions

1. 🔴 **【物理ラベル・タスク】目の前のボトルは `Château Rieussec` か `Carmes de Rieussec` か。**
   🔴 **メニューの `Rieussec / Sauternes / 2020` は両方と整合する。ラベルの一番上の行を読めば 1 秒で決まる（`CHÂTEAU RIEUSSEC` か `CARMES DE RIEUSSEC` か）。**
   🔴 **`$430` はグラン・ヴァンを示唆するが、価格は証拠として弱い。**

2. ⚠️ **畑の面積は 85 ha か 92 ha か。土壌の記述はどちらが現行か。**
   ⚠️ **✅ 現行 `85 hectares` / `sandy gravel (80%) and clay (20%)` に対し、📄 2009 年の旧サイトは `92 hectares` / `gravel interspersed with lime`。**
   ⚠️ **面積が減ったのか、計測基準（植栽面積／生産面積）が違うのかを述べる資料に到達していない。d'Yquem では同じ問いが「年により生産面積が動く」で説明されたが、Rieussec 側にその説明は無い。**

3. 🔴 **造り手はいつ、なぜ per-vintage の公開をやめたのか。**
   📄 **旧サイトはグラン・ヴァン 1996–2010、Carmes 2002–2011、R 1999–2012 の per-vintage 頁と「瓶詰め時ノート」を持っていた。**
   ✅ **2023 年以降の現行サイトは Rieussec について 6 頁しか持たず、年号を 1 つも出さない。**
   🔴 **DBR 買収（1984）が原因ではない —— 買収後 20 年以上 per-vintage を出していたからである。原因はサイト刷新である可能性が高いが、断定しない。**
   🔴 **Batch 21 の兄弟ドシエ（William Fèvre）が報告した「買収後にデータが痩せる」とは**別の機序**である。両者を同じ形として扱わないこと。**

4. ⚠️ **2020 年当時の技術責任者・支配人は誰か。**
   📄 **2009 年 = Charles Chevallier（Technical Director of the Domaines）／ Frédéric Magniez（Estate Manager）。**
   ✅ 🏛 **現在 = Olivier Trégoat（Technical Director）／ Mathieu Crosnier（Estate Manager）。**
   ⚠️ **2020 年時点を述べる資料に到達していない。交代年も不明。**

5. ⚠️ **発酵はどこで行われるか（樽か、タンクか）。**
   📄 **旧サイトの `The cellar` 頁は Wayback CDX に URL が存在するが、本 run では本文まで到達していない。**
   🏛 **CDC は Sauternes 一般について `souvent effectuée en barriques` と書くが、これは AOC の一般記述であって Rieussec の実務ではない。**
   📄 **`R` については `20% of fermentation takes place in barrels` と明記があるので、グラン・ヴァンについても記述が存在した可能性が高い。**

6. ⚠️ **B Corp の認証範囲は Rieussec 単体か、DBR グループ全体か。**
   ✅ **`Rieussec joined the B Corp community in December 2023.` としか書かれていない。**
   🔍 **`chateau-lafite-rothschild.md` は `2023/12 B Corp 認証取得（グループ 9 ドメーヌ）` と記録している。**⚠️ **両者が同じ認証を指すのか、Rieussec が独立した認証主体なのかを述べる一次資料（B Lab の登録簿、DBR の CSR 報告書 PDF）に到達していない。**🔴 **read 頁からリンクされている `CSR Report Focus (PDF)` を取得していない。**

7. 🔴 **`Château de Cosse` は現在も存在するか。**
   📄 **旧サイトは Rieussec の 4 本目の Sauternes として列挙し、per-vintage 頁が 1999–2011 で存在する。**
   ✅ **現行サイトは 3 本（Rieussec / Carmes / R）しか挙げない。**
   🔴 **廃止されたのか、単に掲載をやめただけなのかが不明である。**⚠️ **もし現存するなら、メニューの `Rieussec / Sauternes` の曖昧さは 3 択になる（ただし `de Cosse` は `Rieussec` を名乗らないので `producer_heading` では分離される）。**

8. 🔴 **【工学】非 UTF-8 の公的登録に対する陰性主張を、どう保証するか。**
   🔍 **HVE 公式 annuaire（latin-1、25 445 行）に対し `grep -i "rieussec"` が exit 1 を返したが、実際には 2 行が存在した。`grep` による陽性対照も同じ偽陰性を踏むので、対照が対照にならない。**
   🔴 **本プロジェクトの「陰性には陽性対照を」という規律は、**対照が同じ経路を通る**場合に無効化される。エンコーディングを明示したパーサでの再走査を運用に組み込むべきかは設計判断である。CTO に上げる。**

9. ⚠️ **【工学】`robots.txt` が全許可なのに CDN が全拒否する場合、何が binding か。**
   ✅ **`lafite.com/robots.txt` は `Disallow:` が空である。しかし Akamai が curl を 403 で拒み、`robots.txt` 自体すら curl で読めない。**
   🔴 **本 run は WebFetch のみに限定し、突破を試みなかった。コストは生 HTML を保持できなかったこと（ラベル画像 URL・DOM の検分不能）である。**
   ⚠️ **`CDX-45`（ToS が robots.txt より厳しい）とは別の形である。法的解釈は行っていない。判断は Akio に委ねる。**

10. 🔴 **canonical にソーテルヌを何軒入れるか。**
    🔍 **canonical の `subregion == "Sauternes"` は 9 件、全件 d'Yquem である。**
    🏛 **1855 年格付けのソーテルヌ／バルサックは 27 軒、うち Premier Cru は 11 軒。**
    🔴 **Rieussec は OBP が現に売っている 1 本目のソーテルヌ Premier Cru である。canonical の設計上、格付け軒数を基準に埋めるのか OBP の在庫を基準に埋めるのかは方針判断である。**
