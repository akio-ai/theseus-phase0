# Kongsgaard Wine

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Kongsgaard Wine"` を持つレコードは実測 2 件**（`kongsgaard-the-judge` / `kongsgaard-napa-chard`）。**全文字列走査（NFKC・小文字化）でも `kongsgaard` は `producer` 2 件・`id` 2 件のみで、`classification` / `subregion` / `name` には 0 件。他生産者への混入なし。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔍 **US レコードは実測 79 件 / 55 生産者、`region` は全件 `California` の 1 値のみ**（本セッションで自ら計数。先行バッチの既測値と一致）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`www.kongsgaardwine.com` 本体） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（TTB COLA Public Registry・eCFR 27 CFR part 4 / part 9・California Business and Professions Code） ／ `🏢` **機関発行者**（Napa Valley Vintners） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:39e0ddaf4c` | `UNITED STATES \| WHITE > NAPA` | `Napa Valley Chardonnay` | 2023 | $450 | `unresolved` 0.0（`producer:exact` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔴 **本行は GAP ではない。canonical に完全一致のレコードが在る。**印字 `Napa Valley Chardonnay` は `kongsgaard-napa-chard` の **`name` とバイト同一**（両者 md5 `d6cb990a…`）であり、**`name == "Napa Valley Chardonnay"` は 928 件中 1 件しか無い**。すなわち第 4 locus `name` は本行を**一意に**解決する。§Canonical Conflict にマッチャ側の欠陥として記録した。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `http://web.archive.org/cdx/search/cdx?url=kongsgaardwine.com&matchType=domain&fl=timestamp,original,statuscode,digest&collapse=digest&limit=50000`
>
> | 項目 | 実測 |
> |---|---|
> | 行数（`collapse=digest`） | **1,758**（`limit=50000` に対し十分小さい＝`CDX-190` の「limit ちょうどで切れる」型ではない） |
> | ユニーク URL | **559** |
> | ルート（`/`）の 200 捕捉 | **92 件**・**2002-11-24 → 2026-05-14** |
> | `/vintage-notes/` の 200 捕捉（digest 畳み込み後） | **82 件**・最古 **2016-08-12** |
> | 🔴 **OBP のヴィンテージ（2023）を記述した頁の最古捕捉** | **2025-08-11**（`20250811044709`）。**直前の 2025-06-21 捕捉はまだ「2022 Vintage」**。→ 2023 の造り手記述はこの窓で公開された |
> | 🔴 **その 2023 記述は LIVE から既に消えている** | live（2026-08-09 取得・28,938 B）の `/vintage-notes/` は **2024 / 2025 ヴィンテージのみ**。**本行の 2023 に関する造り手記述は `📄` でしか取れない** |
> | md5 dating control | ⚠️ **不成立（そして不成立が正しい）。**live（28,938 B）と Archive 最新 `20260514132856`（23,054 B）は **md5 不一致**（`941874…` / `4e40e4…`）。この頁は在庫ヴィンテージごとに差し替わる回転頁であり、**「現在の散文を 2023 に適用してよい」ライセンスは一切出ない**。→ 本書は 2023 の記述を **2025-08-11 の捕捉本文**からのみ取る |
> | 辞退した URL（`CDX-45`） | **1 本**（下記・実測コスト **0**） |
>
> 🔍 **`CDX-45` の判定（辞退 1 本・コスト 0）**
> ✅ `www.kongsgaardwine.com/robots.txt` は **HTTP 200 / 88 B / `text/plain`**、本文に **`User-agent: *`** を実見した（`CDX-156` の SPA 殻型でも、カスタム 404 HTML 型でもない）。内容は `# Allow crawling of all content` ＋ **`Disallow: /credits/`** のみ。
> 🔍 **辞退したのは `/credits/` 1 本。**これは Web 制作クレジット頁であり、**造り手の散文は `/`（会社史・哲学）と `/vintage-notes/`（各キュヴェ記述）に在り、両者とも明示的に許諾されている。実測コスト = 0**（`CDX-45` 通算に 1 件加算、$0 側）。
> ⚠️ `www.kongsgaardwine.com/sitemap.xml` は **HTTP 200 だが 0 バイト**。列挙経路としては死んでいる（`robots.txt` に sitemap 宣言も無い）。
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 「文字列がそれらしい」では採らない（ドメイン推測は本プロジェクト通算 0/42）**
>
> 許された 3 経路のうち **①（機関の外部リンク）** と **③（登記＝TTB 免許所在地との一致）** が独立に閉じ、**さらに RDAP 登録日がヴィンテージを 21 年先行する**ことを確認した。
>
> | 経路 | 実測 |
> |---|---|
> | ① 🏢 **Napa Valley Vintners（napavintners.com）会員フィシュの外部リンク** | `https://napavintners.com/winery/kongsgaard/` → **HTTP 200 / 28,582 B**、`<title>` = `Kongsgaard – Napa Valley Winery - Albarino, Cabernet Sauvignon, Chardonnay`。本文 `Online` 欄に **`www.kongsgaardwine.com`**、`href` に `https://www.kongsgaardwine.com?utm_campaign=WineryListing&utm_source=Napa+Valley+Wines`。**陰性対照 `/winery/zzz-not-a-member-xyz/` → HTTP 404 / 4,994 B**（判別可能）。到達経路も推測ではなく `robots.txt`（`User-Agent:` 実見）→ `Allow: /search/sitemap.xml` → 1,254 locs から導出 |
> | ③ 🏛 **TTB COLA の免許所在地との一致** | サイトが全頁フッターに刷る **`Kongsgaard Wine · 4375 Atlas Peak Road · Napa, CA 94558 · 707-226-2190`** は、TTB COLA が **BW-CA-6758** の Plant Registry/Basic Permit 所在地として刷る **`4375 ATLAS PEAK RD, Napa, CA 94558`** と、番地・街路名・市・州・ZIP のすべてで一致（TTB 側は `RD` と略記するためバイト同一ではない）。電話 **`707-226-2190`** は 🏢 NVV の掲載値と**バイト同一** |
> | 🔴 **RDAP 登録日の連接（機関リンク単独は永続経路ではない）** | `rdap.verisign.com/com/v1/domain/kongsgaardwine.com` → 200。**registration `2002-05-23T19:31:55Z`** / expiration 2034-05-23 / last changed 2025-02-07 / registrar `Network Solutions, LLC` / NS `NS25-26.WORLDNIC.COM`。**陰性対照 `zzq-nonexistent-xyz9.com` → 404。**登録は本行のヴィンテージ（2023）を **21 年**先行し、Archive のルート捕捉も **2002-11-24** から連続する（登録直後）。**ドロップ＆再取得の窓は無い** |
> | 実体確認（パーキング／AI 捏造サイトの排除） | live `https://www.kongsgaardwine.com/` → **HTTP 200 / 26,384 B / `text/html`**、`<title>` = **`Kongsgaard Napa Valley`**。本文に自社史・自社住所・`orders@kongsgaardwine.com`・`legal_entity: "Kongsgaard Wine"` を実見。**パーキング頁でも空 SPA でもない** |
>
> ⚠️ **法人名の層をずらさないこと。**サイトの内部設定が刷る `legal_entity` は **`Kongsgaard Wine`**（＝canonical の `producer` 文字列と一致）だが、🏛 TTB の醸造免許 **BW-CA-6758 の許可名義は `Yar LLC`** である。**US の登記は brand ではなく legal entity と bonded premises を鍵にする**という構造がここでも成立している。両者の関係（DBA か別法人か）は 🏛 で閉じていない → §Open Questions。

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Kongsgaard` ／ `Napa Valley Chardonnay` ／ 2023 ／ $450 | 🔍 OBP |
| canonical `producer` | **`Kongsgaard Wine`**（2 レコード） | 🔍 |
| 造り手の自称（頁見出し・フッター） | **`Kongsgaard Wine`** | ✅ |
| `<title>` | **`Kongsgaard Napa Valley`** | ✅ |
| TTB 醸造免許（bonded premises） | **`BW-CA-6758`**、名義 **`Yar LLC`**、`4375 ATLAS PEAK RD, Napa, CA 94558` | 🏛 |
| 所在地 | **4375 Atlas Peak Road, Napa, CA 94558** | ✅／🏛（両者一致） |
| 電話 / 注文窓口 | **707-226-2190** ／ `orders@kongsgaardwine.com` | ✅／🏢（一致） |
| 一族 | **John と Maggy Kongsgaard**（Napa 5 代目）、息子 **Alex Kongsgaard**、共同醸造家 **Evan Frazier** | ✅／🏢 |
| 初ヴィンテージ | **1996** | ✅（live 本文および 📄 2023 記述の両方が明記） |
| 公開状況 | **一般公開なし**（`Not open to the public`） | 🏢 NVV |

**別名・表記ゆれ（🔍 実測）**
- 🏛 TTB COLA の `Brand Name` は全件 **`KONGSGAARD`**（`Fanciful Name` は別欄）。**`Kongsgaard Wine` という brand 表記は COLA には現れない。**
- 🔍 canonical `id` は `kongsgaard-napa-chard` / `kongsgaard-the-judge`。**`proposed_canonical_producer_id`（`producer:kongsgaard-wine`）は canonical の `id` 名前空間に存在しない**ため join 鍵に使っていない。

---

## Overview

✅ Napa 5 代目の John と Maggy Kongsgaard が、Napa の町の東側の丘にある一族の土地に **1970 年代** Chardonnay（後の `The Judge` 畑）を植えたことに始まり、**1996 年が初ヴィンテージ**である。10 年後に息子 Alex と醸造家 Evan Frazier が加わった。✅ 造り手は自らの生産量を「**Alex・Evan・John の 3 人が自分たちの手で造れる量に限る**」と定義し、栽培を「intensely farmed, shy-bearing（極度に手をかけた、実りの少ない）」、醸造を「**archaic, low-intervention**（古風で、介入の少ない）」と自称する。🏢 販売は **毎年 9 月のメーリングリスト・オファー**と世界の高級レストランが中心で、ワイナリーは一般非公開。🏢 NVV の掲出品種は Albarino / Cabernet Sauvignon / Chardonnay / Merlot / Roussanne / Syrah / Viognier、輸出先 23 か国に日本を含む。

⚠️ **本行の 2023 Chardonnay は「エステート（自社畑）ワイン」ではない。**造り手自身が 📄 2023 記述で購入果実であることを明記している（§Important Cuvées）。

---

## History

- ✅ **1970 年代** —— John と Maggy が Napa 町東方の丘の一族の土地に Chardonnay を植える。この畑が後の **The Judge**（John の父に因む）。
- ✅ **1996** —— **初ヴィンテージ。**📄 2023 の Chardonnay 記述も「Since the 1996 inaugural vintage」と書き、✅ 2024 の Syrah 記述も「since the inception of the brand in 1996」と書く。**2 つの独立した造り手記述が 1996 で一致する。**
- ✅ **2006 年頃**（「a decade later」）—— Alex Kongsgaard と Evan Frazier がパートナーシップに参加。
- 🏛 **COLA の免許遷移（実測）** —— 2001–2002 年の COLA は輸入業者免許 `NY-I-1179` 名義、2004–2005 年は `CA-P-8284` / `CA-P-7961`、**2006-05-22 以降は自社醸造免許 `BW-CA-6758`（`Yar LLC`）名義**が現れる。⚠️ **これは「2006 年に自社ワイナリーを取得した」ことの証明ではなく、COLA 申請名義の遷移という登記上の事実に留める。**
- ✅ **2020** —— Coombsville の Arcadia 畑（Warren Winiarski が植えた）の果実を Chardonnay に加え始める（📄 2023 記述が明記）。
- ✅ **2025** —— かつての `VioRous` を継ぐ **`Estate White`**（Viognier / Sauvignon blanc / Chardonnay の共醸）を復活。🏛 COLA でも `ESTATE WHITE` の fanciful name が **2024-05-15 承認**（`24129001000358`）で現れる。

⚠️ **`~2000 年創業` は誤り。**§Canonical Conflict ①。

---

## Location

| 項目 | 実測 | 層 |
|---|---|---|
| ワイナリー / 醸造所 | **4375 Atlas Peak Road, Napa, CA 94558**（Napa Valley 東縁の丘、自社の **cave**） | ✅／🏛／🏢 |
| `The Judge` 畑 | **Napa の町の東の shy-bearing な丘の上**、John の祖父が石切場にするつもりだった土地。**6 エーカーの original planting**、最古樹は **1970 年代**、収量は **約 1 トン/エーカー** | ✅／📄 |
| 本行 Chardonnay の果実 | **Carneros の栽培家 Lee Hudson と Larry Hyde**（歴史的な主要供給元）＋ **Coombsville の Arcadia 畑**（2020〜） | 📄 2023 ／ ✅ 2024 |
| `Estate White` の畑 | ワイナリーを取り巻く **Napa Valley 東縁の火山性土壌の畑** | ✅ 2025 |
| Syrah の畑 | **Carneros の岩がちな畑**（1996 年のブランド創設以来同一） | ✅ 2024 |

🏛 **AVA の法的所在（eCFR 27 CFR part 9 で実確認）** —— `§ 9.23 Napa Valley` / `§ 9.32 Los Carneros`（`Carneros` も同 AVA 名として使用可、`part 4` 上の「viticultural significance を持つ用語」）/ `§ 9.140 Atlas Peak` / `§ 9.223 Coombsville` がいずれも実在する独立条文である。
❓ `§ 9.32` の approved maps は **Sonoma 図幅と Napa 図幅の双方**を含む。したがって「Carneros 産」がそのまま「Napa Valley AVA 適格」を意味するわけではない（Napa 郡側に限られる）。**Hudson / Hyde 両畑が Napa Valley AVA 境界内にあることは本書では未確認** → §Open Questions。

---

## Farming

🔴 **本節は薄い。薄いこと自体を記録する。**

- ✅ **造り手が自ら述べる栽培の言葉は 2 つだけである** —— 「our **intensely farmed, shy-bearing** vineyards」（トップ頁）と、Syrah について「thinned as always to **one cluster per shoot**」（2024 記述）。**収量制限の思想は明言されているが、数値は Judge の「barely one ton per acre」（2024 記述）以外に公開されていない。**
- ⚠️ **「organically grown」という語が現れるのは、2025 `Estate White` の記述 1 か所のみ**（「organically grown in the volcanic vineyards surrounding the winery」）。**これはワイナリー周囲の自社畑についての 2025 年の記述であり、本行 2023 Chardonnay の果実（Carneros の購入果実 ＋ Coombsville）には及ばない。**
- ⚠️ **有機/バイオダイナミクスの第三者認証は、本セッションで確認できていない。**🔴 **ただしこれを「認証されていない」と読んではならない** —— 米国の該当登録簿 **USDA Organic INTEGRITY Database** は本セッションで **使用不能**であった：`organic.ams.usda.gov/integrity/api/operations?nopName=…` は陽性対照（`Frog`）でも対象（`Kongsgaard`）でも **HTTP 200 で Angular の SPA 殻**（`<title>Organic Integrity Database</title>`・`<base href="/integrity/">`）を返し、**サイズだけが 9,516 B / 9,576 B とクエリごとに僅かに変わる**（サイズは判別子にならない）。**陽性対照が死んでいるため、本登録簿からの不在は主張しない。**
- 🔴 **フランス式の登録簿（Agence Bio / INAO / SIRENE / Demeter-France / Biodyvin）は Napa の生産者には無関係であり、本書では走らせていない。それらのゼロは存在しない。**

---

## Winemaking

- ✅ **自称は「archaic, low-intervention」。**
- ✅ **野生酵母** —— 2024 Chardonnay 記述に「The **indigenous yeast** worked slowly through the winter … shifting the fruitiness of the wine to the horizon of perception and allowing the minerality to come into the foreground」。⚠️ **これは 2024 の記述である。2023 について酵母は明記されていない**（📄 2023 記述は果実の出所とスタイルのみ）。
- ✅ **発酵への不介入** —— Syrah について「While it ferments we respectfully **stay out of its way**」。
- ✅ **熟成容器（`Estate White` のみ）** —— 「Raised for **ten months in clay amphora and very old barrels**」（2025）。
- ⚠️ **本行 2023 Chardonnay については、圧搾方法・樽の新旧比率・熟成月数・清澄／濾過の有無のいずれも造り手は公開していない。**canonical が持つ「全房圧搾・自然酵母・24 ヶ月以上・無濾過」はこの層では裏付けられない → §Canonical Conflict ②・§Staff Notes must-not-say。
- ⚠️ 🏛 **TTB COLA の `Class/Type Desc` を醸造情報として読まないこと。**実測：**2023-06-21 承認の `23166001000398`（`BW-CA-6758` 名義）は `Class/Type` が `DESSERT /PORT/SHERRY/(COOKING) WINE`、`Grape Varietal(s)` が `Merlot`** である。これはラベル分類上の成果物であって、ワインのスタイルでも実際の品種構成でもない。

---

## Style

- 📄 **2023 Chardonnay（造り手の言葉、本行そのもの）** —— 「the wine is defined tension of mineral energy and opulence, **honoring its Burgundian antecedents**」（原文ママ。⚠️ 造り手の原文に脱字があり、`Chardonay` の綴りも原文のまま）。
- ✅ **2024 Chardonnay（隣接ヴィンテージ・参考）** —— 「poached pear, orange blossom, and roasted almonds, **the flinty aroma we love in white Burgundy**, and a full, layered finish focused by great acidity」。
- ✅ **The Judge（別キュヴェ・対照）** —— 「you seem to taste the rocks before you perceive the fruit: citrus zest ramping up to orange marmalade and honey, over an almost fierce, palate-saturating minerality of magnificent length」。
- 🔍 **軸は造り手自身が「ブルゴーニュ」に置いている。**豊満さ（opulence）とミネラルの緊張の同居、という自己規定が 2023・2024 の両記述で一貫する。

---

## Important Cuvées

🔴 **この生産者が瓶詰めする Chardonnay は 2 本であり、本行はそのうち一方に一意に決まる。**

| キュヴェ（造り手の呼称） | 果実 | 本行との関係 |
|---|---|---|
| **`Kongsgaard Chardonnay`** | 📄 「Since the 1996 inaugural vintage, the Chardonay has been primarily sourced from **the Carneros growers Lee Hudson and Larry Hyde**. Beginning in **2020** we have been privileged to include fruit from the spectacular **Coombsville vineyard planted by Warren Winiarski**」（2023 記述）。✅ 2024 記述はこれを「our historic blend of the **Hudson and Hyde** vineyards now includes … the aptly named **Arcadia** vineyard in Coombsville」と言い換える | ⭕ **本行はこれ** |
| **`Kongsgaard The Judge Chardonnay`** | ✅／📄 単一畑。**6 エーカーの original planting**、1970 年代の樹、約 1 トン/エーカー | ✕ 本行ではない |

**なぜ一意に決まるか（3 つの独立な根拠）**
1. 🏛 **27 CFR の構造** —— 印字 `Napa Valley Chardonnay` は**キュヴェ名ではなく、ラベルの必須表示 2 つの連結**である。`§ 4.23(a)`：「The names of one or more grape varieties may be used as the type designation of a grape wine **only if the wine is also labeled with an appellation of origin** as defined in § 4.25」。`§ 4.23(b)`：単一品種名は当該品種が **75 % 以上**、かつその 75 % 全量が表示原産地内産であること。`§ 4.25(a)(1)(vi)`：AVA は American appellation of origin の一形態。**AVA の充足率は `§ 4.25(e)(3)(ii)` の 85 %** である。
   🔴 **`§ 4.25(b)(1)` に AVA の規則を通してはならない** —— 同項は冒頭で「An American wine is entitled to an appellation of origin **other than a multicounty or multistate appellation, or a viticultural area**, if:」と、**自らの書き出しで viticultural area を除外している**（eCFR 27 CFR part 4, 2026-01-01 版で実確認）。本ブリーフの警告はここでは**正しい**。
2. 🏛 **COLA の fanciful name 欄** —— `Brand Name: KONGSGAARD` は全件共通。**`The Judge` は必ず `Fanciful Name: THE JUDGE` を伴って登録される**（`16026001000087` 2016-03-01、`18110001000906` 2018-05-02、`04180000000040` 2004-06-30、`07072003000061` 2007-03-28 …）。一方 **`Fanciful Name` が空欄で `Grape Varietal(s): CHARDONNAY` の行**（`16026001000084` 2016-03-01、`26175001000486` 2026-06-30）が、ラベル上「Napa Valley ＋ Chardonnay」しか名乗らないワイン＝標準 Chardonnay に対応する。**メニューが `The Judge` を落とすことは、造り手・COLA いずれの表記慣行にも無い。**
3. 🔍 **canonical の `name` locus** —— `Napa Valley Chardonnay` は 928 件中 **1 件**（`kongsgaard-napa-chard`）にしか無く、印字とバイト同一。
   ⚠️ **`classification` locus では決まらない** —— 同じ文字列 `Napa Valley Chardonnay` を `classification` に持つレコードは **3 件**あり、うち 1 件は**別生産者**（`far-niente-chardonnay` / `Far Niente`）である。**`classification` は producer-safe な鍵ではない。**

🔍 **物理ラベル・タスクは不要と判断した。**上記 3 根拠は独立で、いずれも同じ側を指す。⚠️ **ただし残余リスクをゼロとは書かない**：本行が万一 `The Judge` の略記であった場合、$450 という価格は矛盾しない。**残余リスクは「メニューが `The Judge` の語を落とした」という一点にのみ依存し、造り手・TTB の表記慣行がそれを支持しない。**

🏛 **`Estate Bottled` は名乗れない** —— `§ 4.26(a)(2)` は「grew **all** of the grapes used to make the wine on land **owned or controlled by** the winery within the boundaries of the labeled viticultural area」を要求する。**Hudson / Hyde からの購入果実を主体とする本行は、この定義上 `Estate bottled` たりえない。**（造り手もそう名乗っていない。）

🏛 **Napa の conjunctive labelling（California Business and Professions Code）** —— **`§ 25240(a)`**：Napa 郡内に完全に含まれる AVA（`Napa Valley` を除く）を名乗るワインは、**`Napa Valley` の表示を直接連記**しなければならない（活字は AVA 表示より 1 mm 以上小さくてはならない、1990-01-01 以降瓶詰め分に適用）。**`§ 25240(c)`** は「appellation の名称に `Napa Valley` を含む場合」を適用除外とする。**本行のラベル原産地は `Napa Valley` そのものであるため、連記義務は発動しない。**（`§ 25241(b)` は Napa 系名称の使用に Napa 郡原産地適格を要求する条文で、⚠️ その条文本文は 27 CFR の **`Section 4.25a`** を引く一方、現行 eCFR は `§ 4.25` を持つ。**この参照のずれは記録に留め、解決しない。**）

---

## Staff Notes

**core 3**

1. 🔴 **「Napa Valley Chardonnay」はキュヴェ名ではない。**造り手はこのワインを単に **`Kongsgaard Chardonnay`** と呼ぶ。リストの印字はラベルの原産地（Napa Valley AVA）＋品種（Chardonnay）表示である。**同蔵のもう 1 本の Chardonnay `The Judge` とは別物**で、`The Judge` は必ずその名を伴って売られる。
2. 🔴 **これはエステートワインではない。**造り手自身が 2023 について「1996 年の初ヴィンテージ以来、**Carneros の栽培家 Lee Hudson と Larry Hyde** から主に調達」「**2020 年から Warren Winiarski が植えた Coombsville の畑**の果実を加えている」と書いている。畑名を訊かれたらこの 3 つを答えればよく、**「Atlas Peak の自社畑」と言ってはならない。**
3. ✅ **造り手自身の参照軸はブルゴーニュである。**2023 は「ミネラルの張りと豊満さの緊張、そのブルゴーニュ的な先例に敬意を払って」、2024 は「白ブルゴーニュに我々が愛する火打ち石の香り」。加えて **入手性の文脈が売り**になる：一般非公開、毎年 9 月のメーリングリスト・オファーが主販路、生産量は「3 人が自分の手で造れる量」。

⚠️ **must-not-say（薄い節ほど重要。以下は現場で作られやすい誤りである）**

- ✕ **「Atlas Peak の自社畑から」** —— 本行の果実は主に Carneros（Hudson / Hyde）＋ Coombsville（Arcadia）。Atlas Peak Road はワイナリーの住所であって、このワインの果実の出所ではない。
- ✕ **「エステートボトルド」「自社畑のみ」** —— 🏛 `27 CFR § 4.26(a)` の定義上ありえず、造り手も名乗っていない。
- ✕ **「2000 年創業」** —— 初ヴィンテージは **1996**（造り手の 2 つの独立記述が一致）。畑の植栽は 1970 年代。
- ✕ **「オーガニック認証」「ビオディナミ」** —— 認証は確認できていない。「organically grown」と造り手が書いたのは **2025 年の `Estate White`** の自社畑についてだけで、**2023 Chardonnay の購入果実には及ばない**。⚠️ 逆に「認証されていない」とも言ってはならない（USDA INTEGRITY の陽性対照が死んでいる）。
- ✕ **「全房圧搾」「24 ヶ月以上の樽熟成」「無濾過」** —— 本行 2023 についてこれらを述べた造り手の一次記述は存在しない。**野生酵母ですら、明記されているのは 2024 ヴィンテージである。**
- ✕ **「ロバート・パーカー 100 点」** —— 一次資料で確認していない。第三者スコアは本書の対象外。
- ✕ **「ワイナリー訪問できる」** —— 🏢 NVV は `Not open to the public` と明記。
- ✕ **TTB の `DESSERT/PORT/SHERRY/(COOKING) WINE` を根拠にスタイルを語ること** —— 2023 年承認の Kongsgaard の COLA が実際にその分類で、しかも品種欄が `Merlot` である。**ラベル分類上の成果物であってワインの実体ではない。**
- ✕ **`The Judge` の記述（1 トン/エーカー、6 エーカー、1970 年代の樹）を本行に流用すること。**

---

## Akio's Insight

---

## Canonical Conflict

**① `kongsgaard-napa-chard` の `description` が果実の出所を誤っている（本行に直接影響）**

- ① 対象 canonical ID：**`kongsgaard-napa-chard`**（併せて ② の `kongsgaard-the-judge`）
- ② なぜ問題か：重複ではなく **内容の誤り**。canonical は「**Atlas Peak と Coombsville の自家畑からのアサンブラージュ**」と記述する。
- ③ 証拠：📄 造り手自身の 2023 ヴィンテージ記述（Archive 捕捉 `20250811044709`、`https://kongsgaardwine.com/vintage-notes/`）—— 「the Chardonay has been **primarily sourced from the Carneros growers Lee Hudson and Larry Hyde**. Beginning in 2020 … the spectacular **Coombsville** vineyard planted by Warren Winiarski」。✅ live の 2024 記述も「our historic blend of the **Hudson and Hyde** vineyards … the **Arcadia** vineyard in **Coombsville**」。**Atlas Peak は現れず、購入果実であることが明示されている。**さらに 🏛 `27 CFR § 4.26(a)(2)` により、購入果実主体のワインは `Estate bottled` の定義を満たさない。
- ④ OBP への影響：**本行そのもの。**この記述のままだと現場が「Atlas Peak の自社畑」と語り、造り手の一次記述に反する説明をする。
- ⑤ 推奨（**実行しない**）：`kongsgaard-napa-chard.description` の産地句を、造り手の 2023 記述に基づき **Carneros（Hudson / Hyde）＋ Coombsville（Arcadia、2020〜）** に差し替え、「自家畑」の語を削除。
- ⑥ 確度：**高**（造り手の署名層 2 ヴィンテージ分が一致し、連邦規則が独立に補強する）。

