# Dunn Vineyards

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 0 件である。928 レコードの export 全体を機械走査し、
> `producer` 完全一致・`producer` 部分一致・レコード全文（JSON 全体）部分一致のいずれにおいても
> `dunn` を持つ生産者レコードは 0 件であることを実測した。canonical の distinct producer は **383**（実測）。OBP は 2 行。**
> 🔒 **canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`dunnvineyards.com` 本体・`members.dunnvineyards.com`（蔵の EC）の配信内容）
> `📄` **生産者著作だが現行サイトから消えている資料** —— **Internet Archive 経由で回収した旧 `dunnvineyards.com`（2007 年版・2014 年版・2019/2020 年版）**
> `🏛` **公的登録簿／規制一次資料** —— **eCFR API（27 CFR §9.23 Napa Valley／§9.94 Howell Mountain／§4.25 Appellations of origin）／Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 一次資料: **`https://www.dunnvineyards.com/`**
> 走査元: 🔴 **`robots.txt` は生きていた（HTTP 200・実取得）——中身は `User-agent: *` ＋ `Crawl-delay: 10` の 2 行のみ。
> **`Sitemap:` 行は無い。`Disallow` も無い。**
> 🔴 **標準的なサイトマップ経路 8 本（`/sitemap.xml` `/sitemap_index.xml` `/sitemap-index.xml` `/wp-sitemap.xml`
> `/sitemap1.xml` `/sitemap.xml.gz` `/sitemap.txt` `/page-sitemap.xml`）を `Crawl-delay: 10` を守って機械列挙した。
> 全滅。**さらに Internet Archive に残る `https://www.dunnvineyards.com/sitemap.xml`（2024-06-01 取得）の実体を回収したところ、
> **本文が `/contact/` `/wines/how-to-remove-wax/` と md5 まで完全一致する 5,830 B の汎用ページ**であった。
> → 🔴 **`sitemap.xml` は soft-404 である。**NEXT_ACTIONS の「Dunn にサイトマップは無い」は**確認された**。**
> 🔴 **したがって本件は tech-sheet 経路ではなく**不在証明経路**の検証である。実際に走ったのは Internet Archive CDX
> （`matchType=domain` で **639 URL**・うち HTML **209 capture**・🔴 **PDF は 0 件**）であり、
> そこから生産者著作ページ **23 本・本文合計 164,431 字**を回収して機械走査した。**
> ⚠️ 🔴 **`www.dunnvineyards.com` は最初の 1 リクエスト（`robots.txt`）が 200 で返った後、
> 以後すべて **HTTP 403**（75,193 B の汎用 403 ページ・ベンダ識別子なし・support ID なし）になった。
> 自分の連続リクエストによる rate limit の可能性を排除できない。**回避は一切行っていない。**
> 現行サイトの本文は **Internet Archive の 2026-02-15 capture**（`📄`ではなく現行世代の内容）から取得した。**
> 🔴 **`CDX-45` は本件では**成立しない**。`members.dunnvineyards.com/robots.txt` は
> `Disallow: /credits/` の 1 行のみ（🔒 **`/credits/` は取得していない**）。
> `/terms`（13,773 字・Last Updated 2021-09-01）を機械走査した結果、
> `scrap` 0 / `crawl` 0 / `robot` 0 / `spider` 0 / `data min` 0 / `text and data` 0 / `harvest` 0 / `automated` 0 /
> `database right` 0。知的財産条項は「Reproduction is prohibited other than in accordance with the copyright notice」のみで、
> **robots.txt より厳しい条項は存在しない**。本書は蔵の文章を長文引用していない。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— OBP 2 行の `Napa Valley Cabernet Sauvignon` / `Howell Mountain Cabernet Sauvignon` は
> **キュヴェ名ではない**。産地呼称（appellation）である。蔵自身の言葉で決着した。**
>
> 📄 🔴 **蔵の旧サイト `/wines/current-releases/`（2014-10-20 capture）と `/wines.htm`（2007-05-27 capture）が、
> **7 年離れた独立 2 capture で逐語同文**でこう書く ——
> 「**Dunn Vineyards produces **two labels**, Howell Mountain and Napa Valley. Both wines are one hundred percent cabernet sauvignon.**」**
> ✅ 🔴 **現行サイト（`/wines/` 2025-08-10 capture）も同じ構造を保つ ——見出しは `Howell Mountain Cabernet` と `Napa Valley Cabernet` の 2 つだけで、
> 固有名は 1 つも付かない。「**Both of our wines are 100% Cabernet Sauvignon aged 32 months in 100% new French oak.**」**
> 🔴 **決定的な機械実測：回収した生産者著作 164,431 字において
> **`cuvee` 0 件 / `cuvée` 0 件 / `proprietary` 0 件 / `estate bottled` 0 件**。**
> 🔴 **蔵はこの 2 本に固有名を与えていない。「ラベル（label）」という語で 2 本を呼び分けている。**
>
> 🔴🔴 **しかも「蔵が固有名を付けないのは単に付けない流儀だから」ではない —— **付けるときは付ける**ことが同じ資料で証明できる。**
> ✅ 🔴 **蔵自身の `/tasting-notes/`（2024-03-01 capture）のナビゲーションは、蔵の銘柄区分を 5 つ列挙する ——
> `Howell Mountain` / 🔴 **`Howell Mountain Reserve El Camino`** / 🔴 **`Howell Mountain — Trailer Vineyard`** / `Napa Valley` / `Petite Syrah`。**
> 🔴 **`El Camino`（Randy のトラックの名。Frank Vineyard の 2 区画から。少量）と `Trailer Vineyard`（2012・2013 のみの樽選抜）は
> **固有名を持つ**。この 2 本と対比したとき、`Howell Mountain` と `Napa Valley` に固有名が無いのは
> **表記漏れではなく蔵の設計**であることが確定する。**
> → 🔴🔴 **本書の判定：OBP 2 行の正しいモデルは **`producer + appellation + varietal`、cuvée は存在しない**。**
> 🔴 **`_parts.label = null` は matcher のバグではない。**ラベル位置に載る文字列が実在しないという、
> 世界の側の事実を正しく写している。**欠陥は「キュヴェ文字列を要求するスキーマ」の側にある。**
> 🔴 **Batch 14 の「1 つの欠陥の 3 つの顔」は、本件では **cuvée-optional** という 1 語で言い切れる ——
> `cuvée` は **nullable でなければならない**。null のとき、一意キーは `producer × appellation × varietal × vintage` に落ちる。**
> 🔒 **これは報告のみ。エンジニアリングは一切行っていない。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— `Ark` 先例の**裏返し**が起きている。Dunn では canonical ではなく**メニューが正しい**。**
>
> 🔴 **Batch 9 の `Ark`：canonical が `subregion = "Napa Valley — Howell Mountain"` と書いたが、
> 🏛 ラベルは `NAPA VALLEY` のみで、`Howell` は生産者資料 0 件・TTB 105 件中 0 件だった。**
> 🔴 **本件は逆である。Dunn では **Howell Mountain がラベルに実在する**ことを、蔵が自分で明記している ——**
> 📄 🔴 **「**The Howell Mountain wine label reads **both the sub appellation- Howell Mountain as well as the appellation Napa Valley**.
> The Napa Valley label **only reads Napa Valley**.**」（`/wines.htm` 2007 ＋ `/wines/current-releases/` 2014・逐語同文）**
> 📄 🔴 **加えて瓶の外形も違う ——「**The Napa Valley has a **foil seal**, whereas the Howell Mountain has been **hand dipped in red wax**.**」**
> ✅ **現行サイトも wax を維持する（「a distinctive bottle that is hand dipped in red wax」）。**
> → 🔴 **`Ark` の轍は踏んでいない。**「Howell Mountain がラベルに無い」という Ark の所見を本件に転用してはならない。**
> ⚠️ 🔴 **ただし限界を明示する：この「ラベルに何が刷ってあるか」の記述は **2007 年版と 2014 年版の蔵のコピー**であり、
> **2022 年産の実ボトルでは検証していない**。TTB COLA が本走で 3 回とも bot チャレンジされたためである（下記）。**
>
> 🏛 🔴 **入れ子構造は継承せず、条文から列挙した（Batch 18 が Sonoma Coast / Russian River で §9.66・§9.116 を列挙したのと同じ手順）。**
> 🏛 **eCFR structure API（`title-27` / `2026-07-06` 版）で 27 CFR part 9 の **288 section** を全列挙し、
> **`§9.23 Napa Valley`** と **`§9.94 Howell Mountain`** を機械同定した。**
> 🏛 🔴 **`§9.94(c)` 逐語：「**The Howell Mountain viticultural area is located in Napa County, California, and **is part of the Napa Valley viticultural area**.**」
> → **入れ子は推測ではなく条文の明文である。**（`[T.D. ATF-163, 48 FR 57487, Dec. 30, 1983, as amended by T.D. ATF-249, 52 FR 5960, Feb. 27, 1987]`）**
> 🏛 🔴 **`§4.25(e)(3)(ii)` 逐語：「**Not less than **85 percent** of the wine is derived from grapes grown within the boundaries of the viticultural area.**」**
> → 🔴 **この 2 条を重ねると、蔵の記述の意味が確定する ——**
> **① Howell Mountain の果実は同時に Napa Valley の果実でもある（§9.94 の入れ子）。
> よって Howell Mountain 100% の酒は、`Howell Mountain` とも `Napa Valley` とも**合法に**名乗れる。
> ② 逆は成り立たない。`Napa Valley` 側は「valley floor 果実を up to 15%」含むため、
> Howell Mountain 比率が 85% を下回りうる。§4.25(e)(3)(ii) の 85% 線を割った瞬間 `Howell Mountain` は名乗れない。**
> ⚠️ 🔴 **蔵の「**up to 15%**」という数字と、条文の非 AVA 許容枠 15%（＝100−85）が一致することは**実測された一致**である。
> 本書は蔵の意図（狙って 15% にしているのか）については**何も主張しない**。条文解釈も行わない。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— canonical における Dunn は **conflict ではなく gap** である。Abreu / Soter と同型。**
>
> 🔍 🔴 **機械走査の結果（928 レコード・producer 完全一致／producer 部分一致／レコード全文部分一致の 3 通り）：**
>
> | 検索語 | producer 完全一致 | producer 部分一致 | レコード全文部分一致 | 判定 |
> |---|---|---|---|---|
> | **`dunn`** | 🔴 **0** | 🔴 **0** | ⚠️ **1** | 🔴 **1 件は衝突。`egly-ouriet-grand-cru-2015` の `obp_note` / `obp_note_en` に載る評論家名 **`Jeb Dunnuck`** である。Dunn Vineyards とは無関係**（Bollinger agent の `bolling` / `Claude Bolling` と同型の短文字列衝突） |
> | **`Howell`** | **0** | **0** | **3** | 🔍 **`bond-melbury`（`subregion` に実値）／`bond-quella`（`description` 内の言及のみ）／`hundred-acre-ark`（`subregion`・`classification` に実値）。いずれも Dunn ではない** |
> | **`Trailer`** | **0** | **0** | 🔴 **0** | 🔴 **蔵の `Trailer Vineyard` 銘は canonical に一切存在しない** |
> | **`Retro`** | **0** | **0** | 🔴 **0** | 🔴 **Mike & Kara Dunn の `Retro Cellars` も canonical に一切存在しない** |
>
> → 🔴 **真のヒットは 0 件。**Dunn Vineyards は canonical に**存在しない**。canonical と争っていない。**
> 🔴 **intake の evidence 文字列「canonical **384** 生産者に一致・別名・近似いずれも無し」は、
> **判定は正しいが分母が誤っている**。実測の distinct producer は **383** である。**384 を引用してはならない。**
> （このずれは本バッチ以前から intake 側に固定されている既知の欠陥であり、本書は**記録のみ**行う。）
>
> 🔍 🔴 **canonical の region 語彙は Howell Mountain を表現**できない**（再実測）：**
> 🔴 **`country == 'USA'` は **79 レコード**。**`region` は **79 件すべて `California`** の 1 値のみ。**
> 🔴 **`appellation_id` は **79 件すべて `None`**（＝産地の正規化 ID は 1 件も存在しない）。**
> 🔴 **AVA を担っているのは自由文字列の `subregion` だけで、79 レコードに対し **38 種**の値がある（ほぼ 1 レコード 1 値）。
> 表記は `Napa Valley — Howell Mountain` のような em-dash 連結であり、`Napa Valley — Atlas Peak / Coombsville` や
> `Napa Valley — Knights Valley / St. Helena` のような**複数 AVA をスラッシュで詰め込んだ値**まで混在する。**
> → 🔴 **`Howell Mountain` は「入れ子 AVA」としては表現されておらず、親子関係を機械的に辿る手段が canonical に無い。**
> 🔴 **`§9.94` が条文で保証している「Howell Mountain ⊂ Napa Valley」という関係を、canonical は**構造として持っていない**。**
> 🔒 **`REGISTER.md` には書いていない。判定の報告のみ。**
>
> ---
>
> ⚠️ 🔴 **取得できなかった経路（不在証明の陽性対照つき。詳細は §Sources）**
> 🔴 **① TTB COLA —— 3 回とも bot チャレンジ。**`publicSearchColasBasic.do` の**検索フォーム自体は 1 度 200 で取得できた**
> （フィールド `searchCriteria.dateCompletedFrom` / `dateCompletedTo` / `productOrFancifulName` / `productNameSearchType` /
> `classTypeFrom` / `classTypeTo` / `originCode` を機械抽出）。**だが検索 POST は毎回 CAPTCHA に落ちた。**
> support ID = `5964387807082318873` / `5964387807080963480` / `5964387807080963912` / `5964387807083372459`。
> 🔒 **回避は一切行っていない。**本バッチの TTB 成功率は **0/3**（Champagne 2 件＋本件）。**
> 🔴 **② California SOS（`bizfileonline.sos.ca.gov`）—— **Imperva/Incapsula の 403**。
> `incident_id=220000040139839434-406697106176999693`。🔒 **回避していない。**
> （ブリーフは「Akamai bot-challenged」と記録していたが、**実測されたのは Incapsula である**。次バッチはこちらを記録すること。）**
> 🔴 **③ CCOF 事業者名簿 —— `robots.txt` が `Disallow: /wp-json/` と `Disallow: /?rest_route=` を明示。
> 🔒 **名簿 API を叩いていない。**取得しなかったものとして記録する。**
> 🔴 **④ USDA Organic INTEGRITY —— API エンドポイントを同定できず、どの試行も SPA の HTML シェル（9.5 KB）を返した。「未取得」。**
> 🔴 **陽性対照：同一セッション・同一 HTTP スタックで eCFR API（1,267,845 B）・Verisign RDAP・Internet Archive CDX（639 行）・
> `members.dunnvineyards.com`（robots 200 / terms 45,249 B / home 52,141 B）はすべて 200 で取得できている。到達失敗ではない。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Dunn`**（`source_producer_raw`）。表記ゆれ 0・`source_quality_flags` 空 |
| **Canonical Name** | 🔍 🔴 **存在しない。**`proposed_canonical_producer: null` / `producer_state: unresolved` / `confidence 0.0`（2 行とも） |
| 🔴 **蔵の正式表記** | ✅ **`Dunn Vineyards`。**全頁の `<title>`（`Dunn Vineyards: The Wine` 等）／フッター著作権表示 `© 2025 Dunn Vineyards`／EC の `company_name: "Dunn Vineyards"` が一致<br>⚠️ 🔴 **OBP の `Dunn` は蔵の正式名の**短縮形**である。ワインリスト上の慣用としては通るが、canonical の producer キーにするなら `Dunn Vineyards` が正しい** |
| 🔴 **ラベル上のブランド名** | ⚠️ 🔴 **実ボトルでは未検証（TTB COLA が 3 回とも遮断）。**<br>📄 🔴 **蔵の記述としては確定している ——「**The Howell Mountain wine label reads both the sub appellation- Howell Mountain as well as the appellation Napa Valley. The Napa Valley label only reads Napa Valley.**」（2007 年版・2014 年版で逐語同文）**<br>📄 **封緘も違う ——`Napa Valley` は **foil seal**、`Howell Mountain` は **hand-dipped red wax**** |
| 🔴 **法人名** | ✅ 🔴 **`Dunn Vineyards LLC`。**🔴 **典拠は蔵自身の EC 設定 —— `members.dunnvineyards.com` が配信する Commerce7 の店舗コンフィグ JSON に `"legal_entity":"Dunn Vineyards LLC"` が入っている。**これは第三者名簿ではなく蔵の自己申告である**<br>⚠️ 🔴 **🏛 州登録簿での裏取りは**できていない**（California SOS が Incapsula 403）。したがって **entity number 粒度での同定は未達**である |
| ⚠️ 🔴 **同姓の別法人（`CDX-43`）** | ⚠️ 🔴 **本走では**列挙できなかった**。California SOS が遮断されたため、`Dunn` 姓の法人を州登録簿で数えていない。**「同名法人が無い」とは一切言わない**<br>🔴 **ただし**同一敷地内**の別ブランドは蔵自身が明記している —— `Retro Cellars`（Mike Dunn と Kara Pecota Dunn が **2003 年**に設立。`Lake` 畑の `Los Abuelos` 区画と `Park Muscatine` の Petite Sirah を使い、**Dunn の施設で醸造される**）。🔴 **`retrocellars.com` は蔵のトップページから外部リンクされている**<br>🔴 **したがって「Dunn の畑・Dunn の施設で造られたが Dunn Vineyards ではないワイン」が実在する。**`CDX-43` の「姓は生産者キーではない」は本件で**強く**成立する<br>⚠️ 🔴 **さらに Kara Pecota Dunn は `Robert Pecota Winery`（Calistoga）の娘であり、蔵は本人紹介でそう書く。**`Dunn` と `Pecota` の 2 家系が 1 人の人物で交差している** |
| 🔴 **所在** | ✅ 🔴 **`PO Box 886, Angwin, CA 94508` ／ `(707) 965-3642` ／ `outreach@dunnvineyards.com`**<br>🔴 **現行サイト・EC の `/terms`・EC のコンフィグ JSON（`company_phone: "7079653642"` / `company_email`）の 3 経路が一致**<br>📄 **旧サイトの電話も `707-965-3642` で同一（2014 年版）**<br>⚠️ 🔴 **これは**私書箱**である。ワイナリー実体は Angwin（Howell Mountain）にあると蔵が書くが、**番地は公表されていない** |
| 🔴 **創業者** | ✅ **`Randy Dunn` と `Lori Dunn`。**🔴 **Randy は UC Davis 卒（📄 2007 年版が「Graduated from UC Davis in 1975」と書く）で、**`Caymus Vineyards` の最初の enologist** として経歴を始めた（✅ 現行 `/family/`） |
| 🔴 **現在の体制** | ✅ **`Mike Dunn`（Randy と Lori の長男。生産全体を統括。2002 年からセラーを刷新）**<br>✅ 🔴 **`Ted Kizor` —— 2020 年 3 月入社、🔴 **2023 年から「Dunn Vineyards' official winemaker」**（UC Davis V&E 卒。Ridge・Joseph Swan を経て）**<br>✅ 🔴 **`Lily Mirabelle Freedman` —— 2023 年に GM 就任。**蔵史上初の非家族の統括者**（Acker Wines・Colgin Cellars を経て）**<br>✅ **`Alex Dunn`（Mike の子。2022 年から常勤。regenerative agriculture への移行と畑の統括）／`Kristina Dunn-Buchanan`（Cal Poly SLO・Wine & Viticulture 学士）**<br>✅ **`Raul Martinez`（1987 年入社・蔵の第 1 号従業員・vineyard manager）／`Erin Begerow`（1994 年 10 月からオフィス）／`Marcos Olivera`（2005）／`Fernando Olivera`（2015）** |
| ⚠️ 🔴 **2022 年産の醸造責任者** | ⚠️ 🔴 **蔵の記述からは**一意に決まらない**。`Ted Kizor` が「official winemaker」になったのは **2023 年**、Alex Dunn の常勤化が **2022 年**、そして `Mike Dunn` が「oversees the production」であり続ける。**2022 年収穫の担当者を蔵は名指ししていない**。断定しない |
| 🔴 **所有** | ✅ 🔴 **Dunn 家。**「**Three generations into a family business**」「**We are fortunate to own and farm 42 acres on Howell Mountain**」。🔴 **外部資本・持株会社・グループへの言及は生産者著作 164,431 字で **0 件**（`acquire` `holding` `group` `investor` すべて実質 0）。Philipponnat 型の「沈黙」ではなく、**自ら家族経営と繰り返し書く**型である** |
| 🔍 **canonical id** | 🔍 🔴 **0 件。**`Dunn` `Dunn Vineyards` `Howell` `Trailer` `Retro` のいずれでも真のヒット無し |
| 🏛 **ドメイン** | 🏛 **`DUNNVINEYARDS.COM` — Verisign RDAP：登録 **`2004-01-10`**／満了 `2027-01-10`／最終更新 `2026-01-10`／NS `NS57/NS58.DOMAINCONTROL.COM`（GoDaddy）／status は client* 4 種のロック**<br>⚠️ 🔴 **`CDX-43` の変種を実測した：**Internet Archive の CDX は、2002〜2003 年の `dunnvineyards.com` が
**ワイナリーのサイトではなかった**ことを示す。`/horoscope/horoscope.asp` `/finance/finance.asp` `/games/games.asp` `/maps/maps.asp` `/results/results.asp?KeyWords=Loans` などが並び、
2003-02-03 時点の `robots.txt` は **`Netster` のドメインパーキング用 404 スクリプト**を返している（`top.location.replace("http://in.netster.com/Index.asp?Site=ZHVubnZpbmV5YXJkcy5jb20=")`）<br>🔴 **すなわち **RDAP の登録日 2004-01-10 より前のアーカイブは蔵のものではない**。ドメインは生産者キーではない |

---

## Overview

✅ **アメリカ、カリフォルニア州ナパ・ヴァレー、**Howell Mountain**（ナパ・ヴァレー内の入れ子 AVA）。
所在はナパ郡の山上の町 **Angwin**。谷底ではなく、霧の層より上にある。**

✅ 🔴 **蔵の自己規定（現行サイト冒頭・逐語）：**
✅ **「**Little has changed at Dunn Vineyards since its founding in 1979… Iconoclasm and doing things the "Dunn way" are synonymous
in this pocket of Angwin on Howell Mountain.**」**
✅ **「**There remains an untouched feeling to this place, hidden, just down the road from shiny new wineries full of fancy winemaking equipment.
Rustic and bordering on industrial …**」**

✅ 🔴 **`meta description`（アーカイブされた蔵のトップページ・2022 年版）：
「**Highly acclaimed Cabernet Sauvignon from Howell Mountain in the Napa Valley since 1979.**」**

### 🔴 製品体系（✅ 蔵自身の `/tasting-notes/` ナビゲーションの機械列挙から確定）

| 銘柄区分（蔵の見出し） | 中身 | 位置づけ |
|---|---|---|
| ✅ 🔴 **`Howell Mountain`**（＝`Howell Mountain Cabernet`） | 🔴 **Howell Mountain 果実 **100%**。100% Cabernet Sauvignon**<br>📄 **年産 約 2,500 ケース（2007／2014 年版の記述）** | 🔴 **蔵の signature wine。**🔴 **OBP 行 2 はここ。**🔴 **固有名は無い** |
| ✅ 🔴 **`Napa Valley`**（＝`Napa Valley Cabernet`） | 🔴 **自社 Howell Mountain 果実 ＋ **購入した valley floor 果実 up to 15%**。100% Cabernet Sauvignon**<br>📄 **年産 約 1,500 ケース（同上）** | 🔴 **1982 年に追加された 2 本目。**🔴 **OBP 行 1 はここ。**🔴 **固有名は無い** |
| ✅ 🔴 **`Howell Mountain Reserve El Camino`** | 🔴 **`Frank` 畑の歴史的 2 区画から。少量** | 🔴 **固有名を持つ。**この存在が「上 2 本に固有名が無いのは設計である」ことの対照実験になる |
| ✅ 🔴 **`Howell Mountain — Trailer Vineyard`** | ✅ 🔴 **「**In 2012 and 2013, a barrel selection from this site was bottled separately to celebrate these old vines before it was replanted**」——**2012 年と 2013 年のみ**** | 🔴 **同上。単一畑の樽選抜。**2013 年収穫後に旧木を抜去** |
| ✅ **`Petite Syrah`** | ⚠️ **蔵のナビにこの区分があるが、現行 `/wines/` は Cabernet 2 本しか説明していない**<br>🔴 **`Lake` 畑の `Los Abuelos` 区画（1 acre・2005 年植樹の Petite Sirah と Peloursin）は **`Retro Cellars` 用**であると蔵が明記する** | ⚠️ 🔴 **Dunn 名義の Petite Sirah が現在も出ているのか、`Retro Cellars` へ移ったのかを蔵の資料は明示しない**<br>⚠️ **2020 年版のナビは `Petit Syrah`、2024 年版は `Petite Syrah` と綴りが揺れる** |

🔴 **「`Howell Mountain` はキュヴェか、産地か」——本件の答えは明確である。**
🔴 **①🏛 **27 CFR §9.94 が定める法定の viticultural area 名**である ②蔵はそれを**ラベルの産地欄**に刷る
③蔵はそれを**銘柄の呼び名としても使う**が、固有名を与えたことは一度もない ④固有名を与えるとき（`El Camino`・`Trailer Vineyard`）は
**Howell Mountain の後ろに足す**。**
→ 🔴 **本書の判定：`Howell Mountain` は **産地名であり、かつ蔵が銘柄名として流用している法定名称**である。
`Clos des Goisses`（畑名かつキュヴェ名かつ小レンジ）とも `Insignia`（純粋なキュヴェ名）とも違う **第 4 の型 —— 「キュヴェ不在型」**である。**

🔍 **THÉSEUS における状態は「2 行に対して canonical 0 レコード」。過大でも過少でもなく、**空**である。**

---

## History

⚠️ **前置き。蔵は年表頁を持たないが、現行トップページ・`/story/`（2019 年版）・`/place/`・`/family/`・
📄 `/about.htm`（2007 年版）が年を明示する記述を持つ。本節はそれらの記述だけで構成する。
🔴 **世代の違う蔵のコピー同士が食い違う箇所があり、そこは両方残す。****

| 年 | 出来事 | 典拠 |
|---|---|---|
| ⚠️ 🔴 **1972 / 1978** | ⚠️🔴 **原初の土地の取得年が蔵の資料で食い違う。**<br>📄 **2007 年版：「**In **1972** Randy and Lori purchased the original vineyard property. … a total of 14 acres. Only five of those acres at the time were vineyard.**」**<br>✅ **2019 年版 `/story/`：「**In **1978** Randy and Lori purchased a 14-acre parcel in Angwin with about 5 acres of Cabernet vines on it.**」**<br>✅ **現行版：「**Lori and Randy Dunn purchased 14 acres on Howell Mountain in **1978**, with five acres of Cabernet Sauvignon vines **already planted**…**」＋「**the original parcel that Randy and Lori purchased in 1978 **with plantings from 1972**.**」**<br>→ 🔴 **現行版が両方を統合している（**取得 1978・植樹 1972**）。2007 年版の「1972 に取得」は蔵の旧コピーの誤りと解するのが自然だが、**本書は断定しない**。両方記録する** | 📄 ✅ |
| 🔴 **1978** | 🔴 **同年、Randy が隣接する `Harry Frank`（現行版では `Henry Frank`——⚠️ **蔵の中で名が揺れる**）の区画の栽培と果実買取を引き受ける** | ✅ 📄 |
| 🔴🔴 **1979** | 🔴 **最初の収穫。**「**That first harvest yielded 9 tons of fruit from these two vineyards. Randy purchased an additional 3 tons from the **Beatty Ranch** and Dunn Vineyards was underway.**」<br>🔴 **蔵はこの年を創業年とする（`since its founding in 1979` / `Since 1979`）** | ✅ `/story/`・現行版 |
| 🔴 **1981** | 🔴 **初リリース ——「**660 9-liter cases of **1979 Dunn Vineyards Howell Mountain Cabernet Sauvignon**, which were sold via newsletter in 1981**」**<br>⚠️ **同じ 2019 年版 `/story/` は「**In 1981, the winery was officially bonded**」とも書く。**創業 1979 と bonded 1981 は両立する（別の事実）**が、蔵は説明していない** | ✅ 現行版・`/story/` |
| 🔴🔴 **1982** | 🔴 **`Napa Valley` ボトリングの追加 ——「**In 1982, Dunn Vineyards' Napa Valley Cabernet was introduced as an **additional bottling**, encapsulating the plush, fruit-driven characteristics of Napa Valley's floor in contrast to the tannin-laced, mineral Howell Mountain wine. **Both wines have always been made in an identical manner. 100% Cabernet Sauvignon. Aged 32 months in new French oak.**」**<br>🔴 **＝ **OBP 2 行の関係が、蔵の言葉で 1 文に収まっている**。造りは同一、違うのは果実の出自だけ** | ✅ 現行版 |
| 🔴 **1983 / 1984** | 🔴 **Howell Mountain AVA の制定。**<br>✅ **現行版：「**Randy and his fellow, neighboring vintners **defined the Howell Mountain AVA in 1983**, above the fog line at 1,400 feet**」**<br>✅ **`/place/`：「**Led by **Bill Smith**, Randy and a few other winemakers and grape growers proposed and defined the distinctive Howell Mountain AVA.**」**<br>✅ **`/story/`（2019）：「**By **1984** the ATF approved Howell Mountain as a sub-AVA of the Napa Valley.**」**<br>🏛 🔴 **条文の出典表示は `[T.D. ATF-163, **48 FR 57487, Dec. 30, 1983**, as amended by T.D. ATF-249, 52 FR 5960, Feb. 27, 1987]`。**<br>→ 🔴 **蔵の「1983」（＝官報公示年）と「1984」（＝発効・承認の体感年）は**どちらも条文と矛盾しない**。食い違いに見えて食い違っていない稀な例である** | ✅ 🏛 |
| ✅ **1985** | ✅ **一家が新居（"Brown House"）へ。Randy が谷底の仕事を辞める** | ✅ `/story/` |
| 🔴 **1987** | 🔴 **`Raul Martinez` 入社（蔵の第 1 号従業員。現在も vineyard manager）** | ✅ `/family/` |
| 🔴🔴 **1989** | 🔴 **カーヴ（洞）の掘削。**「**caves were dug directly into Howell Mountain in response to Randy's struggles with evaporative loss.**」<br>🔴 **それ以前は、一家の最初の住居（**1890 年代の Western Union 駅馬車中継所**。現在も蔵の事務所）の下で醸造しており、温度管理はあったが**湿度管理が無かった**と蔵は書く** | ✅ 現行版 |
| 🔴 **1991** | 🔴 **`Park Muscatine` の取得。**「**a five-parcel aggregation of two family's vineyards who sold 100+-year-old Zinfandel and Petite Sirah to **Ridge** in the '80s**」<br>⚠️ **📄 2007 年版は「In 1991, Dunn Vineyard's property grew with the purchase of Park Muscatine's **40 acres**」と面積を書き、📄 2014 年版は「**This vineyard was purchased in 1990**」と**年を 1990 と書く**。⚠️ **蔵の中で 1990 / 1991 が揺れる**** | ✅ 📄 |
| ✅ **1994-10** | ✅ **`Erin Begerow` がオフィス入り（現行版「thirty years」）** | ✅ `/family/` |
| 🔴 **1999** | 🔴 **長女 `Jennifer`（Jenny）が Chico State 在学中に細菌性髄膜炎で急逝。**🔴 **これを機に `Mike` が家業に戻る。**蔵は「**In part because of Jenny's case, most institutions of higher learning now require vaccination**」と書く<br>⚠️ 🔴 **`/family/`（2024 年版）に載る記述。**扱いには配慮を要する**（→ §Staff Notes）** | ✅ `/family/` |
| 🔴 **2002** | 🔴 **Mike がセラーを引き継ぐ。**「**an evolution has occurred in the cellar since Mike took over in 2002, with a focus on cleanliness and organization.**」 | ✅ 現行版 |
| ✅ **2003** | ✅ **Mike と Kara Pecota Dunn が **`Retro Cellars`** を設立。**蔵の施設で造られ続けている**<br>📄 ⚠️ **同年、Randy が Washington 州 Columbia Valley の `Long Shadows Vintners` に参画し、`Feather` の醸造家になったと 📄 2007 年版が書く。⚠️ **現行サイトはこれに沈黙している**。現在も継続しているかは**未確認**** | ✅ 📄 |
| 🏛 **2004-01-10** | 🏛 **`DUNNVINEYARDS.COM` の登録日（Verisign RDAP）。**🔴 **これ以前の同ドメインのアーカイブは Netster のパーキング portal であり、蔵のものではない** | 🏛 |
| 🔴 **2004** | 🔴 **保全活動の開始。**「**Randy and Lori's first involvement was in 2004. They gifted the development rights for their **Sentinel Hill** property, to the Napa Land Trust. The property is **64 acres** of forested hillside overlooking the town of Angwin**」<br>⚠️ **📄 2014 年版は「**Sixty three of those forested acres**」と 63 acres と書く。⚠️ **63 / 64 が揺れる**** | ✅ 📄 |
| 🔴 **2008** | 🔴 **霜害 ——「**In 2008, four days of 19-degree temperatures devastated half our crop.**」** | ✅ `/story/` |
| 🔴 **2012–2013** | 🔴 **`Trailer Vineyard` の樽選抜を**この 2 年だけ**別途瓶詰め。2013 年収穫後に旧木を抜去** | ✅ 現行版 |
| ✅ **2016** | ✅ 🔴 **`Trailer` の台木に Cabernet を接ぎ、畑名を **`Alta Tierra`** に改称**<br>✅ 🔴 **同年から「**organic practices have been deployed to manage pests and disease**」（→ §Farming） ** | ✅ 現行版・`/place/` |
| ✅ **2018** | ✅ **`Eagle Summit`（標高 2,100 ft・2000 年に Cabernet 植樹）を取得。`Frank` の第 1 区画を再植** | ✅ `/place/` |
| ✅ **2020-03** | ✅ **`Ted Kizor` 入社** | ✅ `/family/` |
| 🔴 **2022** | 🔴 **OBP 2 行のヴィンテージ。**⚠️🔴 **蔵はこの年について**一言も書いていない**（作柄・収穫日・収量・生産本数すべて）。生産者著作 164,431 字における `2022` の出現は **1 件のみ**で、それは「Alex Dunn が 2022 年から常勤」という人事の記述である** | ⚠️ |
| ✅ **2023** | ✅ **`Ted Kizor` が official winemaker に。`Lily Mirabelle Freedman` が GM に（初の非家族）。`Park Muscatine` の `JK` 区画を再び抜去** | ✅ 現行版 |
| ✅ **2024–2025** | ✅ **`Creek` 区画（原木の株仕立て）が 2024 年を最後に終了し、2025 年春に `JK` とともに再植** | ✅ 現行版 |

⚠️ 🔴 **蔵が年を書いていないこと：**bonded の正確な日付と TTB permit 番号、`Dunn Vineyards LLC` の設立年、
各ヴィンテージの収穫日・収量・生産本数（**どの年についても一度も公表していない**）、
`Petite Syrah` 名義ボトリングの開始年と終了年、`El Camino` の初ヴィンテージ、`Long Shadows` 関与の現況。

---

## Location

| | |
|---|---|
| **Country** | **USA** |
| **State** | **California** |
| 🏛 **County** | 🏛 **Napa County**（§9.94(c) が明記） |
| 🔴 **AVA（法定）** | 🏛 🔴 **`Howell Mountain`（27 CFR **§9.94**）。**同条 (c) 逐語「**is part of the Napa Valley viticultural area**」により **`Napa Valley`（27 CFR **§9.23**）の入れ子**である<br>🏛 🔴 **§9.94(c)(1) の境界起点は「**the **1,400 foot contour line**…**」——**標高 1,400 ft の等高線が AVA の下限**であることが条文に書かれている**<br>🔴 **蔵の記述と一致する ——「**The AVA's boundary starts at an elevation of 1400' so even when it is cool and foggy on the valley floor, it is sunny and breezy up on the mountain.**」（`/place/`）** |
| 🔴 **蔵の所在** | ✅ **`Angwin, CA 94508`（Howell Mountain 上）。郵便は `PO Box 886`。**⚠️ **番地は非公表** |
| 🔴 **自社畑の規模** | ✅ 🔴 **`42 acres` の Cabernet Sauvignon。**「**We farm 42 acres of Cabernet Sauvignon on Howell Mountain**」（`/place/`）／「**We are fortunate to **own and farm 42 acres** on Howell Mountain**」（現行版）<br>📄 ⚠️ 🔴 **2014 年版は違う数字を書く ——「**Randy and Lori own over **200 acres** – **35** of which are planted. … We have **29 acres** of Cabernet Sauvignon. We also have **6 acres** that are a blend of different varietals including: Petite Sirah, Sirah, Sangiovese, Scarlet and Concord grapes.**」<br>→ 🔴 **2014 年 35 acres 植栽（うち Cab 29）→ 現在 42 acres（Cab）。`Eagle Summit`（2018 取得）の分だけ増えている計算と整合する。**時系列の違いであって矛盾ではない**と読めるが、蔵は説明していない** |
| 🔴 **標高** | ⚠️ 🔴 **蔵の中で揺れる。**現行版に「**All of Dunn's vineyards sit between **1,850 and 2,100** feet**」と「**All of Dunn's vineyards sit between **1,800 and 2,100** feet**」が**同一ページ内に併存**する<br>✅ **`Eagle Summit` は `2100'`、原初の 14 acres は「**situated at 2,000 feet of elevation**」と個別に書かれる**<br>🔴 **いずれも §9.94 の下限 1,400 ft を大きく上回る** |
| 🔴 **向き** | ✅ **「**primarily **eastern exposures**, reducing the risk of frost**」（現行版）。⚠️ **Philipponnat の `plein sud` とは逆の設計思想である** |
| 🔴 **土壌・樹勢** | ✅ **「**Howell Mountain has definitively **low vigor** due to its **meager, shallow soil**.**」**<br>✅ **「**With yields averaging **fifty percent of the valley floor's****」**<br>✅ **`/story/`：「**Our yields average about **2 tons an acre** (which is really low)**」** |
| 🔴 **気候** | ✅ **「**above the fog line … overall **cooler temperatures but more hours of sunlight** foster vines with **smaller, thicker-skinned berries** and yield wines of abundant structure.**」**<br>✅ **`/story/`：「**spring starts later for us and, like winter, tends to be cooler here than on the valley floor. **Frost is a concern from bud break through flowering.**」** |

