# Kistler Vineyards

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 3 件存在する（`kistler-sonoma-coast-pn` / `kistler-les-noisetiers` / `kistler-vine-hill`）。
> 928 レコードの export 全体を機械走査し、`producer == 'Kistler Vineyards'` は 3 件、レコード全文（JSON 全体）への
> 部分一致 `kistler` は 4 件（3 件 ＋ `hirsch-san-andreas-fault` の本文中の言及 1 件）であることを実測した。OBP は 2 行。**
> 🔴 **そして 3 件とも `vintage: "—"` である。すなわち「ボトルのレコード」ではなく「キュヴェのレコード」である。**
> 🔒 **canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.kistlervineyards.com` 本体・同ドメインで配信されていた公式 PDF とボトル画像）
> `📄` **生産者著作だが現在は蔵のドメインから配信されていないもの** —— **Internet Archive 経由で取得した蔵の旧 `/trade/` 技術資料 PDF 4 件。
>    著作者は蔵自身であり、配信元が失われただけである**
> `🏛` **公的登録簿／規制一次資料** —— **eCFR 27 CFR §4.23・§4.25・§4.26・Part 9（§9.66・§9.116 ほか）／
>    Fish Friendly Farming 公認農場名簿／Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: **`https://www.kistlervineyards.com/`**
> 走査元: **`robots.txt` → サイトマップは**存在しない**（`sitemap.xml` は HTTP 200 だが本文 0 バイト、`sitemap_index.xml` /
> `wp-sitemap.xml` は 404）→ 全頁のナビゲーションとリンクを機械抽出して 21 頁を確定し、うち 27 ファイル（955,039 バイト）を取得した。
> さらに `/press/` 頁から蔵のリリース頁 **137 件**（2013–2024）の URL を機械列挙した。**
> **加えて Internet Archive CDX でドメイン全史を走査（1,680 URL・重複除去後 1,659 パス）し、
> 蔵が自ら配信していた技術資料 PDF **14 件**の URL を特定、うち本件に直結する 4 件を取得した。**
> 🔴 **`robots.txt` は `User-agent: *` ＋ `Disallow: /credits/` の 1 行のみ。`Crawl-delay` は無い。
> `/credits/` は**取得していない**（`D-2026-08-06-12` 遵守）。ClaudeBot / GPTBot を名指しする記述も、AI エージェント宛の指示文も 0 件である。**
> 🔴 **`/terms/` に `data mining` `robots` `scraping` `extraction tools` は **0 件**である。→ `CDX-45`（ToS が robots.txt より厳しい場合）は
> 本件では**発生していない**。Batch 17 Joseph Phelps とはここが異なる。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— OBP 行 1 の産地は、蔵のラベルと食い違う。canonical のほうが正しく、メニューが誤っている。**
> 📄 ✅ 🔴 **`Les Noisetiers` のフロントラベルを 600 dpi で拡大実読した（2009 年テクニカルシート同梱のボトル画像）。
> 上から `Kistler`（金・スクリプト体・最大） ／ `Sonoma Coast` ／ `Les Noisetiers` ／ `2009`。
> 金の帯に `419 barrels of this vintage were produced`。**
> 🔴 **ラベルの産地表示は `Sonoma Coast` である。`Russian River Valley` はラベルに存在しない。**
> 📄 🔴 **蔵の技術資料の見出しも 2 件とも Sonoma Coast である ——`2004 "Les Noisetiers" Sonoma Coast Chardonnay` ／
> `2009 LES NOISETIERS / SONOMA COAST CHARDONNAY`。**
> 🔍 **canonical `kistler-les-noisetiers` の `subregion` は `Sonoma Coast`。**→ 🔴 **canonical が正しい。**
> 🔴 **OBP の印字 `'Les Noisetiers,' Russian River Valley Chardonnay` の `Russian River Valley` は、
> 本調査が取得できたすべての生産者資料（2004 / 2009）と矛盾する。**
> ⚠️ 🔴 **ただし 2024 年のこのワインの資料は取得できていない（後述）。「2024 年に産地表示が変わっていない」ことの証明ではない。**
> → §Important Cuvées 行 1 ／ §Canonical Conflict ②
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— OBP の 2 行は、蔵が「レストラン向けに造る」と自ら書いた 2 本、ちょうどそのものである。**
> 📄 ✅ 🔴 **`Les Noisetiers`（2004 年シート）：「**We produce this wine in order to be able to supply our **restaurant clients** with a top
> quality wine in the traditional Kistler style, but with a much higher degree of continuity of availability.**」**
> 📄 🔴 **`Les Noisetiers`（2009 年シート）：「**available at select **restaurants** around the world**」**
> 📄 🔴 **`Russian River Valley Pinot Noir`（2009 年シート）：「**available at select **restaurants** around the world**」**
> 🔴 **すなわち、この 2 本は蔵が消費者向けサイトに載せない**流通設計上の別チャネル**の製品である。
> 現在の `/wines/` にこの 2 本が無いことは「造っていない」の証拠にはならない。**
> 🔴 **そして現在の `/trade/` はログインゲート（`302 → /trade-login`）であり、本調査は認証を試みていない。**
> → 🔴 **レストラン向けキュヴェは、構造的に「公開資料が薄く、卓上価格が高い」という組み合わせを生む。
> OBP $210 / $220 という価格帯に対し、蔵の公開情報が 2009 年で止まっているのはこの設計の帰結である。** → §Important Cuvées
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— canonical の 3 件のうち 1 件は、生産者資料に**証拠経路が 1 本も無い**。**
> 🔍 🔴 **`kistler-sonoma-coast-pn` ＝ `Sonoma Coast Pinot Noir`。**
> 🔴 **①現行サイト（21 頁・955,039 バイト）に該当ワインは無い ②`/press/` のリリース頁 137 件（2013–2024）にも無い
> ③2012 年の蔵の Pinot Noir 頁（Internet Archive）が挙げる 4 本は `Kistler Vineyard` / `Silver Belt` / `Occidental Station` /
> `Bodega Headlands` の**すべて単一畑**である ④CDX 全 1,659 パスにも該当なし ⑤蔵の旧 `/trade/` 技術資料 14 件にも該当なし。**
> → 🔴 **`Sonoma Coast Pinot Noir` という蔵のワインを支持する生産者資料は、本調査の全経路で 0 件である。**
> 🔴 **一方、メニューが実際に載せている `Russian River Valley Pinot Noir` は生産者資料で**実在が確認できる**
> （2008・2009 の技術資料が現存する）。にもかかわらず canonical には無い。**
> → 🔴 **canonical は「証拠の無いキュヴェを持ち、証拠のあるキュヴェを持っていない」。`CDX-40` 型の反復である。**
> → §Canonical Conflict ③
>
> 🔴 **本ドシエ最大の矛盾 —— canonical の `description` は、蔵の技術資料に真正面から否定される。**
> 🔍 **canonical `kistler-sonoma-coast-pn` の和文：「**Burgundyの哲学（**全房発酵**・**ニュートラル樽中心**・抑制の効いた介入）を
> Sonoma Coast に持ち込む**」。**
> 📄 🔴 **蔵の Pinot Noir 技術資料（2008・2009）の逐語は「**Fermented in open top fermenters, **destemmed fruit****」——
> **除梗**である。全房ではない。**
> 📄 🔴 **同じ行の次の行は「**60% new 3 year air dried French oak barrels, 40% one year old barrels**」——
> **新樽 60%**。ニュートラル樽中心ではない。**
> 🔴 **サイト全文とテクニカルシート全文への機械検索：`neutral` **0 件**／`whole cluster` **1 件**（それは
> Chardonnay の「**Whole cluster pressed**」＝全房**圧搾**であって発酵ではない）／`destem` **2 件**（いずれも Pinot の技術資料）。**
> → 🔴 **canonical の 2 つの断定は、いずれも生産者一次資料によって否定される。** → §Canonical Conflict ④
> 🔍 🔴 **同様に `kistler-vine-hill` の「**Old Wente Clone を中心に植樹**」——蔵の全資料に `Wente` は **0 件**である。
> 蔵は自らのシャルドネのクローンを「**one heritage clone**」「**Its parent material was imported from Burgundy in the early part of
> the 20th century**」としか書かず、名前を出していない。**
>
> ⚠️ 🔴 **`CDX-30` の検証結果 —— 本件では Darioush 型の隠しレイヤーは**存在しなかった**。**
> 🔴 **取得した技術資料 PDF **4 件すべて**について、①`pdftotext -layout` によるテキスト抽出 ②150 dpi（ラベル部は 600 dpi）での
> 可視面レンダリング目視 を両方行い、見出し・組成・樽・アルコール・瓶詰日・テイスティングノートのすべてが一致することを確認した。
> 別ワインのデータ層は 0 件である。**
> 🔴 **Roumier 型（記載ヴィンテージとボトル写真の年がずれる）についても検証した ——
> 2009 Les Noisetiers のラベルには `2009` が刷られており、シートの `2009` と一致する。**
> → 🔴 **`CDX-30` は base rate ではない。Joseph Phelps に続く 2 例目のクリーンな反証例として記録する。**
>
> 🔴 **登録簿の照合 —— Fish Friendly Farming は**真の不在**（陽性対照つき）。Joseph Phelps の完全な裏返しである。**
> 🏛 🔴 **FFF 公認農場名簿の該当 5 流域（Russian River Valley / Sebastopol / Lower Russian River / Santa Rosa-Cotati / Sonoma Creek）を
> 全取得し、`kistler` は **0 件**。**
> 🔴 **陽性対照：同 5 頁は Sebastopol 72 件・Sonoma Creek 44 件・Santa Rosa-Cotati 28 件・RRV 25 件の農場を ABC 順に完全に返す
> （`Winery:` の記載も Sebastopol で 26 件・Sonoma Creek で 30 件ある）。到達失敗ではない。**
> 🔴 **蔵の側も `organic` **0 件**／`biodynamic` **0 件**／`sustainab*` **0 件**／`certif*` **0 件**／`cover crop` **0 件**（サイト全 955,039 バイト実測）。**
> → 🔴 **本書は農法認証について、どちらの方向にも主張しない。** → §Farming
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Kistler`**（2 行とも） |
| **Canonical Name** | 🔍 **`Kistler Vineyards`**（3 レコードとも） |
| 🔴 **canonical の生産者名は実在するか（`CDX-40` チェック）** | ✅ 🔴 **実在する。5 経路で一致した。**<br>✅ **① 全頁の `<title>`：`Kistler Vineyards - A Single Clone Chardonnay House`**<br>✅ **② 全頁フッターの著作権表示：`© 2026 Kistler Vineyards`**<br>✅ **③ サイト設定 JSON の `company_name`：`Kistler Vineyards`**<br>📄 **④ 技術資料 PDF のレターヘッド：`Kistler Vineyards`（スクリプト体・600 dpi 実読、2004 / 2008 の 2 件）**<br>📄 **⑤ 技術資料の本文：「**The 2009 **Kistler Vineyards** Les Noisetiers Chardonnay**」「**The 2009 **Kistler Vineyards** Russian River Pinot Noir**」**<br>→ 🔴 **Batch 17 で 6 生産者中 3 件が「証拠経路の無い canonical 生産者名」を持っていたのに対し、本件は**完全に裏づけられる**。1 件は捏造だった Batch 17 とは対照的である** |
| 🔴 **ラベル上のブランド名** | 📄 ✅ 🔴 **`Kistler` のみ。**600 dpi 実読：`Les Noisetiers` のフロントラベルは `Kistler`（スクリプト体・最大）／`Sonoma Coast`／`Les Noisetiers`／`2009` の 4 要素<br>🔴 **`VINEYARDS` はフロントラベルに刷られていない。**🔴 **すなわち OBP の印字 `Kistler` は**ラベルの逐語**であり、canonical の `Kistler Vineyards` は**法人・レターヘッドの名**である。両方正しく、層が違う** |
| 🔴 **法人名** | ⚠️ 🔴 **公的登録簿から確定できていない。**<br>⚠️ **California Secretary of State（`bizfileonline.sos.ca.gov`）は Incapsula の HTTP `403`、TTB Public COLA Registry は bot チャレンジ（`bobcmn` スクリプト）、CA ABC の照会経路は `404`。🔒 **いずれも回避を試みていない**（`CDX-46` が 3 経路とも再現した）<br>⚠️ 🔴 **蔵のサイトも法人名を出さない。**`/terms/` は主語を `our company` としか書かず、社名の記載が無い<br>⚠️ 🔴 **さらにサイト設定 JSON の `legal_entity` の値は **`COMPANY NAME LLC`**、`company_email` は **`info@companyname.com`** ——EC テンプレートの**未設定の既定値**がそのまま残っている。これは法人名の情報ではない**<br>⚠️ 🔴 **`/terms/` は準拠管轄を「**the courts located in **Napa County**, in the State of California**」と書くが、蔵は **Sonoma 郡**にある。テンプレート由来の齟齬とみられる。法人所在の証拠として使えない** |
| 🔴 **所在（現在・訪問者向け）** | ✅ 🔴 **`7095 Trenton Healdsburg Road, Forestville, CA 95436`（Trenton Roadhouse）／`707-657-7665` ／ `reservations@kistlervineyards.com` ／ 一般問い合わせ `info@kistlervineyards.com`**（`/contact/`） |
| 🔴 **所在（醸造所・技術資料のフッター）** | 📄 🔴 **`4707 Vine Hill Road . Sebastopol . CA 95472` ／ `Phone 707-823-5603` ／ `Fax 707-823-6709`**<br>🔴 **取得した技術資料 4 件すべてのフッターが同一。**✅ 🔴 **そしてこの電話番号は現在のサイト設定 JSON の `company_phone`（`7078235603`）と**完全一致**する。旧資料と現行サイトが独立に一致した**<br>✅ **蔵は `Vine Hill Vineyard` を「**The vineyard that surrounds the winery just north of the small town of Graton**」と書く。ワイナリーは Vine Hill Vineyard の中にある** |
| 🔴 **創業** | ✅ 🔴 **`1978` 年。**「**In 1978 Kistler was founded on the notion that compelling wines of site should be made in California.**」<br>✅ 🔴 **創業者は 2 名 ——`Steve Kistler` と `Mark Bixler`。**「**Steve Kistler and Mark Bixler believed that remarkable and charactered Chardonnays of site could in fact be grown and produced in California. It was a notion ahead of its time.**」<br>✅ **`/visit/` は「**Our **forty-eight-year** story at Kistler**」と書く。1978 ＋ 48 ＝ 2026 で整合する** |
| 🔴 **創業者のその後** | ✅ 🔴 **`Steve Kistler` は **2017 年末に退任**（「**Steve retired from Kistler Vineyards at the end of 2017.**」）**<br>✅ 🔴 **`Mark Bixler` は **2017 年秋に逝去**（「**Mark Bixler passed away in the fall of 2017.**」）**<br>🔴 **創業者 2 名が同じ 2017 年に蔵を離れている** |
| 🔴 **現在の責任者** | ✅ 🔴 **`Jason Kesner` — **`President-Winemaker, Kistler Vineyards`**。**<br>✅ **2000 年春から Hudson Vineyard の栽培者として蔵と関係を持ち（「**I began growing the fruit at Hudson Vineyards for the Kistler bottling**」）、**2008 年秋**に Steve のもとでセラーに入った（「**A wine thief passed from Steve to Jason in the fall of 2008.**」）**<br>✅ **蔵は「**Jason Kesner joined Steve in the cellar in 2008 in order to begin to lay the groundwork for the next forty years.**」と書く** |
| 🔴 **所有** | ✅ 🔴 **`Bill Price`。**逐語：「**Bill Price, longtime owner of Durell Vineyards purchased an **interest** in Kistler Vineyards from Steve in **2008**.**」<br>⚠️ 🔴 **蔵が書くのは「**an interest**（持分）」であって「全株式」ではない。現在の持分比率・支配権の所在を蔵は公表していない**<br>⚠️ 🔴 **公的登録簿による確認はできていない（CA SOS 403）**<br>🔴 **なお `Durell Vineyard` は Kistler の単一畑キュヴェの 1 つでもある。すなわち**畑の所有者が蔵の持分保有者でもある**という構造である** |
| ✅ **従業員** | ✅ 🔴 **蔵はトップ頁の第 1 文でこう名乗る ——「**We have **forty-nine winemakers**.**」**<br>✅ **「**Since the beginning we've been **farmers first**.**」** |
| 🔍 **canonical id** | 🔍 🔴 **3 件 ——`kistler-sonoma-coast-pn`（`Sonoma Coast Pinot Noir`）／`kistler-les-noisetiers`（`Les Noisetiers Chardonnay`）／`kistler-vine-hill`（`Vine Hill Vineyard Chardonnay`）。**🔴 **3 件とも `vintage: "—"`**<br>🔍 **`producer` 完全一致 3 件、レコード全文の部分一致（`kistler`）4 件（＋`hirsch-san-andreas-fault` の本文中の言及 1 件）。過少でも過大でもない** |
| 🏛 **ドメイン** | 🏛 **`KISTLERVINEYARDS.COM` — Verisign RDAP：登録 `1999-03-08`／満了 `2027-03-08`／最終更新 `2023-10-12`。27 年の継続登録**<br>🏛 🔴 **`KISTLERWINE.COM` — 登録 `2021-03-06`／満了 `2027-03-06`。**🔴 **2004 年の技術資料のフッターにあるメール `mfbixler@kistlerwine.com` の旧ドメイン。現在の登録は 2021 年であり、蔵が再取得したのか第三者なのかは未確認**<br>🏛 **`KISTLERWINES.COM` / `KISTLERVINEYARD.COM`（単数形）は RDAP `404`（.com に未登録）。1 文字トラップ・なりすまし用の類似ドメインは検出されなかった**<br>⚠️ **`KISTLER.COM`（登録 `1995-04-29`）は実在するが、Kistler Vineyards との関係を示す根拠は無く、本調査では一切参照していない** |

---

## Overview

✅ **アメリカ、カリフォルニア州ソノマ郡。1978 年に `Steve Kistler` と `Mark Bixler` が創業した、
シャルドネとピノ・ノワールだけの蔵である。**

✅ 🔴 **蔵の自己規定は `<title>` にそのまま入っている ——`Kistler Vineyards - **A Single Clone Chardonnay House**`。**
✅ **「**Kistler is proudly California Chardonnay and Pinot Noir.**」**
✅ **「**Old world reverence applied to new world sites.**」**

### 🔴 蔵の核心的な主張 —— クローンが 1 つしかない

✅ 🔴 **「**Since the mid 1980's we've planted **one heritage clone** across **all** of our Chardonnay vineyards.
An unparalleled approach in the new world.**」**
✅ **そのクローンについて蔵が書くこと：「**Its parent material was imported from **Burgundy** in the early part of the 20th century.
Its long history in California means that it has been selected for and by California farmers and winemakers over decades …
low yields, small berries, great concentration in the fruit and its distinct ability to retain its natural acidity during the ripening process.**」**
⚠️ 🔴 **蔵はこのクローンに**名前を与えていない**。サイト全 955,039 バイトに `Wente` は **0 件**である。**
→ 🔴 **canonical の「Old Wente Clone」は生産者資料で裏づけられない。** → §Canonical Conflict ④

✅ 🔴 **ピノ・ノワールは 2 クローン。**「**Two heritage clones inform all of our Pinot Noir Vineyards.
We've been propagating these two selections for the last twenty-five years.**」
✅ **2012 年の蔵の記述（Internet Archive）：「**two small clustered low yielding clones that were imported from a
**Grand Cru vineyard in Burgundy** which we began propagating over 20 years ago**」**

### 🔴 製品体系（✅ `/wines/` の実装と `/press/` 137 件の機械列挙から確定）

| 階層 | 中身 | 位置づけ |
|---|---|---|
| ✅ 🔴 **単一畑シャルドネ 12 種** | ✅ **Durell Vineyard ／ Dutton Ranch ／ Hudson Vineyard ／ Hyde Vineyard ／ Kistler Vineyard ／ Kistler Vineyard Cuvée Cathleen ／ Laguna Ridge Vineyard ／ McCrea Vineyard ／ Stone Flat Vineyard ／ Trenton Roadhouse Vineyard ／ Vine Hill Vineyard ／ Stock Ranch** | 🔴 **蔵の主体。**「**Our **twelve** Single Vineyard Chardonnays**」と自ら数える |
| ✅ 🔴 **単一畑ピノ・ノワール 2 種** | ✅ **Laguna Ridge Vineyard ／ Silver Belt Vineyard（`Cuvée Natalie`）** | 🔴 **「**and **two** Single Vineyard Pinot Noirs**」** |
| 📄 🔴 **アペラシオン級（＝レストラン向け）** | 📄 🔴 **`Les Noisetiers` Sonoma Coast Chardonnay ／ `Russian River Valley` Pinot Noir** | 🔴 🔴 **OBP の 2 行はここ。**🔴 **現行サイトに掲載が無い。蔵自身が「レストラン向け」と書いた別チャネルである** |

✅ 🔴 **蔵は「**We farm **seventeen vineyards** across **five appellations****」と書き、
「**From Carneros to Sonoma Valley, to the Russian River Valley and Sonoma Coast**」と 4 つを名指しする
（`/wines/` は `Sonoma Mountain` を含めた 5 つ目を press のスラッグで示す）。**
⚠️ 🔴 **`/wines/` の導入文は「**One heritage Californian selection of Chardonnay planted across **fifteen** vineyards**」と書き、
トップ頁は「**seventeen vineyards**」と書く。**🔴 **17（全体）と 15（シャルドネ）で読めば矛盾しないが、蔵は明示していない。**

🔍 **THÉSEUS における状態は「2 行に対して 3 レコード、ただしどのレコードも当該 2 行に対応していない」。**

---

## History

⚠️ **前置き。蔵は年表頁を持たない。以下はトップ頁・`/wines/` の各畑頁・`/visit/`・
および Internet Archive 経由で取得した蔵自身の旧頁・旧技術資料の記述だけで構成する。
空白を第三者の記述で埋めることはしない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **1978** | 🔴 **`Steve Kistler` と `Mark Bixler` が創業。**「**compelling wines of site should be made in California**」という信念にもとづく | ✅ **トップ頁** |
| 🔴 **1978 年頃〜** | 🔴 **栽培農家との関係が始まる。**「**Connections with our growers go back to our beginnings in the **late 1970's**, the youngest of those relationships are **over thirty years old** at this point.**」 | ✅ **トップ頁** |
| 🔴 **1980 年代半ば** | 🔴 **単一クローン方針の開始。**「**Since the **mid 1980's** we've planted one heritage clone across all of our Chardonnay vineyards.**」 | ✅ **トップ頁** |
| 🔴 **1986** | 🔴 **`Kistler Vineyard`（Mayacamas 山地・標高約 1,800 ft）と `Durell Vineyard` の初瓶詰。**「**Bottled since 1986**」 | ✅ **`/wine/kistler-vineyard` `/wine/durrell-vineyard`** |
| **1988** | **`McCrea Vineyard`。**🔴 **蔵の記述は「**Athearn **Estate-Bottled** since 1988**」** | ✅ **`/wine/mccrea-vineyard`** |
| **1989** | **Kistler Vineyard の特定区画を植栽（のちの `Cuvée Cathleen`）** | ✅ **`/wine/kistler-vineyard-cuvee-cathleen`** |
| **1991** | **`Vine Hill Vineyard` 初瓶詰** | ✅ **`/wine/vine-hill-vineyard`** |
| **1994** | **`Hudson Vineyard`（Block E）・`Hyde Vineyard` 初瓶詰。`Trenton Roadhouse` は生産開始** | ✅ **各畑頁** |
| 🏛 **1999-03-08** | 🏛 **`KISTLERVINEYARDS.COM` 登録** | 🏛 **Verisign RDAP** |
| **1998** | **`Kistler Vineyard Cuvée Cathleen` 初瓶詰** | ✅ **`/wine/kistler-vineyard-cuvee-cathleen`** |
| **2000 春** | **`Jason Kesner` が Hudson Vineyard の栽培者として Kistler 向けの果実を作り始める** | ✅ **トップ頁（本人の言葉）** |
| **2002** | **`Stone Flat Vineyard` 初瓶詰** | ✅ **`/wine/stone-flat-vineyard`** |
| 📄 🔴 **2004** | 📄 🔴 **`Les Noisetiers` の技術資料が現存する最古の年。**畑は `Vine Hill / Dutton Ranch / Durell / Kistler Vineyard` の 4 つ。連絡先は `mfbixler@kistlerwine.com` | 📄 **`/trade/04LesNoisetiers.pdf`（作成 2005-11-23）** |
| **2006** | **`Laguna Ridge` が Pinot Noir の source に（🔴 当時のラベルは `Kistler Vineyard` 名義）／`Silver Belt` が `Cuvée Natalie` の source に** | ✅ **`/wine/laguna-ridge-vineyard-pinot-noir` `/wine/silver-belt-vineyard`** |
| 🔴 **2008** | 🔴 **`Bill Price`（Durell Vineyard の長年のオーナー）が Steve から Kistler Vineyards の**持分**を取得** | ✅ **トップ頁** |
| 🔴 **2008 秋** | 🔴 **`Jason Kesner` がセラーに入る。**「**A wine thief passed from Steve to Jason in the fall of 2008.**」 | ✅ **トップ頁** |
| 📄 **2009 / 2010** | 📄 **`Trenton Roadhouse` が単一畑指定に（`vineyard designate since 2009`）／2009 年 Les Noisetiers は `2010-11-11` 瓶詰・2011 年 3 月リリース** | ✅ 📄 **`/wine/trenton-roadhouse-vineyard` ／ 2009 年技術資料** |
| 📄 🔴 **2010–2011** | 📄 🔴 **蔵の `/trade/` に `Les Noisetiers`（Sonoma Coast）と `Russian River Valley Pinot Noir` の技術資料が並んでいた最後の時期** | 📄 **Internet Archive CDX（`2011-10-30` 収集）** |
| ⚠️ 🔴 **2012–2013 頃** | ⚠️ 🔴 **サイト上の製品構成が**単一畑のみ**になる。**2012 年の Pinot Noir 頁は 4 本すべて単一畑、2013 年の Sonoma Coast 頁も Chardonnay 3 畑のみで、アペラシオン級の記載が消えている | 📄 **Internet Archive（`2012-07-07` / `2013-06-25`）** |
| **2015** | **`Laguna Ridge Vineyard` の Chardonnay 初瓶詰（同一畑から白・赤を出す唯一の例）** | ✅ **`/wine/laguna-ridge-vineyard-chardonnay`** |
| 🔴 **2017 秋** | 🔴 **`Mark Bixler` 逝去** | ✅ **トップ頁** |
| 🔴 **2017 年末** | 🔴 **`Steve Kistler` 退任** | ✅ **トップ頁** |
| ✅ **2013–2024** | ✅ 🔴 **`/press/` にリリース頁 **137 件**（年別：2013 が 10、2014 が 10、2015–2018 が各 11、2019 が 13、2020 が 12、2021 が 13、2022 が 14、2023 が 14、**2024 が 7**）。**🔴 **137 件のうち `Les Noisetiers` も `Russian River Valley Pinot Noir` も **0 件**である** | ✅ **`/press/`（機械列挙）** |
| **2026** | **`/visit/` が「**Our **forty-eight-year** story**」と書く。Trenton Roadhouse で予約制のテイスティングを運営（$150–$250/人）。夏季は Shelter Island（Pridwin Hotel）に出張** | ✅ **`/visit/`** |

⚠️ 🔴 **蔵が年を書いていないこと：**Les Noisetiers と Russian River Valley Pinot Noir の初年と（もしあれば）終了年、
Bill Price の持分比率と取得後の変動、Occidental Station / Bodega Headlands の各畑が製品ラインから外れた年、
`Stock Ranch` の初瓶詰年（畑頁に `Bottled since` の記載が無い唯一の畑）。

---

## Location

| | |
|---|---|
| **Country** | **United States**（California） |
| **Region** | **Sonoma County**（🔍 canonical の USA 79 件はすべて `region = 'California'`。昇格時はこの慣行に従うことになる） |
| 🔴 **醸造所** | 📄 🔴 **`4707 Vine Hill Road, Sebastopol, CA 95472`**（技術資料 4 件のフッター・電話が現行サイト設定と一致）<br>✅ **`Vine Hill Vineyard` の中にある（「the vineyard that surrounds the winery just north of the small town of Graton」）** |
| 🔴 **来客施設** | ✅ **`Trenton Roadhouse` — `7095 Trenton Healdsburg Road, Forestville, CA 95436`。**✅ **「**Located at the southern end of the **Russian River Valley** near where the river heads west to the sea.**」** |
| 🔴 **ラベル上の産地表示（OBP 行 1 の本体）** | 📄 ✅ 🔴 **`Sonoma Coast`。**600 dpi 実読済（2009 年のボトル画像） |
| 🏛 **その AVA の法源** | 🏛 🔴 **`Sonoma Coast` は 27 CFR **§9.116**。`Russian River Valley` は 27 CFR **§9.66**。**<br>🔴 **eCFR title-27 の structure API（`2026-08-01` 版）から Part 9 の **288 セクション**を機械列挙して同定した**（頭から数えたのではなく API が返す構造木を走査した。Batch 17 の 288 件と一致する）<br>🔴 ⚠️ **本ブリーフは条番号を提示していないが、仮に提示されていても採用しない方針で自ら列挙した（`D-2026-08-05-13` 系の verify-not-inherit）** |

### 🔴 蔵が公表する畑（✅ `/wines/` の 14 頁を全取得して逐語で確定）

| 畑 | 蔵が書く AVA / 位置 | 蔵が書く土壌 | 初瓶詰 | 品種 |
|---|---|---|---|---|
| **Kistler Vineyard** | ✅ **Mayacama 山地西縁・標高 `just shy of 1800 feet`** | ✅ **深い赤色火山性土壌。**🔴 **`dry farmed`（サイト唯一の農法記述）** | **1986** | **Chardonnay** |
| **Kistler Vineyard Cuvée Cathleen** | ✅ **同畑の 1 区画のみ（午後の陽を受ける斜面）** | ✅ **赤色火山性土壌を割って走る破砕シェールの隆起** | **1998**（植栽 1989） | **Chardonnay** |
| **Durell Vineyard** | ✅ **Sonoma Valley 南端、Sonoma Coast と Carneros が接する地点** | ✅ **石脈が横断する海成ローム** | **1986** | **Chardonnay** |
| **Stone Flat Vineyard** | ✅ **Durell の区画の真向かい（同一サイト・別台木）** | ✅ **玉石を含む海成ローム** | **2002** | **Chardonnay** |
| **McCrea Vineyard** | ✅ **Sonoma Mountain 東斜面のベンチ** | ⚠️ 🔴 **蔵の**同じ頁**が 2 通り書く ——見出しは「**Sonoma volcanics and **silica****」、本文は「**Sonoma volcanics and **limestone****」** | **1988** | **Chardonnay** |
| **Hudson Vineyard** | ✅ **Napa 郡南西部（`Block E`）** | ✅ **火山性土壌と海成堆積土が地表で混じる稀な組合せ** | **1994** | **Chardonnay** |
| **Hyde Vineyard** | ✅ **Carneros 中心部** | ✅ **斜面を上るにつれ痩せる海成ローム** | **1994** | **Chardonnay** |
| 🔴 **Vine Hill Vineyard** | ✅ 🔴 **Graton 北のワイナリー周囲（Russian River Valley）** | ✅ **Goldridge 系の純砂サブセット** | **1991** | **Chardonnay** |
| **Dutton Ranch** | ✅ **Russian River Valley**（press スラッグ `dutton-ranch-chardonnay-russian-river-valley`） | ✅ **Goldridge** | — | **Chardonnay** |
| **Trenton Roadhouse Vineyard** | ✅ **Russian River Valley・南向き丘頂** | ✅ **Goldridge。**「**the finest grained sand of any of those sites**」 | **1994**（畑指定 2009） | **Chardonnay** |
| 🔴 **Laguna Ridge Vineyard** | ✅ 🔴 **Russian River Valley。**「**This ridge-top vineyard looks to the coast in one direction and the Russian River Valley in the other.**」 | ✅ **砂岩層・粒状堆積物・珪化木の破片** | **2015**（Chard）／**2006**（PN） | 🔴 **Chardonnay ＋ Pinot Noir（唯一の両方）** |
| 🔴 **Silver Belt Vineyard** | ✅ 🔴 **Russian River Valley**（press スラッグ `silver-belt-vineyard-cuvee-natalie-pinot-noir-russian-river-valley`） | ✅ **礫を含む酸化鉄由来の古い隆起土壌** | **2006** | 🔴 **Pinot Noir（`Cuvée Natalie`）** |
| **Stock Ranch** | ✅ **Sonoma Coast**（press スラッグ `stock-ranch-chardonnay-sonoma-coast`）。「**two ridges in from the coast in western Sonoma County**」 | ✅ **西側の深い Goldridge 砂質ローム** | ⚠️ **記載なし** | **Chardonnay** |

📄 🔴 **2004 年の `Les Noisetiers` に入っていた畑（蔵の技術資料の逐語）：
`Vine Hill Vineyard`・`Dutton Ranch`・`Durell Vineyard`・`Kistler Vineyard` の 4 つ。**
📄 🔴 **2009 年の記述はより抽象化されている ——「**a combination of specific lots from within some of those same vineyards
located in **far western Sonoma County****」。**畑名は挙げていない。**

### 🔴🔴 本節の核心 —— `Sonoma Coast` と `Russian River Valley` は重なる。だから蔵は上位を選べる

🏛 🔴 **`Sonoma Coast`（§9.116）と `Russian River Valley`（§9.66）は、ソノマ郡内で重なりを持つ AVA である。**
🏛 🔴 **27 CFR **§4.25(e)(3)(ii)** は AVA 表示に「**Not less than 85 percent of the wine is derived from grapes grown within the
boundaries of the viticultural area.**」を課す。**
🏛 🔴 **さらに **§4.25(e)(4)**（Overlap viticultural area appellations）は「**An appellation of origin comprised of more than one
viticultural area may be used in the case of **overlapping viticultural areas** if not less than 85 percent of the volume of the wine
is derived from grapes grown in the overlapping area.**」と、重なりの扱いを明示的に定めている。**

🔴 **2004 年の `Les Noisetiers` の 4 畑のうち、`Vine Hill` と `Dutton Ranch` は蔵自身が Russian River Valley 側に置く畑であり、
`Durell` は Sonoma Valley 南端、`Kistler Vineyard` は Mayacamas 山地である。**
→ 🔴 **この構成では `Russian River Valley` を名乗ることは **85% 基準を満たさない**。
`Sonoma Coast` という上位・広域の AVA を選ぶことが、法的に必要な選択だったと読める。**
→ 🔴 **すなわちラベルの `Sonoma Coast` は「広く名乗った」のではなく「そう名乗るしかなかった」可能性が高い。**
⚠️ 🔴 **ただし本書はこれを**推論として明示**する。蔵は理由を書いていない。**
→ 🔴 **そして OBP の `Russian River Valley Chardonnay` という記述は、この構造と正面から衝突する。** → §Canonical Conflict ②

### 🔴 canonical の `subregion` の来歴（Batch 9 の attribute-provenance テスト）

| canonical レコード | `subregion` | 生産者資料による裏づけ | 判定 |
|---|---|---|---|
| **`kistler-les-noisetiers`** | **`Sonoma Coast`** | 📄 ✅ 🔴 **ラベル実読（`Sonoma Coast`）＋ 技術資料 2 件の見出し（2004 / 2009）** | ✅ 🔴 **裏づけあり。canonical が正しい** |
| **`kistler-vine-hill`** | **`Russian River Valley — Vine Hill Vineyard`** | ✅ 🔴 **蔵の press スラッグ `2019-vine-hill-vineyard-chardonnay-russian-river-valley`（蔵自身が付けた URL）** | ✅ **裏づけあり** |
| 🔴 **`kistler-sonoma-coast-pn`** | 🔴 **`Sonoma Coast`** | 🔴 🔴 **そもそも**このワイン自体**の証拠が 0 件。したがって `subregion` の当否は評価できない** | 🔴 **来歴なし** → §Canonical Conflict ③ |

❓ **公式に無い**: 各畑の面積・標高（Kistler Vineyard の 1,800 ft を除く）・樹齢（Kistler Vineyard の「Forty-six year old」を除く）・
植栽密度・台木（Stone Flat が Durell と違うという記述のみ）・収量、17 畑の全リスト（名前が取れたのは 13）、
自社所有畑と契約畑の別（蔵は「we plant in partnership with our growers instead of buying fruit」と書くが、どの畑がどちらかは書かない）。

---

## Farming

### ✅ 蔵が自分で書いていること（**抽象的だが独特**）

🔴 **蔵のサイト全 955,039 バイト（21 頁）と技術資料 4 件を機械検索した結果：**

| 語 | サイト | 技術資料 |
|---|---|---|
| 🔴 **`organic`** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **`biodynamic`** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **`sustainab*`** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **`certif*`** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **`Fish Friendly`** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **`cover crop`** | 🔴 **0 件** | 🔴 **0 件** |
| 🔴 **`CCOF` / `Sonoma County Winegrowers`** | 🔴 **0 件** | 🔴 **0 件** |
| **`dry farm`** | 🔴 **3 件**（すべて `Kistler Vineyard` の記述） | **0 件** |

🔴 **すなわちこの蔵は、農法について**認証の語彙を 1 つも使わない**。**
✅ **代わりに蔵が書くのは次のような文である ——**
✅ **「**Since the beginning we've been **farmers first**. Because of the plant material we use, because of the sites we've chosen,
because of our farming, the fruit can and will reach a perfect balance where it is the **only ingredient** needed to make
remarkable, delicious wines.**」**
✅ **「**Our goal for nearly fifty years has been to **lessen our imprint** on every vineyard we work with and the wines that result.**」**
✅ **「**This is a profoundly difficult process, as Chardonnay and Pinot Noir are the varietals **most easily marked by
heavy-handed farming** and the hand of the maker.**」**

✅ 🔴 **栽培農家との関係について（本節で最も具体的な記述）：**
✅ **「**We **plant in partnership with our growers instead of buying fruit**. It's an altogether different type of relationship,
rooted in decades of working together … Together we select the best soils and **propagate the same heritage selections of
plant material** that we work with in our own vineyards, **on our grower's land** with the long-term fully in view.**」**
✅ **「**Connections with our growers go back to our beginnings in the late 1970's, the youngest of those relationships are
**over thirty years old** at this point.**」**
→ 🔴 **これは「買いブドウではない」という主張である。ただし §4.26 の `Estate bottled` / `Controlled by` に対応する
法的な語は**一切使っていない**（`Estate-Bottled` の語は McCrea Vineyard の 1 件のみ、後述）。**

✅ 🔴 **収穫：**「**We harvest our fruit **in the cool of the night**, stealing every cluster away from the vines under the cover of
darkness when the fruit is at its freshest and brightest … The fruit is in a different physiological state at **three in the morning**
than it is at mid-day, very different.**」

### 🏛 🔴 公的名簿による照合（**陽性対照つき**）

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Fish Friendly Farming 公認農場名簿**<br>`fishfriendlyfarming.org/watersheds-farms/north-coast/…` | 🔴 **`robots.txt` は `/watersheds-farms/` を許可（`Crawl-delay: 10` のみ。本調査は 10 秒間隔を遵守した）**<br>🔴 **蔵の畑が属する 5 流域を全取得：`Russian River Valley` / `Sebastopol` / `Lower Russian River` / `Santa Rosa-Cotati Area` / `Sonoma Creek`**<br>🔴 🔴 **`kistler` は **5 頁すべてで 0 件**である**<br>🔴 **陽性対照：同 5 頁は農場名を ABC 順に完全に返す（Sebastopol **72 件**・Sonoma Creek **44 件**・Santa Rosa-Cotati **28 件**・Russian River Valley **25 件**・Lower Russian River **5 件**）。`Winery:` の欄も Sebastopol で 26 件、Sonoma Creek で 30 件が埋まっている。**→ 🔴 **到達失敗ではない。真の不在である**<br>🔴 **Batch 17 Joseph Phelps は同じ名簿に畑 7 件が載っていた。本件は完全な裏返しであり、しかも**蔵の沈黙と名簿の沈黙が一致する**（Darioush 型の食い違いは起きていない）** |
| 🏛 ⚠️ **USDA Organic INTEGRITY** | ⚠️ 🔴 **判定不能。**`organic.ams.usda.gov/integrity/` は検索 UI・API 経路とも **JavaScript のシェル HTML**（約 9.5 KB）しか返さず、`api/operations` `api/Operations/Search` `Search/OperationSearch` の 3 経路すべてが `text/html` を返す<br>🔴 **Bergström 先例に従い、**JS シェルは証明された不在ではない**。本書は「Kistler はオーガニック認証を持たない」とは**言わない**。「登録簿を読めていない」だけである** |
| 🏛 ⚠️ **CCOF 会員名簿** | ⚠️ 🔴 **判定不能。**`ccof.org/resources/member-directory/` は Gravity Forms の **POST 検索**であり、GET での列挙ができない。サイト内検索（`?s=`）は陽性対照（`bonterra`）でも結果件数を機械判定できる形で返さなかった<br>🔒 **フォーム送信は行っていない。**→ **陽性対照を取れていないため、本書は CCOF について**いかなる結論も述べない** |
| 🏛 ⚠️ **California Secretary of State** | ⚠️ 🔴 **到達不能。**`bizfileonline.sos.ca.gov/api/Records/businesssearch` は Incapsula により HTTP `403`。🔒 **回避していない**（Batch 16 Darioush・Batch 17 Joseph Phelps と同一の挙動が 3 度目の再現） |
| 🏛 ⚠️ **TTB Public COLA Registry** | ⚠️ 🔴 **取得できなかった。**`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do` は HTTP 200 を返すが、中身は **bot チャレンジ**（`window["bobcmn"]` を含む Imperva 系スクリプト）である。🔒 **回避は一切行っていない**<br>🔴 **したがって本書は「COLA が無い」とは**一切言わない**。「取得できていない」だけである** |
| 🏛 ⚠️ **California ABC** | ⚠️ **`abc.ca.gov` のライセンス照会経路は `404`。ライセンス番号・名義は未取得** |

### 🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **言ってよい：**
**「この蔵は農法の話を、認証ではなく**植物材料と時間**の話としてします。1980 年代半ばから、シャルドネはすべての畑で
**1 つのクローン**しか植えていません。ピノは 2 つです。栽培農家からブドウを買うのではなく、農家の土地に自分たちと同じ
苗を一緒に植える、という関わり方をしていて、いちばん新しい関係でも 30 年以上だと書いています。
収穫は全部**夜**です ——『午前 3 時の果実は昼の果実とはまるで別の生理状態にある』と。」**

🔴 **言わない：**
**「オーガニックです」「ビオディナミです」「サステナブル認証です」——蔵はこれらの語を **1 度も**書いていない（実測 0 件）。**
**「フィッシュ・フレンドリー・ファーミング認証です」——公的名簿に 0 件（陽性対照つき）。**
⚠️ **「認証を持っていません」とも**断定しない**。USDA INTEGRITY と CCOF は本調査で読めていない。**

❓ **公式に無い**: 被覆作物・堆肥・耕起・灌漑・害虫管理の具体、`dry farmed` が Kistler Vineyard 以外にも及ぶか、
自社所有畑と grower 畑の別、収量、認証の有無そのもの。

---

## Winemaking

### 🔴 ✅ 蔵が全体について書いていること（現行サイト）

| 項目 | 蔵の逐語 |
|---|---|
| 🔴 **シャルドネの発酵場所** | ✅ 🔴 **「**All of our Chardonnays are fermented in our **subterranean barrel chais**, where the **native yeast** and various **biological patinas** rule the ecology.**」** |
| 🔴 **樽** | ✅ 🔴 **「**Hand stacked **french cooperage** that we purchase **as wood** and have **air dry aged in St. Romain** where it is crafted into barrels **three years later**, houses all of the wines.**」**<br>🔴 **樽材を木の状態で買い、ブルゴーニュの St. Romain で 3 年間気乾させてから樽にする、という調達である。樽業者名は公表していない** |
| 🔴 **樽の並べ方** | ✅ **「**There's no leeway for even a single barrel being a quarter inch out of line in our fermentation rooms.**」** |
| 🔴 **ピノの発酵** | ✅ 🔴 **「**Each Pinot Noir fermentation is manually watched over, **twenty-four hours per day**.**」**<br>✅ **「**Our fermentations are conducted **solely with native yeasts**, at **moderately cool temperatures** and with **little to no machination of the fruit**.**」** |
| **哲学** | ✅ **「**Our entire process is designed to enhance the characters of the individual sites, relative to one another, to **peel back further layers** as opposed to leaving our mark on the wine.**」** |

### 🔴 📄 OBP 2 本の per-vintage データ（**蔵の技術資料をテキスト抽出と可視面レンダリングの両方で実読**）

⚠️ 🔴 **重大な但し書き：以下は **2004 / 2008 / 2009 年**の資料である。OBP は **2024 / 2023** 年である。
本書はこれらを「同じ造りが続いている」証拠として使わない。「この蔵がこの 2 本をどう造っていたか」の記録である。**

| 項目 | 📄 **2009 Les Noisetiers Sonoma Coast Chardonnay** | 📄 **2009 Russian River Valley Pinot Noir**（＋2008） |
|---|---|---|
| 🔴 **取得元** | 📄 **`/trade/2009 Les Nois Sonoma Coast Tech Sheet.pdf`（111,431 B・1 頁・PDF 作成 `2011-06-03`）** | 📄 **`/trade/2009 Russian River Valley Pinot Noir tech Sheet.pdf`（92,468 B・PDF 作成 `2011-06-03`）／`/trade/2008 Russian River Valley Pinot Noir Fact Sheet.pdf`（119,639 B・作成 `2010-06-14`）** |
| 🔴 **品種** | 📄 **`100% Chardonnay`** | 📄 **`100% Pinot Noir`** |
| 🔴 **搾汁 / 破砕** | 📄 🔴 **`Whole cluster pressed`（全房**圧搾**）** | 📄 🔴 **`Fermented in open top fermenters, **destemmed fruit`（開放槽・**除梗**）** |
| 🔴 **酵母** | 📄 **`100% indigenous yeast fermentation in barrel`（樽内・野生酵母）** | ⚠️ **技術資料に記載なし**（現行サイトは `solely with native yeasts` と書く） |
| 🔴 **マロラクティック** | 📄 **`100% malolactic fermentation in barrel`** | ⚠️ **記載なし** |
| 🔴 **樽** | 📄 🔴 **`10 months in **30% new French oak** barrels, 70% one year old barrels`** | 📄 🔴 **`**60% new** 3 year air dried French oak barrels, 40% one year old barrels` ／ `Barrel Aged **14 months**`** |
| 🔴 **清澄・濾過** | 📄 🔴 **`Bottled **without filtration or fining** Nov 11, 2010.`** | 📄 🔴 **`Bottled without filtration or fining Dec 17, 2010.`**（2008 年版は日付なし） |
| 🔴 **アルコール** | 📄 🔴 **`Alcohol **14.1%**`** | ⚠️ 🔴 **記載なし** |
| 🔴 **リリース** | 📄 **`Release Date: March 2011`** | ⚠️ **記載なし** |
| 🔴 **生産量** | 📄 ✅ 🔴 ****ラベルに刷ってある** ——`**419 barrels** of this vintage were produced`（600 dpi 実読）** | ⚠️ 🔴 **記載なし。ボトル画像も無い（畑の写真のみ）** |
| ⚠️ **pH・TA・Brix・収穫日** | ⚠️ 🔴 **公表なし** | ⚠️ 🔴 **公表なし** |
| ⚠️ **蔵元価格** | ⚠️ 🔴 **取得できていない。**蔵は EC を持たず、購入は allocation list（`/join/`）と会員サイト（`orders.kistlervineyards.com`、ログイン要）に限られる。🔒 **認証は試みていない** | ⚠️ **同左** |
| 🔍 **OBP 価格** | 🔍 **$210**（2024） | 🔍 **$220**（2023） |

### 🔴 📄 2009 Russian River Valley Pinot Noir —— 蔵が書く「どこから来たか」

📄 ✅ **逐語：「**Our 2009 Russian River Pinot Noir is made from a selection of lots from the **earliest ripening portions of our
vineyards** which are situated along the **lean ridges overlooking the Russian River Valley**. **Three specific blocks, from two of
our plantings on Goldridge soils** known to produce elegant fruit were used in this bottling. … The 2009 Russian River Valley is
comprised **solely of the heritage clones of Pinot Noir** that drive the best of our efforts and offers **genuine characteristics of
the appellation**.**」**

🔴 **重要な符合：蔵の現行の `Laguna Ridge Vineyard` 頁は「**This **ridge-top** vineyard **looks to the coast in one direction and
the Russian River Valley in the other****」「**Laguna Ridge sits on layers of sandstone, granular sediments …**」と書く。**
🔴 **`lean ridges overlooking the Russian River Valley` ＋ `Goldridge soils` ＋ `two of our plantings` という 2009 年の記述は、
現行の 2 つの単一畑ピノ（`Laguna Ridge` と `Silver Belt`、どちらも Russian River Valley）と**同じ土地を指している可能性が高い**。**
⚠️ 🔴 **ただし蔵は 2009 年の資料で畑名を挙げていない。本書はこれを**推論として明示**し、断定しない。**
→ 🔴 **この一点が OBP 行 2 の解決を難しくしている核心である。** → §Important Cuvées 行 2

### 🏛 🔴 27 CFR との照合（**eCFR `2026-08-01` 版を実取得して確認した**）

| 条文 | 逐語 | 2 本への当てはめ |
|---|---|---|
| 🏛 **§4.23(a)** | 「**The names of one or more grape varieties may be used as the type designation of a grape wine only if the wine is also labeled with an appellation of origin as defined in § 4.25.**」 | 🔴 **2 本とも品種名（Chardonnay / Pinot Noir）を型式表示に用いるため産地表示が義務。行 1 のラベルの `Sonoma Coast` はこの義務に対応する**<br>⚠️ 🔴 **もっとも `Les Noisetiers` のフロントラベルには `Chardonnay` の語が**無い**（実読）。品種表示は裏ラベルにある可能性が高いが、本調査では未確認である** |
| 🏛 🔴 **§4.23(b)** | 「**the name of a single grape variety may be used as the type designation if **not less than 75 percent** of the wine is derived from grapes of that variety …**」 | ✅ 🔴 **2 本とも技術資料が `100% Chardonnay` / `100% Pinot Noir` と明記する。75% を 25 ポイント上回る。適合する**<br>🔴 **蔵は品種比率を「100%」で書ける立場にあり、実際にそう書いている。Joseph Phelps のような「名乗れたのに名乗らない」構図はここには無い** |
| 🏛 🔴 **§4.25(e)(3)(ii)** | 「**Not less than **85 percent** of the wine is derived from grapes grown within the boundaries of the viticultural area.**」 | 🔴 **行 1（`Sonoma Coast`、§9.116）：2004 年の 4 畑構成では `Russian River Valley` を名乗れず、`Sonoma Coast` を選ぶことが整合的である。適合の直接検証は 2009 年資料が畑名を出さないためできない**<br>🔴 **行 2（`Russian River Valley`、§9.66）：2008/2009 年資料は `three specific blocks, from two of our plantings` と書くのみで比率を出さない。85% の充足は生産者資料からは検証できない** |
| 🏛 🔴 **§4.25(e)(4)** | 「**An appellation of origin comprised of more than one viticultural area may be used in the case of **overlapping viticultural areas** if not less than 85 percent of the volume of the wine is derived from grapes grown in the overlapping area.**」 | 🔴 🔴 **本件の鍵となる条項。**`Sonoma Coast`（§9.116）と `Russian River Valley`（§9.66）は重なりを持つ。**同じブドウが 2 つの AVA 名の候補になりうる**が、名乗れるかは 85% の計算次第である<br>🔴 **メニューが `Les Noisetiers` に `Russian River Valley` を付したことは、この条項の下で「別の AVA 名を選んだ」ことに等しく、**蔵の選択と異なる** |
| 🏛 🔴 **§4.25(e)(3)(iv)** | 「**it has been fully finished within the State … within which the labeled viticultural area is located**」 | ✅ **蔵は Sonoma 郡内（4707 Vine Hill Road）で醸造している。整合する** |
| 🏛 ⚠️ 🔴 **§4.26(a)** | 「**The term **Estate bottled** may be used … only if … the bottling winery: (1) Is located in the labeled viticultural area; (2) **grew all of the grapes** … on land **owned or controlled** by the winery …**」 | ⚠️ 🔴 **OBP の 2 本のラベルに `Estate bottled` は**無い**（行 1 は 600 dpi 実読で確認、行 2 はラベル未確認）**<br>⚠️ 🔴 **ただし蔵は `/wine/mccrea-vineyard` で **`Athearn Estate-Bottled since 1988`** と書く。**🔴 **これは McCrea Vineyard の Chardonnay についての記述であり、OBP の 2 本とは無関係である。混同しないこと**<br>🔴 **§4.26(c) の `Controlled by` は「3 年以上の賃貸借等に基づき栽培行為の全部を自ら行う土地」と定義される。蔵の「we plant in partnership with our growers」という関係がこれに当たるかは、蔵が契約形態を公表していないため判断できない** |
| 🏛 **§4.26(d)** | 「**No term other than Estate bottled may be used on a label to indicate combined growing and bottling conditions.**」 | ⚠️ 🔴 **`Athearn Estate-Bottled` はサイト本文の記述であってラベルの実読ではない。本書は §4.26(d) の当てはめを**行わない**（対象ラベルを見ていないため）** |

⚠️ 🔴 **重要な但し書き：本書は 2 本のラベルについて違法性を一切主張しない。**
🔴 **TTB COLA Registry は bot チャレンジにより取得できておらず、承認状況は不明である。取得できないことは不承認の証拠ではない。**

---

## Style

🔴 **蔵の公式テイスティングノートは、取得できた 2 件（2009 年の 2 本）と、現行の畑別の記述から取った。
第三者の評は 1 件も使っていない。**
⚠️ 🔴 **蔵の `/press/` には第三者の評点記事が 137 件あるが、本書は事実源として一切使っていない。理由は内容ではなく**著作者**である。**

### 📄 🔴 2009 Les Noisetiers Sonoma Coast Chardonnay

📄 **蔵の位置づけ（本ドシエで最も重要な 1 文）：**
📄 🔴 **「**Les Noisetiers gets its name from the **consistent toasted hazelnut characteristic** this wine displays vintage after
vintage. This **purposely crafted cuvee** illustrates the **regional nature** of our efforts. **Unlike our vineyard designated wines**,
Les Noisetiers is a combination of specific lots from within some of those same vineyards located in far western Sonoma
County. An **austere, low pH, high acid wine**, Les Noisetiers is **driven by mineral characters as opposed to fruit**, and is a
**natural complement to food**.**」**

📄 **テイスティングノート（逐語）：**
📄 **「**A remarkably healthy fermentation in 2009 resulted in one of our best and favorite bottlings of this wine in recent
memory. **Deep green-yellow.** A pronounced and refined sense of **minerality** pierces through the initial first blush of
**stone fruit** on the nose. **Wet stone, powdered sea sand**, and a slight sense of **roasted grain**. Perfectly balanced, the core is
packed with **grilled citrus**, a touch of **lemongrass** and threaded with a **vibrant acidity** that reverberates across the palate.
Possesses a lively, yet elegant finish that just doesn't want to end.**」**

📄 **2004 年版のノート（比較用）：「**Rich, complex aroma of ripe fruits, minerals and nut oil–elegant on the palate,
bright lemon flavors combine with **toasted almonds and pain grille**. Richly textured, long, lingering finish. Delicious now.**」**
🔴 **2004 年は「rich / richly textured」、2009 年は「austere / low pH / high acid / driven by mineral characters **as opposed to
fruit**」。5 年で蔵の自己記述が明確に変わっている。**
→ 🔴 **卓上でどちらを語るかは、ヴィンテージを言わずに語ってはいけないということでもある。**

### 📄 🔴 2009 Russian River Valley Pinot Noir

📄 **「**Bright and delicate nose of **black cherry, red raspberry** touched by a hint of **crushed rose petals** and light spice.
**Mid-weight palate** centered around a **racy spine of acid**. The slightest of refined, **dusty tannins** lead to a sumptuous
cleansing finish that lingers on the palate.**」**
⚠️ 🔴 **2008 年版と 2009 年版のテイスティングノートは**一字一句同一**である（両 PDF を実読して確認）。**
🔴 **同じ蔵が、異なる 2 年に、同じノートを再利用している。ノートを「その年の味の記述」として卓上で使うことには慎重であるべきである。**
📄 **2008 年版の位置づけ文：「**The wine was crafted with its presentation **in the company of cuisine** in mind. … poised to
**elegantly grace the finest of tables**.**」**
🔴 **`Les Noisetiers` の「natural complement to food」と完全に同じ設計思想である。2 本ともレストランのために造られている。**

### ✅ 現行の畑別の記述（参考。OBP の 2 本ではない）

✅ **`Laguna Ridge Vineyard` Pinot Noir：「**balanced concentration, holding an impressive, precise energy throughout its
**deep red and blue berry** fruited core, subtle **mineral undertones** and lifted delicate varietal aromatics**」**
✅ **`Silver Belt Vineyard`（Cuvée Natalie）：「**consistently elegant, perfectly weighted wine marked by **red wild berry and
floral** notes, a **rose petal like textural complexity** and striking perfumes**」**
🔴 **`rose petal` は 2009 年の Russian River Valley Pinot Noir のノートにも出る語である。**
⚠️ **これは符合であって同一性の証拠ではない。**

---

## Important Cuvées

### 🔴 まず論点を決着させる —— `Les Noisetiers` の正式名は何か

| 検証 | 結果 |
|---|---|
| 📄 **蔵自身が使う名称か** | 📄 🔴 **使う。**2004 年の技術資料の見出しは **`2004 "Les Noisetiers" Sonoma Coast Chardonnay`**（引用符つき）、2009 年は 2 行で **`2009 LES NOISETIERS`** ／ **`SONOMA COAST CHARDONNAY`** |
| 🔴 **フロントラベルに印字されているか** | 📄 ✅ 🔴 **されている。**600 dpi 実読：**`Kistler`（金・スクリプト体・最大）／`Sonoma Coast`／`Les Noisetiers`／`2009`**、金の帯に **`419 barrels of this vintage were produced`**<br>🔴 🔴 **ラベル上、`Les Noisetiers` は `Sonoma Coast` の**下**に来る。すなわち「産地 → キュヴェ名」の順である** |
| 🔴 **`Chardonnay` はラベルの一部か** | 🔴 🔴 **フロントラベルには**無い**（実読）。**<br>📄 🔴 **一方、蔵の**散文**は `Chardonnay` を名前に含めて書く ——「**The 2009 Kistler Vineyards **Les Noisetiers Chardonnay** is available at select restaurants**」「**the **Les Noisetiers Chardonnay** is founded on selective vineyard replanting**」（2004）**<br>→ 🔴 **canonical の `Les Noisetiers Chardonnay` は**蔵の散文名**として正しい。ラベル名は `Les Noisetiers` である。**<br>→ 🔴 **`Récolte du Domaine` / `Grande Réserve` 軸の判定：これは **alias** であって rename ではない。canonical を書き換える理由は無い。intake の `cuvee_state: alias` は**正しい** |
| 🔴 **`Vineyards` はラベルにあるか** | 🔴 **無い。**ブランド表示は `Kistler` のみ。→ **OBP の印字 `Kistler` はラベル準拠であり、canonical の `Kistler Vineyards` はレターヘッド準拠である** |
| 🔴 **名の由来を蔵は書いているか** | 📄 ✅ 🔴 **書いている。**「**Les Noisetiers gets its name from the **consistent toasted hazelnut characteristic** this wine displays vintage after vintage.**」<br>🔴 **`noisetier` はフランス語で「ヘーゼルナッツの木」。**🔴 **canonical の和文（「Burgundy的なヘーゼルナッツ・ブリオッシュ系の風味からの命名」）はこの点については**正しい** |
| 🔴 **キュヴェか、レンジか** | 🔴 **単一のキュヴェである。**傘下に別のワインは無い。蔵はこれを「**a purposely crafted cuvee**」と自ら呼ぶ |
| 🔴 **蔵の中での位置づけ** | 🔴 🔴 **「入門ライン」ではない。「レストラン向けライン」である。**<br>📄 **「**We produce this wine in order to be able to supply our **restaurant clients** with a top quality wine in the traditional Kistler style, but with a **much higher degree of continuity of availability**.**」（2004）**<br>📄 **「**The wine is of the **same high quality** as our individual vineyard-designated chardonnays but, as a blend, can be produced as a **larger amount** of uniform, very high quality wine.**」（2004）**<br>→ 🔴 **蔵は品質の下位互換とは言っていない。**「同じ品質を、より安定した量で」と言っている。**canonical の「入門ライン」は蔵の自己記述と一致しない**（誤りとまでは言えないが、蔵の言葉ではない） |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 2 行。2 行とも `match_state` `unresolved`・`confidence 0.0`・`producer_state` `exact`・`vintage_state` `unresolved`**）

**2 行に共通する事実**
🔍 **`source_producer_raw` `Kistler`／`normalized_producer` `kistler`／
`proposed_canonical_producer` `Kistler Vineyards`（`producer:kistler-vineyards`）／
`_collision_risk` `LOW`／`source_quality_flags` 空。**
🔍 **evidence の第 1 行は 2 行とも「`正規化トークン集合一致: 'Kistler' ≡ 'Kistler Vineyards'`」。**
✅ 🔴 **この producer マッチは**正しい**。ラベルは `Kistler`、レターヘッドと法人表示は `Kistler Vineyards` であり、両者は同一主体である（§Identity で 5 経路一致を確認済）。**

#### 🔴 行 1 —— `obp-beverage-2026-08:e9d797de90`（**2024 `'Les Noisetiers,' Russian River Valley Chardonnay`** / $210 / `UNITED STATES | WHITE > SONOMA`）

| | 結果 |
|---|---|
| 🔍 **matcher の状態** | 🔍 **`match_state: unresolved`／`producer_state: exact`／`cuvee_state: **alias**`／`vintage_state: unresolved`／`confidence 0.0`**<br>🔍 **`proposed_canonical_cuvee = "Les Noisetiers Chardonnay"`（`cuvee:kistler-vineyards-les-noisetiers-chardonnay`）** |
| 📄 **該当ワインは実在するか** | 📄 🔴 **実在した。**蔵の技術資料が 2 件現存する（2004・2009）<br>⚠️ 🔴 **2024 年ヴィンテージの存在は確認できていない。**蔵の現行サイトにも `/press/` の 137 件にもこのワインは無い。ただし蔵自身が「レストラン向け・別チャネル」と書いており、`/trade/` はログインゲートである。**「無い」ではなく「公開資料が無い」** |
| 🔴 **ラベル実読（2009）** | 📄 ✅ 🔴 **`Kistler` / **`Sonoma Coast`** / `Les Noisetiers` / `2009` ＋ 金の帯 `419 barrels of this vintage were produced`**（600 dpi）<br>🔴 **`Russian River Valley` はラベルに**無い**。`Vineyards` も `Chardonnay` も無い** |
| 🔴 🔴 **産地の食い違い** | 🔴 🔴 **メニュー `Russian River Valley` ⇔ ラベル・技術資料 `Sonoma Coast` ⇔ canonical `Sonoma Coast`。**<br>🔴 **canonical とラベルが一致し、メニューだけが違う。**🏛 **§9.116 と §9.66 は重なる AVA であり、§4.25(e)(4) の下では「どちらを名乗るか」は 85% の計算で決まる。蔵は `Sonoma Coast` を選んでいる**<br>🔴 **2004 年の構成畑（Vine Hill / Dutton Ranch / Durell / Kistler Vineyard）を見ると、Durell（Sonoma Valley 南端）と Kistler Vineyard（Mayacamas）を含む以上 `Russian River Valley` の 85% は満たしえない**<br>⚠️ 🔴 **ただし 2024 年の構成は不明である。本書は「メニューが誤り」と**断定はしない**。「取得できた全生産者資料と矛盾する」と述べる** |
| 📄 **組成・造り（2009）** | 📄 🔴 **100% Chardonnay ／ 全房圧搾 ／ 樽内・野生酵母 100% ／ 樽内 MLF 100% ／ **10 か月・新フレンチオーク 30%** ＋ 1 年落ち 70% ／ 無濾過無清澄・`2010-11-11` 瓶詰 ／ **Alc. 14.1%** ／ 2011 年 3 月リリース ／ **419 樽**** |
| 🔍 🔴 **`_parts` の当否** | ✅ **`label = "Les Noisetiers"` は**正しい**（ラベルに実在する印字）**<br>🔴 🔴 **`appellation = "russian river valley"` は**生産者資料と矛盾する**。ラベルは `Sonoma Coast`**<br>✅ **`varietal = "chardonnay"` は正しい**（蔵の散文名にも品種にも合致。ただしフロントラベルには印字が無い）<br>🔴 **`appellation_display` / `printed_rest` の `Russian River Valley Chardonnay` は、前半がメニュー由来の誤り、後半が正しい品種名という**混成**である** |
| 🔍 🔴 **evidence 文字列の評価** | 🔍 **「`canonical の 'Les Noisetiers Chardonnay' に vintage 2024 無し（保有: ゼロ件）`」**<br>🔴 **文字列としては正確である（当該キュヴェにヴィンテージつきレコードは 0 件）。**🔴 **ただし原因は「2024 年が欠けている」ではなく「レコードが `vintage: "—"` のキュヴェレコードだから」である。**→ **Roumier 型。** → §Canonical Conflict ① |
| 🔴 **物理ラベル案件か** | 🔴 **必要。**2024 年ヴィンテージのラベルを見るか、蔵に直接照会しない限り、産地表示が `Sonoma Coast` のままかは確定できない。**卓上でこのワインの産地を口にするのはリスクである** |

#### 🔴 行 2 —— `obp-beverage-2026-08:297018925a`（**2023 `Russian River Valley Pinot Noir`** / $220 / `UNITED STATES | RED > SONOMA`）

| | 結果 |
|---|---|
| 🔍 **matcher の状態** | 🔍 **`match_state: unresolved`／`producer_state: exact`／`cuvee_state: unresolved`／`vintage_state: unresolved`／`confidence 0.0`**<br>🔍 **`proposed_canonical_cuvee = null`。**🔍 **evidence：「`'Kistler Vineyards' の canonical キュヴェ 3 件に一致無し: 'russian river valley'`」**<br>🔍 🔴 **`_parts.label = **null**`** |
| 📄 **該当ワインは実在するか** | 📄 🔴 **`Russian River Valley Pinot Noir` という名の蔵のワインは**実在した**。**技術資料が 2 件現存する（2008・2009）。見出しはそれぞれ `2008 Russian River Valley Pinot Noir` / `2009 RUSSIAN RIVER VALLEY PINOT NOIR`<br>⚠️ 🔴 **2023 年ヴィンテージの存在は確認できていない**（行 1 と同じ理由） |
| 🔴 🔴 **`label = null` はどちらの顔か —— テストした** | 🔴 **ブリーフが問う 2 つの顔（Batch 12 の過剰提案／Promontory の過少提案）の**どちらでもない**。第 3 の顔である**<br>🔴 **理由：この行には**生産者資料で裏づけられる候補が 3 つある**——<br>　① 📄 **アペラシオン級の `Russian River Valley Pinot Noir`**（2008/2009 の技術資料あり。この場合キュヴェ名＝産地名で `label = null` が構造的に正しい）<br>　② ✅ **`Laguna Ridge Vineyard` Pinot Noir**（蔵の press スラッグ `2023-laguna-ridge-pinot-noir-**russian-river-valley**` が実在。**2023 年ヴィンテージが確認できる**）<br>　③ ✅ **`Silver Belt Vineyard` Cuvée Natalie**（press スラッグ `2019-silver-belt-vineyard-cuvee-natalie-pinot-noir-**russian-river-valley**`、`2023-cuvee-natalie-pinot-noir` も実在）<br>🔴 **②③ は蔵が自ら `russian-river-valley` を URL に含めており、メニューがそれを短縮した可能性を排除できない**<br>→ 🔴 🔴 **したがって `unresolved` は**正しい出力**である。ただし matcher が出した理由（「canonical キュヴェ 3 件に一致無し」）とは**別の理由**で正しい。真の理由は「生産者側に候補が 3 つあり、メニューの文字列だけでは決まらない」である** |
| 🔴 **`CDX-15` 隣接形か** | 🔴 **①の読みなら**そうである**（産地名がキュヴェ名の位置に印字される。Mayacamas `Red Wine` / Grgich `'Estate,'` / Harlan `Proprietary Blend` / Insignia `RED WINE` と同型）**<br>⚠️ 🔴 **しかし**パターンの存在は当該行がその実例であることの証拠にならない**。本書は①を証明していない。②③ の可能性が残る以上、`CDX-15` の実例として登録することは**できない**<br>🔴 **これは Batch 16 Darioush と同型の慎重さである** |
| 📄 **組成・造り（2009 / 2008）** | 📄 🔴 **100% Pinot Noir ／ 開放槽・**除梗** ／ **新フレンチオーク 60%**（3 年気乾）＋ 1 年落ち 40% ／ **樽熟 14 か月** ／ 無濾過無清澄・`2010-12-17` 瓶詰**<br>📄 **畑：「**three specific blocks, from two of our plantings on **Goldridge soils****」（畑名は非公表）** |
| ⚠️ **ラベル** | ⚠️ 🔴 **未確認。**2008/2009 の技術資料にはボトル画像が無く（畑の写真のみ）、TTB COLA は bot チャレンジで取得できていない |
| 🔍 🔴 **`_parts` の当否** | 🔴 **`label = null` は**①の読みでは正しく、②③ の読みでは情報欠落**である。行だけからは決まらない**<br>✅ **`appellation = "russian river valley"` はどの読みでも正しい**（①ならラベルの逐語、②③でも蔵が付す AVA）<br>✅ **`varietal = "pinot noir"` は正しい** |
| 🔴 **物理ラベル案件か** | 🔴 🔴 **必要。**本バッチで最も明確な物理ラベル案件である。**ボトルを見れば 1 秒で決まる**（`Laguna Ridge` / `Silver Belt` / `Cuvée Natalie` の語があるか、無いか）。分離可能である |

### ⚠️ 🔴 蔵のリリース資料に、OBP の 2 本が 1 件も無いという構造的事実

🔴 **`/press/` から蔵のリリース頁 **137 件**（2013–2024）の URL を機械列挙した結果：**

| レンジ | 件数 | 内訳 |
|---|---|---|
| ✅ **単一畑シャルドネ** | **約 110 件** | Trenton Roadhouse 10 ／ Kistler Vineyard 10 ／ Vine Hill 9 ／ Stone Flat 8 ／ Hudson 8 ／ Durell 8 ／ McCrea 7 ／ Hyde 6 ／ Laguna Ridge 5 ／ Dutton Ranch 4 ／ Cuvée Cathleen 2 ／ Stock Ranch 3 ほか |
| ✅ **単一畑ピノ・ノワール** | **約 20 件** | Laguna Ridge 6+3 ／ Silver Belt Cuvée Natalie 6+1 ／ Cuvée Natalie 4 |
| 🔴 **`Les Noisetiers`** | 🔴 **0 件** | |
| 🔴 **アペラシオン級 `Russian River Valley Pinot Noir`** | 🔴 **0 件** | |

🔴 **年別：2013 が 10、2014 が 10、2015–2018 が各 11、2019 が 13、2020 が 12、2021 が 13、2022 が 14、2023 が 14、2024 が 7。**
🔴 **2024 年が 7 件と少ないのは、リリース途上とみるのが自然である（2023 年は 14 件揃っている）。**
🔴 **`2024-laguna-ridge-pinot-noir-russian-river-valley` は実在する。すなわち OBP 行 2 の候補②は 2024 年まで継続している。**

⚠️ 🔴 **本書はこの 0 件を「造っていない証拠」として扱わない。**
🔴 **蔵は 2 本とも「select restaurants around the world」向けと明記しており、`/press/` は評点記事のアーカイヴである。
レストラン専用のキュヴェが評点記事に載らないことは自然である。**
→ 🔴 **正しい表現は「蔵の公開資料には 2009 年以降このワインの記録が無い」であって、「造っていない」ではない。**

---

## Staff Notes

⚠️ ① 🔴 🔴 **「ロシアン・リヴァー・ヴァレーのシャルドネです」と言わない。ラベルの産地は `Sonoma Coast` である。**
🔴 **蔵の技術資料（2004・2009）もラベル実読（600 dpi）も、産地表示は **ソノマ・コースト**である。
メニューの「Russian River Valley」は蔵の資料と一致しない。**
🔴 **言ってよい：「レ・ノワズティエは蔵の資料ではソノマ・コーストの表記です。ロシアン・リヴァー・ヴァレーはソノマ・コーストと
重なる産地なので、同じ畑でもどちらを名乗るかは配合次第で変わります。2024 年のラベルは現物で確認させてください。」**
🔴 **いちばん安全なのは「ソノマの西側、太平洋の影響を受ける畑のシャルドネです」——AVA 名を出さずに済む。**

⚠️ ② 🔴 **「入門ライン」「エントリーレベル」と言わない。**
📄 🔴 **蔵は逆のことを書いている ——「**The wine is of the **same high quality** as our individual vineyard-designated
chardonnays but, as a blend, can be produced as a larger amount of uniform, very high quality wine.**」**
🔴 **言ってよい：「単一畑のワインと同じ品質の区画を集めて、**レストランに安定して供給するために**造っているキュヴェです、
と蔵自身が書いています。廉価版ではなく、供給設計の産物です。」**

⚠️ ③ 🔴 **名前の由来は自信をもって話せる。蔵が自分で書いている唯一の由来である。**
📄 **「**Les Noisetiers gets its name from the **consistent toasted hazelnut characteristic** this wine displays vintage after vintage.**」**
🔴 **`noisetier` はフランス語で「ヘーゼルナッツの木」。**
🔴 **言ってよい：「毎年きまってトーストしたヘーゼルナッツの香りが出るので、ヘーゼルナッツの木、と名づけたそうです。」**

⚠️ ④ 🔴 **ピノを「全房発酵」と言わない。蔵の資料は `destemmed`（除梗）である。**
📄 🔴 **2008・2009 の技術資料はどちらも「**Fermented in open top fermenters, **destemmed fruit**」と書く。**
🔴 **「ニュートラル樽中心」も言わない。同じ資料が「**60% new** … French oak barrels」と書いている。**
🔴 **言ってよい：「開放槽で、除梗して、野生酵母で。樽は新樽が 6 割、14 か月です。無濾過無清澄で瓶詰めしています。」**
⚠️ **数字を出すなら「2009 年の資料では」と必ず添える。2023 年の数字ではない。**

⚠️ ⑤ 🔴 🔴 **赤（行 2）は、どの畑のワインか **卓上で断定してはいけない**。**
🔴 **蔵には現在ロシアン・リヴァー・ヴァレーのピノが 2 つある（`Laguna Ridge Vineyard` と `Silver Belt Vineyard / Cuvée Natalie`）。
そして 2009 年までは畑名を出さない「Russian River Valley Pinot Noir」というアペラシオン級のボトルもあった。
メニューの「Russian River Valley Pinot Noir」はこの 3 つのどれでもありうる。**
🔴 **正しい対応：「ボトルを持ってきますね。畑の名前が入っているかどうかで、まったく別のワインになります。」**
🔴 **ラベルに `Laguna Ridge` / `Silver Belt` / `Cuvée Natalie` の語があるか無いかで 1 秒で決まる。**

⚠️ ⑥ 🔴 **この蔵の看板は「クローンが 1 つしかない」ことである。ここは最も強く話せる。**
✅ **「**Since the mid 1980's we've planted **one heritage clone** across **all** of our Chardonnay vineyards.
An unparalleled approach in the new world.**」**
🔴 **由来は蔵の言葉で「20 世紀前半にブルゴーニュから持ち込まれた親株」。**
⚠️ 🔴 **クローンの**名前は言わない**。蔵は名前を書いていない（`Wente` はサイト全文で 0 件）。
「オールド・ウェンテ・クローンです」と言ってはならない。**
🔴 **ピノは 2 クローンで、こちらは蔵が「ブルゴーニュのグラン・クリュの畑から持ち込んだ 2 つの選抜」と書いている（2012 年の記述）。**

⚠️ ⑦ 🔴 **樽の話は蔵の言葉がそのまま使える。ここは他蔵と差がつく。**
✅ **「**Hand stacked french cooperage that we purchase **as wood** and have **air dry aged in St. Romain** where it is crafted into
barrels **three years later**, houses all of the wines.**」**
🔴 **言ってよい：「樽を買うのではなく**木の状態で**買って、ブルゴーニュのサン・ロマンで 3 年間屋外で乾かしてから樽にしてもらう、
と書いています。」**⚠️ **樽屋の名前は公表されていない。**

⚠️ ⑧ 🔴 **収穫は夜。ここも蔵の言葉がある。**
✅ **「**We harvest our fruit **in the cool of the night** … The fruit is in a different physiological state at **three in the morning**
than it is at mid-day, very different.**」**

⚠️ ⑨ 🔴 **「オーガニック」「ビオディナミ」「サステナブル認証」と言わない。**
🔴 **蔵はこれらの語を 1 度も書いていない（サイト全 955,039 バイトで実測 0 件）。**
🔴 **公的名簿（Fish Friendly Farming、陽性対照つき 5 流域）にも 0 件である。**
⚠️ **同時に「認証を持っていません」とも言わない。USDA と CCOF の名簿は本調査で読めていない。**
🔴 **言ってよい：「認証の話は蔵が一切していません。代わりに、クローンを 1 つに絞る、農家の土地に同じ苗を一緒に植える、
夜に収穫する、という話をします。『まず農民である』と書いています。」**

⚠️ ⑩ 🔴 **創業と体制を混ぜない。**
🔴 **1978 年創業、創業者は `Steve Kistler` と `Mark Bixler` の**2 名**。**
🔴 **2008 年に `Bill Price`（デュレル・ヴィンヤードの長年のオーナー）が**持分**を取得。**
🔴 **2017 年に Bixler 逝去、同年末に Kistler 退任。**
🔴 **現在は `Jason Kesner` が President-Winemaker。2008 年秋にセラーに入っている。**
⚠️ **「ビル・プライスが買収した蔵です」とは言わない。蔵の言葉は「purchased an **interest**」＝持分である。**

⚠️ ⑪ 🔴 **アルコール度数・生産量を聞かれたら。**
🔴 **`Les Noisetiers` は 2009 年について蔵が **14.1%** と、生産量を **419 樽**と公表している（後者は**ラベルに刷ってある**）。**
🔴 **赤（Russian River Valley Pinot Noir）はアルコールも生産量も公表されていない。**
⚠️ **どちらも 2009 年の数字である。2024 / 2023 の数字ではない。必ずヴィンテージを添えて言う。**

⚠️ ⑫ 🔴 **「エステート・ボトルド」と言わない。**
🔴 **蔵がこの語を使うのは `McCrea Vineyard` の 1 件（`Athearn Estate-Bottled since 1988`）だけで、
OBP の 2 本とは無関係である。**
🔴 **2009 年 Les Noisetiers のフロントラベルに `Estate` の語は無い（600 dpi 実読）。**

⚠️ ⑬ 🔴 **入手方法を聞かれたら。**
✅ **蔵は EC を持たず、`Join Allocation List`（割当リスト）と会員サイトのみである。試飲は Trenton Roadhouse で予約制
（火〜土、$150〜$250/人）。**
🔴 **「レストランでしか飲めないキュヴェ」という話は、この 2 本については**蔵自身が書いている**ので使える。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。他者は書かない・書き換えない -->

---

## Canonical Conflict

### 🔴 ① これは Roumier 型である。Gonon 型（benign）ではない。

🔍 🔴 **canonical（`migration/out/export/db_wine_canonical.json`、928 レコード）を機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Kistler Vineyards`** | 🔍 **3 件** |
| 🔴 **レコード全文（JSON 全体）への部分一致 `kistler`** | 🔴 **4 件**（上記 3 件 ＋ `hirsch-san-andreas-fault` の `description` 中の言及 1 件） |
| **`producer` に `kistler` を含む** | 🔍 **3 件**（すべて `Kistler Vineyards`。表記ゆれは無い） |
| 🔍 **`producer` の distinct（空白除去・非空）** | 🔍 **383**（⚠️ intake の evidence が言う「384 生産者」ではない。**384 を引用しない**） |

