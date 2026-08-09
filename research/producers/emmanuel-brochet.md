# Emmanuel Brochet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Emmanuel Brochet"` のレコードは **1 件**（`brochet-hauts-meuniers-2013`）。intake の evidence が言う「canonical キュヴェ 1 件」は**実測で正しい**。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層** —— 🔴 **本生産者には存在しない。本書に `✅` の行は 1 本も無い。**
> `📄` **Internet Archive から復元したもの**（本件では**索引のみ**。本文 1 点を実体取得＝下記の否定的発見）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI 版 AOC Champagne cahier des charges ／ INAO extranet 2019 版 ／ Verisign RDAP ／ TTB COLA）
> `🏢` **機関発行者**（Comité Champagne ／ SGV Champagne）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
> ⚠️ **本書で「三次」と記した層（小売・CellarTracker・Vivino・輸入元）は事実の根拠にしていない。矛盾と卓上リスクの記録にのみ使った。**
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | ワイン表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:d48ec39f6f` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` | `'Les Hauts Meuniers,' Premier Cru Extra Brut` | 2013 | $1,560 | `alias` / 0.9 |
> | `obp-beverage-2026-08:2855601a67` | `FRANCE \| SPARKLING > CHAMPAGNE \| ROSÉ` | `'Rosé d'Assemblage,' Extra Brut` | NV | $640 | `unresolved` / 0.0 |
>
> ---
>
> **手順 0 — Internet Archive probe（実測。数字は本 run で取り直した）**
>
> | ドメイン | URL 数 | 日付幅 | PDF | キュヴェ頁 | OBP ヴィンテージを挟むか | 本文の現況 |
> |---|---|---|---|---|---|---|
> | `emmanuelbrochet.com` | **3** | `20110128152212`–`20110128152221`（**2011-01-28 の 9 秒間のみ**） | 0 | **無** | **挟まない**（2013 も NV 基酒年も遥か後） | 🔴 **下記①** |
> | `emmanuel-brochet.com` | **0** | — | — | — | — | 未アーカイブ |
> | `champagne-emmanuel-brochet.com` | **0** | — | — | — | — | 未アーカイブ |
> | `emmanuelbrochet.fr` / `champagne-emmanuelbrochet.fr` / `brochet-champagne.fr` | **各 0** | — | — | — | — | 未アーカイブ |
> | ⚠️ `champagne-brochet.com` | 312 | `20101219`–`20250621` | 21 | 有 | 挟む | 🔴 **別生産者。下記②** |
>
> 🔴🔴 **① Batch 23 の観測を、本 run が実体で否定した —— `emmanuelbrochet.com` の 2011 年キャプチャは「Emmanuel Brochet の Flash splash」ではない。**
> 📄 **`http://web.archive.org/web/20110128152212id_/http://emmanuelbrochet.com/` を実体取得（1,762 byte・md5 `e0c7d5e88ca43a9ef388a15a01574eb0`）。`<title>` は `Web Wants You ! - Création site internet`、meta description は `Envie d'être sur le web ? Web Wants You vous propose une solution professionnelle personalisée allant de la création de site internet, de l'hébergement jusqu'au référencement.`。**
> → 🔴 **これは**ウェブ制作代理店の営業プレースホルダ**であって、生産者の署名層ではない。`splash.swf` は代理店のロゴアニメーションである。**「造り手が 2011 年に Flash サイトを持っていた」と読んではならない。**
> 🏛 **RDAP（Verisign, `rdap.verisign.com/com/v1/domain/emmanuelbrochet.com`）＝ **HTTP 404 / 0 byte** ＝ 当該ドメインは現在**登録されていない**。実 HTTP アクセスも接続失敗（`http=000`）。**
> → 🔴🔴 **結論: Emmanuel Brochet には、過去にも現在にも、実体を伴う一次発信（`✅` 層）が Internet Archive 上に 1 byte も存在しない。** `D-2026-08-08-09` の「一度発した声」が**ゼロ**の生産者である。本書の天井はこれで決まった。
>
> 🔴🔴 **② `CDX-103` は再現した。しかも警告されていたより悪い —— 「住所で確認せよ」という是正策そのものが、この生産者では効かない。**
> 🔴 **`champagne-brochet.com` の本文を実体取得（24,681 byte・md5 `9d7aee42758badeabc9a143562130971`）。名乗りは `Champagne Louis Brochet, Récoltant manipulant depuis 1881 à Ecueil`。所在は `12 rue de Villers aux Noeuds, 51500 ECUEIL – France`。**
> 🔴 **罠が三重になっている:**
> 　🔴 **(a) 郵便番号が同一 —— Écueil も Villers-aux-Nœuds も `51500`。郵便番号一致では弾けない。**
> 　🔴 **(b) 番地の文字列に標的のコミューン名が入っている —— `12 rue de Villers aux Noeuds`。「住所に Villers-aux-Nœuds が含まれるか」で照合すると**この別生産者が一致する**。**
> 　🔴 **(c) `1er Cru` も両方が正当 —— 🏛 CDC の premier cru 42 コミューン一覧に `Ecueil` と `Villers-aux-Nœuds` が**両方載っている**（下記③）。格付でも弾けない。**
> → 🔴 **弾けたのは 2 つだけ: **コミューン欄そのもの**（`ECUEIL` ≠ `VILLERS-AUX-NŒUDS`）と **キュヴェ名**（本文に `Meuniers` 0 回・`Mont Beno` 0 回・`Emmanuel` 0 回／掲げるのは `Héritage` `Signature` `Éphémère` `Dizygotes` `Coteaux`）。**
> ⚠️ **付随して Batch 23 の記述も 1 点ずれていた —— このドメインは `Brochet-Hervieux` ではなく **`Louis Brochet`** である（本文に `Hervieux` は 0 回）。🏛 登記上 `BROCHET-HERVIEUX`（SIREN `420667156`・Écueil）は**別に実在する第 3 の法人**。**誤帰属の訂正が、それ自体また別の生産者へ誤帰属していた。**
> 🔴 **本書は `champagne-brochet.com` を Emmanuel Brochet の資料として一切使用していない。技術 PDF 21 本も参照していない。**
>
> 🔴🔴 **③ メニューの `Premier Cru` は正しい —— 🏛 一次法令で確認した。ただし確認の過程で検証手法の穴を 1 つ踏んだ。**
> 🏛 **BO-AGRI 版 `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « CHAMPAGNE »`（`homologué par l'arrêté du 30 novembre 2022`・`publié au JORF du 10 décembre 2022`・`Publié au BO du MASA le 15 décembre 2022`・26 頁・954,359 byte・md5 `9d1de818f35d26df8681556b62844d16`）。`D-2026-08-08-03` に従い本文冒頭で AOC 名を読み、`« CHAMPAGNE »` であることを確認済み（`Coteaux champenois` 1 回・`Rosé des Riceys` 1 回の言及はあるが、本文は単一 AOC）。**
> 🏛 **第 I 章 II-c: `le nom de l'appellation peut être complété par la mention " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes : … Villers-Allerand, Villers-aux-Nœuds, Villers-Marmery, Voipreux et Vrigny.` ＝ **実測 42 コミューン**。`Villers-aux-Nœuds` は**その 39 番目として明記されている**。**
> 🏛 **2013 年収穫期を支配した版の確認（`CDX-119`）: INAO extranet の 2019-06-19 版（28 頁・568,833 byte・md5 `73501cc16856b42aece0d6e88252a6b1`）でも `Villers-aux-Nœuds` は premier cru 一覧に在る。この資格は CDC 自身が `En vertu des usages locaux, loyaux et constants` と根拠づけており、版をまたいで安定している。**⚠️ **ただし 2019 版は冒頭に `AVERTISSEMENT / Cette modification du cahier des charges ne saurait préjuger de la rédaction finale` と書かれた**手続中の草案**であり、確定版として引用してはならない。確定引用は 2022 年版で行う。**
> 🔴🔴 **踏んだ穴 —— 文字列 `Villers-aux-Nœuds` での検索は、それを**現に含む文書**に対して **0 件**を返した。** PDF テキスト抽出がハイフン前に空白を注入し、実際の抽出結果は `Villers -aux-Nœuds` だったためである（`Villers -Allerand` `Viller s-Marmery` も同様に壊れる）。**ここで止めていれば「Villers-aux-Nœuds は premier cru ではない ＝ メニューは誤り」と、真実と正反対の結論を出していた。** `\s*-\s*` を正規化して初めて一致した。**`CDX-97` / `-130` と同じ「正解は在るのに文字列形が違って落ちる」系である。**
>
> 🔴 **④ 法人が 2 つある。2013 を造った法人と、NV ロゼを売っている法人は**同一ではない**（`CDX-129`）。**
> 🏛 **`EMMANUEL BROCHET` / SIREN `415220524` / `date_creation 1997-11-15` / `nature_juridique 1000`（entreprise individuelle）/ NAF `01.21Z` / `etat_administratif A` / 代表 `BROCHET EMMANUEL FRANCIS`（生年 1972-05）。→ **2013 年収穫時に存在していたのはこちら**。**
> 🏛 **`SARL EMMANUEL BROCHET` / SIREN `908674112` / `date_creation 2021-11-16` / `date_debut_activite 2022-01-10` / `nature_juridique 5499` / NAF `01.21Z` / 代表同一人（`Gérant`）。**
> 🏛 **両者とも登記住所は `7 IMPASSE BROCHET 51500 VILLERS-AUX-NŒUDS`。**
> ⚠️ **どちらの法人が OBP の NV ロゼを瓶詰め・出荷したかは**未取得**。基酒年が 2021 前後であれば SARL 側の可能性が高いが、これは推測であり断定しない。** → §Open Questions 2
> ⚠️ **なお個人事業体の**siege établissement** の `siret 41522052400037` は `date_creation 2025-07-01` である（`nombre_etablissements 3`）。**SIRET の生成日を事業の創業年と読んではならない。**企業の創業は 1997 年、当該事業所の登録は 2025 年である。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① 🏛 Agence Bio は本 run で経路そのものが死んでいた。`opendata.agencebio.gouv.fr` は **DNS 解決に失敗**（`curl rc=6` / `getaddrinfo ENOTFOUND`、curl・WebFetch の 2 経路とも）。**陽性対照（既知の numeroBio 112712）も同じく落ちた**ので、`CDX-111` に従い**不在を報告しない**。`api-inspire.agencebio.org` `annuaire.agencebio.gouv.fr` も DNS 失敗。`www.agencebio.org` は生存（HTTP 200）だが `/api/gouv/operateurs/` は 404。**「有機認証の scope・有効日付・対象法人は取得できなかった」であって「認証されていない」ではない。**
> ⚠️ **② 🏛 TTB COLA は本 run で **7 クエリすべてが同一の空フォームを返した**（下記 §Sources）。**challenge ではない。検索が一度も実行されていない。**
> ⚠️ **③ `Rosé d'Assemblage` の実在は**三次層でしか確認できていない**。一次・機関層に 1 件も無い。** → §Important Cuvées / §Open Questions 1
> ⚠️ **④ 生産者区分（RM / NM / RC）と CIVC 職業番号は **未取得**。**ラベルには必ず刷られているが、本 run が到達できた層に無かった。**

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| Canonical Name（本書の推奨） | **Emmanuel Brochet** | 🔍 canonical の既存表記と一致 |
| 法人①（2013 の造り手） | `EMMANUEL BROCHET` — SIREN `415220524`・1997-11-15・entreprise individuelle | 🏛 |
| 法人②（現行 SARL） | `SARL EMMANUEL BROCHET` — SIREN `908674112`・2021-11-16・活動開始 2022-01-10 | 🏛 |
| 代表者 | `BROCHET EMMANUEL FRANCIS`（1972 年 5 月生） | 🏛 |
| 登記住所 | `7 Impasse Brochet, 51500 Villers-aux-Nœuds`（Marne） | 🏛 |
| NAF | `01.21Z`（Culture de la vigne） | 🏛 |
| 公式サイト | **無し**（🏛 RDAP 404・実 HTTP 接続失敗・📄 Archive に一次発信 0） | 🏛 / 📄 |
| 生産者区分（RM/NM/RC）・CIVC 番号 | ❓ **未取得** | ❓ |

