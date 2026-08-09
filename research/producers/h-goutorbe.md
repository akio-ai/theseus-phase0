# H. Goutorbe

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `goutorbe` を含むレコードは 1 件である**（全フィールドを JSON 文字列化し大小無視で照合）。その 1 件は `id = goutorbe-special-club-2012` ／ `producer = "H. Goutorbe"` ／ `name = "Special Club Brut Grand Cru"` ／ `vintage = "2012"`。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.champagne-henri-goutorbe.com`。真正性は §Sources で 3 系統照合済み）
> `📄` **Internet Archive から復元した同一ドメインの旧版**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE ／ BO-AGRI の AOC Champagne cahier des charges ／ Agence Bio opendata ／ HVE annuaire ／ geo.api.gouv.fr ／ TTB COLA）
> `🏢` **機関発行者**（Club Trésors de Champagne ＝ Spécial Club の発行主体）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:e5213ec843` | `FRANCE \| SPARKLING > CHAMPAGNE \| **SPÉCIAL CLUB**` | `H. Goutorbe` ／ `Grand Cru Brut` | **2015** | $400 | `unresolved` / 0.0 |
> | `obp-beverage-2026-08:4e20e860a1` | 同上 | `H. Goutorbe` ／ `Grand Cru Brut` | **2012** | $350 | `unresolved` / 0.0 |
>
> 🔍 両行とも `_parts.label` = `null`、`normalized_cuvee` = `Brut`、`rank` = `Grand Cru`、`style` = `brut`、`_collision_risk` = `LOW`、`producer_state` = `exact`（`proposed_canonical_producer_id = "producer:h-goutorbe"`）。evidence は 2 行とも `'H. Goutorbe' の canonical キュヴェ 1 件に一致無し: 'Grand Cru Brut'`。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ**（`D-2026-08-08-13` / `-14`。**probe は仕事を順序づけるが拒否してはならない**）
>
> | ドメイン | 📄 CDX ユニーク URL 数 | 期間 | PDF | キュヴェ頁 | **2012／2015 を挟むか** | 現況（**body を読んだ**） |
> |---|---|---|---|---|---|---|
> | ✅ **`champagne-henri-goutorbe.com`**（**現行・本物**） | **155**（200:116 / 404:26 / 301:3 / 500:2 / revisit:8） | **2002 → 2026**（2002:2 / 2003:5 / 2004:6 / 2006:1 / 2008:4 / 2010:1 / 2011:2 / 2012:1 / 2013:1 / 2014:1 / **2015:72** / 2016:20 / 2018:1 / 2019:1 / 2020:1 / 2021:2 / 2022:7 / 2023:21 / 2024:4 / 2026:2） | **0** | 🔴 **有。`cuvee-*.html` が fr 13 頁 ＋ en 13 頁**（`cuvee-special-club-grand-cru.html` を含む） | ⚠️ **日付では挟む。しかし内容は一度も挟まない**（後述 ⑥） | 🟢 **LIVE**。トップ 200 / **5,546 B** / md5 `148eec39391629d5e1c3ce982cb07b3b`。**殻ではない**（`<!-- -->` 内の総文字数は **111 字**のみ・`CDX-143` 陰性）。`robots.txt` は **404 / 1,259 B**（IIS の仏語 404 頁）＝ 取得制限なし |
> | 🏢 `clubtresorsdechampagne.com` | （加盟者 50 URL・商品 189 URL・ニュース 13 URL を `sitemap_index.xml` 経由で実測） | 2023 → 2026 | — | 🔴 **有。年別発表記事と加盟者フィシュと商品フィシュ** | 🔴 **2012 を挟む（決定的・後述 ③）** | 🟢 LIVE |
> | ❌ `champagne-goutorbe.com` | 8 | — | — | — | — | **本生産者ではない**（下記） |
> | ❌ `champagne-goutorbe.fr` ／ `goutorbe.fr` ／ `h-goutorbe.com` | 3 ／ 4 ／ **0** | — | — | — | — | 同上 |
>
> 🔴🔴 **①-a 名前の順列は今回も外れた —— 通算 0/29 になった。**
> 本ドシエの着手時、私はまず `champagne-goutorbe.com` / `champagne-goutorbe.fr` / `goutorbe.com` / `goutorbe.fr` / `h-goutorbe.com` / `champagnegoutorbe.com` / `champagnegoutorbe.fr` の **7 通りを名前から機械的に生成して測った**。**7 通りすべてが外れである。**（`h-goutorbe.com` は CDX 0 件、他は本生産者と無関係な少数捕捉。）**実在するのは `champagne-henri-goutorbe.com` ——「H.」を展開した `henri` が入る形**であり、**順列生成では原理的に当たらない**（メニューにも canonical にも `Henri` の 5 文字は存在しない）。
> 🔴 **正しい発見経路は 3 つとも機関側にあった（`CDX-134` / `CDX-125`）:**
> - 🏢 **Club Trésors 加盟者フィシュ本文に刷られたメールアドレス `info@champagne-henri-goutorbe.com`**
> - 🏢 **同フィシュの外部リンク `www.champagne-henri-goutorbe.com`**
> - 🔴🔴 **🏛 HVE annuaire（公的名簿）の `Site internet` 欄が `www.champagne-henri-goutorbe.com` を印字している** —— **公的登録簿がドメインを直接刷っている**という経路は本ワークストリームで初出。**メール欄より強い**（名簿は事業者本人の申告を行政が公開したものである）。
>
> ---
>
> 🔴🔴 **② 本ドシエの主軸 —— `CDX-135` / `CDX-136` の対が、2 軒目の生産者でそのまま再現した。**
> **メニューの `Grand Cru Brut` は「キュヴェ名の欠落」ではない。キュヴェ名は `source_section`（`SPÉCIAL CLUB`）に繰り上がっている。**
> 🔍 **canonical 実測**: `goutorbe-special-club-2012` の `classification` は **`"Grand Cru Brut Special Club"`**。
> 🔴 **メニューが刷る `Grand Cru Brut` は、この文字列の部分集合として完全に含まれている**（`"Grand Cru Brut" ⊂ "Grand Cru Brut Special Club"`、先頭 3 語が逐語一致）。しかも `vintage` は両側とも `"2012"` で厳密一致し、`producer` も `exact` で解決済みである。**にもかかわらず `confidence = 0.0`。**
> 🔴🔴 **そして 2 行は同じ状態値を持ちながら、原因が正反対である（`CDX-136`）:**
>
> | row_id | vintage | canonical 側 | この `unresolved` は | 
> |---|---|---|---|
> | `obp-beverage-2026-08:4e20e860a1` | **2012** | 🔴 **`goutorbe-special-club-2012` が実在する** | 🔴 **誤り。取り落としである。** |
> | `obp-beverage-2026-08:e5213ec843` | **2015** | **`goutorbe-*` は 1 件のみ ＝ 対応レコード無し** | ✅ **正しい挙動。真に不在である。** |
>
> 🔴 **`match_state` だけを見て 2 行を一括処理すれば、2012 側に誤った新規レコードが生まれ（重複）、2015 側は…と、A. Margaine で観測されたのと同じ二重事故が起きる。** → §Canonical Conflict へ escalate。**本 batch では修正していない。**
>
> ---
>
> 🔴 **③ 2012 は実在する。🏢 機関が H. Goutorbe を名指ししている（決定的）。**
> 🏢 **Club Trésors de Champagne 公式ニュース `essi-avellan-marraine-des-cuvees-special-club-millesime-2012`（2026-08-08 取得・248,709 B）:**
> **`20 Clubmen ont tiré le millésime « Spécial Club » 2012 pour un total de plus de 151 300 bouteilles. Il s'agit du Champagne Moussé Fils à Cuisles, du Champagne Nominé Renard à Villevenard, du Champagne Paul Bara à Bouzy, du Champagne A. Margaine à Villers Marmery, … du Champagne Henri Goutorbe à Ay, …`**
> 🔴🔴 **＝ Club が「2012 を Spécial Club として declare し、Henri Goutorbe がそれを tirage した 20 軒の 1 つである」と明記している。OBP の 2012 行は実在する製品を指しており、canonical のレコードもそれに対応している。**
> 🔴 **同記事はさらに `René GOUTORBE, président du Club Trésors de Champagne` と書く。** ＝ **この造り手の当主自身が、当時の Club 会長であった。**（記事は 2017 年の総括と 2018 年の計画に言及しており、洗礼式は 2017–2018 年頃。）
>
> 🔴 **④ 2015 は Club の millésime としては宣言されている。しかし H. Goutorbe の 2015 は確認できていない。**
> 🏢 **🔍 `product-sitemap.xml`（85,537 B / 189 URL）実測: `special-club` を含む商品 35 件の年別内訳は 2006:2 / 2011:1 / 2012:3 / 2013:5 / 2014:7 / **2015:9** / 2016:5 / 2017:1。**
> **2015 の 9 件は Paul Bara・Pertois-Moriset・Pierre Gimonnet（Grands Terroirs／Cramant／Oger の 3 本）・Forget-Chemin・Rémy Massin・Fresnet-Juillet・Vazart-Coquart。** ＝ **2015 は Club が Spécial Club を宣言した年である。**
> 🔴 **しかし 9 件に H. Goutorbe は含まれない。** 🏢 Club の Goutorbe 商品は 🔍 実測 **8 件**（`blanc-de-noirs-2014` / `millesime-1999` / `ay-rouge-2012` / `millesime-2013` / `special-club-2006` / `demi-sec` / `prestige` / `rose`）で、**Spécial Club は 1 件のみ**。
> ⚠️🔴 **ただしこれは不在の証明ではない。** 🏢 Club のニュース層は年を網羅しておらず（🔍 `actualites-sitemap.xml` 全 13 URL 中、年別発表記事は **2012・2013・2014・2017 の 4 本のみ**。2015・2016 の記事は存在しないのに商品は 9 件・5 件ある）、商品棚は在庫のスナップショットである。**「2015 は取得できなかった」であって「2015 は存在しない」ではない。** → §Open Questions 1
>
> 🔴🔴 **⑤ `Grand Cru` は 2 行とも正しい。🏛 法令本文で確認した —— そして途中で結論を反転させかけた新しい罠を踏んだ。**
> 🏛 **AOC Champagne cahier des charges、Chapitre Ier II b)（2025-07-31 homologué 版・2019-06-19 版の両方で逐語同一）:**
> 🏛 **`grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, **Ay**, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.`**
> 🔴 **`Ay` は b) 項（grand cru と premier cru の双方を名乗れる 17 コミューン）に在る。したがって `Grand Cru` は正しい。**
> 🔴🔴 **新しい罠（`CDX-132` の兄弟・ハイフンではなく発音記号）: 法令本文の綴りは `Ay` であって `Aÿ` ではない。実測で `Aÿ` の raw ヒット数は 2 版とも **0 件**である。** 造り手も 🏢 Club も canonical も一貫して **`Aÿ`**（トレマ付き）と綴るので、**その綴りをそのまま法令 PDF に当てれば 0 件が返り、「Aÿ は grand cru ではない」＝真実と正反対の結論**になる。`CDX-132` が「ハイフン前後の空白注入」で起こしたのと**同じ事故を、発音記号の有無が起こす**。**照合前に `ÿ→y` を含む発音記号正規化が要る。**（同じ理由で法令側は `Mareuil-sur-Ay`、Club 側は `Mareuil-sur-Aÿ` と綴られる。）
> ⚠️ **陽性対照を先に通した（`CDX-111`）**: `pdftotext -enc UTF-8 -layout` で 2025 版 76,107 字 / 2019 版 81,481 字を抽出し、in-document 対照語 `Champagne` 34 件 / 36 件、`appellation` 37 件 / 68 件、`grand cru` 各 2 件を確認したうえで `Ay` を読んでいる。**`\s*-\s*` 正規化後も件数は不変**（本 PDF には空白注入なし。**一致したこと自体は正規化を省いてよい理由にならない**）。
> ⚠️ **版の妥当性（`CDX-119`）**: 2012 年収穫・2015 年収穫を支配した版そのものは取得していない。取得したのは **2019-06-19 版**（md5 `73501cc16856b42aece0d6e88252a6b1`）と **2025-07-31 homologué 版**（md5 `d2f945ab7cda0ddf597d7cc0076bbdaf`）。**両版で b) 項のコミューン一覧は逐語一致した。**
> 🔴🔴 **さらに実務上重要な区別: 法令が grand cru を与えるのは `Ay` であって、現在の行政コミューン `Aÿ-Champagne` **全域ではない**。** 🏛 `geo.api.gouv.fr` 実測: `Aÿ-Champagne` は INSEE コード **51030**、郵便番号 **51150 と 51160 の 2 つ**を持ち、**`anciensCodes` に 51064 と 51347 の 2 つの旧コミューンを抱える**（＝ 2016 年の合併体）。**b) 項に載るのは `Ay` のみで、c) 項（premier cru のみ）には `Bisseuil` と `Mareuil-sur-Ay` が別途載っている。** ＝ **「Aÿ-Champagne 産だから grand cru」は成り立たない。**（🔍 `Bisseuil` と `Mareuil-sur-Ay` を `geo.api.gouv.fr` で引くと **いずれも 0 件＝現存コミューンではない**。合併で消えている。⚠️ ただし 51064 / 51347 がその 2 村であることは実測できていない —— 両コードとも `Not Found` を返す。**旧コード → 旧村名の対応は確認していないので、断定しない。**）
>
> 🔴🔴 **⑥ セパージュ 70/30 —— canonical の 80/20 は「無出典」ではなく「3 層から矛盾されている」。**
> ✅ **造り手の Spécial Club 頁（live 2026-08-08）: `Champagne H. Goutorbe Spécial Club Grand Cru / Une générosité d'arômes et de saveurs d'Aÿ dans un élégant flaconnage. / PINOT NOIR : 70 % CHARDONNAY : 30 %`**
> ✅ **造り手の一覧頁 `cuvees.html`（独立した第 2 の記述）: `Spécial Club Grand Cru ( 70% Pinot Noir, 30 % Chardonnay )`**
> 🏢 **Club の商品フィシュ（第 3 の層）: `Assemblage / 70% Pinot Noir / 30% Chardonnay / Millésime 2012 / Cuverie Cuve Inox / Fermentation malolactique Effectuée / Terroir Aÿ (Argilo Calcaire)`**
> 🔴 **3 層が独立に 70/30 と書く。canonical の `grapes = ["Pinot Noir 80%", "Chardonnay 20%"]` はどの層とも一致しない。** → §Canonical Conflict CC-02
> 🔴 **📄 Archive がこれを 11 年に伸ばす**: `cuvee-special-club-grand-cru.html` の捕捉は 🔍 実測 **9 件**（2015-10-09 / 2015-12-14 / 2016-01-06 / 2016-02-19 / 2016-03-21 / 2016-04-25 / 2023-05-22 / 2023-06-01 / 2026-02-19）。**2015-10-09 の本文も `PINOT NOIR : 70 % CHARDONNAY : 30 %`** であり、live と同一。**digest は 2015–2016 の 6 件が全て `PCD5YZCWFD`、2023-06-01 と 2026-02-19 が `N5K2QO7WTP`。**
> 🔴🔴 **同時にこれは「造り手の声が当該ヴィンテージについて一度も発されていない」ことの実測でもある: 9 捕捉すべてで、この頁はヴィンテージを一切書いていない。** 2012 も 2015 も、造り手の署名層には**存在しない**。A. Margaine が `Millesime 2011` で 8 年凍結していたのに対し、**Goutorbe はそもそも年号を書かない**——「凍結」ですらなく「無記載」である。**ヴィンテージに関する一次情報は 🏢 Club 層にしか無い。**

