# Soter Vineyards

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない。**928 レコードの export 全体を機械走査し、`producer` 完全一致・
> **レコード全文（JSON 全体）への部分一致**の両方で、`Soter` / `soter` / `Mineral Springs` / `Yamhill` / `Willamette` /
> `Carlton` / `Beacon Hill` の**すべてが 0 件**であることを実測した。OBP は 2 行。
> 🔴 **これは Abreu 型の「gap（不在）」であって、conflict（衝突）ではない。「生産者が存在しない」を表す register class は無い。無理に当てはめない。**
> 🔒 **canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.sotervineyards.com` 本体・同ドメイン配信の公式テクニカルシート PDF とボトル画像）
> `📄` **生産者ドメインで配信されているが著作者が第三者**（🔴 **本件では `/founders/` の大半がこれである。下記参照**）
> `🏛` **公的登録簿／規制一次資料** —— **eCFR 27 CFR §4.23・§4.25・§4.26・Part 9（§9.90 / §9.183 / §9.202 ほか）／
>    Demeter USA 公式 Biodynamic Directory（`biodynamicfood.org`）／Salmon-Safe 公認名簿／LIVE Certified 会員名簿／Verisign RDAP**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-07 ／ 一次資料: **`https://www.sotervineyards.com/`**
> 走査元: **`robots.txt` → `sitemap_index.xml` → 下位サイトマップ 7 本（`page` 37 / `portfolio` 31 / `mec-events` 13 /
> `tatsu_header` 1 / `tatsu_footer` 1 / `portfolio_categories` 1 / `mec_category` 1）を全列挙し、重複除去後 85 URL を機械確定した。**
> **うち解説頁・資産頁 18 件（本文計 131,891 字）を取得。さらにそこから蔵の公式 PDF **73 件**の URL を機械抽出し、7 件を取得した。**
> 🔴 **`robots.txt` は `User-agent: *` / `Disallow:`（＝空＝全パス許可）＋ `Sitemap:` の 2 要素のみ。`Crawl-delay` は無い。
> ClaudeBot / GPTBot を名指しする記述も、AI エージェント宛の指示文も 0 件である。**
> ⚠️ 🔴 **ただし本サイトは既定の User-Agent に対して HTTP `403` を返す（実測）。通常のブラウザ UA では `200` を返す。
> 本調査は CAPTCHA・bot チャレンジには一度も遭遇しておらず、いかなる回避も行っていない。この挙動は方法論として記録する。**
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— OBP 2 行ちょうどに、蔵の per-vintage テクニカルシートが存在した。しかも年が完全一致する。**
> ✅ 🔴 **`22estch_sheet_scores_print.pdf`（2022 Estates Chardonnay）と `23msr_sheet_scores_print.pdf`
> （2023 Mineral Springs Ranch Pinot Noir）。品種・産地・畑・アルコール・生産本数・認証・醸造/熟成を 2 本とも確定した。**
>
> | | 🔴 **2022 Estates Chardonnay**（行 1・$170） | 🔴 **2023 Mineral Springs Ranch Pinot Noir**（行 2・$235） |
> |---|---|---|
> | **VARIETY** | ✅ **100% Chardonnay** | ✅ **Pinot Noir** |
> | 🔴 **APPELLATION** | ✅ **100% Willamette Valley** | 🔴 ✅ **`Willamette Valley`** —— **`Yamhill-Carlton` ではない** |
> | **VINEYARD** | 🔴 ✅ **5% Mineral Springs / 95% Eola-Amity Hills Estate** | ✅ **Mineral Springs Vineyard** |
> | **ALCOHOL** | ✅ **13.2%** | ✅ **13.6%** |
> | **PRODUCTION** | ✅ **1,089 cases** | ✅ **2,543 Cases** |
> | **CERTIFICATIONS** | ✅ **Certified Biodynamic, Demeter, Organic, CCOF** | ✅ **Biodynamic, Demeter, Organic, CCOF** |
> | **醸造・熟成** | ✅ **100% 樽発酵 ／ 新フレンチオーク 36% ／ MLF 100% ／ 樽 12 か月＋ステンレス 6 か月 ／ 瓶熟 12 か月** | ✅ **40 日間の長期マセラシオン ／ 全房 30% ／ 新フレンチオーク 45% ／ 樽 12 か月 ／ 瓶熟 8 か月** |
>
> 🔴🔴 **本ドシエ最大の発見 —— メニューの `Yamhill-Carlton` は、蔵のシートが宣言する産地表示と食い違う。**
> ✅ 🔴 **2023 MSR Pinot Noir の `APPELLATION` 欄は `Willamette Valley` である。2022 年の同ワインも `100% Willamette Valley` である
> （2 ヴィンテージのシートを両方実読した）。**
> ✅ 🔴 **一方、畑そのものは Yamhill-Carlton AVA にある ——「**Mineral Springs Ranch is a 250-acre Biodynamic farm and vineyard
> in the Yamhill-Carlton AVA in the heart of the Willamette Valley.**」（`/soter-vineyards-assets/`）**
> 🔴 **そして蔵は `Yamhill-Carlton` を名乗る**別のワイン**を持っている ——
> ✅ **`Origin Series 2023 Yamhill-Carlton Pinot Noir`：`APPELLATION 100% Yamhill-Carlton AVA` / `VINEYARD 100% Gran Moraine Vineyard`。
> シート本文が「**just down the road from our home site of Mineral Springs Ranch**」と明記する ——**別の畑**である。**
> → 🔴 **すなわちメニューの `'Mineral Springs Ranch,' Yamhill-Carlton Pinot Noir` は、
> **畑の所在地（Yamhill-Carlton）**と**ラベルの産地表示（Willamette Valley）**を混同している。
> しかも蔵には `Yamhill-Carlton` を実際に名乗るワインが別に存在するため、卓上で取り違えが起きうる。**
> 🏛 **法的には両方成立しうる。**§4.25(e)(3)(ii) は 85% を要求し、Yamhill-Carlton（§9.183）は Willamette Valley（§9.90）に
> **入れ子**であるから、Yamhill-Carlton 産果実 100% の酒が上位の Willamette Valley を名乗ることは適法である。
> **蔵は名乗れた下位 AVA を名乗らなかった。**→ §Important Cuvées / §Canonical Conflict ③
>
> 🔴 **本ドシエ最大の収穫 ② —— `'Estates'` はメニューの造語ではない。ラベルに刷られている。ただし「キュヴェ名」ではなく「シリーズ名」である。**
> ✅ 🔴 **1400 dpi でフロントラベルを実読した：銅版画（葡萄を運ぶ 2 人）／ `SOTER`（セリフ体・大）／ **`ESTATES`（スモールキャップ）**
> ／ 金の横罫 ／ `Chardonnay`（スクリプト体）。**
> ✅ 🔴 **蔵自身のシート冒頭も「**Wines in the 'Estates' series are comprised of grapes grown entirely from our Estate holdings**」と
> 書き、**series** という語を使う。実際 `Estates Pinot Noir` / `Estates Chardonnay` / `Soter Estates Pinot Noir Rosé` /
> `Soter Estates Pinot Blanc` の 4 本が存在する（資産頁の機械列挙）。**
> → 🔴 **Grgich `'Estate,'`（Batch 10）や Turley `'Estate,'`（Batch 14）とは**結論が逆**である。ここでは menu が正しい。
> **パターンの存在は当該行がそのパターンの実例であることの証拠にならない**（`3f-10`）——本件はその 6 度目の確認であり、
> Ridge と並ぶ「メニューが正確だった側」の 2 例目である。**
> 🔴 **複数形（`Estates`）は実際に仕事をしている。**2022 年の中身は **95% Eola-Amity Hills ＋ 5% Mineral Springs** ——
> **2 つの estate にまたがる**。単数の `Estate` では表せない。**
>
> 🔴 **そして `ESTATE GROWN` が首ラベルにある。Joseph Phelps と同型の緊張が、ここでも成立する。**
> ✅ 🔴 **首ラベル実読（1400 dpi）：中央に `2022`、両脇に 2 行で `ESTATE GROWN` が回り込んで刷られている。**
> 🏛 🔴 **27 CFR §4.26(a)(2) は `Estate bottled` に「**grew all of the grapes … on land owned or controlled by the winery**」を課し、
> §4.26(d) は「**No term other than Estate bottled may be used on a label to indicate combined growing and bottling conditions.**」と定める。**
> ✅ 🔴 **ところが蔵自身のシートが、`Estate` の意味を**自分で括弧に入れて**説明している ——
> 「**With recent property acquisitions, and the perfection of long-term leases and grape contracts, we can now rely on secure,
> "Estate" controlled sourcing for all the wines that carry the Soter name.**」**
> 🏛 🔴 **`controlled` は §4.26(c) の定義語である（3 年以上の賃貸借等に基づき栽培行為の全部を自ら行う土地）。
> すなわち蔵は「所有」ではなく「支配」であることを、法定用語のまま自分で書いている。**
> ⚠️ 🔴 **本書は違法性を一切主張しない。**確定したのは 2 点だけ ——**①刷られている語は `Estate bottled` ではない
> ②蔵自身が `leases and grape contracts` に依る `"Estate" controlled sourcing` と書いている。** → §Staff Notes ③
>
> 🔴🔴 **本ドシエ最大の逆転 —— 認証は「蔵の名前では引けない」。ランチの名前で引ける。**
> 🏛 🔴 **Demeter USA の公式 Biodynamic Directory（`biodynamicfood.org`。`robots.txt` は `Disallow:` ＝全許可）を
> **a–z 全 26 文字列挙**し、会員 **185 件**を機械確定した。**
> 🔴 **`Soter` は 0 件である。ところが `M` の欄に **`Mineral Springs Ranch` / `10880 29 Mineral springs Road, Carlton, OR 97111`**
> が登録されている。蔵のサイト全頁フッターの住所 `10880 NE MINERAL SPRINGS ROAD, CARLTON, OREGON` と一致する。**
> → 🔴 **`CDX-43` の登録簿版である。「ブランド名は生産者キーではない」——`Soter` で検索した者は「認証なし」と誤結論する。
> 実体は `Mineral Springs Ranch` の名義で登録されている。**
> 🔴 **陽性対照：同名簿は Oregon の同業を完全に返す（`Ackley Brands, Montinore Estate` / `Beaver Creek Vineyards` /
> `Keeler Estate Vineyard` / `King Estate Winery` / `Willamette Valley Vineyards, Inc.` / `Winderlea Vineyard & Winery`）。
> さらに Tony Soter の California 時代の勤務先 `Spottswoode Estate Vineyards` も同名簿にある。到達失敗ではない。**
>
> 🔴 **一方 LIVE は逆方向に振れた —— 蔵が名乗り、名簿が持っていない。**
> ✅ **蔵の主張：「**Soter Vineyards maintains a **LIVE-certified production facility**…**」（`/winemaking/`）。
> テクニカルシート下端の認証ロゴ帯にも `LIVE CERTIFIED SUSTAINABLE WINE` が入る。**
> 🏛 🔴 **ところが LIVE Certified の会員名簿（`livecertified.org/visit` の Drupal ビュー `certified_members` を実データから抽出）は
> **284 件**で、`12th and Maple Wine Company` から `Élevée Vineyard` まで A–Z 完全に解決するにもかかわらず、
> `Soter` も `Mineral Springs Ranch` も `10880` も **0 件**である（S 欄は `Smith & Perrin Vineyards, LLC` → `St. Innocent Winery` と
> 連続し、間に該当なし）。同名簿は Carlton 97111 の他事業者を 11 件持つ。**
> ⚠️ 🔴 **本書は「LIVE 認証が無い」とは言わない。**名簿は「訪問」頁に紐づく会員マップであり、掲載の網羅性を蔵側で保証したものではない。
> **本書が言うのは「LIVE 自身の会員名簿には、完全列挙しても掲載が無い」ことだけである。** → §Farming / §Open Questions 2
>
> 🔴 **Salmon-Safe は 3 つ目の型 —— ブランド名でそのまま当たった。**
> 🏛 ✅ **Salmon-Safe 公式「Salmon-Safe Wine List by Vineyard」の `S` 欄に **`Soter Vineyards`** が掲載されている
> （`Sokol Blosser Winery` と `Spindrift Cellars` の間）。修飾語（特定ワイン限定の注記）は付いていない。**
> 🏛 🔴 **しかも Salmon-Safe 自身が理由を書いている ——「**Salmon-Safe and Demeter have harmonized standards so that West Coast
> vineyards that achieve biodynamic certification also earn Salmon-Safe certification.**」
> → **Demeter 認証（＝Mineral Springs Ranch 名義）が Salmon-Safe を連れてきている。2 つの登録簿が互いを説明する。**
>
> ⚠️ 🔴 **`CDX-30` の検証結果 —— 本件では Darioush 型の隠しレイヤーは**存在しなかった**。ただし機序が Joseph Phelps と違う。**
> 🔴 **2 件の PDF について ①`pdftotext -layout` ②`pdftotext -raw` ③`pdftoppm` 150/200 dpi 可視面レンダリング
> ④`pdfimages -all` による埋め込み画像 7 件の全抽出 ⑤`/OCProperties` `/OCG` `/Annots` `/JS` `/EmbeddedFile` のバイト走査、を実施した。**
> 🔴 **テキスト層は**両モードとも 0 文字**（`pdffonts` の埋め込みフォントも 0 ＝ 文字はすべてアウトライン化されている）。
> 光学レイヤー（OCG）0・注釈 0・JS 0・埋め込みファイル 0。埋め込み画像はボトル写真・評点バッジ・認証ロゴ帯のみで、
> **別ワインのデータを持つ画像は 0 件**である。**
> → 🔴 **クリーンな反証例。Joseph Phelps は「テキスト層があり、可視面と一致した」。本件は「テキスト層がそもそも存在しない」。
> どちらも `CDX-30` の否定例だが、**同じ検査で同じ結論に至る経路が 2 通りある**ことを記録する。`CDX-30` は base rate ではない（`CDX-47`）。**
>
> ⚠️ 🔴 **soft-404 ハザードは本サイトには**存在しなかった**。**
> 🔴 **存在しない PDF URL（`…/99zzz_sheet_print.pdf`）と存在しない頁（`/this-page-does-not-exist-zzz/`）を実際に叩き、
> **いずれも HTTP `404`** を返すことを確認した。したがって本ドシエの URL 列挙はワインを捏造していない。**
> ⚠️ 🔴 **ただし**別の**登録簿で同ハザードが出た ——**USDA Organic INTEGRITY（`organic.ams.usda.gov/integrity/`）は
> **未知のパスすべてに HTTP 200 で SPA の index を返す**。ここで「200 ＝ 存在」と解釈すれば全件捏造になる。→ §Sources
>
> 🔴 **`/our-story/` は Lorem ipsum のまま公開されている。**
> ⚠️ 🔴 **サイトマップに載り、ナビゲーションから到達でき、HTTP 200 を返す `/our-story/` の本文は
> 「**Lorem ipsum dolor sit amet, consectetur adipiscing elit…**」の 3 段落と「**This is an initial quote that captures the spirit
> and vision of the brand**」というプレースホルダである。蔵の「物語」は書かれていない。**
> → 🔴 **本ドシエが `/founders/` に依存せざるを得なかった直接の理由である。**
>
> 🔴🔴 **そしてその `/founders/` の大半は、蔵の文章ではない。**
> 📄 🔴 **`/founders/` は途中から見出し「**A Grower of Wine**」に切り替わり、直下に
> 「**Written by Tim Fish for Wine Spectator ／ JUNE 30, 2022**」と自ら明示し、末尾は「**READ ON winespectator.com**」で終わる。
> すなわち Wine Spectator 記事の全文転載である。**
> 🔒 🔴 **ブリーフ規則 5 により、生産者ドメインで配信されていても**著作者が第三者なら事実源にできない**。
> 本書は当該部分を `📄` として隔離し、事実の典拠に一切使っていない。**
> ✅ 🔴 **同頁のうち蔵が書いた冒頭ブロック（`40 Years of Winegrowing`）のみを `✅` として採用した。**
> → 🔴 **`CDX-27`（Batch 15）の変種である。あちらは「登録簿の散文が蔵のコピーだった」。本件は「蔵の頁が第三者のコピーだった」。
> **ドメインは著作者ではない。**
>
> 🔴 **canonical に Oregon が存在しないことを再実測した —— Bergström（Batch 9）の所見は今も成立している。**
> 🔍 🔴 **canonical 928 レコードの国別内訳：France 845 / **USA 79** / Japan 4。そして **USA 79 件はすべて `region = 'California'`**。
> Oregon は `region` にも `subregion` にも 0 件（文字列 `Oregon` の全文一致 2 件は、いずれも France のレコードの英文解説中の言及である）。**
> → 🔴 **Soter を昇格させることは「生産者を 1 件足す」ことではなく、**地域語彙を新設する**ことである。
> `CDX-17` の Oregon 欠落・Batch 14 の `Zinfandel` 品種カテゴリ欠落と同型の、スキーマ側の作業になる。** → §Canonical Conflict ②
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Soter`**（2 行とも） |
| **Canonical Name** | 🔍 🔴 **存在しない。**canonical に該当レコード 0 件 |
| 🔴 **蔵の正式名称** | ✅ **`Soter Vineyards`** —— 全頁フッターの著作権表示 `COPYRIGHT SOTER VINEYARDS, 2026.`、利用規約の定義（`Soter Vineyards and Planet Oregon (collectively, "we," "us," or "our")`）、テクニカルシートのヘッダ `SOTER VINEYARDS` が一致 |
| 🔴 **ラベル上のブランド名** | ✅ 🔴 **`SOTER` の 1 語のみ**（1400 dpi 実読）。**`VINEYARDS` はフロントラベルに刷られていない**<br>🔴 **その下に階層語が入る ——行 1 は `ESTATES`、行 2 は `MINERAL SPRINGS RANCH`（いずれもスモールキャップ）** |
| 🔴 **法人名** | ⚠️ 🔴 **公的登録簿から確定できていない。**<br>⚠️ **TTB Public COLA Registry は HTTP 200 だが中身は CAPTCHA（`support ID` 付き）。Oregon Secretary of State の事業者検索（`egov.sos.state.or.us/br/…`）は Akamai の bot チャレンジ（`bobcmn` スクリプト）を返す。🔒 **いずれも回避を試みていない**（`CDX-46` が Oregon でも再現した）<br>🏛 🔴 **代替として Demeter USA 名簿が `Mineral Springs Ranch` を蔵の住所で登録している。ただしこれは認証名義であって法人名ではない** |
| 🔴 **所在** | ✅ 🏛 🔴 **`10880 NE Mineral Springs Road, Carlton, Oregon 97111` ／ `503.662.5600` ／ `info@sotervineyards.com`**<br>🔴 **①蔵の全ページのフッター ②テクニカルシート下端（`sotervineyards.com | 503.662.5600 | @soterwines`）③🏛 Demeter USA 名簿（`10880 29 Mineral springs Road, Carlton, OR 97111`）の 3 経路が一致する**<br>🔴 **ワイナリーの住所そのものが `Mineral Springs Road` である。畑名・ランチ名・道路名・認証名義がすべて同一語である** |
| 🔴 **創業** | ✅ **`1997` 年。**「**Tony and Michelle Soter founded Soter Vineyards in 1997**」（`/founders/` 蔵執筆ブロック）<br>✅ **最初のワインも 1997 年 ——「**the very first wine we ever produced as Soter Vineyards was our beloved 1997 Brut Rosé**」（`/winemaking/`）。🔴 **すなわちこの蔵はスパークリングから始まっている** |
| 🔴 **創業者** | ✅ 🔴 **`Tony Soter` と `Michelle Soter` の 2 名。**蔵は 2 人を並列で `FOUNDERS` と呼ぶ<br>✅ **Tony：「**gained recognition in California as the founder of Etude Wines, and consultant to luminaries such as Araujo, Shafer, Spottswoode, and Dalla Valle**」（`/founders/` 蔵執筆ブロック）**<br>✅ **Michelle：「**over 20 years of advertising and marketing experience**」。**「**her ardent and abiding convictions in environmentalism, organics, biodynamics, nutrition, and holistic living**」が Mineral Springs Ranch の構想を主導した**<br>🔴 **`Michelle Soter / VISIONARY FOUNDER / 1964 – 2019`（`/legacy/`）。2019 年に癌で逝去** |
| 📄 ⚠️ **創業者の経歴の詳細** | 📄 🔴 **`/founders/` の大半は Wine Spectator の Tim Fish 記事（2022-06-30）の全文転載である。**Stag's Leap Wine Cellars での初職、Chappellet、Spottswoode 初代醸造長、Etude 創業（1982）、Etude 売却（2001）、Beacon Hill（1997 取得 / 2005 売却）、Mineral Springs Ranch 取得（2001）、2006 年の Oregon 移住、Heirloom クローン 40% 等の記述はすべてこの記事に由来する<br>🔒 🔴 **本書はこれらを事実として採らない。**卓上で語る場合は「ワイン・スペクテイター誌の記事によれば」と出典を明示すること |
| 🔴 **現・醸造責任者** | ✅ 🔴 **`Chris Fladwood`（Winemaker）。**「**In 2009, Chris joined Soter Vineyards' winemaking team as Cellar Master. Over the years, he has worked his way up … to achieve his current position as Winemaker.**」（`/team/`）<br>✅ **「**Chris Fladwood is responsible for our entire winemaking operation**」——Planet Oregon・Origin Series・スパークリング・estate Pinot Noir のすべてを統括する。**🔴 **OBP 2 本とも彼の担当年である** |
| ✅ **その他の体制（`/team/` 実測）** | ✅ **`Jess Arnold` — Associate Winemaker（Biodynamic viticulture プログラムにも関与）／`Aquilles Giron` — Cellar Master（`Veteran of 15 Soter harvests`。全てのスパークリングを手動ルミアージュ）／`Antonio Verduzco` — Ranch Manager／`Emily Rozga` — viticulturist／`Fidelfa Giron` — cellar worker／`Hunter Anderson` — cellar lead／`Hallie Whyte` — managing director（📄 Wine Spectator 記事側の記載）** |
| 🔴 **所有** | ✅ 🔴 **Tony Soter。**Origin Series の頁が現在形で「**Winemaker Chris Fladwood and **Owner/Winegrower Tony Soter**, are engaged partners with our growers**」と書く。**⚠️ **買収・資本参加を示す記述は蔵の全 131,891 字に 0 件である** |
| 🔴 **ブランド階層（3 本立て）** | ✅ 🔴 **① `Soter Vineyards`（estate。`Mineral Springs Ranch` / `Estates` / `Mineral Springs Brut Rosé` ほか） ② `Soter Origin Series` ③ `Planet Oregon`**<br>✅ **「**In addition to our estate-grown wines, we produce select bottlings under our Soter Origin Series and Planet Oregon labels.**」（`/winemaking/`）<br>🔴 **利用規約は `Soter Vineyards and Planet Oregon` を同一運営者として定義する** |
| 🔍 **canonical id** | 🔍 🔴 **無し。**`producer` 完全一致 0 件、レコード全文の部分一致（`soter`）も 0 件。**過少でも過大でもなく、単に不在である** |
| 🏛 **ドメイン** | 🏛 **`SOTERVINEYARDS.COM` — Verisign RDAP：登録 `2001-08-23`／満了 `2027-08-23`／最終更新 `2025-08-24`。**🔴 **25 年の継続登録。登録年（2001）は Mineral Springs Ranch 取得年と同じである**<br>🏛 **`PLANETOREGON.COM` — 登録 `2003-04-27`／満了 `2027-04-27`（第 2 ブランドのドメイン）**<br>🏛 🔴 **1 文字トラップの排除：`SOTERWINES.COM` / `SOTERVINEYARD.COM`（単数形）/ `S0TERVINEYARDS.COM`（ゼロ）/ `SOTERSVINEYARDS.COM` を RDAP で probe し、**4 件とも `404`（.com に未登録）**。なりすまし用の類似ドメインは検出されなかった** |

---

## Overview

✅ **アメリカ、オレゴン州ウィラメット・ヴァレー。ヤムヒル郡カールトン、10880 NE Mineral Springs Road。
1997 年に Tony Soter と Michelle Soter が創業した。最初のワインは 1997 年のブリュット・ロゼ ——
この蔵はスパークリングから始まっている。**

✅ 🔴 **蔵の自己規定（`/winemaking/` 冒頭・大文字で組まれる 1 行）：**
✅ **「**SOTER VINEYARDS IS A WINEGROWING COMPANY.**」**
✅ **「**We focus on biodynamic grape growing as the key to creating rich flavor and substance in our wines.
Our cellar techniques look to the wisdom of past generations, and our approach is to trust these natural processes
to best evoke the voice and character of each vineyard we work with.**」**

### 🔴 製品体系（✅ `/soter-vineyards-assets/` `/origin-series-assets/` `/planet-oregon-assets/` 3 頁の機械列挙から確定）

| 階層 | 中身 | 位置づけ |
|---|---|---|
| ✅ 🔴 **`Soter Vineyards`（estate）** | 🔴 **`Mineral Springs Ranch Pinot Noir`（OBP 行 2）／`Estates Pinot Noir`／`Estates Chardonnay`（OBP 行 1）／`Soter Estates Pinot Noir Rosé`／`Soter Estates Pinot Blanc`／`Mineral Springs Brut Rosé`／`Mineral Springs Blanc de Blancs`／`Mineral Springs Micha Blanc de Noirs`／`Mineral Springs White Label Pinot Noir`／`Mineral Springs White Label Chardonnay`／`Brut Reserve`（旧 `Brut X`）** | 🔴 **OBP 2 行はいずれもここ。**🔴 **注意：この階層の中に**さらに 2 つの語**が並列に立つ ——`Mineral Springs (Ranch)` と `Estates`** |
| ✅ **`Soter Origin Series`** | ✅ **AVA 別・単一畑の Pinot Noir。取得できた 2023 年産だけで `Dundee Hills` `Eola-Amity Hills` `Ribbon Ridge` `Yamhill-Carlton` `Lower Long Tom`（`lwpn`）の 5 本** | 🔴 **買いブドウのライン。**「**all of the vineyards we work with are certified sustainable and often certified organic vineyards**」<br>🔴 **`Yamhill-Carlton` を実際に名乗るのはこちらである** |
| ✅ **`Planet Oregon`** | ✅ **Pinot Noir 中心のエントリー。`1% for the Planet®` 会員で売上の 1% を Oregon Environmental Council 等に寄付** | ✅ **`Responsibly sourced Oregon Pinot Noir`** |

🔴 **`Estates` は「キュヴェか、シリーズか」——本件の答えは明確である。**
🔴 **①**ラベルに実在する**（`SOTER` の直下・スモールキャップ・1400 dpi 実読） ②しかし蔵は自分で `series` と呼ぶ
③実際に傘下に **4 本**（Pinot Noir / Chardonnay / Pinot Noir Rosé / Pinot Blanc）がある。**
→ 🔴 **本書の判定：`Estates` は**シリーズ名（レンジ名）**である。ラベルに刷られているという点で Darioush `Signature`（ラベルに不在）とは違い、
傘下に複数ワインがあるという点で Joseph Phelps `Insignia`（単一キュヴェ）とも違う。**
→ 🔴 **`Mineral Springs Ranch` はこれとは別の語である ——こちらは**畑の名前**であり、同時に**ランチの名前**であり、
**認証の登録名義**であり、**ワイナリーの住所の道路名**でもある。1 語が 4 つの役を持つ。** → §Location

🔍 **THÉSEUS における状態は「2 行に対して 0 レコード」。producer 次元そのものが無い。**

---

## History

⚠️ **前置き。蔵は年表頁を持たず、`/our-story/` は Lorem ipsum のまま公開されている。
本節は ①蔵が自分で書いた頁（`/founders/` 冒頭ブロック・`/winemaking/` `/legacy/` `/biodynamics/` `/soter-vineyards-assets/`）と
②🏛 RDAP・eCFR のみで構成する。📄 Wine Spectator 記事の年号は**別表**に隔離し、事実として混ぜない。**

### ✅ 蔵自身の記述による年表

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **1997** | 🔴 **Tony と Michelle Soter が `Soter Vineyards` を創業。**「**on an unwavering commitment to their ideals in farming and craftsmanship**」 | ✅ **`/founders/` 蔵執筆ブロック** |
| 🔴 **1997** | 🔴 **最初のワイン `1997 Brut Rosé`（伝統方式スパークリング）。**「**the very first wine we ever produced as Soter Vineyards**」 | ✅ **`/winemaking/`** |
| 🏛 **2001-08-23** | 🏛 **`SOTERVINEYARDS.COM` 登録** | 🏛 **Verisign RDAP** |
| 🏛 **2003-04-27** | 🏛 **`PLANETOREGON.COM` 登録** | 🏛 **Verisign RDAP** |
| 🔴 **2009** | 🔴 **`Chris Fladwood` が Cellar Master として入社**（のち Winemaker） | ✅ **`/team/`** |
| 🔴 **2013** | 🔴 **250 エーカーの所有地を biodynamic farm へ転換開始。**「**they accomplished one of their ultimate goals in 2013, converting their 250-acre property into a certified biodynamic farm**」 | ✅ **`/founders/` 蔵執筆ブロック** |
| 🔴 **2016** | 🔴 **「**Certification was achieved in 2016.**」** | ✅ **`/founders/` 蔵執筆ブロック** |
| 🔴 **2019** | 🔴 **Michelle Soter 逝去（1964–2019）。**「**after a long and courageous battle with cancer**」 | ✅ **`/founders/` `/legacy/`** |
| 🔴 **2020** | 🔴 **「**In 2020, Winemaker Chris Fladwood has achieved a **Demeter-certified production process**, a traceable system**」**<br>🔴 **すなわち「畑の認証（2016）」と「醸造工程の認証（2020）」は別々の年である** | ✅ **`/winemaking/`** |
| **20 年以上前〜** | **ウィラメット・ヴァレーで伝統方式スパークリングの生産開始（「**over 20 years ago**」）** | ✅ **`/winemaking/`** |
| **〜2026** | **`Brut X` を `Brut Reserve` に改称**（資産頁が `Brut Reserve (formally Brut X)` と併記。**⚠️ 改称年は書かれていない**） | ✅ **`/soter-vineyards-assets/`** |

### 📄 ⚠️ 参考：Wine Spectator 記事（Tim Fish, 2022-06-30）が書く年 —— **本書は事実として採らない**

📄 **1975 年 Napa 着（Stag's Leap Wine Cellars）／1976 年 Spring Mountain 収穫／Chappellet で初の winemaker 職／
1982 年 Spottswoode 初代 winemaker・同年 `Etude` 創業／1980 年 Yountville の無償果実で初の Pinot／
1997 年 `Beacon Hill Vineyard`（44 エーカー）取得／2001 年 Etude を Beringer Blass へ売却・同年 `Mineral Springs Ranch` 取得／
2002–2003 年 尾根に 40 エーカー植栽／2005 年 Beacon Hill 売却／2006 年 Oregon 移住。**

⚠️ 🔴 **この記事と蔵自身の記述は、次の 1 点で数字が食い違う。**
📄 **記事：「**Mineral Springs, a former cattle ranch, spans **240 acres** in the Yamhill-Carlton AVA**」**
✅ **蔵（`/founders/` 冒頭・`/soter-vineyards-assets/`・2023 年シート）：**`250-acre`**
✅ 🔴 **蔵の 2022 年 MSR シート：**`a **240-acre** Biodynamic farm and vineyard`**
→ 🔴 **蔵自身の資料の中で 240 と 250 が併存する（2022 年シート＝240、2023 年シート＝250）。両方記録し、いずれも断定しない。**
→ **Open Questions 3**

⚠️ 🔴 **蔵が年を書いていないこと：**Mineral Springs Ranch の取得年、植栽年、Eola-Amity Hills の畑の取得年
（2022 年シートは「**recent property acquisitions**」としか書かない）、Ribbon Ridge の畑の取得年、`Brut X` → `Brut Reserve` の改称年、
Tony Soter の生年・経歴（蔵の頁には無く、記事側にしかない）。

---

## Location

| | |
|---|---|
| **Country** | **United States**（Oregon） |
| 🔴 **Region** | 🔴 **Oregon** —— 🔍 **canonical の USA 79 件はすべて `region = 'California'` であり、Oregon という値は存在しない。昇格には**地域語彙の新設**が要る** |
| **Subregion** | **Willamette Valley**（🏛 **27 CFR §9.90**） |
| 🔴 **蔵の所在** | ✅ 🏛 **`10880 NE Mineral Springs Road, Carlton, OR 97111`**（Mineral Springs Ranch 内） |
| 🔴 **ラベル上の産地表示** | ⚠️ 🔴 **2 本ともフロントラベルには産地表示が**無い**（1400 dpi 実読）。ラベルは `SOTER` ＋ 階層語 ＋ 品種名の 3 要素のみである。裏ラベルは未取得**<br>✅ 🔴 **テクニカルシートの `APPELLATION` 欄は 2 本とも `Willamette Valley`** |

### 🏛 🔴 AVA の法源（**eCFR の structure API から Title 27 Part 9 の 288 セクションを機械列挙して同定した**）

🔴 **ブリーフの指示どおり、条番号を記憶やブリーフから引かず、`ecfr.gov/api/versioner/v1/structure/2026-08-01/title-27.json` が返す
構造木を走査して確定した。**

| AVA | 条 | 逐語（実取得） |
|---|---|---|
| 🔴 **Willamette Valley** | 🏛 **§9.90** | 「**The Willamette Valley viticultural area is located in the northwestern part of Oregon**」 |
| 🔴 **Yamhill-Carlton** | 🏛 **§9.183** | 🔴 「**For purposes of part 4 of this chapter, "Yamhill-Carlton" is a term of viticultural significance.**」 |
| 🔴 **Eola-Amity Hills** | 🏛 **§9.202** | 🔴 「**For purposes of part 4 of this chapter, "Eola-Amity Hills" is a term of viticultural significance.**」 |
| **Ribbon Ridge** | 🏛 **§9.182** | （蔵が estate を持つと書く 3 つ目の AVA） |
| **Dundee Hills** | 🏛 **§9.180** | （Origin Series が名乗る） |
| **Lower Long Tom** | 🏛 **§9.281** | （Origin Series `lwpn` が名乗ると推定。⚠️ シート未取得） |

🏛 🔴 **入れ子の扱い ——§4.25(e)(3) は「**Not less than **85 percent** of the wine is derived from grapes grown within the boundaries
of the viticultural area**」を課すのみで、上位 AVA を名乗ることを禁じていない。**
🏛 **§4.25(e)(4)（overlap 条項）は「**An appellation of origin comprised of more than one viticultural area may be used in the case of
overlapping viticultural areas if not less than 85 percent … is derived from grapes grown in the overlapping area.**」——
これは「複数 AVA を並べて名乗る」場合の規定であり、本件（上位 1 つを名乗る）には適用されない。**
→ 🔴 **したがって：Yamhill-Carlton 産 100% の MSR Pinot Noir が `Willamette Valley` を名乗るのは適法である。
逆に `Yamhill-Carlton` を名乗ることも適法だったはずである。**🔴 **蔵は名乗れる下位 AVA を名乗っていない。**
→ **Joseph Phelps の Insignia が「名乗れたのに品種を名乗らなかった」のと同型の、意図的な上位表示である。**

### 🔴 蔵が公表する自社畑（**3 つの AVA。面積は 1 つしか出さない**）

✅ 🔴 **「**Today, our collection of grand-cru quality estate vineyards cover the appellations of **Yamhill-Carlton, Eola-Amity Hills,
and Ribbon Ridge**.**」（`/winemaking/`）**

| 畑 / 所在 | 蔵が書く事実 |
|---|---|
| 🔴 **`Mineral Springs Ranch`（MSR）／Yamhill-Carlton AVA §9.183** | ✅ 🔴 **`250-acre Biodynamic farm and vineyard in the Yamhill-Carlton AVA in the heart of the Willamette Valley`（`/soter-vineyards-assets/`・2023 年シート）**<br>⚠️ 🔴 **`240-acre`（2022 年シート）——蔵の資料内で不一致**<br>✅ **`Mineral Springs Vineyard consists of **50 acres** of Pinot Noir and Chardonnay situated along the ridge line of the property`**<br>✅ **`ancient marine soils`。`flanked to the west by the coast range, which offers a natural weather barrier and creates a relatively dry and warm microclimate`**<br>✅ **`planted to Pinot Noir and Chardonnay and includes a variety of clones among these several heirloom selections`**<br>🔴 **すなわち 250（または 240）エーカーのうち**ブドウは 50 エーカー**にすぎない。残りは牧草・穀物・果樹・家畜・森である** |
| 🔴 **Eola-Amity Hills の estate ／ §9.202** | ✅ 🔴 **2022 Estates Chardonnay の **95%** がここから来る。**⚠️ **畑名・面積・取得年を蔵は書いていない**<br>✅ **2022 年シートの言い回しは「**recent property acquisitions, and the perfection of long-term leases and grape contracts**」** |
| **Ribbon Ridge の estate ／ §9.182** | ⚠️ 🔴 **`/winemaking/` が AVA 名を挙げるのみ。畑名・面積・取得年・使用ワインのいずれも不明** |
| ⚠️ **`Gran Moraine Vineyard`（Yamhill-Carlton）** | ✅ 🔴 **Origin Series 2023 Yamhill-Carlton の果実源。**「**just down the road from our home site of Mineral Springs Ranch**」。🔴 **estate ではなく買いブドウ側の畑である** |

### 🔴🔴 本節の核心 —— `Mineral Springs` という語は 4 つの役を持つ

| 役 | 実体 | 典拠 |
|---|---|---|
| ① **ワイナリーの住所** | **`10880 NE Mineral Springs Road`** | ✅ **全頁フッター** |
| ② **農場（ランチ）の名** | **`Mineral Springs Ranch` — 250（/240）エーカー** | ✅ **`/soter-vineyards-assets/`** |
| ③ **畑の名** | **`Mineral Springs Vineyard` — 50 エーカー**（ランチ内の尾根） | ✅ **2023 年シート** |
| ④ 🏛 **認証の登録名義** | 🏛 🔴 **Demeter USA 名簿の登録名は **`Mineral Springs Ranch`**（`Soter` ではない）** | 🏛 **`biodynamicfood.org/beyond-organic/m`** |

🔴 **加えて、蔵の製品名にも 2 通りの用法がある ——`Mineral Springs Ranch Pinot Noir`（＝畑名つき・OBP 行 2）と、
`Mineral Springs Brut Rosé` / `Mineral Springs Blanc de Blancs` / `Mineral Springs White Label …`（＝`Ranch` 抜き）。**
→ 🔴 **`Mineral Springs` を含む文字列を機械的に畑・生産者・住所・認証名義のどれに解決するかは、この蔵では**必ず**曖昧になる。**
→ §Canonical Conflict ④

❓ **公式に無い**: Eola-Amity Hills と Ribbon Ridge の畑名・面積・取得年、MSR の標高・列方向・植栽密度・台木・樹齢、
クローン構成の内訳（`heirloom selections` の中身）、`Estates` シリーズの畑別比率（2022 Chardonnay の 95/5 以外の年）。

---

## Farming

### ✅ 蔵が自分で書いていること（**極端に多い。Joseph Phelps の完全な裏返しである**）

🔴 **蔵のサイト本文 131,891 字（18 頁）を機械検索した結果：**

| 語 | 出現 | 備考 |
|---|---|---|
| 🔴 **`biodynamic*`** | 🔴 **99 件** | 🔴 **専用頁 `/biodynamics/` を持つ。Joseph Phelps は 0 件だった** |
| **`organic`** | **10 件** | |
| **`sustainab*`** | **11 件** | |
| **`LIVE`** | **15 件** | ⚠️ **大文字語の単純一致（`live` を含む一般語も混入しうる）** |
| **`certified` / `Certified`** | **6 件** | |
| **`Demeter`** | **1 件**（`/winemaking/`） | 🔴 **サイト本文での言及は 1 度だけ。実質的な典拠はテクニカルシートの `CERTIFICATIONS` 欄である** |
| 🔴 **`Salmon Safe`** | 🔴 **0 件** | 🔴 **蔵は本文で一度も書かない。**ロゴ帯にのみ現れる |
| 🔴 **`B Corp`** | 🔴 **0 件** | 🔴 **同上。テクニカルシートのロゴ帯に `Certified B Corporation` があるだけ** |

✅ **蔵の中核の主張（`/biodynamics/`）：**
✅ **「**We farm with intention, not convention. Our biodynamically farmed vineyards **go beyond organic**, treating the land as a living
ecosystem. By nurturing soil, integrating animals, stewarding water, and fostering biodiversity, we craft wines that are deeply
expressive and intimately connected to their origin.**」**
⚠️ 🔴 **同頁のもう 1 文は、認証と実践を蔵自身が区別している ——
「**Mineral Springs Ranch and all additional Soter Vineyards are **farmed with biodynamic practices**.**」
🔴 **「practices」であって「certified」ではない。MSR 以外の畑（Eola-Amity Hills / Ribbon Ridge）の認証の有無を蔵は明言していない。**

✅ **具体の農法（`/biodynamics/`。蔵が書いた範囲）：**
✅ **合成殺菌剤・除草剤・化学肥料を使わない ／ 畝間に被覆作物（活力不足の区画にはマメ科、樹勢過多の区画にはイネ科） ／
鷹匠（falconer）による収穫期の鳥害防除 ／ テントウムシ・寄生蜂などの益虫による害虫防除 ／
スコティッシュ・ハイランド牛・鶏・豚・アヒル・羊・ヤギ・ロバの輪換放牧（堆肥・雑草管理・biodynamic preparation の資材源）。**

✅ **醸造施設側（`/winemaking/` `Innovation`）：**
✅ **`LIVE-certified production facility` の主張。LED・人感センサー・自然換気・地下貯蔵・タンクの断熱・可変周波数駆動、
有機物の堆肥化、段ボール/パレット/プラスチックのリサイクル、低流量洗浄。**

### 🏛 🔴 公的名簿による照合（**すべて陽性対照つき。3 通りの結果が出た**）

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 ✅ **Demeter USA 公式 Biodynamic Directory**<br>`biodynamicfood.org/beyond-organic/{a..z}` | 🔴 **`robots.txt` は `User-agent: * / Disallow:`（全許可）。a–z の 26 頁を全取得し、会員 **185 件**を機械確定した**<br>🔴 🔴 **`Soter` は 0 件。**しかし **`Mineral Springs Ranch` / `10880 29 Mineral springs Road, Carlton, OR 97111`** が `M` 欄に登録されている。蔵のフッター住所と一致する<br>🔴 **陽性対照：Oregon の同業を完全に返す（`Ackley Brands, Montinore Estate` / `Beaver Creek Vineyards` / `Keeler Estate Vineyard` / `King Estate Winery` / `Willamette Valley Vineyards, Inc.` / `Winderlea Vineyard & Winery` / `Lewis & Clark Lake Vineyard`）。さらに `Spottswoode Estate Vineyards`（Tony Soter の元勤務先）も掲載**<br>→ 🔴 **蔵の `Certified Biodynamic, Demeter` の主張は**登録簿で裏づけられる**。ただし**名義はランチ名**である |
| 🏛 🔴 ✅ **Salmon-Safe 公認名簿**<br>`salmonsafe.org/salmon-safe-wine/`（Salmon-Safe Wine List by Vineyard） | 🔴 **`robots.txt` は `Disallow:`（全許可）。A–Z の全リストを 1 頁で取得**<br>🔴 **`S` 欄に **`Soter Vineyards`** が掲載されている**（`Sokol Blosser Winery` と `Spindrift Cellars` の間。特定ワインへの限定注記なし）<br>🔴 **陽性対照：`Adelsheim Vineyard` `Bethel Heights Vineyard` `Brick House Vineyard` `Cristom Vineyards` `Domaine Drouhin` `Domaine Serene` `Stoller Vineyards` 等、数百件が A–Z 完全に解決する**<br>🏛 🔴 **さらに名簿側が理由を書いている ——「**Salmon-Safe and Demeter have **harmonized standards** so that West Coast vineyards that achieve biodynamic certification **also earn Salmon-Safe certification**.**」**<br>→ 🔴 **2 つの登録簿が互いを説明した。蔵が `Salmon Safe` を本文で 0 回しか書かないのに、名簿が持っている** |
| 🏛 🔴 ⚠️ **LIVE Certified 会員名簿**<br>`livecertified.org/visit`（Drupal ビュー `certified_members` の実データ） | 🔴 **`robots.txt` は存在しない（HTTP 404 ＝ 制限なし）。会員 **284 件**を機械抽出した（`12th and Maple Wine Company` … `Élevée Vineyard` の A–Z 完全解決）**<br>🔴 🔴 **`Soter` **0 件**／`Mineral Springs Ranch` **0 件**／`10880` **0 件**。**S 欄は `Saffron Fields` … `Smith & Perrin Vineyards, LLC` → `St. Innocent Winery` … `Sunnyside Vineyard` と連続し、間に該当が無い<br>🔴 **陽性対照：`Adelsheim`（3 畑）`Cristom Vineyards` `Bethel Heights` `Stoller Family Estate` `Zenith Vineyard` `Seven Springs Vineyard` `Shea Vineyard` などを正しく返す。Carlton 97111 の事業者も 11 件返す（`Carlton Hill Vineyard` `Domaine Serene - Abbey Oaks` `Fennwood Vineyard`（7250 NE Mineral Springs Road）ほか）**<br>→ 🔴 **蔵は `LIVE-certified production facility` と書き、シートのロゴ帯にも `LIVE` を入れ、Origin Series のシートは `CERTIFICATIONS: LIVE / Salmon Safe` と明記する。ところが LIVE 自身の会員名簿には掲載が無い**<br>⚠️ 🔴 **本書は「認証が無い」とは言わない。**同名簿は「訪問」頁に紐づく会員マップであり、掲載範囲を蔵側が保証したものではない。**言えるのは「完全列挙しても掲載が無い」ことだけである** → Open Questions 2 |
| 🏛 ⚠️ **USDA Organic INTEGRITY Database** | ⚠️ 🔴 **取得できなかった。**`organic.ams.usda.gov/integrity/` は Blazor Server の SPA で、**未知のパスすべてに HTTP 200 で index を返す**（soft-404 ハザードの実例）。実データは `organicapi.ams.usda.gov/IntegrityPubDataServices/OidPublicDataService.svc` にあるが `API_KEY_MISSING` で `403`<br>🔒 🔴 **API キーの取得はアカウント登録に当たるため行っていない。**したがって `CCOF` 経由の USDA 有機認証は**未検証**である。「無い」ではなく「取れていない」 |
| 🏛 ⚠️ **CCOF 会員名簿** | ⚠️ 🔴 **取得できなかった。**`ccof.org/resources/member-directory/` は JS レンダリングで、HTML 中の `soter` 一致 8 件は**すべてクエリ文字列の反射**（hreflang・フォーム action）であり結果ではない。🔒 **`robots.txt` が `/wp-json/` と `/?rest_route=` を `Disallow` しているため API 経路は使っていない**<br>🔴 **JS シェルは陰性の証明にならない（Bergström 則）。本書は CCOF について何も主張しない** |
| 🏛 🔒 🔴 **B Corp（`bcorporation.net`）** | 🔴 🔒 **照会していない。**`robots.txt` が **`User-agent: ClaudeBot` / `Disallow: /`** を明示している（`Content-Signal: search=yes,ai-train=no,use=reference` 付き。GPTBot・CCBot・Google-Extended 等も同様に拒否）<br>🔒 **`D-2026-08-06-12` により binding。取得を試みていない**（試験的に叩いた 1 件は robots を読む前で、サイト側が `403` を返した）<br>→ 🔴 **したがってシートの `Certified B Corporation` ロゴは**検証していない**。Batch 15 Ultramarine の ClaudeBot 名指し拒否が、**登録簿側**で再発した |
| 🏛 ⚠️ **TTB Public COLA Registry** | ⚠️ 🔴 **取得できなかった。**`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do` は HTTP 200 だが中身は **CAPTCHA チャレンジ**（`support ID` 付き）。🔒 **回避は一切行っていない**（`CDX-46` の 4 度目の確認）<br>🔴 **したがって承認ラベル画像・fanciful name・permit 番号・法人名は**すべて未取得**。「COLA が無い」とは言わない** |
| 🏛 ⚠️ **Oregon Secretary of State 事業者登記** | ⚠️ 🔴 **到達不能。**`egov.sos.state.or.us/br/pkg_web_name_srch_inq.do_name_srch` は HTTP 200 を返すが中身は Akamai の bot チャレンジ（`bobcmn` スクリプト）である。🔒 **回避していない**<br>🔴 **California SOS（Incapsula 403）と同様に、Oregon でも州登記は塞がっている。法人名は未取得。「登記が無い」とは言わない** |
| 🏛 🔴 **Verisign RDAP** | 🏛 **`SOTERVINEYARDS.COM` 2001-08-23 登録 / 2027-08-23 満了 / 2025-08-24 更新。`PLANETOREGON.COM` 2003-04-27 登録**<br>🔴 **1 文字トラップ 4 件（`SOTERWINES` / `SOTERVINEYARD` / `S0TERVINEYARDS` / `SOTERSVINEYARDS`）はすべて `404`** |

### 🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **言ってよい：**
**「ビオディナミの認証を持つ農場です。デメターの公式名簿に登録があります —— ただし登録名は『ソーター』ではなく
『ミネラル・スプリングス・ランチ』、農場の名前のほうです。
サーモン・セーフの公認リストにも『Soter Vineyards』として載っています。
面白いのは、サーモン・セーフ側が『デメターの認証を取った西海岸の畑は自動的にサーモン・セーフにもなる』と
基準を統合したと書いていることで、2 つの認証がつながっています。」**
**「250 エーカーの農場のうち、ブドウは 50 エーカーだけです。残りは牧草・穀物・果樹・家畜 ——
ハイランド牛、鶏、豚、アヒル、羊、ヤギ、ロバ。収穫期には鷹匠が鳥害を防ぎます。すべて蔵が自分で公表しています。」**

🔴 **言わない：**
**「LIVE 認証のワイナリーです」——蔵はそう書いているが、LIVE 自身の会員名簿 284 件に掲載が無い（実測）。
聞かれたら「蔵はそう公表していますが、こちらでは確認できていません」と答える。**
**「B コープです」——ロゴはあるが、B Corp の登録簿は本調査の取得対象外である（先方の `robots.txt` が拒否）。**
**「USDA オーガニック認証です」——シートは `Organic, CCOF` と書くが、USDA の登録簿は API キーが要り未取得である。**
**「全部の畑がビオディナミ認証です」——蔵の言い方は「all additional Soter Vineyards are **farmed with biodynamic practices**」であって
認証ではない。デメター名簿にあるのは Mineral Springs Ranch の 1 件だけである。**

❓ **公式に無い**: 認証番号と取得年（`2016` は蔵の散文のみ、証書番号は無し）、Eola-Amity Hills / Ribbon Ridge の認証状況、
`Estates` シリーズの果実のうち買いブドウ（`grape contracts`）の比率、Origin Series の各畑の認証主体。

---

## Winemaking

### 🔴 ✅ OBP 2 本の per-vintage データ（**蔵のテクニカルシートを可視面レンダリングで実読**）

| 項目 | 🔴 **2022 Estates Chardonnay**（行 1） | 🔴 **2023 Mineral Springs Ranch Pinot Noir**（行 2） |
|---|---|---|
| 🔴 **取得元** | ✅ **`https://sotervineyards.com/wp-content/uploads/2026/05/22estch_sheet_scores_print.pdf`**（921,575 B・1 頁・2026-08-07 取得） | ✅ **`https://www.sotervineyards.com/wp-content/uploads/2026/07/23msr_sheet_scores_print.pdf`**（881,998 B・1 頁・2026-08-07 取得） |
| 🔴 **VARIETY** | ✅ **`100% Chardonnay`** | ✅ **`Pinot Noir`**（⚠️ 🔴 **2023 年シートは百分率を書かない。2022 年シートは `100% Pinot Noir` と書く**） |
| 🔴 **APPELLATION** | ✅ **`100% Willamette Valley`** | ✅ 🔴 **`Willamette Valley`**（⚠️ **2022 年は `100% Willamette Valley`**） |
| 🔴 **VINEYARD** | ✅ 🔴 **`5% Mineral Springs, 95% Eola-Amity Hills Estate`** | ✅ **`Mineral Springs Vineyard`**（2022 年は `100% Mineral Springs Vineyard`） |
| 🔴 **ALCOHOL** | ✅ **`13.2%`** | ✅ **`13.6%`** |
| 🔴 **PRODUCTION** | ✅ **`1,089 cases`** | ✅ **`2,543 Cases`** |
| 🔴 **CERTIFICATIONS** | ✅ **`Certified Biodynamic, Demeter, Organic, CCOF`** | ✅ **`Biodynamic, Demeter Organic, CCOF`** |
| 🔴 **発酵・熟成** | ✅ **`100% Barrel fermented` ／ `36% New French oak` ／ `100% Malolactic fermentation` ／ `Aged 12 months in barrel, 6 months in stainless steel` ／ `Aged 12 months in bottle`** | ✅ **`40 Days extended maceration` ／ `30% Whole cluster fermentation` ／ `45% New French oak` ／ `Aged 12 months in barrel` ／ `Aged 8 months in bottle`** |
| 🔴 **作柄（蔵の逐語）** | ✅ **「暖かい 3 月と早い萌芽。しかし**4 月中旬の稀な霜**が生育を数週間遅らせた。強い副芽と暖かい 6 月が開花に間に合った。晴天で乾いた秋が成熟を伸ばし、**10 月の稀な "second summer"** が例外的な収穫の鍵になった」** | ✅ **「湿った冬と春が萌芽を 4 月下旬まで遅らせ、歴史的に冷涼で湿った年に並んだ。しかし 5 月は暖かく晴天。開花は 6 月中旬で降雨は微量、一部で収量がわずかに減った。成熟は着実に進んだが**ヴェレゾンは想定より長引いた**。暖かく早い収穫が続き、明るい秋空の下で例外的な品質の果実が入った」** |
| ⚠️ **pH・TA・Brix・収穫日・瓶詰日** | ⚠️ 🔴 **公表なし**（シートに欄そのものが無い） | ⚠️ 🔴 **公表なし** |
| ⚠️ **醸造責任者名** | ⚠️ **シートには記載なし**（`/team/` から `Chris Fladwood` と分かる） | ⚠️ **同左** |
| ⚠️ **蔵元価格** | ⚠️ 🔴 **取得できていない。**蔵の EC（`/shop/` `/collection/`）は JS レンダリングで、静的 HTML に価格が現れない | ⚠️ **同左** |
| 🔍 **OBP 価格** | 🔍 **$170** | 🔍 **$235** |

