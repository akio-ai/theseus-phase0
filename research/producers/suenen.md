# Suenen

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Suenen` を `producer` に持つレコードは実測 1 件**（`id: suenen-oiry`）。intake evidence の「'Suenen' の canonical キュヴェ 1 件」は**実測と一致する**。
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake が刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE/RNE・INAO cahier des charges・Agence Bio opendata・RDAP・TTB COLA） ／ `🏢` **機関発行者**（Comité Champagne） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**
>
> | row_id | 表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|
> | `obp-beverage-2026-08:cc894755d5` | `Suenen` / `'Oiry,' Grand Cru Extra Brut` | NV | $320 | `alias` 0.9 |
> | `obp-beverage-2026-08:ca8dafbb1b` | `Suenen` / `'C+C,' Grand Cru Extra Brut` | 2015 | $735 | `unresolved` 0.0 |
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`D-2026-08-08-13`）**
>
> | 項目 | 実測 |
> |---|---|
> | ドメイン | `champagne-suenen.fr`（🔴 **推測で作っていない**。🏛 RDAP の registrant が `Champagne Suenen` / `53 rue de la Garenne, Cramant 51530` を名乗り、🏛 INSEE の siège 住所と**文字列一致**する。`CDX-125` 対応） |
> | 📄 CDX ユニーク URL 数（`collapse=urlkey`） | **70**（HTTP 200: 53 ／ 404: 17） |
> | 📄 トップ頁のみの捕捉数（`collapse` 無し） | **132** |
> | 日付幅 | **2013-07-07 → 2026-02-13** |
> | PDF 数 | **0** |
> | キュヴェ頁の有無 | 🔴 **有。ただし独立 URL ではなく単一ページ内**（`images/vignettes/cuvees/oiry.jpg`・`c-plus-c.jpg`・`les-robarts.jpg`・`mdba.jpg`・`millesime-2007.jpg` が 2014／2020 に captured） |
> | 🔴 **OBP のヴィンテージ（2015）を挟むか** | 🔴 **挟む。2015-08-01・2015-11-25 の捕捉があり、かつ 2021-03-24 の捕捉が「Vin de base 2015」のキュヴェ・フィシュを本文で持つ。** |
> | 現況（**count でなく body を読んだ**・`CDX-126`） | 🔴 **現行サイトは中身を抜かれた殻である。** 2026-08-08 実測でトップ頁 **7,929 B / md5 `55d683d7356ec56e86744f8fc08589c4`**、本文はエイジゲートとナビだけ。Philosophie / Cuvées / Terroir / Portrait / Histoire の各セクションは **HTML コメントで封じられている**。|
>
> 🔴🔴 **殻になった時点を実測で挟み込んだ（同一 URL `?lang=fr` の `id_` 生取得）:**
>
> | 捕捉 | bytes | md5 | 本文テキスト長 | 判定 |
> |---|---|---|---|---|
> | 📄 2020-05-18 | 31,952 | `e53bd691…` | 17,895 | 中身あり |
> | 📄 **2021-03-24** | 32,293 | `5594346c…` | **18,037** | 🔴 **中身あり・最も充実（本書の主根拠）** |
> | 📄 2022-01-24 | 32,293 | `5594346c…` | 18,037 | 中身あり |
> | 📄 2023-01-01 | **7,929** | `55d683d7…` | **546** | 🔴 **殻** |
> | 📄 2024-08-01 | 7,929 | `55d683d7…` | 546 | 殻 |
> | ✅ **2026-08-08 ライブ** | **7,929** | **`55d683d7…`** | **546** | 🔴 **殻（3 年半変化なし）** |
>
> 🔴 **すなわち `✅` 層は事実上存在せず、この生産者の内容はすべて `📄` 層にしか無い。**`champagne-suenen.fr` に `robots.txt` は無く（HTTP 404・172 B）、mentions légales も**自動取得を禁じていない**（禁じているのは商業利用と改変）。**よって Archive 本文の取得は本ドシエでは適法に行われた。辞退した URL は 0 本。**
>
> ---
>
> 🔴 **① メニューの `Grand Cru` は 2 行とも正しい。🏛 法令本文で確認した。**
> 🏛 **AOC Champagne cahier des charges `II - Dénominations géographiques…` b) 項を本文で読んだ**（`D-2026-08-08-03`。`file` 判定に頼らず、PDF 本文冒頭で `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « CHAMPAGNE »` を確認済み）:
> 🏛 `« le nom de l'appellation peut être complété par les mentions "grand cru" et "premier cru" pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy. »`
> 🔴 **`Oiry`・`Cramant`・`Chouilly` の 3 村すべてが 17 grand cru に列挙されている。**（`\s*-\s*` 正規化後に照合。ハイフン空白注入の罠を回避済み。）
> 🔴 **2015 収穫を支配した版（décret n° 2010-1441 で homologué された `PNOCDCAOC-Champagne-20190619.pdf`）と最新版の両方で grand cru リストは同一。**`CDX-119`（版の取り違え）は本件では実害なし。
> 🔴 **したがって「Oiry は grand cru ではないのでは」という事前仮説は棄却される。メニューが正しい。**
>
> 🔴 **② `C+C` = `Cramant + Chouilly`。造り手の一次発信で確認した（推測ではない）。**
> 📄 **2021-03-24 の Cuvées 節、`C+C` のフィシュに `Communes : Cramant et Chouilly` と書かれている。**同じフィシュの `Oiry` は `Communes : Oiry`。**両方とも造り手自身の記述であり、頭文字の推測を一切していない。**
>
> 🔴🔴 **③ 最大の発見 —— `C+C` は単一ヴィンテージではない。メニューの `2015` は「ベース年」である。**
> 📄 **`C+C` フィシュ: `Vin de base 2015 associé à des vins de réserve de 2013 et 2014.`**
> 📄 **同じ頁の `Oiry` フィシュも `Vin de base 2015 associé à des vins de réserve de 2013 et 2014.`**
> 🔴 **すなわち当時の `Oiry` と `C+C` は、同一のベース年 2015 ＋ 同一のリザーブ（2013・2014）から出来た兄弟である。違いは村と数量とドザージュだけ。**
> 🔴 **AOC 上、リザーブワインを混ぜた champagne は `millésime` を名乗れない（同 cahier des charges II a）。したがって `C+C` は法的に NV であり、メニューの `2015` はラベルに刷られたベース年の転記と読むのが整合的である。**⚠️ **これは「メニューが間違い」ではない。Suenen はベース年をラベルに刷る造り手であり、小売も慣習的に `2015` と表記する。しかし**客に「2015 年のヴィンテージ・シャンパーニュ」と説明したら誤り**になる。** → §Staff Notes
> ⚠️ **限界: サイトが殻になった 2022 年以降のリリースは `📄` 層に無い。2022 年より後に別構成の `C+C` が出ていないことは証明できていない。** → §Open Questions 1
>
> 🔴 **④ 有機認証は 2015 収穫に届かない。canonical の「有機農法 / Organic farming」は根拠を欠く。**
> 📄 **造り手自身が 2021-03-24 時点で明言している: `Notez que nous ne sommes actuellement pas certifié, sous quelque label que ce soit. La réflexion de formaliser par un label notre travail, ou non, est en cours...`**
> 🏛 **Agence Bio（SIRET `48996079900018` / numéroBio `139268`）の `datePremierEngagement` は `2016-08-30`、認証機関 Ecocert France（`FR-BIO-01`）、`etatCertification: ENGAGEE`。**
> 🔴🔴 **2016-08-30 は 2015 年収穫の 1 年後である。どちらの層から見ても、2015 ベースの `C+C` と `Oiry` に有機認証は適用され得ない。**（`CDX-76`/`CDX-90` の 3 軸 ＝ scope: `Raisin de cuve` ＋ `Vins de raisin` ／ 有効日付: 2016-08-30 以降 ／ 法人: `SUENEN-PERSON`。**日付軸で落ちる**。）
> 🏛 `activites` は **`Production` と `Préparation` の両方**（`CDX-118` 対応。買いブドウの瓶詰めだけの型ではない）。
> ⚠️ **未解決の食い違い: 2016 年に engagement しているのに 2021 年の本人が「いかなるラベルも未認証」と書く。**2026 年参照の `etatProductions` は同一作目に `C3`・`CS`・`AB` が同居しており、**区画ごとに転換段階が違う**ことを示す。engagement と certification は別物だが、2016→2021 で 5 年経っても未認証という状態は素直には説明できない。**解決しない。** → §Open Questions 2
>
> 🔴 **⑤ 2015 年収穫時に存在していた法人 ＝ 現在の法人（`CDX-129` はクリア）。**
> 🏛 **`SUENEN-PERSON` / SIREN `489960799` / SIRET(siège) `48996079900018` / 設立 `2006-04-01` / 活動開始 `2008-01-01` / `date_fermeture` **なし** / `etat_administratif: A` / NAF `01.21Z`（Culture de la vigne） / nature juridique `6597`（SCEV） / enseigne `SCEV SUENEN-PERSON` / 住所 `53 RUE DE LA GARENNE 51530 CRAMANT`。**
> 🏛 **役員: `SUENEN AURÉLIEN JONATHAN`（生 1985-06、`Gérant et associé indéfiniment responsable`） ／ `SUENEN JULIEN MARCEL BERNARD`（生 1977-05、`Associé indéfiniment responsable`）。**
> 🔴 **2015 年の収穫を行った法人は、2026 年現在の法人と同一である。**

