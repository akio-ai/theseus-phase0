# Odette

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 レコード）に本生産者のレコードは実測 0 件。**`producer` 完全一致（大小・前後空白を無視）**0 件**、かつ**全 29 フィールドに対する `odette` 部分文字列走査でも 0 件**（散文フィールド `description` / `description_en` / `obp_note` / `obp_note_en` / `tasting` / `tasting_en` / `terroir` / `winemaking` を含む）。→ **本行は真正の GAP であり、matcher の取り落としではない。**
> 🔴 **ただし「GAP」の判定は「バイト同一 `name` が無いこと」を確認したうえで初めて成立する（隣接 Napa 行の教訓）。**実測: 印字文字列 `'Reserve,' Napa Valley Chardonnay` およびその 4 変種を `name` に対してバイト比較したところ、**`Napa Valley Chardonnay` だけが 1 件ヒットし、それは `kongsgaard-napa-chard`（`producer` = `Kongsgaard Wine`）である。**⚠️ **これは別生産者であり、本行のマッチ先ではない。**varietal トークンを剥いだ素朴な照合はここに誤着地しうる → §Canonical Conflict。
> ⚠️ **`classification` は producer-safe な locus ではない。**実測 `classification == "Napa Valley Chardonnay"` は **3 レコード / 2 生産者**（`kongsgaard-the-judge`・`kongsgaard-napa-chard`・`far-niente-chardonnay`）。**この locus で producer を決めてはならない。**
> 🔍 **5 locus の PRESENCE 実測（928 中の非 null・非空）**: `producer` 928 ／ `name` 928 ／ `id` 928 ／ `region` 928 ／ `subregion` 928 ／ `country` 928 ／ **`classification` 856** ／ `appellation_id` 81。**`classification` と `appellation_id` は全件に在るわけではないので、そこでの 0 は「不在」を意味しない。他の 4 locus は 928/928 であり、そこでの 0 は真の不在である。**
> 🔍 canonical の `producer` 異なり数は**実測 383**。⚠️ 384 は引用しない。🔍 Napa を `region`/`subregion` に持つレコードは実測 **44 件**、うち Chardonnay は **3 件のみ**（Kongsgaard ×2・Far Niente ×1）。**Odette は 0 件。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`www.odetteestate.com`） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（TTB COLA Public Registry・eCFR 27 CFR part 4・Verisign RDAP） ／ `🏢` **機関発行者**（Stags Leap District Winegrowers Association） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:813a9a8429` | `UNITED STATES \| WHITE > NAPA` | `'Reserve,' Napa Valley Chardonnay` | 2023 | $555 | `unresolved` 0.0（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔴 **intake の `proposed_canonical_producer` は `null`。**プロンプトが `proposed_canonical_producer: "Odette"` と読める形で渡してきたが、**intake ファイル実物では `null` であり、`"Odette"` は `source_producer_raw`（生メニュー文字列）である。**ファイルを優先した。
> 🔍 intake `evidence` は `canonical 384 生産者に一致・別名・近似いずれも無し: 'Odette'` と書くが、**「384」は実測 383 と食い違う。**結論の向き（不一致）は本書の独立走査と一致するが、**根拠の数値は誤っている。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否しない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=odetteestate.com&matchType=domain&output=json&fl=timestamp,original,statuscode,digest&collapse=urlkey&limit=20000`
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **2,229** ／ 🔍 **`limit=20000` に対し 2,229 なので切り詰めではない**（`limit` 値ちょうどではない） |
> | 日付幅 | **2012-05-06 → 2026-05-14** |
> | ステータス内訳 | 200:1,864 / 404:183 / 301:119 / 503:57 / 400:2 / 401:2 / 405:1 / 302:1 |
> | ホスト内訳 | `www.odetteestate.com` 1,859 ／ `www.odetteestate.com:80` 161 ／ `store.odetteestate.com` 115 ／ `api.odetteestate.com` 69 ／ `store.odetteestate.com:80` 20 ／ `odetteestate.com:80` 3 |
> | 年別 | 2012:4 2013:96 2014:90 2015:235 2016:534 2017:185 2018:122 2019:392 2020:157 2021:37 2022:77 **2023:24** 2024:110 2025:125 2026:41 |
> | PDF | 45 |
> | 🔴 **OBP のヴィンテージ（2023）の当該キュヴェ頁の捕捉** | **0 本。**`chardonnay` を含む捕捉 URL は実測 5 本のみで、**2023 年産の Reserve Chardonnay 頁は 1 度も捕捉されていない**（捕捉されているのは `2024-odette-reserve-chardonnay`〔2026-05-14〕、`2017 Odette Reserve Chardonnay`〔store, 2019-07-16〕、および Adaptation / PlumpJack の Chardonnay 3 本）。 |
> | ✅ **にもかかわらずヴィンテージ特定に支障は無い理由** | **本サイトはヴィンテージごとに恒久 URL を切る方式であり、`/wines/2023-odette-reserve-chardonnay` は 2026-08-09 現在も live で HTTP 200（61,367 B）を返し、本文が自ら `2023` を名乗る。**→ 🔴 **ブリーフが警告する「rotating vintage notes 頁」型ではないので、「target vintage を載せた最初の捕捉を、それを載せない直前の捕捉で挟む」という代替統制は不要である。**⚠️ ただし **md5 archive-vs-live 統制は当該頁について実行不可能**（捕捉 0 のため比較対象が無い）。 |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コストゼロ）**
> ✅ `https://www.odetteestate.com/robots.txt`（**74 B**・`text/plain`）は本文に **`User-agent: *` / `Disallow:`（値なし＝禁止パスなし） / `Sitemap: https://www.odetteestate.com/sitemap.xml`** を持つ。⚠️ **`robots.txt` が SPA 殻を返す型でも、custom 404 HTML を返す型でもないことを、本文に `User-agent:` を目視して確認した。**（`http://odetteestate.com/robots.txt` は 301 を返すので `-L` 必須。301 のまま読むと 0 B になる。）
> **禁止パスが 1 本も無いため、辞退の判断そのものが発生しない。失われた被覆は 0。**
> 🔴 **negative control**: `https://www.odetteestate.com/zzz-negative-control-xyz` → **HTTP 404 / 51,281 B**。**hard 404 が実在するので、`/wines/2023-…` の HTTP 200 は soft-404 ではない。**（サイズだけ見ると 404 の方が小さいが、本文特異性で判定した。）
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 「文字列がそれらしい」では採用していない**
>
> ⚠️ **`odetteestate.com` は当初こちらの推測で当てた文字列であり、ドメイン推測は 0-for-42 である。**したがって推測を根拠にせず、下の 3 経路を独立に測った。**経路 ① は閉じなかった。**閉じたのは **③（登記側の法人同定 ↔ サイト印字の一致）を RDAP 登録日と接合した形**である。
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 機関ディレクトリの外部リンク | **Stags Leap District Winegrowers Association `/wineries`（HTTP 200・17,722 B）の会員一覧は実測 15 軒**: Baldacci / Chimney Rock / Cliff Lede / Ilsley / Lewis Cellars / Lindstrom / Missimer / Pine Ridge / Quixote / Regusci / **Shafer** / Silverado / **Stag's Leap Wine Cellars** / Stags' Leap Winery。**Odette は含まれない。**（陽性対照 3 件 = Shafer・Stag's Leap Wine Cellars・Pine Ridge が実在し canonical にも在る ⇒ 一覧は生きている。）`stagsleapdistrict.com/sitemap.xml` は **404**。`napavintners.com` は会員詳細・検索とも **404**。 | ❌ **閉じない** |
> | ② 機関フィシュ本文のメールドメイン | 🏛 **TTB COLA の詳細頁は Contact Information に担当者の名（`ELISE` / `TERI` / `Kristi`）しか出さず、メールもURLも刷らない。**⚠️ 🏛 **TTB の permittee CSV（`ttb.gov/images/pdfs/foia/frl-wine-bw.csv`）は HTTP 404 を 58,368 B の HTML 頁で返す**——「機関の 404 が正常頁より大きい」型そのもの。CA ABC の license-query URL も **404 / 82,057 B**。 | ❌ **閉じない**（登録簿側が沈黙） |
> | ③ 🏛 **登記法人 ↔ サイト印字の一致**（＋ RDAP 登録日の接合） | 🏛 **RDAP（`rdap.verisign.com`、negative control `zzq-not-a-domain-xyz9.com` → 404 で facet 実在を確認）: `ODETTEESTATE.COM` `registration` = **2012-03-02**、`expiration` 2027-03-02、NS `NS17/NS18.WORLDNIC.COM`。**登録は本書が依拠する全資料に先行する。**<br>🏛 **TTB COLA**: brand `ODETTE` のラベルは **`BWN-CA-17168` = `VILLA ENCINAL PARTNERS, L.P.`** および **`BW-CA-5830` = `PLUMPJACK WINERY, VILLA ENCINAL PARTNERS, L.P., AIRELLE WINES, INC., GP, MOSWEN LLC GP`** で申請されている。<br>✅ **サイト側フッターは全頁で `5998 Silverado Trail, Napa, CA 94558` / `707.224.7533` / `wineconcierge@plumpjack.com` / `© 2026 A PlumpJack Collection Winery` を刷る。**メールドメイン `plumpjack.com` と `© A PlumpJack Collection Winery` が、**TTB 側の許可名義 `PLUMPJACK WINERY` と一致する。**<br>📄 **2013-11-15 捕捉の同ドメイン旧版**が **`Odette Estate | 5998 Silverado Trail, Napa Valley, CA 94558 | T. 707.224.7533`** と **`PlumpJack`（2 回）** を刷っている ⇒ **住所・電話・親グループが 2013 → 2026 で同一。** | ✅ **閉じる** |
>
> 🔴 **⚠️ 経路 ① が閉じなかったことは、ブリーフが今バッチで測った「機関の外部リンクは単独では耐久経路でない」の裏返しの事例である。**ここでは機関側が**そもそも当該生産者を載せていない**。**「AVA 団体の会員一覧に無い」は「その AVA に在らない」ではない**——Stags Leap District Winegrowers Association は任意加入の団体であり、加入は AVA 内所在の要件ではない。→ §Staff Notes の must-not-say。
> 📄 **旧版と live の間にドメイン移転・所有者交代を示す捕捉ギャップは無い**（2012〜2026 の全年に捕捉が在り、最少の 2012 でも 4 本）。⚠️ RDAP は現在の登録しか報告しないが、2013 年捕捉本文が現在と同一事業を示しているので「別テナント期」は否定される。