### 🔴 この蔵の公表粒度は Joseph Phelps と**正反対**である

| 項目 | Joseph Phelps（Batch 17） | 🔴 **Soter（本件）** |
|---|---|---|
| **アルコール度数** | ⚠️ **0 件** | ✅ 🔴 **両方公表（13.2% / 13.6%）** |
| **生産量** | ⚠️ **0 件** | ✅ 🔴 **両方公表（1,089 / 2,543 cases）** |
| **認証** | ⚠️ **サイト本文にほぼ無し** | ✅ 🔴 **シートに専用欄がある** |
| **畑別比率** | ✅ **6〜8 畑を % で公表** | ⚠️ 🔴 **`Estates` のみ 2 区分（95/5）。MSR は単一畑なので該当なし** |
| **収穫日・樽業者** | ✅ **公表（開始日・終了日・樽屋 6 社）** | ⚠️ 🔴 **いずれも 0 件** |
| **pH / TA / Brix** | ⚠️ **0 件** | ⚠️ 🔴 **0 件（一致）** |

🔴 **すなわち「アルコールと生産量は出すが、収穫日と樽業者は出さない」。Phelps はその逆である。
**どの蔵も同じ欄を埋めるという前提は成り立たない。**

### 🔴 醸造の一般方針（✅ `/winemaking/`）