## Identity

- **Canonical Name**: `H. Goutorbe`（✅ 造り手サイトの自称は `Champagne H. Goutorbe`、🏢 Club 加盟者フィシュの見出しは `Champagne Henri GOUTORBE`、🏢 Club 商品名は `H.Goutorbe`、🏛 登記名は `CHAMPAGNE GOUTORBE PERE ET FILS`）
- **Aliases**: `Champagne H. Goutorbe` ／ `Champagne Henri Goutorbe` ／ `H.Goutorbe`（ピリオド後の空白なし・🏢 Club 商品表記） ／ `Henri Goutorbe`（🏢 Club 2012 年発表記事の本文表記） ／ `Goutorbe Père et Fils`（🏛 登記）
- 🏛 **法人（実測。`CDX-129` / `CDX-141` の要求どおり「収穫時に存在した法人」を特定した）**:
  - 🔴 **`CHAMPAGNE GOUTORBE PERE ET FILS`** — SIREN **351212519** / SIRET siège **35121251900018** / **SAS**（nature juridique 5710）/ 設立 **1989-06-01** / NAF **01.21Z** / **9 B RUE JEANSON, 51150 AY-CHAMPAGNE** / 従業員規模区分 **11**（＝ 10 名以上の階級）/ **état A（現存）**
    役員: **GOUTORBE RENE EMILE GUSTAVE（1953 年生・Président de SAS）** ／ **GOUTORBE BERTRAND HENRI MAURICE（1983 年生・Directeur Général）** ／ **GOUTORBE ETIENNE RENE HENRI（1985 年生・Directeur Général）**
    🔴 **設立 1989 年 ＝ 2012 年収穫時にも 2015 年収穫時にも存在していた。両ヴィンテージを瓶詰めし得た法人はこれである。**
    🔴🔴 **確証: ✅ 造り手サイトの mentions légales が `Siret : 35121251900018` を刷っている**（後述 §Sources の真正性ゲート ①）。**署名層と登記が SIRET で直結する。**
  - 🔴🔴 **`HENRI GOUTORBE`** — SIREN **780358420** / SIRET **78035842000013** / 登録 **1900-01-01** / NAF 01.21Z / **11 RUE LEON BOURGEOIS, 51150 AY-CHAMPAGNE** / 代表 **GOUTORBE HENRI PAUL（1922 年生）** / 🔴 **état C（廃止）・`date_fermeture` = 2009-02-01・siège は état F**
    🔴🔴 **＝ ラベルに名を刻む当のエポニム法人は、2012 年収穫の 3 年以上前に閉じている。`CDX-129` がこれ以上ないほど鮮明な形で発火した —— 「H. Goutorbe」という名は、2012 年にも 2015 年にもすでに**法人としては存在しなかった**。**
    🔴 **`CDX-141` も同時に再現した**: `recherche-entreprises` の**一覧結果**では `date_cessation: None` が返り、閉鎖が見えない。**`date_fermeture: 2009-02-01` は個別レコードにしか無い。**一覧だけを見れば「現存」と誤読する。
    ✅ **人物としての Henri の没年も造り手自身が書いている**: `Dans la lignée d'Henri (1922-2009)`。**登記の閉鎖日 2009-02-01 と没年 2009 が整合する。**
  - 🔴 **`PEPINIERES VITICOLES GOUTORBE ET FILS`** — SIREN **330705518** / SIRET siège **33070551800026** / **SAS** / 設立 **1984-06-12**（siège は 2001-02-14）/ NAF **01.24Z** / **9 B RUE JEANSON, 51150 AY-CHAMPAGNE**（シャンパーニュ本体と同一住所）/ **état A（現存）**
    役員: RENE（Président de SAS）／ ETIENNE（Directeur Général）
    🔴 **＝ ブリーフの問い「pépinière は NAF に出るか、現在も生きているか」への答え: 出るし、生きている。**
    ⚠️🔴 **ただし NAF コードは活動を正しく記述していない。** `01.24Z` は仁果・核果類の果樹栽培の区分であり、**ぶどう苗木業（接ぎ木・苗木生産）ではない**。一方 🏛 `ETIENNE GOUTORBE`（SIREN 494648041・2007-01-01 設立・**11 RUE JEANSON**・état A）は NAF **`01.30Z`（植物の増殖）** を持つ。**同じ一族の苗木活動が 2 つの異なる NAF に分かれ、しかも本体側のコードが実態と合っていない。NAF は申告値であり、活動の証拠として単独で使ってはならない。**（⚠️ API は `libelle_activite_principale` を `null` で返すため、コードの公式ラベル文字列は本 batch では取得していない。上記の区分名は**確認していない**ので、接客では使わない。） → §Open Questions 4
  - `RENE GOUTORBE COURTAGE` — SIREN 422523688 / NAF **46.17B**（仲買・courtage）/ 1999-01-01 / 9 B RUE JEANSON / état A。役員は本体と同じ 3 名。
- ⚠️ 🏛 **同姓の別生産者（`CDX-43` / `CDX-87`。除外を実測で行った）**: `q=goutorbe` ＋ NAF `01.21Z` は **20 件**を返す。うち本ドシエの対象外であることを確認したもの:
  - **`EARL CHAMPAGNE GOUTORBE BOUILLOT`**（SIREN 391821121・**51480 DAMERY**）— 別コミューン・別法人。🔴 **しかも 🏛 Agence Bio で `nom=GOUTORBE` を引くと出てくる 2 件のうち 1 件がこの SIRET `39182112100012` である。「Goutorbe は有機」と読めば誤り。**
  - **`SARL CHAMPAGNE ANDRE GOUTORBE ET FILS`**（SIREN 385248828・51480 DAMERY）、`VICTOR GOUTORBE`（51480 DAMERY）、`DAVID GOUTORBE`（51480 BOURSAULT）、`VALENTINE GOUTORBE`（51530 BRUGNY-VAUDANCOURT）、`CHRISTINE GIRARD (GOUTORBE)`（**71510 ALUZE ＝ ブルゴーニュ**）— すべて別コミューン。
  - **`EARL EGROT-GOUTORBE`**（🏛 HVE 名簿・6 rue Anatole France・51160 AY）— 🔴 **これは当主の娘の家である。** ✅ 造り手自身が `Leur fille Elisabeth l'indépendante a créé avec son mari le Champagne Egrot & filles` と書く。**血縁だが別ブランド・別法人。混同してはならない。**