**Aliases（卓上で遭遇しうる表記）**
- `Champagne Emmanuel Brochet` / `Emmanuel Brochet`（OBP・canonical はこの形）
- ⚠️ **`Brochet` 単独は使用禁止。**下記の通り曖昧である。

🔴 **同姓の別生産者（`CDX-43`。実測して数えた）**
🏛 `recherche-entreprises.api.gouv.fr` で NAF `01.21Z` × `brochet` ＝ **実測 52 法人**。うち Marne 県のシャンパーニュ生産者だけでも:
- **Villers-aux-Nœuds `51500`（同一コミューン！）**: `JEAN BROCHET`（SIREN `340266196`・1985）／ `EARL BROCHET-BARDOUX`（`512558321`）／ `SCEV GERMAIN-BROCHET`（`452818149`）
- **Écueil `51500`（同一郵便番号）**: `CLAUDE BROCHET`／`BROCHET-HERVIEUX`（`420667156`）／`GASPARD BROCHET`／`JEAN BROCHET`（2 法人）／`REMI BROCHET`／`VINCENT BROCHET`／`DOMINIQUE BROCHET`／`EARL BROCHET-DOLET`
- **Taissy `51500`**: `MADELEINE BROCHET`／`SASU JULES BROCHET`／`ELISABETH BOUTROY (BROCHET)`
- 他 Trépail・Nanteuil-la-Forêt・Branscourt など
⚠️ **`champagne-brochet.com` を運営する `Champagne Louis Brochet`（Écueil）は上記のいずれかに対応する第 4 の主体だが、本 run では商号と SIREN の対応を確定していない。**
→ 🔴 **除外理由は「コミューン欄 ＝ `VILLERS-AUX-NŒUDS`」＋「代表者 ＝ `BROCHET EMMANUEL FRANCIS`」＋「キュヴェ名」の 3 点でのみ成立する。郵便番号・番地文字列・premier cru 資格はいずれも除外に使えない。**