✅ **「**Our winemaking practices are time-honored, small-lot methods, using **new French oak with restraint**, so the pure, regional
characteristics of our wines shine brightly.**」**
🔴 **実測と整合する ——2023 MSR は新樽 45%、2022 Estates Chardonnay は新樽 36%。Origin Series 2023 Yamhill-Carlton は 30%。**
✅ **スパークリング：「**base wines are barrel fermented for maximum flavor development, and the wines are aged **at least three years
on the lees** before being disgorged. Every bottle is **hand-riddled onsite** by our Cellar Master, Aquiles Giron.**」**

### 🏛 🔴 27 CFR との照合（**eCFR `2026-08-01` 版を実取得して確認した**）

| 条文 | 逐語 | 2 本への当てはめ |
|---|---|---|
| 🏛 **§4.23(a)** | 「**The names of one or more grape varieties may be used as the type designation of a grape wine only if the wine is also labeled with an appellation of origin as defined in § 4.25.**」 | 🔴 **2 本ともラベルに品種名（`Chardonnay` / `Pinot Noir`）を刷るため、産地表示が義務。**⚠️ 🔴 **ところがフロントラベルに産地表示が見当たらない（1400 dpi 実読）。**→ **裏ラベルにあると推定されるが、本調査では未取得である。本書は不備を主張しない** |
| 🏛 **§4.23(b)** | 「**the name of a single grape variety may be used as the type designation if **not less than 75 percent** of the wine is derived from grapes of that variety…**」 | ✅ **Chardonnay は `100% Chardonnay`。余裕 25 ポイント**<br>⚠️ 🔴 **2023 MSR のシートは `Pinot Noir` とだけ書き百分率が無い。2022 年は `100% Pinot Noir`。2023 年について本書は 100% と断定しない** |
| 🏛 🔴 **§4.25(e)(3)(ii)** | 「**Not less than **85 percent** of the wine is derived from grapes grown within the boundaries of the viticultural area.**」 | 🔴 **Chardonnay：`100% Willamette Valley` と蔵が明記。Eola-Amity Hills（§9.202）も Mineral Springs（Yamhill-Carlton §9.183）も Willamette Valley（§9.90）の**内側**である。整合する**<br>🔴 **MSR Pinot Noir：果実は Mineral Springs Vineyard 100%、その畑は Yamhill-Carlton AVA 内。同 AVA は Willamette Valley 内にある。整合する**<br>🔴 🔴 **そして両方とも、下位 AVA を名乗ることも 85% を満たしていた。蔵はそれを選ばなかった** |
| 🏛 **§4.25(e)(4)** | 「**An appellation of origin comprised of more than one viticultural area may be used in the case of overlapping viticultural areas if not less than 85 percent … is derived from grapes grown in the overlapping area.**」 | 🔴 **本件には適用されない**（蔵は複数 AVA を並記していない）。**「入れ子の上位を名乗ってはならない」という規定は §4.25 に存在しない** |
| 🏛 **§4.25(e)(3)(iv)** | 「**it has been fully finished within the State … within which the labeled viticultural area is located**」 | ✅ **蔵は Oregon 州カールトンで醸造している。整合する** |
| 🏛 🔴 **§4.26(a)** | 「**The term **Estate bottled** may be used … only if … (2) grew **all** of the grapes used to make the wine on land **owned or controlled** by the winery within the boundaries of the labeled viticultural area…**」 | ⚠️ 🔴 **2022 Estates Chardonnay の首ラベルは `ESTATE GROWN` を刷る（1400 dpi 実読）。`Estate bottled` ではない**<br>🔴 **蔵自身のシートは「grapes grown **entirely** from our Estate holdings」と書き、100% estate であることを主張する。ただし同じ段落が `long-term leases and grape contracts` を根拠に挙げている** |
| 🏛 🔴 **§4.26(c)** | 「**Controlled by refers to property on which the bottling winery has the legal right to perform, and does perform, all of the acts common to viticulture under the terms of a **lease or similar agreement of at least 3 years duration**.**」 | 🔴 🔴 **蔵のシートの語が条文の語と一致する ——「**the perfection of **long-term leases** and grape contracts, we can now rely on secure, "Estate" **controlled** sourcing**」**<br>🔴 **蔵は `owned` ではなく `controlled` と書き、`Estate` を引用符に入れている。**⚠️ **賃貸借が 3 年以上かどうかは書かれていない。`grape contracts`（果実買付契約）は §4.26(c) の `lease or similar agreement` に当たらない可能性がある。本書は判定しない** |
| 🏛 ⚠️ 🔴 **§4.26(d)** | 「**No term other than Estate bottled may be used on a label to indicate combined growing and bottling conditions.**」 | ⚠️ 🔴 **`ESTATE GROWN` がこれに当たるかは TTB の解釈事項であり、本書の判断範囲外である。**🔴 **本書が確定したのは「刷られている語は `Estate bottled` ではない」という事実だけである**<br>🔴 **Joseph Phelps（Batch 17）とまったく同じ構図が、別の蔵・別の州で再現した** |

