# Vincent Bernard

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴🔴 **canonical に本生産者は存在しない —— これは matcher の取り落としではなく、真正の GAP である（自分で数えた）。**
> 🔍 canonical（`migration/out/export/db_wine_canonical.json`、**実測 928 要素**）に `producer == "Vincent Bernard"` を持つレコードは **実測 0 件**。
> 🔍 **928 レコードを 1 件ずつ JSON 全文字列化した走査でも、`vincent bernard` は 0 件。**本リポジトリが過去に生産者の隠れ場所として実測した **5 つの locus すべてで 0** である:
>
> | locus | 値を持つレコード数 | `bernard` または `vincent` を含む | `vincent bernard` を含む |
> |---|---|---|---|
> | `producer` | 928 / 928 | 4 | **0** |
> | `classification` | 856 / 928 | 0 | **0** |
> | `subregion` | 928 / 928 | 0 | **0** |
> | `name` | 928 / 928 | 0 | **0** |
> | `id` | 928 / 928 | 2 | **0** |
>
> 🔍 **上記「4」「2」は全て別人・別物である**（`producer` 側 4 件 = `Bernard Moreau et Fils` / `Vincent Paindavoine` / `Domaine Le Petit Saint Vincent`、`id` 側 2 件 = `petit-saint-vincent-pelo` / `petit-saint-vincent-lyzieres`）。**混入は 0。**
> 🔍 canonical の `producer` 異なり数は **実測 383**。⚠️ **384 は引用しない**（`CDX-69`）。🔴 **intake の `evidence` 行はまさにその 384 を刷っている** → `CDX-248`。
> 🔍 canonical の Champagne レコードは **実測 285 件 / 生産者 84 人**。うち Ambonnay に言及するものは 24 件（`Egly-Ouriet` 11・`Marie-Noëlle Ledru` 1 ほか）。**本生産者はそこに居ない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`champagne-vincent-bernard.com`） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・`geo.api.gouv.fr`・INAO cahier des charges・HVE annuaire (data.gouv)・Agence Bio opendata・TTB COLA・RDAP） ／ `🏢` **機関発行者**（Vignerons Indépendants annuaire —— **本件では排除の用途にのみ使用**） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:baad799423` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` | `Grand Cru Extra Brut` | 2020 | $400 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔴 **ブリーフの記載と intake 実体が食い違う（rule 12）。**ブリーフは `proposed_canonical_producer : "Vincent Bernard"` と書くが、**実ファイルは `proposed_canonical_producer: null` かつ `proposed_canonical_producer_id: null`** である。**本書は実ファイルを採る。**`normalized_cuvee` は `"Extra Brut"`（ドザージュ語）、`_parts.label` は `null`、`_parts.rank` は `"Grand Cru"`。**キュヴェ名は 1 文字も刷られていない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`CDX-176` に従い `prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=champagne-vincent-bernard.com&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,length&collapse=urlkey&limit=6000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **79** |
> | 日付幅 | **2021-11-27 → 2023-12-01** |
> | ステータス内訳 | 200:76 / 301:3 |
> | ホスト内訳 | `www.champagne-vincent-bernard.com` 76 ／ `champagne-vincent-bernard.com` 3 |
> | 年別 | 2021:3 ／ 2022:12 ／ 2023:64 |
> | PDF | 0 |
> | 🔴 **OBP のヴィンテージ（2020）を挟む捕捉** | **無い。**最古の捕捉は **2021-11-27**、ドメイン登記は 🏛 RDAP で **2019-12-09**。**2020 年収穫期の頁は 1 枚も残っていない。** |
> | 🔴 **旧版に残る当該ワインの直接資料** | **0 本。**79 URL は現行 sitemap の 39 URL と `.php` 付き旧 URL の同一集合であり、**キュヴェ頁は 2022 年捕捉・2023 年捕捉・2026 年現行のすべてで `brut-premier-cru` / `prestige-premier-cru` / `rose-premier-cru` の 3 本で不変。**「Grand Cru」「Extra Brut」「Blanc de Noirs」「millésime」を名に持つ頁は**過去にも現在にも存在しない。** |
> | 🔴 **`/mentions.php` の捕捉** | **0 本**（後述の `CDX-45` と整合。Wayback も当該 path を保持していない） |
> | 辞退した URL（`CDX-45`） | **1 本**（下記・**実測コスト 0**） |
>
> 🔴 **`CDX-45` の判定 —— 辞退 1 本・実測コスト 0（「制限外の兄弟 path が同じ情報を運んでいた」側の事例）**
> ✅ `https://www.champagne-vincent-bernard.com/robots.txt`（**HTTP 200・104 B**）本文を目視確認（`CDX-156` の「SPA 殻が返る」型ではない）:
> ```
> User-agent : *
> Disallow : /mentions.php
> Sitemap: https://www.champagne-vincent-bernard.com/sitemap.xml
> ```
> 🔴 **禁止されているのは `/mentions.php` ただ 1 本であり、それは本来「経路 ③（登記 siège との一致）」を閉じるための頁である。**本書は**取得しなかった。**
> ✅ **にもかかわらずコストは 0 だった。**`sitemap.xml` が宣言する **39 URL は全て許可**されており、**そのうち取得した 9 頁すべてのヘッダ・フッタに `3, Rempart du Nord / 51150 Tours-sur-Marne` が刷られている。**さらに `/contact`（許可・35,868 B）は **`Siège Social : 3, Rempart du Nord / 51150 Tours-sur-Marne`** と明示する。**経路 ③ は制限外の path だけで閉じた。**
> ⚠️ **失われたのは「SIREN の直接印字」「ホスティング事業者」「再利用条項」の 3 点のみ**で、SIREN は 🏛 SIRENE 側から住所一致で復元できた。**被覆損失 0。**
> ⚠️ **この `robots.txt` はコロンの前に空白を置く（`User-agent : *` / `Disallow : /mentions.php`）**。RFC 9309 の書式ではなく、厳格なパーサはこのファイルを「規則なし」と解釈しうる。**本書は最も保守的な解釈（＝禁止が有効）を採った。** → `CDX-256`
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性（`CDX-93` / `CDX-185`）—— 3 経路のうち ③ が閉じ、① と ② は閉じなかった**
>
> 🔴🔴 **`Vincent Bernard` はフランスで最もありふれた人名の組み合わせの 1 つである。**🏛 `recherche-entreprises` で `q=Vincent Bernard`（無フィルタ）は **`total_results: 7,447`** を返す。**「ドメイン文字列がそれらしい」で採ることは本件では特に危険であり、行っていない**（ドメイン推測は本プロジェクト通算 0/40）。
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 機関ディレクトリの外部リンク | 🏢 Vignerons Indépendants の annuaire に **`CHAMPAGNE VINCENT B.`** が在るが、**これは別人である**（下記）。**本生産者を収載する機関ディレクトリは発見できなかった。** | ❌ **閉じず** |
> | ② 公的フィシュ本文のメールドメイン | ✅ サイトが刷るメールは **`champagne.v.bernard@orange.fr`** ——**ISP の汎用ドメインであり、当該ドメインを裏づけない。** | ❌ **閉じず** |
> | ③ 🏛 **RDAP ↔ 登記 siège の一致** | ✅ サイト全頁が **`3, Rempart du Nord / 51150 Tours-sur-Marne`**、`/contact` は **`Siège Social :`** と明示。🏛 SIRENE: **SIREN `343868931` = `VINCENT BERNARD`／siège SIRET `34386893100035`／`3 RUE DU REMPART NORD 51150 TOURS-SUR-MARNE`／NAF `01.21Z`／état `A`。**🏛 RDAP（`rdap.verisign.com`）: `CHAMPAGNE-VINCENT-BERNARD.COM`・**registration `2019-12-09T09:57:32Z`**・registrar `Gandi SAS`・NS `*.GANDI.NET`。 | ✅ **閉じた** |
>
> 🔴🔴 **【排除した衝突】`CHAMPAGNE VINCENT B.` は本生産者ではない。**🏢 Vignerons Indépendants の会員フィシュ本文: **`Jean-Michel BERNARD / Route De Bar Sur Aube 10200 BAROVILLE France / A.O.C Champagne`**、銘柄は **`Champagne B. VINCENT`**。**姓 `BERNARD`・銘柄語 `VINCENT`・AOC Champagne・HVE 認証持ちという 4 点が一致する完全な罠**だが、**名は Jean-Michel、所在はオーブ県バロヴィル（コート・デ・バール）であり、Marne の本生産者とは別法人・別人である。**ドメイン `champagnevincentb.com` も別物。
> ⚠️ **その他に排除したもの**: 🏛 `SCEV ALAIN BERNARD ET FILS`（SIREN `348334301`・`116 RUE DANIELLE CASANOVA 51530 DIZY`・1988-10-11・NAF `01.21Z`・état `A`）—— **Dizy は本生産者の畑がある村であり、`Alain Bernard` 名義の Champagne Grand Cru Blanc de Noirs が流通しているため紛れやすい。**🔴 **だが dirigeants は `BERNARD BENOIT ARTHUR`（生 1966-02）・`BERNARD ARTHUR JOSEPH GABRIEL`（生 2002-09）・`BERNARD PIERRE ALAIN GEORGES`（生 2002-09）の 3 名で、`Vincent` は居ない。**別法人・別家系である。
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Vincent Bernard` ／ `Grand Cru Extra Brut` ／ 2020 ／ $400 | 🔍 OBP |
| 造り手の自称 | **`Champagne Vincent Bernard`**（全頁の `<title>` および本文） | ✅ |
| 法人 | **`VINCENT BERNARD`**（SIRENE `nom_complet`・`nature_juridique 1000` ＝ **個人事業主**） | 🏛 |
| SIREN / siège SIRET | **`343868931`** ／ **`34386893100035`** | 🏛 |
| 設立 / 状態 | **1988-01-01** ／ **`A`（活動中）・`date_fermeture` 無し** | 🏛 |
| NAF | **`01.21Z` Culture de la vigne**（NAF2025 では `01.21Y`） | 🏛 |
| 本人 | **`BERNARD VINCENT`・生年月 `1966-03`** | 🏛 |
| siège 住所 | **3 rue du Rempart Nord, 51150 Tours-sur-Marne**（コミューン INSEE `51576`） | 🏛 ✅ |
| 過去・従属の établissement | 🏛 **`20 BOULEVARD DES FOSSES DE RONDE 51150 AMBONNAY`**（SIRET `…019`・**ancien siège**・`date_fermeture 2010-03-31`）／🏛 **`51160 HAUTVILLERS`**（SIRET `…027`・`2010-03-31` 開始・état `F`） | 🏛 |
| 取引区分（自称） | **`vigneron-coopérateur`**（`récoltant` の語はサイトに 0 回） | ✅ |
| 世代 | **5 代**（「transmis de père en fils depuis cinq générations」） | ✅ |
| 雇用規模 | **`tranche_effectif_salarie: 01`（1–2 名）・2023 年** | 🏛 |
| ドメイン | `champagne-vincent-bernard.com`（**2019-12-09 登記**・Gandi・静的 `.php` サイト） | ✅ 🏛 |
| 米国輸入者 | **`BONHOMIE WINE IMPORTS LLC`（NJ-I-15142・3 Vose Ave Ste 201, South Orange, NJ 07079）** | 🏛 COLA |

🔴🔴 **【本書の最重要の留保】「OBP のボトル」と「上表の法人」を結ぶ公的文書は 1 通も見つかっていない。**
🏛 **TTB COLA は brand name `VINCENT BERNARD` の存在を証明するが、フランス側の生産者名も住所も記載しない**（COLA が刷るのは輸入者のみ）。
✅ **造り手の署名層は、本 OBP 行のワインについて 1 文字も書いていない**（§Important Cuvées）。
🔍 **同一性を支持する測定**: ① 名が完全一致 ② AOC Champagne の viticulteur ③ 🏛 SIRENE の établissement が **Ambonnay と Hautvillers** に在る ④ ✅ サイトが挙げる畑の村 **Ambonnay / Hautvillers / Cumières / Dizy / Cramant** は、米国流通側が「Vincent Bernard」に帰する 5 村と**順序まで含めて同一集合**である。
🔴 **同一性に反する測定**: ① ✅ 自称は **`vigneron-coopérateur`**（協同組合経由）であり、公表 3 キュヴェはすべて **`Champagne de cuvée`**。**récoltant として自家醸造・自家熟成のミレジメを出す姿ではない。** ② 公表レンジは **すべて Premier Cru・すべて NV**。**Grand Cru も Extra Brut も millésime も存在しない。**
⚠️ **したがって本書は「同一である」とも「別人である」とも述べない。**→ §Staff Notes ⚠️①、§Open Questions 1、**物理ラベル課題（CIVC matricule の接頭辞 `RM` / `RC` / `NM` を読めば 1 回で決着する）。**

⚠️ **🏛 SIRENE の不在は自然人については有効な不在ではない。**個人事業主は `statut_diffusion` を非公開に設定でき、API の既定応答から消える。**「Champagne に Vincent Bernard という登記は 1 件しかない」は言えない。**

---

## Overview

✅ **`Champagne Vincent Bernard` は、マルヌ県トゥール＝シュル＝マルヌ（51150）に siège を置く家族経営の造り手である。**自称は **vigneron-coopérateur**、**父から子へ 5 代**。

✅ **畑は 5 村に分散する**: 「Les parcelles de vigne cultivées par Vincent Bernard se situent toutes au cœur du vignoble, en **premiers et grands crus** sur les terres des communes d'**Ambonnay, Hautvillers, Cumières, Dizy et Cramant**.」
🔍 **この 5 村を法令に照らすと 2 群に割れる（§Location で本文確認）**: **Ambonnay と Cramant は grand cru**（CDC II b）、**Hautvillers・Cumières・Dizy は premier cru 止まり**（CDC II c）。**造り手の「premiers et grands crus」という書き方は法令と正確に整合している。**

✅ **3 品種すべてを栽培する**: ピノ・ノワール、ピノ・ムニエ、シャルドネ。
⚠️ **面積・年産本数・区画数を造り手は公表していない。**🏛 SIRENE の雇用区分が `01`（1–2 名）であること以外に規模の一次値は無い。**流通側に「3 ha 強」という数値が在るが、本書は採らない**（出典が小売・輸入者であり、公式ソースのみの原則に反する）。

🔴 **上記はすべて「この法人」についての記述であって、「OBP のボトル」についての記述ではない。**§Identity の留保を参照。

---

## History

✅ **「c'est une histoire familiale… c'est aussi un savoir-faire unique transmis de père en fils depuis cinq générations.」**——**5 代**の家族経営を自称する。⚠️ **年代・世代名・創業年の一次記載は無い。**

🏛 **登記が示す年表（造り手の記述より細かい唯一の層）**
- **1988-01-01** 個人事業として登録（NAF `01.21Z`）。当初の siège は **アンボネー（20 boulevard des Fossés de Ronde）**。
- **2010-03-31** アンボネーの établissement を閉鎖（`date_fermeture 2010-03-31`）、**同日付でトゥール＝シュル＝マルヌの現 siège と オーヴィレール の établissement が起票**されている。**＝ 2010 年に本拠をアンボネーからトゥール＝シュル＝マルヌへ移している。**
- **2019-12-09** ドメイン `champagne-vincent-bernard.com` 登記（🏛 RDAP）。
- **2025-07-22** 🏛 TTB が brand `VINCENT BERNARD` の COLA 2 件を承認。

🔴 **`CDX-129` の型（ヴィンテージを造った法人がもう存在しない）は立たない。**当該法人は 1988 年以来 `A` であり、**2020 年収穫時に確実に存在していた。**

⚠️ **流通側に「9 世代」「Marie-Noëlle Ledru に見出され、彼女の畑 0.5 ha を任され、2020 年から彼女の指導のもとで自家醸造を始めた」という物語が流布している。**🔴 **本書はこれを採らない。**出典は輸入者・小売の散文のみであり、✅ 造り手自身は **5 代**としか書かず、**Ledru の名も、自家醸造の開始も、1 文字も書いていない。**🏛 登記にも Ledru との関係を示すものは無い（🏛 `CHAMPAGNE MARIE NOELLE LEDRU` SIREN `392276549`・Ambonnay・1993 年設立・état `A` は実在するが、**両者を結ぶ公的記録は無い**）。→ ❓ Open Questions 2

---

## Location

🏛 **コミューン同定（`CDX-183` 型の drift を回避するため `geo.api.gouv.fr` で実測）**

| 村 | INSEE | 郵便番号 | 人口 |
|---|---|---|---|
| **Tours-sur-Marne（siège）** | **`51576`** | 51150 | — |
| Ambonnay | **`51007`** | 51150 | 941 |
| Hautvillers | **`51287`** | 51160 | 608 |
| Cumières | **`51202`** | 51480 | — |
| Dizy | **`51210`** | 51530 | 1,482 |
| Cramant | **`51196`** | 51530 | 871 |

🔴🔴 **私は最初 Ambonnay を `51009` と推定し、それは誤りだった。**`51009` は **Anglure**（郵便番号 51260）である。**誤った `code_commune` は「エラーを返さず」、既知陽性（`q=LEDRU`）に対して `total_results: 0` を返し、同時に無関係な Anglure の企業を平然と列挙した。**正しい `51007` では `q=LEDRU` が **7 件**（うち 5 件が Ambonnay 所在）を返す。**facet の実在を既知陽性で証明するまで、count も 0 も信じてはならない。** → `CDX-250`

🔴🔴 **【格付け】法令本文を自分で読んだ。「Grand Cru」という印字は、Ambonnay または Cramant 産であれば法的に成立しうる。**
⚠️ **本書はこの判定をリポジトリ内の既存ドシエから引き写していない。**PDF を自分で取得し、`pdftotext -layout` で抽出し、**II 章 b) と c) の全文を読んだ。**（結果として `research/producers/jean-velut.md` が引く II b) の本文は、私が抽出した本文と一致した。**その節に限れば、リポジトリの記述は正しい。**）

🏛 **出典**: `https://extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（**928,728 B**・md5 `c0d8200339c7f377e53f7558c2424ee1`・2022 年 2 月 9–10 日 comité national 意見に基づく PNO）