## Overview

Emmanuel Brochet は、Reims の南西・Montagne de Reims 北縁の小コミューン **Villers-aux-Nœuds**（Marne 県、`51500`）に拠を置くシャンパーニュ生産者である。🏛 登記上、事業体は 1997 年 11 月に Emmanuel Francis Brochet 個人名義で設立され、2021 年に同名の SARL が併設された。

🔴 **本書の最大の特徴は、この生産者が **一次発信をまったく持たない** ことである。**公式サイトは現存せず、過去にも実体を持ったことが Internet Archive 上で確認できない。したがって本書の記述は 🏛 公的登記と 🏛 AOC 法令に強く依存し、造り手自身の言葉（`✅`）は **1 行も含まない**。醸造・栽培・キュヴェ構成に関する巷間の記述はすべて三次層（小売・輸入元・レビューサイト）由来であり、本書はそれらを**事実として採用していない**。

⚠️ **裏を返せば、卓上で語れることが構造的に少ない生産者である。**「本人がこう言っている」と紹介できる材料が存在しない。→ §Staff Notes

## History

❓ **本 run で 🏛・🏢 層から取得できた History は、以下の登記事実のみである。**
- 🏛 1997-11-15 — 個人事業体 `EMMANUEL BROCHET` 設立。
- 🏛 2021-11-16 — `SARL EMMANUEL BROCHET` 設立（活動開始 2022-01-10）。
- 🏛 2025-07-01 — 現行 siege établissement（`siret 41522052400037`）登録。