⚠️ 🔴 **重要な但し書き：本書は 2 本のラベルについて違法性を一切主張しない。**
🔴 **TTB COLA Registry は CAPTCHA により取得できておらず、承認状況は不明である。取得できないことは不承認の証拠ではない。**

---

## Style

🔴 **蔵は 2 本とも公式テイスティングノートを持つ。以下はすべて蔵自身の逐語。第三者の評は 1 件も使っていない。**

### 🔴 2022 Estates Chardonnay（行 1）

✅ **「**A vibrant interplay of texture and precision, the 2022 Estates Chardonnay opens with fragrant notes of **lychee and yellow
apple**, layered with the **creamy tang of kefir**. A core of **lemon zest and pomelo** adds brightness, while **toasted hazelnut**
and the **starchy richness of breadfruit** lend depth. **Linear acidity** drives the palate, finishing with a **chalky minerality**
that lingers with quiet elegance.**」**

🔴 **造りとの対応：新フレンチオーク **36%**、100% 樽発酵、MLF **100%**、樽 12 か月＋ステンレス 6 か月＋瓶熟 12 か月。**
🔴 **`creamy tang of kefir` は MLF 100% の帰結として、`toasted hazelnut` は新樽 36% の帰結として読める。
これは造りからの推論であって、蔵が因果を書いたものではない。卓上ではその区別を守る。**
🔴 **`linear acidity` と MLF 100% が同居していることは、この蔵の 2022 年の作柄記述（4 月の霜 → 10 月の "second summer"）と併せて
説明できる。**

### 🔴 2023 Mineral Springs Ranch Pinot Noir（行 2）

✅ **「**The wine unfolds with a **sappy core of pure red fruit**. Think **fresh cherry, ripe cranberry, and a hint of wild raspberry**.
The wine's **supple tannins** provide a gentle grip, perfectly balanced by **bright, lively acidity** that carries the vibrant fruit
through the finish. This harmonious interplay speaks to the vintage's warmth, lending **richness without sacrificing the wine's
hallmark finesse and energy**.**」**

🔴 **造りとの対応：全房 30%、40 日間の長期マセラシオン、新フレンチオーク 45%、樽 12 か月＋瓶熟 8 か月、アルコール 13.6%。**

### 🔴 2022 年と 2023 年の MSR を並べると、蔵の書き方が変わっている

| | 🔴 **2022 MSR** | 🔴 **2023 MSR** |
|---|---|---|
| **マセラシオン** | **30 日** | 🔴 **40 日** |
| **全房** | **30%** | **30%** |
| **新樽** | **45%** | **45%** |
| **生産量** | **2,340 cases** | **2,543 cases** |
| **MSR の面積** | ⚠️ 🔴 **`240-acre`** | ⚠️ 🔴 **`250-acre`** |
| **ノートの語彙** | **`white peppercorn` `roasted red pepper flake` `palo santo` `propolis`（🔴 極端に特異）** | **`fresh cherry` `ripe cranberry` `wild raspberry`（🔴 平明）** |

⚠️ 🔴 **同じ蔵の、同じワインの、隣り合う 2 ヴィンテージで、面積の数字とノートの語彙の質が変わっている。
矛盾ではないが非対称である。卓上で年をまたいで語彙を流用しない。**

⚠️ 🔴 **蔵のテクニカルシートには第三者の評点（James Suckling 97 / 98 点、Wine Spectator 93 点）が刷られているが、
本書はこれを事実源として一切使っていない。理由は内容ではなく**著作者**である。**

---

## Important Cuvées

### 🔴 まず論点を決着させる —— `'Estates,'` はメニューの造語か