## Identity

- **Canonical Name（本書の推奨）**: `Suenen`（🔍 canonical 既存表記と一致）
- 🏛 **法人名**: `SUENEN-PERSON`（SCEV）／ enseigne `SCEV SUENEN-PERSON`
- ✅📄 **商標・自称**: `Champagne Suenen` / `Champagne SUENEN`（mentions légales・RDAP registrant・contact ブロックすべてこの形）
- **Aliases**: `Champagne Suenen`, `Suenen-Person`, `SCEV Suenen-Person`, `Aurélien Suenen`
- 📄 **歴史的ブランド**: `Champagne Suenen-Stourbe`（1924 年、Marcel Suenen ＋ Simone Stourbe。造り手の Histoire 節）
- ⚠️ **`Suenen-Person` の `Person` は地名でも共同経営者の姓でもなく、当主の母 `Chantal Person de La Villa` の姓**（📄 Histoire 節 ＋ 🏛 登記の `CHANTAL SUENEN (PERSON)` SIREN `490149440` が一致）。
- ❓ **生産者区分（RM / NM / RC）と CIVC 職業番号は未取得。** ラベル裏の刷り込みでしか取れず、📄 層にラベル拡大画像が無く、🏛 TTB COLA は challenge で落ちた（§Sources）。🔴 **「RM である」と書かない。**

## Overview

Cramant（コート・デ・ブラン、grand cru）に本拠を置く 3 ha 規模の家族栽培者。1898 年に遡る畑を持ち、Marcel Suenen が 1924 年に自家ブランドを始めた。現当主 **Aurélien Suenen（1985 年生）** は元バスケットボール選手志望で、父 Daniel の死（2009 年初頭）により **2008 年産の熟成途上で**急遽引き継いだ。所有は Chardonnay が Cramant・Chouilly・Oiry の 3 つの grand cru 村、Meunier が Vallée de la Vesle の Montigny-sur-Vesle。2009 年以降、コート・デ・ブランでの除草剤を停止し、2014 年以降は全キュヴェを野生酵母のみで発酵させている。⚠️ **2021 年時点で認証ラベルは一切保持していないと本人が明言している。**

## History