**抽出の生存証明（`CDX-132` 対策・81,701 字）**: 文書内対照語 `commune` 28、`Aube` 5、`Ambonnay` 1、`Cramant` 1、`Hautvillers` 1、`Dizy` 1、`CHAMPAGNE` 2。**ダイアクリティカル除去の前後でカウント不変**（`Cumieres` は除去後に 1 = `Cumières`）。**`CHAM PAGNE` 型の空白注入は 0 件。**
⚠️ **`Tours-sur-Marne` は素の文字列検索で 0 件、`\s*-\s*` 正規化後に 1 件になる。**——**PDF が行末でハイフンを折り返しており（`Tours-sur-` / `Marne`）、正規化しないと「不在」と誤読する。**`CDX-132` の型が本文書でも再現した。

🏛 **II. ― Dénominations géographiques…, b)**（grand cru ＋ premier cru を名乗れる村）:
> `« En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions " grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy. »`

🏛 **II. c)**（premier cru のみ）:
> `« … Avenay-Val-d'Or, Bergères-lès-Vertus, Bezannes, Billy-le-Grand, Bisseuil, Chamery, Champillon, Chigny-lès-Roses, Coligny (Val-des-Marais), Cormontreuil, Coulommes-la-Montagne, Cuis, Cumières, Dizy, Ecueil, Etrechy, Grauves, Hautvillers, Jouy-lès-Reims, Ludes, Mareuil-sur-Ay, Les Mesneux, Montbré, Mutigny, Pargny-lès-Reims, Pierry, Rilly-la-Montagne, Sacy, Sermiers, Taissy, Tauxières, Trépail, Trois-Puits, Vaudemanges, Vertus, Villedommange, Villeneuve-Renneville, Villers-Allerand, Villers-aux-Nœuds, Villers-Marmery, Voipreux et Vrigny. »`