| 検証 | 結果 |
|---|---|
| 🔴 **フロントラベルに印字されているか** | 🔴 🔴 **されている。**✅ **1400 dpi 実読：銅版画 ／ `SOTER`（セリフ体・大） ／ **`ESTATES`（スモールキャップ）** ／ 金の横罫 ／ `Chardonnay`（スクリプト体）** |
| ✅ **蔵自身が使う名称か** | 🔴 **使う。**シート冒頭が「**Wines in the '**Estates**' series**」と、**引用符つきで**書く。資産頁の見出しも `Estates Chardonnay` / `Estates Pinot Noir` |
| 🔴 **キュヴェ名か、シリーズ名か** | 🔴 **シリーズ名である。**傘下に **4 本**（`Estates Pinot Noir` / `Estates Chardonnay` / `Soter Estates Pinot Noir Rosé` / `Soter Estates Pinot Blanc`）<br>🔴 **`Estates Chardonnay` はテクニカルシートが 2019 / 2020 / 2021 / 2022 の 4 年分ある** |
| 🔴 **複数形は仕事をしているか** | 🔴 **している。**✅ **2022 年の中身は **95% Eola-Amity Hills Estate ＋ 5% Mineral Springs** ——**2 つの estate にまたがる**。単数の `Estate` では表せない**<br>✅ **蔵の説明も同じ ——「**our Estate holdings, which includes but is **no longer limited to** our flagship property, Mineral Springs Ranch**」** |
| 🔴 **`Estate` という語は他にラベル上にあるか** | 🔴 **ある。**✅ **首ラベルに `2022` を挟んで 2 行で `ESTATE GROWN` が回り込んで刷られている**（1400 dpi 実読）<br>🏛 **これは §4.26 圏の栽培・瓶詰表示であり、キュヴェ名でもシリーズ名でもない。混同してはならない** |
| **判定** | 🔴 **① `'Estates'` はラベルに実在するシリーズ名である。`_parts.label = "Estates"` は**正しい**。**<br>🔴 **② Grgich / Turley の `'Estate,'`（カテゴリ語がキュヴェ名の位置に来た）とは**逆の結論**である。**<br>🔴 **③ すなわち `3f-10` の 6 度目の確認 ——「5 例あるパターン」の存在は、6 例目がそのパターンである証拠にならない。Ridge に続く 2 例目の「メニューが正確だった側」である。**<br>🔴 **④ ただし `Estates` は**キュヴェ**ではなく**シリーズ**なので、canonical 昇格時に `name` へ入れるだけでは足りない（同シリーズに 4 本ある）** |

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 2 行。2 行とも 4 状態すべて `unresolved`・`confidence 0.0`**）

**2 行に共通する事実**
🔍 **`source_producer_raw` `Soter`／`normalized_producer` `soter`／`proposed_canonical_producer` `null`／
`proposed_canonical_cuvee` `null`／`match_state` `unresolved`／`producer_state` `unresolved`／`cuvee_state` `unresolved`／
`vintage_state` `unresolved`／`confidence` `0.0`／`_collision_risk` `LOW`／`source_quality_flags` 空。**
🔍 **evidence は 2 行とも 1 行だけ ——「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Soter'`」。**
⚠️ 🔴 **この `384` は誤りである。実測 `producer` distinct は **383** である（`D` 系の既知の欠陥）。384 を引用しない。**
🔍 🔴 **evidence の**内容**は正確である ——canonical に `Soter` は本当に 1 件も無い（全文部分一致でも 0 件）。
すなわち matcher の挙動は 2 行とも**正しい**。誤りは件数の文字列だけである。**

#### 🔴 行 1 —— `obp-beverage-2026-08:da9d0f6852`（**2022 `'Estates,'` Willamette Valley Chardonnay** / $170 / `UNITED STATES | WHITE > WILLAMETTE`）

| | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **専用テクニカルシート `22estch_sheet_scores_print.pdf` が現存する。年も完全一致** |
| 🔴 **ラベル実読** | ✅ 🔴 **`SOTER` ／ **`ESTATES`** ／ 金の横罫 ／ `Chardonnay`（スクリプト体） ／ 首ラベルに `2022` ＋ `ESTATE GROWN`**<br>⚠️ 🔴 **フロントラベルに `WILLAMETTE VALLEY` の印字は**確認できなかった**。裏ラベル未取得** |
| 🔴 **中身** | ✅ 🔴 **100% Chardonnay ／ 100% Willamette Valley ／ **95% Eola-Amity Hills Estate ＋ 5% Mineral Springs** ／ 13.2% ／ 1,089 cases** |
| 🔴 **造り** | ✅ 🔴 **100% 樽発酵 ／ 新フレンチオーク 36% ／ MLF 100% ／ 樽 12 か月＋ステンレス 6 か月 ／ 瓶熟 12 か月** |
| 🏛 **85% 基準** | ✅ 🔴 **満たす。**構成 2 畑はいずれも Willamette Valley AVA（§9.90）内（Eola-Amity Hills §9.202 / Yamhill-Carlton §9.183）<br>🔴 **かつ 95% が Eola-Amity Hills なので、下位 AVA を名乗ることも適法だった。蔵は選ばなかった** |
| 🔴 **`ESTATE GROWN` の扱い** | ⚠️ 🔴 **§4.26(a) の `Estate bottled` ではない。**🔴 **蔵自身が `long-term leases and grape contracts` に基づく `"Estate" controlled sourcing` と書いている** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）。生産者次元そのものが不在** |
| 🔍 🔴 **`_parts` の当否** | 🔴 **`label = "Estates"` は**正しい**（ラベルに実在）。ただし**キュヴェではなくシリーズ**である**<br>🔴 **`appellation = "willamette valley"` は**正しい**（シートの `APPELLATION` 欄と一致）**<br>🔴 **`varietal = "chardonnay"` は**正しい**（ラベルの逐語かつ §4.23 の型式表示）**<br>🔴 **3 欄とも正しい。本行に `_parts` の欠陥は無い** |
| 🔴 **物理ラベル案件か** | ⚠️ 🔴 **裏ラベルのみ必要。**表側は蔵の 2022 年専用シートとボトルショットで一意に確定する。産地表示・アルコール表示・亜硫酸表示の所在だけが未確認である |

#### 🔴 行 2 —— `obp-beverage-2026-08:246d1ed70c`（**2023 `'Mineral Springs Ranch,'` Yamhill-Carlton Pinot Noir** / $235 / `UNITED STATES | RED > WILLAMETTE`）

| | 結果 |
|---|---|
| ✅ **該当ワインは実在するか** | 🔴 **する。**✅ **専用テクニカルシート `23msr_sheet_scores_print.pdf`（2026/07 アップロード）。年も完全一致** |
| 🔴 **ラベル実読** | ✅ 🔴 **`SOTER` ／ **`MINERAL SPRINGS RANCH`**（スモールキャップ） ／ 金の横罫 ／ `Pinot Noir`（スクリプト体） ／ 首ラベルに `2023`**<br>⚠️ 🔴 **フロントラベルに `YAMHILL-CARLTON` も `WILLAMETTE VALLEY` も**無い**。裏ラベル未取得**<br>⚠️ 🔴 **首ラベルに `ESTATE GROWN` は**確認できなかった**（Chardonnay 側にはある）** |
| 🔴 **中身** | ✅ 🔴 **Pinot Noir ／ **Willamette Valley** ／ Mineral Springs Vineyard ／ 13.6% ／ 2,543 cases** |
| 🔴 **造り** | ✅ 🔴 **40 日間の長期マセラシオン ／ 全房 30% ／ 新フレンチオーク 45% ／ 樽 12 か月 ／ 瓶熟 8 か月** |
| 🔴 🔴 **`Yamhill-Carlton` はどこから来たか** | 🔴 🔴 **蔵のシートの `APPELLATION` 欄は `Willamette Valley` である（2022・2023 の 2 年とも）。**<br>✅ 🔴 **一方、畑の所在は Yamhill-Carlton AVA である ——「**Mineral Springs Ranch is a 250-acre Biodynamic farm and vineyard **in the Yamhill-Carlton AVA**…**」（`/soter-vineyards-assets/`）**<br>🔴 **そして蔵には `Yamhill-Carlton` を実際に名乗る別のワインがある ——`Origin Series 2023 Yamhill-Carlton Pinot Noir`（`100% Yamhill-Carlton AVA` / `100% Gran Moraine Vineyard`）**<br>→ 🔴 **メニューの `Yamhill-Carlton` は「畑の所在地」であって「ラベルの産地表示」ではない。誤りではないが、**別のワインと同じ語**になっている** |
| 🏛 **85% 基準** | ✅ **満たす。**Mineral Springs Vineyard 100% → Yamhill-Carlton AVA（§9.183）内 → Willamette Valley AVA（§9.90）内<br>🔴 **`Yamhill-Carlton` を名乗ることも適法だった。蔵は選ばなかった** |
| ✅ **公式ノート** | ✅ **有り（上記 §Style）** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |
| 🔍 🔴 **`_parts` の当否** | 🔴 **`label = "Mineral Springs Ranch"` は**正しい**（ラベルに実在）**<br>🔴 🔴 **`appellation = "yamhill carlton"` は**生産者の宣言と食い違う**。蔵のシートは `Willamette Valley` である。**「誤り」と断ずるのは強すぎる（畑の所在としては正しい）が、**ラベル準拠の appellation 欄としては不正確**である**<br>🔴 **`varietal = "pinot noir"` は正しい** |
| 🔴 **物理ラベル案件か** | 🔴 **裏ラベルが必要である。**🔴 **`appellation` を「Willamette Valley」に確定するには、裏ラベルの法定産地表示を実読する必要がある。行 1 より優先度が高い** |

### 🔴 蔵が公表するヴィンテージ資料の網羅性（**資産頁 4 頁から PDF 73 件の URL を機械抽出して確定**）

| ワイン | 蔵が技術資料を公表しているヴィンテージ |
|---|---|
| 🔴 **Mineral Springs Ranch Pinot Noir** | **2020 / 2021 / 2022 / 2023**（＋ shelf talker 2017 / 2018 / 2021 / 2022） |
| 🔴 **Estates Chardonnay** | **2019 / 2020 / 2021 / 2022** |
| **Estates Pinot Noir** | **2019 / 2021 / 2022 / 2023**（🔴 **2020 欠落**） |
| **Mineral Springs Brut Rosé** | **2017 / 2018 / 2019 / 2021**（🔴 **2020 欠落**） |
| **Mineral Springs Blanc de Blancs** | **2014 / 2015 / 2016 / 2017** |
| **Mineral Springs White Label Chardonnay** | **2021 / 2023** |
| **Origin Series** | **Dundee Hills / Eola-Amity Hills / Ribbon Ridge / Yamhill-Carlton / Lower Long Tom の各 2021–2023 ほか** |

🔴 **OBP 2 行のヴィンテージ（2022 Chardonnay / 2023 MSR Pinot Noir）は、いずれも蔵が資料を出している年である。
本バッチで最もきれいに当たった 2 行である。**
⚠️ **蔵はアーカイヴを現行数年分しか置いていない（Joseph Phelps の 1973 年からの 111 件とは対照的）。過去年は照会案件になる。**

---

## Staff Notes

⚠️ ① 🔴 **「エステーツ」はメニューの造語ではない。ラベルにそう刷ってある。**
🔴 **`SOTER` の下に `ESTATES` とスモールキャップで入っている（実読済）。ただしこれは**キュヴェ名ではなくシリーズ名**で、
同じ「エステーツ」にピノ・ノワール、シャルドネ、ロゼ、ピノ・ブランの 4 本がある。**
**言ってよい：「エステーツというのは、蔵が自社畑の果実だけで造るシリーズの名前です。複数形なのは畑がひとつではないからで、
2022 年のシャルドネは 95% がエオラ・アミティ・ヒルズ、5% がミネラル・スプリングスです。」**

⚠️ ② 🔴🔴 **「ヤムヒル・カールトン」と言うときは、**畑の場所**なのか**ラベルの産地表示**なのかを分ける。**
🔴 **蔵のテクニカルシートは、この 2023 年ミネラル・スプリングス・ランチの `APPELLATION` を **ウィラメット・ヴァレー**と書いている
（2022 年も同じ）。**
🔴 **一方、畑そのものはヤムヒル・カールトン AVA にある —— これも蔵が書いている。**
🔴 **さらにややこしいことに、蔵には**ヤムヒル・カールトンを実際に名乗る別のワイン**がある
（オリジン・シリーズのヤムヒル・カールトン・ピノ・ノワール。畑はグラン・モレーヌで、ミネラル・スプリングス・ランチとは別）。**
🔴 **正確な言い方：「畑はヤムヒル・カールトンにありますが、ラベルの産地表示はウィラメット・ヴァレーです。
蔵はヤムヒル・カールトンと名乗ることもできたのに、上位の産地を選んでいます。」**

⚠️ ③ 🔴 **「エステート・ボトルド」と言わない。**
🔴 **シャルドネの首ラベルに刷ってあるのは `ESTATE GROWN` である（実読済）。**
🏛 **米国法（27 CFR §4.26(a)(2)）の `Estate bottled` は「全量が蔵の所有地または支配地で栽培されたこと」を要求する。**
🔴 **そして蔵自身が「**長期リースとブドウ買付契約**によって『エステート』としての supply を確保できるようになった」と
テクニカルシートに書いている。`Estate` を引用符に入れているのは蔵のほうである。**
🔴 **言ってよい：「エステート・グロウンと書いてあります。蔵の説明では、自社所有地に加えて長期リースと契約栽培を整えた結果、
ソーター名義のワインはすべて『エステート』のソーシングで賄えるようになった、ということです。」**

⚠️ ④ 🔴 **「ビオディナミ」は言ってよい。ただし登録名は蔵の名前ではない。**
🔴 **デメター USA の公式名簿（185 件を全列挙）に **`Mineral Springs Ranch`** として登録がある。`Soter` では引けない。**
🔴 **蔵は 2013 年に転換を始め、2016 年に認証を取得したと自ら書いている。醸造工程のデメター認証は 2020 年（別の年）。**
⚠️ **ただし「全部の畑がビオディナミ認証」とは言わない。蔵の言い方は「biodynamic **practices** で farming している」であって、
名簿にあるのはミネラル・スプリングス・ランチの 1 件だけである。**

⚠️ ⑤ 🔴 **「LIVE 認証」は言わない。**
🔴 **蔵は「LIVE 認証の醸造施設を維持している」と書いており、テクニカルシートのロゴ帯にも LIVE がある。**
🔴 **しかし LIVE 自身の会員名簿を 284 件全列挙しても、`Soter` も `Mineral Springs Ranch` も出てこない（実測）。**
🔴 **聞かれたら：「蔵はそう公表していますが、LIVE 側の名簿では確認できていません」**。断定も否定もしない。**
⚠️ **同様に「B コープです」「USDA オーガニックです」も言わない（前者は先方サイトが調査を拒否、後者は API キーが要り未取得）。**

⚠️ ⑥ 🔴 **サーモン・セーフは言ってよい。しかも面白い話になる。**
🔴 **サーモン・セーフの公認ワインリストに `Soter Vineyards` が載っている（実測）。**
🔴 **そしてサーモン・セーフ自身が「デメターと基準を統合したので、ビオディナミ認証を取った西海岸の畑は
自動的にサーモン・セーフにもなる」と書いている。2 つの認証がつながっている。**
🔴 **蔵は自社サイトで `Salmon Safe` を一度も書いていない（実測 0 件）。名簿の側に載っている。**

⚠️ ⑦ 🔴 **「250 エーカーのビオディナミ農場」——ただしブドウは 50 エーカーだけである。**
🔴 **残りは牧草・穀物 25 エーカー・果樹園・菜園・オークとモミの植林、そして家畜（ハイランド牛、鶏、豚、アヒル、羊、ヤギ、ロバ）。**
🔴 **収穫期には鷹匠が鷹とハヤブサで鳥害を防ぐ。全部が蔵の公表資料に書いてある。**
⚠️ 🔴 **面積の数字だけ注意：蔵の 2022 年シートは `240 エーカー`、2023 年シートと現行サイトは `250 エーカー` である。
どちらかを言うなら「250」（現行）にとどめ、断定を避ける。**

⚠️ ⑧ 🔴 **アルコールと生産本数は答えられる。pH と収穫日は答えられない。**
✅ **シャルドネ 13.2% / 1,089 ケース。ピノ・ノワール 13.6% / 2,543 ケース。**
⚠️ **pH・TA・Brix・収穫日・瓶詰日・樽業者は、蔵はどのシートにも書いていない。**

⚠️ ⑨ 🔴 **創業者の話をするときの線引き。**
✅ **蔵自身が書いているのは：1997 年に Tony と Michelle Soter が創業、最初のワインは 1997 年のブリュット・ロゼ、
Michelle は 2019 年に逝去（1964–2019）、Tony は Etude の創業者で Araujo / Shafer / Spottswoode / Dalla Valle のコンサルタントだった、
現在のオーナー兼ワイングロワーは Tony Soter、醸造責任者は 2009 年入社の Chris Fladwood。**
⚠️ 🔴 **それ以上の経歴（1975 年ナパ着、1982 年 Etude 創業、2001 年 Etude 売却、2006 年オレゴン移住、Heirloom クローン 40% など）は、
蔵のサイトに載ってはいるが**ワイン・スペクテイター誌の記事の転載**である（`Written by Tim Fish for Wine Spectator, JUNE 30, 2022`）。**
🔴 **語るなら「ワイン・スペクテイター誌の記事によれば」と出典を付ける。蔵の言葉として引かない。**