（すべて 📄 2021-03-24 の `Histoire` / `Portrait` 節。造り手自身の一人称記述）

- 📄 **1898 年**、Cramant の畑に萌芽。⚠️ 造り手は `Les prémices … se dessinent à travers les vignobles dès 1898` と書くのみで、この年に何が起きたかは書いていない。
- 📄 姓の由来は `Svenen`（Damery に移住したベルギー系一族）とされる。⚠️ 造り手自身が `On raconte que…`（言い伝えでは）と留保を付けている。**確定した事実として扱わない。**
- 📄 **Nicolas Suenen**（Damery 生）— **Joseph**（1871 年生）。この頃はワインを造らず、**Cramant の畑のブドウを大メゾンに売っていた**。
- 📄 **Marcel**（1899 年生）が 1924 年に **Simone Stourbe** と結婚し、`Champagne Suenen-Stourbe` として Brut Blanc de Blancs 1 種を発売。**Simone が手作業でラベル貼りと打栓をした。**
- 📄 **Bernard**（Marcel の息子）がドメーヌと Cramant の食料品店を継承。🏛 登記に `BERNARD SUENEN` SIREN `780378584`（NAF `01.1G`、**現在も `etat_administratif: A`**、住所は同じ 53 rue de la Garenne）が残る。
- 📄 **Daniel**（Aurélien の父）が 25 歳前に全面継承。畑を買い増し、レンジを広げ、**メゾン初の millésimé を出し、販売を 4,000 本 → 20,000 本に伸ばした。** 🏛 `DANIEL SUENEN` SIREN `349249045`（1989 年設立、現在 `C` ＝ 閉鎖）。
- 📄 **2009 年初頭に Daniel 死去。** Aurélien が 2008 年産の élevage 途中で引き継ぎ、`mise en bouteille 2009` を「象徴的」と書く。**25 年以上勤めた従業員 Christophe** が父の畑仕事を伝えた。
- 📄 **2009 年ヴァンダンジュから Aurélien の署名が始まる**（`Depuis 2009, je signe petit à petit nos vins de ma propre philosophie`）。**畑の 90% を作り直し、コート・デ・ブランの除草剤を停止。**

## Location

- 🏛 **本社・醸造**: 53 rue de la Garenne, 51530 **CRAMANT**（Marne）。INSEE commune `51196`。座標 `48.98889, 3.98779`。
- 🏛 **Agence Bio 登録の活動地**: `107 Rue des Grappes d'Or, 51530 CRAMANT`（同一コミューン、別番地）。⚠️ **登記 siège と Agence Bio 住所が一致しない。**どちらも Cramant なので実害は無いが、**「53 rue de la Garenne が唯一の拠点」と書かない。**
- 📄 **畑（2021-03-24 時点）: 合計 3 ha。**
  - 📄 **Chardonnay** — `Cramant`, `Chouilly`, `Oiry`（🏛 3 村とも grand cru）。
    - 📄 `Oiry`: **sols limono-argileux、sous-sol craie du Campanien inférieur**
    - 📄 `Cramant` / `Chouilly`: **sols limono-argileux fins、sous-sol craie du Campanien supérieur**
  - 📄 **Meunier** — `Montigny-sur-Vesle`（Vallée de la Vesle）。**sablo-limoneux → limono-sableux、sous-sol は sables du Thanétien。**
    🔴 🏛 **Montigny-sur-Vesle は cahier des charges の grand cru 17 村にも premier cru 42 村にも列挙されていない**（実測: 本文中 `Montigny` のヒット 0）。**ここ由来のワインに `Grand Cru` は付けられない。**
- ⚠️ **`3 ha` は 2021-03-24 の記述。2026 年時点の面積は不明。**
- ✅ **`Le domaine ne reçoit pas pour visite et dégustation.`**（訪問・試飲を受け付けない。ライブ・アーカイブ両方に現存。🔴 **これが 🏢 Comité Champagne の観光ディレクトリに Suenen が載らない理由を説明する** → §Sources）

## Farming

（📄 2021-03-24 `Philosophie > À la vigne`。造り手の一人称）

- 📄 **土壌分析を LAMS（Laboratoire d'Analyses Microbiologiques des Sols、Claude・Lydia・Emmanuel Bourguignon）に委託。**`Un support incontournable pour nous aujourd'hui.` 毎年、選んだ区画を精査。
- 📄 **`bannissement des produits de synthèses`**（合成資材の排除）、**土壌の耕起と通気**、**植物間の共生**、**動植物相の均衡**。
- 📄 **2009 年以降、コート・デ・ブランで除草剤を停止**（`Les herbicides sont depuis stoppés sur la Côte des Blancs`）。⚠️ **Montigny-sur-Vesle については何も書いていない。**
- 📄 造り手は自らを「途上」と書く: `Face à un modèle historique de monoculture intensive, le challenge de compréhension et de transformation est long et minutieux.` / `Pas à pas nous observons, subissons, apprenons, agissons, améliorons...`
- 🔴📄 **認証（造り手の言葉、2021-03-24）: `Notez que nous ne sommes actuellement pas certifié, sous quelque label que ce soit.`**
- 🔴 🏛 **Agence Bio: numéroBio `139268` / Ecocert France `FR-BIO-01` / `etatCertification: ENGAGEE` / `datePremierEngagement: 2016-08-30` / `dateMaj: 2025-02-04`。`activites: Production, Préparation`。2026 年参照の作目状態は `Raisin de cuve` が `C3` + `CS` + `AB` の同居、`Vins de raisin` が `AB`。**
- 🔴 **結論（3 軸判定）: 2015 年収穫には有機認証が届かない。2026 年時点では一部が AB、一部が転換中。**「Suenen はオーガニック」という単一のブール値は**必ず誤る**。
- ❓ **Demeter / Biodyvin / HVE は未確認**（造り手が「いかなるラベルも未認証」と書いているため、opt-in 名簿の不在に signal は無い ＝ `CDX-123`）。

## Winemaking

（📄 2021-03-24 `Philosophie > En cuverie et au chai` / `En Cave`）

- 📄 **`Sitôt récoltés à maturité optimale, les raisins sont doucement et finement pressurés`**（最適成熟で収穫、即時・緩やかな圧搾）。
- 🔴📄 **`Depuis 2014, l'intégralité de nos fermentations alcooliques se font spontanément. Pas de levurages extérieurs.`** ＝ **2014 年以降、アルコール発酵は全量が自発発酵。培養酵母を一切使わない。**
  🔴 **2015 ベースの `C+C` / `Oiry` はこの方針の適用下にある。**