### 🔴 自社畑の一覧（✅ 現行版と `/place/`、📄 2014 年版の突き合わせ）

| 畑 | 蔵の記述 | 備考 |
|---|---|---|
| ✅ 🔴 **`Alta Tierra`**（旧 **`Trailer`**） | ✅ **1978 年に Randy と Lori が取得した原初の区画。植栽は 1972 年。2013 年収穫後に抜去、**2016 年に接ぎ木**して改称**<br>📄 **2014 年版：「**This vineyard has always been the **backbone to our Howell Mountain wine**. … we do know that it is on **St. George rootstock**.**」** | 🔴 **`Trailer` の名は「畑に置いてあったトレーラー」に由来（Randy・Lori・Mike が週末に寝泊まりした）**<br>🔴 **2012・2013 のみ単独瓶詰め** |
| ✅ **`Frank`** | ✅ **1965 年植樹。1979 年から Dunn が管理（所有はしていない）。区画別に 1989（📄 2014 年版は 1989、現行版は 1986 と 1989 で**揺れる**）・1993・2018 に再植** | ⚠️ 🔴 **名の主が `Harry Frank`（2007・2014・2019 年版）と `Henry Frank`（現行版）で揺れる**<br>🔴 **`El Camino` はこの畑の歴史的 2 区画から** |
| ✅ **`Eagle Summit`** | ✅ **2018 年春に取得。標高 **2,100 ft**。2000 年に `Josh Clark` が 2 種の台木・クローンで Cabernet を植樹。`Alta Tierra` と `Frank` の間** | ✅ **Kristina 一家がこの畑の上に住む** |
| ✅ **`Park Muscatine`** | ✅ **1991 年取得（📄 2014 年版は 1990）。5 区画 —— `Cuervo`（1991 再植）・`JK`（1993 再植、2023 年収穫後に再度抜去）・`Below House`（1998 再植）・`Coyote`（2016 再植）・`Creek`（2024 年が最終、2025 年春に再植）** | 🔴 **区画名の由来を蔵が全部書いている（`Cuervo`＝目印の棒を盗んだカラス、`JK`＝Jennifer と Kristina、`Below House`＝Raul Martinez の家の下、`Coyote`＝点滴灌水を飲みに来た仔） ** |
| ✅ **`Lake`** | ✅ **蔵と Randy・Lori の家に隣接。最初の 20 年は馬の干し草畑。**8 acres**。Cabernet は 2001・2002・2003 の 3 区画（📄 2014 年版は 2000・2001・2003 と書き**揺れる**）**<br>✅ **最も冷涼で、霜対策に**風車と頭上散水**が要る** | 🔴 **西端の 1 acre が **`Los Abuelos`**（2005 年植樹の Petite Sirah と Peloursin）で、**`Retro Cellars` 用**である** |