**② `kongsgaard-the-judge` の `description` に 3 つの未裏付け／誤り**

- ① 対象 canonical ID：**`kongsgaard-the-judge`**
- ② 問題：(a) 「**2000 年創業**」、(b) The Judge を「**Atlas Peak と Coombsville の自家畑から**」とする、(c) 「全房圧搾・自然酵母・**24 ヶ月以上**樽熟成・**無濾過**」および「**Parker 100 点**」。
- ③ 証拠：(a) ✅ live トップ頁「**1996 was the inaugural vintage**」＋ 📄 2023 記述「Since the **1996** inaugural vintage」＋ ✅ 2024 Syrah 記述「since the inception of the brand in **1996**」——**3 記述一致**。(b) 📄／✅ The Judge は「Napa の町の東の丘の上の **6 エーカーの original planting**」の**単一畑**であり、Coombsville は Chardonnay ブレンドの側に現れる。(c) **これらの数値を述べた造り手の一次記述は本セッションのどの層にも存在しない**（野生酵母のみ 2024 Chardonnay 記述に在る）。
- ④ OBP への影響：間接。ただし同一生産者の 2 レコードのうち一方であり、`The Judge` の記述が本行に流用される危険がある。
- ⑤ 推奨（**実行しない**）：(a) を `1996`（畑の植栽は 1970 年代）に訂正、(b) の産地句を単一畑記述に訂正、(c) は一次裏付けが立つまで **削除または `❓` 化**。
- ⑥ 確度：(a) **高** / (b) **高** / (c) **中〜高**（不在の証明であるため）。