- 🏛 **生産者区分（RM / NM / RC）と CIVC 職業番号: 未取得。** ✅ 造り手サイト・🏢 Club フィシュ・🏛 登記のいずれにも記載がなく、ラベル画像にも到達していない（🏛 TTB COLA が未取得のため。§Sources）。**「RM である」と書いてはならない。**

## Overview

H. Goutorbe は Montagne de Reims の南縁、**Aÿ**（🏛 AOC Champagne 上 **grand cru**）に本拠を置く栽培家兼元詰業者である。エペルネーから 3 km。🏢 Club 実測で **22 ヘクタール**、作付は **Pinot Noir 70% / Chardonnay 25% / Meunier 5%**（ドメイン全体）。同家の出自はシャンパーニュ生産者としてはやや特異で、**本業はもともと「ぶどう苗木業（pépiniériste viticole）」であり、それが現在も別法人として現存している**。同家は 🏢 **Club Trésors de Champagne（Spécial Club の発行主体）の加盟者**であり、**当主 René Goutorbe は同 Club の会長を務めた**。OBP の 2 行はいずれもその **Spécial Club** 枠にある。

## History

- ✅ **造り手自身の記述（`maison.html`、2026-08-08 取得）**: `La maison de Champagne H. GOUTORBE, entreprise familiale de 22 hectares, est située à Aÿ-champagne, village grand cru réputé au cœur de la Champagne, à 3 km d'Epernay. Dans la lignée d'Henri (1922-2009), la famille Goutorbe poursuit l'élaboration des vins de champagne à partir de leur vignoble. La profession de pépiniériste viticole, engagée par Emile (1860-1956) au début du XXème siècle, est le premier maillon de la chaîne du métier de vigneron et se perpétue avec la 4ème génération.`
- ✅ **苗木業の起点（`vignoble.html`）**: `C'est pour replanter le vignoble détruit par le phylloxéra à la fin du XIXème siècle que le greffage des cépages (pinot noir, meunier et chardonnay) sur les porte-greffes résistants a été créé. Emile Goutorbe (1890-1956) consacra toute sa vie au métier de pépiniériste, tout comme son fils Henri (1922-2009) qui a su transmettre sa passion à René (né en 1953) et Etienne (né en 1985).`
- ⚠️🔴 **造り手のサイトが自分自身と食い違う**: `maison.html` は Emile を **(1860-1956)**、`vignoble.html` は **(1890-1956)** と書く。**同一ドメインの 2 頁で生年が 30 年ずれている。**（没年は一致。）**「Emile は○年生まれ」と言ってはならない。** → §Open Questions 3
- ⚠️ **創業年も 2 層で食い違う**: 🏢 Club 加盟者フィシュは `Maison fondée en **1970**` と書く。✅ 造り手は 20 世紀初頭の Emile を起点として「4 世代」と数える。**おそらく前者はシャンパン・メゾンとしての設立、後者は苗木業を含む家系の起点を数えているが、そう書いた資料は無い。**（🏛 登記上の `CHAMPAGNE GOUTORBE PERE ET FILS` の設立は **1989 年**であり、これは第 3 の数字である。）**接客で「創業○年」と断言してはならない。**
- ✅ **現在の体制（`famille.html`）**: `Aujourd'hui, René l'efficace, surnom acquis lors d'un voyage et Nicole l'inspiratrice poursuivent le développement du vignoble depuis les années 1970 et s'occupent de l'élaboration des cuvées, avec la même passion que leurs enfants Bertrand et Etienne, qui participent au rayonnement de la Maison à travers le monde. … Le domaine H.Goutorbe évolue encore grâce à Bertrand (Millésime 1983) qui apporte son soutien notamment au dégorgement et Etienne (Millésime 1985) qui façonne le vignoble familial avec la certification HVE (Haute Valeur Environnementale).`
  🔍 **括弧内の「Millésime 1983 / 1985」は生年であり、🏛 登記の役員生年（Bertrand 1983・Etienne 1985）と完全に一致する。**
- ✅ **多角化**: `l'hôtel*** Castel Jeanson avec ses 17 chambres … créé par René et Nicole Goutorbe en 2004`（🏢 Club フィシュも `Hôtel*** Castel Jeanson` を来訪情報に挙げる）。

## Location

- **9 bis rue Jeanson, 51160 Aÿ（Aÿ-Champagne）, France** — ✅ 造り手サイト全頁フッタ（`9bis, rue Jeanson / F. 51160 AY-CHAMPAGNE`）／ ✅ mentions légales（`9 bis rue Jeanson - 51160 AY`）／ 🏛 登記（`9 B RUE JEANSON 51150 AY-CHAMPAGNE`）／ 🏛 HVE 名簿（`9 BIS RUE JEANSON` / `51160`）。**4 層で一致。**
  ⚠️ **郵便番号だけが 51150 と 51160 に割れる。** これは誤りではない —— 🏛 `geo.api.gouv.fr` 実測で **`Aÿ-Champagne`（INSEE 51030）は 51150 と 51160 の両方を持つ**。
  ⚠️ 🏢 **Club フィシュの住所は `9 Rue Jeanson`（`bis` 無し）**で、造り手・登記・HVE の `9 bis` と 1 語ずれる。**軽微だが、住所文字列一致で同定する処理には効く。**
- 🏛 **`Ay` = AOC Champagne の `grand cru` 名乗り可能コミューン**（cahier des charges Chapitre Ier II b)。上記 ⑤）。**メニューの `Grand Cru` は 2 行とも正しい。**
  🔴 **ただし `Aÿ-Champagne` 全域が grand cru なのではない**（上記 ⑤ 後段）。
- 🏢 **畑の所在（Club フィシュ実測・9 か所）**: **`Aÿ (Grand Cru)`** ／ `Mareuil-sur-Aÿ (1e Cru)` ／ `Mutigny (1e Cru)` ／ `Bisseuil (1e Cru)` ／ `Avenay Val d'Or (1e Cru)` ／ `Cumières (1e Cru)` ／ `Hautvillers (1e Cru)` ／ `Gyé-sur-Seine` ／ `Sézanne`
  🔴 **🏛 法令で裏を取った**: `Mareuil-sur-Ay`・`Mutigny`・`Bisseuil`・`Avenay-Val-d'Or`・`Cumières`・`Hautvillers` は **6 つとも c) 項（premier cru のみ）に実在**（各 1 件ヒット）。`Gyé-sur-Seine`（Aube）と `Sézanne` は **どちらの項にも無い ＝ 格付なし**。
  🔴🔴 **実務上の含意: このドメインの畑は grand cru・premier cru・格付なしの 3 層にまたがる。したがって `Grand Cru` を名乗るキュヴェは Aÿ の区画に限定されているはずであり、「Goutorbe はグラン・クリュの造り手」と一般化して語ってはならない。**（実際 ✅ 造り手のレンジは `Prestige 1er Cru`・`Blanc de Blancs 1er Cru`・`Cuvée Percussion 1er Cru` と `... Grand Cru` を明示的に書き分けている。）
- 🏢 **土壌**: Club 商品フィシュが Spécial Club の `Terroir` を **`Aÿ (Argilo Calcaire)`＝粘土石灰質**と書く。
  ⚠️🔴 **canonical の `terroir_en` は `Deep chalk soils of Aÿ grand cru` と書いており、`argilo-calcaire` と一致しない。** → §Canonical Conflict CC-02
- **面積**: 🏢 Club 実測 **22 ha**（✅ 造り手も `entreprise familiale de 22 hectares` と同数を書く。**2 層一致**）。

## Farming

🔴 **本節は 70% バーの必須項目である。本件は A. Margaine と違い、陽性の認証が実測で取れた。**

- 🔴🔴 **🏛 HVE（Haute Valeur Environnementale）: 認証されている。公的名簿に実在する。**
  🏛 **HVE annuaire（data.gouv.fr、2025-06-01 時点。CSV を `csv.reader` で読解・delimiter `;`・cp1252 デコード・**25,330 行**・md5 `19eb9c2c48978f71f08eee0b1898e5ae`。`grep` は使っていない —— `CDX-78` / `CDX-98`）:**
  **`SAS CHAMPAGNE GOUTORBE PÈRE ET FILS ; 9 BIS RUE JEANSON ; 51160 ; GRAND EST ; MARNE ; AŸ-CHAMPAGNE ; www.champagne-henri-goutorbe.com ; ; Viticulture ; OUI ; 01/07/2024`**
  🔴 **同じ名簿に一族の別法人も 2 件ある**: `EARL GOUTORBE ETIENNE`（1 rue du Petit Théâtre・certif **01/07/2024**）／ `EI BERTRAND GOUTORBE`（11 rue Jeanson・certif **01/07/2024**）。**3 件とも同日認証。**
  ✅ **造り手自身の記述と一致する**: `Etienne … façonne le vignoble familial avec la certification HVE (Haute Valeur Environnementale)`。**✅ 署名層と 🏛 公的名簿の 2 層が独立に一致した。**
  🔴🔴 **⚠️ しかし `CDX-138`（認証 = 機関 × 期間 × 範囲 × 法人）を厳格に適用すると、これは OBP の 2 行を説明しない ——「認証日 2024-07-01」は 2012 年収穫の 12 年後、2015 年収穫の 9 年後である。** 🔴 **「このシャンパーニュは HVE です」と言ってはならない。正しくは「この造り手は 2024 年に HVE 認証を取得した。2012 年・2015 年の栽培がどうであったかは、この認証からは何も言えない」。**
  ⚠️ **陽性対照（`CDX-111`。§7b の指示どおり）**: `T.P.A.` → **1 行**（`SAS T.P.A.` / 21 RUE EUGENE SPULLER / 21200）。**経路は生きている。** ⚠️ `LEFLAIVE` → **0 行**（警告どおり死んでいる。対照に使ってはならない）。
  ⚠️ **コミューン水準の対照**: Commune 欄が `AY`／`AŸ-CHAMPAGNE` で始まる行 **46 件**（Bollinger・Deutz・Billecart-Salmon・Philipponnat・Henri Giraud・Lallier・René Geoffroy・Michel Gosset 等を含む）。**名簿はこの村を厚く収録している。**
- 🏛 **Agence Bio: 登録なし（実測 0 件）。有機認証は受けていない。**
  - **陽性対照（照会と同一パラメータ `siret=` で実施 —— `D-2026-08-08-15` / `CDX-137`）**: `siret=94396083100023` → **`nbTotal 1`**。**経路は生きている。**
  - 🔴 **`CDX-137` の要求どおり、siège だけでなく登記が返した SIRET を全部引いた（8 本）**: `35121251900018`（本体 siège）／ `33070551800026`（pépinière）／ `49464804100015`（Etienne 個人）／ `42252368800014`（courtage）／ `34329961600015`（René）／ `80101022400013`（Bertrand）／ `85138489100012`（Etienne EARL）／ `43003699600014`（Elisabeth）。**8 本すべて `nbTotal 0`。**
  - ⚠️🔴 **`nom=GOUTORBE` は `nbTotal 2` を返すが、どちらも対象外である**: SIRET `39182112100012` ＝ **`EARL CHAMPAGNE GOUTORBE BOUILLOT`（51480 DAMERY・別生産者）**、および `81125552000017`（本 batch で同定していない別事業者）。🔴 **名前引きの 2 件を根拠に「Goutorbe は有機」と書けば `CDX-87` 型の誤りになる。**