⚠️ 🔴 **買いブドウについて蔵が言うこと。**
✅ **「**The Napa Valley wines are a blend of our Howell Mountain fruit and a **small quantity of valley floor fruit that we purchase**.**」（現行 `/wines/`）**
✅ **「**Purchasing fruit from quality grape growers for the Napa program allowed Dunn to produce more wine, given the limited acreage they owned in the early years.**」（現行版）**
❓ 🔴 **供給者の名前・村・AVA・比率を蔵は**一切公表していない**。2022 年産についても同様である。**

❓ **公式に無い**: ワイナリーの番地、各畑の面積内訳（`Lake` の 8 acres 以外）、土壌断面、台木とクローンの完全な対応表
（`Alta Tierra` の St. George は 📄 2014 年版に、`Lake` の 101-14 / 3309 とクローン 337・15・`Dunn`・`Frank` も 📄 2014 年版にしか無い）、
植栽密度、剪定方式、灌漑量、`Sentinel Hill` と `Wildlake Ranch` の現在の管理主体。

---

## Farming

### ✅ 蔵が自分で書いていること

✅ 🔴 **「**Now more than ever, the goal is to keep vines healthy and in the ground longer.
**Since 2016, organic practices have been deployed to manage pests and disease.**
**Regenerative agriculture is now the focus**, increasing the biodiversity in and around our vineyards,
as our future as a winery is indelibly tied to the health of our vines and the forest that surrounds them.**」（現行版）**
✅ 🔴 **その担当者を蔵は名指しする ——`Alex Dunn`（Mike の子）が「**leading the transition to regenerative agriculture and overseeing our vineyards**」。2022 年から常勤。**
✅ **灌漑は行う ——📄 2014 年版が明言「**We have irrigation within all of our vineyards, as **we do not dry farm**.**」。現行版も `Lake` の頭上散水・風車に触れる。**
✅ **保全 ——`Sentinel Hill`（63〜64 acres の森林）の開発権を 2004 年に Napa Land Trust へ寄贈。
のちに **$5 million**（同 Trust 史上最大の寄付）を `Wildlake Ranch`（3,000 acres）取得のために拠出。**