- 📄 **`Les fermentations malolactiques se font naturellement en fonction de l'année, si celle-ci le décide ou non.`** ＝ **MLF は阻止も強制もせず、年次に委ねる。**
- 📄 **`Pas de collage, pas de filtration, pas de passages au froid forcés.`** ＝ **清澄なし・濾過なし・強制冷却安定なし。**
- 📄 **`Simplement une utilisation de sulfite maitrisée, ce qui me semble encore primordiale`** ＝ **SO2 は使う。本人が「今なお不可欠と思う」と明言。**🔴 **「無亜硫酸」と説明してはいけない。**
- 📄 **熟成容器は複数**: 2014 年版の記述で `foudres et fûts de chêne`（祖父の代の回帰）、`cuve ovoïde béton`、`fûts d'acacia`、歴史的な `cuves en acier émaillé`。2021 年版は `dans différents contenants selon les vins` と抽象化。
- 📄 **リザーブワインは複数年、`sur lies fines ou complètes selon le millésime`。**
- 📄 **`C'est en été que nos vins de champagne sont mis en bouteille pour la deuxième fermentation`** ＝ **ティラージュは夏**（キュヴェ・フィシュの `Mise en bouteille le 18 et 19 juillet 2016` と整合）。
- 📄 **`De par nos méthodes douces, il y a possibilité de précipitation tartrique dans ce vin, cela n'altère en rien sa qualité.`** — 🔴 **酒石結晶が出うることを造り手が全キュヴェのフィシュに明記している。サービス時の実務情報。**
- ❓ **ドザージュのリキュール、デゴルジュマン日、熟成月数は 📄 層に無い。**🔴 **canonical の `aging: 36+ months sur lie` は本書のどの層でも裏づけられていない。**

## Style

- 📄 **ドザージュは実測で低い**: `Oiry` **2 g/L**、`C+C` **4 g/L**、`Les Robarts` 2012 **1 g/L**、`Blanc de blancs` 3 g/L、`Millésime 2007` 3 g/L。**全部 Extra-Brut。**
- 📄 造り手の目的語は一貫して terroir の透明性: `L'Objectif est d'amener dans le verre, un terroir à travers un vin.`
- 📄 **本人の terroir 定義: `C'est la combinaison d'un sol, d'un climat et de l'homme.`**（2014 年版では `d'un sol et d'un climat` のみで、`de l'homme` が後年に加わっている ＝ 思想の変化が 📄 層で追える）
- ⚠️ **第三者の評価（点数・レビュー）は本書に一切採らない**（三次ソース禁止）。🔍 canonical の `points: 94` は出所不明であり、本書は**追認も否認もしない**。

## Important Cuvées

🔴 **OBP 行との紐付け（📄 2021-03-24 のキュヴェ・フィシュ、造り手の数値そのまま）**

| キュヴェ | 表示 | 数量 | 瓶詰め | ドザージュ | 構成 | 村 | OBP 行 |
|---|---|---|---|---|---|---|---|
| 🔴 **Oiry** | `Blanc de blancs Grand Cru — Extra-Brut` | **12,460 本 / 398 magnum / 40 jéroboam** | **2016-07-18〜19** | **2 g/L** | **ベース 2015 ＋ リザーブ 2013・2014** | **Oiry** | 🔴 `cc894755d5`（NV / $320） |
| 🔴 **C+C** | `Blanc de blancs Grand Cru — Extra-Brut` | **7,078 本 / 198 magnum** | **2016-07-18〜19** | **4 g/L** | **ベース 2015 ＋ リザーブ 2013・2014** | 🔴 **Cramant et Chouilly** | 🔴 `ca8dafbb1b`（2015 / $735） |

- 📄 **Oiry の追加データ**: 樹齢平均 **43 年**、向き **北 67% / 南 33%**、台木 **41B**、sous-sol **craie du Campanien inférieur**。
- 📄 **C+C の追加データ**: 樹齢平均 **38 年**、向き **主に北西・西・南東**、台木 **41B**、sous-sol **craie du Campanien supérieur**。
- 🔴 **両者は同じ日に瓶詰めされた同じベース年の兄弟である。差は村・樹齢・向き・ドザージュ（2 vs 4 g/L）・数量。**$320 と $735 の価格差は**造り手側のヒエラルキーではなく市場側の希少性**（C+C は Oiry の 57%、magnum のみで jéroboam 無し）で説明される可能性が高い。⚠️ **これは推論であり、造り手は価格序列を一切表明していない。**

**その他のキュヴェ（📄 層に記録が残るもの）**