---

## Identity

- **Canonical Name（本書の提案）**: `Odette Estate`
- 🏛 **TTB ラベル上の Brand Name**: **`ODETTE`**（COLA 5 件すべてで brand 欄は `ODETTE`）
- 🏛 **法人・免許名義（brand ではない）**:
  - **`VILLA ENCINAL PARTNERS, L.P.`** — 醸造所免許 **`BWN-CA-17168`**（2013-12-03・2014-01-03 の ODETTE ラベル 3 件の principal place of business）
  - **`PLUMPJACK WINERY, VILLA ENCINAL PARTNERS, L.P., AIRELLE WINES, INC., GP, MOSWEN LLC GP`** — 醸造所免許 **`BW-CA-5830`**（2013-04-28 および 2020-12-23 の ODETTE ラベル 2 件）
  - 🔴 **米国の登録簿は brand ではなく「法人 + bonded premises」で引く。**`Odette` という文字列で引ける法人は存在しない。**`BW-CA-####` / `BWN-CA-####` が法人であり、`ODETTE` は brand に過ぎない。**
- ✅ **グループ**: `A PlumpJack Collection Winery`（全頁フッター、2026 年時点）。✅ 姉妹ブランドは **PlumpJack**（Oakville）と **CADE**（Howell Mountain）と自社が述べる。
- **Aliases**: `Odette` / `Odette Estate` / `Odette Estate Winery` ／ 📄 旧メール `Info@odettewinery.com`（2013 捕捉）⇒ **`odettewinery.com` という第 2 ドメイン文字列が過去に刷られている。**❓ 現在の状態は未検証。
- **セカンドラベル**: ✅ **`Adaptation`**（同社サイトの `wines` サイトマップに 3 本）。
- ⚠️ 🔴 **同名の別物が COLA に実在する。**`productOrFancifulName=ODETTE` / `type=F` の唯一のヒットは **TTB ID `24029001000272`・permit `NY-I-21663`・brand `ODETTE`・fanciful `JULIE & TOBY BAINBRIDGE`・origin `FRANCE`・`TABLE WHITE WINE`（2024-02-20）** であり、**フランス産・ニューヨークの輸入者名義の別ワインである。**`Odette` は普通のフランス人女性名なので、文字列一致だけで同定してはならない。