**③ `classification` locus が producer を跨いで衝突している（構造的欠陥・エスカレーションのみ）**

- ① 対象 canonical ID：**`kongsgaard-napa-chard`** / **`kongsgaard-the-judge`** / **`far-niente-chardonnay`**
- ② 問題：3 件が `classification == "Napa Valley Chardonnay"` を共有し、うち 1 件は `producer == "Far Niente"`。**`classification` は分類語ではなく「原産地＋品種」の印字文字列として使われており、生産者を跨いで一意でない。**
- ③ 証拠：🔍 928 件走査で `classification == "Napa Valley Chardonnay"` は 3 件、`name == "Napa Valley Chardonnay"` は 1 件。
- ④ OBP への影響：`classification` を鍵にした解決は本行を **3 レコード（2 生産者）に潰す**。
- ⑤ 推奨（**実行しない**）：`producer` で絞ったうえで `name` locus を優先する。`classification` を単独鍵にしない。
- ⑥ 確度：**高**（機械的実測）。

**④ 両レコードとも `vintage: "—"` / `grapes: null`**

- ① 対象：`kongsgaard-napa-chard` / `kongsgaard-the-judge`
- ② 問題：OBP 行は **2023** だが、canonical にヴィンテージ次元が無い。`grapes` も両件 `null`（品種が Chardonnay であることすら canonical のフィールドからは取れず、`name` 文字列に埋まっているだけ）。
- ③ 証拠：🔍 実測。
- ④ 影響：`vintage_state: unresolved` は必然であり、**マッチャの欠陥ではない**（本ブリーフの既測どおり `confidence` は `vintage_state` の AND ゲートなので、`0.0` 自体は何の情報も持たない）。
- ⑤ 推奨（**実行しない**）：ヴィンテージ層の設計判断としてエスカレート。
- ⑥ 確度：**高**。