### 🔴🔴 認証について —— **蔵は 1 つも主張していない**（実測）

🔴 **回収した生産者著作 164,431 字を機械走査した結果：**

| 語 | 出現数 | 意味 |
|---|---|---|
| 🔴 **`certified`** | 🔴 **0 件** | 🔴 **蔵はいかなる認証も名乗っていない** |
| 🔴 **`organic`** | 🔴 **2 件** | 🔴 **いずれも同一文の「**organic **practices****」。**`organic` を**実践の記述**としてのみ使い、**認証語として使っていない**** |
| **`biodynam`** | **0 件** | **主張なし** |
| **`sustainab`** | **0 件** | **主張なし** |
| **`Napa Green`** | **0 件** | **主張なし** |

→ 🔴 **したがって Batch 10 のルールを持ち出すまでもない。**
🔴 **2022 年産に限らず、**どのヴィンテージについても農法認証を主張してはならない**。蔵が主張していないからである。**
🔴 **逆に「認証を持っていない」とも言わない。**認証者名簿での照合が本走で完了していないためである（下記）。**

### 🏛 公的登録簿による照合（**陽性対照つき**）

| 照合先 | 結果 |
|---|---|
| 🏛 ⚠️ 🔴 **CCOF（California Certified Organic Farmers）事業者名簿** | 🔴 **`https://www.ccof.org/robots.txt` を実取得した。`Disallow: /wp-json/` と `Disallow: /?rest_route=` が明示されている。**<br>🔒 🔴 **`D-2026-08-06-12` により名簿 API を**叩いていない**。**「取得しなかったもの」として記録する**<br>⚠️ 🔴 **したがって Dunn が CCOF に載っているか否かは**不明**である** |
| 🏛 ⚠️ **USDA Organic INTEGRITY Database** | ⚠️ 🔴 **エンドポイントを同定できなかった。`/integrity/api/operations` `/integrity/api/OrganicOperations` `/integrity/api/operations/search` のいずれも HTTP 200 で **SPA の HTML シェル（約 9.5 KB）**を返し、JSON を返さない。**「未取得」**<br>🔒 **回避行為なし** |
| 🏛 ⚠️ **Napa Green** | ⚠️ 🔴 **`napagreen.org/robots.txt` は取得できた（`Disallow: /wp-admin/` のみ）。しかし `/certified-members/` は **HTTP 404**。正しい名簿 URL を本走では同定できなかった**<br>🔴 **蔵側が `Napa Green` を 0 件しか（＝一度も）書いていないため、これ以上追わない**（Philipponnat の Demeter と同じ扱い） |
| 🏛 ⚠️ 🔴 **TTB COLA** | ⚠️ 🔴 **3 回とも bot チャレンジ。§Sources に詳述。**🔒 **回避は一切行っていない** |
| 🏛 ⚠️ 🔴 **California Secretary of State** | ⚠️ 🔴 **Imperva/Incapsula の HTTP 403。`incident_id=220000040139839434-406697106176999693`。**🔒 **回避は一切行っていない** |