- ✅ **栽培・収穫についての造り手自身の記述**: `Le souci de sélectionner les meilleurs plants en fonction de leurs caractéristiques et adaptés au terroir permet d'apprécier la qualité des **raisins cueillis à la main** lors des vendanges.`
  🔍 **＝ 手摘み。**（なお AOC Champagne では手摘みが法令上の要件であり、これは造り手固有の特徴ではない。）
  🔴 **苗木業が栽培に直結しているという主張**: 造り手は苗木選抜（`sélectionner les meilleurs plants … adaptés au terroir`）を「vigneron の仕事の最初の環」と位置づける。**これはこの生産者に固有の、検証可能な差別化点である**（🏛 登記に苗木法人が現存する）。
- ❓ **Demeter / Biodyvin / VDC（Viticulture Durable en Champagne）: 未照会。** VDC は Comité Champagne 系の認証で、HVE と並ぶシャンパーニュの主要経路だが、本 batch では到達していない。 → §Open Questions 5

## Winemaking

⚠️ **本節の一次資料は薄い。造り手はテクニカルシートを一切公開していない**（📄 CDX 実測 **PDF 0 件**・155 URL 中）。**以下は実測できた全部である。**

- ✅ **造り手のハウス方針（`maison.html`。この生産者の醸造記述はこの 1 段落がすべてである）**:
  **`Après les vinifications parcellaires, les assemblages sont réalisés en mars avant la mise en bouteille. La deuxième fermentation des vins de champagnes commence puis les flacons sont conservés au moins trois ans sur lies avant le dégorgement.`**
  🔍 **＝ ① 区画別醸造（vinifications parcellaires）② 3 月にアッサンブラージュ ③ 瓶詰め後 **最低 3 年**シュール・リー ④ その後デゴルジュマン。**
  🔴🔴 **⚠️ 「au moins trois ans」は canonical の `aging = "8+ years sur lie"` を支持しない。** これはハウス全体の最低値であって Spécial Club の実値ではないが、**8 年という数字を裏づける一次資料は本 batch のどの層にも無かった。** → §Canonical Conflict CC-02
- 🏢 **Spécial Club 固有（Club 商品フィシュ・唯一のヴィンテージ固有資料）**: `Cuverie : **Cuve Inox**` ／ `Fermentation malolactique : **Effectuée**`
  🔴 **＝ ステンレスタンク醸造・マロラクティック発酵**実施**。**（A. Margaine の Spécial Club が `Pas de FML` ＋ 樽 40% だったのと**正反対**である。同じ Spécial Club でも造りは加盟者ごとに自由 —— 📄 Club 運営規則の `each 'Clubman' is free to create his own champagne using grapes from his own vineyards` がそれを保証する。）
- ✅ **デゴルジュマンの担当者**: `Bertrand … apporte son soutien notamment **au dégorgement**`。
  ⚠️🔴 **canonical の `winemaking_en` は `Hand-disgorged` と書くが、「手作業デゴルジュマン」と読める一次記述には到達していない。**「Bertrand がデゴルジュマンを担当する」は「手作業である」を意味しない。 → §Canonical Conflict CC-02
- ⚠️ **ドザージュ: 実測できなかった。** ✅ 造り手はどのキュヴェについても g/L を公開していない。🏢 Club フィシュも Spécial Club の数値を持たない。**canonical の `dosage = "Brut — 6 g/L"` を裏づける資料は無い。**（`Brut` の表示自体は 🏢 Club フィシュの `Special Club / Brut` と整合する。**区分は正しく、数値だけが無出典。**）
- ✅ **レンジ全体のセパージュ（`cuvees.html` 実測。ヴィンテージ横断の参考値）**:

| キュヴェ | 格付表記 | セパージュ（✅ 造り手表記のまま） |
|---|---|---|
| 🔴 **Spécial Club** | **Grand Cru** | **70% Pinot Noir, 30% Chardonnay** |
| Brut Tradition | BSA（＝ NV） | 70% Pinot noir, 25% Chardonnay, 5% Meunier |
| Demi-Sec | — | 70% PN, 30% Chardonnay |
| Extra Brut | — | 70% Pinot Noir, 25% Chardonnay, 5% Meunier |
| Prestige | 1er Cru | 75% Pinot Noir, 25% Chardonnay |
| Blanc de Blancs | 1er Cru | （記載なし） |
| Rosé | Grand Cru | 70% PN（うち 10% を赤ワイン）, 30% Chardonnay |
| Millésime | Grand Cru | 75% Pinot Noir, 25% Chardonnay |
| Cuvée Percussion | 1er Cru | （`élevage boisé` ＝ 樽熟成とのみ） |
| Blanc de Noirs | Grand Cru | 100% Pinot Noir |
| Collection René | Grand Cru（Millésime） | 75% Pinot Noir, 25% Chardonnay |
| Aÿ Rouge | Coteaux Champenois | 100% Pinot Noir |

🔴 **注意: `Millésime Grand Cru`（75/25）と `Spécial Club Grand Cru`（70/30）は別のキュヴェである。**両方ともグラン・クリュで年号付き。**取り違えると canonical に誤った紐付けが入る。** → §Important Cuvées 後段

## Style

⚠️ **本節は本ドシエで最も薄い。造り手はテイスティングノートをほとんど書いていない。**

- ✅ **造り手の Spécial Club の記述（全文がこれだけ。9 捕捉 11 年間不変）**: `Une générosité d'arômes et de saveurs d'**Aÿ** dans un **élégant flaconnage**.`
  🔴 **`élégant flaconnage`（優美な瓶）は装飾ではなく、Spécial Club 専用ボトル形状への直接の言及である。**（§Important Cuvées / §Staff Notes 参照。）
- 🏢 **Club 商品フィシュのテイスティングノート（Millésime 2012 に付されたもの）**: `Des notes de **citron** se révèlent sur un thème **floral**. La bouche est **ronde et fraiche**.`
  ／ `Profil : Un Champagne qui vous accompagnera durant vos repas de fêtes.`
  ／ `Notre accord mets-vin : Ce champagne accompagnera **fromages à pâte molle, apéritifs, et fruits de mer**.`
  ⚠️🔴 **`CDX-140` の警告に従い、この文言が他ヴィンテージから使い回されていないかを確認しようとしたが、比較対象が取れなかった** —— 🏢 Club の Goutorbe Spécial Club 商品頁は 📄 Archive に **1 捕捉（2023-10-04）しか無く、しかもその時点ではショップが未稼働**（本文が `Ce service n'est pas encore activé.`）で、テイスティングノートを含んでいない。**したがって「2012 固有の記述である」とは確認できていない。**
- 🏢 **メゾンの自称スタイル（Club フィシュ）**: `Style de la Maison : **Intense et Authentique.**` ／ `Cette maison élabore des cuvées au style authentique avec une belle intensité d'arômes.`
- ⚠️ **第三者評: 取得していない。** ✅ 造り手サイトに `On parle de nous`（報道欄）へのナビゲーションは存在するが、🔍 実測でその実体頁は `plan-du-site.html` の 25 URL に**含まれていない**（`presentation.html` / `savoir-faire.html` は下位頁への見出しだけを持つハブ頁で、`maison` / `famille` / `vignoble` / `galerie` / `liens` / `importateurs` は在るが報道頁は無い）。**リンク切れの節である。**
- ⚠️🔴 **canonical の `tasting` / `tasting_en`（`ダークチェリー、プラム、スモーク、スパイス、トースト` / `Dark cherry, plum, smoke, spice, toast`）は、本 batch で到達したどの一次資料とも一致しない。** 🏢 Club の実測は `citron` ＋ `floral` ＋ `ronde et fraiche`（＝ **柑橘と花、まるく爽やか**）であり、**方向が逆**である。 → §Canonical Conflict CC-02

## Important Cuvées

### 🔴 Spécial Club（OBP 2 行の対象）

**`Spécial Club` は H. Goutorbe が付けたキュヴェ名ではない。** 🏢 **Club Trésors de Champagne が発行する認定**であり、以下を伴う（📄 2014-04-18 捕捉の Club 運営規則 `/en/operating-rules/cuvee-special-club` および 🏢 現行憲章より。**A. Margaine ドシエと同一の一次資料であり、本 batch で再取得はしていない —— 引用は同 batch 内の既取得資料に依拠する**）:
- **例外的な収穫年に Club が集団でヴィンテージを宣言した年にのみ**造られる（`Only made when the Club deems that the quality of the still wines is high enough for a vintage to be declared`）
- 加盟者は**自社畑のブドウのみ**で仕込む（`each 'Clubman' is free to create his own champagne using grapes from his own vineyards`）
- 🔴 **独立オエノローグによる覆面試飲を 2 回**通す（`two tastings before a champagne can be given the seal of approval. The first is to test the blend of still wines before bottling … The second is conducted after the champagne has been aged (3 years is the minimum period permitted)`）
- 🔴 **Club 共通の専用ボトル形状とクレスト**を纏う（`Unique and recognizable thanks to the distinct shape of its bottle and LE CLUB crest/label`）
  ✅ **造り手の `élégant flaconnage` はこれを指している。**

---

**OBP `obp-beverage-2026-08:4e20e860a1` — `H. Goutorbe / Grand Cru Brut` / 2012 / $350**
→ 🔴🔴 **`H. Goutorbe, Champagne Grand Cru Spécial Club, Millésime 2012` と同定できる。**
- 🏢 **根拠（決定的）**: Club 公式が `20 Clubmen ont tiré le millésime « Spécial Club » 2012 pour un total de plus de 151 300 bouteilles … du Champagne Henri Goutorbe à Ay` と**名指ししている**。
- 🏢 **第 2 の根拠**: Club の商品フィシュが `Champagne H.Goutorbe – Special Club / Aÿ / Special Club / **Millésime 2012** / 70% Pinot Noir / 30% Chardonnay / Cuve Inox / FML Effectuée / Terroir Aÿ (Argilo Calcaire)` を刷る。
- 🔍 **canonical に既に存在する**: `goutorbe-special-club-2012` / `name = "Special Club Brut Grand Cru"` / `vintage = "2012"` / `classification = "Grand Cru Brut Special Club"` / `subregion = "Aÿ Grand Cru"`。
- 🔴🔴 **にもかかわらず matcher は `unresolved` / confidence 0.0 を返している。→ §Canonical Conflict CC-01 へ escalate（`CDX-135` / `CDX-130` 型）。**
- 🔴 **`Grand Cru` は正しい**（🏛 法令 b) 項に `Ay`。上記 ⑤）。
- ⚠️ **canonical の `grapes` 80/20 は 3 層から矛盾されている（実測 70/30）。`aging = "8+ years sur lie"` と `dosage = "Brut — 6 g/L"` と `drinking_window = "Now–2033"` は本 batch のどの一次資料でも裏づけられなかった。** → CC-02