⚠️ ⑩ 🔴 **2 本の造りの違いは、そのまま味の違いの説明になる。ここは自信をもって話せる。**
**シャルドネ：**100% 樽発酵、新フレンチオーク **36%**、**マロラクティック 100%**、樽 12 か月＋ステンレス 6 か月、瓶熟 12 か月。**
🔴 **蔵のノートの `creamy tang of kefir`（ケフィアのクリーミーな酸味）はマロラクティック 100% と、
`toasted hazelnut` は新樽 36% と符合する。**
**ピノ・ノワール：**全房 **30%**、**40 日間**の長期マセラシオン、新フレンチオーク **45%**、樽 12 か月＋瓶熟 8 か月。**
🔴 **蔵の一般方針は「**using new French oak with restraint**」（新フレンチオークは控えめに）。実測値もそれに沿っている。**

⚠️ ⑪ 🔴 **オレゴンの蔵として canonical に無いことは、卓上では言わない。**
🔍 **canonical の USA 79 件はすべてカリフォルニアで、オレゴンは 1 件も無い。これは THÉSEUS 側の事情であって、
客に話す内容ではない。ただし「THÉSEUS で引けません」と聞かれたら「まだ登録前です」と答える。**

⚠️ ⑫ **蔵の性格を一言でいうなら。**
✅ **「**SOTER VINEYARDS IS A WINEGROWING COMPANY.**」——蔵が自分のサイトに大文字で組んでいる 1 行である。
「ワインメーカー」ではなく「ワイングロワー」。この蔵はスパークリング（1997 年ブリュット・ロゼ）から始まり、
250 エーカーの農場のうち 50 エーカーだけをブドウに使っている。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。他者は書かない・書き換えない -->

---

## Canonical Conflict

### 🔴 ① これは Abreu 型である —— gap であって conflict ではない

🔍 🔴 **canonical（`migration/out/export/db_wine_canonical.json`、928 レコード）を機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Soter`** | 🔍 **0 件** |
| 🔴 **レコード全文（JSON 全体）への部分一致 `soter`** | 🔴 **0 件** |
| 🔴 **同 `Mineral Springs`** | 🔴 **0 件** |
| 🔴 **同 `Yamhill`** | 🔴 **0 件** |
| 🔴 **同 `Willamette`** | 🔴 **0 件** |
| 🔴 **同 `Carlton`** | 🔴 **0 件** |
| 🔴 **同 `Beacon Hill`** | 🔴 **0 件** |
| ⚠️ **同 `Oregon`** | ⚠️ **2 件。**🔴 **いずれも France のレコードの英文解説中の言及**（`leroux-auxey-duresses` の `Domaine Drouhin Oregon` 修業歴、`stater-west-chapaudaises` の「Brendan Stater-West is from Oregon」）**であって、Oregon 産のワインではない** |
| 🔍 **`producer` の distinct（空白除去・非空）** | 🔍 **383**（⚠️ intake の evidence が言う「384 生産者」ではない。**384 を引用しない**） |

🔴 **`REGISTER.md` の既存クラス（`C-*` 値の衝突 ／ `P-*` 生産者同定 ／ `S-*` ／ `V-*`）のいずれも、
「生産者が canonical に存在しない」を表さない。**
🔒 🔴 **ブリーフの指示どおり、無理に当てはめていない。本書は事実の記録にとどめる。**

### 🔴🔴 ② 本ドシエ最大の構造的所見 —— canonical に Oregon という値が無い（Batch 9 の再実測）

🔍 🔴 **canonical 928 レコードの国別内訳（機械集計）：`France` **845** ／ `USA` **79** ／ `Japan` **4**。**
🔍 🔴 **そして USA 79 件の `region` は **100% が `California`** である（`Counter({'California': 79})`）。**
🔍 **`subregion` の上位は `Napa Valley — Oakville`（10）／`— Rutherford`（4）／`— St. Helena`（4）／
`Sonoma County — Russian River Valley`（4）／`Napa Valley — Stags Leap District`（3）…。**

🔴 **すなわち Batch 9 が Bergström で観測した「canonical に Oregon の生産者はゼロ」は、
2026-08-07 現在の export でも**そのまま成立している**。**

🔴 **したがって Soter を昇格させることは「生産者を 1 件足す」ことではない：**
**① `region` に `Oregon` という値を新設する（現在 USA = California という暗黙の等式を壊す）
② `subregion` に `Willamette Valley` および入れ子の `Willamette Valley — Yamhill-Carlton` / `— Eola-Amity Hills` /
`— Ribbon Ridge` / `— Dundee Hills` を導入する
③ 既存の `Napa Valley — 下位AVA` 形式をオレゴンにも適用するか決める。**
→ 🔴 **`CDX-17`（Oregon 欠落）および Batch 14（`Zinfandel` 品種カテゴリ欠落）と**同型**の、
「値の誤り」ではなく「語彙の不在」である。**
→ 🔒 **スキーマ判断であり本書では決めない。** → Open Questions 5

### 🔴 ③ 行 2 の `appellation` —— メニューと生産者資料が食い違う

🔍 **行 2 の `_parts`：**

```
{"label": "Mineral Springs Ranch", "appellation": "yamhill carlton",
 "appellation_display": "Yamhill-Carlton Pinot Noir",
 "printed_rest": "Yamhill-Carlton Pinot Noir",
 "varietal": "pinot noir", "style": null, "rank": null, "parens": [], "flags": []}
```

| `_parts` 欄 | 値 | 🔴 生産者資料上の実際 |
|---|---|---|
| ✅ **`label`** | `Mineral Springs Ranch` | ✅ **ラベルに実在（1400 dpi 実読）。正しい** |
| 🔴 **`appellation`** | 🔴 **`yamhill carlton`** | 🔴 🔴 **蔵のテクニカルシートの `APPELLATION` 欄は `Willamette Valley`（2022・2023 の 2 年とも実読）。**<br>🔴 **`Yamhill-Carlton` は**畑の所在 AVA**であって、このワインのラベル産地表示ではない**<br>🔴 **しかも蔵には `Yamhill-Carlton` を実際に名乗る別ワイン（Origin Series・畑は Gran Moraine）が存在する** |
| ✅ **`varietal`** | `pinot noir` | ✅ **ラベルの逐語。正しい** |

→ 🔴 **`CDX-新規`（番号は orchestrator 採番）：`appellation` 欄が「畑の所在 AVA」で埋まると、
同じ生産者の**別の実在ワイン**（そちらは本当にその AVA を名乗る）と衝突する。
本件はその実例であり、しかも両者が同じ蔵・同じ品種・同じヴィンテージ（2023）で並存する。**
🔴 **入れ子 AVA（Yamhill-Carlton ⊂ Willamette Valley）では、「畑の所在」と「ラベルの表示」が構造的に別次元である。
`appellation` 欄がどちらを保持するのか、スキーマ上定義されていない。**
→ 🔒 **記述にとどめる。実装には入らない。**

### 🔴 ④ `Mineral Springs` —— 1 語が 4 つの型を持つ（取り込みハザード）

🔴 **`Mineral Springs` は本件で ①道路名（住所） ②農場名 ③畑名 ④認証の登録名義、の 4 通りに使われる。
さらに製品名としても `Mineral Springs Ranch Pinot Noir`（畑名つき）と `Mineral Springs Brut Rosé`（`Ranch` 抜き）の 2 系がある。**
→ 🔴 **`CDX-新規`：`Mineral Springs` を含む文字列を単一の型（畑 / 生産者 / 住所）に解決するパイプラインは、
この生産者について**必ず**どれかを誤る。**
🔴 **Joseph Phelps の `Yountville`（AVA 名と畑名の衝突）と同型だが、本件は**衝突する型が 4 つある**点でより深い。**
→ 🔒 **記述にとどめる。**

### 🔴 ⑤ intake の evidence 文字列 —— 内容は正確、件数は誤り

🔍 **2 行の evidence：「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Soter'`」。**
🔍 🔴 **実測：`producer` の distinct（空白除去後・非空）は **383** である。**
⚠️ 🔴 **ブリーフ規則 15 のとおり、`384` は誤りである。ただしこれは既知の欠陥であり、本書は新規に調査しない。**
🔍 🔴 **一方 evidence の**判断**は完全に正しい ——canonical に `Soter` は本当に 1 件も無く、別名も近似も無い。
`producer_state: unresolved` ＋ `confidence 0.0` は**正解**である。**
🔴 **Batch 12 型の過剰提案でも、Batch 14 Promontory 型の過少提案でもない。matcher は正しく「分からない」と言っている。**

### ⚠️ ⑥ canonical のスキーマが、この蔵の一次資料を受け止められない

🔍 **本ドシエが確定した一次データのうち、canonical に**格納先の無いもの**：**
**① `region = Oregon` そのもの ② 入れ子 AVA（`Willamette Valley` ⊃ `Yamhill-Carlton` / `Eola-Amity Hills`）
③ 「畑の所在 AVA」と「ラベルの産地表示」の区別 ④ アルコール度数（13.2% / 13.6%）
⑤ 生産量（1,089 / 2,543 cases） ⑥ 認証（Demeter / CCOF / Salmon-Safe。**しかも登録名義が生産者名と違う**）
⑦ シリーズ（`Estates`）とキュヴェ（`Estates Chardonnay`）の階層差 ⑧ 出所 URL と取得日。**
🔴 **とくに ⑥ は「認証は誰の名前で登録されているか」という問いであり、生産者エンティティの同定に直結する。**
🔴 **⑧ の不在は Batch 15 の `CDX-26` / `CDX-27` が示した「canonical に来歴フィールドが無い」問題そのものである。**
→ 🔒 **スキーマの判断であり本書では決めない。**

### ⚠️ ⑦ 生産者ドメイン ≠ 生産者著作（`CDX-27` の変種）

📄 🔴 **`/founders/` の大半は Wine Spectator の記事（Tim Fish, 2022-06-30）の全文転載である。
蔵のドメイン・蔵のナビゲーション・蔵のテンプレートで配信されているが、著作者は第三者である。**
🔴 **Batch 15 の `CDX-27` は「登録簿の散文が蔵のコピーだった」——独立の証拠にならない、という所見だった。
本件はその**鏡像**である ——「蔵の頁が第三者のコピーだった」。**
→ 🔴 **`CDX-新規`：`✅ 生産者著作` の判定を**ドメイン**で行うと誤る。**本件は蔵が自分で `Written by … for Wine Spectator` と
明記していたため検出できたが、明記が無ければ検出できない。**
→ 🔒 **記述にとどめる。**

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

| 検証項目 | 結果 |
|---|---|
| 🔴 **(a) 法的運営者の同定** | ✅ 🔴 **`/terms-of-service/`（`Effective Date: January 1, 2026`）が明示する ——「**These Terms of Service ("Terms") govern your access to and use of the websites, online stores, wine club memberships, services, and experiences offered by **Soter Vineyards and Planet Oregon** (collectively, "we," "us," or "our")**」**<br>✅ **全頁フッター：`COPYRIGHT SOTER VINEYARDS, 2026. ALL RIGHTS RESERVED.` ／ `10880 NE MINERAL SPRINGS ROAD, CARLTON, OREGON` ／ `503.662.5600` ／ `info@sotervineyards.com`**<br>⚠️ 🔴 **公的登記による法人名の確定はできていない**（TTB COLA = CAPTCHA、Oregon SOS = Akamai bot チャレンジ。🔒 **いずれも回避していない**） |
| 🔴 **(b) 第 2・第 3 の公的名簿との一致** | 🏛 🔴 **合格。2 経路。**<br>🏛 **① Demeter USA 名簿が `Mineral Springs Ranch` を `10880 29 Mineral springs Road, Carlton, OR 97111` で掲載 —— 蔵のフッター住所と一致する**<br>🏛 **② Salmon-Safe 公認ワインリストが `Soter Vineyards` を掲載する**<br>🔴 **①はランチ名、②はブランド名。**別名義の 2 つの登録簿が同一実体を指していることが確認できた。これは本件で最も強い真正性の根拠である |
| **(c) 非関連の免責表示が無い** | ✅ **合格。**「ファンサイト」「非公式」の類は無い。自社 EC（`/cart/` `/checkout/` `/shop/`）とクラブ（`/club/` `/membership/` `/membership-hub/`）が稼働している<br>⚠️ 🔴 **ただし `/our-story/` は Lorem ipsum のまま公開されており、`/membership-hub-backup/` `/scratch/` という作業用らしき頁もサイトマップに載っている。運用は完成していない** |
| **(d) 商業・法務フッターの整合** | ✅ **合格。**`/terms-of-service/` `/privacy-policy/` `/accessibility/` `/shipping-policy/` `/wine-club-policy/` `/contact/` `/trade-resources/` が実在。21 歳未満への非販売、州別の配送法令、返品規定が具体的に書かれている<br>✅ **`/trade-resources/` は州別の卸ディストリビューター一覧を公開している（Alabama〜。実在の商流である）** |
| 🏛 **(e) ドメイン登録** | 🏛 **合格。**Verisign RDAP：`SOTERVINEYARDS.COM` 登録 `2001-08-23T16:32:16Z` / 満了 `2027-08-23` / 最終更新 `2025-08-24`。**25 年の継続登録**<br>🏛 **`PLANETOREGON.COM` 登録 `2003-04-27`（第 2 ブランド）** |
| 🔴 **(f) 1 文字トラップ・兄弟蔵リダイレクトの排除** | 🏛 🔴 **合格。**`SOTERWINES.COM` / `SOTERVINEYARD.COM`（単数形）/ `S0TERVINEYARDS.COM`（`o`→ゼロ）/ `SOTERSVINEYARDS.COM` を RDAP で probe し、**4 件とも `404`（.com に未登録）**<br>🔴 **Batch 12 の `mouton-rothschild.com` 型（別の蔵へリダイレクト）も検査した ——`sotervineyards.com` は `www.sotervineyards.com` に自己リダイレクトするのみで、他所有者のサイトへは飛ばない** |
| **(g) 年齢ゲート／bot 検出** | ⚠️ 🔴 **既定の User-Agent には HTTP `403`（`403 - Forbidden` の固定 HTML）を返す。通常のブラウザ UA では `200`**<br>🔒 🔴 **CAPTCHA・bot チャレンジには一度も遭遇しておらず、いかなる回避も行っていない。**この挙動は方法論として明示的に記録する<br>✅ **85 URL の列挙、18 頁 ＋ PDF 7 件の取得はすべて素直に成功した** |
| 🔴 **(h) `robots.txt`（`D-2026-08-06-12`）** | 🔴 **合格。全文：**<br>`# START YOAST BLOCK` / `User-agent: *` / `Disallow:` / `Sitemap: https://www.sotervineyards.com/sitemap_index.xml` / `# END YOAST BLOCK`<br>🔴 **`Disallow` の値が空＝全パス許可。`Crawl-delay` は無い。ClaudeBot / GPTBot を名指しする行は 0 件。AI エージェント宛の指示文も 0 件**<br>🔴 **Batch 14 Turley（`robots.txt` 内の AI 宛購入指示）は再発していない** |

⚠️ 🔴 **ただし記録すべき所見が 1 件ある —— `CDX-45` の 2 例目である。**
✅ **`/terms-of-service/` 第 2 条の逐語：「**You agree to use our websites for lawful purposes only … Unauthorized use,
**scraping**, or misuse of content is prohibited. All content on our websites—including text, images, logos, and designs—is the
property of Soter Vineyards or Planet Oregon and **may not be used without prior written permission**.**」**
🔴 **`robots.txt` は全パスを許可し `Sitemap:` を自ら公開しているのに、ToS は `scraping` を禁じている。**
🔴 **本書はこれを**指示としてではなくデータとして**記録する（`CDX-24` / Turley 先例の一般化：ページ上の文言を AI への指示として扱わない）。**
🔴 **本調査が実際に行ったのは、`robots.txt` が明示的に全許可し `Sitemap:` で自ら公開しているパスから、
公開技術資料と解説頁を取得したことだけである。価格・在庫・会員情報の収集は一切行っていない
（そもそも EC は JS レンダリングで取得していない）。**
→ 🔴 **`CDX-45` は Akio 未裁定である。本書は停止せず、Open Questions に記録して続行した（ブリーフ規則 8）。** → Open Questions 6