🔍 **本生産者の 5 村を上の 2 節に当てると**:

| 村 | II b)（grand cru 可） | II c)（premier cru のみ） |
|---|---|---|
| **Ambonnay** | ✅ **在る** | — |
| **Cramant** | ✅ **在る** | — |
| Hautvillers | ✗ | ✅ 在る |
| Cumières | ✗ | ✅ 在る |
| Dizy | ✗ | ✅ 在る |
| （siège の Tours-sur-Marne） | ✅ **在る** | — |

🔴 **法令上の帰結（法文の読みであって、このボトルについての主張ではない）**: `grand cru` の表記は **「その村の領域で収穫された葡萄から造られたワイン」** に対して認められる。したがって **Grand Cru を名乗る Blanc de Noirs は、Ambonnay（および／または Cramant・Tours-sur-Marne）の葡萄のみで構成されていなければならない。**Hautvillers・Cumières・Dizy の果実が入れば `grand cru` は名乗れない。
🔍 **本生産者の 5 村のうち、ピノ・ノワールの grand cru 産地として最も蓋然性が高いのは Ambonnay である**（Cramant はシャルドネの村）。⚠️ **ただし造り手も 🏛 も、このボトルの村を述べていない。**→ **物理ラベル課題。**

⚠️ **「Grand Cru」は品質の等級ではなく、法令が列挙した村の名を補足表示できる制度である。**⚠️ **CDC IV は生産地域そのものを列挙せず、`« les territoires délimités par l'article 17 de la loi du 6 mai 1919 »` に委任する**（例外規定のみコミューン名を挙げる）。**「CDC はコミューンを列挙する／しない」は節を指定せずには真偽が決まらない**（`CDX-196` (b) の再確認。II b / II c は列挙する、IV は列挙しない）。