- 📄 **Les Robarts** — `Millésime 2012 — Blanc de blancs Grand Cru — Extra-Brut`、**1,638 本**、2013-07-23 瓶詰め、**1 g/L**、`Vin issu uniquement de la vendange de l'année 2012`、村 **Cramant**、樹齢 36 年、北 30%/南 70%。🔴 **これは本当の単一年ワインである。`C+C` との違いが明瞭。**
- 📄 **Millésime 2007** — Blanc de blancs Grand Cru Extra-Brut、2,950 本、2008-02-26 瓶詰め、3 g/L、2007 年単独。造り手自身が 2007 年を `de qualité correcte, sans exceller` と評し、ミルデュー年だったと書く。
- 📄 **Blanc de blancs Grand Cru Extra-Brut**（アッサンブラージュ版）— ベース 2012 ＋ リザーブ 2011、12,563 本、2013-07-23〜24、3 g/L、村は **Oiry・Chouilly・Cramant**。📄 **`Dernière mise en bouteille pour cette cuvée d'assemblage. Fin de commercialisation prévue : Fin 2016.`** ＝ **廃止済み。**
- 📄 **Réserve Brut** — Pinot Noir 55% / Meunier 45%、**Montigny-sur-Vesle 産**、ベース 2012 ＋ リザーブ 2011-2008、15,027 本、6 g/L。📄 **`Cette mise en bouteille représente la dernière de cette cuvée. Fin de commercialisation prévue: fin 2017.`** ＝ **廃止済み。**
- 📄 **Rosé Brut** — Chardonnay 93% / Pinot Noir 7%、ベース 2011、2,997 本、4 g/L。📄 **最終瓶詰め 2013 年 7 月 ＝ 廃止済み。**
- 📄 **MBDA**（頁の見出しは `MBDA`、サムネイル画像のファイル名は `mdba.jpg` ⚠️ **綴りが割れている**）— Extra-Brut、2,485 本、2012-03-23、3 g/L、**Chardonnay 47% / Pinot Noir 53%**、ベース 2010。📄 **`Mise en bouteille une seule et unique fois.`**（**一度きり**）。30% バリック / 70% ステンレス、バリックは 15 か月シュール・リー。📄 **`Il représente le premier vin au plus proche de ma philosophie vigneronne.`**
- 🔴 **レンジの変化が 📄 層で読める: 2014 年版は `Réserve / Blanc de blancs / Rosé / Millésime` の 4 本。2021 年版は `Oiry / C+C / Les Robarts / Réserve / Blanc de blancs / Rosé / Millésime 2007 / MBDA` の 8 本で、うち 4 本が廃止告知付き。** ＝ **Aurélien はアッサンブラージュ主体のレンジを、村・区画単位のレンジへ組み替えた。**`Oiry` と `C+C` はその組み替えの産物である。

## Staff Notes

**芯 3 点**

1. 🔴 **`C+C` は「Cramant + Chouilly」の 2 つの grand cru 村。造り手が自分のフィシュに `Communes : Cramant et Chouilly` と書いている。** 対する `Oiry` は Oiry 単一村。**同じ日に瓶詰めされた兄弟で、違いは村・樹齢・向き・ドザージュ（Oiry 2 g/L / C+C 4 g/L）。**
2. 🔴 **Oiry・Cramant・Chouilly はいずれも法令上の grand cru（17 村）。メニューの `Grand Cru` 表記は 2 行とも正しい。** 迷わず言い切ってよい。
3. 🔴 **2014 年以降、全キュヴェが野生酵母のみ・無清澄・無濾過・無冷却安定。ただし SO2 は使う。** 造り手は「今なお不可欠」と明言している。**酒石結晶が出ることがあると造り手自身がフィシュに明記しているので、出ても品質問題ではないと説明できる。**

⚠️ **言ってはいけないことリスト**

- ⚠️🔴 **「2015 年ヴィンテージのシャンパーニュ」と言ってはいけない。** `C+C` は造り手のフィシュで **`Vin de base 2015 associé à des vins de réserve de 2013 et 2014`**。**ベース年であってミレジムではない。**正しい言い方は「ベース 2015 に 2013・2014 のリザーブを合わせた」。
- ⚠️🔴 **「オーガニック（有機）」と言ってはいけない。** 造り手は 2021 年に **`nous ne sommes actuellement pas certifié, sous quelque label que ce soit`** と書いている。🏛 Agence Bio の最初の engagement は **2016-08-30** で、**2015 年収穫には届かない。**言えるのは「2009 年からコート・デ・ブランで除草剤不使用、合成資材を排除する方向」まで。
- ⚠️ **「ナチュラルワイン」「無亜硫酸」と言ってはいけない。** 造り手は SO2 の使用を明言している（`utilisation de sulfite maitrisée`）。
- ⚠️ **「Oiry の造り手」と言ってはいけない。** 本拠は **Cramant**（🏛 登記・RDAP・本人記述すべて一致）。Oiry は畑のある 3 村のひとつ。
- ⚠️ **「RM（レコルタン・マニピュラン）」と断定してはいけない。** 生産者区分は**未取得**であり、確認していない。畑 3 ha の自家栽培者であることは言える。
- ⚠️ **「見学・試飲ができる」と言ってはいけない。** 造り手が全頁で **`Le domaine ne reçoit pas pour visite et dégustation`** と告知している。
- ⚠️ **点数（94 点など）を Suenen の公式評価として引かない。** 出所を確認していない。
- ⚠️ **「36 か月以上シュール・リー」と断定しない。** 造り手はティラージュ日は書くがデゴルジュマン日を書いておらず、熟成月数はどの層にも無い。

## Akio's Insight

## Canonical Conflict