🔴 **本調査で `NOT_THE_PRODUCER_*` として退けたサイトは無い。**
🔴 **`IMPORTER_*` として保存した資料も 0 件である（輸入元・小売・オークション・評論家サイトを 1 件も開いていない）。**
📄 ⚠️ 🔴 **ただし `/founders/` は蔵のドメインでありながら Wine Spectator 記事の転載である。事実源として使っていない。**
⚠️ 🔴 **フッターおよびテクニカルシートに `@soterwines`（SNS ハンドル）があるが、`D-2026-08-06-13` に従い 1 件も開いていない。**

### ✅ 一次資料（**`www.sotervineyards.com` 本体および同ドメイン配信の PDF・画像**）

| 資料 | 取得した情報 |
|---|---|
| **`robots.txt` → `sitemap_index.xml` → 下位 7 本** | **85 URL の全列挙（重複除去後）。page 37 / portfolio 31 / mec-events 13 / tatsu_header 1 / tatsu_footer 1 / portfolio_categories 1 / mec_category 1。🔴 サイト構造の機械的確定** |
| 🔴 ✅ **`22estch_sheet_scores_print.pdf`**<br>`/wp-content/uploads/2026/05/`（921,575 B・1 頁） | 🔴 **OBP 行 1 の本体。**100% Chardonnay ／ 100% Willamette Valley ／ **95% Eola-Amity Hills Estate ＋ 5% Mineral Springs** ／ 13.2% ／ 1,089 cases ／ 認証 4 種 ／ 100% 樽発酵・新樽 36%・MLF 100%・樽 12 か月＋SS 6 か月＋瓶熟 12 か月 ／ 公式ノート ／ 作柄 ／ **フロントラベルのボトルショット**<br>🔴 **`CDX-30` 検証済（下記）** |
| 🔴 ✅ **`23msr_sheet_scores_print.pdf`**<br>`/wp-content/uploads/2026/07/`（881,998 B・1 頁） | 🔴 **OBP 行 2 の本体。**Pinot Noir ／ 🔴 **`APPELLATION: Willamette Valley`** ／ Mineral Springs Vineyard ／ 13.6% ／ 2,543 cases ／ 認証 4 種 ／ 40 日マセラシオン・全房 30%・新樽 45%・樽 12 か月＋瓶熟 8 か月 ／ 公式ノート ／ 🔴 **`MSR is a 250-acre Biodynamic farm`** ／ **フロントラベルのボトルショット**<br>🔴 **`CDX-30` 検証済** |
| 🔴 ✅ **`22msr_sheet_scores_print.pdf`**（888,355 B） | 🔴 **比較対照。**`100% Willamette Valley` / `100% Mineral Springs Vineyard` / 13.6% / 2,340 cases / 30 日マセラシオン / 全房 30% / 新樽 45%<br>🔴 ⚠️ **`MSR is a **240-acre** Biodynamic farm` —— 2023 年シートの 250 と食い違う** |
| 🔴 ✅ **`origin-23ycpn-sheet_print.pdf`**（1,058,055 B） | 🔴 🔴 **本ドシエの決定的な対照。**`Origin Series 2023 **Yamhill-Carlton** Pinot Noir` ／ `APPELLATION: 100% Yamhill-Carlton AVA` ／ `VINEYARD: 100% Gran Moraine Vineyard` ／ 13.6% ／ 383 cases ／ `CERTIFICATIONS: LIVE / Salmon Safe`（🔴 **Demeter/CCOF ではない**） ／ 全房 20% ／ 新樽 30% ／ 樽 10 か月<br>✅ **「**just down the road from our home site of Mineral Springs Ranch**」——別の畑であることの蔵側明記** |
| ✅ **`23msch_sheet_print.pdf` / `23estpn_sheet_score_print.pdf` / `21estch-sheet-print.pdf`** | **系列の連続性確認に使用（未精読）** |
| 🔴 ✅ **上記 PDF のボトルショット（1400 dpi 拡大実読）** | 🔴 **行 1：銅版画 / `SOTER` / **`ESTATES`** / 金の横罫 / `Chardonnay`（スクリプト体） / 首ラベルに `2022` ＋ **`ESTATE GROWN`**（2 行・回り込み）**<br>🔴 **行 2：銅版画 / `SOTER` / **`MINERAL SPRINGS RANCH`** / 金の横罫 / `Pinot Noir`（スクリプト体） / 首ラベルに `2023`**<br>⚠️ 🔴 **両方ともフロントラベルに産地表示（AVA）が無い。裏ラベル未取得** |
| 🔴 ✅ **`/biodynamics/`** | 🔴 **農法の中身。**「go beyond organic」／合成殺菌剤・除草剤・化学肥料不使用／被覆作物（マメ科・イネ科の使い分け）／鷹匠による鳥害防除／益虫（テントウムシ・寄生蜂）／家畜（ハイランド牛・鶏・豚・アヒル・羊・ヤギ・ロバ）／🔴 **「Mineral Springs Ranch and all additional Soter Vineyards are farmed with biodynamic **practices**」（認証ではない）** |
| 🔴 ✅ **`/winemaking/`** | 🔴 **「**SOTER VINEYARDS IS A WINEGROWING COMPANY.**」／estate は `Yamhill-Carlton, Eola-Amity Hills, and Ribbon Ridge` の 3 AVA ／「new French oak with restraint」／醸造責任者 `Chris Fladwood` ／スパークリングは 3 年以上シュール・リー・手動ルミアージュ（`Aquiles Giron`）／🔴 **`LIVE-certified production facility`** ／🔴 **`In 2020, Winemaker Chris Fladwood has achieved a Demeter-certified production process`** |
| 🔴 ✅ **`/founders/`（蔵執筆ブロックのみ）** | 🔴 **1997 年創業 ／ Tony と Michelle の役割 ／ 🔴 **2013 年に 250 エーカーを biodynamic farm へ転換、2016 年に認証取得** ／ 2019 年 Michelle 逝去**<br>📄 🔒 🔴 **同頁の残りは `Written by Tim Fish for Wine Spectator, JUNE 30, 2022` の全文転載。事実源として使用していない** |
| ✅ **`/legacy/`** | ✅ **`Michelle Soter / VISIONARY FOUNDER / 1964 – 2019`。**Mineral Springs Brut Rosé が彼女の発案であること。地域フードバンク（Yamhill Community Action Partnership）への 3 万ドル超の寄付 |
| 🔴 ✅ **`/team/`** | 🔴 **`Chris Fladwood`（Winemaker・2009 年 Cellar Master として入社）／`Jess Arnold`（Associate Winemaker）／`Aquilles Giron`（Cellar Master・`Veteran of 15 Soter harvests`）／`Antonio Verduzco`（Ranch Manager）／`Emily Rozga`（viticulturist）／`Fidelfa Giron`／`Hunter Anderson`** |
| 🔴 ✅ **`/soter-vineyards-assets/`** | 🔴 **estate ラインの全製品と技術資料ヴィンテージの機械列挙。**🔴 **`Mineral Springs Ranch is a 250-acre Biodynamic farm and vineyard in the Yamhill-Carlton AVA in the heart of the Willamette Valley` ／ `Mineral Springs Vineyard consists of 50 acres` ／ `ancient marine soils` ／ `flanked to the west by the coast range`** |
| ✅ **`/origin-series-assets/`** | ✅ **Origin Series の全 AVA と「**all of the vineyards we work with are certified sustainable and often certified organic vineyards**」／`Owner/Winegrower Tony Soter` の現在形表記** |
| ✅ **`/planet-oregon-assets/`** | ✅ **第 3 ブランド。`1% for the Planet®` 会員、Oregon Environmental Council への寄付** |
| ✅ **`/terms-of-service/` `/privacy-policy/` `/contact/`** | **法的運営者 `Soter Vineyards and Planet Oregon` の確定、住所・電話・メール**<br>⚠️ 🔴 **`scraping` を禁じる文言（上記 `CDX-45`）** |
| ⚠️ 🔴 **`/our-story/`** | ⚠️ 🔴 **Lorem ipsum のプレースホルダのまま公開されている。**「This is an initial quote that captures the spirit and vision of the brand」＋ラテン語ダミー 3 段落 |
| ⚠️ **`/collection/` `/shop/` `/membership/` `/visit-soter-vineyards/`** | **構造確認・真正性確認に使用。**⚠️ **EC 部分は JS レンダリングで、価格・在庫は取得できていない** |

### 🏛 公的登録簿・規制一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **eCFR 27 CFR §4.23 / §4.25 / §4.26**<br>`ecfr.gov/api/versioner/v1/full/2026-08-01/title-27.xml?part=4&section=…` | 🔴 **3 条とも全文を実取得。**§4.23(a) 品種表示に産地表示必須／§4.23(b) **75%**／§4.25(e)(3)(ii) **85%**／§4.25(e)(3)(iv) 州内 fully finished／🔴 **§4.25(e)(4) overlap 条項（本件には適用されない）**<br>🔴 🔴 **§4.26(a)(2) `grew all of the grapes … on land owned or controlled`／§4.26(c) `Controlled by` の定義（**lease or similar agreement of at least 3 years duration**）／§4.26(d) `No term other than Estate bottled…`** |
| 🔴 🏛 **eCFR 27 CFR Part 9（title-27 structure API）**<br>`ecfr.gov/api/versioner/v1/structure/2026-08-01/title-27.json` | 🔴 **Part 9 の **288 セクション**を機械列挙して AVA の条番号を自分で同定した**（ブリーフからも記憶からも引いていない）<br>🔴 **`§9.90 Willamette Valley`（全文取得）／`§9.183 Yamhill-Carlton`（🔴 条文が「**a term of viticultural significance**」と明記）／`§9.202 Eola-Amity Hills`（同）／`§9.182 Ribbon Ridge`／`§9.180 Dundee Hills`／`§9.281 Lower Long Tom`** |
| 🔴 🏛 **Demeter USA 公式 Biodynamic Directory**<br>`biodynamicfood.org/beyond-organic/{a..z}` | 🔴 **`robots.txt` は `Disallow:`（全許可）。a–z 26 頁を全取得、会員 **185 件** を機械確定**<br>🔴 🔴 **`Soter` 0 件。`Mineral Springs Ranch` / `10880 29 Mineral springs Road, Carlton, OR 97111` が `M` 欄に登録**<br>🔴 **陽性対照：`Ackley Brands, Montinore Estate` / `Beaver Creek Vineyards` / `Keeler Estate Vineyard` / `King Estate Winery` / `Willamette Valley Vineyards, Inc.` / `Winderlea Vineyard & Winery` / `Spottswoode Estate Vineyards` 等が完全解決** |
| 🔴 🏛 **Salmon-Safe 公認名簿**<br>`salmonsafe.org/salmon-safe-wine/` | 🔴 **`robots.txt` は `Disallow:`（全許可）。A–Z の全リストを取得**<br>🔴 **`S` 欄に `Soter Vineyards`（`Sokol Blosser Winery` と `Spindrift Cellars` の間）**<br>🔴 **陽性対照：数百件が A–Z 完全解決**<br>🏛 🔴 **「**Salmon-Safe and Demeter have harmonized standards so that West Coast vineyards that achieve biodynamic certification also earn Salmon-Safe certification.**」** |
| 🔴 🏛 **LIVE Certified 会員名簿**<br>`livecertified.org/visit`（Drupal view `certified_members`） | 🔴 **`robots.txt` 無し（404）。会員 **284 件**を機械抽出（`12th and Maple Wine Company` … `Élevée Vineyard`）**<br>🔴 🔴 **`Soter` 0 件 / `Mineral Springs Ranch` 0 件 / `10880` 0 件**<br>🔴 **陽性対照：`Adelsheim`（3 畑）`Cristom Vineyards` `Bethel Heights` `Stoller Family Estate` `Zenith Vineyard` 等が解決。Carlton 97111 の事業者 11 件も返す**<br>🏛 **同名簿の AVA ドロップダウンは `Willamette Valley` `Yamhill-Carlton District` `Eola-Amity Hills` `Ribbon Ridge` を持つ（eCFR と整合）** |
| 🏛 **Verisign RDAP**<br>`rdap.verisign.com/com/v1/domain/…` | **`SOTERVINEYARDS.COM` 2001-08-23 / 2027-08-23 / 2025-08-24 更新**<br>**`PLANETOREGON.COM` 2003-04-27 / 2027-04-27**<br>🔴 **`SOTERWINES.COM` `SOTERVINEYARD.COM` `S0TERVINEYARDS.COM` `SOTERSVINEYARDS.COM` はすべて `404`** |

### 取得できなかったもの / 読めなかったもの（**到達できなかったことは不在の証拠ではない**）

- 🏛 ⚠️ 🔴 **TTB Public COLA Registry。**`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do` は HTTP 200 だが中身は
  **CAPTCHA チャレンジ**（`support ID` つき）。🔒 **回避は一切行っていない**（`CDX-46` の再現）。
  → 🔴 **承認ラベル画像・fanciful name・permit 番号・法人名は**すべて未取得**。「COLA が無い」とは言わない。**
- 🏛 ⚠️ 🔴 **Oregon Secretary of State 事業者登記。**`egov.sos.state.or.us/br/pkg_web_name_srch_inq.do_name_srch` は
  HTTP 200 だが中身は Akamai の bot チャレンジ（`bobcmn`）。🔒 **回避していない。**
  → **法人名・設立年・登記住所は未取得。**🔴 **California SOS（Incapsula 403）に続き、Oregon でも州登記が塞がっていることを記録する。**
- 🏛 ⚠️ 🔴 **USDA Organic INTEGRITY Database。**`organic.ams.usda.gov/integrity/` は Blazor Server SPA で
  **未知のパスすべてに HTTP 200 で index を返す**（soft-404）。実データ API
  `organicapi.ams.usda.gov/IntegrityPubDataServices/OidPublicDataService.svc` は `API_KEY_MISSING` の `403`。
  🔒 **API キーの取得はアカウント登録に当たるため行っていない。**
  → 🔴 **シートの `Organic, CCOF` の主張は**未検証**である。**
- 🏛 ⚠️ 🔴 **CCOF 会員名簿。**`ccof.org/resources/member-directory/` は JS レンダリング（`soter` の 8 一致はすべてクエリの反射）。
  🔒 **`robots.txt` が `/wp-json/` `/?rest_route=` を `Disallow` しているため API 経路は使っていない。**
  → 🔴 **JS シェルは陰性の証明にならない（Bergström 則）。本書は CCOF について何も主張しない。**
- 🏛 🔒 🔴 **B Corp（`bcorporation.net`）。**`robots.txt` が **`User-agent: ClaudeBot` / `Disallow: /`** を明示している
  （`Content-Signal: search=yes,ai-train=no,use=reference`。GPTBot / CCBot / Google-Extended / Amazonbot 等も同様）。
  🔒 **`D-2026-08-06-12` により binding。照会していない。**
  → 🔴 **シートの `Certified B Corporation` ロゴは**検証していない**。**
- ⚠️ 🔴 **2 本の裏ラベル。**産地表示（AVA）・アルコール表示・亜硫酸表示・ロット番号・瓶詰者表示のいずれも未確認。
  🔴 **とくに行 2 の `appellation` を確定するには裏ラベルが要る。**