🔍 **3 件のレコード：**

```
id: "kistler-sonoma-coast-pn"  producer: "Kistler Vineyards"
  name: "Sonoma Coast Pinot Noir"          vintage: "—"
  country: "USA"  region: "California"  subregion: "Sonoma Coast"
id: "kistler-les-noisetiers"   producer: "Kistler Vineyards"
  name: "Les Noisetiers Chardonnay"        vintage: "—"
  country: "USA"  region: "California"  subregion: "Sonoma Coast"
id: "kistler-vine-hill"        producer: "Kistler Vineyards"
  name: "Vine Hill Vineyard Chardonnay"    vintage: "—"
  country: "USA"  region: "California"  subregion: "Russian River Valley — Vine Hill Vineyard"
```

🔴 **ブリーフが問うた 2 つの形のうち、本件は明確に**後者**である。**

| 形 | 内容 | 本件 |
|---|---|---|
| **Gonon 型（benign）** | キュヴェのボトルレコードは複数あるが、当該ヴィンテージだけが無い | ❌ **違う** |
| 🔴 **Roumier 型（`CDX` 級）** | 🔴 **レコードが `vintage: "—"` を持つ＝そもそもボトルではなくキュヴェの記述である** | 🔴 **これ（3 件とも）** |

🔍 🔴 **`CDX-41` の 328/928（35.3%）を自ら再測定した：**
🔍 **canonical 928 レコードの `vintage` 欄の分布（機械集計）：`—` **328 件（35.3%）** ／ `NV` **88 件** ／
`2021` 68 ／ `2022` 58 ／ `2020` 51 ／ `2015` 30 ／ `2023` 29 ／ `2019` 24 ／ `2018` 22 ／ `2017` 22 ／ `2013` 20 ／ `2016` 18 ／ 以下略。**
→ 🔴 **`CDX-41` の 328 / 35.3% は**実測で再現した**。継承ではなく検証した数字である。**