🔴 **陽性対照（同一セッション・同一 HTTP スタック）：**
🏛 **eCFR API `title-27` structure（1,267,845 B・part 9 の 288 section を機械列挙）✅
／Verisign RDAP ✅ ／Internet Archive CDX（639 行）✅ ／`members.dunnvineyards.com`（3 経路とも 200）✅。**
→ 🔴 **「到達できなかった」のは経路側の遮断であって、こちらの不調ではない。**

### 🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **言ってよい（＝蔵が自分で書いている、恒常的な実践）：**
**「2016 年から、病害虫の管理にオーガニックな手法を採り入れています。いまの焦点はリジェネラティブ農業で、
畑とそれを囲む森の生物多様性を高めることです。灌漑はします —— ドライファーミングではありません。」**

🔴 **言わない：**
**「オーガニックです」「認証を受けています」——蔵は `certified` を **1 度も**書いていない。`organic` は「実践」の語としてしか使われていない。**
**「サステナブル認証です」「Napa Green です」——蔵の資料に **0 件**。**
**「2022 年産はオーガニック栽培です」——2016 年以降の実践は蔵の記述だが、**2022 年産に紐づく記述は存在しない**。**

❓ **公式に無い**: 被覆作物、堆肥、防除資材の具体名、耕起、灌漑量、収量制限の運用、
`regenerative` の具体的な内容と開始年、買いブドウ供給者側の農法。

---

## Winemaking

### 🔴 ✅ 蔵が公表する造り —— **2 本で完全に同一である**

✅ 🔴 **これが本件の中心的な事実である。逐語（現行版）：**
✅ **「**Both wines have always been made in an **identical manner**. **100% Cabernet Sauvignon. Aged 32 months in new French oak.**」**
✅ **「**Both of our wines are **100% Cabernet Sauvignon aged 32 months in 100% new French oak**.**」（現行 `/wines/`）**

| 項目 | 🔴 **Napa Valley Cabernet**（行 1） | 🔴 **Howell Mountain Cabernet**（行 2） |
|---|---|---|
| 🔴 **品種** | ✅ **100% Cabernet Sauvignon** | ✅ **100% Cabernet Sauvignon** |
| 🔴 **果実の出自** | ✅ 🔴 **自社 Howell Mountain 果実 ＋ **購入した valley floor 果実**<br>📄 **旧サイト：「**include **up to 15%** Napa Valley floor fruit with the remainder of the fruit coming from Howell Mountain**」<br>✅ **現行：「**a small quantity of valley floor fruit that we purchase**」（比率を書かなくなった）** | ✅ 🔴 **「**only fruit farmed by us here in our vineyards on Howell Mountain**」<br>📄 **旧サイト：「**one hundred percent Howell Mountain fruit**」** |
| 🔴 **樽** | ✅ **32 か月・100% 新樽・フレンチオーク** | ✅ **同一** |
| 🔴 **樽の運用** | ✅ 🔴 **「**Mike modified the barrel program from **one single cooper** to now include **up to eleven different cooperages** in a single vintage. The lots are **kept separate during the 32 months** in barrel, and the wines are **racked every six months**, allowing the introduction of oxygen to slowly finesse the tannins**」<br>🔴 **かつては（最初の 20 年）**50% 新樽 ＋ 50% 1 回使用**の単一クーパーだった。全新樽に切り替えたのは Mike の刷新以降である** | ✅ **同一** |
| 🔴 **貯蔵環境** | ✅ 🔴 **1989 年に掘った **6,000 平方フィート**のカーヴ。**年間を通じ 56°F・湿度 98%**<br>🔴 **「**allowing for the loss of **up to 1% alcohol** during the prolonged aging process **without losing water**.**」** | ✅ **同一** |
| 🔴 **アルコール** | ✅ 🔴 **「**Maintaining **lower alcohols, specifically below 14%**, is of **dogmatic** importance to Randy—the caves assist in achieving that goal.**」<br>⚠️ **2022 年産の実測度数は**未公表**** | ✅ **同一の方針。**⚠️ **2022 年産の実測度数は未公表** |
| 🔴 **封緘** | 📄 🔴 **foil seal** | 📄 🔴 **hand-dipped red wax**（現行版も維持） |
| 📄 **生産量** | 📄 **約 1,500 ケース／年**（2007・2014 年版） | 📄 **約 2,500 ケース／年**（同上）<br>⚠️ **2022 年産の実数は未公表** |
| 🔍 **OBP 価格** | 🔍 **$435** | 🔍 **$670** |

### ⚠️ 🔴 2022 年産のヴィンテージ資料は **存在しない** —— 不在を証明した

🔴 **経路 1：現行サイト。**`Crawl-delay: 10` を守って 8 経路を叩いたがサイトマップ無し。
Internet Archive の `sitemap.xml`（2024-06-01）は **soft-404**（`/contact/` と md5 一致）。**サイトマップは存在しない。**
🔴 **経路 2：Internet Archive CDX。**`matchType=domain` で **639 URL** を全列挙した。🔴 **`pdf` を含む URL は 0 件**。
→ 🔴 **Dunn は **fiche technique / tech sheet の類を一度も web 配信していない**。Philipponnat の 29 本とは対極である。**
🔴 **経路 3：蔵の本文。**回収した 164,431 字における `2022` の出現は **1 件**のみで、内容は人事（Alex Dunn の常勤化）である。
**作柄・収穫日・収量・生産本数・度数・pH・TA・デゴルジュマン相当の情報は、どの年についても 1 件も無い。**
🔴 **経路 4：TTB COLA。**3 回とも bot チャレンジ（support ID 4 件を記録）。🔒 **回避せず。**
🔴 **経路 5：蔵の EC（`members.dunnvineyards.com`）。**取得できた（200・52,141 B）が、
**商品カタログが公開されていない**。「**Our wines are sold direct to our loyal clients via our annual newsletter.**」であり、
ログイン前に見えるのは入会フォームのみ。**商品ページ 0 件。**

→ 🔴🔴 **結論：**2022 年産に固有の生産者資料は**存在しない**。取得できなかったのではなく、**蔵が作っていない**。
🔴 **これは Hundred Acre の `Ark` と同じ形（造り手のノートが一行も無い）だが、原因が違う ——
Hundred Acre はサイトが `coming soon` だったのに対し、**Dunn はサイトが完成していて、なお per-vintage 情報を置かない方針である**。**

---

## Style

⚠️ 🔴 **重大な注意。蔵の `/tasting-notes/` ページは、**蔵自身のテイスティングノートではない**。**
🔴 **中身は `Antonio Galloni` / `Stephen Tanzer` / `Wine Spectator` / `Vinous` の評 **1992〜2019 年・約 37,700 字**である。**
🚫 🔴 **ブリーフ規則 3 により、これらは**事実の出典として一切使用しない**。キャッシュはしたが、本節には 1 文字も引いていない。**
🔴 **使ったのは、蔵が自分の言葉で書いた次の 3 か所だけである。**

| | 蔵の記述 |
|---|---|
| 🔴 **Howell Mountain の性格** | ✅ **「**Our wine epitomizes the **Howell Mountain Cabernet: deep concentration, bold, massive, ultra rich and elegant**.**」（`/place/`）**<br>📄 **「**the Howell Mountain Cabernet Sauvignon is **massive in fruit and tannins**.**」（📄 2007・2014 年版）** |
| 🔴 **Napa Valley の性格** | ✅ **「**encapsulating the **plush, fruit-driven characteristics of Napa Valley's floor** in contrast to the tannin-laced, mineral Howell Mountain wine**」（現行版）**<br>✅ **「**This valley floor fruit contributes to the wine's **earlier approachability and softer tannic structure**.**」（現行 `/wines/`）**<br>📄 **「**usually more approachable at a younger age with it's softer tannins … even though the wines usually can be **laid down for 15+ years**.**」（📄 2007・2014 年版）** |
| 🔴 **蔵の姿勢** | ✅ **「**Nothing is easygoing about Randy Dunn's Cabernets**」——⚠️ **これは蔵が引用する Jon Bonné（SF Gate）の言葉であり、蔵の自作文ではない。本書は事実には使わない**<br>✅ 🔴 **Randy 自身の言葉：「**The mountain really determined the style of the wine. It became obvious right away that the grapes up here were **much more powerful than down on the valley floor**. I just made the wine itself the same way we did at Caymus, it just was a **more tannic wine due to the place**.**」** |

🔴 **したがって本書の Style は薄い。だがそれが正しい姿である ——**
🔴 **Dunn は**自分のワインの味を自分で描写しない蔵**であり、その空白を評論家の言葉で埋めることは規則が禁じている。**
⚠️ 🔴 **2022 年産の味わいについて、生産者の言葉は **1 文字も存在しない**。**

❓ **公式に無い**: 2 本それぞれの公式テイスティングノート（**どの年についても存在しない**）、
飲み頃、供出温度、グラス、料理の合わせ、デカンタージュの要否。

---

## Important Cuvées

🔴🔴 **本節の前提：本件に **cuvée は存在しない**。上記のとおり、蔵は 164,431 字で `cuvee` / `cuvée` を 0 回しか使わず、
2 本を「two labels」と呼び、固有名を与えていない。以下の 2 行は「キュヴェが解決できなかった行」ではなく、
**キュヴェという欄が最初から空である行**である。**

### 🔍 OBP 該当行（2 行）

#### 行 1 — `obp-beverage-2026-08:92c63dc989`

| | |
|---|---|
| **節** | 🔍 **`UNITED STATES \| RED > NAPA`** |
| **印字** | 🔍 **`Dunn` / `Napa Valley Cabernet Sauvignon` / `2022`** |
| **価格** | 🔍 **`$435`** |
| **状態** | 🔍 🔴 **`match_state: unresolved` / `producer_state: unresolved` / `cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence 0.0`** |
| **evidence（逐語）** | 🔍 **`canonical 384 生産者に一致・別名・近似いずれも無し: 'Dunn'`**<br>🔴 **判定は正しい。分母 384 は誤りで、実測は **383**** |
| **`_parts`** | 🔍 🔴 **`label = null` / `appellation = "napa valley"` / `appellation_display = "Napa Valley Cabernet Sauvignon"` / `varietal = "cabernet sauvignon"` / `style = null` / `rank = null`** |

🔴🔴 **本書の判定：この行は **`Dunn Vineyards` の `Napa Valley Cabernet Sauvignon` 2022** で確定してよい。ただし canonical に受け皿が無い。**

| 論点 | 蔵の資料が言うこと | 判定 |
|---|---|---|
| 🔴 **生産者は誰か** | ✅ **`Dunn Vineyards`。Howell Mountain / Angwin の Dunn 家。1979 年創業。`Dunn Vineyards LLC`（蔵の自己申告）** | ✅ 🔴 **確定。**⚠️ **州登録簿での裏取りは未達（CA SOS 遮断）** |
| 🔴 **`Napa Valley Cabernet Sauvignon` はキュヴェ名か** | 🔴 **違う。**✅ **蔵は 1982 年から「**Napa Valley Cabernet**」という **appellation + varietal** の呼称でこの 1 本を出しており、固有名を与えたことがない。`cuvee` の出現 0 件** | 🔴 **キュヴェは**存在しない**。`label = null` は正しい** |
| 🔴 **ラベルには何が刷ってあるか** | 📄 🔴 **「**The Napa Valley label **only reads Napa Valley**.**」（2007・2014 年版で逐語同文）**<br>⚠️ 🔴 **2022 年産の実ラベルでは未検証（TTB COLA 遮断）** | 🔴 **蔵の記述としては確定。**⚠️ **実ボトル未確認** |
| 🏛 🔴 **その表示は適法か** | 🏛 **§4.25(e)(3)(ii)：AVA 表示には **85% 以上**が要る。📄 蔵は「valley floor 果実 **up to 15%**、残りは Howell Mountain」と書く。**🏛 **§9.94(c) により Howell Mountain 果実は同時に Napa Valley 果実であるから、この配合は Napa Valley 85% を**常に満たす**** | ✅ 🔴 **`Napa Valley` 表示は法定要件と整合する。**🔴 **本書は法解釈を行わず、条文と蔵の記述の**照合**のみを述べる** |
| 🔴 **なぜ Howell Mountain と名乗らないのか** | ⚠️ 🔴 **蔵は理由を書いていない。**🏛 **条文上は、valley floor 果実が 15% に達した年には Howell Mountain 85% 線を割るため名乗れない**<br>🚫 🔴 **「だから 15% にしているのだ」とは**言わない**。蔵の意図は資料に無い** | ⚠️ 🔴 **条文との整合は述べる。動機は述べない** |
| 🔍 **canonical 側の受け皿** | 🔍 🔴 **無い。**`producer` に `Dunn` 系 0 件。かつ canonical の USA 79 件は `region` が全件 `California` の 1 値、`appellation_id` は全件 `None` | 🔴 **`unresolved` は**正しい**。matcher の誤りではなく canonical の欠落である** |