---

## Farming

✅ **造り手の唯一の栽培記述（`/le-savoir-faire` 全文の要旨）**:
> `« Dans les vignes, à Hautvillers comme à Ambonnay, Vincent Bernard a opté pour une solution intermédiaire entre méthode traditionnelle et viticulture biologique pour entretenir les vignes et faire pousser la plante dans de bonnes conditions. L'objectif étant de laisser une terre et un vignoble fertile pour les futures générations… »`

🔴 **これは「有機ではない」と造り手自身が明示している文である。**「伝統的手法と有機栽培の**中間の解**」——いわゆる lutte raisonnée の位置取りである。
✅ **年間作業として挙げるのは剪定（taille・冬）／ liage・ébourgeonnage・relevage（春）／ palissage・rognage・vendange（夏）のみ。**⚠️ **被覆作物・耕起・施肥・防除剤・生垣について造り手は一切書いていない。**

🏛 **認証（rule 10：範囲・期日・主体の 3 点）—— 有効な認証は 1 件も確認できなかった**

| 認証 | 実測 | 陽性対照 | 判定 |
|---|---|---|---|
| **有機（Agence Bio）** | siège SIRET `34386893100035` を `opendata.agencebio.org/api/gouv/operateurs/?siret=` に照会 → **`nbTotal: 0`** | **同一パラメータで `82226934600018`（`ACTORIUS`）→ `nbTotal: 1`** | 🏛 **有効な不在** |
| **HVE（data.gouv 登録簿）** | `annuaire-des-exploitations-hve-juin-2025.csv`（**3,240,226 B**・**`utf-8` デコード失敗 → `cp1252` で成功**・`csv.DictReader` delimiter `;` で **25,329 行**）。**`VINCENT BERNARD` を含む行 0。**`BERNARD` を含む行 202 / `TOURS-SUR-MARNE` を含む行 11 —— **いずれにも本経営体は無い。** | **同ファイルで `CHAMPAGNE JEAN VELUT`（`9, RUE DU MOULIN` / `10300` / `MONTGUEUX` / 認証日 `02/06/2024`）が 1 行で返る** | 🏛 **有効な不在** |
| **VDC（Viticulture Durable en Champagne）** | ✅ 造り手は名乗っていない | — | 対象外 |