## Overview

✅ Odette Estate は Napa Valley 南東部、**Stags Leap District** に 45 エーカーの自社畑を持つワイナリーである。✅ 設立の意思決定は 2011 年、ブランドとしての登場は 2012 年で、**PlumpJack Collection の 3 番目のワイナリー**として、PlumpJack（Oakville）の豊満な Cabernet と CADE（Howell Mountain）の骨太な Cabernet に対し、**Stags Leap District の優美さ・繊細さを担う位置づけ**で構想された。✅ 自社設計の醸造所は **LEED Gold 認証（2017 年取得）**である。

🔴 **本 OBP 行の Chardonnay は、この Stags Leap District の自社畑のワインではない。**✅ 造り手自身が `2023 Odette Reserve Chardonnay` の頁で **「Carneros AVA の Hudson Ranch（Henry Road 沿い）」の 2 区画**から造ると明記している。**Odette の estate = Stags Leap District の Bordeaux 品種畑であり、Chardonnay は Carneros の購入果である。**この区別は本行を語るうえで最重要である。

## History

- ✅ 「Accounting for just 1% of Napa Valley's vineyard acreage, the extraordinary terroir of Stags Leap District inspired our founders to establish Odette in **2011**.」（`/about/place`）
- ✅ 「In **2012**, Odette emerged from this vision to showcase the elegance, nuance, and delicacy of Stags Leap District Cabernet Sauvignon.」（`/about/history`）⚠️ **2011 と 2012 は同社サイト内で用法が異なる**（前者は「設立を志した」、後者は「ブランドが世に出た」）。**どちらか一方を「創業年」と断定しない。**
- 🏛 **登録簿側の最初の痕跡**: RDAP のドメイン登録 **2012-03-02**、最初の ODETTE ラベル承認 **2013-04-28**（2012 年産 Chardonnay）。**サイトの物語と登録簿の時系列は矛盾しない。**
- ✅ 建築は **Juan Carlos Fernandez**（図面クレジットは **Signum Architecture**）。「evening gowns」を思わせる造形で、名の由来は ✅ **チャイコフスキー『白鳥の湖』と Proust** に置かれている。
- ✅ **Andrew Haugen** が Odette Estate および Adaptation の Head Winemaker で、**2015 年からチームに在籍**。
- ✅ **John Conover** — General Manager + Managing Partner（同社サイトの署名付き引用）。
- 📄 2013-11-15 の旧版は自らを「Odette Estate, the newest addition to the PlumpJack…」と紹介しており、**当時から PlumpJack 傘下であることを自ら刷っていた。**

## Location

- ✅ **所在地: 5998 Silverado Trail, Napa, CA 94558**（電話 707.224.7533）。📄 **2013 年捕捉と 2026 年 live でバイト一致。**
- ✅ **自社畑: Stags Leap District、45 エーカー。**Vaca 山脈沿い。「valley within a valley」——周囲の丘に囲まれ、隣接地区より涼しい。✅ **San Pablo 湾からの冷気と霧**が日々流れ込む Napa Valley 南東部の立地により、**ボルドー 5 品種すべて**（Cabernet Sauvignon / Merlot / Malbec / Petit Verdot / Cabernet Franc）を自社畑で栽培。
- ✅ **自社畑の土壌 4 種**（同社の記述）: `Perkins Gravelly Loam`（細かい火山性土・排水良好）／ `Bale Clay Loam`（Napa 川の堆積土 + Vaca 山脈の古土）／ `Clear Lake Loam`（細かい砂岩と頁岩・低地）／ `Boomer Gravelly Loam`（先史時代の地滑り起源・急斜面）。
- 🔴 **本 OBP 行のブドウの産地は上記のいずれでもない。**✅ **Hudson Ranch, off Henry Road, Los Carneros AVA**。✅ 造り手は当該区画の土壌を **「well-drained, crunchy sandstone soils of volcanic origin」** と記す（2024 年頁）。
- ✅ **ラベル上の産地表示**: 頁見出しは `2023 Odette Reserve Chardonnay, napa valley`、Details 欄の Appellation は **`Los Carneros, Napa Valley`**。🏛 Los Carneros AVA の Napa 側は Napa Valley AVA の内側にあるため、**両表記は 27 CFR 上いずれも成立しうる。**❓ **現物ラベルにどちらが刷られているかは未確認**（→ §Open Questions）。**メニューの `Napa Valley` は誤りではない。**