**OBP `obp-beverage-2026-08:e5213ec843` — `H. Goutorbe / Grand Cru Brut` / 2015 / $400**
→ ❓ **`Spécial Club Millésime 2015` と推定されるが、確認できていない。canonical にも対応レコードが無い。**
- 🔴 **確定していること**: 🏢 **2015 は Club が Spécial Club を宣言した年である**（🔍 Club 商品棚に 2015 年産の Spécial Club が **9 件**実在。Paul Bara / Pertois-Moriset / Pierre Gimonnet ×3 / Forget-Chemin / Rémy Massin / Fresnet-Juillet / Vazart-Coquart）。**したがって「2015 年産スペシャル・クラブ」という製品カテゴリ自体は実在する。**
- 🔴 **測定した不在**: ✅ 造り手 live/📄 Archive の Spécial Club 頁は **9 捕捉すべてでヴィンテージ無記載**（2015-10-09 → 2026-02-19）。🏢 Club の Goutorbe 商品 8 件に Spécial Club は 1 件（本文 2012）のみ。🏢 Club の 2015 年発表記事は**存在しない**。📄 Archive の Club 商品 URL も Goutorbe 分は 8 件のみで Spécial Club は 1 URL。
- 🔴 **しかしどれも不在の証明ではない**（`CDX-123` の一般化）: 🏢 Club のニュース層は年を網羅していない（**2012・2013・2014・2017 の 4 本しか無いのに、2015・2016 の商品は 9 件・5 件ある**）。**「2015 は取得できなかった」であって「2015 は登録されていない」ではない。**
- 🔍 **時系列は矛盾しない**: Spécial Club は Club 規則で最低 3 年熟成、造り手のハウス方針も「最低 3 年シュール・リー」。**2015 年収穫なら 2016 年 tirage → 2019 年以降にリリース可能**であり、2026 年 8 月のメニューに載ること自体は自然である。**価格が 2012（$350）より高い $400 であることも、より若く在庫の薄いヴィンテージと整合はする。整合は証明ではない。**
- ⚠️🔴 **加えて「Goutorbe は毎年 Spécial Club を出す」前提は成り立たない。** 🏢 Club が 2012 年産の生産者として挙げた **20 軒**と、2015 年産の商品を持つ **8 軒**（＋複数キュヴェ）は**顔ぶれが異なる**。A. Margaine が 2014 に載り 2017 に載らなかったのと同じ構造である。

### その他のレンジ（OBP 行なし・**混同防止のため記録**）

`Brut Tradition (BSA)` ／ `Demi-Sec` ／ `Extra Brut` ／ `Prestige 1er Cru` ／ `Blanc de Blancs 1er Cru` ／ `Rosé Grand Cru Aÿ` ／ **`Millésime Grand Cru`** ／ `Cuvée Percussion 1er Cru`（樽熟成） ／ `Blanc de Noirs Grand Cru`（100% PN） ／ **`Collection René Grand Cru (Millésime)`** ／ `Aÿ Rouge, Coteaux Champenois`。

🔴🔴 **実務上の危険 —— この生産者は「グラン・クリュの年号付き」を 3 本持っている。**
`Spécial Club Grand Cru`（70/30）／ `Millésime Grand Cru`（75/25）／ `Collection René Grand Cru (Millésime)`（75/25・`Millésimes d'exception` ＋ `Liste sur demande`）。
🔴 **メニューが `H. Goutorbe / Grand Cru Brut / 2015` としか刷らず、セクションが `SPÉCIAL CLUB` でなかったなら、この行は `Millésime Grand Cru 2015` でも `Collection René 2015` でもあり得た。本件は section が救っている。**
🔍 **実際 🏢 Club の商品棚には `H.Goutorbe – Millésime / **2013**` と `H.Goutorbe – Blanc de Noirs / **2016**` が別個に在り、`millesime-1999` の商品 URL まである。**＝ **このドメインでは複数のキュヴェに年号が付く。年号だけでキュヴェを同定してはならない。**

## Staff Notes

**芯 3 点**

1. 🔴 **「スペシャル・クラブ」はこの造り手の付けたキュヴェ名ではなく、Club Trésors de Champagne が発行する認定である。** 例外的な収穫年にのみ Club が集団でヴィンテージを宣言し、加盟者は**自社畑のブドウのみ**で仕込み、**独立オエノローグの覆面試飲を 2 回**（瓶詰め前の静止ワイン段階と、最低 3 年熟成後）通してはじめて名乗れる。**ボトル形状とクレストも Club 共通**で、造り手自身がそれを `élégant flaconnage`（優美な瓶）と呼ぶ。**「特別なキュヴェ」ではなく「毎年出るとは限らない、審査を通ったものだけの年号付き」と説明するのが正確。** 🔴 **なおこの造り手の当主 René Goutorbe は、この Club の会長を務めた人物である。**
2. 🔴 **Aÿ は AOC 上グラン・クリュであり、メニューの `Grand Cru` は 2 本とも正しい。** ただし **このドメインの畑 9 か所のうちグラン・クリュは Aÿ だけ**で、残りは premier cru（Mareuil-sur-Aÿ・Mutigny・Bisseuil・Avenay Val d'Or・Cumières・Hautvillers）と格付なし（Gyé-sur-Seine・Sézanne）である。**「グラン・クリュの造り手」と一般化せず、「このキュヴェが Aÿ のグラン・クリュ」と言うこと。** セパージュは **ピノ・ノワール 70% / シャルドネ 30%**、ステンレスタンク醸造、**マロラクティック発酵は実施**。
3. 🔴 **2012 は Club 公式が H. Goutorbe を名指しで確認済み（2012 年産を仕込んだ 20 軒の 1 つ、全体で 151,300 本超）。2015 は当店で確認が取れていない。** 2015 が Club の宣言年であること自体は確認済み（他 8 軒の 2015 年産が実在）だが、**Goutorbe が 2015 を仕込んだという一次資料には到達していない。** 2015 について客に何かを語る前に、**現物のボトルのラベルとバックラベル（Club のクレストとミレジム表記）を見ること。**
4. 🔍 **話の種（一次資料で裏が取れているもの）**: この家の**本業はもともとぶどう苗木業（pépiniériste viticole）**である。フィロキセラで壊滅した畑を植え直すための接ぎ木技術に Emile Goutorbe が生涯を捧げ、**その苗木会社は今も別法人として現存している**（🏛 登記で確認）。造り手は「良い苗を選ぶことが vigneron の仕事の最初の環だ」と書く。**シャンパーニュの生産者でこれを言える家はほとんど無い。**

**⚠️ 言ってはいけないことリスト**

- ❌ **「2015 年産スペシャル・クラブ」と確定的に紹介しない。** メニューにそう出ていても、当店の一次確認は取れていない。**現物確認が済むまでは年号だけ読み上げる。** 🔴 **2012 のほうは自信をもって語ってよい（Club 公式が名指し）。2 本の確度は同じではない。**
- ❌ **セパージュを「ピノ・ノワール 80% / シャルドネ 20%」と言わない。** 🔴 **造り手の 2 頁と Club フィシュの計 3 層すべてが「70% / 30%」である。**（社内 DB に 80/20 と入っているが、それは裏づけの無い数字。）
- ❌ **「8 年以上熟成」と言わない。** 造り手が公開している唯一の熟成記述は `**au moins trois ans** sur lies`（最低 3 年）。**8 年という数字の出所は不明。**
- ❌ **「ドザージュ 6 g/L」と言わない。** この造り手は g/L をどのキュヴェについても公開していない。**`Brut` という区分までは言ってよい。数値は言わない。**
- ❌ **「手作業デゴルジュマン」と言わない。** 確認できているのは「Bertrand がデゴルジュマンを担当する」だけで、手作業とは書かれていない。
- ❌ **「ダークチェリー、プラム、スモーク、トースト」と語らない。** 🏢 Club の実際のノートは **`citron`（レモン）＋ `floral`（花）＋ `ronde et fraiche`（まるく爽やか）** で、**方向が逆**である。⚠️ **ただしその Club ノートも「2012 固有」とは確認できていない**ので、「造り手側はこう表現しています」と出典付きで言うこと。
- ❌ **「土壌は深いチョーク」と言わない。** 🏢 Club は `Aÿ (Argilo Calcaire)`＝**粘土石灰質**と書く。
- ❌ **「ビオ」「オーガニック」と言わない。** 🏛 Agence Bio に登録なし（登記が返した **8 SIRET すべてで 0 件**、陽性対照は通過）。⚠️ **名前で引くと `Goutorbe` が 2 件出るが、それは Damery の別生産者 `Goutorbe Bouillot` 等である。**
- ❌ 🔴 **「HVE 認証のシャンパーニュです」と言わない。** HVE 認証は 🏛 名簿で確認できるが、**認証日は 2024-07-01** —— **2012 年収穫の 12 年後、2015 年収穫の 9 年後**である。正しくは「**この造り手は 2024 年に HVE を取得している。このボトルの畑仕事がどうだったかは別の話**」。
- ❌ **「創業○年」「○代目」を断定しない。** 🏢 Club は `fondée en 1970`、✅ 造り手は 20 世紀初頭の Emile を起点に「4 代目」、🏛 登記の法人設立は 1989 年。**3 つの数字が並立している。**⚠️ **さらに造り手サイト自身が Emile の生年を `1860` と `1890` の 2 通りに書いている。**
- ❌ **「RM（レコルタン・マニピュラン）」と断定しない。** 職業番号を確認できていない。
- ❌ **他の「グラン・クリュ年号付き」と混同しない。** このドメインには `Millésime Grand Cru`（75/25）と `Collection René Grand Cru`（75/25）が別に在る。**「Goutorbe の 2015」だけでは特定できない。**
- ❌ **「Egrot & filles」を同じワインとして語らない。** 当主の娘の別ブランド・別法人である。

## Akio's Insight

## Canonical Conflict

**衝突 2 件。いずれも本 batch では実行していない（記録のみ）。**

---

### 衝突 ①: `CC-H-GOUTORBE-01` — `CDX-135` / `CDX-136` の対が 2 軒目の生産者で再現

1. **衝突の内容**
   OBP 2 行（`obp-beverage-2026-08:4e20e860a1` = 2012、`obp-beverage-2026-08:e5213ec843` = 2015）はともに `match_state = unresolved` / `cuvee_state = unresolved` / `vintage_state = unresolved` / `confidence = 0.0` を返す。evidence は 2 行とも `'H. Goutorbe' の canonical キュヴェ 1 件に一致無し: 'Grand Cru Brut'`。
   🔴 **ところが canonical にはその 1 件として `goutorbe-special-club-2012` が存在し、`producer = "H. Goutorbe"`、`vintage = "2012"`、`classification = "Grand Cru Brut Special Club"` を持っている。**
   🔴🔴 **そして 2 行は同じ状態値でありながら原因が正反対である: 2012 は実在レコードの取り落とし、2015 は真の不在。**