⚠️ **不在は「非認証」を意味するのみで、栽培内容の評価ではない。**✅ 造り手自身が有機を名乗っていないことと整合する。
⚠️ **`grep` は使っていない**（`D-2026-08-05-13`）。**登録簿は Python で明示 decode し、CSV パーサで読んだ。**

---

## Winemaking

⚠️ **造り手は醸造について実質的に何も公表していない。**サイト 9 頁のいずれにも、圧搾・発酵容器・マロラクティック発酵・リザーヴワイン・ティラージュ・デゴルジュマン・ドザージュの数値は **1 つも無い。**

✅ **公表されているのは 3 キュヴェそれぞれの「熟成年数の下限」だけである**（§Important Cuvées の表）。
✅ **3 キュヴェとも `Champagne de cuvée` と記される。**🔍 これは ✅ 自称の `vigneron-coopérateur` と整合する語であり、**組合の cuvée からの供給を示唆する。**⚠️ **ただし造り手はこの語を定義しておらず、本書はそれ以上に解釈しない。**

🔴 **OBP 行のワイン（Grand Cru Extra Brut 2020 Blanc de Noirs）の醸造について、造り手の署名層は完全な沈黙である。**
🏛 **唯一の一次情報は TTB COLA が刷る品種欄である**（§Important Cuvées）。**それ以外の技術値（ドザージュ g/L、デゴルジュマン時期、生産本数、区画名）を述べる公的・造り手ソースは 0 件。**
🔴 **流通側にはこれらの数値が流通しているが、本書は 1 つも採らない。**（`CDX-135` / prose 由来の値を一次値に昇格させない）

---

## Style

⚠️ **造り手は 3 キュヴェそれぞれに 1 行の「Conseil de dégustation」しか書かない。**香味語の列挙は無い。

| キュヴェ | ✅ 造り手の全文 |
|---|---|
| Brut Premier Cru | 「Champagne à déguster en toutes occasions, de l'apéritif au dessert」 |
| Prestige Premier Cru | 「Accompagne volontiers les mets les plus raffinés」 |
| Rosé Premier Cru | 「Champagne fruité à déguster à l'apéritif et en accompagnement de viandes rouges…」 |

✅ **品種観（`/le-vignoble`）**: 「le **Pinot Meunier** contribue au caractère et à la spécificité des vins de Champagne de la Vallée de la Marne avec **fruité et souplesse**、le **Chardonnay** de la Côte des Blancs、apportera **finesse et légèreté** et enfin le **Pinot Noir**、**puissance et noblesse**。」
✅ **土壌観（同）**: 「Les vignes sont cultivées sur le **sous-sol calcaire du bassin parisien**。Les sols en fonction des zones sont composés d'**argiles, de marnes et de calcaires divers**。」

🔴🔴 **OBP 行のワインについて、造り手が発した香味語は 1 語も存在しない。**「ピノ・ノワールは puissance et noblesse」は**品種一般**についての造り手の言であって、**このボトルの記述ではない。**→ §Staff Notes ⚠️⑤

---

## Important Cuvées

🔴🔴 **【本ドシエの中心的な発見】造り手が公表するキュヴェは 3 本、すべて Premier Cru・すべて NV であり、OBP 行のワインはそこに無い。**

✅ **造り手の公表レンジ（`/brut-premier-cru`・`/prestige-premier-cru`・`/rose-premier-cru` の全文）**

| キュヴェ | セパージュ（造り手の記載） | 区分 | 熟成 | 容量 |
|---|---|---|---|---|
| **Brut Premier Cru** | **ピノ・ノワール 45% / ムニエ 45% / シャルドネ 10%** | `Champagne de cuvée` | **最低 3 年** | ボトル・ハーフ・マグナム |
| **Prestige Premier Cru** | **ピノ・ノワール 30% / シャルドネ 70%** | `Champagne de cuvée` | **最低 4 年** | ボトルのみ |
| **Rosé Premier Cru** | **ピノ・ノワール 45% / ムニエ 45% / シャルドネ 10%** | `Champagne de cuvée` | **最低 3 年** | ボトルのみ |

🔴 **`Grand Cru`・`Extra Brut`・`Blanc de Noirs`・`millésime`・`2020` のいずれも、現行サイト（39 URL の sitemap 全体）にも 📄 Archive の 79 URL にも存在しない。**
🔴 **価格表も e-boutique も無い。**販売は `/bon-de-commande` と電話・メールのみ。**造り手直販価格と OBP の $400 を比較する材料は無い。**