## Farming

- ✅ **自社畑 45 エーカーは有機栽培。**「Across our **45 acres** of vineyards, we employ the traditional organic farming practices. From natural fertilizers to cover crops, the vines at Odette are cultivated without harsh chemical additives」（`/about/stewardship`）。
- ✅ **「every Odette Estate wine is made from certified organic grapes」**（`/about/history`）。
- 🔴🔴 **この記述の射程は「Odette **Estate** wine」＝ Stags Leap District の自社果のワインである。本 OBP 行の Reserve Chardonnay は Carneros の Hudson Ranch 果であり、この文からは有機であると言えない。**✅ 造り手は Chardonnay について有機の主張を一切していない（2023 / 2024 いずれの頁にも無い）。→ **§Staff Notes の must-not-say 筆頭。**
- ⚠️ **「certified organic」の認証主体・認証番号・認証年は、造り手側が公表していない。**🏛 **USDA Organic INTEGRITY による裏取りは本セッションでは実行不能**（ブリーフの実測どおり Angular SPA 殻が HTTP 200 で返り、応答サイズがクエリで変動するため陽性対照が立たない）。🔴 **陽性対照が立たない以上、本書は「認証の有無」についていずれの向きにも主張しない。**現時点で言えるのは **「造り手が自ら certified organic と述べている（✅ 造り手層）」ことのみ**であり、**登録簿による確認は取れていない。**
- ✅ **醸造所の環境認証は別物として確かに在る**: **LEED Gold（2017 年以降）**。同社が挙げる施策 —— リサイクル海上コンテナによる事務・実験室棟、フライアッシュ 30% のコンクリート、自然空調のための穿孔アルミパネル、**2,500 平方フィートの太陽光パネル**、自然温度制御のケーブ、温度制御発酵タンク、自然採光のためのポリカーボネート構造パネル、**雨水を用いた灌漑システム**、EV 充電設備。🔴 **LEED は建築物の認証であって、栽培の認証ではない。**混同しない。

## Winemaking

🔴 **以下はすべて `2023 Odette Reserve Chardonnay` 頁の記述であり、本 OBP 行そのものの製法である**（✅ 造り手層・ヴィンテージ自己申告）。

- ✅ **夜間手摘み**、日の出前に醸造所へ搬入。
- ✅ **全房をプレスへ投入**し、**3 時間のゆるやかなプレスサイクル**。**果汁を意図的に酸素に触れさせて**からステンレスタンクへ。
- ✅ **野生酵母による自然発酵の開始**。発酵中の果汁をタンクから **フレンチオーク樽**へ移し、**主発酵は樽内で 3 か月かけて完了。**
- 🔴 ✅ **マロラクティック発酵は 2024 年春に亜硫酸添加によって「arrested（止められた）」。**⇒ **MLF は完遂していない。**⚠️ **これは 2024 年産と対照的で、2024 年頁は MLF を中盤の厚みの由来として積極的に挙げている。ヴィンテージ間で製法が同一ではない。**
- ✅ **各樽を別々に sur lie 熟成**し、**瓶詰め直前に最終ブレンドを組む。**✅ **一部の樽にのみ穏やかな清澄（fining）**。
- ✅ **Details（造り手申告）**: Blend **100% Chardonnay** ／ Appellation **Los Carneros, Napa Valley** ／ **収穫日 2023-10-13** ／ **瓶詰日 2025-02-13** ／ **アルコール 14.6%**
- ✅ **クローン**: 2023 年は **「Old Wente」クローンのみ**、Hudson Ranch の 2 区画から。⚠️ **2024 年からは Hudson Ranch の新区画（Montrachet クローン）が加わる。**✅ 造り手自身が「Traditionally, Odette Reserve Chardonnay has been crafted **exclusively** with California's special "Old Wente" clone. Vintage **2024** welcomes a new parcel」と書いており、**2023 と 2024 は別構成である。**

## Style

- ✅ **2023 年の造り手自身のテイスティング記述**（要約・原文は §Sources）: レモンを帯びた透明感のある金色。**パイ生地にレモンカードを詰めたような**香りに、乾燥アプリコット、白桃、繊細なスイカズラ。味わいは**「発火寸前まで完璧に焼いたマシュマロ」**、キャラメルアップル、潮気、レモン様の酸。**摩擦のないクリーミーさ**が流れ、フェノリックな質感と清潔な余韻。
- 🔍 **上の製法から機械的に導ける輪郭**（THÉSEUS 内部導出・造り手の言葉ではない）: **MLF を止めている**ため乳酸由来の柔らかさは限定的で、**酸は残る方向**。一方 **全房プレス + 酸素接触 + 樽内主発酵 + 樽別 sur lie** は厚みと質感を与える。**14.6% というアルコールは Napa の Chardonnay として高めの部類**であり、「痩せた酸の高いシャルドネ」ではない。→ **酸とボリュームが同居する型。**
- ✅ **自社の Cabernet 側の自己規定**は「iron fist in a velvet glove」（Head Winemaker 評、Stags Leap District の Cabernet について）。🔴 **これは Cabernet の話であって、この Chardonnay の話ではない。**

## Important Cuvées

✅ **2026-08-09 現在、`events/sitemap-wines.xml` が列挙する現行ラインナップは実測 6 本**（サイトマップ全件・抜粋ではない）:

| ラベル | ワイン | 備考 |
|---|---|---|
| Odette | **2024 Odette Reserve Chardonnay** | 🔴 **現行 Chardonnay はこの 1 本のみ。** |
| Odette | 2022 Odette Reserve Cabernet Sauvignon | |
| Odette | 2022 Odette Estate Cabernet Sauvignon | |
| Adaptation | 2022 Adaptation Cabernet Sauvignon | セカンドラベル |
| Adaptation | 2021 Adaptation Cabernet Sauvignon | セカンドラベル |
| Adaptation | 2022 Adaptation Petite Sirah | セカンドラベル |

### 🔴 本 OBP 行の同定 —— `Reserve` はカテゴリー語か、キュヴェ名か

**結論: `Reserve` は本生産者にとって TTB に登録された Fanciful Name（=ラベル上の識別名）であり、単なるカテゴリー語ではない。物理ラベル調査タスクは不要である。**

🏛 **統制**: TTB COLA は本セッションで生存。陽性対照 `BOLLINGER` = **B:292 / F:3 / E:295**（B/F/E が相互に非包含であることも同時に再現）。陰性対照 `ZZQXNOTAWINERY` = **3 型とも 12,548 B・カウント行なし**。
🏛 **`productOrFancifulName=ODETTE`、`dateCompleted` 2012-01-01〜2026-12-31、3 型すべて**: **B:5 / F:1 / E:6**。⚠️ **`ODETTE ESTATE` は 3 型とも陰性対照と同じ 12,548 B**——**長い文字列は絞り込まない（むしろ 0 になる）**の再現。

🏛 **CA 産 5 件の実測（Fanciful Name 列が決定的に効いた）**:

| TTB ID | 承認日 | permit | **Fanciful Name** | Brand | 品種 | Vintage |
|---|---|---|---|---|---|---|
| `13079001000356` | 2013-04-28 | `BW-CA-5830` | **（空欄）** | ODETTE | **Chardonnay** | 2012 |
| `13323001000231` | 2013-12-03 | `BWN-CA-17168` | **`ESTATE`** | ODETTE | Cabernet Sauvignon | 2012 |
| `13337001000341` | 2014-01-03 | `BWN-CA-17168` | **`RESERVE`** | ODETTE | Cabernet Sauvignon | 2012 |
| **`13337001000345`** | **2014-01-03** | `BWN-CA-17168` | **`RESERVE`** | **ODETTE** | **Chardonnay** | **2013** |
| `20350001000839` | 2020-12-23 | `BW-CA-5830` | **（空欄）** | ODETTE | Cabernet Sauvignon | — |

🔴 **これは `CDX-15`（メニューのキュヴェ欄がカテゴリー語を運ぶ）が本行では成立しない事例である。**理由は 3 つ、いずれも実測:
1. 🏛 **TTB `13337001000345` は `Fanciful Name = RESERVE` / `Grape Varietal = Chardonnay` を持つ。**すなわち **`Reserve` は ODETTE ブランドの Chardonnay ラベルに実際に刷られる識別名として TTB に登録されている。**
2. 🏛 **同一生産者内で Fanciful Name が識別子として機能している。**`ESTATE`（Cab）／ `RESERVE`（Cab）／ `RESERVE`（Chard）／ 空欄（Chard 2012・Cab 2020）が併存する。**空欄の Chardonnay と `RESERVE` の Chardonnay が別々に登録されている**ことが、`RESERVE` が装飾語ではなく**弁別語**である直接の証拠である。
3. ✅ **造り手自身が現行ラインナップで当該ワインを `Odette Reserve Chardonnay` と称し、URL スラッグにも `reserve` を含める。**📄 Archive の store 捕捉（2019-07-16）にも `2017 Odette Reserve Chardonnay`（品番 `OD17CHSC7`）が在り、**少なくとも 2013 年産から 2024 年産まで連続する銘柄名である。**

🏛 **米国法上の `Reserve` の地位（27 CFR part 4 の本文で検証、断定の借用ではない）**:
- 🔴 **eCFR API（`title-27.xml?part=4`、2026-01-01 版、タグ除去後 148,559 字）で `reserve` の全出現を数えた結果、`Reserve` は 3 回のみ、そのすべてが編集上のプレースホルダ `[Reserved]`（§4.21(d)・§4.32(a)(3)・§4.40(b)）である。**小文字 `reserve` は **0 回**、大文字 `RESERVE` も **0 回**。→ **27 CFR part 4 には `Reserve` の定義・基準・使用制限が一切存在しない。**
- 🏛 **代わりに `Reserve` が乗る根拠条項は §4.34 である**: 「In addition to the mandatory designation for the wine, there may be stated **a distinctive or fanciful name**」。**`Reserve` はこの "distinctive or fanciful name" にあたり、内容についての要件を伴わない。**
- ⚠️ **ただし「無規制」と言い切るのは行きすぎる。**part 4 に定義が無いことは確かだが、**§4.39 の誤認惹起表示の一般禁止は依然かかる**。正確な言い方は **「`Reserve` は 27 CFR part 4 に定義も基準も持たず、熟成・収量・選果について何も保証しない任意の fanciful name である」**。
- 🏛 **対照的に、メニューの残り `Napa Valley Chardonnay` は任意ではない。**§4.23(a)「The names of one or more grape varieties may be used as the type designation of a grape wine **only if** the wine is also labeled with an appellation of origin」——**品種名は原産地表示と対でなければ使えない。**⇒ **`Napa Valley Chardonnay` は法定の「原産地 + 品種」の対であって、キュヴェ名の一部ではない。**
- 🏛 **`Estate` の方は逆に規制語である。**§4.26(a): `Estate bottled` は、ワイナリーが表示された viticultural area 内に所在し **(2) 表示 AVA 内の自社所有・自社管理地で全ブドウを栽培**し、(3) 破砕から瓶詰めまで連続工程で行った場合に限られる。🔴 **本 Chardonnay は Carneros の他者畑（Hudson Ranch）の果実なので、`Estate bottled` を名乗れない。**✅ **事実、造り手はこの Chardonnay に `Estate` を用いていない**（`Estate` は Stags Leap District の Cabernet 側に付いている）。**メニューが `Reserve` と刷っているのは正確である。**