🔴 **`保有: ゼロ件` という evidence 文字列は、「このキュヴェのボトルが 1 本も登録されていない」の意味であって、
「2024 年だけが欠けている」の意味ではない。文字列は正確だが、読み手に後者を想起させる。**
→ 🔴 **`CDX-新規`（番号は orchestrator 採番）：`vintage` が `—` のキュヴェレベル・レコードに対して vintage 照合を走らせると、
evidence は `保有: ゼロ件` という「欠品」の言い回しを返す。Batch 17（Joseph Phelps）と本件で 2 度観測された。**
→ 🔒 **記述にとどめる。実装には入らない。**

### 🔴 ② 産地の食い違い —— ただし今回は **canonical が正しく、メニューが誤っている**

| 欄 | canonical | OBP メニュー | 生産者資料 | 判定 |
|---|---|---|---|---|
| 🔴 **行 1 の産地** | 🔴 **`Sonoma Coast`** | 🔴 **`Russian River Valley`** | 📄 ✅ 🔴 **ラベル実読 `Sonoma Coast`（600 dpi）／技術資料 2 件の見出し（2004・2009）も `Sonoma Coast`** | 🔴 🔴 **canonical が正しい。メニューが生産者資料と矛盾する** |

🔴 **これは本バッチで初めての向きである ——Batch 15/16/17 は「canonical の値が誤り」「生産者資料が自己矛盾」
「canonical の生産者が誤り」と上流化してきたが、本件では **canonical が正しく、OBP 側が誤っている**。**
🔴 **`_parts.appellation = "russian river valley"` は、メニューの誤った印字を忠実にパースした結果である。
すなわち matcher の欠陥ではなく、**入力の欠陥**である。**
⚠️ 🔴 **ただし本書は「メニューが誤り」と断定しない。2024 年ヴィンテージの資料が取得できていないためである。
断定できるのは「取得できた全生産者資料（2004・2009）と矛盾する」までである。**
→ 🔴 **`CDX-新規`：OBP intake 側の産地表記が canonical と食い違うケースで、canonical のほうが生産者資料に一致する事例。
matcher は `_parts` をメニュー側の文字列から作るため、この種の誤りを検出も是正もできない。1 件観測。**
→ 🔒 **記述にとどめる。**