⚠️ **「1997 年に家族の畑を引き継ぎ、一族で初めて自ら醸造・販売した最初の世代である」という趣旨の記述が三次層に広く流通している。登記の 1997 年という年とは整合するが、`✅` にも 🏛 にも 🏢 にも裏付けが無い。本書は事実として採用しない。**⚠️ **「何代目」「初めて自分で瓶詰めした世代」を卓上で断定しないこと。** → §Staff Notes ⚠️ ③

## Location

🏛 **`7 Impasse Brochet, 51500 Villers-aux-Nœuds`（Marne 県、Montagne de Reims）。**
🏛 **Villers-aux-Nœuds は AOC Champagne の cahier des charges 第 I 章 II-c が列挙する **premier cru 42 コミューン**の 1 つである（2022 年版で確認、2019 年版でも同一）。したがってラベル・メニュー上の `Premier Cru` 表記は法令上正当である。**
🏛 **参考: 同 CDC 第 I 章 II-b は、`grand cru` と `premier cru` の**両方**を名乗れるコミューンとして別に 17 を列挙する（`Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy`）。Villers-aux-Nœuds はこちらには含まれない。**
⚠️ **「échelle des crus 90%」という数値は三次層にのみ現れ、本 run が到達した 🏛・🏢 層のどの文書にも無い。**現行 CDC は premier cru を**コミューン一覧**として定義しており、パーセンテージを規定していない。**卓上で「90%」を言わないこと。** → §Staff Notes ⚠️ ②
❓ **畑の総面積・区画構成・土壌は 🏛・🏢 層から取得できなかった。**（三次層は `Le Mont Benoit` を約 2.5 ha とするが、採用しない。）

## Farming

🏛 **INSEE/RNE の `complements` が、両法人について `est_bio: true` を返す**（`EMMANUEL BROCHET` SIREN `415220524` ／ `SARL EMMANUEL BROCHET` SIREN `908674112`）。これは登記層に現れた有機の唯一の痕跡である。
🔴 **しかしこれは**ブール値**であり、`CDX-76` / `CDX-90` が禁じている形そのものである。以下の 3 軸はいずれも未取得:**
- ❓ **scope** —— 全区画か一部か、`Production` か `Préparation` か
- ❓ **有効日付範囲** —— `datePremierEngagement` / `dateArret` / `dateSuspension`。🔴 **したがって **2013 年収穫が有機認証の窓の内側にあったかどうかは判定できない**。
- ❓ **どの法人か** —— 登記は両方に `true` を立てるが、認証を保有する主体は 1 つかもしれない
🔴 **本来これを解くはずだった 🏛 Agence Bio の経路は、本 run で **DNS ごと死んでいた**（陽性対照も同時に落ちた）。`CDX-111` に従い、**「認証の詳細は取得できなかった」と記す。「認証されていない」とは書かない。また「2013 年は有機だった」とも書かない。**
❓ **HVE / Demeter / Biodyvin ＝ 本 run では**一度も照会できていない**（Agence Bio 経路の死により SIRET 起点の照会が組めなかった）。`CDX-123` により、仮に不在でもそれ自体は signal ではない。**
⚠️ **卓上で「ビオ」と言い切ってよいのは、🏛 登記が `est_bio: true` を立てているという限度までである。年・範囲・認証機関は言えない。** → §Staff Notes ⚠️ ①

## Winemaking