2. **なぜ取り落とすように見えるか**
   matcher は `_parts` の派生値（`normalized_cuvee = "Brut"`）と canonical の `name`（`"Special Club Brut Grand Cru"`）を突き合わせている。**メニューがキュヴェ名を `source_section`（`FRANCE | SPARKLING > CHAMPAGNE | SPÉCIAL CLUB`）に繰り上げているため、行本文には `Special Club` の 2 語が存在しない。** 一方 canonical 側の `classification` は `"Grand Cru Brut Special Club"` であり、**メニューの `Grand Cru Brut` はこの文字列の先頭 3 語として逐語かつ部分集合で含まれている。** さらに `vintage` は両側とも `"2012"` で厳密一致し、`producer_state` は `exact` である。
   **すなわち matcher は ① `source_section` を参照していない ② `name` 以外のフィールド（`classification`）を照合していない ③ ヴィンテージ厳密一致 ＋ 生産者一意を単独では昇格根拠にしていない —— の 3 点のいずれか（または全部）で落としている。**
   🔴 **A. Margaine（`CC-A-MARGAINE-01`）で記述された機構と完全に同一である。生産者が違っても、`rank` が `Premier Cru` から `Grand Cru` に変わっても、同じ形で落ちる。＝ これは生産者固有のデータ不備ではなく、matcher の入力設計の欠陥である。**

3. **evidence**
   - 🔍 canonical 実測（928 要素・`goutorbe` 全文検索ヒット **1 件**）: `id=goutorbe-special-club-2012`, `producer="H. Goutorbe"`, `name="Special Club Brut Grand Cru"`, `vintage="2012"`, `classification="Grand Cru Brut Special Club"`, `subregion="Aÿ Grand Cru"`。
   - 🔍 intake 実測: 2 行とも `producer_state="exact"` かつ `proposed_canonical_producer_id="producer:h-goutorbe"`、`proposed_canonical_cuvee=null`。**生産者は解決している。落ちているのはキュヴェとヴィンテージだけ。**
   - 🏢 外部の裏づけ: Club Trésors 公式が 2012 年産 Spécial Club の生産者 20 軒に `Champagne Henri Goutorbe à Ay` を明記。🏢 Club 商品フィシュ本文が `Millésime 2012` を刷る。**canonical のレコードは実在する製品に対応している。**
   - 🔍 **2015 側の不在も実測した**: canonical の `goutorbe` ヒットは 1 件のみであり、`vintage="2015"` のレコードは**無い**。**この行の `unresolved` は正しい挙動である。**

4. **OBP への影響**
   - **2012 行**: 本来 `resolved` になるべき行が `unresolved` として滞留している。**$350 の在庫が canonical と結合していない。**
   - **2015 行**: `unresolved` は正しい。**ただし対応する製品が実在するかどうかは本 batch でも確定できていない**（§Open Questions 1）ので、**新規レコードを作ってはならない。**
   - 🔴🔴 **2 行は同じ状態値・同じ evidence 文字列・同じ生産者・同じセクションでありながら、正しい処理が正反対である。`match_state` で一括処理すれば、2012 に重複レコードが 1 件生まれ、2015 に根拠の無いレコードが 1 件生まれる。**
   - 🔴 **波及**: A. Margaine ドシエが 🔍 実測した「canonical 内で `special club` を含むレコード **17 件**」のうち、本 batch で 2 件目（`H. Goutorbe`）が同じ欠陥を持つことが確認された。**`CDX-135` の blast radius は単発ではない。**

5. **推奨解決策（本 batch では実行しない）**
   - matcher の照合対象に `source_section` の末端トークン（ここでは `SPÉCIAL CLUB`）を、**`_parts.label` が `null` の場合に限り**キュヴェ候補として供給する。
   - canonical 側の照合フィールドを `name` だけでなく `classification` にも広げ、**メニュー文字列が canonical 文字列の部分集合であるケース**を昇格候補にする。
   - `producer_state = "exact"` ＋ `vintage` 厳密一致 ＋ 当該生産者の canonical レコードが 1 件のみ、という 3 条件が揃う場合を、レビュー待ちの高信頼候補として**別状態**に置く（`unresolved` と混ぜない）。
   - 🔴 **`special club` を含む canonical 17 件と、OBP の `SPÉCIAL CLUB` セクション全行を突き合わせ、「取り落とし」と「真の不在」を行ごとに仕分ける一括棚卸しを行う。**
   - ⚠️ **いずれも matcher / canonical の変更であり、本 batch の権限外。実行していない。**

6. **confidence**
   **高（2012 行について）** —— canonical レコードの実在、ヴィンテージ厳密一致、🏢 機関による製品実在の名指し確認、の 3 つが揃っている。
   **高（2015 行が canonical に無いことについて）** —— 全文検索で実測。
   **中（2015 行の製品が現実に存在するかについて）** —— 未確認。

---

### 衝突 ②: `CC-H-GOUTORBE-02` — `goutorbe-special-club-2012` の属性値が一次資料と矛盾する／無出典である

1. **衝突の内容**
   canonical レコード `goutorbe-special-club-2012` が保持する複数の属性が、本 batch で実測した ✅ 造り手署名層および 🏢 機関層と**一致しない**、または**どの層からも裏づけられない**。

2. **なぜ衝突か（フィールド別）**

| canonical フィールド | canonical の値 | 実測した一次資料 | 判定 |
|---|---|---|---|
| `grapes` | `["Pinot Noir 80%", "Chardonnay 20%"]` | ✅ 造り手 Spécial Club 頁 **70/30**（2015-10-09 と 2026-02-19 の 2 時点） ／ ✅ 造り手 `cuvees.html` **70/30** ／ 🏢 Club 商品フィシュ **70% Pinot Noir / 30% Chardonnay** | 🔴🔴 **3 層から矛盾。誤り。** |
| `terroir_en` | `Deep chalk soils of Aÿ grand cru` | 🏢 Club 商品フィシュ `Terroir : Aÿ (**Argilo Calcaire**)`（粘土石灰質） | 🔴 **矛盾。** |
| `tasting` / `tasting_en` | `ダークチェリー、プラム、スモーク、スパイス、トースト` / `Dark cherry, plum, smoke, spice, toast` | 🏢 Club 商品フィシュ `Des notes de **citron** se révèlent sur un thème **floral**. La bouche est **ronde et fraiche**.` | 🔴 **方向が逆。** |
| `aging` / `winemaking` | `8+ years sur lie` / `8 年以上のシュール・リー熟成` | ✅ 造り手 `maison.html` `les flacons sont conservés **au moins trois ans** sur lies avant le dégorgement` | ⚠️🔴 **無出典。**（ハウス最低値は 3 年。8 年を示す資料は皆無。） |
| `winemaking_en` | `Hand-disgorged` | ✅ `Bertrand … apporte son soutien notamment **au dégorgement**`（担当者の記述のみ。手作業とは書かれていない） | ⚠️ **無出典。** |
| `dosage` | `Brut — 6 g/L` | ✅ 造り手は g/L を一切公開せず ／ 🏢 Club フィシュも数値なし（`Brut` の区分表示のみ） | ⚠️ **区分は正しいが数値は無出典。** |
| `drinking_window` | `Now–2033` | どの層にも該当記述なし | ⚠️ **無出典。** |
| `points` | `95` | 第三者評に一切到達していない（✅ `On parle de nous` 頁は実体が存在しない） | ⚠️ **無出典。** |
| `classification` | `Grand Cru Brut Special Club` | 🏛 CDC b) 項に `Ay` ／ 🏢 Club が 2012 年産生産者に名指し | ✅ **正しい。** |
| `vintage` / `subregion` | `2012` / `Aÿ Grand Cru` | 🏢 Club 商品フィシュ `Millésime 2012` / `Aÿ` | ✅ **正しい。** |

   ⚠️ **なお `winemaking` が言及しない事実が 🏢 Club フィシュに在る**: `Cuverie : Cuve Inox` ／ `Fermentation malolactique : **Effectuée**`。**canonical はマロラクティック発酵の実施に触れていない。**

3. **evidence**
   §Winemaking / §Style / §Location の各引用（すべて 2026-08-08 実体取得。md5 は §Sources）。特に 70/30 は **✅ 2 頁 ＋ 🏢 1 頁の計 3 経路**、および 📄 2015-10-09 捕捉で**時間方向にも**確認されている。

4. **OBP への影響**
   - **2012 行が `resolved` に昇格した瞬間、これらの誤った属性がそのまま店頭説明・`obp_note` に流れる。** 🔴 **`obp_note_en` は現に `grand cru certified Aÿ Pinot Noir with 8+ years aging` と書いており、これは接客でそのまま読み上げられる文である。**
   - 🔴 **CC-01 の修正を CC-02 より先に行うと、誤りが可視化されないまま本番に出る。順序が重要である。**

5. **推奨解決策（本 batch では実行しない）**
   - `grapes` を `["Pinot Noir 70%", "Chardonnay 30%"]` に訂正（✅🏢 3 層根拠）。
   - `terroir` / `terroir_en` を `Aÿ — argilo-calcaire`（🏢 Club 表記）に訂正。
   - `tasting` / `tasting_en` / `points` / `drinking_window` / `aging` / `dosage` の数値部を **出典が付くまで `null` または「未確認」扱い**にする。**書き換えではなく撤去が正しい**（誤った具体値は、値が無いことより有害である）。
   - `winemaking` に 🏢 実測の `Cuve Inox` / `FML effectuée` を追加。
   - ⚠️ **いずれも canonical の変更であり、本 batch の権限外。実行していない。**

6. **confidence**
   **高（`grapes` / `terroir` / `tasting` の矛盾について）** —— 独立 3 層および 11 年の時間幅で実測。
   **中〜高（`aging` / `dosage` / `drinking_window` / `points` の無出典について）** —— 「到達できなかった」であり「存在しない」ではない。⚠️ **造り手はテクニカルシートを一切公開しておらず（📄 CDX 実測 PDF 0 件）、🏛 TTB COLA も未取得なので、これらを裏づけ得る層に本 batch は到達していない。**

## Sources

**取得日はすべて 2026-08-08（`date` で実時刻を確認）。キャッシュ: `research/producers/_sources/h-goutorbe/`**

### ✅ 造り手署名層 — `www.champagne-henri-goutorbe.com`

**真正性ゲート（`D-2026-08-05-09`・最低 2 系統必要 → 🔴 3 系統通過）**
- ① 🔴🔴 **mentions légales の SIRET 照合が通った**: ✅ `mentions.html` が `Editeur du site Champagne Henri Goutorbe / 9 bis rue Jeanson - 51160 AY / **Siret : 35121251900018**` を刷る。**これは 🏛 登記の `CHAMPAGNE GOUTORBE PERE ET FILS` の siège SIRET と完全一致する。**（A. Margaine ではこの経路が制作会社の SIRET しか返さず使えなかった。**本件は最強の形で通った。**）
- ② 🏢 **機関フィシュが当該ドメインを掲げている**: Club Trésors 加盟者フィシュ本文が `info@champagne-henri-goutorbe.com` と `www.champagne-henri-goutorbe.com` の両方を印字。**通過。**
- ③ 🔴 **🏛 公的名簿がドメインを印字している**: HVE annuaire の `SAS CHAMPAGNE GOUTORBE PÈRE ET FILS` 行の `Site internet` 欄が `www.champagne-henri-goutorbe.com`。**通過。**（本ワークストリーム初出の経路。）
- 🔴 **AI 生成偽サイトの痕跡（`CDX-93`）は無し**: 📄 Archive に **2002 年**からの連続捕捉（155 URL）。制作会社は `Celuga.fr`（フッタに明記・パリ 17 区・RCS 表記あり）。生成 AI サイト特有の痕跡なし。