### 🔴 ③ `kistler-sonoma-coast-pn` —— 生産者資料に証拠経路が **1 本も無い**（`CDX-40` 型）

🔍 **canonical は `Kistler Vineyards` の `Sonoma Coast Pinot Noir` というキュヴェを持つ。**

| 探索経路 | 結果 |
|---|---|
| ✅ **現行サイト 21 頁（955,039 バイト）** | 🔴 **0 件**（Pinot Noir は `Laguna Ridge Vineyard` と `Silver Belt Vineyard` の 2 本のみ） |
| ✅ **`/press/` リリース頁 137 件（2013–2024）** | 🔴 **0 件** |
| 📄 **2012 年の蔵の Pinot Noir 頁（Internet Archive）** | 🔴 **0 件。**当時の 4 本は `Kistler Vineyard` / `Silver Belt Vineyard` / `Occidental Station Vineyard` / `Bodega Headlands Vineyard` の**すべて単一畑** |
| 📄 **蔵の旧 `/trade/` 技術資料 14 件** | 🔴 **0 件。**Pinot Noir は `2008 Kistler Vineyard Pinot Noir` と `2008/2009 Russian River Valley Pinot Noir` のみ |
| 📄 **Internet Archive CDX 全 1,659 パス** | 🔴 **0 件**（`Sonoma.*Pinot` / `pinot.*sonoma` の正規表現フィルタで 0 件） |