**衝突 1 — `C+C` が canonical に存在しない**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-SUENEN-01` |
| なぜ衝突に見えるか | OBP `ca8dafbb1b` が `'C+C,' Grand Cru Extra Brut` / 2015 / $735 を載せるが、canonical の `Suenen` レコードは `suenen-oiry` の 1 件のみ。matcher は `unresolved` / 0.0。 |
| evidence | 🔍 canonical 実測 928 要素中 `producer == 'Suenen'` は 1 件。📄 造り手の 2021-03-24 フィシュに `C+C` が独立キュヴェとして実在（7,078 本 / 198 magnum / 4 g/L / Cramant et Chouilly）。**別表記で canonical に在るのではなく、単純に無い。** |
| OBP への影響 | $735 の 1 行が恒久的に未解決。**メニュー上で最も高価な Suenen が DB に存在しない。** |
| 推奨解決策（**実行しない**） | `producer: Suenen` に新規キュヴェ `C+C Blanc de Blancs Grand Cru Extra Brut` を追加し、`vintage` は `NV`（ベース年 2015 の注記付き）とする。🔴 **`vintage: 2015` として登録すると「ミレジム」という誤った事実を DB に焼き込むことになる。** |
| confidence | **high**（造り手の一次発信でキュヴェの実在・構成を確認済み） |

**衝突 2 — canonical `suenen-oiry` の農法記述が一次発信と矛盾する**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-SUENEN-02` |
| なぜ衝突に見えるか | canonical が `winemaking: 有機農法…` / `winemaking_en: Organic farming.` / `description: …ナチュラルワインのアプローチで自然農法を実践する` と書く。 |
| evidence | 📄 造り手（2021-03-24）: `nous ne sommes actuellement pas certifié, sous quelque label que ce soit`。🏛 Agence Bio `datePremierEngagement: 2016-08-30`（NV/ベース 2015 の収穫より後）。📄 造り手は SO2 使用を明言。 |
| OBP への影響 | `cc894755d5`（$320）の `obp_note` が客に提示される場合、**認証されていない農法を認証済みのように読ませる**。 |
| 推奨解決策（**実行しない**） | `winemaking` から `有機農法 / Organic farming` を外し、`除草剤不使用（コート・デ・ブラン、2009 年以降）／合成資材排除の方向／2014 年以降 野生酵母のみ／無清澄・無濾過／SO2 使用` に置換。`ナチュラルワイン` の語を削除。 |
| confidence | **high** |