---

## Sources

**✅ 造り手の署名層**（すべて 2026-08-09 取得、`/tmp/wf-kongsgaard/` に保存、curl 終了コード 0・サイズ非零を確認）
- `https://www.kongsgaardwine.com/` —— 200 / 26,384 B / `text/html` / `<title>Kongsgaard Napa Valley</title>`。会社史、住所、`legal_entity: "Kongsgaard Wine"`。
- `https://www.kongsgaardwine.com/vintage-notes/` —— 200 / 28,938 B。**2024 Chardonnay / 2024 The Judge / 2024 Syrah / 2025 Estate White**。
- `https://www.kongsgaardwine.com/robots.txt` —— 200 / 88 B / `text/plain`、本文に `User-agent: *` を実見。
- ⚠️ `https://www.kongsgaardwine.com/sitemap.xml` —— 200 だが **0 バイト**。

**📄 Archive から復元した同一ドメインの旧版**（本行 2023 の唯一の一次記述）
- `http://web.archive.org/web/20250811044709id_/https://kongsgaardwine.com/vintage-notes/` —— **2023 Vintage** 節に `2023 Kongsgaard Chardonnay` / `2023 Kongsgaard The Judge Chardonnay` / `2023 Kongsgaard Syrah`。
- 同一本文を `20250908091529` / `20251107061556` / `20260121124328` の 3 捕捉でも確認（**本文テキストは同一**。⚠️ raw の md5 は Archive 側の付加により一致しないため、バイト同一は主張しない）。
- 🔴 **直前の `20250621231035` は「2022 Vintage」**。→ **2023 記述の最古捕捉は 2025-08-11。本書が証明した窓は 2025-08-11 〜 2026-01-21 であり、それ以外の期間について現行散文を 2023 に適用していない。**