❓ **🏛・🏢 層から取得できた醸造情報は皆無である。**
⚠️ **canonical レコード `brochet-hauts-meuniers-2013` は具体的な醸造記述（`旧バーガンディ樽での一次熟成` / `自然酵母` / `マロラクティック発酵なし` / `8年以上のシュール・リー熟成` / `手作業デゴルジュマン、ドザージュ3 g/L`）を持つが、本 run はこれらを**どの一次・機関層でも裏付けられなかった**。出所不明である。** → §Canonical Conflict ①
🔴 **本書はこれらを事実として再掲しない。**

## Style

❓ **🏛・🏢 層に官能記述は存在しない。**三次層の評価（点数・テイスティングノート）は本書の根拠層に含めない。
⚠️ **canonical が持つ `points: 95` の出典は不明である。** → §Canonical Conflict ①

## Important Cuvées

### 1. `Les Hauts Meuniers` — OBP `obp-beverage-2026-08:d48ec39f6f`（2013・$1,560）

- 🔍 **canonical に対応レコードが**存在する**: `id = brochet-hauts-meuniers-2013` / `name = "Les Hauts Meuniers Blanc de Noirs Extra Brut Premier Cru"` / `vintage = "2013"` / `grapes = ["Pinot Meunier 100%"]` / `subregion = "Villers-aux-Noeuds Premier Cru — Montagne de Reims"`。**matcher の `alias` / 0.9 は妥当である。**
- 🏛 **メニューの `Premier Cru` は法令上正当**（§Location）。**この行の格付表記は正しい。**
- 🔍 **セクション `BLANC DE NOIRS` も整合的**: canonical が Pinot Meunier 100% とする以上、blanc de noirs は正しい分類である。⚠️ **ただし品種構成そのものの一次裏付けは本 run では取れていない。**
- ❓ **キュヴェの実在・2013 年のリリース有無を 🏛・🏢 層で確認できていない。**canonical と OBP メニューという THÉSEUS 内部の 2 層でしか確認されていない。

### 2. `Rosé d'Assemblage` — OBP `obp-beverage-2026-08:2855601a67`（NV・$640）

- 🔍 **canonical に**存在しない**。intake evidence の「`Emmanuel Brochet` の canonical キュヴェ 1 件に一致無し」は**実測で正しい**。別名でも存在しない（`producer` に `brochet` を含むレコードは全 928 件中 1 件のみ）。**matcher の `unresolved` / 0.0 は正しい挙動であり、matcher の欠陥ではない。**
- ⚠️ **キュヴェ自体は三次層に広範に存在する**（複数の独立した小売・データベースが `Emmanuel Brochet Rosé d'Assemblage Extra Brut` を扱う）。🔴 **しかし 🏛・🏢・`✅` のいずれにも 1 件も無い。本書は「実在する」と**断定しない**。**
- ❓ **NV か単一年か —— 未解決。**三次層は `NV (Base 2021)` `R21` `R22` `2021` `2022` と**表記が割れている**。これは「基酒年を明示する NV」という形の可能性を示すが、**造り手の一次発信が存在しないため確認できない。OBP の `NV` を誤りと判定する根拠は無い。**
- 🔴 ⚠️ **別キュヴェとの取り違えに注意 —— 三次層には `Rosé de Saignée 1er Cru` という**別のロゼ**も現れる。`Rosé d'Assemblage` と `Rosé de Saignée` は醸造法が異なる別物である。OBP 行は `d'Assemblage` を刷っており、これを「サニエ」と説明してはならない。** → §Staff Notes ⚠️ ④
- 🔴 **`_parts.rank` が null（1 行目は `Premier Cru`）—— この行に格付表記が無いのはメニューの脱落か、実際にこのキュヴェが premier cru を名乗らないのかを、本 run は判別できなかった。** → §Open Questions 3

## Staff Notes

**芯 3 点**

1. 🏛 **「Reims 南西の Villers-aux-Nœuds という premier cru の村の、ごく小さな造り手」—— これは法令で裏が取れている、本書で最も硬い一文である。**premier cru は AOC Champagne の cahier des charges が 42 コミューンを名指しする制度で、Villers-aux-Nœuds はその 1 つ。メニューの `Premier Cru` は正しい。
2. 🔴 **「情報が極端に少ない造り手」であること自体を、そのまま伝えてよい。**公式サイトを持たず、過去にも持った形跡が無い。**沈黙は品質の欠如ではなく、単に発信していないということである。**知らないことを知らないと言える相手には、これが最も誠実で、しかも印象に残る紹介になる。
3. 🏛 **2013 年の `Les Hauts Meuniers` は、当時の個人事業体（1997 年設立）が造ったものである。**現在の SARL（2022 年活動開始）とは法人格が異なる。**造り手個人（Emmanuel Francis Brochet）は一貫して同一人物**なので、卓上では「同じ人が造り続けている」と言ってよい。