🏛 **米国ラベル承認（TTB COLA）—— brand `VINCENT BERNARD` は 2 件、同日承認、いずれも fanciful name 空欄**

| TTB ID | Permit | Serial | 承認日 | Brand | Fanciful | Class/Type | **Grape Varietal(s)** | 輸入者 |
|---|---|---|---|---|---|---|---|---|
| `25199001000385` | NJ-I-15142 | 250024 | **2025-07-22** | `VINCENT BERNARD` | **（空欄）** | SPARKLING WINE/CHAMPAGNE | 🔴 **Pinot Noir** | BONHOMIE WINE IMPORTS LLC |
| `25199001000388` | NJ-I-15142 | 250025 | **2025-07-22** | `VINCENT BERNARD` | **（空欄）** | SPARKLING WINE/CHAMPAGNE | **Chardonnay** | BONHOMIE WINE IMPORTS LLC |

🔴 **`_parts.label: null` 問題への回答**: **セクション見出し（`BLANC DE NOIRS`）と COLA の品種欄を突き合わせると、OBP 行が対応しうる COLA は `25199001000385`（Pinot Noir）1 件に絞れる。**——**しかし「キュヴェ名」は依然として存在しない。**両 COLA とも Fanciful Name が空欄であり、**この蔵の輸出ラインには公表された固有名が無い可能性が高い。**
🔴 **さらに絞り込みは不可能である**: COLA はフランス側の生産者名・住所・村名・ドザージュ・ヴィンテージを刷らない。**ラベル画像も本 2 件には添付されていない**（詳細頁の `img`/`href` を機械抽出 → TTB のロゴ 9 点のみ。`CDX-86` の画像 endpoint は踏んでいない）。
🔴 **したがって本 OBP 行は、メニュー上のデータだけでは「どのキュヴェか」に解決できない。**→ **物理ラベル課題を起票する**（下記）。

🔴 **【物理ラベル課題】** 現物ボトルから読むべき 4 点:
1. **CIVC matricule の接頭辞**（`RM` / `RC` / `NM` / `CM`）—— §Identity の RC / RM 矛盾を 1 回で決着させる。
2. **村名の印字**（`Ambonnay` か否か）—— CDC II b) 適合の唯一の確認手段。
3. **キュヴェ固有名の有無**（COLA が空欄である以上、瓶に無い可能性がある）。
4. **ドザージュ g/L・デゴルジュマン月**（`Extra Brut` は 0–6 g/L の帯であり、数値は帯を特定しない）。

⚠️ **TTB COLA の沈黙形態について（`D-2026-08-09-04` の更新）**: 本セッションでは **陽性対照 `BOLLINGER` が `Total Matching Records: 292` で生存**、**`VINCENT BERNARD` は 2 件、`BERNARD` は 32 件を返した**。一方 **`CHAMPAGNE` と `VELUT` は、いずれも `12,548 B` のバイト同一の頁を返しカウントを持たない。**🔴 **すなわち沈黙は session/IP 単位ではなく、検索語ごとに起きている。**（`VELUT` は Batch 26 では 11 件を返していた語である。）→ `CDX-252`

---

## Staff Notes

⚠️ ① 🔴🔴 **「この造り手について」語る前に、造り手とボトルが結ばれていないことを知っておく。**`champagne-vincent-bernard.com` は 🏛 登記と住所一致で真正だが、**そのサイトの造り手は自らを `vigneron-coopérateur` と呼び、Premier Cru の NV を 3 本しか出していない。**本ボトルは Grand Cru・Extra Brut・2020 のミレジメである。**「同じ蔵だ」と断定しない。**聞かれたら「同名の造り手のサイトは在るが、このボトルは載っていない。蔵に確認中」と言う。

⚠️ ② 🔴 **「Marie-Noëlle Ledru の弟子」「9 代目」と言わない。**造り手自身は **5 代**としか書かず、Ledru の名を 1 度も出していない。Ledru 関連の物語の出所は輸入者・小売の散文であり、公的記録にも造り手の署名層にも無い。**（`Marie-Noëlle Ledru` は Ambonnay に実在する別の造り手であり、THÉSEUS canonical にも `ledru-grand-cru-2015` として別レコードで在る。混同すると二重に誤る。）**

⚠️ ③ **「Grand Cru」を品質等級として説明しない。**AOC Champagne の cahier des charges II b) は、**マルヌ県の 17 コミューン**（Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay, Verzy）**の領域で収穫された葡萄のワインに、名称の補足表示を認める制度**である。**格ではなく村の話。**

⚠️ ④ 🔴 **「この蔵の畑は全部グラン・クリュ」と言わない。**造り手が挙げる 5 村のうち **grand cru は Ambonnay と Cramant のみ**で、**Hautvillers・Cumières・Dizy は premier cru 止まり**（CDC II c）。造り手自身も「en **premiers et grands** crus」と正しく書いている。**この 1 本が Grand Cru を名乗る以上、Ambonnay（ないし Cramant）の果実のみのはずだが、村名は未確認である。**

⚠️ ⑤ **香味を語るとき、造り手の言葉は 1 つも無いことを忘れない。**このキュヴェについて造り手は沈黙している。「ピノ・ノワールは puissance et noblesse」は**品種一般**についての造り手の言であって、このボトルの記述ではない。**テイスティングコメントを求められたら、自分で飲んだ言葉として言う。蔵の言葉として言わない。**

⚠️ ⑥ **「ビオ」「オーガニック」と言わない。**🏛 Agence Bio に登録が無く（陽性対照付きの有効な不在）、🏛 HVE 登録簿にも無い（同）。✅ 造り手自身が「**伝統的手法と有機栽培の中間の解**」と書いている。**言えるのはそこまで。**