**🏛 公的登記・法令**
- **TTB COLA Public Registry**（`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`）。**curl で HTTP 200**（⚠️ 本ブリーフの警告どおり `urllib` とは挙動が異なりうるため curl のみを用いた）。
  - **陽性対照（毎セッション必須）：`BOLLINGER` / `B` / 2012-01-01〜2026-08-09 → `Total Matching Records: 292`（200 / 28,449 B）＝ 生存。**
  - **facet 実在の証明：**存在しないフィールド名 `searchCriteria.zzzName` → **`Total Matching Records: 2279769`**（無フィルタ全件）。→ **`productOrFancifulName` は本物の facet、`zzzName` は偽。**
  - **陰性対照（値）：`ZZQXNOTABRAND` / `E` → count 行なし・12,548 B。**
  - **本体（2012-01-01〜2026-08-09）：`KONGSGAARD` → B=16 / F=0（12,548 B ＝ 陰性対照とバイトサイズ一致＝真のゼロ） / E=16。**🔴 **B・F・E は入れ子ではなく相互に不整合であるため 3 つとも走らせた。**
  - **追加窓（1998-01-01〜2012-12-31、15 年制限内）：B=35。**
  - 詳細頁 4 件を実取得：`23166001000398` / `24129001000358` / `26175001000486` / `16026001000084`。**`BW-CA-6758` = `Yar LLC` / `4375 ATLAS PEAK RD, Napa, CA 94558`。**