**衝突 3 — canonical が生産者の所在を Oiry としている**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-SUENEN-03` |
| なぜ衝突に見えるか | canonical `subregion: Oiry Grand Cru — Côte des Blancs`、`description`: 「スュエネンはオワリー・グラン・クリュの小規模グロワール」。 |
| evidence | 🏛 INSEE/RNE siège `51530 CRAMANT`（commune `51196`）。🏛 RDAP registrant `Champagne Suenen, 53 rue de la Garenne, Cramant`。🏛 Agence Bio 活動地 `CRAMANT`。📄 造り手 `j'ai grandi à Cramant` / `Notre vignoble s'étend sur trois hectares … Cramant, Chouilly et Oiry`。 |
| OBP への影響 | 軽微（`Oiry` キュヴェの `subregion` としては正しい）。ただし**生産者プロフィールとしては誤り**であり、`C+C`（Cramant + Chouilly）を同じ生産者に紐づけた瞬間に破綻する。 |
| 推奨解決策（**実行しない**） | 生産者レベルの所在を `Cramant — Côte des Blancs` とし、`subregion` はキュヴェ単位に留める。 |
| confidence | **high** |

**衝突 4 — 未検証のまま canonical に載っている数値**

| 項目 | 内容 |
|---|---|
| 衝突 ID | `CONF-SUENEN-04` |
| なぜ衝突に見えるか | canonical `aging: 36+ months sur lie` / `points: 94` / `dosage: Extra Brut — 2 g/L`。 |
| evidence | 🔴 **`dosage 2 g/L` は 📄 造り手フィシュと一致する（Oiry の実測値）**。⚠️ **`36+ months` と `points 94` は本書のどの層にも根拠が無い。**造り手はティラージュ日（2016-07-18〜19）は書くがデゴルジュマン日を書いていない。 |
| OBP への影響 | 誤りとは断定できないが、**出所不明の数値が確定情報として提示される**。 |
| 推奨解決策（**実行しない**） | `aging` と `points` に出所タグを付けるか、確認できるまで削除。**canonical を書き換えない。** |
| confidence | **medium**（矛盾ではなく「未裏づけ」） |

**matcher 判定の評価（衝突ではないが記録）**

- 🔍 `cc894755d5` の `cuvee_state: alias`（`Oiry` ⊆ `Oiry Blanc de Blancs Grand Cru Extra Brut`）は **妥当**。📄 造り手のフィシュ見出しが文字どおり `Oiry` ＋ `Blanc de blancs Grand Cru — Extra-Brut` であり、canonical 名は造り手表記の連結にすぎない。`CDX-87`（曖昧一致に `exact` を刻む欠陥）の型には**該当しない**。
- 🔍 `cc894755d5` の `vintage_state: exact`（NV）も **結果として正しい**（リザーブ混合のため法的に millésime を名乗れない）。
- 🔍 `ca8dafbb1b` の `vintage_state: unresolved` は **結果的に正しいが理由が違う**。matcher は「canonical に 2015 が無い」ことを理由にしているが、**真の理由は「そもそも 2015 はミレジムではない」**。⚠️ **将来 `C+C` を `vintage: 2015` で登録すれば、この行は `exact` に変わり、同時に誤った事実が固定される。**

## Sources

**取得日: すべて 2026-08-08（JST 判定は `date` コマンドで実時刻取得）。キャッシュ: `research/producers/_sources/suenen/`**

| 層 | 経路 | 実測 | 対照 |
|---|---|---|---|
| 🏛 | **INSEE/RNE** `recherche-entreprises.api.gouv.fr/search?q=SUENEN` | HTTP 200、`total_results: 13`。`rne_suenen.json`（51,666 B） | **陽性**: 同 API が `SUENEN-PERSON` を返す（siren 照合で再取得・`rne_suenen_person.json`）。**陰性**: 該当なしのクエリは `total_results: 0` を返す仕様 |
| 🏛 | **Agence Bio opendata** `opendata.agencebio.org/api/gouv/operateurs/?numeroBio=139268` | HTTP 200、2,014 B、1 件。`agencebio_139268.json` | **陽性**: `?siret=48996079900018` が同一レコードを返す（2 経路一致） |
| 🏛 | **INAO CDC（AOC Champagne）** `extranet.inao.gouv.fr/fichier/PNOCDCChampagne.pdf` | HTTP 200、244,863 B、PDF 28p、md5 `c80ddf3e02590ef00d85b6b4eae58047`。**本文冒頭で AOC 名 `« CHAMPAGNE »` を確認**（`D-2026-08-08-03`） | **陽性**: 同一 grand cru リストを 2 版目で再現 |
| 🏛 | **INAO CDC（2019-06-19 版・décret 2010-1441 系）** `PNOCDCAOC-Champagne-20190619.pdf` | HTTP 200、568,833 B、PDF 28p、md5 `73501cc16856b42aece0d6e88252a6b1`。**grand cru 17 村リストは 1 版目と完全一致** | 上と相互対照 |
| 🏛 | **RDAP AFNIC** `rdap.nic.fr/domain/champagne-suenen.fr` | HTTP 200、7,819 B。registration `2012-11-05`、registrant `Champagne Suenen / 53 rue de la Garenne / Cramant 51530`、registrar OVH | 🔴 **陰性対照: `rdap.nic.fr/domain/suenen-nonexistent-xyz123.fr` → HTTP 404**（存在しないドメインは 404 を返すことを実測。200 の意味が確定した） |
| 🏛 | **TTB COLA** `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（`CDX-46` に従いバッチごと 1 回再試行） | 🔴 **3 クエリすべて challenge。`SUENEN` 46,460 B / support ID `5964387807089155243`、`AURELIEN SUENEN` 45,004 B / `5964387807083676888`、`CHAMPAGNE SUENEN` 49,324 B / `5964387807089155291`。body に `Please enable JavaScript` ＋ CAPTCHA。**🔴 **「未取得」であって「未登録」ではない。**label 画像は**取得していない**（取得対象が 0 件のため。`CDX-86` の 1 session 1 枚ルールは消費していない） | 🔴 **陽性対照: `https://www.ttb.gov/` → HTTP 200 / 118,518 B / md5 `2c000b37c427b39cbd9ba14f85060ae9`（ネットワーク・DNS は健全）** |
| ✅ | **ライブサイト** `champagne-suenen.fr/`（robots.txt: **HTTP 404**、172 B ＝ 制限なし） | HTTP 200、**7,929 B**、md5 `55d683d7356ec56e86744f8fc08589c4`。🔴 **本文は 546 字の殻。**`?lang=fr` ＋ 年齢 cookie 付きでも**同一 md5** | **陰性対照**: `/robots.txt`・`/sitemap.xml` が 404（存在しないパスは 404 を返す ＝ 200 に意味がある） |
| ✅ | **mentions légales** `champagne-suenen.fr/mentions-legales.php` | HTTP 200、9,406 B。`Champagne SUENEN / 53 rue de la Garenne / 51530 CRAMANT`。制作 Agence Cidéo（AY）、ホスティング OVH。⚠️ **SIRET の記載は無い** | — |
| 📄 | **Internet Archive CDX** `web.archive.org/cdx/search/cdx?url=champagne-suenen.fr&matchType=domain&collapse=urlkey&limit=1000` | HTTP 200、13,074 B、**70 URL**。全 captures 版（`collapse` 無し）は 18,060 B / **132 件** | **陰性**: `beta.champagne-suenen.fr` は 404 で captured（404 も archive される ＝ `CDX-106` を再確認） |
| 📄 | **Archive 本文（主根拠）** `web.archive.org/web/20210324140356id_/http://champagne-suenen.fr/?lang=fr` | HTTP 200、**32,293 B**、md5 `5594346c96dfd6c44ac18be247b39bea`、本文 18,037 字 | **対照**: 2020-05-18 版（31,952 B、md5 `e53bd691…`、17,895 字）と 2022-01-24 版（同一 md5）で内容の連続性を確認 |
| 📄 | **Archive 本文（旧版・変化の測定用）** `…/20140915035327id_/…?lang=fr` | HTTP 200、21,151 B、md5 `fab6fc17c03e3f2d7db58f941a7de3a1` | 2014 → 2021 の記述差分（terroir 定義に `de l'homme` が追加、レンジ 4 本 → 8 本）を実測 |
| 🏢 | **Comité Champagne 生産者ディレクトリ** `champagne.fr/…/directory-champagne-producers` | ⚠️ **Suenen のフィシュに到達できなかった。**Cramant の他生産者（Bonnaire・Lancelot-Pienne・Petitjean-Pienne・Franck Rivière・Paul Lebrun）は列挙されるが Suenen は現れない | 🔴 **不在に signal は無い（`CDX-123`）。しかも本件は理由が判明している —— ✅ 造り手自身が `Le domaine ne reçoit pas pour visite et dégustation` と告知しており、これは œnotourisme の opt-in 名簿である。**「載っていない」は「存在しない」ではない |

**辞退した URL: 0 本。** `champagne-suenen.fr` に `robots.txt` は存在せず（404）、mentions légales は商業利用・改変・画像の再配布を禁じるのみで**自動取得を禁じていない**。`champagne.fr` の `robots.txt` は `/search/`・`/node`・`/user` 等を Disallow しており、**ディレクトリ検索 API を叩かず検索エンジン経由に留めた**（そのため 🏢 フィシュへ到達できず、**真正性ゲート ② を通せなかった**）。

**🔴 サイト真正性ゲート（`D-2026-08-05-09`・最低 2 つ必要）**
- ✅ **通過①（変形）**: mentions légales の**名称と住所**が 🏛 INSEE/RNE の siège（`53 RUE DE LA GARENNE 51530 CRAMANT`）と**文字列一致**。⚠️ **SIRET 自体は mentions légales に無いため、14 桁一致という厳密形は取れていない。**
- ❌ **未通過②**: 🏢 Comité Champagne のフィシュに到達できず（上記）。
- ✅ **通過③**: 🏛 RDAP AFNIC の **registrant 組織名が `Champagne Suenen`、住所が登記 siège と一致**、登録 `2012-11-05`（📄 最初の capture 2013-07-07 と整合）。registrar は OVH、mentions légales の記載ホスティングと一致。
- 🔴 **`CDX-93` の偽サイト痕跡は無し**: `lovable-uploads/` 無し、GA ID 無し、mentions légales 存在、登録は 14 年前で「最近すぎる」に該当しない。制作会社（Agence Cidéo, AY 51160）が実在の地元代理店として明記されている。