→ 🔴 🔴 **本調査の全 5 経路で、`Kistler` の `Sonoma Coast Pinot Noir` を支持する生産者資料は 0 件である。**
🔴 **一方、メニューが実際に載せている `Russian River Valley Pinot Noir` は生産者資料で実在が確認でき（技術資料 2 件）、
にもかかわらず canonical に無い。**
→ 🔴 **canonical は「証拠の無いキュヴェを持ち、証拠のあるキュヴェを持たない」。
Batch 17 が 6 生産者中 3 件で観測した `CDX-38`/`CDX-39`/`CDX-40`（canonical の同定が一次資料で裏づけられない）の
**キュヴェ次元での反復**である。**
⚠️ 🔴 **本書は「捏造である」とは言わない。**蔵の Pinot がソノマ・コースト側の畑（Occidental Station / Bodega Headlands）を
持っていた時期があるため、当時のアペラシオン級ボトルが存在した可能性は否定できない。
🔴 **言えるのは「本調査の 5 経路では証拠が 0 件である」までである。**
→ 🔴 **`CDX-新規`：canonical のキュヴェレコードのうち、生産者一次資料に証拠経路の無いものが 1 件（`kistler-sonoma-coast-pn`）。
同時に、生産者資料で実在が確認できるキュヴェ（`Russian River Valley Pinot Noir`）が canonical に無い。**
→ 🔒 **canonical は読み取りのみ。修正していない。**