⚠️ ⑦ **品種は「100% ピノ・ノワール」と言ってよい —— ただし根拠は蔵ではなく米国の登録簿である。**🏛 TTB COLA `25199001000385` の Grape Varietal(s) 欄が `Pinot Noir` 単独。**ドザージュの g/L・デゴルジュマン時期・生産本数は、どの一次資料にも無い。聞かれたら「非公表」。**

⚠️ ⑧ **`Champagne Vincent B.`（オーブ県バロヴィル・`Jean-Michel BERNARD`）と混同しない。**Vignerons Indépendants の会員名簿に載っており、姓も銘柄語も一致するが**別人・別県・別ドメイン**である。

⚠️ ⑨ 🔴 **THÉSEUS の DB にこの生産者は存在しない。**canonical 928 レコードの全 locus で 0 件。**端末で引いても出てこないのは不具合ではない。**

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。**

**なし（衝突は 0 件）。** —— 本生産者は canonical に**存在しない**ため、重複も矛盾も定義上ありえない。

🔴 **ただし「衝突なし」は「問題なし」ではない。**本行は **GAP** である。§Header の 5 locus 走査のとおり、`producer` / `classification` / `subregion` / `name` / `id` のいずれにも `vincent bernard` は 0 件。**昇格には新規の producer レコードと新規の cuvée レコードの双方が必要**であり、**そのどちらも、現時点では埋めるべき値（村名・キュヴェ名・ドザージュ）を一次資料が与えない。**→ `CDX-254`

🔍 **matcher の挙動についての記録のみ**: `evidence` は `"canonical 384 生産者に一致・別名・近似いずれも無し: 'Vincent Bernard'"` の 1 行。**結論（不一致）は正しい**が、**母数 384 は誤りで実測 383**（`CDX-69` の再現・`CDX-248`）であり、**`producer_state: unresolved` は「canonical に不在」と「canonical に在るが当たらなかった」を区別しない**（`CDX-253`）。**本行は前者であることを、本書が手で確定した。**

---

## Sources

**✅ 造り手の署名層（`champagne-vincent-bernard.com` — 🏛 登記 siège との住所一致で真正性を確認済）**
- `https://www.champagne-vincent-bernard.com/`（28,909 B）— 自称・vigneron-coopérateur・5 代
- `https://www.champagne-vincent-bernard.com/le-vignoble`（28,639 B）— 5 村・「premiers et grands crus」・3 品種・土壌
- `https://www.champagne-vincent-bernard.com/le-savoir-faire`（28,603 B）— 栽培姿勢・年間作業
- `https://www.champagne-vincent-bernard.com/brut-premier-cru`（28,499 B）／ `/prestige-premier-cru`（28,446 B）／ `/rose-premier-cru`（28,505 B）— 全 3 キュヴェの仕様
- `https://www.champagne-vincent-bernard.com/contact`（35,868 B）— **`Siège Social : 3, Rempart du Nord / 51150 Tours-sur-Marne`**
- `https://www.champagne-vincent-bernard.com/actus`（27,169 B）— **「Pas encore d'actualités.」**（空）
- `https://www.champagne-vincent-bernard.com/robots.txt`（104 B）／ `/sitemap.xml`（6,858 B・**39 URL**）
- 🔴 **辞退**: `https://www.champagne-vincent-bernard.com/mentions.php`（`robots.txt` が明示的に Disallow。**取得していない。実測コスト 0**）

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: **79 URL / 2021-11-27 → 2023-12-01**（200:76 / 301:3）
- 🔴 **本 OBP 行のワインに関する記述は旧版にも 0 件。**キュヴェ URL 集合は 2022 / 2023 / 2026 で不変。

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr` — SIREN `343868931` `VINCENT BERNARD`／siège SIRET `34386893100035`／`3 RUE DU REMPART NORD 51150 TOURS-SUR-MARNE`／NAF `01.21Z`／1988-01-01／`A`／生 1966-03／établissement 3 件（Ambonnay `…019` 閉鎖 2010-03-31、Hautvillers `…027`、Tours-sur-Marne `…035`）。**陽性対照 `q=EARL VELUT&code_postal=10300` → 1 件。**
- `geo.api.gouv.fr/communes` — Ambonnay `51007` / Anglure `51009` / Hautvillers `51287` / Dizy `51210` / Cramant `51196` / Cumières `51202` / Tours-sur-Marne `51576`
- `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（**928,728 B**・md5 `c0d8200339c7f377e53f7558c2424ee1`・25 頁・抽出 81,701 字）— **II b) / II c) 全文を本書で引用**
- `static.data.gouv.fr/…/annuaire-des-exploitations-hve-juin-2025.csv`（**3,240,226 B**・`cp1252`・`csv.DictReader` delim `;`・**25,329 行**）— **`VINCENT BERNARD` 0 行**（陽性対照 `CHAMPAGNE JEAN VELUT` 1 行）
- `opendata.agencebio.org/api/gouv/operateurs/?siret=34386893100035` → **`nbTotal: 0`**（陽性対照 `82226934600018` → `1`）
- `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search` — brand `VINCENT BERNARD` **2 件**（陽性対照 `BOLLINGER` **292 件**）。詳細頁 `viewColaDetails.do?...&ttbid=25199001000385` / `…388`（各 25,175 B）
- `rdap.verisign.com/com/v1/domain/champagne-vincent-bernard.com` — registration **2019-12-09T09:57:32Z**・Gandi SAS・NS `*.GANDI.NET`（登録者情報は GDPR により非開示）

**🏢 機関発行者（本件では排除の用途にのみ使用）**
- `https://www.vignerons-independants.com/annuaire-des-vignerons-independants-de-france/champagne-vincent-b`（71,179 B）— **`CHAMPAGNE VINCENT B.` / `Jean-Michel BERNARD` / `Route De Bar Sur Aube 10200 BAROVILLE`。別人であることの証拠。**