🔍 **⇒ メニュー印字 `'Reserve,' Napa Valley Chardonnay` の分解（確定）**
`Reserve` = 🏛 TTB 登録の Fanciful Name（キュヴェ識別名） ＋ `Napa Valley` = 🏛 §4.23(a) が要求する原産地表示 ＋ `Chardonnay` = 🏛 品種の type designation。
**⇒ OBP 2023 行は `Odette Estate — Odette Reserve Chardonnay, Napa Valley, 2023` に一意に対応する。**

🔍 **「Chardonnay が何本あるか」の実測と、それでも曖昧にならない理由**
- ✅ **現行ラインナップの Chardonnay は 1 本のみ**（`2024 Odette Reserve Chardonnay`）。
- ⚠️ **ただし歴史的には Odette ブランドの Chardonnay は 2 系統ある**: 🏛 **Fanciful 空欄の 2012 年産 Chardonnay**（TTB `13079001000356`）と、🏛 **`RESERVE` の 2013 年産以降**（TTB `13337001000345`）。**もし本行が 2012 年だったなら、この 2 本はメニュー情報だけでは分離できず物理ラベル調査が必要だった。**
- ✅ **しかし本行は 2023 年産であり、造り手の 2023 年専用頁が live で存在し、`Reserve` を冠した Chardonnay を 1 本だけ示す。**加えて 📄 2019 年の store 捕捉も 2017 年産で同じ 1 本構成。**⇒ 分離済み。物理ラベル調査タスクは起票しない。**
- ⚠️ 🔴 **Adaptation ブランドにも Chardonnay が存在した**（📄 store 捕捉: `2011 Adaptation Chardonnay`・`2013 Adaptation Chardonnay`）。**同じ醸造所の別ラベルなので、`Odette` と印字された本行とは別物である。**混同しない。

## Staff Notes

**core 3**

1. 🔴 **「Odette は Stags Leap District のワイナリー。でもこのシャルドネは Stags Leap のブドウではない。」** ✅ 自社畑 45 エーカーは Stags Leap District でボルドー 5 品種。**この Reserve Chardonnay は Carneros の Hudson Ranch、"Old Wente" クローン 2 区画から。**Carneros は San Pablo 湾の冷気が入る Napa で最も涼しい一角で、シャルドネの銘醸地。**「Napa の Chardonnay」だが「Stags Leap の Chardonnay」ではない**——これが一番よく間違えられる点。
2. ✅ **「野生酵母、樽内発酵、樽別シュール・リー。ただしマロは止めてある。」** 夜間手摘み → 全房 3 時間プレス（あえて酸素に触れさせる）→ 野生酵母で発酵開始 → フレンチオーク樽で主発酵を 3 か月 → **2024 年春に亜硫酸で MLF を停止** → 樽別 sur lie → 瓶詰め直前にブレンド。**「樽は使うが乳酸のバターは足していない」**という説明が、14.6% のボリュームと残る酸の同居を一言で説明できる。
3. ✅ **「PlumpJack Collection の 3 番目のワイナリー。建物は LEED Gold。」** PlumpJack（Oakville）、CADE（Howell Mountain）に続く 3 軒目として **Stags Leap District の優美さ**を担う位置づけ。醸造所は建築家 Juan Carlos Fernandez による設計で **2017 年に LEED Gold**——リサイクル海上コンテナ、太陽光 2,500 sqft、雨水灌漑。**造り手名 `Odette` は『白鳥の湖』と Proust に由来する**と自社が述べており、建物の造形もドレスの流れを模している。話の掴みとして安全。

### ⚠️ must-not-say（言ってはならないこと）

- 🔴🔴 **「オーガニック栽培のシャルドネです」と言ってはならない。**✅ 造り手の有機の記述は **「our 45 acres」＝ Stags Leap District の自社畑**と **「every Odette **Estate** wine」**に限定されており、**Carneros の Hudson Ranch 果である本ワインには及ばない。**造り手はこの Chardonnay について有機を一切主張していない。加えて 🔴 **USDA Organic INTEGRITY は本セッションで陽性対照が立たず（SPA 殻が HTTP 200・サイズがクエリで変動）、認証の有無は登録簿でも確認できていない。**⇒ **有機の話題は Cabernet に限る。**
- 🔴 **「エステートもの／Estate Bottled です」と言ってはならない。**🏛 §4.26(a)(2) は表示 AVA 内の自社所有・管理地で全ブドウを栽培することを要求する。**他者畑の果実なので法的に名乗れないし、造り手も名乗っていない。**⚠️ なお **`Estate` は Odette の Cabernet 側の実在するラベル名**（TTB Fanciful `ESTATE`）なので、**「Odette に Estate というワインがある」こと自体は正しい。混ぜない。**
- 🔴 **「Reserve は上級キュヴェの格付けです／長期熟成させた証です」と言ってはならない。**🏛 **27 CFR part 4 に `Reserve` の定義は 1 件も存在しない**（`Reserve` の 3 出現はすべて `[Reserved]` というプレースホルダ）。**§4.34 の "distinctive or fanciful name" にすぎず、熟成・収量・選果を何も保証しない。**この生産者にとっては**単に銘柄名**である。⚠️ **逆に「Reserve は意味のない飾り言葉です」も言ってはならない**——🏛 TTB に Fanciful Name として登録された弁別語であり、**この造り手では空欄ラベルの Chardonnay と実際に区別されていた。**
- 🔴 **「Stags Leap District の生産者組合のメンバーです」と言ってはならない。**🏢 **Stags Leap District Winegrowers Association の会員一覧 15 軒に Odette は含まれない**（実測）。⚠️ **ただし「だから Stags Leap District に無い」も言ってはならない**——同協会は任意加入であり、加入は AVA 内所在の要件ではない。**畑の所在について語るなら、協会ではなく造り手の記述と住所を根拠にする。**
- ⚠️ **「マロラクティック発酵でクリーミーです」と言ってはならない。**✅ **2023 年は MLF を止めている。**⚠️ **ただし 2024 年産は MLF を厚みの由来として明記しているので、ヴィンテージが変わったら言い方も変える。**
- ⚠️ **「Old Wente クローンと Montrachet クローンのブレンド」と言ってはならない。**✅ **Montrachet クローンが入るのは 2024 年からで、2023 年は Old Wente のみ。**
- ⚠️ **創業年を「2011 年」または「2012 年」と一方に断定しない。**✅ 造り手自身が 2 つの年を別の意味で使っている。「2011 年に構想され、2012 年にブランドとして登場した」が安全。
- 🔴 **canonical に Odette は 1 件も無い。**`Napa Valley Chardonnay` という文字列は canonical では **Kongsgaard** のワイン名であり、**Odette と結び付けてはならない。**
- ⚠️ **同名の別ワインが存在する。**🏛 COLA に **フランス産の `ODETTE`（NY 輸入者 `NY-I-21663`、2024 年）** が別に在る。`Odette` は普通のフランス人女性名なので、他店のリストで見た `Odette` が同じ造り手とは限らない。