🔴 **matcher への所見（報告のみ）：**この行の停止は正常動作である。
🔴 **ただし `_parts.label = null` かつ `appellation` が埋まっている行に対して、
`cuvee_state` を `unresolved`（＝未解決）ではなく **`not_applicable`**（＝該当なし）と区別できれば、
「調べれば解ける行」と「調べても存在しない行」が分離できる。**現状は両者が同じ状態値に潰れている。**
🔒 **`REGISTER.md` には書いていない。**

#### 行 2 — `obp-beverage-2026-08:75c667066b`

| | |
|---|---|
| **節** | 🔍 **`UNITED STATES \| RED > NAPA`** |
| **印字** | 🔍 **`Dunn` / `Howell Mountain Cabernet Sauvignon` / `2022`** |
| **価格** | 🔍 **`$670`** |
| **状態** | 🔍 🔴 **行 1 と同一（全欄 `unresolved` / `confidence 0.0`）** |
| **evidence（逐語）** | 🔍 **行 1 と同一文字列** |
| **`_parts`** | 🔍 🔴 **`label = null` / `appellation = "howell mountain"` / `appellation_display = "Howell Mountain Cabernet Sauvignon"` / `varietal = "cabernet sauvignon"`** |

🔴🔴 **本書の判定：この行は **`Dunn Vineyards` の `Howell Mountain Cabernet Sauvignon` 2022** で確定してよい。canonical に受け皿が無い。**

| 論点 | 蔵の資料が言うこと | 判定 |
|---|---|---|
| 🔴 **`Howell Mountain` はキュヴェ名か** | 🔴 **違う。**🏛 **27 CFR §9.94 の法定 AVA 名である。**✅ **蔵はそれを銘柄の呼び名に流用しているが、固有名を足していない** | 🔴 **キュヴェは存在しない** |
| 🔴 **ラベルには何が刷ってあるか** | 📄 🔴 **「**The Howell Mountain wine label reads **both** the sub appellation- Howell Mountain **as well as** the appellation Napa Valley.**」**<br>→ 🔴 **`Howell Mountain` と `Napa Valley` が**両方**刷られている、と蔵が書いている**<br>⚠️ 🔴 **2022 年産の実ラベルでは未検証** | 🔴 **`Ark` と**正反対**の所見。**Ark の結論をここに転用してはならない |
| 🏛 🔴 **その二重表示は適法か** | 🏛 **§9.94(c)：Howell Mountain は Napa Valley の一部である。**🏛 **§4.25(e)(3)(ii)：Howell Mountain 果実 100% なら Howell Mountain 85% も Napa Valley 85% も同時に満たす** | ✅ 🔴 **両方を刷ることは条文と整合する。**🔴 **法解釈はしない** |
| 🔴 **行 1 との違いは何か** | ✅ 🔴 **造りは**完全に同一**（100% Cab・32 か月・100% 新フレンチオーク）。**違うのは果実の出自だけ**である。加えて封緘が wax（行 1 は foil） | 🔴 **これは `gap` ではなく、**同一生産者の別ラベル**である。canonical に入れるなら 2 レコードが要る |
| ⚠️ 🔴 **`unreachable` 判定** | 🔴 **ブリーフの「キュヴェ文字列の内側でしか違わない 2 本は gap ではなく unreachable」という規則を検査した。**<br>🔴 **本件は**該当しない**。2 本は **`appellation` 欄で違う**（`napa valley` / `howell mountain`）。キュヴェ欄はどちらも空である** | 🔴 **重複ではない。**2 本は `producer × appellation × varietal × vintage` で一意に分離する |
| 🔍 **canonical 側の受け皿** | 🔍 🔴 **無い。**加えて canonical の `subregion` は自由文字列で、`Napa Valley — Howell Mountain` という値は **2 件**（`bond-melbury` / `hundred-acre-ark`）しか存在しない | 🔴 **`unresolved` は正しい** |

### 🔴 canonical に受け皿を作る場合に必要なもの（**本書は実行しない。仕様の報告のみ**）

🔒 **以下は Akio とエンジニアリング側の判断事項であり、本書は canonical を一切変更していない。**

1. 🔴 **`producer` に **`Dunn Vineyards`** を新設する（`Dunn` は alias として別に登録する）。**
2. 🔴 **レコードは **2 件**要る。両者は cuvée では区別できず、**appellation で区別する**。**
3. 🔴 **`cuvée` 欄は **空**でなければならない。ここに `Napa Valley Cabernet Sauvignon` を入れると、
   産地情報がキュヴェ欄に二重登録され、`region`／`subregion` と矛盾する。**Batch 14 の「1 つの欠陥の 3 つの顔」が固定される。**
4. ⚠️ 🔴 **`subregion` に `Napa Valley — Howell Mountain` を入れるのは既存慣行に沿うが、
   **行 1 は `Napa Valley` であって `Howell Mountain` ではない**。同じ生産者の 2 レコードで `subregion` の粒度が変わる。
   現行の自由文字列 `subregion` はこれを表現できるが、**入れ子関係は失われる**。**

---

## Staff Notes

### ✅ 言ってよいこと

**① 🔴 この 2 本は、造りが完全に同じで、産地だけが違うワインです。**
「**Dunn の 2 本は、どちらも 100% カベルネ・ソーヴィニヨンで、32 か月・100% 新樽のフレンチオークで熟成させます。
造りは完全に同一だと蔵自身が言っています。違うのはブドウの出所だけです ——
**ハウエル・マウンテン**は自社畑の山の果実だけ、**ナパ・ヴァレー**はそこに谷底の買いブドウを少し足します。**」

**② 🔴 ハウエル・マウンテンはナパ・ヴァレーの中にある山です（法律上も）。**
「**ハウエル・マウンテンは、ナパ・ヴァレーの中に入れ子になった AVA で、**標高 1,400 フィートから上**と法律が定めています。
谷底に霧がかかっているとき、上は晴れて風がある。だから房は小さく、皮が厚くなります。**」

**③ 🔴 見分け方は封緘です。**
「**赤い蝋を手でどっぷり被せてあるのがハウエル・マウンテン、フォイルがナパ・ヴァレーです。**」

**④ 🔴 味の方向（蔵の言葉の範囲で）。**
「**蔵はハウエル・マウンテンを『凝縮していて、大胆で、massive』、ナパ・ヴァレーを『谷底らしい、ふくよかで果実主導』と言います。
ナパ・ヴァレーの方が若いうちから開きます。**」

**⑤ 🔴 洞（カーヴ）の話。**
「**1989 年に山に穴を掘りました。**6,000 平方フィート、通年で 13℃・湿度 98%**。
水が抜けずにアルコールだけが 1% ほど落ちる環境で、Randy Dunn は**アルコール 14% 未満**にこだわり続けています。**」

**⑥ 🔴 樽の話。**
「**かつては 1 社のクーパーで新樽 50%。いまは Mike が **1 ヴィンテージに最大 11 のクーパー**を使い分け、
32 か月ずっとロットを分けたまま、**6 か月ごとに澱引き**して少しずつ酸素を入れます。**」

**⑦ 3 世代の家族経営。**
「**1979 年創業。Randy と Lori、息子の Mike、孫の Alex。**Randy は Caymus の最初のエノロジスト**でした。
2023 年に初めて家族以外の GM が入りましたが、畑と醸造は家族が握っています。**」

### ⚠️ Must-Not-Say

1. 🔴 ⚠️ **「`Napa Valley Cabernet Sauvignon` というキュヴェです」と言わない。**
   **これは**産地名＋品種名**であって、キュヴェ名ではない。蔵は 164,431 字で `cuvée` を 1 度も使わない。
   キュヴェを名乗るときは `El Camino` や `Trailer Vineyard` のように**固有名を付ける**。**

2. 🔴 ⚠️ **「ハウエル・マウンテンはナパとは別の産地です」と言わない。**
   🏛 **27 CFR §9.94(c) 逐語「**is part of the Napa Valley viticultural area**」。**入れ子である。**

3. 🔴 ⚠️ **「ハウエル・マウンテンの瓶にはナパ・ヴァレーとは書いていない」と言わない。**
   📄 **蔵は逆のことを書いている ——「**reads **both** the sub appellation- Howell Mountain **as well as** the appellation Napa Valley**」。**
   ⚠️ **ただし逆に「2022 年の瓶にそう書いてある」と断定もしない。実ボトルは未確認である。**

4. 🔴 ⚠️ **2022 年の作柄・収穫・生産本数・アルコール度数を語らない。**
   🔴 **蔵は **どのヴィンテージについても**一度も公表していない。tech sheet が web 上に **0 件**であることを実測した。**

5. 🔴 ⚠️ **2022 年の味わいを「造り手いわく」と紹介しない。**
   🔴 **蔵の公式テイスティングノートは**存在しない**。蔵のサイトに載る `/tasting-notes/` は**全部が評論家の評**である。**

6. 🔴 ⚠️ **「オーガニックです」「認証を取っています」と言わない。**
   🔴 **`certified` の出現 **0 件**。`organic` は「organic **practices**（2016 年以降）」の 1 文にしか出ない。**

7. 🔴 ⚠️ **「ドライファーミングです」と言わない。**
   📄 **蔵が明言「**we do **not** dry farm**」。灌漑している。**

8. 🔴 ⚠️ **`Retro Cellars` を Dunn Vineyards のワインとして出さない。**
   ✅ **Mike Dunn と Kara Pecota Dunn が 2003 年に始めた**別ブランド**である。Dunn の畑（`Los Abuelos`）と Dunn の施設を使うが、
   **Dunn Vineyards ではない**。**

9. 🔴 ⚠️ **`Trailer Vineyard` / `Alta Tierra` / `El Camino` を、この 2 本の説明に混ぜない。**
   🔴 **`Trailer Vineyard` 名義は **2012 と 2013 の 2 年だけ**。`El Camino` は `Frank` 畑の別ボトリング。
   いずれも OBP の 2 行とは別のワインである。**

10. 🔴 ⚠️ **Jennifer（Jenny）Dunn の逝去を営業トークに使わない。**
    🔴 **蔵は `/family/` に書いているが、これは家族が自分たちのために書いた記述である。
    客から尋ねられない限り、こちらから持ち出さない。**

11. 🔴 ⚠️ **評点を言わない。**
    🔴 **蔵の資料に蔵自身の評点は 1 件も無い。`/tasting-notes/` の点数はすべて第三者のものであり、本書は採用していない。**

12. 🔴 ⚠️ **「ナパ・ヴァレーの方は 15% が谷底の果実です」と数字で断定しない。**
    📄 **`up to 15%` は **2007・2014 年版の記述**であり、現行サイトは「a small quantity」と数字を落としている。
    **2022 年産の比率は公表されていない。**