- **eCFR** `https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-27.xml?part=4`（200 / 179,218 B）および `?part=9`（200 / 1,307,811 B）。`§ 4.23` / `§ 4.25` / `§ 4.26` / `§ 9.23` / `§ 9.32` / `§ 9.140` / `§ 9.223` を本文で確認。
- **California Business and Professions Code** `§ 25240` / `§ 25241`（`leginfo.legislature.ca.gov`、各 200）。
- **RDAP** `rdap.verisign.com/com/v1/domain/kongsgaardwine.com`（200、陰性対照 404）。

**🏢 機関発行者**
- **Napa Valley Vintners** `https://napavintners.com/winery/kongsgaard/`（200 / 28,582 B、陰性対照 404 / 4,994 B）。到達は `robots.txt` → `/search/sitemap.xml`（1,254 locs）から導出、推測なし。

**⚠️ 使用不能だった登録簿（不在を主張しない）**
- **California Secretary of State** `bizfileonline.sos.ca.gov/api/Records/businesssearch` —— **HTTP 200 だが 212 B の Incapsula チャレンジ殻**（`_Incapsula_Resource` スクリプトのみ、`noindex,nofollow`）。**本プロジェクトが以前に測った 403 ゲートを本セッションで再確認したが、返るのは 403 ではなく「200 のチャレンジ殻」である。**→ `Yar LLC` の登記状態・役員は未取得。
- **USPTO** —— `assignment-api.uspto.gov/trademark/basicSearch` は **curl 終了コード 000 / 0 バイト＝ファイル無し**（空頁ではない）。`tsdrapi.uspto.gov` は **401**（API キー要）。`tmsearch.uspto.gov/api-v1-0-0/tmsearch` は **404（S3 `NoSuchKey`）**。→ 商標からの不在は主張しない。
- **USDA Organic INTEGRITY Database** —— 陽性対照が SPA 殻を返し死亡（上記 §Farming）。
- **California ABC** —— ライセンス検索のランディング頁（200 / 235,421 B）までしか到達せず、クエリ facet の実在を証明していない。**したがって照会結果を一切記載しない。**