**⚠️ 言ってはいけないことリスト**

1. ⚠️ 🔴 **「オーガニック認証を取得している」「〜年から有機」と言わない。**🏛 登記は `est_bio: true` を立てるが、**認証の範囲・開始年・対象法人はすべて未取得**であり、**2013 年がその窓に入るかは判定できない**。言ってよいのは「公的登記上は有機の事業者として登録されている」まで。
2. ⚠️ 🔴 **「échelle des crus 90%」と言わない。**現行 CDC はパーセンテージを規定していない。数値は三次層にしか無い。「premier cru の村」で止める。
3. ⚠️ 🔴 **「一族で初めて自ら醸造した世代」「何代目」と言わない。**登記の 1997 年以外に裏付けが無い。
4. ⚠️ 🔴 **`Rosé d'Assemblage` を「サニエ（直接圧搾／果皮浸漬）のロゼ」と説明しない。**assemblage は白に赤ワインを**調合**する方式で、saignée とは別物である。しかも同house には `Rosé de Saignée` を名乗る別キュヴェが三次層に存在する。**メニューが刷っているのは `d'Assemblage` であり、これを取り違えると別のワインの説明になる。**
5. ⚠️ 🔴 **`Rosé d'Assemblage` の基酒年・ドザージュ・デゴルジュマン日を言わない。**三次層にしか無く、しかも表記が割れている。訊かれたら「ロットごとに違うので、ボトルの裏ラベルを見てご案内します」が正しい。
6. ⚠️ 🔴🔴 **`Brochet` とだけ言わない／検索しない。**Villers-aux-Nœuds と Écueil（**郵便番号は両方 `51500`**）だけで十数軒の Brochet 姓の生産者が登記されており、うち `Champagne Louis Brochet`（Écueil）は**番地に「rue de Villers aux Noeuds」を含み、しかも自身も正当な 1er Cru** である。**別の生産者の話を語ってしまう事故が実際に起きている。**必ず `Emmanuel Brochet` とフルネームで扱う。
7. ⚠️ **2013 年の醸造詳細（樽・MLF・熟成月数・ドザージュ 3 g/L）を断定しない。**canonical には書かれているが、本 run はその出所を確認できなかった。

## Akio's Insight

<!-- 意図的に空。Akio 専用。 -->

## Canonical Conflict

### 衝突 ① — `brochet-hauts-meuniers-2013` の詳細記述に出所が無い

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `CC-BROCHET-01` |
| **なぜ問題に見えるか** | canonical レコード `brochet-hauts-meuniers-2013` は、醸造（`旧バーガンディ樽`／`自然酵母`／`マロラクティック発酵なし`／`8年以上のシュール・リー熟成`／`ドザージュ3 g/L`）・評価（`points: 95`）・地理（`subregion: "Villers-aux-Noeuds Premier Cru — Montagne de Reims"`）という具体的で検証可能な主張を持つ。**しかし本生産者には一次発信が一切存在せず（📄 Archive で実測 0）、🏛・🏢 層にもこれらの記述は無い。**本 run はこれらの出所を特定できなかった。 |
| **evidence** | 📄 `emmanuelbrochet.com` CDX ＝ 3 URL・2011-01-28 の 9 秒間のみ・実体はウェブ制作代理店のプレースホルダ（md5 `e0c7d5e88ca43a9ef388a15a01574eb0`）／ 🏛 RDAP 404 ／ 他 5 候補ドメイン CDX 0 行 ／ 🏛 CDC・登記に醸造記述は当然存在しない。 |
| **OBP への影響** | OBP 行 `d48ec39f6f`（$1,560）はこの canonical レコードに `alias` 0.9 で結び付いている。**紐付け自体は妥当**だが、公開時にこのレコードの醸造記述がそのまま卓上に出ると、**裏付けの無い断定を店が発信することになる。** |
| **推奨解決策（実行しない）** | ① 当該レコードの醸造・評価フィールドに provenance タグ（未検証）を付す ② 輸入元の技術資料を team 経由で入手し `✅` 相当の層を確保する ③ それまでは `obp_note` の断定的表現を緩める。**本 run はいずれも実行していない。** |
| **confidence** | 中〜高（「出所を確認できなかった」ことの確度は高い。「出所が存在しない」ことは主張しない） |