---

## Akio's Insight

🖋 Akio 専用。他者は書かない・書き換えない。

---

## Canonical Conflict

🔒 **本節は**発見の記録**である。canonical・`REGISTER.md`・intake・`docs/state/` のいずれも一切変更していない。**

**① 🔴🔴 `Dunn Vineyards` は canonical に存在しない —— conflict ではなく gap。**
- **canonical: 928 レコード / distinct producer **383**。`producer` 完全一致・部分一致・レコード全文部分一致の 3 通りで `dunn` の真のヒットは **0 件**。**
- **唯一の全文ヒット `egly-ouriet-grand-cru-2015` は評論家名 `Jeb Dunnuck` による**文字列衝突**であり、Dunn Vineyards とは無関係。**
- **`Howell` は 3 件（`bond-melbury` / `bond-quella` / `hundred-acre-ark`）、`Trailer` と `Retro` は **0 件**。**
- **OBP: 🔍 `92c63dc989`（$435・`Napa Valley Cabernet Sauvignon` 2022）／`75c667066b`（$670・`Howell Mountain Cabernet Sauvignon` 2022）。**
- 🔴 **Abreu / Soter と同型。「canonical が誤っている」のではなく「canonical に無い」。**
- **提案（実行しない）：`producer = "Dunn Vineyards"`、`Dunn` を alias、レコードは **2 件**、
  **`cuvée` は両方とも空**、区別は `appellation`。**

**② 🔴🔴 intake の evidence 文字列が `canonical 384 生産者` と書くが、実測は `383` である。**
- **判定（「一致・別名・近似いずれも無し」）は正しい。誤っているのは**分母**だけである。**
- 🔴 **この文字列は Dunn の 2 行に限らず intake 全体で使い回されている定型文であり、**単一箇所の欠陥**である。**
- 🔒 **intake は読み取りのみ。修正していない。**

**③ 🔴🔴 canonical の産地語彙は入れ子 AVA を表現できない。**
- 🔍 **`country == 'USA'` は 79 レコード。`region` は **79 件すべて `California`**。`appellation_id` は **79 件すべて `None`**。**
- 🔍 **AVA を担うのは自由文字列 `subregion` のみで、79 レコードに **38 種**の値。
  `Napa Valley — Atlas Peak / Coombsville` のように**複数 AVA を 1 文字列に詰めた値**まである。**
- 🏛 🔴 **一方 27 CFR §9.94(c) は「Howell Mountain ⊂ Napa Valley」を条文で明示している。
  **canonical はこの親子関係を構造として持っていない。****
- 🔴 **Dunn の 2 本は、まさにこの親子関係の上下に 1 本ずつ置かれているため、
  canonical に入れた瞬間「同じ生産者の 2 レコードで `subregion` の粒度が変わる」という状態になる。**

**④ 🔴 `_parts.label = null` は matcher の欠陥ではない。スキーマの欠陥である。**
- 🔴 **Dunn の 2 本にはキュヴェが**存在しない**（蔵の資料 164,431 字で `cuvee`/`cuvée` 0 件）。
  `label = null` は世界を正しく写している。**
- 🔴 **問題は、`cuvee_state` が「未解決（調べれば解ける）」と「該当なし（調べても存在しない）」を
  同じ `unresolved` に潰していることである。**後者を `not_applicable` として分離できれば、
  Closing Mode の「未完了生産者」から本件のような行を正しく外せる。**
- 🔒 **報告のみ。**

**⑤ 🔴 `Ark` 先例の適用範囲について。**
- 🔴 **Batch 9：canonical `hundred-acre-ark` は `subregion = "Napa Valley — Howell Mountain"`・
  `classification = "Howell Mountain Single Vineyard Cabernet Sauvignon"` を持つが、
  ラベルは `NAPA VALLEY` のみだった（同ドシエの所見）。**
- 🔴 **Dunn は逆で、蔵自身が「Howell Mountain と Napa Valley の**両方**がラベルに刷ってある」と書いている。**
- 🔴 **したがって「canonical が Howell Mountain を過剰主張する」という Ark 型の一般則は**存在しない**。
  **1 件ずつラベルで確かめるしかない**、という Batch 18 の教訓が再確認された。**

**⑥ ⚠️ 生産者資料の世代間で数値が揺れている（canonical とは無関係だが記録する）。**
- ⚠️ **土地取得年 1972 / 1978 ／`Park Muscatine` 取得年 1990 / 1991 ／`Sentinel Hill` 63 / 64 acres ／
  `Frank` 畑の主 `Harry` / `Henry` ／`Frank` 第 1 区画の再植 1986 / 1989 ／`Lake` の植栽年 2000-01-03 / 2001-02-03 ／
  標高 1,800–2,100 / 1,850–2,100（**同一ページ内に併存**）。**
- 🔴 **Batch 16 の「生産者自身の資料が自己矛盾する」形が本件でも再現した。**本書はどちらも消していない。**

🔒 **canonical・`REGISTER.md`・intake・`docs/state/` のいずれも、本調査では 1 バイトも変更していない。**

---

## Confidence

```
reached_70: YES (~76%)
confidence: Medium-High
```

| セクション | 到達度 | 根拠 |
|---|---|---|
| **Identity** | ⚠️ **Medium-High** | ✅ **蔵の正式名・所在・電話・メール・主要人物は蔵の資料で確定。法人名 `Dunn Vineyards LLC` は蔵自身の EC 設定から取得**<br>🔴 **`CDX-40`：canonical に producer 文字列が存在しないため「証拠経路の無い producer 文字列」は発生しようがない**<br>⚠️ 🔴 **減点：🏛 州登録簿での entity number 粒度の同定が**未達**（CA SOS が Incapsula 403）。`CDX-43` の同姓法人**列挙が未実施**。ただし同一敷地の別ブランド `Retro Cellars` は蔵の資料で確定した** |
| **Overview** | **High** | ✅ **蔵の自己規定・製品体系（5 区分）を蔵のナビゲーションから機械列挙** |
| **History** | **High** | ✅ **1978/79・1982・1983-84・1989・1991・2002・2016・2018・2023 が蔵の資料で確定。**⚠️ **世代間の数値揺れは両論併記** |
| 🔴 **Location** | 🔴 **High** | ✅ **42 acres・標高・向き・土壌の性格・畑 5 つの来歴が蔵の資料で確定**<br>🏛 🔴 **§9.23 / §9.94 を eCFR structure API で 288 section から機械同定し、入れ子を**条文の逐語**で確定した** |
| **Farming** | ⚠️ **Medium-High** | ✅ 🔴 **「認証を 1 つも主張していない」ことを 164,431 字の機械走査で**実証**した（`certified` 0 件）。灌漑あり・2016 年からのオーガニック的実践・regenerative への移行は蔵の言葉で確定**<br>⚠️ **減点：認証者名簿側からの照合が未完（CCOF は robots で自制、USDA はエンドポイント未同定、Napa Green は URL 未同定）** |
| 🔴 **Winemaking** | 🔴 **High** | ✅ 🔴 **100% Cab / 32 か月 / 100% 新フレンチオーク / 最大 11 クーパー / 6 か月ごとの澱引き / カーヴ 6,000 sq ft・13℃・98% / アルコール 14% 未満の方針、すべて蔵の逐語**<br>🔴 **2 本の造りが同一であることを蔵が明言している。**⚠️ **per-vintage は **存在しない**（不在を 5 経路で証明）** |
| ⚠️ 🔴 **Style** | ⚠️ 🔴 **Low-Medium** | 🔴 **蔵は自分のワインの味を自分で描写しない。使えたのは `/place/`・現行版・旧版の計 4 文だけ**<br>🚫 🔴 **`/tasting-notes/` の 37,700 字はすべて評論家の評であり、規則 3 により**一切使用していない**。ここを埋めることは規則違反になる** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **2 行とも生産者・銘柄・産地・品種を確定した。**🔴🔴 **「キュヴェは存在しない」という本ドシエの主眼を、蔵の逐語（"two labels"）・機械実測（`cuvee` 0 件）・対照実験（`El Camino` / `Trailer Vineyard` は固有名を持つ）の 3 段で立証した**<br>⚠️ **減点：2022 年産の実ラベル未確認** |
| **Staff Notes** | **High** | ✅ **7 項目＋⚠️ Must-Not-Say **12 項目**。「キュヴェと呼ぶ」「ハウエルはナパの外」「Retro Cellars を Dunn として出す」「オーガニック」「ドライファーミング」「造り手のノート」の 6 つの誤りを塞いだ** |
| 🔴 **総合** | 🔴 **Medium-High — staff-usable（到達度およそ 76%）** | 🔴 **必須 7 項目を満たす。**Identity ⚠️（州登録簿のみ欠）／Overview ✅／Location ✅／**Farming ✅（認証ゼロを生産者側から実証）**／Important Cuvées ✅（2 行とも確定）／Staff Notes 芯 7 点 ✅／⚠️ Must-Not-Say 12 項目 ✅。<br>🔴 **欠けているのは ①2022 年産の実ラベル（TTB COLA 遮断）②州登録簿の法人同定と同姓法人の列挙（CA SOS 遮断）③蔵自身の味の言葉（**そもそも存在しない**）。<br>🔴 **①②は経路の遮断であり、次バッチで再試行すれば埋まる。③は蔵が作っていないので、**永久に埋まらない**。** |

---

## Open Questions

1. 🔴 🍾 **2022 年産の実ラベルに何が刷ってあるか。**
   🔴 **蔵は「Howell Mountain の瓶には Howell Mountain と Napa Valley の両方、Napa Valley の瓶には Napa Valley だけ」と書くが、
   その記述は **2007 年版と 2014 年版のコピー**である。2022 年産で同じである保証は無い。**
   → **settle する方法：**①🏛 **TTB COLA**（`brand = DUNN` の 2022 年前後の承認ラベル画像。⚠️ **承認日はラベルのヴィンテージより 3〜7 年遅れる**ため、
   取得できた古いラベルの値を 2022 年に転記してはならない）②**実ボトルを手に取る**（フロアタスク：ブランド位置／品種位置／産地位置／蝋か foil か／度数表示）。

2. 🔴 🏛 **`Dunn Vineyards LLC` の州 entity number と、`Dunn` 姓の同名法人はいくつあるか（`CDX-40` / `CDX-43`）。**
   🔴 **蔵は自分で `Dunn Vineyards LLC` と書いているが、州登録簿での裏取りができていない。**
   ⚠️ 🔴 **`Dunn` は英語圏で非常に多い姓であり、大量ヒットが予想される。にもかかわらず本走では **1 件も列挙できていない**。**
   → **settle する方法：**California SOS `bizfileonline.sos.ca.gov`（🔴 **本走の実測は Akamai ではなく **Imperva/Incapsula** の 403。
   `incident_id=220000040139839434-406697106176999693`**）。あるいは 🏛 TTB permit（COLA 詳細に applicant name / permit number が載る）。

3. 🔴 **`Napa Valley` ボトリングの valley floor 果実は、いまも 15% が上限か。誰から買っているか。**
   📄 **`up to 15%` は 2007・2014 年版の記述で、現行サイトは「a small quantity」と数字を落としている。**
   ⚠️ **供給者・村・AVA は**一度も公表されていない**。**
   → **settle する方法：**蔵に直接尋ねる（team 経由）。🏛 COLA には配合比率は載らない。

4. 🔴 **`Petite Syrah` 名義のボトリングは、現在も Dunn Vineyards として存在するのか。**
   ⚠️ **蔵の `/tasting-notes/` ナビには区分があるが、現行 `/wines/` は Cabernet 2 本しか説明しない。
   `Los Abuelos` の Petite Sirah は `Retro Cellars` 用と明記される。**
   → **settle する方法：**🏛 TTB COLA の `DUNN` ブランドの fanciful name 一覧、または実ボトル。