**🔴 走らせていない登録簿（意図的）**
Agence Bio・INAO・SIRENE / `recherche-entreprises`・Demeter-France・Biodyvin・BIVB・vigneron-independant。**Napa の生産者に対して無関係であり、これらのゼロは本書に存在しない。**

---

## Confidence

reached_70: YES

🔍 **概算 85 %。**

- **満たしている（70 % バーの必須項目）**：Identity（造り手の自称・法人・免許・所在地が 3 層で一致）／ Overview ／ Location（本行の果実の出所を造り手の一次記述で特定）／ Farming（**薄いが、薄さの理由を登録簿の陽性対照付きで証明した**）／ Important Cuvées（**本行を 3 つの独立根拠で一意に固定**）／ Staff Notes core 3 ＋ must-not-say（10 項目）／ Canonical Conflict 4 件。
- **本行 2023 について造り手の一次記述を確保できた**ことが最大の強み。現行サイトには既に無く、Archive の 1 捕捉に依存するが、**その窓（2025-08-11 起点）を測定して明示した。**
- **弱い箇所**：① 栽培・醸造の具体（数値）が造り手側にほぼ公開されておらず、認証の有無も登録簿側の死亡により確定できない。② `Yar LLC` と `Kongsgaard Wine` の法人関係が CA SOS のゲートにより未解決。③ Hudson / Hyde 畑の Napa Valley AVA 境界内所在が未確認。**いずれも「調べて無かった」ではなく「経路が死んでいる／造り手が沈黙している」ことを測定として記録した。**
- ⚠️ **`confidence: 0.0` / `producer:exact` / `cuvee:unresolved` という組み合わせから、canonical 側の不整合を読み取ってはならない。**`confidence` は `vintage_state` の AND ゲートであり、canonical にヴィンテージ次元が無い以上 `0.0` は必然である。**実際の欠陥は cuvée 側のマッチ鍵の選択にある**（§Canonical Conflict ③ および最終報告の `CDX-221`）。