### 🔴 ④ canonical の `description` が、蔵の技術資料に否定される —— 3 点

🔍 🔴 **`confidence 1.0` は「canonical が一致した」であって「canonical が正しい」ではない（Batch 15 の教訓）。
本件の 3 レコードは matcher に一致しなかったが、格納値そのものを蔵の資料と照合すると次のようになる。**

| レコード / 欄 | canonical の値 | 生産者資料 | 判定 |
|---|---|---|---|
| 🔴 **`kistler-sonoma-coast-pn.description`** | 🔴 **「Burgundyの哲学（**全房発酵**・…）」** | 📄 🔴 **技術資料 2 件が「**destemmed fruit**」（除梗）と明記** | 🔴 **誤り。**逐語で否定される |
| 🔴 **`kistler-sonoma-coast-pn.description`** | 🔴 **「…**ニュートラル樽中心**…」** | 📄 🔴 **同資料が「**60% new** … French oak barrels」と明記。サイト・資料全文に `neutral` は 0 件** | 🔴 **誤り** |
| 🔴 **`kistler-vine-hill.description`** | 🔴 **「**Old Wente Clone** を中心に植樹」** | 🔴 **蔵の全資料に `Wente` は **0 件**。蔵は「**one heritage clone**」「**imported from Burgundy in the early part of the 20th century**」としか書かない** | ⚠️ 🔴 **生産者資料で裏づけられない。**否定もできない（蔵が名前を伏せている）が、canonical はこれを断定形で書いている |
| ⚠️ **`kistler-les-noisetiers.description`** | ⚠️ **「Kistler Vineyards の Chardonnay **入門ライン**」** | 📄 🔴 **蔵は「**the **same high quality** as our individual vineyard-designated chardonnays**」「レストラン向けに**供給の継続性**のため」と書く** | ⚠️ 🔴 **蔵の自己記述と一致しない。**誤りとまでは言えないが、蔵の位置づけとは違う軸である |
| ✅ **`kistler-les-noisetiers.description`** | ✅ **「『Les Noisetiers（ヘーゼルナッツの木）』は…ヘーゼルナッツ…系の風味からの命名」** | 📄 ✅ **「**gets its name from the consistent toasted hazelnut characteristic**」** | ✅ **正しい** |
| ✅ **`kistler-*.description`** | ✅ **「Steve Kistler が 1978 年創業」** | ✅ **「**In 1978 Kistler was founded**」**⚠️ **ただし蔵は創業者を **`Steve Kistler` と `Mark Bixler` の 2 名**として書く** | ⚠️ **不完全。**Bixler が落ちている |
| ⚠️ **`kistler-les-noisetiers.obp_note`（客向け）** | ⚠️ **「市場価格 $100〜$140/btl」** | 🔍 **OBP の卓上価格は `$210`** | ⚠️ **約 1.5〜2.1 倍。**基準年が書かれていない |
| ⚠️ **`kistler-sonoma-coast-pn.obp_note`（客向け）** | ⚠️ **「市場価格 $150〜$200/btl」** | 🔍 **OBP の卓上価格は `$220`（ただし別ワインの可能性）** | ⚠️ 🔴 **そもそも**このワインが実在するかが未確認**であり、客に見える欄に価格帯が入っている |

→ 🔴 **`CDX-新規`：canonical の `description` に、生産者一次資料が逐語で否定する醸造記述が 2 件（`全房発酵` / `ニュートラル樽中心`）、
生産者資料に一切現れないクローン名が 1 件（`Old Wente Clone`）。いずれも断定形で書かれている。**
🔴 **Batch 15 の `CDX-26`（`confidence 1.0` に法的誤り）と同型だが、本件は**醸造の事実**であり、
かつ**客に見える `obp_note` を持つレコード**に付随している。**
→ 🔒 **canonical は読み取りのみ。修正していない。**

### 🔴 ⑤ `label = null`（行 2）は **第 3 の顔**である —— Batch 12 型でも Promontory 型でもない

🔍 🔴 **ブリーフが提示した 2 つの顔を両方テストした結果、本件はどちらでもなかった。**

| 顔 | 内容 | 本件 |
|---|---|---|
| **Batch 12 型** | `label = null` なのに matcher がキュヴェを過剰提案する（152 行・うち 147 行が `exact`） | ❌ **違う。**`proposed_canonical_cuvee = null` であり、過剰提案していない |
| **Batch 14 Promontory 型** | 一意の候補が 1 つしかないのに matcher が拒否する（過少提案） | ❌ **違う。**候補は**一意ではない**（生産者側に 3 つある） |
| 🔴 **本件（第 3 の顔）** | 🔴 **生産者側に**証拠のある候補が 3 つ**あり、メニューの文字列だけでは決まらない。`unresolved` が**正しい出力**である** | 🔴 **これ** |

🔴 **3 つの候補（すべて蔵の一次資料に裏づけあり）：**
📄 **① アペラシオン級 `Russian River Valley Pinot Noir`**（2008・2009 の技術資料。この場合キュヴェ名＝産地名で `label = null` が正しい）
✅ **② `Laguna Ridge Vineyard` Pinot Noir**（蔵の press スラッグ `2023-laguna-ridge-pinot-noir-russian-river-valley`。**2023 年が実在**）
✅ **③ `Silver Belt Vineyard` Cuvée Natalie**（`2023-cuvee-natalie-pinot-noir` が実在。蔵は `…-pinot-noir-russian-river-valley` 形式のスラッグも使う）

🔴 **②③ は蔵が自ら URL に `russian-river-valley` を含めており、メニューが畑名を落として短縮した可能性を排除できない。**
→ 🔴 **したがって `unresolved` ＋ `confidence 0.0` は**正しい**。ただし matcher が出した理由
（「canonical キュヴェ 3 件に一致無し」）とは別の理由で正しい。**
🔴 **matcher は canonical の在庫だけを見て「無い」と言った。真の理由は「生産者側に 3 つあって決まらない」である。
偶然、結論が一致した。**
→ 🔴 **`CDX-新規`：`label = null` ＋ `unresolved` の当否は「canonical に候補があるか」ではなく
「**生産者側に候補が何個あるか**」で決まる。matcher はこの次元を観測していない。1 件観測。**
→ 🔒 **記述にとどめる。**

### 🔴 ⑥ `CDX-15` の判定 —— **実例として登録しない**

🔴 **行 2 の `Russian River Valley Pinot Noir` は、①の読みなら `CDX-15`（産地名／カテゴリ語がキュヴェ名の位置に来る）の実例である。**
🔴 **蔵の技術資料の見出しが `2009 RUSSIAN RIVER VALLEY PINOT NOIR` である以上、①の読み自体は生産者資料で裏づけられる。**
⚠️ 🔴 **しかし②③ の可能性が残る以上、本行が①であることは**証明されていない**。**
→ 🔴 **ブリーフの警告どおり、**パターンの存在は当該行がそのパターンの実例であることの証拠にならない**。
本書は `CDX-15` の実例としてこの行を登録**しない**。**
🔴 **Batch 16 Darioush の反証例、Batch 17 Roumier の「`label=null` が構造的に正しい」判定と同型の慎重さである。**

### ⚠️ ⑦ canonical の USA モデリングと本件の齟齬

🔍 **canonical の USA レコードは 79 件、**すべて `region = 'California'`**（Batch 9 以来の所見が 3 度目の再現）。**
🔍 **ソノマ系の `subregion` の分布：`Sonoma County — Russian River Valley` 4 ／ `Sonoma Coast` 3 ／
`Sonoma Coast — Hirsch Vineyard` 2 ／ `Sonoma Coast — UV Vineyards` 2 ／ `Sonoma Coast — Marcassin Vineyard` 2 ／
`Sonoma County — Russian River Valley (Westside Road)` 1 ／ `Russian River Valley — Vine Hill Vineyard` 1 ／
`Sonoma Coast — Lauren Vineyard` 1 ／ `Sonoma Valley` 1。**
🔴 🔴 **同じ Russian River Valley が **3 通りの表記**で入っている ——
`Sonoma County — Russian River Valley`（4）／`Sonoma County — Russian River Valley (Westside Road)`（1）／
`Russian River Valley — Vine Hill Vineyard`（1）。**
🔴 **前 2 者は「郡 — AVA」形式、後者は「AVA — 畑」形式である。Kistler の 1 件だけが後者を採っている。**
→ 🔴 **`CDX-新規`：canonical の `subregion` に、同一 AVA を指す 3 つの異なる書式が共存している（Russian River Valley で実測）。
文字列一致による産地解決は必ず失敗する。**
→ 🔒 **昇格時のルール判断であり本書では決めない。** → Open Questions 5

### ⚠️ ⑧ canonical のスキーマが、この蔵の一次資料を受け止められない

🔍 **本ドシエが確定した一次データのうち、canonical に**格納先の無いもの**：**
**① 全房圧搾 / 除梗の別 ② 樽内・野生酵母発酵と樽内 MLF の別 ③ 新樽比率と樽熟月数（30%/10 か月、60%/14 か月）
④ 無濾過無清澄の別と**瓶詰日**（`2010-11-11` / `2010-12-17`） ⑤ アルコール度数（14.1%） ⑥ **生産量（419 樽）——しかもラベル記載**
⑦ 樽材の調達方式（木で購入 → St. Romain で 3 年気乾） ⑧ クローン構成（シャルドネ 1・ピノ 2） ⑨ 夜間収穫
⑩ **レストラン専用チャネルという流通区分** ⑪ 出所 URL と取得日。**
🔴 **とくに ⑩ は、本件で「なぜ蔵の公開資料に無いのに卓上にあるのか」を説明する唯一の値であり、
レストラン向け DB としては最も重要な属性のひとつである。現在のスキーマに格納先が無い。**
🔴 **⑪ の不在は Batch 15 の `CDX-26` / `CDX-27` が示した「canonical に来歴フィールドが無い」問題そのものである。**
→ 🔒 **スキーマの判断であり本書では決めない。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