## Akio's Insight

## Canonical Conflict

**なし（conflict ではなく GAP）。**

🔍 本生産者は canonical に **0 件**であるため、衝突しうるレコードの組が存在しない。以下は conflict ではないが、**将来の昇格時に踏みうる罠**として記録する（`REGISTER.md` には書き込んでいない）。

- ⚠️ **`kongsgaard-napa-chard` の `name` は `"Napa Valley Chardonnay"` であり、本行の印字 `'Reserve,' Napa Valley Chardonnay` から `Reserve` と句読点を落とすと**バイト同一になる**。🔴 隣接 Napa 行では varietal トークンを剥いだ照合が正解に着地したが、**本行で同じ操作をすると別生産者（Kongsgaard）に誤着地する。**⇒ **`name` のバイト一致は、`producer` の一致を伴って初めて採用してよい。**
- ⚠️ **`classification == "Napa Valley Chardonnay"` は 3 レコード / 2 生産者**（Kongsgaard ×2・Far Niente ×1）に乗る。**producer 決定の locus として使えない。**
- 🔍 **昇格時の推奨（実行しない）**: 新規 `producer = "Odette Estate"`、レコード `id` 候補 `odette-reserve-chardonnay`、`region`/`subregion` は Napa 系既存 44 件の表記に合わせる。⚠️ **`subregion` を `Stags Leap District` にしてはならない**——このキュヴェの果実は Los Carneros である。**confidence: high（TTB Fanciful Name + 造り手のヴィンテージ専用頁の二重確認）。**

## Sources

**✅ 造り手の署名層**（`www.odetteestate.com`、2026-08-09 取得、すべて HTTP 200・自ドメイン）
- `/wines/2023-odette-reserve-chardonnay`（61,367 B）—— 🔴 **本 OBP 行そのものの頁。**製法・収穫日 2023-10-13・瓶詰日 2025-02-13・アルコール 14.6%・`Los Carneros, Napa Valley`・`100% Chardonnay`・蔵出し価格 $82。
- `/wines/2024-odette-reserve-chardonnay`（61,801 B）—— 2024 年の Montrachet クローン追加と MLF の扱いを 2023 年と対照するために使用。
- `/about/place`（64,114 B）・`/about/stewardship`（126,227 B）・`/about/history`（74,431 B）・`/contact`（70,090 B）
- `/robots.txt`（74 B・`text/plain`・`Disallow:` 空）・`/sitemap.xml` → `/sitemap-pages.xml`（4,206 B）・`/events/sitemap-wines.xml`（1,523 B・**現行 6 本の全件**）
- 引用（§4.39 に配慮し短く帰属付きで）: 2023 年の官能記述冒頭 —— 「pours an enchanting lemon-tinted crystalline gold color」。

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`：**2,229 ユニーク URL / 2012-05-06 → 2026-05-14**（上表）。
- `web.archive.org/web/20131115000000/http://www.odetteestate.com/`（13,774 B）—— 住所 `5998 Silverado Trail` / 電話 `707.224.7533` / `PlumpJack` ×2 / 旧メール `Info@odettewinery.com`。**真正性の時系列確認に使用。**
- store 捕捉 `2017 Odette Reserve Chardonnay`（`OD17CHSC7`、2019-07-16）—— **Reserve Chardonnay の銘柄連続性の証拠。**
- ⚠️ **2023 年産 Chardonnay 頁の捕捉は 0 本。**md5 archive-vs-live 統制は当該頁について**実行不能**。**本書は代わりに、live 頁がヴィンテージ専用 URL で 2023 を自称している点に依拠している。**

**🏛 公的登記・法令**
- **TTB COLA Public Registry**（`ttbonline.gov`、`curl` で HTTP 200。⚠️ ブリーフの警告どおり `urllib` 経由の TLS 失敗と遮断は区別できないため `curl` を用いた）。陽性対照 `BOLLINGER` B:292/F:3/E:295、陰性対照 `ZZQXNOTAWINERY` 3 型とも 12,548 B。`ODETTE` B:5/F:1/E:6。詳細 5 件の TTB ID は §Important Cuvées の表。
- **eCFR API** `https://www.ecfr.gov/api/versioner/v1/full/2026-01-01/title-27.xml?part=4`（179,218 B）—— §4.23(a)・§4.26(a)・§4.34、および `Reserve` の全出現走査。
- **RDAP** `rdap.verisign.com/com/v1/domain/odetteestate.com`（2,629 B）—— registration 2012-03-02。陰性対照 404。