| 取得物 | HTTP / bytes | テキスト長（コメント・script 除去後） | md5 |
|---|---|---|---|
| `/`（トップ） | 200 / **5,546** | 272 | `148eec39391629d5e1c3ce982cb07b3b` |
| 🔴 `/cuvee-special-club-grand-cru.html` | 200 / **5,974** | 699 | `98ee49f8a2f6919146fe62f870b052de` |
| 🔴 `/cuvees.html`（全レンジのセパージュ） | 200 / 8,439 | 1,139 | — |
| 🔴 `/maison.html`（醸造・歴史の主根拠） | 200 / 6,329 | 1,356 | — |
| 🔴 `/famille.html`（HVE の自称・世代） | 200 / 6,043 | 824 | — |
| 🔴 `/vignoble.html`（苗木業） | 200 / 6,320 | 609 | — |
| 🔴 `/mentions.html`（**SIRET**） | 200 / 5,054 | 361 | — |
| `/cuvee-millesime-grand-cru.html` | 200 / 5,978 | 733 | — |
| `/cuvee-collection-rene-grand-cru.html` | 200 / 7,823 | 953 | — |
| `/importateurs.html`（🇺🇸 `Skurnik Wines`） | 200 / 14,019 | 3,078 | — |
| `/presentation.html` ／ `/savoir-faire.html`（ハブ頁） | 200 / 5,609 ／ 5,396 | 354 ／ 374 | — |
| `/plan-du-site.html`（**全 25 URL を列挙**） | 200 / 6,456 | — | — |
| ❌ `/robots.txt` | **404 / 1,259**（IIS 仏語 404） | — | — |
| ❌ `/pepiniere.html` ／ `/mentions-legales.html` | **404 / 1,259** | — | — |

🔴 **§7b の「殻」チェックを実施した（`CDX-143`）**: `<!-- -->` 内の総文字数はトップ頁・Spécial Club 頁とも **111 字**のみ。**殻化の兆候なし。**サイトは小さいが**本物で、内容を持っている**（`maison.html` の 1,356 字が陽性対照になっている）。
⚠️ **テクニカルシート PDF は 1 件も存在しない**（📄 CDX 155 URL 中 `application/pdf` **0 件**、live の `plan-du-site.html` 全 25 URL にも PDF なし）。**A. Margaine で最大の情報源だった層が、本件には無い。**

### 📄 Internet Archive 層
- **ToS 判定**: 造り手サイトに `robots.txt` は無く（404）、mentions légales は自動取得を禁じていない。🏢 Club の `robots.txt`（200 / 458 B）は `/wp-content/uploads/wc-logs/` 等と `?add-to-cart=` のみ Disallow。**取得対象はすべて許諾範囲内。**
- 🔴 **`CDX-45` の辞退: 本ドシエで辞退した URL は 0 本。失われた情報 = なし。**（未裁定論点は本件では発火しなかった。）
- 🔴 CDX の `original` を逐語で使用し、`https://web.archive.org/web/<ts>id_/<original>` 形式で取得。
- **造り手 Spécial Club 頁 `/cuvee-special-club-grand-cru.html`**: 🔍 **全 9 捕捉を列挙し、digest の変わり目 3 点を実体取得**:

| 捕捉 | bytes | md5 | テキスト長 | 本文 |
|---|---|---|---|---|
| 📄 **2015-10-09** | 7,274 | `5494ae9f420efaef886a5bd5649ccaff` | 720 | 🔴 **`PINOT NOIR : 70 % CHARDONNAY : 30 %`・ヴィンテージ無記載** |
| 📄 2023-05-22 | 2,396 | `9f7289132b458e9f679742c9f694fb3a` | — | ⚠️ **gzip 圧縮のまま返り、テキスト抽出不能**（後述） |
| 📄 **2026-02-19** | 5,974 | `98ee49f8a2f6919146fe62f870b052de` | 789 | 🔴 **同上。live と md5 完全一致** |

  🔍 **digest 分布: 2015-10-09 / 2015-12-14 / 2016-01-06 / 2016-02-19 / 2016-03-21 / 2016-04-25 の 6 件が `PCD5YZCWFD`、2023-06-01 と 2026-02-19 が `N5K2QO7WTP`、2023-05-22 が `23YSU7XDFQ`。**＝ **内容状態は実質 2 つだけ。11 年でセパージュは不変、ヴィンテージは終始無記載。**
  ⚠️ **`id_` 取得が gzip のまま返る捕捉がある**（2023-05-22。バイト列が非テキスト）。**md5 と digest の差だけを見れば「内容が変わった」と読めるが、実際は転送エンコーディングの差である可能性がある。本 batch では前後（2023-06-01 と 2026-02-19 が同一 digest）から内容不変と判断した。**
- **🏢 Club 商品頁の旧版** `20231004073808 /produit/h-goutorbe-special-club-2006-bouteille/`: 198,980 B / md5 `bcb5132393e5c7d75999ed6874a22490`。⚠️ **当時ショップは未稼働**（本文 `Ce service n'est pas encore activé.`）で、**テイスティングノートも `Millésime` も含まない。**＝ **Style 節のノートを年跨ぎ使い回しかどうか検証する対照が取れなかった。**
- 📄 **CDX（Club 商品・Goutorbe 分）**: `filter=original:.*goutorbe.*` で **8 URL**。**Spécial Club は 1 URL のみ**（他ヴィンテージの商品 URL は過去にも存在しない）。

### 🏢 Club Trésors de Champagne（`www.clubtresorsdechampagne.com`）
- 🔴 **`CDX-139` の指示どおり `sitemap_index.xml` から列挙した**（`/membres/` の直接叩きはしていない）。`sitemap_index.xml` 200 / 2,178 B → **13 の子 sitemap**。
- **`membre-sitemap.xml`** 200 / 27,460 B / **50 URL**（fr 25 / en 25）。🔴 **`https://www.clubtresorsdechampagne.com/membres/champagne-henri-goutorbe/` が在る ＝ 加盟の一次確認。**
- **加盟者フィシュ**: fr 200 / **246,970 B** / md5 `08fa112fc7245b56669f28f9c431542c` → テキスト **4,848 字** ／ en 200 / 244,708 B / md5 `0f7622d65b83a4bf1058e59e5da967c8`。**22 ha・70/25/5・1970 年創業・畑 9 か所・Emile/René/Nicole/Bertrand/Etienne・住所・`info@champagne-henri-goutorbe.com`・`+33 (0)3 26 55 21 70`。**
- 🔴 **2012 年産発表記事** `/actualites/essi-avellan-marraine-des-cuvees-special-club-millesime-2012/` 200 / **248,709 B**。**Henri Goutorbe を名指しする 20 軒の一覧＋総本数 151,300 本＋René Goutorbe が Club 会長。**
- **`actualites-sitemap.xml`** 200 / 8,489 B / **13 URL**。🔍 **年別発表記事は 2012・2013・2014・2017 の 4 本のみ**（2015・2016・2018 は無い）。
- **`product-sitemap.xml`** 200 / 85,537 B / **189 URL**。🔍 `special-club` 商品 **35 件**（年別: 2006:2 / 2011:1 / 2012:3 / 2013:5 / 2014:7 / **2015:9** / 2016:5 / 2017:1）。🔍 Goutorbe 商品 **8 件**。
- 🔴 **Goutorbe Spécial Club 商品フィシュ** `/produit/h-goutorbe-special-club-2006-bouteille/` 200 / **243,715 B**。
  ⚠️🔴 **`CDX-140` が再現した: URL slug は `2006` だが、本文は `Millésime **2012**` である。** **URL 文字列からヴィンテージを読んではならない。**（A. Margaine では slug `2013` に対し本文 `2016` だった。**同一サイトで 2 例目。slug の陳腐化はこのサイトの常態である。**）
- `robots.txt` 200 / 458 B。**取得対象はすべて許諾範囲内。**

### 🏛 公的登記・法令
- **INSEE/RNE `recherche-entreprises.api.gouv.fr`**: `q=goutorbe&activite_principale=01.21Z` → **20 件** / 38,444 B ／ `q=henri+goutorbe` → 16 件 / 33,908 B ／ `q=goutorbe+champagne` → 17 件 / 41,976 B。**さらに SIREN 5 本を個別照会**（351212519 / 780358420 / 330705518 / 494648041 / 422523688）。
  🔴 **`CDX-141` の要求どおり個別レコードを読んだ結果、一覧では `date_cessation: None` だった `HENRI GOUTORBE` に `date_fermeture: 2009-02-01` と `etat_administratif: C` が現れた。一覧だけでは閉鎖が見えない。**
  ⚠️ **`libelle_activite_principale` は全レコードで `null` を返す。NAF コードの公式ラベル文字列は取得していない。**
- 🏛 **`geo.api.gouv.fr`**: `?code=51030` → `{"nom":"Aÿ-Champagne","code":"51030","codesPostaux":["51150","51160"],"population":5103,"anciensCodes":["51064","51347"]}`。⚠️ `?code=51064` / `?code=51347` はいずれも **`Not Found`**（廃止コードは解決しない）。`?nom=Mareuil-sur-Ay` / `?nom=Bisseuil` はいずれも **`[]`**（＝ 現存コミューンではない）。
- **INAO / BO-Agri**: 🔴 **ファイル名を推測せず、製品頁 `https://www.inao.gouv.fr/produit/champagne-21054`（200 / 748,153 B）からリンクを列挙して取得した**（§7b）。
  - **2025-07-31 homologué 版**（BO-Agri `document_administratif-677d59b2-…`）: **611,283 B / 28 頁 / md5 `d2f945ab7cda0ddf597d7cc0076bbdaf`**。
  - **2019-06-19 版**（INAO extranet `PNOCDCAOC-Champagne-20190619.pdf`）: **568,833 B / 28 頁 / md5 `73501cc16856b42aece0d6e88252a6b1`**。
  - 🔴 **両 md5 は A. Margaine ドシエの実測値と完全一致した。再現性を確認。**
  - 🏛 **本文で AOC 名を読んだ**（`D-2026-08-08-03`）: 2025 版冒頭 `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE …`。**別 AOC の取り違えは無い。**
  - 🔴 **抽出は `pdftotext -enc UTF-8 -layout`。in-document 陽性対照を先に通した（`CDX-111`）**: `Champagne` 34 / 36 件、`appellation` 37 / 68 件、`grand cru` 各 2 件、`premier cru` 各 3 件。**`\s*-\s*` 正規化前後で全件数が不変**（本 PDF に空白注入なし）。
  - 🔴🔴 **新しい罠を実測: `Aÿ` の raw ヒットは 2 版とも 0 件、`Ay` は 3 件。**（同様に `Mareuil-sur-Aÿ` 0 件 / `Mareuil-sur-Ay` 1 件。）**発音記号を正規化せずに照合すれば「Aÿ は grand cru ではない」という真実と正反対の結論に到達する。**