---

## Open Questions

- ❓ **`Yar LLC` と `Kongsgaard Wine` の法人関係。**前者は 🏛 TTB `BW-CA-6758` の許可名義、後者はサイトの `legal_entity` 文字列かつ canonical の `producer`。DBA か、持株／醸造受託の別法人か。**CA SOS が Incapsula ゲートで閉じているため未解決。**🔴 **本行のヴィンテージ（2023）時点でどちらの主体が瓶詰めしたかは、COLA `23166001000398`（2023-06-21、`BW-CA-6758` / `Yar LLC`）が示す限り `Yar LLC` である**が、法人承継の有無は確認していない。
- ❓ **Hudson 畑・Hyde 畑は Napa Valley AVA（`27 CFR § 9.23`）の境界内か。**両畑は造り手により「Carneros の栽培家」と記述され、`§ 9.32 Los Carneros` の approved maps は Sonoma 図幅と Napa 図幅の双方を含む。ラベルが `Napa Valley` を名乗る以上 `§ 4.25(e)(3)(ii)` の **85 %** を満たしているはずだが、**畑単位の所在は本書では未確認。**
- ❓ **2023 Chardonnay の醸造データ**（圧搾・酵母・熟成容器と月数・濾過）。造り手は 2024 について野生酵母を、2025 `Estate White` について amphora と古樽 10 ヶ月を書くが、**2023 Chardonnay については沈黙している。**
- ❓ **有機認証の有無。**USDA Organic INTEGRITY の陽性対照が死んでいるため、**肯定も否定もできない。**別経路（州の認証機関、CCOF 等）は本セッションで未着手。
- ❓ **canonical `kongsgaard-the-judge` の「Parker 100 点」の出所。**第三者スコアは本書の一次資料方針の対象外だが、canonical に事実として書かれている以上、出所の特定か削除が要る。
- ❓ **`Estate White` と旧 `VioRous` の関係。**造り手は「As with the VioRous of old」と書き、🏛 COLA には `ESTATE WHITE`（2024-05-15 承認）が現れるが、`VioRous` の COLA 行は本セッションの 51 行の中に現れていない（`Fanciful Name` 欄が空の行が多数あり、そこに含まれる可能性がある）。