| 検証項目 | 結果 |
|---|---|
| 🔴 **(a) 法的運営者の同定** | ⚠️ 🔴 **不完全。**`/terms/` は主語を `our company` としか書かず、法人名の記載が無い。準拠管轄を **Napa County** と書くが蔵は **Sonoma 郡**にあり、テンプレート由来の齟齬とみられる<br>⚠️ 🔴 **サイト設定 JSON の `legal_entity` は **`COMPANY NAME LLC`**、`company_email` は **`info@companyname.com`** ——EC テンプレートの未設定既定値である。法人情報として使えない**<br>✅ 🔴 **代替として、全頁フッターの `© 2026 Kistler Vineyards` ＋ `<title>` の `Kistler Vineyards` ＋ 設定 JSON の `company_name: Kistler Vineyards` ＋ 技術資料 PDF のレターヘッド `Kistler Vineyards` が一致する**<br>⚠️ **公的登録簿による法人名の確定はできていない**（CA SOS = Incapsula 403、TTB COLA = bot チャレンジ。🔒 **いずれも回避していない**） |
| 🔴 **(b) 独立経路による一致** | ✅ 🔴 **合格。**🔴 **蔵の**旧**技術資料（2004–2009、Internet Archive 経由）のフッター電話 `707-823-5603` が、**現行サイトの設定 JSON の `company_phone`（`7078235603`）と完全一致する**<br>🔴 **同フッターの住所 `4707 Vine Hill Road, Sebastopol, CA 95472` は、現行サイトの `Vine Hill Vineyard` 頁の記述（「the vineyard that surrounds the winery just north of Graton」）と地理的に整合する**<br>🔴 **17 年隔たった 2 つの資料が独立に一致した。これは本件で最も強い真正性の根拠である** |
| **(c) 非関連の免責表示が無い** | ✅ **合格。**「ファンサイト」「非公式」の類は無い。全ページ末尾は `© 2026 Kistler Vineyards`<br>✅ **アフィリエイト表示・比較サイトへの誘導は 0 件。EC すら持たない（allocation list と会員サイトのみ）** |
| **(d) 商業・法務フッターの整合** | ✅ **合格。**`/terms/` `/privacy/` `/accessibility/` `/credits/` `/contact/` `/join/` `/trade/` が実在し、Prop 65 警告・21 歳未満への非販売条項・Stripe 本番キーが稼働している。会員サイト `orders.kistlervineyards.com` と trade ログイン `/trade-login` が実在する |
| 🏛 **(e) ドメイン登録** | 🏛 **合格。**Verisign RDAP：`KISTLERVINEYARDS.COM` 登録 `1999-03-08` / 満了 `2027-03-08` / 最終更新 `2023-10-12`。**27 年の継続登録**<br>🏛 🔴 **`KISTLERWINE.COM`（2004 年の技術資料のメールドメイン）は現在も登録されているが、登録日は `2021-03-06` であり、当時の登録の継続ではない** |
| 🔴 **(f) 1 文字トラップの排除** | 🏛 🔴 **合格。**`kistlerwines.com` / `kistlervineyard.com`（単数形）を RDAP で probe し、**2 件とも `404`（.com に未登録）**<br>⚠️ **`kistler.com`（1993…1995 年登録）は実在するが、蔵との関係を示す根拠は無く、本調査では一切参照していない** |
| **(g) 年齢ゲート／bot 検出** | ✅ **年齢ゲートは無効（設定 JSON の `enable_age_restriction: FALSE`）。CAPTCHA・チャレンジには一度も遭遇していない**<br>✅ **21 頁 ＋ 旧頁 4 件 ＋ PDF 4 件の取得はすべて素直に成功した** |
| 🔴 **(h) `robots.txt`（`D-2026-08-06-12`）** | 🔴 **合格。全文：**<br>`# www.robotstxt.org/` / `# Allow crawling of all content` / `User-agent: *` / `Disallow: /credits/`<br>🔴 **`Disallow` は `/credits/` の 1 パスのみ。**🔒 **本調査は `/credits/` を取得していない**（サイトのクレジット表記＝制作会社の頁とみられるが、確認していない）<br>🔴 **`Crawl-delay` の指定は無い。ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件**<br>🔴 **Batch 15 Ultramarine（ClaudeBot 名指し拒否）も Batch 14 Turley（`robots.txt` 内の AI 宛購入指示）も、ここでは再発していない** |
| 🔴 **(i) `CDX-45`（ToS と robots.txt の乖離）** | 🔴 **本件では**発生していない**。**`/terms/` `/privacy/` 全文に `data mining` / `robots` / `scraping` / `extraction tools` / `spider` は **0 件**である（機械検索）<br>🔴 **`/terms/` が課すのは著作権上の複製制限（「**Reproduction is prohibited other than in accordance with the copyright notice**」）のみで、自動収集を名指しする条項は無い**<br>→ 🔴 **Batch 17 Joseph Phelps が提起した `CDX-45` は、本件では判断を要しない。本書はこれを**陰性例**として記録する** |

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイトは無い。**
🔴 **`IMPORTER_*` として保存した資料も 0 件である（輸入元・小売・オークション・評論家サイトを 1 件も開いていない）。**
⚠️ 🔴 **蔵の `/press/` には第三者の評点記事が 137 件あるが、本書はこれを事実源として一切使っていない。
使ったのは**URL のスラッグ（蔵自身が付けた製品名とヴィンテージ）**だけである。理由は内容ではなく**著作者**である。**
⚠️ 🔴 **フッターに Instagram への導線があるが、`D-2026-08-06-13` に従い開いていない。**

### ✅ 一次資料（**`www.kistlervineyards.com` 本体**）

| 資料 | 取得した情報 |
|---|---|
| **`robots.txt` → サイトマップ不在 → リンク機械抽出** | **21 URL の確定（`/credits/` は Disallow のため除外）。🔴 `sitemap.xml` は HTTP 200 だが本文 0 バイト、`sitemap_index.xml` / `sitemap-index.xml` / `wp-sitemap.xml` は 404。サイトマップ経路が存在しない蔵である** |
| 🔴 ✅ **トップ頁（`/`）** | 🔴 **本ドシエで最も密度の高い頁。**1978 年創業（Steve Kistler ＋ Mark Bixler）、単一クローン方針（1980 年代半ば〜）、ピノ 2 クローン、17 畑 / 5 アペラシオン、12 単一畑シャルドネ ＋ 2 単一畑ピノ、夜間収穫、地下樽庫・野生酵母、St. Romain の樽材、grower との植栽パートナーシップ、Bill Price の 2008 年持分取得、Jason Kesner の 2008 年入社、Steve の 2017 年末退任、Mark Bixler の 2017 年秋逝去、`We have forty-nine winemakers.` |
| 🔴 ✅ **`/wines/` ＋ `/wine/*` 14 頁** | 🔴 **13 の単一畑について、AVA・土壌・初瓶詰年・味の記述を逐語で確定。**🔴 **`Les Noisetiers` も `Russian River Valley Pinot Noir` も**掲載されていない**ことを確認**<br>⚠️ 🔴 **`/wine/<未知のスラッグ>` は HTTP 200 で `/wines/` の内容を返す**ソフト 404** である（`les-noisetiers` `sonoma-coast-chardonnay` 等で確認）。**200 を「頁が存在する」と読んではならない** |
| 🔴 ✅ **`/press/`** | 🔴 **蔵のリリース頁 **137 件**（2013–2024）の URL を機械列挙。**🔴 **年別件数と製品別件数を確定し、`Les Noisetiers` / アペラシオン級 `Russian River Valley Pinot Noir` が **0 件**であることを確定** |
| ✅ **`/contact/`** | **`7095 Trenton Healdsburg Road, Forestville, CA 95436` ／ `707-657-7665` ／ `reservations@` `info@kistlervineyards.com` ／ 火〜土・予約制** |
| ✅ **`/visit/`** | **Trenton Roadhouse（Russian River Valley 南端）。「forty-eight-year story」。試飲 5 種 $175 / 7 種 $195 / 単一畑 7 種 $195 / パティオ $150 / 貸切 $250。Shelter Island（Pridwin Hotel）夏季レジデンシー** |
| ✅ **`/terms/` `/privacy/`** | **一般条項のみ。**🔴 **法人名の記載なし・`data mining` 条項なし（`CDX-45` 陰性）。**⚠️ **管轄が Napa County（テンプレート由来とみられる齟齬）** |
| ⚠️ **`/trade/`** | ⚠️ 🔴 **HTTP `302` → `/trade-login`。**🔒 **認証は試みていない。現行の技術資料はここにあるとみられるが未取得** |
| ⚠️ **`/credits/`** | 🔒 🔴 **`robots.txt` の `Disallow` により取得していない**（`D-2026-08-06-12`） |

### 📄 生産者著作・旧配信（**Internet Archive 経由。著作者は蔵自身**）

| 資料 | 取得した情報 |
|---|---|
| 📄 🔴 **`/trade/2009 Les Nois Sonoma Coast Tech Sheet.pdf`**<br>（111,431 B・1 頁・PDF 作成 `2011-06-03`・IA `2011-10-30` 収集） | 🔴 🔴 **OBP 行 1 の本体。**名の由来（toasted hazelnut）／位置づけ（`purposely crafted cuvee` / `regional nature` / `austere, low pH, high acid` / `driven by mineral characters as opposed to fruit`）／100% Chardonnay ／全房圧搾 ／樽内野生酵母 100% ／樽内 MLF 100% ／10 か月・新樽 30% ／無濾過無清澄 `2010-11-11` 瓶詰 ／**Alc. 14.1%** ／2011 年 3 月リリース ／公式ノート ／**`available at select restaurants around the world`**<br>🔴 🔴 **フロントラベルのボトルショット（600 dpi 実読）：`Kistler` / **`Sonoma Coast`** / `Les Noisetiers` / `2009` ＋ `419 barrels of this vintage were produced`**<br>🔴 **テキスト抽出と可視面レンダリングの両方で読み、完全一致を確認（`CDX-30` 検証）** |
| 📄 🔴 **`/trade/04LesNoisetiers.pdf`**<br>（42,871 B・1 頁・PDF 作成 `2005-11-23`） | 🔴 **`2004 "Les Noisetiers" Sonoma Coast Chardonnay`。**🔴 🔴 **構成畑を実名で公表した唯一の資料 ——`Vine Hill Vineyard` `Dutton Ranch` `Durell Vineyard` `Kistler Vineyard`**<br>🔴 🔴 **「**We produce this wine in order to be able to supply our **restaurant clients** …**」——レストラン向けであることの一次典拠**<br>🔴 **レターヘッド `Kistler Vineyards`（スクリプト体）。連絡先 `mfbixler@kistlerwine.com`（旧ドメイン）**<br>🔴 **`CDX-30` 検証済** |
| 📄 🔴 **`/trade/2009 Russian River Valley Pinot Noir tech Sheet.pdf`**<br>（92,468 B・PDF 作成 `2011-06-03`） | 🔴 🔴 **OBP 行 2 の候補①の本体。**見出し `2009 RUSSIAN RIVER VALLEY PINOT NOIR`／`lean ridges overlooking the Russian River Valley`／`three specific blocks, from two of our plantings on Goldridge soils`／100% Pinot Noir ／開放槽・**除梗** ／**新フレンチオーク 60%**（3 年気乾）＋ 1 年落ち 40% ／**14 か月** ／無濾過無清澄 `2010-12-17` 瓶詰 ／`available at select restaurants around the world`<br>🔴 **ボトル画像は無い（畑の写真のみ）。`CDX-30` 検証済** |
| 📄 🔴 **`/trade/2008 Russian River Valley Pinot Noir Fact Sheet.pdf`**<br>（119,639 B・PDF 作成 `2010-06-14`） | 🔴 **同上の 2008 年版。**🔴 **テイスティングノートが 2009 年版と**一字一句同一**であることを確認**<br>🔴 **`The wine was crafted with its presentation in the company of cuisine in mind.`**<br>🔴 **レターヘッド `Kistler Vineyards`（600 dpi 実読）。`CDX-30` 検証済** |
| 📄 **Internet Archive CDX（ドメイン全史）** | 🔴 **1,680 URL・重複除去後 1,659 パス。**🔴 **蔵が自ら配信していた PDF **14 件**の URL を特定（Les Noisetiers 2 件、RRV Pinot 2 件、単一畑ファクトシート 8 件、リリースレター 2 件、地図 1 件）**<br>🔴 **`Sonoma Coast Pinot Noir` に該当する URL が **0 件**であることを正規表現フィルタで確定** |
| 📄 **旧サイト `/pinot-noir/`（`2012-07-07`）** | 🔴 **当時のピノ 4 本：`Kistler Vineyard` / `Silver Belt Vineyard` / `Occidental Station Vineyard` / `Bodega Headlands Vineyard`。**🔴 **すべて単一畑。アペラシオン級の掲載は無い**<br>✅ **「**two small clustered low yielding clones that were imported from a **Grand Cru vineyard in Burgundy****」** |
| 📄 **旧サイト `/sonoma-coast/`（`2013-06-25`）／`/wines/chardonnay/sonoma-coast/`（`2015-11-27`）** | 🔴 **2013 年・2015 年時点で、サイトの製品構成はすでに**単一畑のみ**である。**🔴 **`Les Noisetiers` の掲載は無い**<br>✅ **Sonoma Coast の土壌記述（Gold Ridge 系・`noble sulfides`）** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **eCFR 27 CFR §4.23 / §4.25 / §4.26**<br>`ecfr.gov/api/versioner/v1/full/2026-08-01/title-27.xml?part=4&section=…` | 🔴 **3 条とも全文を実取得。**§4.23(a) 品種表示に産地表示必須／§4.23(b) **75%**／§4.25(e)(3)(ii) **85%**／🔴 🔴 **§4.25(e)(4) Overlap viticultural area appellations（本件の鍵）**／§4.25(e)(3)(iv) 州内 fully finished／§4.26(a)(2) `grew all of the grapes … owned or controlled`／§4.26(c) `Controlled by` の定義／§4.26(d) |
| 🔴 🏛 **eCFR 27 CFR Part 9（title-27 structure API）**<br>`ecfr.gov/api/versioner/v1/structure/2026-08-01/title-27.json` | 🔴 **Part 9 の **288 セクション**を機械列挙した（頭から数えたのではなく API が返す構造木を走査）。Batch 17 の 288 件と一致**<br>🔴 **本件に関係する AVA：**🔴 **`§9.66 Russian River Valley`**／🔴 **`§9.116 Sonoma Coast`**／`§9.29 Sonoma Valley`／`§9.102 Sonoma Mountain`／`§9.32 Los Carneros`／`§9.57 Green Valley of Russian River Valley`／`§9.283 West Sonoma Coast`<br>🔴 **⚠️ ブリーフから条番号を継承せず自ら列挙した** |
| 🔴 🏛 **Fish Friendly Farming 公認農場名簿**<br>`fishfriendlyfarming.org/watersheds-farms/north-coast/…` | 🔴 **`robots.txt` は `/watersheds-farms/` を許可（`Crawl-delay: 10` のみ。遵守した）**<br>🔴 🔴 **該当 5 流域（Russian River Valley / Sebastopol / Lower Russian River / Santa Rosa-Cotati / Sonoma Creek）を全取得し、`kistler` **0 件****<br>🔴 **陽性対照：Sebastopol 72 件・Sonoma Creek 44 件・Santa Rosa-Cotati 28 件・RRV 25 件・Lower RR 5 件の農場を ABC 順に完全に返す。`Winery:` 欄も Sebastopol 26 件・Sonoma Creek 30 件が埋まる。**→ **到達失敗ではない真の不在** |
| 🏛 **Verisign RDAP**<br>`rdap.verisign.com/com/v1/domain/…` | **`KISTLERVINEYARDS.COM` 1999-03-08 / 2027-03-08 / 2023-10-12 更新**<br>**`KISTLERWINE.COM` 2021-03-06 / 2027-03-06**<br>🔴 **`KISTLERWINES.COM` `KISTLERVINEYARD.COM` は `404`（未登録）** |

### 取得できなかったもの / 読めなかったもの（**到達できなかったことは不在の証拠ではない**）

- 🔴 🔴 **OBP の 2 本の**当該ヴィンテージ**（2024 Les Noisetiers / 2023 Russian River Valley Pinot Noir）の資料。**
  🔴 **蔵の現行 `/trade/` はログインゲート（`302 → /trade-login`）であり、🔒 認証は試みていない。**
  → 🔴 **本書が確定できたのは 2004 / 2008 / 2009 年の資料までである。「2024 / 2023 は存在しない」とは**一切言わない**。**
- 🏛 ⚠️ 🔴 **TTB Public COLA Registry。**`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do` は HTTP 200 だが中身は
  **bot チャレンジ**（`window["bobcmn"]` を含む Imperva 系スクリプト）。🔒 **回避は一切行っていない。**
  → 🔴 **`Les Noisetiers` および `Russian River Valley Pinot Noir` の COLA、fanciful name、permit 番号、法人名、
  承認ラベル画像は**すべて未取得**である。**（`CDX-46` の 3 度目の再現）
- 🏛 ⚠️ 🔴 **California Secretary of State。**`bizfileonline.sos.ca.gov/api/Records/businesssearch` が Incapsula により HTTP `403`。
  🔒 **回避していない。**→ **法人名・設立年・Bill Price の持分比率は未取得。**
- 🏛 ⚠️ **California ABC。**ライセンス照会経路が `404`。ライセンス番号・名義は未取得。
- 🏛 ⚠️ 🔴 **USDA Organic INTEGRITY。**検索 UI・API の 3 経路すべてが **JavaScript のシェル HTML**（約 9.5 KB）を返す。
  🔴 **Bergström 先例に従い、**JS シェルは証明された不在ではない**。オーガニック認証の有無は**判定していない**。**
