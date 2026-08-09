# Mouzon-Leroux

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Mouzon-Leroux"` のレコードは実測 3 件。**全文字列走査（`json.dumps` 全体に対する `mouzon` の小文字一致）でも 3 件で一致し、`leroux` の走査は別生産者 `Maison Benjamin Leroux`（4 件）と `Domaine de Cassiopée`（1 件・説明文中）を返す。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **`384` は引用しない（`CDX-69`）。**
> 🔍 **`source_section` フィールドは canonical 928 件中 0 件（`CDX-149` 再確認）。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`champagne-mouzon-leroux.com`・下記 2 経路で真正性を確認） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE-RNE / `recherche-entreprises`・Agence Bio opendata・Ecocert 証明書レジストリ・HVE annuaire (data.gouv)・INAO/BO-Agri cahier des charges・TTB COLA） ／ `🏢` **機関発行者**（Demeter France・Club Trésors de Champagne・Comité Champagne） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:e4574a6f97` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS` | `'L'Ascendant Solera,' Grand Cru Extra Brut` | NV | $240 | `alias` 0.9 |
>
> 🔍 **matcher の提案先**: `cuvee:mouzon-leroux-l-ascendant-extra-brut-grand-cru-solera`（canonical id `mouzon-leroux-ascendant-solera`）。
> ✅ **突合先の選択は正しい。**造り手自身のキュヴェ名 `L'Ascendant` と一致し、他の 7 キュヴェのいずれとも衝突しない。
> 🔴🔴 **しかしそのレコードが載せている技術数値は、造り手の記述と 1 つも一致しない。**→ 冒頭 ③ ／ §Canonical Conflict `C-1`
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-14` / `-18`：probe は仕事を順序づけるが拒否してはならない。`CDX-176`：`matchType=domain` で取る）**
>
> | 項目 | 実測 |
> |---|---|
> | 照会 | `matchType=domain`・`url=champagne-mouzon-leroux.com`（`prefix` + `/*` は使っていない） |
> | 行数 | **1,564 行** ／ **ユニーク URL 371 本** |
> | 日付幅 | **2002-12-08 → 2022-07-14**（`limit` 到達によるものではない。`.html` 捕捉は 2025-05-20 まで存在する） |
> | status | `200` 1,095 ／ `-` 234 ／ `302` 85 ／ `301` 79 ／ `404` 67 ／ `403` 4 |
> | PDF | **2 本**（`plaquette.pdf` 2014/2015/2016・`plaquette2020.pdf` 2021-03-05） |
> | 🔴 OBP のヴィンテージ（NV）を挟む捕捉 | **該当なし（NV のため定義できない）。ただし `L'Ascendant` の造り手フィシュは 2020・2022・2023・2024・2025 と繰り返し捕捉されている** → 冒頭 ③ |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> ⚠️ **`CDX-45` に関する記録（辞退は発生していないが、条件は記録する）。**
> **`robots.txt` は HTTP 200 / 2,189 B / md5 `301f7ecc36e969e649a9152bc9e24172`、本文に `User-agent:` を持つ真正の robots.txt であり（`CDX-156` 対策）、`Disallow` は Drupal の管理・検索パスのみ。`Crawl-delay: 10` を明示しており、本調査は 8–10 秒間隔を守った。**
> ⚠️ **一方 ✅ `mentions-legales` は「本サイトの文書の複製は個人利用に限る」「本サイトへのハイパーリンク設置は事前許諾を要する」と述べている。本書は本文の長文転載を行わず、技術数値（品種比率・ドザージュ・区画）と短句のみを引用している。**
>
> 🔴 **プロベは 1 本の PDF を実質的に奪った（記録のみ）。**
> 📄 `plaquette2020.pdf`（`20210305064420`）は **ちょうど 1,048,576 B（= 1 MiB）で打ち切られて返り**、`pdftotext -layout` の抽出は **0 文字**。`file` は PDF と判定するが中身は読めない。**`CDX-132` の逆型（抽出が死んでいるのではなく、原本が途中で切れている）。**本書はこの PDF から一行も引用していない。
>
> ---
>
> 🔴🔴 **① 造り手ドメインは「名前順列」で得ていない。許された経路①で得た。**
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 **機関ディレクトリの外部リンク** | ✅ **成立。**🏢 **Demeter France**（認証機関）の会員フィシュ `demeter.fr/adherents/s-a-r-l-mouzon-leroux/`（HTTP 200 / 79,996 B）が、会員名 **`SARL MOUZON LEROUX`** に対して外部リンク **`https://www.champagne-mouzon-leroux.com/fr`** を刷っている。**同フィシュの `robots.txt` は `Disallow:`（空）＝全許可。** |
> | ② 🏢 **フィシュ本文のメールドメイン**（`CDX-134`） | ✅ **独立に成立（後付けの裏取り）。**📄 🏢 Club Trésors de Champagne の会員フィシュ（2014–2018 捕捉）が `champagne-mouzon-leroux@wanadoo.fr` を刷る。**ドメイン部は `wanadoo.fr` なので導出には使えないが、ローカル部が `champagne-mouzon-leroux` と一致する。** |
> | ③ 🏛 RDAP registrant × INSEE siège | 未起動（①で足りた） |
>
> 🔴🔴 **真正性の確認（`CDX-93` 対策）——ただし『mentions légales の SIREN』はこのサイトでは使えなかった。→ `CDX-185`**
> ✅ **mentions légales 本文が刷る住所 `16 rue Basse des Carrières - 51 380 VERZY` は、🏛 INSEE-RNE の `SARL MOUZON-LEROUX`（SIREN `384027124`）の siège 住所と一字一句一致する。**
> ✅ **サイトが列挙する 8 キュヴェ名（`L'Atavique` `L'Incandescent` `L'Ascendant` `L'Ineffable` `L'Angélique` `Les Fervins` `L'Opiniâtre` `L'Exaltant`）は、🏢 Demeter の商品一覧および 🏛 TTB COLA の `Brand Name: MOUZON LEROUX` の承認記録と一致する。**
> 🔴🔴 **しかし mentions légales が刷る SIRET `78038582900012` は、この造り手の番号ではない。**🏛 `recherche-entreprises` で引くと **`COMITE INTERPROFESSIONNEL DU VIN DE CHAMPAGNE (CIVC)` / enseigne `COMITE CHAMPAGNE` / `5 RUE HENRI MARTIN 51200 EPERNAY` / NAF `94.11Z`** が返る。原文は `Ressortissant du Comité Champagne SIRET 78038582900012` であり、**この SIRET は「所属先である機関」の番号である。**
> 🔴 **ブリーフ規則 11 の「mentions légales の SIREN で真正性を確認せよ」を字義どおり実行すると、このサイトの所有者を『CIVC』と判定する。**→ `CDX-185`
>
> ---
>
> 🔴🔴 **② 登記が述べたこと —— 「Mouzon-Leroux」は 1 法人ではない。ヴェルジーには `MOUZON` 名義の法人が 17 件ある。**
>
> 🏛 `recherche-entreprises`（`q=MOUZON&code_postal=51380`）は **`total_results: 17`** を返す。うち本件に関係するのは 3 件で、**すべて同じ住所 `16 RUE BASSE DES CARRIERES 51380 VERZY` に立っている。**
>
> | | 🏛 **`SARL MOUZON-LEROUX`** | 🏛 **`SARL CHAMPAGNE MOUZON PERE ET FILS`** | 🏛 **`PHILIPPE MOUZON`** |
> |---|---|---|---|
> | **SIREN** | **`384027124`** | **`504484569`** | **`333057040`** |
> | **SIRET（siège）** | **`38402712400013`** | **`50448456900018`** | **`33305704000011`** |
> | **NAF** | **`47.25Z`** 飲料小売（`naf25`: `11.02G`） | **`47.25Z`** 飲料小売 | **`01.21Z`** ブドウ栽培 |
> | **法形態** | SARL（`5499`） | SARL（`5499`） | 自然人企業（`1000`） |
> | **設立 / 活動開始** | **1992-01-09**（activité 2011-08-01） | **2008-05-02** | **1977-01-01** |
> | **状態** | **`A`** ／ `date_fermeture` **無し** | **`A`** ／ 無し | **`A`** ／ 無し（établissement 3） |
> | **Gérant / dirigeant** | **`MOUZON SEBASTIEN YVON DANIEL`（生 1980）** | **`MOUZON SEBASTIEN YVON DANIEL`（生 1980）—— 同一人物** | `MOUZON PHILIPPE` |
> | **`complements.est_bio`** | **`true`**（`liste_id_bio: [10270]`） | **`true`**（`[67315]`） | 🔴 **`false`** |
> | **TVA** | `FR57…` は別法人のもの。本社は未取得 | — | — |
> | **住所** | **16 RUE BASSE DES CARRIERES 51380 VERZY**（`complement_adresse: MR MOUZON PHILIPPE`） | **同上** | **同上** |
>
> 🏛 **同村・同姓の別法人（混同禁止）**: `MARIE CLAUDE LEROUX (MOUZON)`（SIREN `879047868`・`1 RUE IRENEE GASS`・NAF `01.21Z`・**`est_bio: true`**・Bureau Veritas `FR-BIO-10`）／`ALBERT MOUZON`（`431160472`）／`MOUZON MAUGET`（`431160415`）／`VIRGINIE MOUZON`（`510189442`）／`CATHERINE MOUZON (LECLERE)`（`880693684`）／`YVON MOUZON`（`302323019`・**閉鎖 2007-01-31**）ほか。
> ⚠️ **`MARIE CLAUDE LEROUX (MOUZON)` は名前が最も紛らわしいが、住所も SIRET も認証機関も違う。**
> ⚠️🔴 **登記は親子・承継・世代を一切述べていない。**本書は「9 代目」「父から子へ」といった語を主張しない。→ §Staff Notes ⚠️ ②
>
> 🔴 **`CDX-129` の型は本件では立たない。**OBP の対象は NV であり、かつ **`SARL MOUZON-LEROUX`（`384027124`）は 1992 年から今日まで `A`（`date_fermeture` 無し・`date_mise_a_jour` `2026-08-08T11:03:12`）**。ソレラの最古構成年 2014 の時点でも活動中である。
>
> ---
>
> 🔴🔴 **③ 【本ドシエの中心】OBP 行が指す canonical レコードは、キュヴェの選択は正しく、技術数値は 1 つも合っていない（`CDX-179` の再現）**
>
> ✅ **造り手フィシュ `champagne-mouzon-leroux.com/fr/lascendant.html`（HTTP 200 / 274,630 B / md5 `31d9b1839b54487ee8c2a3b4c41d47e5`・2026-08-09 取得）の全記載:**
> `Terroir : 100% Verzy Grand Cru, Grande Montagne de Reims` ／ `Assemblage : Solera de la cuvée l'Atavique depuis 2014` ／ `50% "L'Atavique" 2021 et 50% "L'Atavique" 2014...2020` ／ **`60% Pinot Noir, 40% Chardonnay`** ／ **`Dosage : Brut nature: 0 gr/litre`** ／ `Vieillissement dans nos caves après dégorgement : 6 mois en moyenne` ／ `Se décline en bouteille (75 cl)`
>
> | 項目 | 🔍 canonical `mouzon-leroux-ascendant-solera` | ✅ 造り手（2026-08-09） | 🏛 TTB COLA（ラベル承認） | 判定 |
> |---|---|---|---|---|
> | **品種** | `Pinot Noir ~75%` / `Chardonnay ~25%` | **`60% Pinot Noir, 40% Chardonnay`** | **`60% PINOT NOIR, 40% CHARDONNAY`**（`24135001000860` 2024-05-21 ／ `26134001000496` 2026-05-21 ／ `26131001000053` 2026-05-29） | 🔴 **誤り。3 経路が 60/40 で一致。** |
> | **ドザージュ** | `Extra Brut — 2 g/L` | **`Brut nature: 0 gr/litre`** | （ラベル記載は未取得） | 🔴 **誤り。`2 g/L` は同ドメーヌの `L'Angélique`（`Extra-brut : 2 gr/litre`）の数値である。** |
> | **熟成** | `Solera method (perpetual blend), continuously blended from oldest vintage` | `Solera de la cuvée l'Atavique depuis 2014` ／ 別頁で `Elevage sur lie en bouteille de 3 à 5 ans` | — | ⚠️ **方向は合うが、「何のソレラか」（＝`L'Atavique` のソレラ）が落ちている。** |
> | **`obp_note`「最古のワインはすでに 10 年以上」** | 主張 | **最古は 2014。2026 年時点で 12 年目。** | — | ✅ **数としては成立する。** |
> | **`obp_note`「グラスの中に複数の年代が重なっています」/ `multiple decades`** | 主張 | **2014…2021 の 8 年。すべて同一の 10 年代（2010 年代〜2021）。** | — | 🔴 **誤り。`decades` は成立しない。** |
> | **`obp_note`「シャンパーニュ唯一のソレラ方式 NV」/ `Champagne's only true solera NV`** | 主張 | 造り手は「唯一」と一言も書いていない | — | 🔴 **一次資料ゼロ。本書は排他性を主張しない。**→ §Staff Notes ⚠️ ⑤ |
> | **無濾過・無清澄** | 主張 | ✅ `Pas de filtration ni de collage`（`du-jus-de-raisin-au-champagne`）／🏢 Demeter フィシュも `pas de collage ni de filtration` | — | ✅ **裏が取れている。** |
>
> 🔴🔴 **さらに重い事実 —— メニューの `Extra Brut` は誤植ではない。造り手が表示を変えたのである。**
> 📄 **同一 URL の Internet Archive 捕捉を並べると、`L'Ascendant` の構成年とドザージュ表示が世代ごとに動いている。**
>
> | 📄 捕捉 | Assemblage | 品種 | Dosage |
> |---|---|---|---|
> | **`20220810142754`**（`/en/lascendant.html`・274,141 B・md5 `d32887b658a56ac159e656a029b2fd8e`） | `Solera with the "L'Atavique" since 2014` ／ `50% "L'Atavique" 2017 and 50% "L'Atavique" 2016/2014` | `60% Pinot Noir, 40% Chardonnay` | 🔴 **`Extra Brut: 1 gr/litre`** |
> | **`20250520131448`**（274,147 B・md5 `01973057c625ece660ed4f34fb982f10`） | `50% "L'Atavique" 2019 and 50% "L'Atavique" 2014...2018` | `60% Pinot Noir, 40% Chardonnay` | **`Brut Nature : 0 gr/litre`** |
> | ✅ **2026-08-09 ライブ** | `50% "L'Atavique" 2021 et 50% "L'Atavique" 2014...2020` | `60% Pinot Noir, 40% Chardonnay` | **`Brut nature: 0 gr/litre`** |
>
> 🔴 **メニューが刷る `Grand Cru Extra Brut` は、2022 年以前の出荷ロット（`Extra Brut 1 g/L`）と整合する。**
> 🔴 **canonical の `Extra Brut — 2 g/L` は、どの世代とも一致しない。**（1 g/L でも 0 g/L でもない。）
> ✅ **品種比率 60/40 だけは 2022→2026 で不変であり、これが canonical の `~75/25` を否定する最も強い一点である。**
>
> ---
>
> 🔴🔴 **④ ソレラは millésime ではない —— 法令の言葉で確定した（🏛 CDC 本文）**
>
> 🏛 **AOC `Champagne` cahier des charges、`arrêté du 30 novembre 2022` により homologué、BO du MASA 2022-12-15 掲載。**
> **取得**: `info.agriculture.gouv.fr/boagri/document_administratif-3b36a01e-8edd-4742-ade7-fbd3251816c4/telechargement`・HTTP 200 / `application/pdf` / **954,359 B** / md5 `9d1de818f35d26df8681556b62844d16` / **26 頁** / `pdftotext -layout` 抽出 **74,197 字**。
> **抽出の生存証明（`CDX-132` 対策）**: 文書内対照語 `Champagne` 28 ／ `récolt` 28 ／ `chardonnay` 2 ／ `petit meslier` 1 ／ `pinot` 4 ／ `6 mai 1919` 2 ／ `Verzy` 1。**`arbane` は 1 件・`arbanne`（n 二つ）は 0 件**（→ `CDX-153` 型のつづり差。造り手は `Arbanne`、法令は `Arbane B`）。
> ⚠️ **`CDX-157` 対策**: 本 PDF は冒頭 1 行目から `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « CHAMPAGNE »` 単独であり、他 AOC の束ではない。**節の offset を実際に読んで引用している。**
>
> 🏛 **I.― Nom de l'appellation**: `« ... reconnue initialement par le décret du 29 juin 1936, les vins répondant aux dispositions du présent cahier des charges ainsi qu'aux dispositions de la loi du 6 mai 1919 ... »`
>
> 🏛 **II. b) —— `grand cru` の根拠条項（全文）**:
> `« En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions " grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy. »`
>
> 🔴🔴 **ここでブリーフの記述と本文が食い違った。規則 12（`CDX-152`）に従い、テストを走らせずに矛盾を記録する。**
> **ブリーフは `CDX-165` として「Champagne の CDC はコミューンを列挙せず、1919-05-06 法 art.17 に委任している。したがってコミューン一覧テストはエラーを出さずに 0 を返す」と書いている。**
> 🔴 **本文は列挙している。17 コミューンが名指しで並び、`Verzy` はその 17 番目にある。**（法 1919 への参照は I 節にあるが、それは委任ではなく併存である。）
> 🔴 **同一の条項は 🏛 2024-09-11 の comité national 承認による修正案 PNO（`extranet.inao.gouv.fr/fichier/CDCPNOChampagne20240911.pdf`・854,591 B・29 頁・抽出 82,501 字）にも一字一句同じ形で存在する。**→ `CDX-186`
> ⚠️ **`Ay`（ダイアクリティカルなし）で刷られている。`CDX-153` の再現。**
>
> 🔴 **`CDX-152` は満たされている**: 条項は **`raisins récoltés sur le territoire`**＝**収穫地**に結びつく。登記 siège ではない。
> ✅ **本件では両方が Verzy に一致する。**✅ 造り手は全キュヴェのフィシュで `Terroir : 100% Verzy Grand Cru` と述べ、🏢 Demeter は `Leur vignoble se situe exclusivement sur le terroir de Verzy, "Grand Cru"` と述べ、🏛 登記 siège も `51380 VERZY`（INSEE commune `51614`）である。**したがってメニューの `Grand Cru` 表示は法令上 well-formed。**
> ⚠️ **`CDX-183`（CDC の cru コミューン名が INSEE の現行名と一致しない件）は本件では発火しない。**Verzy は現行 INSEE コミューン `51614` として実在し、CDC の綴りと一致する。**コミューン一覧テストは実行していない（不要かつ `CDX-165` が誤りであるため）。**
>
> 🏛 **NV / millésime の境界（IX 節）——「ソレラは millésime を名乗れない」の法的根拠**:
> - `« Les vins ne sont mis en marché à destination du consommateur qu'à l'issue d'une période d'élevage de quinze mois minimum à compter de la date du tirage en bouteille. »` → **NV は瓶内 tirage から最低 15 か月。**
> - `« Les vins susceptibles d'être présentés avec l'indication du millésime (millésimés) ne sont mis en marché ... qu'à l'issue d'une période d'élevage de trente-six mois minimum ... »` → **millésimé は最低 36 か月。**
> - `« Le dégorgement ne peut être effectué avant une période de douze mois à compter de la date de tirage ... »` → **デゴルジュマンは tirage から 12 か月以降。**
> - `« ... maintenant un volume suffisant de vins pour assurer l'assemblage et la constitution de vins de réserve ... les volumes de vins présentés avec l'indication du millésime (millésimés) sont inférieurs ou égaux à 80 % des volumes de vin de l'année considérée ... »`
> - `« Les vins de réserve (sauf pour les vins millésimés), issus des vendanges précédentes, apportent à l'assemblage des caractères plus mûrs de vins évolués. »`
>
> 🔴🔴 **すなわち法令は `vins de réserve`（前年以前の収穫由来のワイン）を明示的に想定し、かつそれを `millésimés` から明示的に除外している。**
> 🔴 **`L'Ascendant` は定義上 `vins de réserve` を含む（2014…2020 の蓄積 50%）。したがって millésime を名乗ることは法令上できない。NV 表示はこの帰結であって、造り手の任意の選択ではない。**
> 🔴🔴 **`solera` / `réserve perpétuelle` という語は、CDC 本文に 0 件である。**（`r[ée]serve perp` 0 ヒット、`solera` 0 ヒット。上記の対照語が生きていることは確認済み。）**法令はこの方式を名指しで規定も禁止もしていない。**
> ⚠️ **したがって「ソレラ」は法的カテゴリではなく、造り手が自分の言葉で述べている製法である。**造り手自身の表現は `Solera de la cuvée l'Atavique depuis 2014` であり、📄 🏢 Club Trésors のフィシュでも `Solera (L'Ascendant)` と分類されていた。
>
> ⚠️🔴 **本書が読んだのは 2022-11-30 homologué 版である。**🏛 Legifrance には `arrêté du 25 janvier 2024` と `arrêté du 31 juillet 2025` の 2 つの後続 homologation が存在する。**Legifrance 本体は HTTP 403 / 5,603 B のチャレンジ本文（`Enable JavaScript and cookies to continue`・`CDX-106` 型）を返し、本 run では開けなかった。**したがって **2022 年版が 2026-08 のボトルを支配していることは証明していない。**⚠️ **ただし上に引いた II b) は 2024-09-11 の PNO でも不変であり、この条項に限れば安定している。**→ `❓` Open Questions 3
>
> ---
>
> 🔴🔴 **⑤ 認証 —— 機関 × 期間 × scope × 法人 の 4 軸すべてが揃った稀なケース（`CDX-76` / `CDX-138`）**
>
> ### 🏛 Agence Bio 事業者レジストリ（`opendata.agencebio.org` / **同一パラメータ `siret=`**）
>
> | 照会 SIRET | 対象法人 | `nbTotal` | 認証機関 | 初回 engagement | scope（`productions`） | `etatCertification` |
> |---|---|---|---|---|---|---|
> | **`38402712400013`** | **`SARL MOUZON-LEROUX`** | **1**（`numeroBio 10270`） | **Ecocert France `FR-BIO-01`** | **`2011-06-20`** | `01.21.12 Raisin de cuve`（`AB` **かつ** `CS`・`anneeReferenceControle 2026`）／`11.02 Vins de raisin`（`AB` 2026）／`11.01.1 Boissons alcoolisées distillées`（`AB` 2026） | **`ENGAGEE`** |
> | **`50448456900018`** | **`SARL CHAMPAGNE MOUZON PERE ET FILS`** | **1**（`numeroBio 67315`） | **Ecocert France `FR-BIO-01`** | **`2020-04-01`** | `01.21.12 Raisin de cuve`（`AB` 2026） | **`ENGAGEE`** |
> | **`87904786800010`** | `MARIE CLAUDE LEROUX (MOUZON)`（別法人） | 1（`numeroBio 14972`） | **Bureau Veritas `FR-BIO-10`** | `2020-07-22` | `Raisin de cuve`（`AB` 2025） | `ENGAGEE` |
> | 🔴 **陰性対照（同一パラメータ）** | **`33305704000011`**（`PHILIPPE MOUZON`・NAF `01.21Z`） | 🔴 **`0`** | — | — | — | — |
>
> ✅ **陽性・陰性の両方が同一エンドポイント・同一パラメータで返っている（`D-2026-08-08-15` を満たす）。**`nbTotal: 0` は「エンドポイントが黙った」のではなく「その SIRET に記録が無い」である。
> 🔴 **`CDX-137` 対策**: `SARL MOUZON-LEROUX` の `nombre_etablissements` は 1 であり、siège 以外の SIRET は存在しない。**Agence Bio 側は活動地として `16 RUE BASSE DES CARRIERES` と `15 rue Basse des Carrières` の 2 住所を持つ。**
> 🔴 **`gerant` フィールドは `Sébastien MOUZON`。`dateMaj 2025-02-04`。`siteWebs` は空配列（＝この経路からはドメインを導出できなかった）。**
>
> ### 🏛 Ecocert 証明書レジストリ（Agence Bio が刷る証明書 URL を辿った）
> `certificat.ecocert.com/entreprise/EB9B7548-6B57-4B65-83D7-DD7F65254E67`
> **事業者名** `MOUZON LEROUX MOUZON Sébastien` ／ **住所** `15 rue Basse des Carrières, 51380 VERZY` ／ **規格** `Certification Agriculture biologique Europe` **`(EU) 2018/848 [FR]`** ／ **活動** `Agriculteur (production végétale)` `Trader` `Fabricant & Transformateur` ／ **カテゴリ** `Boissons alcoolisées` / `Fruits, noix, légumes et dérivés`。
> ⚠️ **同ページは証明書番号と有効期限を表示しない。**期間の権威は Agence Bio 側（`2011-06-20` engagement・`anneeReferenceControle 2026`）である。
>
> ### 🏢 Demeter France（バイオダイナミック認証機関）
> `demeter.fr/adherents/s-a-r-l-mouzon-leroux/`（HTTP 200 / 79,996 B）。**会員名 `SARL MOUZON LEROUX`。**商品種別 `Vins, bières et spiritueux`。
> 🏢 **本文（機関の記述）**: `Leur vignoble se situe exclusivement sur le terroir de Verzy, "Grand Cru" de la Montagne de Reims. Leurs vignes sont travaillées en biodynamie, la complantation dans les parcelles de plus de 500 arbres et arbustes puis l'introduction d'animaux (poules ou moutons) pour le pâturage l'hiver en font un vignoble particulièrement vivant.`
> 🏢 **同フィシュの商品一覧（`sur lattes` 表記）**: `Ratafia` ／ `Angélique 2020` ／ **`Blanche voie 2020`** ／ `Côteaux champenois 7 cépages 2020` ／ `Fervins 2020` ／ `ineffable 2020` ／ **`mont de bruyère 2020`** ／ `incandescant 2021`（rosé）。
> 🔴 **`Blanche voie` と `mont de bruyère` は造り手サイトの現行 8 キュヴェのナビには無い。**→ ⑥ ／ `❓` Open Questions 2
> ⚠️ **Demeter フィシュの住所は `5 Rue Haute Des Carrières` で、INSEE（`16 rue Basse des Carrières`）とも Ecocert（`15 rue Basse`）とも造り手サイト（`15/16 rue Basse des Carrières`）とも違う。**3 者 4 通り。**本書は住所を「Verzy 村内・rue des Carrières 周辺」以上に確定しない。**
>
> ### 🏛 HVE annuaire（data.gouv `au 01/06/2025`・CSV 3,240,226 B）
> 🔴 **`CDX-98` に従い `grep` せず Python で読んだ。**`utf-8-sig` は position 43 の `0xE9` で失敗 → `latin-1` で decode、`csv.DictReader(delimiter=';')`。**実測 25,329 行。**
>
> | 照会 | 結果 |
> |---|---|
> | ✅ **陽性対照 `SAS T.P.A.`** | **1 行。生存。**（`21 RUE EUGENE SPULLER / 21200 BEAUNE / Viticulture / 29/03/2024`） |
> | `Nom ou Raison sociale` に `MOUZON` | **2 行。**`MOUZON JEAN-FRANCOIS`（51150 BOUZY）／`SCEV LA MOUZONNERIE - CHAMPAGNE JEAN-CLAUDE MOUZON`（51360 VERZENAY）。**いずれも別法人・別コミューン。** |
> | `Commune == VERZY` | 🔴 **40 行。**（`SARL CHAMPAGNE LOUIS DE SACY` `SCEV PENET-CHARDONNET` `EARL CHAMPAGNE LEPREUX-PENET` ほか） |
> | `SARL MOUZON-LEROUX` | 🔴 **0 行** |
>
> 🔴 **ヴェルジー村内で 40 件が収載されている以上、この不在は「登録簿がこの村を覆っていない」ではなく「この事業者が載っていない」である。**
> ⚠️ **HVE は opt-out・全国カバレッジ約 29 %。不在は実践の不在を意味しない**（`CDX-138`）。**しかも本件は AB（Ecocert）と Demeter を持っており、HVE を取る動機自体が薄い。**
>
> ### ⚠️ Biodyvin
> **`biodyvin.com/les-vignerons/` は HTTP 404 / 196 B。**正しい経路を特定できなかったため **照会は成立していない。**🔴 **`CDX-111` に従い、Biodyvin について不在も存在も報告しない。**
>
> ---
>
> 🔴🔴 **⑥ 「Spécial Club」——本ドシエで最も反転しやすい事実。今日の名簿を見ると、確信をもって誤答する。**
>
> 🏢 **Club Trésors de Champagne（`Spécial Club` の唯一の発行主体・事務局は SGV Champagne 内）の会員名簿を、ライブと Internet Archive の両方で読んだ。**
>
> | 時点 | 会員数 | **`Mouzon-Leroux et Fils`** | 対照（同一頁の既知会員） |
> |---|---|---|---|
> | 📄 `20140418213955` | 28 | ✅ **#24 で在籍** | `A. Margaine` ✅ / `Henri Goutorbe` ✅ |
> | 📄 `20151002020045` / `20160401154132` / `20161130020644` | 28–29 | ✅ **在籍** | 同上 ✅ |
> | 📄 **`20180523095454`** | 29 | ✅ **在籍（最後の確認）** | 同上 ✅ |
> | 📄 **`20181017200741`** | — | 🔴 **消滅（0 ヒット）** | `Margaine` / `Goutorbe` は残存 ✅ |
> | 📄 2019 / 2020 / 2021 / 2022 / 2023 / 2024 | — | 🔴 **不在** | 同上 ✅ |
> | 🏢 **2026-08-09 ライブ**（`/le-club-tresors-de-champagne/les-vignerons-du-club/`・HTTP 200 / 411,986 B） | **25** | 🔴 **不在** | `A. MARGAINE`（Villers-Marmery）✅ / `Henri GOUTORBE`（Aÿ）✅ / Verzy 勢は `FRESNET-JUILLET` と `JUILLET-LALLEMENT` |
>
> 🔴🔴 **したがって `Mouzon-Leroux et Fils` は 2014–2018 年 5 月に Club Trésors de Champagne の会員であり、2018 年 5 月 23 日〜10 月 17 日のあいだに名簿から消えた。**
> 🔴🔴 **今日の名簿だけを見た調査は「Spécial Club は捏造」と結論する。過去の名簿だけを見た調査は「現在も Spécial Club 生産者」と結論する。どちらも誤りである。**→ `CDX-187`
> ✅ **対照は 3 経路とも生存**（`Margaine` / `Goutorbe` は本ワークストリームが B24・B25 で独立に扱った既知会員であり、全捕捉で正しくヒットする）。
>
> 🏢 **会員フィシュ（`membres/champagne-mouzon-leroux-et-fils`・16 捕捉・2014-04-18 → 2018-03-13）が刷っていた数値 —— 造り手が機関に申告した自己記述である。**
>
> | | 📄 `20140418162706`（37,456 B） | 📄 `20160828231043` / `20180313215109`（41,657 / 42,255 B） |
> |---|---|---|
> | **面積** | **10 ha** | 🔴 **7.5 ha** |
> | **encépagement** | `30% Chardonnay - 65% Pinot Noir - 5% Pinot Meunier` | `30% Chardonnay - 65% Pinot Noir - 4% Pinot Meunier, 1% Arbanne, Petit Meslier, Pinot gris, Pinot Blanc` |
> | **生産量** | **100,000 本** | 🔴 **60,000 本** |
> | **販売比率** | France 90% / Export 10% | 🔴 **France 25% / Export 75%** |
> | **栽培** | `bio-dynamique depuis 2008` ／ `en cours de conversion biologique depuis 2011` | `bio-dynamique depuis 2008` |
> | **レンジ** | `Gamme traditionnelle`（Grande Réserve / Rosé / Prestige / Prestige Millésimé / Blanc de Blancs Millésimé / **Cuvée Mouzon-Juillet**）＋ `Gamme naturelle` | 🔴 **`Gamme naturelle` のみ。`Solera (L'Ascendant)` が初めて記載される。** |
> | **Spécial Club キュヴェ** | **`Blanc de Noirs` / Terroir: Verzy / `Millésime futur : 2012`** | 🔴 **`Blanc de Noirs` と `Blanc de Blancs` の 2 本 / `Millésime futur : 2012`** |
> | **代表者** | `Sébastien Mouzon` | 同 |
> | **連絡先** | `16 rue Basse des Carrières 51380 VERZY` ／ `champagne-mouzon-leroux@wanadoo.fr` | 同 |
>
> 🔴🔴 **Club が公表した Spécial Club キュヴェは `Blanc de Noirs` と `Blanc de Blancs`、公表された最新 millésime は 2012 である。2013 の Spécial Club は、Club 側の資料には現れない。**
>
> ---
>
> 🔴🔴 **⑦ canonical の残り 2 レコード（OBP には無い）—— 1 件は数値が違い、1 件は存在しないキュヴェである**
>
> **(a) `mouzon-leroux-blanche-voie-2013`（`La Blanche Voie Grand Cru Brut Special Club` / 2013）**
> 📄 **造り手自身のフィシュ `/en/la-blanche-voie.html`（`20210727152926`・274,166 B・md5 `30602fb8e87507a24fb1e0791ba93b4b`）の全記載**:
> `La BLANCHE VOIE` ／ **`Parcellaire`** ／ `Terroir : 100% Verzy Grand Cru, Grande Montagne de Reims` ／ `Assemblage : Millésime 2013` ／ **`50 % pinot noir / 50% chardonnay`** ／ **`Dosage : Brut 0 : 0 gr/litre`** ／ `Aged in our cellars after disgorgement: 6 months on average` ／ `Available in bottles (75 cl)`
> ⚠️ **現行サイトでは `/fr/la-blanche-voie.html` も `/en/la-blanche-voie.html` も HTTP 404。**現行 8 キュヴェのナビにも無い。**ただし ✅ `les-recompenses` 頁には `La Blanche Voie : 15`（Guide Vert RVF 2019/2020）として残り、🏢 Demeter の商品一覧にも `Blanche voie 2020` がある。**→ 廃番ではなく、サイト構成から落ちているだけの可能性が高い（本書は断定しない）。
>
> | 項目 | 🔍 canonical | 📄 造り手 | 判定 |
> |---|---|---|---|
> | 品種 | `Pinot Noir 70%` / `Chardonnay 30%` | **`50 % pinot noir / 50% chardonnay`** | 🔴 **誤り** |
> | ドザージュ | `Brut — 5 g/L` | **`Brut 0 : 0 gr/litre`** | 🔴 **誤り** |
> | 区分 | `Grand Cru Brut Special Club` ／ tag `Special Club` | **`Parcellaire`**（Spécial Club の語は無い） | 🔴 **裏が無い。**しかも 🏢 Club の公表した Spécial Club は `Blanc de Noirs` と `Blanc de Blancs`、すなわち**単一色の品種構成**であり、50/50 のこのワインはそのどちらにも当たらない |
> | 熟成 | `8+ years sur lie` | フィシュに記載なし（✅ 一般記述は `Elevage sur lie en bouteille de 3 à 5 ans`） | ⚠️ **一次資料なし** |
> | `obp_note` の `SGC` 解説 | `スペシャル・クラブはフランスのグロワール生産者連盟SGCが選定` | 🏢 **発行主体は `Club Trésors de Champagne`（1971 年創設の association）。事務局アドレスが `sgv-champagne.fr` であるだけ** | 🔴 **機関名が誤り** |
>
> **(b) `mouzon-leroux-l-assemblage-2015`（`L'Assemblage Grand Cru Extra Brut` / 2015 / 5 品種 / `Extra Brut — 3 g/L` / `6+ years sur lie`）**
> 🔴🔴 **`L'Assemblage` というキュヴェは、造り手のライブサイト（8 キュヴェ）・📄 Internet Archive のユニーク URL 371 本・🏢 Demeter 商品一覧・🏢 Club Trésors フィシュ・🏛 TTB COLA のいずれにも 1 件も存在しない。**
> ✅ **canonical の記述内容（希少品種 Arbanne を含む複数品種のブレンド）に対応する実在キュヴェは `Les Fervins` である。**
> ✅ `/fr/les-fervins.html`（274,760 B・md5 `89029cf45b4d61ee81872ff1ac0f707c`）: `Parcellaire` ／ `100% Verzy Grand Cru` ／ **`100 % vendange 2018`** ／ **`Assemblage à même proportion des 7 cépages champenois : Arbanne, Petit Meslier, Meunier, Chardonnay, Pinot Blanc, Pinot Gris, Pinot Noir`** ／ **`Extra Brut : 1 gr/litre`**。
> 🏛 **TTB COLA `22292001000551`（APPROVED 2022-10-20 / `Brand Name: MOUZON` / `Fanciful Name: LES FERVINS` / `SPARKLING WINE/CHAMPAGNE` / `FRANCE` / 輸入者 `SKURNIK WINES, MICHAEL SKURNIK WINES, INC.` `NY-I-1262`）が実在を裏づける。**
> 🔴 **canonical のヴィンテージ（2015）・品種構成（5 品種・PN 50/CH 30/PM 10/PB 5/Arbanne 5）・ドザージュ（3 g/L）は、`Les Fervins`（2018・7 品種等量・1 g/L）とも一致しない。**
> 🔴 **さらに tag に `Special Club` が付いているが、⑥ のとおり 2018 年以降この造り手は会員ではない。2015 年産なら在籍期間内だが、Club が公表した Spécial Club は `Blanc de Noirs` / `Blanc de Blancs` であり `L'Assemblage` ではない。**
>
> ---
>
> 🔴 **⑧ 🏛 TTB COLA は使えた。3 バッチ分の「ブロックされている」という記録を、本 run は覆す。**
> 🔴 **BOLLINGER 陽性対照（`01/01/2025`–`08/09/2026`）→ `Total Matching Records: 32`。`Your support ID is:` 0 件、`errorbox` 0 件。**
> ✅ **真の 0 件のマーカーを実測で確定した**: `No results were found that match the search criteria specified.`（`MOUZON` / `01/01/2010`–`03/31/2011`・12,548 B）。
> 🔴🔴 **ただし `Total Matching Records:` の存在だけでは足りない。**フィールド名を誤って `searchCriteria.brandName` で POST したところ、**HTTP 200 で `Total Matching Records: 140344` が返った** —— これは検索条件が**無視された**全件数である。**正しいフィールドは `searchCriteria.productOrFancifulName` ＋ `searchCriteria.productNameSearchType`（`B`/`F`/`E`）。**→ `CDX-188`
> ⚠️ **`CDX-86` に従い、ラベル画像は 1 枚も取得していない。**
>
> ---

---

## Identity

| | |
|---|---|
| **OBP 印字** | **`Mouzon-Leroux`** |
| **Canonical Name（本書の推奨）** | **`Mouzon-Leroux`**（現行のまま。§Canonical Conflict `C-4` の alias 注意を読むこと） |
| ✅ **サイト表題** | **`Champagne Mouzon Leroux & Fils`** |
| 🏛 **法人名（Dénomination）** | **`SARL MOUZON-LEROUX`** |
| 🏛 **SIREN / SIRET** | **`384027124`** ／ **`38402712400013`**（siège・唯一の établissement） |
| 🏛 **法形態 / NAF** | **SARL（`5499`）／ `47.25Z` Commerce de détail de boissons**（`naf25`: `11.02G`） |
| 🏛 **設立 / 活動開始 / 状態** | **1992-01-09 ／ 2011-08-01 ／ `A`（`date_fermeture` 無し）** |
| 🏛 **Gérant** | **`MOUZON SEBASTIEN YVON DANIEL`（生 1980）** |
| 🏛 **同一住所の関連法人** | **`SARL CHAMPAGNE MOUZON PERE ET FILS`（`504484569`・同 gérant・`est_bio: true`）／`PHILIPPE MOUZON`（`333057040`・NAF `01.21Z`・`est_bio: false`）** |
| 🏛 **住所** | **16 RUE BASSE DES CARRIERES, 51380 VERZY**（INSEE commune `51614`・`49.148145, 4.162020`） |
| ✅ **造り手が刷る住所** | **`15/16 rue Basse des Carrières, 51 380 VERZY`** ／ Tél. `03 26 88 95 14` |
| ✅ **公式サイト** | **`https://www.champagne-mouzon-leroux.com/fr`**（🏢 Demeter の外部リンクから導出・Drupal 7・ライブ） |
| 🏛 **有機事業者登録** | **Ecocert France `FR-BIO-01`・`numeroBio 10270`・engagement `2011-06-20`・`ENGAGEE`・`(EU) 2018/848`** |
| 🏢 **バイオダイナミック認証** | **Demeter France 会員（`SARL MOUZON LEROUX`）** |
| 🏢 **Club Trésors de Champagne** | 🔴 **2014–2018 年 5 月 会員（#24）。2018 年 10 月以降 不在。2026 年現在も不在。** |
| 🏛 **US ラベル上のブランド名** | **`MOUZON LEROUX`** および **`MOUZON LEROUX & FILS`**、稀に **`MOUZON`**（TTB COLA） |
| 🔍 **canonical id** | **3 件**: `mouzon-leroux-ascendant-solera`（OBP 該当）／`mouzon-leroux-blanche-voie-2013`／`mouzon-leroux-l-assemblage-2015` |

⚠️🔴 **`Mouzon` はヴェルジーで最も危険な姓である。**🏛 `51380` に `MOUZON` を含む法人が **17 件**登記されている。**郵便番号でも姓でも判別できない。**

---

## Overview

🔴 **本ドシエが一次資料で確定できたのは、次の 6 系統である。**

**①** ✅🏛 **ヴェルジー・グラン・クリュ単独の 8.5 ha・65 区画のドメーヌ。**全キュヴェが `100% Verzy Grand Cru`。→ §Location
**②** 🏛🏢 **2008 年からバイオダイナミック、2011 年から有機認証（Ecocert `FR-BIO-01`・`ENGAGEE`）、Demeter France 会員。**scope は `Raisin de cuve` ＋ `Vins de raisin` ＋ `Boissons alcoolisées distillées`。→ §Farming
**③** ✅🏛 **OBP の `L'Ascendant` は `L'Atavique` を母体とする 2014 年開始の連続ブレンドで、60% Pinot Noir / 40% Chardonnay、現行はドザージュ 0 g/L（Brut Nature）。**canonical の数値は 1 つも合っていない。→ 冒頭 ③ ／ §Important Cuvées
**④** 🏛 **CDC は `grand cru` を「収穫地」に結びつけ、17 コミューンを名指しで列挙する。Verzy はその中にある。**ソレラは `vins de réserve` を含むため millésime を名乗れず、NV 表示は法令上の帰結である。→ 冒頭 ④
**⑤** 🏢 **2014–2018 年 5 月まで Club Trésors de Champagne 会員。公表された Spécial Club は `Blanc de Noirs` と `Blanc de Blancs`、公表最新 millésime は 2012。2018 年 10 月には名簿から消えている。**→ 冒頭 ⑥
**⑥** ✅📄 **2010 年代半ばに「viticulture raisonnée のレンジ」を廃し、「gamme naturelle」だけに絞った。**面積 10 ha → 7.5 ha、生産 100,000 → 60,000 本、輸出比率 10% → 75% と、機関申告値が同時期に大きく動いている。→ §History

---

## History

🔴 **本節は ✅ 造り手の記述・📄 その旧版・🏢 機関フィシュ・🏛 登記の 4 系統だけで構成する。**

| 年 | 出来事 | 出典 |
|---|---|---|
| **1776** | ✅ `Viticulteurs de père en fils depuis 1776`（造り手の自己記述） | ✅ `un-terroir-exceptionnel` |
| **1977-01-01** | 🏛 `PHILIPPE MOUZON`（SIREN `333057040`・NAF `01.21Z`）登記上の création | 🏛 |
| **1992-01-09** | 🏛 **`SARL MOUZON-LEROUX`（SIREN `384027124`）設立** | 🏛 |
| **1997** | ✅ `Alors que la viticulture raisonnée ne prend un véritable essor que depuis quelques années, nous la pratiquons depuis 1997.` | ✅ `le-travail-de-la-vigne` |
| **2008** | ✅🏢 **バイオダイナミック転換**（`Une évolution logique nous a amenés depuis 2008 vers la viticulture biodynamique`）。🏢 Club フィシュも `bio-dynamique depuis 2008` | ✅ / 🏢 |
| **2008-05-02** | 🏛 `SARL CHAMPAGNE MOUZON PERE ET FILS`（SIREN `504484569`）設立・同 gérant | 🏛 |
| **2011-06-20** | 🏛 **Ecocert `FR-BIO-01` engagement（有機認証への登録）**。✅ `L'inscription à un organisme certificateur en 2011 garantit aux consommateurs le respect du cahier des charges biologique.` | 🏛 / ✅ |
| **2011-08-01** | 🏛 `SARL MOUZON-LEROUX` の `date_debut_activite` | 🏛 |
| **2014** | ✅ **`L'Ascendant` のソレラ開始**（`Solera de la cuvée l'Atavique depuis 2014`）。📄 同年の Club フィシュにはまだ `L'Ascendant` の記載が無い | ✅ / 📄 |
| **2014 → 2016** | 🏢 **申告値が大きく動く**: 10 ha → 7.5 ha ／ 100,000 本 → 60,000 本 ／ 輸出 10% → 75% ／ `gamme traditionnelle` の消滅 | 🏢 |
| **2017/2018** | 📄 `La gamme en viticulture raisonnée va être amenée à disparaître. En 2017/2018, seule la gamme en viticulture naturelle sera disponible.` | 📄 `notre-gamme-en-viticulture-raisonnee`（`20210507034702`） |
| **2018-05-23 → 2018-10-17** | 🔴🔴 🏢 **Club Trésors de Champagne の会員名簿から消える** | 🏢 📄 |
| **2020-04-01** | 🏛 `SARL CHAMPAGNE MOUZON PERE ET FILS` の Ecocert engagement | 🏛 |
| **2022-10-20** | 🏛 TTB COLA `LES FERVINS`（Brand `MOUZON`）承認・輸入 Skurnik | 🏛 |
| **2022 → 2025** | ✅📄 **`L'Ascendant` のドザージュ表示が `Extra Brut 1 g/L` → `Brut Nature 0 g/L` に変わる** | 📄 |
| **2026-05** | 🏛 TTB COLA に `MOUZON LEROUX` の 20 件（`L'ASCENDANT` `L'ANGELIQUE` `L'INCANDESCENT` ほか）。輸入者は `ROANOKE VALLEY WINE COMPANY`（VA-I-535）・`VINEYARD ROAD`（MA-I-493）ほか | 🏛 |
| **2026-08-09 現在** | 🏛 `SARL MOUZON-LEROUX` は `A`。`date_mise_a_jour 2026-08-08T11:03:12` | 🏛 |

⚠️🔴 **「9 代目」「セバスティアンが 2008 年に父から引き継いだ」という語は、本調査が一次資料で確認していない。**
🏢 **Club フィシュが `Sébastien Mouzon` を代表として刷り、✅ `une-equipe-passionnee` が `les chefs d'orchestre : Philippe, Pascale et Sébastien` と述べ、🏛 登記が gérant を `MOUZON SEBASTIEN YVON DANIEL`、同住所の `PHILIPPE MOUZON` を別法人として持つ —— 確認できているのはここまでである。**→ §Staff Notes ⚠️ ②

---

## Location

| | |
|---|---|
| **Country** | France 🏛 |
| **Region** | Champagne — Grande Montagne de Reims 🏛✅ |
| 🏛 **Commune** | **Verzy（51380・INSEE commune code `51614`）** |
| 🏛 **座標（INSEE）** | **`49.148145, 4.162020`** |
| ✅ **面積 / 区画数** | **8.5 ha ／ 65 区画**（`Domaine familial de 8.5 hectares sur 65 parcelles différentes, à Verzy "Grand Cru", Grande Montagne de Reims`） |
| ✅ **土壌** | **`Sol argilo-calcaire, limoneux-calcaire sur silex (craie du Campanien inférieur)`** |
| ✅ **向き** | **`Exposition Nord-Est`** |
| ✅ **encépagement（現在）** | **`60% Pinot noir, 35% Chardonnay, 5% Arbanne, Pinot gris, Pinot blanc, Pinot meunier, Petit Meslier`** |
| 🏢 **encépagement（2016–2018 申告）** | `30% Chardonnay - 65% Pinot Noir - 4% Pinot Meunier, 1% Arbanne, Petit Meslier, Pinot gris, Pinot Blanc` |
| 🏢 **面積（2014 申告 / 2016–2018 申告）** | 10 ha ／ 7.5 ha |

⚠️ **面積は 3 つの値がある（10 / 7.5 / 8.5 ha）。時点が違うので矛盾ではないが、本書は現行値として ✅ 8.5 ha だけを使う。**

### 🏛 AOC `Champagne` の法的枠（本件に効く条項のみ）

| | |
|---|---|
| **初回認定** | **`décret du 29 juin 1936`** ＋ **`loi du 6 mai 1919`** |
| **`grand cru` の根拠** | 🔴 **`raisins récoltés sur le territoire` の 17 コミューン列挙（II b）。`Verzy` を含む。** |
| **cépages principaux** | 🏛 **`Arbane B, Chardonnay B, Meunier N, Petit meslier B, Pinot blanc B, Pinot gris G, Pinot noir N`**（7 品種、`≥ 95%`） |
| **適応品種** | 🏛 **`Voltis B`（`≤ 5%`・INAO との協定が要件）** |
| **植栽** | 🏛 畝間 `≤ 2.00 m`／株間 `0.70–1.50 m`／両者の和 `≤ 3.00 m` |
| **デゴルジュマン** | 🏛 tirage から **12 か月**以降 |
| **販売開始（NV）** | 🏛 tirage から **15 か月**以降 |
| **販売開始（millésimé）** | 🏛 tirage から **36 か月**以降 |
| **millésimé の上限** | 🏛 その年の生産量の **80% 以下** |
| **vins de réserve** | 🏛 明示的に想定され、**`sauf pour les vins millésimés`** と留保される |
| **`solera` / `réserve perpétuelle`** | 🔴 **CDC 本文に 0 件（規定も禁止もされていない）** |

✅ **造り手の 7 品種（`Arbanne, Petit Meslier, Meunier, Chardonnay, Pinot Blanc, Pinot Gris, Pinot Noir`・`Les Fervins`）は、🏛 CDC の `cépages principaux` 7 品種と完全に一致する。**⚠️ **法令の綴りは `Arbane`（n 一つ）、造り手は `Arbanne`（n 二つ）。**

---

## Farming

✅ **造り手の記述（`le-travail-de-la-vigne` / `un-terroir-exceptionnel`）**
- `Alors que la viticulture raisonnée ne prend un véritable essor que depuis quelques années, nous la pratiquons depuis 1997.`
- `Une évolution logique nous a amenés depuis 2008 vers la viticulture biodynamique, non pas pour exploiter un secteur à la mode, mais bien par conviction.`
- `L'inscription à un organisme certificateur en 2011 garantit aux consommateurs le respect du cahier des charges biologique.`
- `Domaine travaillé en biodynamie depuis 2008, certifié par Demeter`
- `Application de l'agroforesterie avec plus de 1500 arbres/arbustes plantés dans les parcelles de vignes ainsi que plus de 800 pieds de plantes aromatiques (thym, origan, sariette, menthe...)`
- `Introduction d'animaux pour du pâturage l'hiver : poules, moutons`
- `Le sol des jeunes vignes est travaillé en traction animale (cheval) pour éviter le compactage des sols.`
- `Interceps, griffes, bédourettes, charrues… ont toujours fait partie de notre langage`
- `les raisins sont cueillis et triés grappe par grappe`

🏢 **Demeter France の同旨の記述**: `la complantation dans les parcelles de plus de 500 arbres et arbustes puis l'introduction d'animaux (poules ou moutons) pour le pâturage l'hiver`
⚠️ **樹木の本数は ✅ が `1500`、🏢 が `500` と食い違う。**本書はどちらかを採らず、両方を記録する。→ `❓` Open Questions 4

🔴 **認証の 4 軸（`CDX-76` / `CDX-138`）**: 冒頭 ⑤ の表がすべてである。要点だけ再掲する。
- **機関** Ecocert France（`FR-BIO-01`）／**期間** engagement `2011-06-20`・`anneeReferenceControle 2026` で現行／**scope** `Raisin de cuve`（`AB` と `CS` の両方）・`Vins de raisin`（`AB`）・`Boissons alcoolisées distillées`（`AB`）／**法人** `SARL MOUZON-LEROUX`（SIRET `38402712400013`）。
- 🏢 **Demeter France 会員**（バイオダイナミック）。⚠️ **Demeter は会員一覧としての掲載であり、証明書番号・有効期限は本 run では取得していない。**
- 🔴 **HVE には無い。ただしヴェルジー村内 40 件が収載されており、この不在は有効な不在である。**⚠️ **opt-out 制度であり実践の不在を意味しない。**
- ⚠️ **Biodyvin は照会不成立（404）。何も報告しない。**

---

## Winemaking

✅ **造り手の記述（`du-jus-de-raisin-au-champagne`・全 6 行）**
- `Fermentation alcoolique avec levures indigènes`
- `Fermentation malo-lactique réalisée pour limiter les doses de sulfite, fermentation spontanée`
- `Elevage des vins sur lie entière de 7 mois jusque 24 mois en fûts`
- `Pas de filtration ni de collage`
- `Utilisation de très peu ou pas de soufre (moyenne des vins à 15 mg/l de SO2 total, moins de 5 mg/L en SO2 libre)`
- `Elevage sur lie en bouteille de 3 à 5 ans`

✅ **全キュヴェ共通**: `Vieillissement dans nos caves après dégorgement : 6 mois en moyenne`（デゴルジュマン後の熟成）。
🏢 **Demeter の要約**: `tous les process de vinification ont lieu naturellement (levures naturelles, pas de collage ni de filtration, dosages très faibles ou nuls, peu ou pas de soufre....)`

🔴 **マロラクティック発酵は「行う」。**理由も造り手が述べている（亜硫酸使用量を抑えるため）。**「MLF を止めている」と語ってはならない。**
🔴 **瓶内熟成 3–5 年は、🏛 CDC の NV 下限（tirage から 15 か月）を大きく上回る。**

🏛 **法令が課す下限（造り手の実践ではない）**: デゴルジュマンは tirage から 12 か月以降／NV の販売は 15 か月以降／`liqueur d'expédition` による増量は `V(%) = (1,266 × A) + (0,0666 × S)` を超えない。

---

## Style

🔴 **本書はテイスティングノートを一行も持たない。造り手は 8 キュヴェのどれについても香味の記述を刷っていない。**
⚠️ **canonical の `tasting` / `tasting_en`（ダークチェリー、プルーン、スモーク、アンズ、蜂蜜、ヘーゼルナッツ…）は、本調査が確認できるどの一次資料にも対応しない。**→ §Canonical Conflict `C-1`

✅ **造り手が自分のスタイルについて述べている唯一の言葉**（🏢 Club フィシュ経由）:
`« Un savoir-faire artisanal et de patience, qualités indispensables à l'élaboration d'un Grand Champagne »` ／ 様式は `Le respect de l'identité du terroir.`

✅ **キュヴェ名はすべて形容詞に由来し、造り手自身が定義を刷っている**（＝スタイルの代わりに使える唯一の一次資料）:
- `L'Atavique` — `Atavisme : Réapparition, chez le descendant, d'un ou plusieurs caractères qui avaient appartenu à l'un de ses ancêtres.`
- `L'Ascendant` — `Ascendant : Qui va en montant, en progressant...`
- `L'Incandescent` — `Incandescence : Phénomène physique universel qui rend les choses lumineuses sous l'effet de la chaleur.`
- `L'Ineffable` — `Ineffable : Qui ne peut être décrit, exprimé en raison de sa nature, de sa force, de sa beauté.`
- `L'Angélique` — `Angélique : Qui est pur, léger, aérien.`
- `L'Opiniâtre` — `Opiniâtre : Qui est durable dans son état, qui résiste, qui ne cède pas.`
- `L'Exaltant` — `Exaltant : Qui stimule, qui enthousiasme, qui passionne...`

🏢 **第三者評価は造り手自身が `les-recompenses` に転記している**（本書は原典を確認していないため 🏢 扱い）: Guide Vert RVF 2019/2020 で `L'Ascendant 16/20`・`L'Angélique 15.5`・`L'Ineffable 15.5`・`L'Atavique 15`・`La Blanche Voie 15`。Gault & Millau で `L'Atavique 17`・`L'Ascendant 17`・`L'Angélique 17`。
⚠️ **`Peter Liem` / `Tyson Stelzer` の点も同頁に載るが、本書は原典に当たっていない。第三者点数はサービスで読み上げない（§Staff Notes ⚠️ ⑧）。**

---

## Important Cuvées

### 🔍 OBP 掲載分（全 1 本）

| # | row_id | 印字 | VT | 価格 | matcher | 🏛 法令上の整合 |
|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:e4574a6f97` | **`'L'Ascendant Solera,' Grand Cru Extra Brut`** | **NV** | **$240** | `alias` 0.9 | ✅ **well-formed。**`Grand Cru` は 🏛 CDC II b) が Verzy に認め、`NV` は 🏛 vins de réserve を含むため millésime を名乗れないことの帰結。**`Extra Brut` は 2022 年以前の出荷世代の表示と一致する。** |

### ✅ 造り手の現行レンジ（8 キュヴェ・すべて `100% Verzy Grand Cru`・すべて `dégorgement 後 6 か月熟成`）

| キュヴェ | 構成 | 品種 | ドザージュ | 容量 |
|---|---|---|---|---|
| **`L'Atavique`** | `55% vendange 2022 et 45% vendange 2021/2020` | `70% Pinot Noir, 30% Chardonnay` | **`Extra-brut : 1 gr/litre`** | 75 cl / magnum 1.5 L |
| **`L'Ascendant`** | 🔴 **`Solera de la cuvée l'Atavique depuis 2014` ／ `50% "L'Atavique" 2021 et 50% "L'Atavique" 2014...2020`** | **`60% Pinot Noir, 40% Chardonnay`** | **`Brut nature: 0 gr/litre`** | 75 cl |
| **`L'Incandescent`** | `100% vendange 2021` ／ `Macération : 16 heures` | `100% Pinot Noir` | `Extra-Brut : 1 gr/litre` | 75 cl |
| **`L'Ineffable`** | `Millésime 2019` ／ `Elevage 18 mois en fûts sur lie entière` | `100% Pinot Noir` | `Extra Brut : 2,5 gr/litre` | 75 cl |
| **`L'Angélique`** | `Millésime 2019` ／ `Elevage 18 mois en fûts sur lie entière` | `100% Chardonnay` | **`Extra-brut : 2 gr/litre`** | 75 cl |
| **`Les Fervins`** | `Parcellaire` ／ `100 % vendange 2018` ／ `Assemblage à même proportion des 7 cépages champenois` | `Arbanne, Petit Meslier, Meunier, Chardonnay, Pinot Blanc, Pinot Gris, Pinot Noir` | `Extra Brut : 1 gr/litre` | 75 cl |
| **`L'Opiniâtre`** | `Millésime 2017` ／ `Sélection des meilleurs vins vinifiés sans soufre` | `100% Chardonnay` | `Brut Nature : 0 gr/litre` | 75 cl |
| **`L'Exaltant`** | 🔴 **シャンパーニュではない。**`Ratafia de macération pelliculaire` ／ `Pas de fermentation alcoolique` ／ `Pas de FML` ／ `Mutage du jus de raisin avec de l'alcool et de la fine` | `100% Pinot Noir` | `Pas d'ajout de sucre, sucre naturel des raisins` | **50 cl** |

🔴 **canonical の `Extra Brut — 2 g/L` は、この表の `L'Angélique` の数値である。`L'Ascendant` のものではない。**（`CDX-179` の型：数値が同一生産者の別キュヴェから来ている。）

### ⚠️ レンジに現れない／過去のキュヴェ

- 📄🏢 **`La Blanche Voie`** — `Parcellaire` ／ `Millésime 2013` ／ `50% pinot noir / 50% chardonnay` ／ `Brut 0 : 0 gr/litre`。**現行サイトでは 404 だが、`les-recompenses` と Demeter 商品一覧（`Blanche voie 2020`）には残る。**
- 🏢 **`Mont de Bruyère`** — Demeter 商品一覧にのみ現れる（`2020 - sur lattes`）。✅ 造り手サイトに頁が無い。→ `❓` Open Questions 2
- 🏢 **`Côteaux champenois 7 cépages 2020`** — Demeter 商品一覧のみ。AOC Coteaux champenois（非発泡）と推定されるが確認していない。
- 📄 **廃止された `gamme en viticulture raisonnée`** — `Brut Grande Réserve` / `Rosé Grande Réserve` / `Brut Prestige` / `Millésimé` / `Blanc de Blancs Millésimé` / `Cuvée Mouzon-Juillet`。📄 `En 2017/2018, seule la gamme en viticulture naturelle sera disponible.`
- 🏢 **`Spécial Club`（`Blanc de Noirs` と `Blanc de Blancs`）** — Club 在籍期のみ。公表最新 millésime は **2012**。

### 🏛 TTB COLA（US ラベル承認・本 run で実行できた）

| TTB ID | Brand | Fanciful | 承認日 | Grape Varietal(s) | 輸入者 |
|---|---|---|---|---|---|
| `17037001000208` | `MOUZON LEROUX` | `L'ASCENDANT` | 2017-02-21 | `Pinot Noir, Chardonnay` | `CLASSIC WINES, INC.`（CT-I-351） |
| `22292001000551` | `MOUZON` | `LES FERVINS` | 2022-10-20 | `N/A` | `MICHAEL SKURNIK WINES`（NY-I-1262） |
| `23131001000535` | `MOUZON LEROUX & FILS` | `L'ASCENDANT` | 2023-05-15 | `PINOT NOIR, CHARDONNAY` | `ADVENTURES IN WINE, BARSAC`（CA-I-3223） |
| **`24135001000860`** | `MOUZON LEROUX` | `L'ASCENDANT` | 2024-05-21 | 🔴 **`60% PINOT NOIR, 40% CHARDONNAY`** | `DOUGLAS POLANER SELECTIONS`（NY-I-1704） |
| **`26134001000496`** | `MOUZON LEROUX` | `L'ASCENDANT` | 2026-05-21 | 🔴 **`60% PINOT NOIR, 40%CHARDONNAY`** | `ROANOKE VALLEY WINE COMPANY`（VA-I-535） |
| **`26131001000053`** | `MOUZON LEROUX & FILS` | `L'ASCENDANT` | 2026-05-29 | 🔴 **`60% Pinot Noir, 40% Chardonnay`** | `VINEYARD ROAD INC.`（MA-I-493） |

🔴 **COLA 検索の実測件数（`productOrFancifulName`）**: `MOUZON LEROUX` は 2015-10 以降の各窓で 4 / 4 / 2 / 1 / 11 / 20 件、`L'ASCENDANT` は 2 / 2 / 1 / 3 / 4 件。**`ASCENDANT` 単独で引くと Maine のビール醸造所（`AUSTIN STREET BREWERY`）が返る —— 語だけで引いてはならない。**

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① ヴェルジー・グラン・クリュだけの造り手。畑も、このボトルの葡萄も、すべて 1 つの村。**
「**モンターニュ・ド・ランスの『ヴェルジー』という村のグラン・クリュ、そこだけで 8.5 ヘクタール・65 区画を持つ小さな造り手**です。**このキュヴェの葡萄も 100% ヴェルジーです。**
**シャンパーニュの法令は『グラン・クリュ』の表示を "その村で**収穫された**葡萄" に結びつけていて、ヴェルジーはその 17 村のひとつとして条文に名前が書かれています。**」

**② ソレラだから年号がない ―― これは造り手の好みではなく、法令上そうなる。**
「**2014 年から、『ラタヴィック』という基本キュヴェを毎年つぎ足し続けているタンクがあります。**
**今お注ぎするものは、その半分が 2021 年、残り半分が 2014 年から 2020 年までの蓄積です。**
**シャンパーニュの規定では、前年以前のワイン（vins de réserve）を含むものはヴィンテージを名乗れません。だから年号が無いんです。**」

**③ ピノ・ノワール 60%、シャルドネ 40%。ドザージュはゼロ。**
「**品種はピノ・ノワール 60%、シャルドネ 40%。**
**現行はブリュット・ナチュール、糖分の添加はゼロです。**
（**メニューには『エクストラ・ブリュット』と刷ってございますが、これは以前の出荷分の表記で、当時は 1 g/L でした。どちらも『ほとんど糖分を足さない』側です。**）」

### 追加で使える一手

- **農法**: 「**2008 年からビオディナミ、2011 年から有機認証（エコセール）を取り、デメテールの会員でもあります。****畑には 1500 本以上の樹木と 800 株のハーブを植え、冬は鶏や羊を放して草を食べさせています。若木の畑は馬で耕します。**」
- **醸造**: 「**天然酵母、マロラクティック発酵は行います —— 亜硫酸を減らすためです。無濾過・無清澄。亜硫酸は総量で平均 15 mg/L、遊離で 5 mg/L 未満。瓶内熟成は 3〜5 年、デゴルジュマン後さらに半年寝かせてから出荷します。**」
- **ドメーヌの厚み**: 「**同じ造り手に、7 品種を等量でブレンドした『レ・フェルヴァン』というキュヴェもあります。アルバンヌ、プティ・メリエ、ピノ・ブラン、ピノ・グリまで含む、シャンパーニュの 7 品種すべてです。**」
- **名前**: 「**キュヴェ名はすべて形容詞で、造り手自身が辞書のような定義を添えています。『アサンダン』は "上へ昇っていくもの"。ソレラで積み上がっていくワインに付けた名前です。**」

### ⚠️ 言ってはいけないこと（**一次資料の裏が無い／出典が沈黙している**）

1. 🔴🔴 **「グラスの中に複数の *年代（decades）* が重なっている」と言わない。**
   **ソレラは 2014 年開始。現行構成は 2014〜2021 の 8 年である。**「10 年以上前のワインが入っている」までは正しい（最古 2014）。**「何十年」「複数の年代」は誤り。**
2. 🔴🔴 **「9 代目」「父から引き継いだ」「一族の 200 年」と言わない。**
   **造り手は `Viticulteurs de père en fils depuis 1776` とだけ書いている。世代番号・承継の年・続柄を一次資料は述べていない。**🏛 登記が示すのは `Sébastien Mouzon`（生 1980）が gérant であること、同住所に `PHILIPPE MOUZON` という別法人があることまでである。
3. 🔴🔴 **「シャンパーニュ唯一のソレラ」と言わない。**
   **造り手は「唯一」と一言も書いていない。**🏛 **CDC には `solera` も `réserve perpétuelle` も出てこない —— 規定も禁止もされていない製法であり、排他性を裏づける公的資料は存在しない。**
4. 🔴🔴 **「スペシャル・クラブの生産者です」と現在形で言わない。**
   🏢 **Club Trésors de Champagne の会員名簿にこの造り手が最後に載るのは 2018 年 5 月で、2018 年 10 月には消えている。2026 年現在の 25 会員に入っていない。**
   ⚠️ **逆に「スペシャル・クラブとは無関係」とも言わない。2014–2018 年は会員であり、`Blanc de Noirs` と `Blanc de Blancs` の 2 本を Spécial Club として公表していた（公表最新は 2012 年産）。**
5. 🔴🔴 **「ラ・ブランシュ・ヴォワはスペシャル・クラブの 2013 年」と言わない。**
   📄 **造り手自身の頁は `Parcellaire`・`Millésime 2013`・`50% ピノ・ノワール / 50% シャルドネ`・`0 g/L` と書いており、スペシャル・クラブに触れていない。**🏢 **Club が公表した Spécial Club は単一品種の 2 本であって、50/50 のこれには当たらない。**
   ⚠️ **同じ「ラ・ブランシュ・ヴォワ」はヴェルジーの別の造り手（`Adrien Renoir`）のキュヴェ名でもある。混同禁止。**
6. 🔴🔴 **「ラサンブラージュ（L'Assemblage）」というキュヴェを口に出さない。**
   **造り手のサイト・アーカイブ 371 URL・デメテール商品一覧・クラブのフィシュ・TTB COLA のいずれにも存在しない。**⚠️ **7 品種のブレンドを指したいなら、正しい名前は `Les Fervins`（2018 年産・7 品種等量・1 g/L）である。**
7. 🔴 **品種比率を「75% / 25%」と言わない。**
   ✅ **造り手・**📄 **2022 年以降のすべての版・**🏛 **TTB の承認ラベル 3 件が、いずれも 60% / 40% で一致している。**
8. 🔴 **第三者の点数を読み上げない。** **造り手サイトの転記しか持っておらず、原典に当たっていない。**
9. 🔴 **マロラクティック発酵を「していない」と言わない。** ✅ **造り手は「行う」と明記している**（亜硫酸低減のため）。
10. ⚠️ **住所・面積を断定しない。** **面積は 10 / 7.5 / 8.5 ha の 3 値、住所は `15` / `16` / `5 rue Haute` の 3 通りが公的・機関資料に併存する。**
11. ⚠️ **「ヴェルジーのムゾンさん」と姓だけで言わない。** 🏛 **51380 には `MOUZON` を含む登記法人が 17 件ある。**
12. ⚠️ **「輸入元は◯◯」と断定しない。** 🏛 **COLA 上の輸入者は年ごとに変わっている**（Classic Wines → Skurnik → Barsac → Polaner → Roanoke Valley / Vineyard Road）。**このボトルの輸入者は本調査では決まらない。**

---

## Akio's Insight

---

## Canonical Conflict

🔴 **4 件を escalate する。いずれも本書では実行していない（`migration/` も canonical も一切書き換えていない）。**

### `C-1` — 🔴🔴 `mouzon-leroux-ascendant-solera` の技術数値が全滅（`CDX-179` の再現・`alias` 0.9 で発生）

① **canonical ID**: `mouzon-leroux-ascendant-solera`（OBP `obp-beverage-2026-08:e4574a6f97` の突合先）
② **なぜ衝突に見えるか**: **キュヴェの選択は正しい。**にもかかわらず `grapes` `dosage` `obp_note` の 3 つが造り手の記述と一致しない。
③ **証拠**:
   - `grapes: ["Pinot Noir ~75%","Chardonnay ~25%"]` → ✅ 造り手 `60% Pinot Noir, 40% Chardonnay`（ライブ・2022 年・2025 年の 3 版で不変）／🏛 TTB COLA `24135001000860`・`26134001000496`・`26131001000053` がいずれも `60% / 40%`。
   - `dosage: "Extra Brut — 2 g/L"` → ✅ 現行 `Brut nature: 0 gr/litre`、📄 2022 年版 `Extra Brut: 1 gr/litre`。**`2 g/L` はどの世代とも一致せず、同ドメーヌ `L'Angélique` の `Extra-brut : 2 gr/litre` と一致する。**
   - `obp_note_en` の `wines from multiple decades` → ✅ ソレラは 2014 年開始・現行構成 2014…2021。
   - `obp_note` の `シャンパーニュ唯一のソレラ方式NV` / `Champagne's only true solera NV` → 🏛 CDC に `solera` 0 件・造り手も「唯一」と述べていない。**排他性の一次資料はゼロ。**
   - `tasting` / `tasting_en` → **対応する一次資料が存在しない。**
   - ✅ **正しい記述もある**: `Unfined, unfiltered` は ✅ `Pas de filtration ni de collage` と 🏢 Demeter に裏づけがある。
④ **OBP への影響**: 🔴 **`alias` / 0.9 は「正しいレコードに繋がった」ことしか意味しない。**ソムリエがこのレコードを読み上げると、**品種比率・ドザージュ・年代幅・排他性の 4 点で客に誤った事実を述べる。**
⑤ **推奨（未実行）**: `grapes` を `["Pinot Noir 60%","Chardonnay 40%"]`、`dosage` を `Brut Nature — 0 g/L`（⚠️ メニュー印字の `Extra Brut` は旧世代表記であるため `confidence_note` で併記）、`aging` を `Solera（L'Atavique の連続ブレンド・2014 年開始）` に改め、**`obp_note` の「唯一」「複数の年代」を削除**すること。`tasting` は出典が付くまで空にすること。
⑥ **Confidence**: 🔴 **High**（✅ ライブ・📄 2 版・🏛 COLA 3 件が一致）

### `C-2` — 🔴🔴 `mouzon-leroux-l-assemblage-2015` は実在しないキュヴェである

① **canonical ID**: `mouzon-leroux-l-assemblage-2015`
② **なぜ衝突に見えるか**: `L'Assemblage` という名のキュヴェが、造り手の 5 系統の一次資料のどこにも存在しない。
③ **証拠**: ✅ ライブの 8 キュヴェ（`latavique` `lincandescent` `lascendant` `lineffable` `langelique` `les-fervins` `lopiniatre` `lexaltant`）に無し／📄 Internet Archive のユニーク URL 371 本に `assemblage` を含むものが 0 本／🏢 Demeter 商品一覧に無し／🏢 Club Trésors のレンジ記載に無し／🏛 TTB COLA の `MOUZON LEROUX` 承認（2015 年以降 40 件超）に `L'ASSEMBLAGE` の fanciful name が 0 件。
   🔴 **記述内容（希少品種 Arbanne を含む多品種ブレンド）に対応する実在キュヴェは `Les Fervins`。**✅ `Parcellaire` / `100 % vendange 2018` / `7 cépages 等量` / `Extra Brut : 1 gr/litre`。🏛 COLA `22292001000551`（2022-10-20 承認）で実在確認。
   🔴 **canonical のヴィンテージ 2015・5 品種・`3 g/L` は `Les Fervins` とも一致しない。**
④ **OBP への影響**: 🔴 **現時点の OBP 行はこのレコードに繋がっていないが、canonical に残る限り、将来のメニュー行が `Les Fervins` を持ち込んだときに誤って吸われる。**
⑤ **推奨（未実行）**: **レコードを `Les Fervins`（2018）として書き直すか、証拠が付くまで unpublish すること。**⚠️ **`Special Club` タグを外すこと（`C-3`）。**
⑥ **Confidence**: 🔴 **High**

### `C-3` — 🔴🔴 `Special Club` タグが 2 レコードに付いているが、発行主体の名簿が支えていない

① **canonical ID**: `mouzon-leroux-blanche-voie-2013`（`classification: "Grand Cru Brut Special Club"`・tag `Special Club`）／`mouzon-leroux-l-assemblage-2015`（tag `Special Club`）／**参考: `adrien-renoir-blanche-voie-special-club`（`classification: "SGC Special Club Grand Cru"`）**
② **なぜ衝突に見えるか**: 🏢 **Club Trésors de Champagne の 2026-08-09 会員名簿（25 軒）に `Mouzon-Leroux` も `Adrien Renoir` も存在しない。**
③ **証拠**:
   - 🏢 ライブ名簿 25 軒（Verzy 勢は `FRESNET-JUILLET` と `JUILLET-LALLEMENT`）。陽性対照 `A. MARGAINE` / `Henri GOUTORBE` は生存。
   - 📄 会員名簿の推移: `Mouzon-Leroux et Fils` は 2014-04-18 〜 **2018-05-23** まで #24 で在籍、**2018-10-17 には消滅**。`Adrien Renoir` は 2014 年以降のどの捕捉にも 0 ヒット。
   - 🏢 在籍期に Club が公表した Spécial Club キュヴェは **`Blanc de Noirs`** と **`Blanc de Blancs`**、公表最新 millésime は **2012**。
   - 📄 造り手自身の `La Blanche Voie` 頁は `Parcellaire` / `Millésime 2013` / `50% pinot noir 50% chardonnay` / `Brut 0 : 0 gr/litre` であり、**Spécial Club に触れず、単一品種でもない。**
   - 🔴 `obp_note` の `SGC（Syndicat Général des Vignerons）が選定` という機関名は誤り。**発行主体は 1971 年創設の association `Club Trésors de Champagne`**（事務局アドレスが `sgv-champagne.fr` であるにすぎない）。
④ **OBP への影響**: 🔴 **`Special Club` は canonical で 17 レコードに現れる強いタグである**（🔍 実測）。**発行主体の名簿と突合されないまま流通すると、ソムリエが認証を口頭で保証してしまう。**
⑤ **推奨（未実行）**: **`Special Club` を「生産者レベルの真偽値」ではなく「機関 × 期間 × キュヴェ」で持つこと**（`CDX-138` と同型）。**`mouzon-leroux-blanche-voie-2013` の `classification` から `Special Club` を外し、`Parcellaire` に改めること。**⚠️ **`adrien-renoir-blanche-voie-special-club` は本書の担当外。当該ドシエ担当者へ引き渡す。**
⑥ **Confidence**: 🔴 **High**（機関自身の名簿・ライブと 12 捕捉・陽性対照 3 経路生存）

### `C-4` — ⚠️ `Mouzon` 単独・`Mouzon-Leroux` 部分一致を alias にしてはならない

① **canonical ID**: 該当なし（将来のリスク）
② **なぜ衝突に見えるか**: 🏛 **`51380 VERZY` に `MOUZON` を含む登記法人が 17 件**（`SARL MOUZON-LEROUX` / `SARL CHAMPAGNE MOUZON PERE ET FILS` / `PHILIPPE MOUZON` / `ALBERT MOUZON` / `MOUZON MAUGET` / `VIRGINIE MOUZON` / `CATHERINE MOUZON (LECLERE)` / `MARIE CLAUDE LEROUX (MOUZON)` / `YVON MOUZON`(閉鎖) ほか）。🏛 **HVE 名簿には `MOUZON JEAN-FRANCOIS`(Bouzy) と `CHAMPAGNE JEAN-CLAUDE MOUZON`(Verzenay) という別の 2 軒がある。**🏛 **TTB COLA の brand は `MOUZON` 単独でも登録されている。**
③ **証拠**: 上記すべて実測。🔍 canonical の `leroux` 走査は `Maison Benjamin Leroux`（Bourgogne・4 件）を返す。
④ **OBP への影響**: 🔴 **`Mouzon` を alias にすると Verzenay・Bouzy の別 2 軒と衝突する。`Leroux` を alias にすると `Maison Benjamin Leroux`（ブルゴーニュ）と衝突する（`CDX-87` の型）。**
⑤ **推奨（未実行）**: **alias は `Mouzon-Leroux` `Mouzon Leroux` `Mouzon-Leroux et Fils` `Mouzon Leroux & Fils` の 4 形に限ること。`Mouzon` 単独・`Leroux` 単独を入れないこと。**
⑥ **Confidence**: **High**

---

## Sources

**✅ 造り手の署名層** — `champagne-mouzon-leroux.com`（Drupal 7・ライブ・`robots.txt` は真正で `Crawl-delay: 10` を遵守）
`/robots.txt`（2,189 B・md5 `301f7ecc36e969e649a9152bc9e24172`）／`/fr`（272,276 B）／`/en`（272,162 B）／`/fr/lascendant.html`（274,630 B・md5 `31d9b1839b54487ee8c2a3b4c41d47e5`）／`/en/lascendant.html`（274,506 B・md5 `30034f1dcec601aa62a3f2f3a3ee9335`）／`/fr/latavique.html`（md5 `f668dadfab13d90eab8b89b57535b436`）／`/fr/les-fervins.html`（md5 `89029cf45b4d61ee81872ff1ac0f707c`）／`/fr/lincandescent.html`／`/fr/lineffable.html`／`/fr/langelique.html`／`/fr/lopiniatre.html`／`/fr/lexaltant.html`／`/fr/notre-gamme-naturelle.html`／`/fr/un-terroir-exceptionnel.html`／`/fr/le-travail-de-la-vigne.html`／`/fr/du-jus-de-raisin-au-champagne.html`／`/fr/une-equipe-passionnee.html`／`/fr/les-recompenses.html`／`/fr/nos-coordonnees.html`／`/fr/mentions-legales.html`（md5 `532ac8930df2c06cd893dd79f7b0e1f2`）

**📄 Internet Archive（同一ドメインの旧版）** — CDX `matchType=domain`・1,564 行・371 ユニーク URL・2002-12-08 → 2022-07-14
`/en/lascendant.html` `20220810142754`（md5 `d32887b658a56ac159e656a029b2fd8e`）／`20250520131448`（md5 `01973057c625ece660ed4f34fb982f10`）／`/en/la-blanche-voie.html` `20210727152926`（md5 `30602fb8e87507a24fb1e0791ba93b4b`）／`/fr/notre-gamme-en-viticulture-raisonnee.html` `20210507034702`／⚠️ `/sites/default/files/plaquette2020.pdf` `20210305064420`（**1,048,576 B で切断・抽出 0 文字・引用なし**）

**🏛 公的登記・法令**
`recherche-entreprises.api.gouv.fr/search?q=MOUZON&code_postal=51380`（`total_results: 17`）／同 `q=MOUZON LEROUX`／同 `q=780385829`（→ CIVC）
`opendata.agencebio.org/api/gouv/operateurs/?siret=`（`38402712400013` / `50448456900018` / `87904786800010` / **陰性対照 `33305704000011`**）
`certificat.ecocert.com/entreprise/EB9B7548-6B57-4B65-83D7-DD7F65254E67`
`data.gouv.fr` HVE annuaire `au 01/06/2025`（CSV 3,240,226 B・`latin-1` + `csv.DictReader(';')`・**実測 25,329 行**・陽性対照 `SAS T.P.A.` 生存）
`info.agriculture.gouv.fr/boagri/document_administratif-3b36a01e-8edd-4742-ade7-fbd3251816c4/telechargement`（AOC Champagne CDC・**954,359 B**・md5 `9d1de818f35d26df8681556b62844d16`・26 頁・抽出 74,197 字・arrêté du 30 novembre 2022）
`extranet.inao.gouv.fr/fichier/CDCPNOChampagne20240911.pdf`（PNO・854,591 B・29 頁・抽出 82,501 字）
`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（**陽性対照 `BOLLINGER` → `Total Matching Records: 32`**／真 0 件マーカー `No results were found that match the search criteria specified.`）＋ COLA detail 6 件
⚠️ `legifrance.gouv.fr/jorf/id/JORFTEXT000052045089`（**HTTP 403 / 5,603 B のチャレンジ本文。読めていない**）

**🏢 機関発行者**
`demeter.fr/adherents/s-a-r-l-mouzon-leroux/`（79,996 B）／`demeter.fr/?s=mouzon`（73,847 B・`robots.txt` は `Disallow:` 空）
`clubtresorsdechampagne.com/le-club-tresors-de-champagne/les-vignerons-du-club/`（411,986 B・**25 会員**）
📄 同 `/en/member` の 12 捕捉（2014-04-18 → 2024-02-21）／📄 同 `/membres/champagne-mouzon-leroux-et-fils` の 16 捕捉（2014-04-18 → 2018-03-13）

**⚠️ 照会が成立しなかった層**
`biodyvin.com/les-vignerons/`（HTTP 404 / 196 B）→ **Biodyvin について本書は何も述べない**（`CDX-111`）。

**🚫 使用していない**: 小売・輸入業者のマーケティング文・アグリゲーター・ブログ・Wikipedia。⚠️ **検索結果には `elid.wine` `grandsbourgognes.com` `polanerselections.com` `gaultmillau.com` 等が多数現れたが、事実として一行も採用していない。**

---

## Confidence

| 節 | 主要レイヤー | 到達度 | 根拠 |
|---|---|---|---|
| **Identity** | 🏛✅ | **95%** | SIREN / SIRET / NAF / gérant / 住所 / 認証番号 / US ブランド名まで確定。⚠️ 住所表記が 3 通り |
| **Overview** | ✅🏛🏢 | **90%** | 6 系統すべてに一次資料 |
| **History** | ✅📄🏢🏛 | **80%** | 1997 / 2008 / 2011 / 2014 / 2017-18 / 2018 退会 が確定。⚠️ 創業・承継・世代は登記も造り手も述べていない |
| **Location** | ✅🏛 | **95%** | 面積・区画数・土壌・向き・encépagement を造り手が刷り、CDC の grand cru 条項で Verzy を確認 |
| **Farming** | ✅🏛🏢 | **95%** | 機関 × 期間 × scope × 法人 の 4 軸が揃った稀な例。⚠️ 樹木本数が 1500 / 500 で割れる |
| **Winemaking** | ✅ | **90%** | 酵母・MLF・樽熟成期間・SO2 実測値・瓶熟期間・デゴルジュマン後熟成まで造り手が明記 |
| **Style** | ✅🏢 | **35%** | 🔴 **テイスティングノートが一次資料に存在しない。**キュヴェ名の定義と受賞点のみ |
| **Important Cuvées** | ✅📄🏛🏢 | **95%** | 8 キュヴェ全部の構成・品種・ドザージュ・容量、廃番 3 種、COLA 6 件 |
| **Staff Notes** | — | **95%** | 芯 3 点すべてが一次資料に直結。禁止事項 12 点すべてに出典 |
| **Canonical Conflict** | 🔍✅🏛🏢 | **100%** | 4 件、いずれも複数経路で確認 |
| **合計** | | **🔴 88%** | |

reached_70: YES

**信頼度バンド: High。**
根拠: ✅ 造り手の署名層が生きており、8 キュヴェ全部の技術フィシュを一次で取得できた。🏛 は登記・有機・認証機関・法令・US ラベル承認の 5 系統が独立に立ち、🏢 は認証機関（Demeter）と発行主体（Club Trésors）の両方が使えた。📄 が時系列の変化（ドザージュ表示・会員資格・レンジ廃止）を確定させた。
⚠️ **弱点は 3 つ**: ① スタイル記述の一次資料が皆無 ② 適用される CDC の版が 2022 年版であることを証明できていない（Legifrance が 403） ③ 住所・面積・樹木本数が資料間で割れる。

---

## Open Questions

1. ❓ **`La Blanche Voie` は今も造られているか。**✅ 造り手の現行サイトでは `/fr/la-blanche-voie.html` も `/en/…` も HTTP 404、8 キュヴェのナビにも無い。しかし ✅ `les-recompenses` に残り、🏢 Demeter 商品一覧に `Blanche voie 2020 - sur lattes` がある。**廃番なのか、サイト構成から落ちただけなのか決まらない。**
2. ❓ **`Mont de Bruyère` とは何か。**🏢 Demeter 商品一覧に `Vin effervescent blanc "mont de bruyère" 2020 - sur lattes` があるが、✅ 造り手サイトにも 📄 アーカイブ 371 URL にも 🏛 COLA にも現れない。**区画名か、未発売のキュヴェか、不明。**
3. ❓ **2026 年 8 月のボトルを支配する CDC はどの版か。**🏛 Legifrance には `arrêté du 25 janvier 2024` と `arrêté du 31 juillet 2025` の homologation があるが、本 run では **HTTP 403 のチャレンジ本文**しか得られなかった。本書が引用したのは 2022-11-30 homologué 版である。⚠️ **引用した II b) は 2024-09-11 PNO でも不変だが、IX 節（熟成・販売開始）が変わっていないことは証明していない。**
4. ❓ **畑に植えられた樹木は 1,500 本か 500 本か。**✅ 造り手 `plus de 1500 arbres/arbustes` ／ 🏢 Demeter `plus de 500 arbres et arbustes`。時点差の可能性が高いが確定できない。
5. ❓ **メニューの `Extra Brut` が指すのはどの出荷世代か。**📄 2022 年以前の造り手フィシュは `Extra Brut 1 g/L`、2025 年以降は `Brut Nature 0 g/L`。**$240 のこのボトルがどちらかは、瓶のデゴルジュマン日を見るまで決まらない。**🏛 COLA のラベル画像を取れば解ける可能性があるが、`CDX-86`（画像は 1 セッション 1 枚）のため本 run では取得していない。
6. ❓ **`SARL MOUZON-LEROUX`（NAF `47.25Z` 飲料小売）と `PHILIPPE MOUZON`（NAF `01.21Z` ブドウ栽培）の役割分担。**🏛 有機認証を持つのは前者、栽培 NAF を持つのは後者で `est_bio: false`。**どちらが葡萄を栽培し、どちらが瓶詰めしているかは登記からは決まらない。**⚠️ INSEE avis の警告どおり、NAF は統計上の分類にすぎない。
7. ❓ **`SARL CHAMPAGNE MOUZON PERE ET FILS`（SIREN `504484569`・同住所・同 gérant・独立の有機登録 `numeroBio 67315`）は何を担っているか。**scope は `Raisin de cuve` のみ（ワインは無い）。**別ブランドなのか、栽培主体なのか、確認できていない。**
8. ❓ **Club Trésors de Champagne を 2018 年に離れた理由と、`Blanc de Noirs` / `Blanc de Blancs` の Spécial Club が 2012 年産以降に出されたか。**🏢 名簿は在籍と消滅の日付を与えるが、理由も最終リリースも述べていない。