- ⚠️ 🔴 **2 本の蔵元価格。**蔵の EC は JS レンダリングで、静的 HTML に価格が現れない。
- ⚠️ 🔴 **2 本の pH・TA・Brix・収穫日・瓶詰日・樽業者。**蔵は 1 つも公表していない（シートに欄そのものが無い）。
- ⚠️ **Eola-Amity Hills / Ribbon Ridge の畑名・面積・取得年。**蔵は AVA 名しか書かない。
- ⚠️ **`Estates` シリーズにおける買いブドウ（`grape contracts`）の比率と、リースの契約年数（§4.26(c) の 3 年要件に直結）。**
- ⚠️ **`Brut X` → `Brut Reserve` の改称年。**
- ⚠️ **Tony Soter の生年・詳細な経歴。**蔵の頁には無く、📄 Wine Spectator 記事にしかない。

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード）を機械走査。
`producer == 'Soter'` は **0 件**。**レコード全文（JSON 全体）への部分一致 `soter` も 0 件**。
`Mineral Springs` `Yamhill` `Willamette` `Carlton` `Beacon Hill` も全文一致で**すべて 0 件**。**
🔍 🔴 **`Oregon` の全文一致は 2 件だが、いずれも France のレコードの英文解説中の言及であり Oregon 産のワインではない。**
🔍 **国別：France 845 / USA 79 / Japan 4。**🔴 **USA 79 件の `region` は 100% が `California`（Batch 9 の所見が再現）。**
🔍 **`producer` の distinct（空白除去後・非空）は **383**。**⚠️ **intake の evidence が言う「384 生産者」ではない。384 を引用しない。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 2 行。
`source_row_id` = `obp-beverage-2026-08:da9d0f6852`（2022 `'Estates,'` Willamette Valley Chardonnay / $170 / WHITE > WILLAMETTE）／
`:246d1ed70c`（2023 `'Mineral Springs Ranch,'` Yamhill-Carlton Pinot Noir / $235 / RED > WILLAMETTE）。
2 行とも `match_state` `unresolved`・`producer_state` `unresolved`・`cuvee_state` `unresolved`・`vintage_state` `unresolved`・
`confidence 0.0`・`source_quality_flags = []`・`_collision_risk = LOW`・`proposed_canonical_*` すべて `null`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~84%)
confidence: High
```

| 節 | Confidence | 理由 |
|---|---|---|
| ⚠️ **Identity** | ⚠️ **Medium-High** | ✅ **蔵の正式名・所在・電話・創業年（1997）・創業者 2 名・現オーナー・現醸造責任者と入社年・チーム 7 名が一次資料で確定。**🏛 **住所は蔵フッター・シート・Demeter 名簿の 3 経路一致。**🏛 **RDAP で 25 年の継続登録と 1 文字トラップ 4 件の不在を確認**<br>🔴 ⚠️ **減点は 2 点 —— ①**法人名を公的登記から取れていない**（TTB CAPTCHA ＋ Oregon SOS bot チャレンジ）②**創業者の経歴の大半が第三者著作**であり、蔵自身の記述は 5 行しかない |
| 🔴 **Overview** | 🔴 **High** | 🔴 **3 ブランド階層（Soter Vineyards / Origin Series / Planet Oregon）と estate ライン 11 製品を、資産 3 頁と PDF 73 件の機械列挙から確定。**🔴 **`Estates` が「ラベルに実在するシリーズ名」であり傘下に 4 本あることを、ラベル実読と製品列挙の両方で決着させた** |
| ⚠️ **History** | ⚠️ **Medium** | ✅ **蔵自身が書く年は 1997（創業・初リリース）／2009（Fladwood 入社）／2013（転換開始）／2016（畑の認証）／2019（Michelle 逝去）／2020（醸造工程の Demeter 認証）の 6 点。🏛 RDAP の 2 点を加えて 8 点**<br>🔴 ⚠️ **減点が大きい ——①`/our-story/` が Lorem ipsum のまま公開されている ②最も密度の高い `/founders/` が Wine Spectator の転載で使えない ③MSR の取得年・植栽年という最重要の年が蔵の資料に無い** |
| 🔴 **Location** | 🔴 **High** | 🏛 🔴 **AVA の条番号を eCFR の structure API から 288 セクション走査で**自分で同定**した（§9.90 / §9.183 / §9.202 / §9.182 / §9.180）**<br>🔴 **入れ子（Yamhill-Carlton ⊂ Willamette Valley）と §4.25(e)(3)(ii) / (e)(4) の関係を条文から確定し、行 2 の appellation 問題を法的に決着させた**<br>🔴 **`Mineral Springs` が 4 つの型を持つという取り込みハザードを特定した**<br>⚠️ **Eola-Amity Hills / Ribbon Ridge の畑名・面積が取れていない。MSR の面積は蔵の資料内で 240/250 の不一致** |
| 🔴 **Farming** | 🔴 **High** | 🔴 **本ドシエで最も価値のある節。**🏛 **4 つの登録簿を陽性対照つきで照会し、**3 通りの異なる結果**を得た ——①Demeter＝**別名義（ランチ名）で登録あり** ②Salmon-Safe＝**ブランド名で登録あり** ③LIVE＝**284 件を完全列挙しても掲載なし**（蔵は主張している）**<br>🔴 **とくに ① は `CDX-43`（キーは名前ではない）の登録簿版であり、`Soter` で引いた者は必ず誤結論する**<br>🔴 **蔵の主張語も機械計測した（`biodynamic*` 99 / `organic` 10 / `Salmon Safe` 0 / `B Corp` 0）**<br>⚠️ **B Corp は先方 `robots.txt` の ClaudeBot 拒否、CCOF は JS シェル、USDA INTEGRITY は API キー要で、3 つが未検証のまま残る** |
| 🔴 **Winemaking** | 🔴 **High** | 🔴 **OBP 2 行ちょうどに per-vintage シートが存在し、**品種・産地・畑・アルコール・生産本数・認証・発酵/熟成の全欄**を 2 本とも確定した。年も完全一致**<br>🏛 🔴 **§4.23(b) / §4.25(e)(3)(ii) / §4.25(e)(4) / §4.26(a)(2) / §4.26(c) / §4.26(d) を eCFR から実取得して当てはめ、①上位 AVA 表示が選択的であること ②`ESTATE GROWN` と `"Estate" controlled sourcing` の関係、を条文で特定した**<br>⚠️ **pH・TA・Brix・収穫日・樽業者が 0 件。ただしこれは蔵が公表していないことの実測である** |
| 🔴 **Style** | 🔴 **High** | 🔴 **2 本とも蔵の公式テイスティングノートを逐語で取得。**🔴 **MLF 100% と `creamy tang of kefir`、新樽 36% と `toasted hazelnut` という造りとノートの対応を蔵の資料内だけで示せた**<br>🔴 **2022/2023 の MSR を並べ、マセラシオン日数・生産量・面積・ノートの語彙が変わっていることを実測した**<br>⚠️ **第三者の評点（Suckling 97/98、Wine Spectator 93）は著作者を理由に一切使っていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **2 本のフロントラベルを 1400 dpi で実読し、①`ESTATES` の実在 ②`MINERAL SPRINGS RANCH` の実在 ③首ラベルの `ESTATE GROWN` ④**産地表示がフロントラベルに無いこと**、を確定した**<br>🔴 **`'Estates,'` が menu 側の造語ではないことを示し、`3f-10` の 6 度目の確認（Ridge に続く「メニューが正確だった側」の 2 例目）とした**<br>🔴 **行 2 の `appellation` が生産者の宣言と食い違うことを、2 ヴィンテージのシートと別ワイン（Origin Series）の 3 経路で立証した**<br>⚠️ **裏ラベル未取得。TTB のラベル画像は CAPTCHA により未取得** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **不在を 7 文字列 × 2 走査法（producer 完全一致・レコード全文部分一致）で機械証明した。Abreu 型の gap であり register class を当てはめないという判断も明示した**<br>🔴 🔴 **Batch 9 の構造的所見（canonical に Oregon ゼロ）を**再実測して確認**し、昇格が「生産者追加」ではなく「地域語彙の新設」であることを示した。これが本ドシエ最大の構造的価値である**<br>🔴 **さらに `appellation` 欄の型の曖昧さ、`Mineral Springs` の 4 型衝突、生産者ドメイン≠生産者著作、の 3 件を新規に特定した** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **12 項目。🔴「エステーツはメニューの造語」「ヤムヒル・カールトンのワインです」「エステート・ボトルドです」「LIVE 認証です」「B コープです」「USDA オーガニックです」「全部の畑がビオディナミ認証です」「250 エーカーのブドウ畑です」の 8 つの誤りを塞いだ** |
| **総合** | 🔴 **High — staff-usable。** | 🔴 **言えること：この蔵が何者か（1997 年創業・Tony & Michelle Soter・カールトン 10880 NE Mineral Springs Road・250 エーカーのうちブドウ 50 エーカー・Demeter 認証は `Mineral Springs Ranch` 名義・Salmon-Safe 公認・醸造は Chris Fladwood）、`Estates` が何であって何でないか、OBP 2 本の品種・産地・畑・アルコール・生産本数・発酵と熟成のすべて、2 本のラベルに何が印字され何が印字されていないか、米国法が Willamette Valley / Yamhill-Carlton / Estate bottled について何を要求するか。**<br>🔴 **言えないこと：法人名（TTB も Oregon SOS も塞がっている）、LIVE 認証の実在（名簿に無い）、B Corp と USDA 有機の実在（登録簿が閉じている）、裏ラベルの法定表示、pH もアルコール以外の分析値も収穫日も（蔵が公表していない）、MSR の取得年と植栽年（蔵の資料に無い）。**<br>🔴 **本ドシエの性格：Joseph Phelps が「蔵が沈黙し登録簿が補った」型だったのに対し、本件は「蔵が雄弁で、登録簿が**3 方向に**割れた」型である —— Demeter は**別名義で**肯定し、Salmon-Safe は**そのまま**肯定し、LIVE は**沈黙した**。**<br>🔴 **本ドシエ最大の価値は 3 点にある —— ①**canonical に Oregon という値が存在しない**ことを再実測し、Soter の昇格が語彙設計の問題であることを示したこと ②**Demeter 認証がブランド名ではなくランチ名で登録されている**ことを発見し、`Soter` で引いた者が必ず誤ることを示したこと ③**メニューの `Yamhill-Carlton` が畑の所在であってラベルの産地表示ではない**ことを、2 ヴィンテージのシートと蔵の別ワインの 3 経路で立証したこと。** |

---

## Open Questions

1. 🔴 **`Estates` シリーズの果実は、どこまでが所有地でどこからがリース／契約か。**
   ✅ **蔵は「**With recent property acquisitions, and the perfection of **long-term leases and grape contracts**, we can now rely on
   secure, "Estate" controlled sourcing for all the wines that carry the Soter name.**」と書く。**
   🏛 🔴 **§4.26(c) の `Controlled by` は「**3 年以上**の賃貸借等に基づき栽培行為の**全部**を自ら行う土地」である。
   `grape contracts`（果実買付契約）はこれに当たらない可能性がある。**
   **確認すべき点：① リースの契約年数 ② `grape contracts` の果実が `Estates` に入っているか
   ③ 2022 Estates Chardonnay の 95% Eola-Amity Hills は所有か支配か。**
   → **造り手への直接照会案件。**

2. 🔴 🏛 **LIVE 認証は現在も有効か。**
   ✅ **蔵は `/winemaking/` で「**Soter Vineyards maintains a LIVE-certified production facility**」と書き、
   全テクニカルシートのロゴ帯に `LIVE CERTIFIED SUSTAINABLE WINE` を入れ、Origin Series のシートは
   `CERTIFICATIONS: LIVE / Salmon Safe` と明記する。**
   🏛 🔴 **ところが LIVE 自身の会員名簿 284 件（A–Z 完全解決・陽性対照つき）に `Soter` も `Mineral Springs Ranch` も無い。**
   ⚠️ 🔴 **本書は不在を断定しない。**名簿は「訪問」頁の会員マップであり網羅性が保証されていない。
   **確認すべきは「掲載が無いのは失効か、非掲載の選択か、名簿の不備か」の 1 点である。**
   → **蔵と LIVE の双方への照会案件。**

3. ⚠️ 🔴 **Mineral Springs Ranch の面積は 240 か 250 か。**
   🔴 **蔵の 2022 年 MSR シートは `240-acre`、2023 年シートと `/soter-vineyards-assets/` と `/founders/` は `250-acre`。**
   📄 **Wine Spectator 記事（2022-06）も `240 acres`。**
   **1 年で 10 エーカー増えたのか（シートは「recent property acquisitions」に触れる）、単なる表記の更新なのか、蔵にしか答えられない。**
   ⚠️ **本書は両方を記録し、いずれも断定していない。**

4. 🔴 **2023 Mineral Springs Ranch Pinot Noir の裏ラベルの法定産地表示。**
   🔴 **蔵のテクニカルシートは `APPELLATION: Willamette Valley` と書くが、フロントラベルには産地表示が無く、裏ラベルは未取得である。**
   🔴 **OBP は `Yamhill-Carlton` と印字している。**
   **確認すべきは「ボトルに実際に何と刷ってあるか」の 1 点。**
   → 🔴 **物理ボトル案件。本バッチで最も優先度の高い実物確認である。**

5. ⚠️ 🔴 **canonical 昇格時の設計（オレゴン語彙の新設）。**
   🔍 **canonical の USA 79 件はすべて `region = 'California'` で、Oregon という値が存在しない。**
   **決めるべき点：① `region` に `Oregon` を新設するか ② `subregion` を `Willamette Valley` にするか
   `Willamette Valley — Yamhill-Carlton` 形式（Napa の慣行）にするか
   ③ `Estates` は `name` か、シリーズを表す別次元か（同シリーズに 4 本ある）
   ④ 行 2 の `subregion` を「畑の所在」で持つか「ラベルの表示」で持つか。**
   → 🔒 **スキーマ／方針の判断であり本書では決めない。**

6. ⚠️ 🔴 **`robots.txt` と利用規約の乖離（`CDX-45` の 2 例目・Akio の裁定を仰ぐ）。**
   🔴 **蔵の `robots.txt` は `Disallow:`（空）で全パスを許可し、`Sitemap:` を自ら公開している。**
   🔴 **一方 `/terms-of-service/` 第 2 条は「**Unauthorized use, scraping, or misuse of content is prohibited**」と書き、
   さらに「**may not be used without prior written permission**」と続ける。**
   🔴 **`D-2026-08-06-12` は `robots.txt` の `Disallow` を binding としたが、`robots.txt` が許可し ToS が制限する場合の扱いを定めていない。
   本調査は `robots.txt` に従い、価格・在庫・会員情報を一切収集しなかった。**
   → 🔒 **Akio 裁定案件。本書は文言をデータとして記録するにとどめ、指示として一切扱っていない（`CDX-24` の一般化）。**

7. ⚠️ 🔴 **`Certified B Corporation` と `CCOF / USDA Organic` の実在。**
   🔴 **テクニカルシートの認証ロゴ帯は `Certified B Corporation` / `Demeter Certified Biodynamic` / `CCOF Certified Organic` /
   `Salmon Safe` / `LIVE Certified Sustainable Wine` の 5 つを並べる。うち検証できたのは Demeter と Salmon-Safe の 2 つだけである。**
   🔒 🔴 **B Corp は先方の `robots.txt` が ClaudeBot を明示拒否しているため照会していない。**
   🔒 🔴 **USDA INTEGRITY は API キーが必要で、キー取得はアカウント登録に当たるため行っていない。**
   🔴 **CCOF は JS シェルで、`robots.txt` が API 経路を `Disallow` している。**
   → 🔴 **3 件とも「不在」ではなく「未取得」である。日を改めた別経路（人手による閲覧など）に価値がある。**

8. ⚠️ 🔴 **法人名と TTB permit の名義。**
   🔴 **蔵の表記は `Soter Vineyards`、認証名義は `Mineral Springs Ranch`、ドメイン所有は不明、利用規約は
   `Soter Vineyards and Planet Oregon` を同一運営者として束ねる。**
   🔴 **TTB COLA（CAPTCHA）と Oregon SOS（Akamai bot チャレンジ）がいずれも塞がっているため、
   法人名・設立年・permit 名義はすべて未取得である。**
   ⚠️ 🔴 **`CDX-43`（SIRET 粒度で生産者を分ける）に相当する米国側の識別子は TTB permit 番号だが、その経路が閉じている。**
   → **日を改めた再試行に価値がある。**

9. ⚠️ **`/our-story/` が Lorem ipsum のまま公開されている件。**
   ⚠️ 🔴 **サイトマップに載り、ナビゲーションから到達でき、HTTP 200 を返す `/our-story/` の本文は
   ラテン語のダミーテキストである。**
   🔴 **蔵の「物語」は現在どこにも書かれていない（`/founders/` の実質は第三者記事の転載）。**
   → **蔵への通知案件でもある。本書は事実の記録にとどめる。**

10. ⚠️ 🔴 **`Estates` シリーズの他ヴィンテージ・他アイテムの畑構成。**
    🔴 **2022 Chardonnay の `95% Eola-Amity Hills / 5% Mineral Springs` は取得したが、
    2019 / 2020 / 2021 の同ワイン、および `Estates Pinot Noir`（2019 / 2021 / 2022 / 2023）の畑構成は未取得である
    （シートの URL は機械抽出済み、未ダウンロード）。**
    🔴 **蔵は「**The vineyard blends for these bottlings are **not formulaic** and will vary depending on ripeness, yields, quality,
    and the flavor profiles of each site.**」と明記しているので、年ごとに実際に変わる。**
    → **次回の作業対象として明示的に残す。**