5. 🔴 **2022 年の作柄と生産量。**
   🔴 **蔵は**どのヴィンテージについても**公表しない方針である（tech sheet が web 上に 0 件であることを実測）。**
   → **settle する方法：**蔵の年次ニュースレター（**会員向け配布物であり web に無い**）。team 経由の入手待ち。

6. ⚠️ **`Long Shadows Vintners` / `Feather`（Washington）への Randy Dunn の関与は現在も続いているか。**
   📄 **2007 年版のみが書き、現行サイトは沈黙している。**
   → **settle する方法：**蔵に尋ねる。⚠️ **第三者記事は使わない。**

7. 🔴 **CCOF に Dunn の登録があるか。**
   🔒 **`robots.txt` の `Disallow: /wp-json/` を尊重して名簿 API を叩いていない。**
   → **settle する方法：**🔴 **`CDX-45` とは別に、「robots が API を塞いでいる公的名簿にどう当たるか」は Akio の裁定事項である。**

---

## Sources

### ✅ 生産者自身の公式資料（現行世代）

- ✅ **`https://www.dunnvineyards.com/`** —— 現行トップページ（1 ページ構成。Story / Vineyards / People を内包）。
  🔴 **live が 403 のため Internet Archive の **2026-02-15** capture（`web/20260215113751id_/`）から取得。gzip 43,166 B → 本文 18,098 字。**
- ✅ **`https://dunnvineyards.com/wines/`** —— `The Wine`。**2025-08-10** capture。本文 1,939 字。
  🔴 **`Howell Mountain Cabernet` と `Napa Valley Cabernet` の定義、「32 months in 100% new French oak」の逐語がここ。**
- ✅ **`https://dunnvineyards.com/place/`**（2024-04-21）／**`/story/`**（2024-08-30）／**`/family/`**（2024-05-26）
- ✅ **`https://www.dunnvineyards.com/tasting-notes/`**（2024-03-01・59,934 B）
  ⚠️ 🔴 **中身は評論家の評 37,700 字。**規則 3 により事実には一切使用していない。**
  🔴 **使ったのは**蔵のナビゲーション見出し**（`Howell Mountain` / `Howell Mountain Reserve El Camino` /
  `Howell Mountain — Trailer Vineyard` / `Napa Valley` / `Petite Syrah`）という構造情報だけである。**
- ✅ **`https://members.dunnvineyards.com/`**（52,141 B・2026-08-08 実取得）／**`/terms`**（45,249 B・同）
  🔴 **蔵の Commerce7 店舗コンフィグ JSON に `"legal_entity":"Dunn Vineyards LLC"` / `"company_name":"Dunn Vineyards"` /
  `"company_phone":"7079653642"` / `"company_email":"outreach@dunnvineyards.com"`。**
- ✅ **`https://www.dunnvineyards.com/robots.txt`**（2026-08-08 実取得・**HTTP 200**）
  🔴 **全文：`User-agent: *` ＋ `Crawl-delay: 10`。`Disallow` 0 行・`Sitemap` 0 行・AI エージェント宛の記述 0 件。**
- ✅ **`https://members.dunnvineyards.com/robots.txt`**（同）—— `Disallow: /credits/` のみ。🔒 **`/credits/` は取得していない。**

### 📄 生産者著作だが現行サイトから消えている資料（Internet Archive 経由）

- 📄 🔴 **`http://www.dunnvineyards.com/wines/current-releases/`（2014-10-20）** ——
  🔴🔴 **本ドシエで最も重い 1 本。「two labels」「up to 15% Napa Valley floor fruit」
  「The Howell Mountain wine label reads both the sub appellation…」「foil seal / hand dipped in red wax」の逐語がここ。**
- 📄 🔴 **`http://www.dunnvineyards.com/wines.htm`（2007-05-27）** ——
  🔴 **上と**逐語同文**。7 年離れた独立 capture 2 本で同一文であることを確認した（＝一過性のコピーではない）。**
- 📄 **`/vineyards/`（2014-10-20）** —— `Trailer` / `Harry Frank` / `Park Muscatine` / `Lake` の台木・クローン・区画名。
  🔴 **「We have irrigation within all of our vineyards, as we do not dry farm.」の逐語がここ。**
- 📄 **`/about.htm`（2007-05-27）** —— 年表の骨格。`Long Shadows` / `Feather` への言及。
- 📄 **`/wines/`（2014-10-20）／`/wines/library-wines/`（2014-10-20）／`/story/`（2019-09-07）／`/place/`（2019-09-07）／
  `/tasting-notes/`（2020-09-11）／`/vineyards.htm`（2007-05-29）**
- 📄 🔴 **`http://www.dunnvineyards.com/robots.txt`（2003-02-03）** ——
  🔴 **中身が `Netster` のドメインパーキング用 404 スクリプト。**RDAP の登録日 2004-01-10 より前のアーカイブは蔵のものではない**ことの証拠。**

### 🏛 公的登録簿／規制一次資料

- 🏛 🔴 **eCFR API（`https://www.ecfr.gov/api/versioner/v1/`）**
  - 🔴 **`titles.json` で title 27 の `latest_issue_date = 2026-07-06` を確定（🔴 **`2026-08-08` を指定すると 404 になる。日付は issue date でなければならない**）。**
  - 🔴 **`structure/2026-07-06/title-27.json`（1,267,845 B）を全取得し、**part 9 の 288 section を機械列挙**。
    `§9.23 Napa Valley` と `§9.94 Howell Mountain` を同定した。**
  - 🏛 **`full/2026-07-06/title-27.xml?part=9&section=9.23` / `…&section=9.94` / `…?part=4&section=4.25` を全取得。**
  - 🏛 🔴 **§9.94(c) 逐語「is part of the Napa Valley viticultural area」／§9.94(c)(1) の `1,400 foot contour line`／
    §4.25(e)(3)(ii) の `Not less than 85 percent`。**
- 🏛 **Verisign RDAP `https://rdap.verisign.com/com/v1/domain/dunnvineyards.com`** ——
  登録 `2004-01-10` / 満了 `2027-01-10` / 最終更新 `2026-01-10` / NS `NS57`・`NS58.DOMAINCONTROL.COM`。
- 🏛 **Internet Archive CDX API** —— `matchType=domain` で **639 URL**（HTML 200 capture 209 本・**PDF 0 件**）。
- 🏛 **`https://www.ccof.org/robots.txt` ／ `https://napagreen.org/robots.txt` ／ `https://www.ttb.gov/robots.txt`**（いずれも実取得）。

### 🔍 THÉSEUS DB / OBP intake

- 🔍 **`migration/out/export/db_wine_canonical.json`（928 レコード・**read-only**）** ——
  distinct producer **383**／`country=='USA'` **79** 件／`region` 全件 `California`／`appellation_id` 全件 `None`／
  `subregion` 38 種／`dunn` 真ヒット 0・衝突 1（`Jeb Dunnuck`）／`Howell` 3・`Trailer` 0・`Retro` 0。
- 🔍 **`obp_intake_normalized_20260804.json`（704 行・**read-only**）** —— `92c63dc989` と `75c667066b` の全欄。

### ⚠️ 取得できなかったもの／読めなかったもの —— 到達不能は不在の証拠ではない

| 経路 | 何が起きたか |
|---|---|
| 🔴 **TTB COLA Public Registry**<br>`ttbonline.gov/colasonline/` | 🔴 **3 セッションで計 5 リクエスト。**<br>🔴 **成功：`publicSearchColasBasic.do` の**検索フォーム**を 1 度だけ 200 で取得（44,012 B）。フィールドを機械抽出した ——
`searchCriteria.dateCompletedFrom` / `dateCompletedTo` / `productOrFancifulName` / `productNameSearchType` / `classTypeFrom` / `classTypeTo` / `originCode`。
🔴 **basic フォームに `brandName` は無い（brand 検索は advanced 側）。**<br>🔴 **失敗：検索 POST（`publicSearchColasBasicProcess.do?action=search`）は毎回 CAPTCHA。advanced フォームも CAPTCHA。**<br>🔴 **support ID：`5964387807082318873` / `5964387807080963480` / `5964387807080963912` / `5964387807083372459`**<br>🔒 **回避は一切行っていない。**🔴 **本バッチ通算 0/3。`D-2026-08-07-04`（intermittent）と整合する ——**フォームは通り、検索が通らない**という新しい粒度の観測である** |
| 🔴 **California Secretary of State**<br>`bizfileonline.sos.ca.gov/api/Records/businesssearch` | 🔴 **HTTP 403。`_Incapsula_Resource` を含むチャレンジページ。`incident_id=220000040139839434-406697106176999693`**<br>🔒 **回避していない**<br>⚠️ 🔴 **ブリーフは「Akamai bot-challenged」と記録していたが、実測は **Imperva/Incapsula** である。次バッチはこちらを引き継ぐこと** |
| 🔴 **`www.dunnvineyards.com` の live 取得** | 🔴 **最初の `robots.txt` のみ 200。以後すべて **HTTP 403**（75,193 B の汎用ページ・ベンダ識別子なし・support ID なし・`<title>403 - Forbidden</title>`）**<br>⚠️ 🔴 **自分の連続リクエスト（サイトマップ 8 経路の探索）による rate limit の可能性を**排除できない**。正直に記録する**<br>🔒 **回避していない。**現行世代の本文は Internet Archive の 2026-02-15 / 2025-08-10 capture から取得した |
| 🔴 **CCOF 事業者名簿** | 🔴 **`robots.txt` が `Disallow: /wp-json/` と `Disallow: /?rest_route=` を明示。**🔒 **`D-2026-08-06-12` により叩いていない。**
🔴 **取得しなかったものとして記録する。Dunn の CCOF 登録の有無は**不明**である** |
| ⚠️ **USDA Organic INTEGRITY Database** | ⚠️ **`/integrity/api/operations` `/integrity/api/OrganicOperations` `/integrity/api/operations/search` の 3 経路とも HTTP 200 で SPA の HTML シェル（約 9.5 KB）を返し、JSON を返さない。正しいエンドポイントを同定できず。「未取得」** |
| ⚠️ **Napa Green 認証事業者名簿** | ⚠️ **`/certified-members/` が HTTP 404。名簿 URL を同定できず。「未取得」** |
| ⚠️ **USPTO 商標登録簿** | ⚠️ **`tmsearch.uspto.gov/api-v1-0-0/tmsearch` は HTTP 405（POST 不可）、`assignment-api.uspto.gov` は **DNS 解決せず**。「未取得」** |
| ⚠️ **蔵の年次ニュースレター** | ⚠️ 🔴 **蔵は「**Our wines are sold direct to our loyal clients via our annual newsletter.**」と書き、
📄 2014 年版も「**the stories that we share with those who are interested**」と書く。**
🔴 **これが Dunn の唯一の per-vintage 資料である可能性が高いが、**web 上に 1 件も存在しない**（CDX 639 URL に PDF 0 件）。
**team による現物提供を待つ**」 |
| 🔒 **`members.dunnvineyards.com/credits/`** | 🔒 🔴 **`robots.txt` の `Disallow` 対象。**取得していない。** |

🔴 **陽性対照（同一セッション・同一 HTTP スタックで 200 が返ったもの）：**
**eCFR API（1.27 MB）／Verisign RDAP／Internet Archive CDX（639 行）＋ 23 本の capture 本文／
`members.dunnvineyards.com` の robots・terms・home／`www.ccof.org/robots.txt`／`napagreen.org/robots.txt`／`www.ttb.gov/robots.txt`。**
→ 🔴 **上表の失敗はいずれも**相手側の遮断または不在**であって、こちらの到達能力の問題ではない。**