- 🏛 ⚠️ 🔴 **CCOF 会員名簿。**Gravity Forms の POST 検索であり GET 列挙ができない。🔒 **フォーム送信は行っていない。**
  陽性対照を取れていないため、**いかなる結論も述べない**。
- ⚠️ 🔴 **`Russian River Valley Pinot Noir` のラベル。**技術資料 2 件にボトル画像が無く、COLA も塞がっている。
- ⚠️ 🔴 **`Les Noisetiers` の裏ラベル。**アルコール表示・亜硫酸表示・品種表示・bottled by 表示のいずれも未確認。
  🔴 **フロントラベルに `Chardonnay` の語が無いため、§4.23(a) の産地表示との対応は裏ラベルでしか検証できない。**
- ⚠️ **蔵元価格。**蔵は EC を持たず、割当リストと会員サイト（ログイン要）のみ。🔒 **認証していない。**
- ⚠️ 🔴 **`Les Noisetiers` と `Russian River Valley Pinot Noir` の初年・終了年（もしあれば）。**
- ⚠️ **17 畑の全リスト**（名前が取れたのは 13）、各畑の面積・所有形態（自社 / grower）。
- ⚠️ **`Occidental Station Vineyard` / `Bodega Headlands Vineyard`**（2012 年には存在したピノの畑）が現行ラインから消えた経緯。
- 🔒 **`/credits/`**（`robots.txt` `Disallow`）。

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Kistler Vineyards'` は **3 件**（`kistler-sonoma-coast-pn` / `kistler-les-noisetiers` / `kistler-vine-hill`）。
**レコード全文（JSON 全体）への部分一致 `kistler` は 4 件**（＋`hirsch-san-andreas-fault` の本文中の言及 1 件）。**
🔍 🔴 **3 件とも `vintage` は `"—"`。canonical 全体で `vintage` が `—` のレコードは **328 件（35.3%）**、
`NV` が 88 件、実ヴィンテージを持つのは 512 件である（`CDX-41` の数字を自ら再測定して一致を確認した）。**
🔍 **`producer` の distinct（空白除去後・非空）は **383**。**⚠️ **intake の evidence が言う「384 生産者」ではない。384 を引用しない。**
🔍 **USA レコードは 79 件、すべて `region = 'California'`。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 2 行。
`source_row_id` = `obp-beverage-2026-08:e9d797de90`（2024 Les Noisetiers / $210 / WHITE > SONOMA）／
`:297018925a`（2023 Russian River Valley Pinot Noir / $220 / RED > SONOMA）。
2 行とも `match_state` `unresolved`・`confidence 0.0`・`producer_state` `exact`・`vintage_state` `unresolved`・
`source_quality_flags = []`・`_collision_risk = LOW`。
行 1 は `cuvee_state` `alias`・`proposed_canonical_cuvee = "Les Noisetiers Chardonnay"`、
行 2 は `cuvee_state` `unresolved`・`proposed_canonical_cuvee = null`・`_parts.label = null`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~78%)
confidence: Medium-High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | ✅ 🔴 **canonical の生産者名 `Kistler Vineyards` を **5 経路**（`<title>` / 著作権表示 / サイト設定 JSON / PDF レターヘッド 2 件 / PDF 本文）で裏づけた。Batch 17 の `CDX-40` チェックは**陽性**である**<br>🔴 **創業年・創業者 2 名・持分取得（2008・Bill Price）・退任（2017 年末）・逝去（2017 年秋）・現責任者（Jason Kesner）をすべて蔵の逐語で確定。**🏛 **RDAP で 27 年の継続登録と 1 文字トラップ 2 件の不在を確認**<br>⚠️ **減点は法人名 ——CA SOS 403 ＋ TTB CAPTCHA ＋ 蔵の `/terms/` が社名を書かない ＋ 設定 JSON がテンプレート既定値のまま、の 4 重で塞がっている** |
| 🔴 **Overview** | 🔴 **High** | 🔴 **単一クローン方針という蔵の核心を逐語で確定。製品体系（単一畑 12＋2 とレストラン向け 2）を `/wines/` の実装と `/press/` 137 件の機械列挙から確定した** |
| ⚠️ **History** | ⚠️ **Medium-High** | ✅ 🔴 **1978 創業・畑ごとの初瓶詰年（1986/1988/1991/1994/1998/2002/2006/2009/2015）・2008 の 2 つの転機・2017 の 2 つの喪失を蔵の逐語で確定**<br>⚠️ 🔴 **減点は 1 点 ——**OBP の 2 本がいつ終わった（あるいは終わっていない）のかが取れていない**。2010–2013 の間にサイトから消えたことは Internet Archive で確定できたが、蔵は理由も時期も書いていない** |
| 🔴 **Location** | 🔴 **High** | 🔴 **13 畑を AVA・土壌・初瓶詰年の 3 点セットで確定。**🔴 **`Sonoma Coast`（§9.116）と `Russian River Valley`（§9.66）の重なりと §4.25(e)(4) を条文で押さえ、2004 年の 4 畑構成から「なぜ Sonoma Coast なのか」を法的に説明できるところまで到達した**<br>🔴 **canonical の `subregion` 3 件について attribute-provenance を個別に判定した（2 件裏づけあり・1 件は対象ワインごと証拠なし）** |
| ⚠️ **Farming** | ⚠️ **Medium** | 🔴 **蔵の主張が極端に薄いこと（`organic` `biodynamic` `sustainab*` `certif*` `Fish Friendly` `cover crop` すべて 0 件）を全文実測で証明した**<br>🏛 🔴 **FFF は陽性対照つきで**真の不在**を確定した**<br>⚠️ 🔴 **減点は 2 点 ——①USDA INTEGRITY が JS シェルで判定不能 ②CCOF が POST フォームで陽性対照を取れず判定不能。すなわち「認証が無い」ことの証明が**未完成**である。Joseph Phelps は 2 名簿とも開通したが、本件は 1 名簿しか閉じていない** |
| ⚠️ **Winemaking** | ⚠️ **Medium-High** | 📄 🔴 **OBP 2 行の**両方**に、蔵の per-vintage 技術資料が存在した。組成・搾汁/破砕・酵母・MLF・新樽比率・樽熟月数・無濾過無清澄・瓶詰日・アルコール・生産量（419 樽）を確定した**<br>🏛 🔴 **§4.23(b) / §4.25(e)(3)(ii) / §4.25(e)(4) / §4.26 を eCFR から実取得して当てはめた**<br>🔴 🔴 **減点は 1 点に集中するが大きい ——**資料が 2009 年のもので、OBP は 2024 / 2023 である**。15 年の隔たりを本書は埋められていない。この数字を卓上でヴィンテージ無しに言うことはできない** |
| ⚠️ **Style** | ⚠️ **Medium-High** | 📄 🔴 **2 本とも蔵の公式ノートを逐語で取得。**🔴 **さらに 2004 年版と 2009 年版のノートを並べて蔵の自己記述の変化（rich → austere）を特定し、2008/2009 の赤のノートが**一字一句同一**であることも実測した**<br>⚠️ **同じ理由（15 年の隔たり）で減点** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **`Les Noisetiers` のフロントラベルを 600 dpi で実読し、①`Sonoma Coast` の実在 ②`Russian River Valley` の不在 ③`Chardonnay` の不在 ④`Vineyards` の不在 ⑤`419 barrels` のラベル記載 を確定した**<br>🔴 **`label = null`（行 2）が **Batch 12 型でも Promontory 型でもない第 3 の顔**であることを、生産者側の候補 3 つを列挙して示した**<br>🔴 **`CDX-15` の実例として登録**しない**という判断を、証明されていないことを理由に明示した** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **`保有: ゼロ件` が Roumier 型であることをレコードの実値（`vintage: "—"` × 3 件）で決着させ、`CDX-41` の 328/35.3% を自ら再測定して一致を確認した**<br>🔴 **canonical の `description` を蔵の技術資料と逐語照合し、`全房発酵`（実際は `destemmed`）・`ニュートラル樽中心`（実際は新樽 60%）・`Old Wente Clone`（`Wente` 0 件）の 3 点を特定した**<br>🔴 **`kistler-sonoma-coast-pn` に 5 経路とも証拠が無いことを示した**<br>🔴 **canonical の `subregion` に Russian River Valley の 3 書式が共存することを実測した** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **13 項目。🔴「ロシアン・リヴァー・ヴァレーのシャルドネ」「入門ライン」「全房発酵」「ニュートラル樽」「オールド・ウェンテ・クローン」「どの畑の赤か断定」「オーガニック / ビオディナミ」「ビル・プライスが買収」「エステート・ボトルド」「2009 年の数字をヴィンテージ無しで言う」の 10 の誤りを塞いだ** |
| **総合** | ⚠️ 🔴 **Medium-High — staff-usable。ただし 1 点だけ卓上で断定してはならない。** | 🔴 **言えること：この蔵が何者か（1978 年・Steve Kistler ＋ Mark Bixler・シャルドネ単一クローン・ピノ 2 クローン・17 畑 5 アペラシオン・夜間収穫・St. Romain の樽材・Bill Price の持分・Jason Kesner）、`Les Noisetiers` が何であって何でないか（レストラン向けキュヴェであり入門ラインではない）、名の由来、2009 年の 2 本の造りと数値、ラベルに何と印字されているか、米国法が重なる AVA について何を定めるか。**<br>🔴 **言えないこと：2024 / 2023 ヴィンテージの実在と内容（`/trade/` がログインゲート）、法人名（4 重に塞がれている）、オーガニック認証の有無（2 名簿とも判定不能）、行 2 がどの畑のワインか（候補 3 つ）。**<br>🔴 🔴 **本ドシエの性格：Joseph Phelps が「per-vintage 資料が濃く、認証経路が両方向で開通し、法人同定だけが塞がっている」型だったのに対し、本件は「**per-vintage 資料が 15 年前で止まり、認証経路の半分が塞がり、法人同定も塞がっている。しかしそのすべてに理由があり、理由のほうが本ドシエの内容である**」型である。**<br>🔴 **本ドシエ最大の価値は 4 点 ——①**OBP の 2 行が、蔵自身が「レストラン向け」と書いた 2 本ちょうどであることを一次資料で特定した**こと ②**行 1 の産地について canonical が正しくメニューが誤っている**という、本シリーズで初めての向きを確定したこと ③`kistler-sonoma-coast-pn` に証拠経路が 1 本も無いことを 5 経路で示したこと ④`label = null` の**第 3 の顔**（生産者側に候補が複数あるため `unresolved` が正しい）を定式化したこと。** |

---

## Open Questions

1. 🔴 🔴 **`Les Noisetiers` は 2024 年も造られているのか。造られているなら産地表示は何か。**
   🔴 **蔵の公開資料は 2009 年で止まっている。現行サイトにも `/press/` 137 件にも無い。
   しかし蔵自身が「レストラン向け・別チャネル」と書いており、`/trade/` はログインゲートである。**
   🔴 **OBP は 2024 年・$210 で載せている。実在する蓋然性は高い。**
   🔴 **決定的な問い：**ラベルの産地表示は `Sonoma Coast` のままか、`Russian River Valley` に変わったか。**
   → 🔴 **物理ラベル案件。あるいは蔵への直接照会案件。**卓上でこのワインの産地を口にするのは、これが解けるまでリスクである。**

2. 🔴 🔴 **OBP 行 2 は、3 つの候補のどれか。**
   🔴 **① アペラシオン級 `Russian River Valley Pinot Noir`（2008/2009 の技術資料あり、以後の記録なし）
   ② `Laguna Ridge Vineyard` Pinot Noir（`2023-laguna-ridge-pinot-noir-russian-river-valley` が実在）
   ③ `Silver Belt Vineyard` Cuvée Natalie（`2023-cuvee-natalie-pinot-noir` が実在）。**
   🔴 **ボトルを見れば 1 秒で決まる（畑名の語があるか、無いか）。本バッチで最も費用対効果の高い物理確認である。**
   → 🔴 **物理ラベル案件。**

3. 🔴 **`Sonoma Coast Pinot Noir`（canonical `kistler-sonoma-coast-pn`）は実在したのか。**
   🔴 **本調査の 5 経路（現行サイト / press 137 件 / 2012 年の旧頁 / 旧 trade PDF 14 件 / CDX 1,659 パス）で 0 件である。**
   ⚠️ **ただし蔵は 2012 年時点で `Occidental Station` `Bodega Headlands` というソノマ・コースト側のピノ畑を持っていた。
   当時のアペラシオン級ボトルが存在した可能性は否定できない。**
   → 🔴 **canonical レコードの来歴を確認する案件。誰が、どの資料からこのレコードを作ったのか。**

4. 🔴 **蔵のシャルドネのクローンは何か。**
   🔴 **蔵は「one heritage clone」「20 世紀前半にブルゴーニュから輸入された親株」としか書かず、名前を出さない。**
   🔴 **canonical は「Old Wente Clone」と断定するが、蔵の全資料に `Wente` は 0 件である。**
   → 🔴 **蔵への照会案件。第三者媒体では埋めない。**

5. ⚠️ 🔴 **canonical 昇格時の設計。**
   **① 3 件とも `vintage: "—"` のキュヴェレコードである。2024 / 2023 のボトルを昇格させるとき、
   このレコードを上書きするのか、下位にボトルレコードを作るのか（Batch 17 と同じ問い）。**
   **② `subregion` —— Russian River Valley が canonical 内で **3 書式**（`Sonoma County — Russian River Valley` /
   `Sonoma County — Russian River Valley (Westside Road)` / `Russian River Valley — Vine Hill Vineyard`）で共存している。
   統一書式を決めないと文字列一致による解決は必ず失敗する。**
   **③ 行 1 の `subregion` を canonical の `Sonoma Coast`（ラベル準拠）にするのか、メニューの `Russian River Valley` に
   合わせるのか。**🔴 **本書の立場は「ラベル準拠＝canonical のまま」である。**
   → 🔒 **スキーマ／方針の判断であり本書では決めない。**

6. ⚠️ 🔴 **蔵の農法認証の有無。**
   🔴 **FFF は陽性対照つきで真の不在を確定した。**
   ⚠️ 🔴 **しかし USDA Organic INTEGRITY（JS シェル）と CCOF（POST フォーム）は判定できていない。**
   🔴 **Joseph Phelps の教訓（登録簿が蔵の沈黙を補った）に照らせば、蔵が何も言わないことは認証が無いことを意味しない。**
   → **日を改めて別経路（INTEGRITY のデータダウンロード、CCOF の公開 CSV など）で再試行する価値がある。**

7. ⚠️ 🔴 **法人名と Bill Price の持分。**
   🔴 **蔵は「purchased an **interest** in Kistler Vineyards from Steve in 2008」としか書かない。比率も、その後の変動も不明である。**
   ⚠️ **CA SOS（Incapsula 403）・TTB COLA（bot チャレンジ）・CA ABC（404）がいずれも塞がっている。**
   🔴 **`/terms/` は社名を書かず、サイト設定 JSON はテンプレート既定値（`COMPANY NAME LLC`）のままである。**
   → **日を改めた再試行に価値がある。**

8. ⚠️ **`Occidental Station Vineyard` と `Bodega Headlands Vineyard`。**
   🔴 **2012 年には蔵のピノ 4 本のうち 2 本がこの 2 畑だった。現行の 14 の畑頁に両方とも無い。**
   🔴 **蔵は経緯をどこにも書いていない。**
   → **蔵への照会案件。第三者媒体では埋めない。**

9. ⚠️ 🔴 **`Les Noisetiers` の裏ラベル。**
   🔴 **フロントラベルに `Chardonnay` の語が**無い**（600 dpi 実読）。**
   🏛 **§4.23(a) は品種名を型式表示に使う場合に産地表示を求めるが、そもそも品種名がフロントに無い。
   裏ラベルに品種表示があるのか、それとも品種を名乗らないワインなのかは未確認である。**
   ⚠️ **本書はこれについて何も主張しない。TTB COLA が塞がっているため、ラベル全体を見る経路が無い。**

10. ⚠️ **`McCrea Vineyard` の土壌 —— 蔵の同じ 1 頁が 2 通り書く。**
    🔴 **見出しは「**Sonoma volcanics and **silica****」、本文は「**Sonoma volcanics and **limestone****」。**
    🔴 **Batch 16 が「生産者自身の資料が自己矛盾する」形として記録したものと同型である。OBP の 2 本には関係しないが、
    この蔵の資料も一様ではないという証拠として記録する。**