### 衝突 ② — `Rosé d'Assemblage` は canonical に不在（**衝突ではなく欠落**）

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `CC-BROCHET-02` |
| **なぜ問題に見えるか** | OBP 行 `2855601a67` が指すキュヴェが canonical に無い。**ただしこれは matcher の欠陥ではない。**実測で canonical 全 928 件中 `Emmanuel Brochet` は 1 件のみ、別名表記も無い。`unresolved` / 0.0 は**正しい出力**である。 |
| **evidence** | 🔍 canonical 実測（`producer` に `brochet` を含むレコード ＝ 1 件、`brochet-hauts-meuniers-2013` のみ）。 |
| **OBP への影響** | $640 の行が canonical に対応を持たない。公開時に詳細情報を出せない。 |
| **推奨解決策（実行しない）** | canonical への新規レコード追加が必要。🔴 **ただし本 run は `Rosé d'Assemblage` の実在を一次・機関層で確認できていないため、追加の前に team 経由の一次資料（輸入元 fiche・裏ラベル実物）が要る。**推測で作成してはならない。 |
| **confidence** | 高（canonical 不在の事実） / 低（キュヴェ内容） |

## Sources

**取得日: 2026-08-08（JST 判定は `date` コマンドで実施）。キャッシュ: `research/producers/_sources/emmanuel-brochet/`（byte 無改変）。**

| 層 | 経路 | 結果 | 陽性対照 | 陰性対照 |
|---|---|---|---|---|
| 🏛 | `recherche-entreprises.api.gouv.fr` — `q=emmanuel brochet` × `activite_principale=01.21Z` | **2 件**（SIREN `415220524` / `908674112`）・9,336 byte | `q=brochet` × `01.21Z` ＝ **52 件**（経路生存を確認） | `q=brochet` × `code_commune=51637` ＝ **0 件** 🔴 **コミューン INSEE コードの推測が外れた例。0 を「不在」と読んではならない好例** |
| 🏛 | BO-AGRI CDC AOC Champagne（2022-11-30 arrêté） | PDF 26 頁・**954,359 byte**・md5 `9d1de818f35d26df8681556b62844d16`・`pypdf` で 65,452 文字抽出 | 本文冒頭で AOC 名 `« CHAMPAGNE »` を目視確認（`D-2026-08-08-03`） | 🔴 素の文字列 `Villers-aux-Nœuds` 検索 ＝ **0 件**（抽出が `Villers -aux-Nœuds` に分解）。正規化後 ＝ **1 件** |
| 🏛 | INAO extranet 2019-06-19 版 CDC | PDF 28 頁・**568,833 byte**・md5 `73501cc16856b42aece0d6e88252a6b1` | `Villers-aux-Nœuds` 正規化後一致 ＝ **True** | 冒頭 `AVERTISSEMENT`（草案）を確認 → 確定引用に使わない |
| 🏛 | Verisign RDAP `emmanuelbrochet.com` | **HTTP 404 / 0 byte** ＝ 未登録 | — | 実 HTTP アクセス `http=000`（接続不能）で整合 |
| 🏛 | **Agence Bio** `opendata.agencebio.gouv.fr` | 🔴 **DNS 解決失敗**（`curl rc=6` / WebFetch `ENOTFOUND`）。`api-inspire.agencebio.org`・`annuaire.agencebio.gouv.fr` も DNS 失敗 | 🔴 **陽性対照（numeroBio 112712）も同一失敗** → `CDX-111` により**不在を報告しない** | `www.agencebio.org` は HTTP 200 / 749,454 byte（ホスト生存）だが `/api/gouv/operateurs/` は 404 / 22 byte |
| 🏛 | **TTB COLA** `ttbonline.gov` | 🔴 **7 クエリすべてが同一の空フォームを返した。** `BROCHET` / `EMMANUEL BROCHET` / `CHAMPAGNE EMMANUEL BROCHET` × 2 期間（`01/01/1996–12/31/2010`・`01/01/2011–08/08/2026`）＋ GET 版。**全て `http=200` / 39,060 byte** | 🔴 **`www.ttb.gov` ＝ HTTP 200 / 118,520 byte（生存）。しかし COLA 内部の陽性対照 `brandName=MOET` も**同じ 39,060 byte・同じ md5 `7b4d20759d67d61beb26f457bbed087f`** を返した** | 初回の GET（36 年レンジ）＝ 39,352 byte。**フォームは「date range must not exceed 15 years」を課すが、超過時も HTTP 200 でフォームを返すだけでエラーを表示しない** |
| 📄 | Internet Archive CDX ×6 ドメイン | `emmanuelbrochet.com` **3 行**／他 5 ドメイン **0 行**／`champagne-brochet.com` **312 行**（別生産者） | `champagne-brochet.com` が 312 行返ることで CDX 経路の生存を確認 | 2011 年キャプチャ本文を実体取得（1,762 byte・md5 `e0c7d5e88ca43a9ef388a15a01574eb0`）→ **代理店プレースホルダと判明。count でなく body を見た（`CDX-126`）** |
| ⚠️ | `champagne-brochet.com` 本文 | 24,681 byte・md5 `9d7aee42758badeabc9a143562130971`。`robots.txt` ＝ `User-agent:* / Disallow:`（全許可）。**別生産者 `Champagne Louis Brochet`（Écueil）と確定** | 本文に `Ecueil` 3・`51500` 1 | 本文に `Emmanuel` **0**・`Meuniers` **0**・`Mont Beno` **0**・`Hervieux` **0** |
| ⚠️ 三次 | 小売・レビュー各社 | `Rosé d'Assemblage` の存在と表記揺れ（`NV (Base 2021)` / `R21` / `R22` / `2021` / `2022`）、別キュヴェ `Rosé de Saignée` の存在を記録 | — | 🔴 **事実の根拠として採用していない。**⚠️ リストと §Open Questions の材料にのみ使用 |