**⚠️ 沈黙・不到達・不採用**
- 🔴 **造り手は本 OBP 行のワインについて完全に沈黙している。**現行 39 URL・旧版 79 URL の全体で 0 件。
- 🔴 **本生産者を収載する機関ディレクトリを発見できなかった**（経路 ① 不成立）。メールは `orange.fr`（経路 ② 不成立）。
- 🔴 **TTB COLA でクエリ語 `CHAMPAGNE` と `VELUT` は 12,548 B のバイト同一頁を返し沈黙した**（同一セッションで `BOLLINGER` は生存）。
- 🔴 **輸入者・小売の散文（「3 ha 強」「9 世代」「Ledru 指導」「区画名」「ドザージュ 4 g/L」「約 2,200 本」「デゴルジュマン 2025 年 2 月」など）は 1 つも採用していない。**公式ソースのみの原則（`feedback_official_sources_only`）。**これらは検証されていない主張であり、本書はその存在のみを記録する。**

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE ＋ ✅ siège 一致 ＋ 🏛 RDAP ／ 🔴 **ボトルと法人を結ぶ公的文書 0** | **55%** |
| Overview | ✅（5 村・3 品種・自称）／⚠️ 面積・本数は非公表 | **65%** |
| History | 🏛 登記の年表（1988 / 2010 / 2019 / 2025）＋ ✅ 5 代 ／⚠️ 年代の一次記載なし | **60%** |
| Location | 🏛 CDC II b) / II c) 本文を自分で読了 ＋ 🏛 INSEE 7 コミューン実測 | **95%** |
| Farming | ✅ 1 段落のみ ＋ 🏛 有機・HVE の**有効な不在**（陽性対照 2 本） | **70%** |
| Winemaking | 🔴 **造り手は完全沈黙。**🏛 COLA の品種欄が唯一の一次値 | **25%** |
| Style | 🔴 **当該キュヴェについての造り手の香味語は 0 語** | **25%** |
| Important Cuvées | ✅ 公表 3 キュヴェは完全記述 ／ 🔴 **OBP 行のキュヴェは公表レンジに無く、COLA も fanciful 空欄** | **50%** |
| Canonical Conflict | 🔍 5 locus × 928 レコードの全走査で GAP を確定 | **100%** |
| **総合** | | **🔴 60%** |

reached_70: NO

**帯**: **Low–Medium**。🏛 は独立に 6 系統（SIRENE / INSEE geo / INAO CDC / HVE / Agence Bio / TTB COLA ＋ RDAP）が生き、いずれも陽性対照付きで測定した。✅ 署名層も真正性が経路 ③ で閉じている。**それでも 70% に達しない理由は情報収集の不足ではなく、2 つの構造的欠落が測定によって確定したことにある**:
1. 🔴 **造り手の署名層が本 OBP 行のワインについて完全に沈黙している。**現行 39 URL ＋ 旧版 79 URL ＋ COLA 2 件 ＋ 登録簿 4 系統を尽くし、**ヴィンテージ・村・キュヴェ名・ドザージュを述べる一次資料は 1 件も存在しないことを証明した。**（rule「sub-bar dossier is VALID when you have PROVED producer-authored material is unavailable」に該当。**padding は行っていない。**）
2. 🔴 **造り手の公表アイデンティティ（vigneron-coopérateur / Premier Cru NV 3 本）と OBP 行（Grand Cru / Extra Brut / millésime 2020 / Blanc de Noirs）が正面から食い違う。**同一性を肯定も否定もできず、**その未決が Overview・History・Farming・Style のすべてに天井として効いている。**
✅ **一方で「言ってはならないこと」は 9 項目で完全に列挙できている。**薄いドシエほど must-not-say が効く、という原則どおりの構成になっている。

---

## Open Questions

1. ❓🔴 **OBP のボトルを造ったのは SIREN `343868931`（Tours-sur-Marne・生 1966）か。**同名・同 AOC・Ambonnay と Hautvillers に établissement・畑 5 村が流通側の記述と同一集合、という 4 点が一致する一方、**自称 `vigneron-coopérateur`／公表レンジが Premier Cru NV 3 本のみ**という 2 点が反する。**CIVC matricule の接頭辞（`RM` / `RC` / `NM`）で 1 回で決着する。物理ラベル課題。**
2. ❓🔴 **Marie-Noëlle Ledru との関係の有無。**造り手の署名層に記載なし、🏛 登記にも接点なし。流通側の散文のみ。**造り手への直接照会が唯一の経路。**
3. ❓🔴 **本ボトルの村名。**`Grand Cru` を名乗る以上、CDC II b) の村（本生産者の畑では Ambonnay または Cramant）の果実のみのはずだが、**一次資料はどこにも村を書いていない。**物理ラベル課題。
4. ❓ **本ボトルのキュヴェ固有名の有無。**🏛 COLA 2 件とも Fanciful Name 空欄。**そもそも固有名が無い可能性がある。**メニュー `_parts.label: null` はこれと整合する。
5. ❓ **ドザージュ（g/L）・デゴルジュマン時期・生産本数・区画名。**一次資料 0 件。流通側の数値は不採用。
6. ❓ **`25199001000388`（同日承認・Chardonnay）は何か。**Blanc de Blancs の姉妹キュヴェと推定されるが、登録簿はそれを述べていない。**OBP には対応行が無い。**
7. ❓ **サイトは 2023-12-01 以降 Archive に捕捉が無く、`/actus` は空である。**現在も更新されているのか、2019 年開設時のまま放置されているのか不明。**輸出ラインが載っていない理由がこれである可能性がある。**
8. ❓ **`Vincent Bernard` のカタカナ表記。**canonical に不在のため既存表記も無い。一次音源未取得。