- **Agence Bio opendata**: 陽性対照 `?siret=94396083100023` → `nbTotal 1` / 2,428 B（**照会と同一パラメータ `siret=` で対照を取った**）。対象 **8 SIRET すべて `nbTotal 0`**。`?nom=GOUTORBE` → `nbTotal 2`（**いずれも別法人。§Farming**）。
- **HVE annuaire（data.gouv.fr、2025-06-01 時点）**: CSV **md5 `19eb9c2c48978f71f08eee0b1898e5ae`**。**`csv.reader`（delimiter `;`、cp1252 デコード）で 25,330 行**（`grep` は使っていない —— `CDX-78` / `CDX-98`）。ヘッダ 11 列。陽性対照 `T.P.A.` **1 行** ／ ⚠️ `LEFLAIVE` **0 行**（対照として不適） ／ コミューン対照 `AY*` **46 行** ／ 🔴 対象 `GOUTORBE` **5 行**（うち本体 1・一族 2・別生産者 2）。
- **RDAP**: 🔍 **本件では実施していない。**真正性ゲートが SIRET 照合（①）＋ 機関 2 系統（②③）で 3 通過したため、登録日照合は不要と判断した。 → §Open Questions 6

### 🏛 TTB COLA — **未取得（`unretrieved`）。🔴 ただし今回の失敗様態は `CDX-133` とは別物である。**
- **陽性対照** `https://www.ttb.gov/` → **HTTP 200 / 118,518 B / md5 `f51bae7eb381317631510c031a738b46`。`Your support ID is:` は 0 件 ＝ challenge なし。ホストには到達できている。**
- **ブランド検索（3 クエリ）**:

| クエリ | HTTP | bytes | md5 | `Your support ID is:` | 実際に起きたこと |
|---|---|---|---|---|---|
| `GOUTORBE` | 200 | 39,233 | `fcd478ce3843292a36d0e9aa15366747` | **無し** | 🔴 **検索フォームが返っただけ** |
| `H GOUTORBE` | 200 | **39,233** | **`fcd478ce…`（同一）** | 無し | 同上 |
| `HENRI GOUTORBE` | 200 | **39,233** | **`fcd478ce…`（同一）** | 無し | 同上 |

- 🔴🔴 **新しい罠（`CDX-133` の鏡像・未採番）: challenge 文字列が**無い**ことは「検索が走った」ことを意味しない。** 上の 3 応答は **HTTP 200・challenge マーカー皆無**でありながら、本文を読むと **`Information / Error Messages: Please enter at least one search criterion.`** —— **クエリは 1 つも処理されていない。**
  🔴 **判別子は「相異なるクエリが byte 単位で同一の応答を返したこと」である。** `CDX-133` は「md5 が違っても検索は走っていない（challenge が support ID を埋める）」と教えた。**本件はその逆で、「md5 が同一 ＝ クエリが読まれてすらいない」。両方向とも、md5 は判別子として使えない。**
  🔴 **正しい判別子は陽性の signal（結果表・件数表示）の存在であり、challenge 文字列の不在ではない。**
- **再試行**: 必須の日付範囲を付けて `publicSearchColasBasicProcessAction.do` に 2 窓（1996-01-01→2010-12-31 / 2011-01-01→2026-08-08）で照会 → **いずれも HTTP 302 / 0 B（空 body）**。**取得できていない。**
- 🔴 **結論: 「未取得 (not retrieved)」である。「未登録 (not registered)」ではない。**
- 🔴 **本件での損失は具体的である**: `_parts.label = null` の 2 行に対し、**ボトルに実際に何が刷られているかを示す 🏛 経路は COLA しか無かった**（造り手はテクニカルシートを 1 件も公開していない）。**生産者区分（RM/NM/RC）と CIVC 職業番号、ドザージュ実数、および 2015 年産の米国輸入実績**が、これにより取得できていない。
  🔍 **なお ✅ 造り手は米国輸入元を `Skurnik Wines` と明示しており、COLA が存在する蓋然性は高い。** ⚠️ **`CDX-86` に従い label 画像は 1 枚も取得していない（検索自体が通っていないため）。**

### 🔍 THÉSEUS 内部
- `migration/out/export/db_wine_canonical.json` — **read-only で読解のみ。928 要素・`producer` 異なり 383・`goutorbe` ヒット 1 件。**
- `~/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json` — **read-only。704 行のうち担当 2 行を verbatim 抽出。**

## Confidence

- `reached_70`: **true**
- `estimated_completeness`: **85%**
- `confidence`: **high（2012 行・Identity・Location・Farming・Canonical Conflict について） / medium（2015 行について） / medium-low（Style について）**

| 節 | 完成度 | 根拠と欠落 |
|---|---|---|
| Identity | **95%** | 🏛 登記 5 法人＋役員生年＋SIRET を実測、**エポニム法人の閉鎖日（2009-02-01）まで特定**、同姓 6 件超を除外。✅ SIRET が署名層と直結。**欠落 = RM/NM 区分と CIVC 番号。** |
| Overview | **95%** | ✅🏢🏛 の 3 層一致（22 ha・Aÿ・苗木業）。 |
| History | **80%** | ✅ 4 世代の系譜と各人の生没年、🏛 登記との整合まで実測。⚠️ **造り手サイト自身が Emile の生年を 2 通りに書く／創業年が 3 通り並立。** |
| Location | **95%** | 🏛 法令本文で `Ay` = grand cru を 2 版で確定し、**畑 9 か所すべてを法令の b)/c) 項に照合**。🏛 geo API で合併コミューンの罠まで実測。 |
| **Farming** | **90%** | 🔴 **HVE を 🏛 公的名簿の実行で陽性確認（3 法人・認証日 2024-07-01）し、✅ 造り手の自称と一致させた。** Agence Bio は **8 SIRET 全数** ＋ 陽性対照（同一パラメータ）で陰性を確定し、**同姓の偽陽性 2 件を除外した。** ⚠️ **欠落 = VDC 未照会**、および **2012／2015 当時の栽培実態は認証からは言えない（`CDX-138`）**。 |
| Winemaking | **65%** | ✅ ハウス方針 1 段落（区画別醸造・3 月アッサンブラージュ・最低 3 年シュール・リー）＋ 🏢 Spécial Club 固有の 2 点（Cuve Inox・FML 実施）。🔴 **欠落が大きい: テクニカルシートが 1 件も存在せず（PDF 0）、ドザージュ実数・熟成実数・tirage/dégorgement 年は全層で不明。** |
| Style | **50%** | 🔴 **本ドシエ最弱。** ✅ 造り手の記述は **1 文のみ**。🏢 Club のノートは在るが**年跨ぎ使い回しの検証対照が取れなかった**（Archive 捕捉 1 件がショップ未稼働）。第三者評ゼロ（`On parle de nous` 頁が実在しない）。**バーは他節で満たしており、ここは「薄い」と正直に報告する（パディングしていない）。** |
| **Important Cuvées** | **85%** | 🔴 **2012 は 🏢 機関が名指しで確定（20 軒・151,300 本）。2015 は Club の宣言年であることまで確定し、Goutorbe の参加は未確認**（不在の証明ではない）。OBP 2 行への紐付けを行ごとに明示。**同ドメインの「グラン・クリュ年号付き」3 本の取り違え危険まで記述。** |
| Staff Notes | **95%** | 芯 4 点＋⚠️ **13 項目**。すべて本文の実測に対応。**canonical の誤値がそのまま接客文になる危険を名指しした。** |
| Canonical Conflict | **95%** | `CDX-135`/`-136` 型を行ごとに仕分けて 1 件、属性矛盾を 10 フィールド表で 1 件、計 2 件を 6 項目で escalate。**修正順序（CC-02 を先に）まで指定。** |

## Open Questions

1. ❓🔴 **H. Goutorbe は 2015 年産 Spécial Club を tirage したか。** 🏢 Club は 2015 の発表記事を持たない（2015・2016 の記事はどの層にも無いが、両年の商品は 9 件・5 件ある ＝ **記事の不在に signal は無い**）。Club の商品棚に Goutorbe の Spécial Club は 2012 の 1 件のみ。✅ 造り手はヴィンテージを一切書かない。→ **解決経路: 🏢 Club への直接照会、または現物のバックラベル（Club クレストとミレジム表記）。** 🔴 **これが本ドシエ最大の未解決点であり、$400 の在庫 1 行に直結する。**
2. ❓ **canonical `goutorbe-special-club-2012` の `aging` / `dosage` / `drinking_window` / `points` の出所。** 本 batch のどの一次資料とも接続しなかった。**造り手がテクニカルシートを公開しておらず（PDF 0 件）、🏛 COLA も未取得**なので、これらを裏づけ得る層に到達していない。 → CC-02
3. ❓ **Emile Goutorbe の生年（✅ `maison.html` は 1860、✅ `vignoble.html` は 1890）。** **同一ドメインの 2 頁が 30 年ずれる。**没年 1956 は一致。どちらが正しいか判定する資料に到達していない。
4. ❓ **`PEPINIERES VITICOLES GOUTORBE ET FILS` の NAF `01.24Z` が実態（ぶどう苗木業）と合っているか。** 一族の苗木活動は `01.24Z` と `01.30Z` の 2 コードに分かれている。⚠️ **API が `libelle_activite_principale` を `null` で返すため、コードの公式ラベルを確認できていない。**（別ドメイン `www.pepinieres-goutorbe.com` が ✅ 造り手サイトから 2 頁でリンクされているが、**本 batch では取得していない**。）
5. ❓ **VDC（Viticulture Durable en Champagne）認証の有無。** HVE が陽性だった本件でも、VDC は別制度であり未照会。Comité Champagne 系の名簿に到達していない。
6. ❓ **🏛 RDAP を実施していない。** 真正性は SIRET ＋ 機関 2 系統の計 3 通過で満たしたため省略した。**ドメイン登録日と 📄 CDX 最古捕捉（2002 年）の整合は未確認。**
7. ❓ **`CC-H-GOUTORBE-01` の波及範囲。** canonical には `special club` を含むレコードが **17 件**あり、本 batch で **2 件目**（A. Margaine に続き H. Goutorbe）が同じ欠陥を示した。**OBP の `SPÉCIAL CLUB` セクションに何行あり、そのうち何行が「取り落とし」で何行が「真の不在」かを、まだ棚卸ししていない。**
8. ❓ **`Aÿ-Champagne` の `anciensCodes`（51064 / 51347）がどの旧コミューンか。** 🏛 geo API では廃止コードが解決しない。**`Bisseuil` と `Mareuil-sur-Ay` はいずれも現存コミューンではない**ことまでは実測したが、**2 コードとの対応は確認していないので断定していない。**