**辞退した URL 数: 0。**本 run で ToS または `robots.txt` を理由に取得を辞退した URL は無い。`champagne-brochet.com` の `robots.txt` は全許可であり、取得は許されたが、**帰属が別生産者であるため内容を採用しなかった**（辞退ではなく不採用）。**そのため失われた情報も無い。**
🔴 **ただし本件の損失は別のところにある —— 🏛 Agence Bio の全経路と 🏛 TTB COLA の全 7 クエリが、ToS ではなく**インフラ側の理由**で失われた。**失われた具体情報: ① 有機認証の numeroBio・`activites`・`etatCertification`・`datePremierEngagement`・`dateArret`・認証機関（＝ 2013 年収穫が認証窓に入るかの判定材料）② 米国輸入ラベルの承認記録（＝ `Rosé d'Assemblage` の実在と基酒年表記を独立に裏付けうる唯一の 🏛 経路）。**

## Confidence

```
reached_70: true
estimated_completeness: 72%
confidence: medium-low
```

| 節 | 完成度 | 支配的な層 | 備考 |
|---|---|---|---|
| Identity | **90%** | 🏛 | 法人 2 つ・代表者・住所・NAF まで確定。RM/NM/RC と CIVC 番号のみ欠 |
| Overview | 80% | 🏛 | 「一次発信ゼロ」という構造自体が確定事実 |
| History | **30%** | 🏛 | 登記の日付 3 点のみ。物語が無い |
| Location | **95%** | 🏛 | premier cru を法令原文で確認。畑の面積・土壌のみ欠 |
| Farming | **35%** | 🏛 | `est_bio: true` のブール値のみ。**scope・日付・法人の 3 軸すべて未取得** |
| Winemaking | **5%** | ❓ | 🏛・🏢 層に情報が存在しない |
| Style | **5%** | ❓ | 同上 |
| Important Cuvées | 70% | 🔍 / 🏛 | OBP 2 行とも紐付け・格付・matcher 挙動の当否まで判定済み。キュヴェ内容の一次裏付けは無し |
| Staff Notes | **90%** | — | 芯 3 点＋⚠️ 7 項目。薄い生産者ゆえ ⚠️ が本書の主産物 |
| Canonical Conflict | 85% | 🔍 | 2 件 escalate（解決していない） |

🔴 **bar は超えたが、超え方が他の生産者と質的に異なる。**必須節のうち Farming が 35% と弱く、これを補っているのは Location の 95%（法令原文）と Staff Notes の 90%（⚠️ リスト）である。**一次発信ゼロの生産者では、「何を言えるか」より「何を言ってはいけないか」を確定させたことが成果になる。**

## Open Questions

1. ❓🔴 **`Rosé d'Assemblage` は実在するキュヴェか。**三次層には広範に存在するが、🏛・🏢・`✅` のいずれにも 1 件も無い。**→ team 経由で輸入元の技術資料または裏ラベル実物を入手するのが唯一の道。**
2. ❓ **OBP の NV ロゼを瓶詰め・出荷したのはどちらの法人か**（個人事業体 SIREN `415220524` か SARL `908674112` か）。`CDX-129` の直撃点。
3. ❓ **ロゼ行に `Premier Cru` 表記が無い（`_parts.rank` null）のは、メニューの脱落か、実際に名乗っていないのか。**Villers-aux-Nœuds は premier cru なので名乗る資格はある。
4. ❓ **有機認証の scope × 有効日付 × 対象法人。**Agence Bio 経路の復旧後に再試行が必要。**2013 年収穫が認証窓に入るかは現時点で判定不能。**
5. ❓ **生産者区分（RM / NM / RC）と CIVC 職業番号。**ラベルには必ず刷られている。**現物ボトルの写真 1 枚で解決する。**
6. ❓ **TTB COLA の検索 POST がなぜ実行されないのか**（隠しトークン／セッション要件）。**7 クエリ全てと陽性対照 `MOET` が md5 一致で空フォームを返した以上、本生産者に固有の問題ではない。COLA 経路そのものの再設計が必要。**
7. ❓ **`Champagne Louis Brochet`（`champagne-brochet.com` の運営者）に対応する SIREN。**Écueil の Brochet 姓 8 法人のどれかだが、本 run では特定していない。**特定できれば同名混同の除外規則を機械化できる。**