**🔴 同姓の別生産者（`CDX-43`・🏛 登記で 13 件を全数確認）**

| 除外／採用 | 法人 | SIREN | 理由 |
|---|---|---|---|
| 🔴 **採用** | `SUENEN-PERSON` | 489960799 | **本件。Cramant・NAF 01.21Z・Aurélien Suenen が gérant・活動中** |
| 関連（同一家族） | `BERNARD SUENEN` | 780378584 | 同住所・NAF 01.1G・**現在も活動中**。📄 Histoire の祖父 Bernard。⚠️ **別法人として存続している点は未解明** |
| 関連（終了） | `DANIEL SUENEN` | 349249045 | 同住所・1989 設立・**閉鎖**。📄 の父 Daniel（2009 年死去）と整合 |
| 関連（終了） | `CHANTAL SUENEN (PERSON)` | 490149440 | 同住所・**閉鎖**。母 Chantal Person |
| 関連（終了） | `INDIVISION SUENEN DANIEL` | 510934946 | 同住所・2009-02-17 設立・**閉鎖**（相続の共有名義） |
| 関連（不動産） | `DES MOYENS` | 538513771 | 同住所・SCI・Aurélien が gérant。**ワイン生産法人ではない** |
| **除外** | `JULIEN SUENEN` | 790494314 | Puy-de-Dôme（63）・NAF **01.13Z**（野菜）。⚠️ 人物としては SUENEN-PERSON の associé と同一（1977-05 生）だが、**この法人はシャンパーニュと無関係** |
| **除外** | `PATRICK SUENEN` / `COLETTE SUENEN` / `SCI MEDICOPAT` / `COPAT` | 341534014 ほか | Pyrénées-Orientales（66）・医療／不動産。**地理・業種とも無関係** |
| **除外** | `ANDRE SUENEN` | 336571146 | Épernay・NAF 62.42・**閉鎖**。📄 Histoire の大叔父 André と符合する可能性はあるが**業種が違う** |

## Confidence

- `reached_70`: **true**
- `estimated_completeness`: **86%**
- `confidence`: **high**

| 節 | 完成度 | 根拠の厚み |
|---|---|---|
| Identity | 90% | 🏛 登記＋RDAP＋📄 自称の 3 系統一致。❓ RM/NM 区分のみ欠落 |
| Overview | 92% | 📄 一次発信 |
| History | 90% | 📄 造り手の一人称年代記＋🏛 登記が 4 世代を裏づけ |
| Location | 88% | 🏛 座標・commune コードまで確定。⚠️ 面積は 2021 年時点 |
| **Farming** | **88%** | 📄 造り手の明言＋🏛 Agence Bio の日付で**時系列が確定**。❓ 2022 年以降が空白 |
| Winemaking | 82% | 📄 方針は詳細。❓ デゴルジュマン・熟成月数が無い |
| Style | 60% | 📄 ドザージュ実測値のみ。第三者評価は不採用 |
| **Important Cuvées（OBP 紐付け）** | **95%** | 🔴 **両 OBP 行が造り手のフィシュに直接対応。数量・瓶詰め日・村・台木まで実測** |
| Staff Notes | 92% | 芯 3 点＋⚠️ 8 項目、すべて一次根拠付き |
| Canonical Conflict | 95% | 4 件を 6 項目で escalate。**解決していない** |

## Open Questions

1. 🔴 **2022 年以降の `C+C` / `Oiry` の構成は不明。** サイトは 2022-01-24 と 2023-01-01 の間で殻になり、以後 3 年半変化がない。**現在レストランに入っている瓶が、📄 が記録するベース 2015 のロットと同一である保証は無い。**⚠️ **OBP が `2015` と刷っている以上、同一ロットである蓋然性は高いが、証明していない。** → 実務上は**バックラベルのベース年と瓶詰め年を現物で確認するのが唯一の決着手段**。
2. 🔴 **🏛 Agence Bio の `datePremierEngagement: 2016-08-30` と 📄 造り手の 2021 年「いかなるラベルも未認証」の食い違いが未解明。** 転換期間（3 年）を考えれば 2019 年には AB になっているはずで、5 年経って未認証という状態は素直に説明できない。2026 年参照の `C3` / `CS` / `AB` 同居は**区画ごとに転換段階が違う**ことを示すが、engagement の中断・再開の記録は opendata に無い。**解決しない。**
3. ❓ **生産者区分（RM / NM / RC）と CIVC 職業番号が未取得。** 📄 層にラベル拡大画像が無く、🏛 TTB COLA は challenge で落ちた。**次バッチで COLA を再試行する価値がある**（session-scoped のため日を変えれば開く可能性がある）。
4. ❓ **`BERNARD SUENEN`(SIREN 780378584) が同住所・農業 NAF で今も活動中である理由。** 祖父名義の別法人が畑を保持している可能性があるが、区画登記に到達していない。**3 ha という面積がどの法人に帰属するかが未確定。**
5. ❓ **`MBDA` か `MDBA` か。** 造り手の頁見出しは `MBDA`、サムネイル画像のファイル名は `mdba.jpg`。**造り手自身の表記が割れている。**OBP には登場しないため実害は無いが、canonical 昇格時に決める必要がある。
6. ❓ **Montigny-sur-Vesle の畑を現在も保持しているか。** Réserve（同地産）は 2017 年末で販売終了と告知されているが、区画を手放したとは書かれていない。