**🏢 機関発行者**
- **Stags Leap District Winegrowers Association** `/wineries`（17,722 B）—— 会員 15 軒。**Odette 不在（陽性対照 3 件生存）。**

**⚠️ 沈黙・使用不能だった登録簿（不在の主張には使っていない）**
- **USDA Organic INTEGRITY** —— SPA 殻。陽性対照が立たず。**有機認証についていずれの向きにも主張しない。**
- **TTB permittee CSV**（`ttb.gov/images/pdfs/foia/frl-wine-bw.csv`）—— **HTTP 404 を 58,368 B の HTML で返す。**
- **CA ABC license query** —— **HTTP 404 / 82,057 B。**
- **Napa Valley Vintners** —— 会員詳細・検索とも **HTTP 404。**
- 🔴 **本書は上記 4 件の沈黙から、いかなる不在も導いていない。**
- 🔴 **フランス系スタック（Agence Bio / INAO / SIRENE / Demeter France / Biodyvin）は米国生産者に適用されないため実行していない。実行していない登録簿のゼロは報告しない。**

## Confidence

reached_70: YES

🔍 **概ね 88%。**根拠と限界を分けて記す。

**強い（複数層が独立に一致）**
- **本 OBP 行の同定**: 🏛 TTB Fanciful Name `RESERVE` + Chardonnay の登録、✅ 造り手のヴィンテージ専用頁、📄 Archive の銘柄連続性の**三重**。**曖昧さは残っていない。**
- **`Reserve` の法的地位**: 🏛 27 CFR part 4 本文を直接走査して定義 0 件を確認済み（伝聞ではない）。
- **産地の切り分け（Stags Leap District の estate ≠ Carneros の Chardonnay）**: ✅ 造り手自身の明記。**must-not-say の中核であり、ここが最も価値が高い。**
- **法人・免許の同定**: 🏛 `VILLA ENCINAL PARTNERS, L.P.` / `BWN-CA-17168` / `BW-CA-5830`。**brand `ODETTE` とは別物として押さえた。**
- **ドメイン真正性**: ③ が RDAP 登録日（2012-03-02）と 📄 2013 年捕捉の住所・電話一致、🏛 TTB 許可名義との `PlumpJack` 一致で閉じた。

**弱い（明示して残す）**
- ⚠️ **有機認証を登録簿で裏取りできていない**（USDA INTEGRITY 陽性対照が死亡）。✅ 造り手の自己申告としてのみ記載し、**当該 Chardonnay には適用していない。**
- ⚠️ **現物ラベルの産地表記（`Napa Valley` か `Los Carneros` か）が未確認。**⚠️ **ただしこれは本行の同定には影響しない**（品種 + `Reserve` で一意）ので、**物理ラベル調査タスクは起票していない。**
- ⚠️ **2023 年産に対応する COLA 行が存在しない**（CA 産の最終行は 2020-12-23）。**カリフォルニア州内販売のみのワインは COLA 免除がありうるほか、承認は brand 単位で再利用されうるため、これは矛盾ではない。**⚠️ **ただし「2023 年産のラベルを TTB で確認した」とは言えない。**確認したのは **`RESERVE` + Chardonnay という組み合わせが ODETTE ブランドで TTB に登録されている**という事実である。
- ⚠️ **新オーク比率・樽の内訳・生産本数・畑の区画面積は造り手が公表していない**（deferrable 項目）。**推測で埋めていない。**

## Open Questions

1. ❓ **2023 年産 Odette Reserve Chardonnay の現物ラベルの原産地表記は `Napa Valley` か `Los Carneros` か。**造り手頁は見出しで `napa valley`、Details で `Los Carneros, Napa Valley` と書き分けている。⚠️ **本行の同定には影響しないため物理ラベル調査は起票していないが、canonical 昇格時に `subregion` をどちらにするかの判断材料になる。**
2. ❓ **自社畑の「certified organic」の認証機関・認証番号・初回認証年。**造り手は認証名を出さず、USDA INTEGRITY は陽性対照が立たなかった。**別セッションで INTEGRITY が生きていれば決着する。**
3. ❓ **2021〜2022 年産 Reserve Chardonnay の有無。**現行サイトは 2024 のみ、Archive は 2017 のみを保存しており、**間の年の頁は live からも Archive からも取れない。**⚠️ 本行（2023）には影響しない。
4. ❓ **`odettewinery.com`（📄 2013 年に自ら刷った第 2 ドメイン文字列）の現状。**⚠️ **造り手自身が過去に印字したドメインが失効・再登録されていた場合、スクワット risk が生じる。**本書はこのドメインを一切参照していない。
5. ❓ **`VILLA ENCINAL PARTNERS, L.P.` の現在の法人状態と、2023 年ヴィンテージ時点での状態。**🔴 **CA SOS `bizfileonline` は Incapsula 殻（HTTP 200）を返すためこのセッションでは引けず、TTB permittee CSV も 404 だった。**⚠️ **したがって「2023 年産を造った法人が現在も同一である」ことは確認できていない。**造り手サイトのフッターが 2026 年時点で `A PlumpJack Collection Winery` を名乗っていることのみが根拠である。
6. ❓ **Odette が Stags Leap District Winegrowers Association に加入していない理由**（脱退か未加入か）。⚠️ 会員一覧の過去版を Archive で追えば判別しうるが、**本行の記述には不要と判断して深追いしていない。**
