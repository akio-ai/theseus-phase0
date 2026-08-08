# Hudson

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 0 件である。** `migration/out/export/db_wine_canonical.json` の
> **928 レコード**を機械走査し、① `producer` 欄が `Hudson` のもの **0 件** ② レコード全文への部分一致で
> 文字列 `hudson` を持つもの **0 件**（＝**衝突・偽陽性も 0 件**）であることを実測した。
> **canonical に完全に不在**であり、Abreu / Soter / Colgin / Dunn と同型である。OBP は 2 行。
> ⚠️ **同走査で `producer` の相異なる値は **383** であった。intake evidence が印字する「canonical 384 生産者」は
> 誤りである（`CDX-69`）。本書は 384 を引用しない。**
> 🔒 **canonical も `REGISTER.md` も intake も migration も docs/state も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— `hudsonranch.com` 本体（sitemap 全 26 頁を悉皆取得）
> `📄` **生産者著作だが現行到達不能** —— 🔴 **本件の主戦場**。蔵の EC ホスト `store.hudsonranch.com` は
>    **DNS が解決しない**（§Identity）。テックシート・ラベル画像・商品頁はすべて **Internet Archive 経由**で回収した
> `🏛` **公的登録簿／規制一次資料** —— **eCFR API（27 CFR Part 9 の全 288 AVA 条を列挙 ／ §4.23 ／ §4.25）**
> `🏢` 親会社／グループ —— 🔴 **本件では親会社が存在しない**（§Identity）
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS canonical / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 一次資料: **`https://hudsonranch.com/`**（`robots.txt` HTTP 200・173 B・
> `User-agent: *` ＋ **`Disallow:`（値が空＝禁止経路 0 件）**。`Sitemap:` 行あり）
> 走査元: ✅ **`sitemap_index.xml` → `page-sitemap.xml` を列挙し **26 URL** を得て、**26/26 が HTTP 200**。
> 本文抽出後の総量 **67,894 字**。**本書の否定的計数はすべて「この 26 頁の範囲で」と明示する。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— 行 1 の `label = null` は **`absent`** である。しかも
> **同一ブランド・同一ラベル雛形・同一年代の陽性対照**で決まった。**
> 📄 🔴 **蔵のテックシートに載るラベル画像を実読した（Archive 経由・拡大実読）。3 枚が同じ雛形を使う：**
>
> | ラベル | 1 行目 | 2 行目 | **3 行目** | 4 行目 | 下段 |
> |---|---|---|---|---|---|
> | 📄 **2021 Chardonnay**（**行 1 の系列**） | `Hudson`（筆記体） | **`CHARDONNAY`** | 🔴 **（空）** | `2021` | `NAPA VALLEY, CARNEROS` / `ESTATE GROWN` |
> | 📄 **2019 Little Bit Chardonnay**（**対照**） | `Hudson` | **`CHARDONNAY`** | 🔴 **`LITTLE BIT`** | `2019` | 同上 |
> | 📄 **2019 Phoenix**（**行 2 の系列**） | `Hudson` | 🔴 **`PHOENIX`** | （空） | `2019` | 同上 |
>
> 🔴🔴 **→ Hudson のラベルには**キュヴェ名を刷るための行が確かに存在する**。`Little Bit` はそこに刷られている。
> ところが**エステート Chardonnay ではその行が空**で、品種名 `CHARDONNAY` しか刷られていない。
> **「刷る場所があるのに、刷るものが無い」——これが `absent` の定義そのものである。**
> `unprinted`（キュヴェが存在するのにメニューが省いた）ではない。**メニューは正しい。****
> 🔴 **`Phoenix` の存在（行 2）は「Hudson はキュヴェを命名する蔵である」ことを証明し、
> `Little Bit` の存在は「命名したときは必ずラベルの当該行に刷る」ことを証明する。**対照は二重に成立している。****
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— `Proprietary Blend` は **メニューの語であって Hudson の語ではない**。
> しかも Hudson は **品種名を名乗ろうにも名乗れなかった**（Ridge Geyserville 型）。**
> 📄 🔴 **蔵自身の商品頁（Archive・**行 2 とヴィンテージまで一致する 2021**）が逐語で ——
> 「**58% Merlot, 28% Cabernet Sauvignon, 14% Cabernet Franc**」。**Merlot は 58%**。**
> 🏛 🔴 **27 CFR **§4.23(b)** 逐語：「**the name of a single grape variety may be used as the type designation
> if **not less than 75 percent** of the wine is derived from grapes of that variety**」。
> **58% < 75%。→ Hudson は 2021 Phoenix を `Merlot` として表示することが**法的にできなかった**。****
> 📄 🔴 **これは 2021 単発ではない。生産者資料で確認できた 3 ヴィンテージすべてが 75% 未満である：
> **2018 = Merlot 60%** ／ **2019 = Merlot 64%** ／ **2021 = Merlot 58%**。**
> → 🔴🔴 **したがって **Dominus 型ではなく Ridge Geyserville 型**である。
> 「名乗れるのに名乗らない」のではなく「**名乗れない**」。前例の転用ではなく、**この 3 ヴィンテージで実測した**。**
> 🔴 **さらに Hudson 自身の語は `Proprietary Blend` ではない —— 📄 商品頁の `Varietal` 欄は **`Bordeaux Blend`**、
> 散文は「**a barrel selection Bordeaux-style blend**」。蔵の 26 頁全体で `proprietary` は **0 件**。**
> ⚠️ **なお `Proprietary` の語が Hudson の周辺に**一度だけ**現れる —— 📄 2018 Old Master のテックシートが引用する
> **Wine Advocate の評** が「the 2018 Old Master **Proprietary Red**」と書く。ただしこれは**別のワイン**（Old Master）
> についての**批評家の語**であって、Phoenix のラベル語でも蔵の語でもない。**混同してはならない。**
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— `Los Carneros` は AVA として実在するが、**Hudson のラベルはそう刷っていない**。
> そして「Napa に置く」というメニューの分類は **§4.25(e)(4) に照らして正しい**。**
> 🏛 **eCFR API で 27 CFR Part 9 の**全 288 条を列挙**した（推測していない）。**§9.32 = `Los Carneros`**。
> 同条 (a) 逐語：「**The name of the viticultural area described in this section is "Los Carneros".
> **"Carneros" may also be used** as the name of the viticultural area described in this section.
> For purposes of part 4 of this chapter, "Los Carneros" and "Carneros" are terms of viticultural significance.**」**
> 🏛 **同条 (c) 逐語：「**The boundaries of the Carneros viticultural area are located in **Napa and Sonoma Counties**,
> California**」。一方 **§9.23 `Napa Valley`** (c) は「**located within Napa County, California**」。**
> 🔴 **→ Los Carneros は 2 郡にまたがり、**その Napa 郡側は Napa Valley AVA の内側にある**。**
> 🏛 🔴 **§4.25(e)(4) 逐語：「**Overlap viticultural area appellations. An appellation of origin comprised of
> more than one viticultural area may be used in the case of **overlapping viticultural areas** if not less than
> 85 percent of the volume of the wine is derived from grapes grown in the **overlapping area**.**」**
> → 🔴🔴 **Hudson のラベルが刷る `NAPA VALLEY, CARNEROS` は、この**重複 AVA 表示**そのものである。
> **メニューが `NAPA` セクションに置いたのは誤りではない。** 3 者はすべて同じ場所を指す：
> **メニュー `Los Carneros`（§9.32 の第一名称）／ラベル `NAPA VALLEY, CARNEROS`（重複表示）／
> 蔵の商品頁 `Appellation: Carneros`（§9.32 が認める別名）。3 通りとも合法である。****
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— `Hudson` は**ボトラー名であると同時に、他社ラベル上のヴィンヤード名**である。
> `CDX-43` はここで発動する。**
> ✅ 🔴 **蔵自身が逐語でこう書く ——「**Hudson Vineyards' premium grapes are **sold to 27 wineries** in Napa and
> Sonoma counties, some of which produce wines from specific vineyard sites identified as distinct and
> **bear the 'Hudson Vineyards' designation on their labels**.**」**
> 🔴 **→ ワインリストの `Hudson` という文字列は、**①ボトラー Hudson の自社ボトル**と
> **②他社が造り「Hudson Vineyards」と畑名表示したボトル**の**2 通り**に読める。
> OBP 2 行はどちらも `producer: Hudson` かつラベルが `ESTATE GROWN` なので **①** である（確定）。**
> 🔍 🔴 **canonical にこの型が**実在する** —— `carneros` を含む 2 レコードは
> `hyde-de-villaine-chard`（producer `Hyde de Villaine (HdV)`・`subregion: Carneros — Hyde Vineyard`）と
> `ramey-hyde-chard`（producer `Ramey Wine Cellars`・同 subregion）。**Hyde 畑を 2 社が畑名表示している**。
> **Hudson で同じことが起きればまったく同じ形になる。**（→ §Canonical Conflict ②）
> 🏛 🔴 **さらに規制名前空間でも衝突する —— Part 9 の 288 条の列挙により
> **§9.47 `Hudson River Region`** と **§9.264 `Upper Hudson`**（いずれもニューヨーク州）が実在する。
> **`Hudson` は AVA 名としても登録済みの語である。** 生産者キーとして裸で使うのは危険である。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Hudson`。表記ゆれ 0。2 行とも `match_state: unresolved` / `confidence 0.0`** |
| **Canonical Name** | 🔍 🔴 **存在しない。**928 レコード中 0 件**。部分一致 `hudson` も **0 件**（＝偽陽性・衝突も 0 件）。<br>evidence の「canonical 384 生産者に一致・別名・近似いずれも無し」の**結論は正しい**が、**分母 384 は誤り**（実測 **383**・`CDX-69`） |
| 🔴 **ラベル上のブランド名** | 📄 🔴 **実読（Archive 経由のテックシート内ラベル画像 3 枚・拡大実読）：<br>最上段に **`Hudson`（筆記体・大）**、次に**品種名またはキュヴェ名**（レタースペースつき小型大文字）、<br>キュヴェがある場合はその下にもう 1 行（例 `LITTLE BIT`）、次に**年号**、最下段に **`NAPA VALLEY, CARNEROS`** ／ **`ESTATE GROWN`** の 2 行。<br>右側に**星（八芒星）のエンボス**。**<br>🔴 **→ ラベル上のブランドは **`Hudson`** 一語である。`Hudson Ranch` でも `Hudson Vineyards` でもない。**OBP の `Hudson` はラベルと完全一致している**** |
| ⚠️ 🔴 **名称が 3 系統ある（同一事業体内）** | ✅ **① `Hudson Ranch` —— サイトの `<title>` と全頁フッターの著作権表示（`© Copyright 2025 Hudson Ranch`）。**土地・農場**の名<br>✅ **② `Hudson Vineyards` —— 「**founding Hudson Vineyards in 1981**」「**Hudson Vineyards produces grapes of distinction**」。**ブドウ栽培事業**の名。**他社ラベルに畑名として載るのもこの綴り**<br>✅ **③ `Hudson` / `Hudson Napa Valley` —— **ボトルのブランド**。`/randall/` 頁が「**HUDSON Napa Valley**」を掲げ、press 頁も「**Hudson Napa Valley is proud to be featured…**」と書く<br>🔴 **→ 混同ではなく**役割の違い**である。ブリーフの要求どおり **`producer` 文字列はボトラー＝ `Hudson`** を意味する。<br>⚠️ **ただし蔵自身が 3 者を厳密に使い分けているとは言えない**（`Hudson Ranch and Vineyards` という合成形も頻出）** |
| 🔴 **法人名（SIRET 相当の粒度）** | ⚠️ 🔴 **確定できなかった。** 試した経路と結果を全部書く：<br>⚠️ **① 蔵の 26 頁 —— `LLC` `Inc.` `Corporation` の語は **0 件**。`/privacy-policy/` は**テーマ付属の Lorem ipsum のまま**（`Lorem ipsum dolor sit amet…` `vino@elated-themes.com`）で、法人名を一切名乗らない<br>⚠️ **② 📄 旧 EC の `Legal/Terms-Of-Use`（Archive 2019-07-24）—— 定型文のみ。「we」「the operator」としか書かず、法人名なし<br>⚠️ **③ 🏛 California SOS `bizfileonline.sos.ca.gov` API —— **HTTP 403**（Incapsula 型のボット遮断ページ・987 B）。🔒 **遮断の回避は試みていない**。この経路は**放棄**した<br>⚠️ **④ 🏛 California ABC ライセンス検索 —— 公開頁は JS アプリで、試した 2 つの API エンドポイントは **404** と **接続不能**<br>⚠️ **⑤ 🏛 TTB COLA —— **下記のとおり到達できず**<br>🔴 **→ 「法人名は不明」が本書の答えである。⚠️ **ラベルの bonded-winery 表示（`BOTTLED BY …`）も未取得** —— 入手できたのは**表ラベル画像のみ**で、裏ラベルは 1 枚も取れていない。したがって**「ラベルのボトラー表示が別法人を名乗っているか」は判定不能**である（→ §Open Questions 2）** |
| 🔴 **TTB COLA（本ラン実測）** | 🏛 🔴 **到達できなかった。CAPTCHA ではない。**<br>🔴 **`ttbonline.gov` / `www.ttbonline.gov` の `colasonline/publicSearchColasBasic.do` に対し、`--http1.1` / `--http2` の両方、2 ホスト、計 **5 回**試行 →**すべて `curl (56) Recv failure: Connection reset by peer` / HTTP 000**。WebFetch 経由も **`unable to verify the first certificate`** で失敗<br>🏛 **陽性対照：同一セッションから `https://www.ttb.gov/` は **HTTP 200**、`https://www.ecfr.gov/` は **302**、`https://web.archive.org/` は **200**。**ネットワーク側の問題ではなく、`ttbonline.gov` に固有の遮断である**<br>🔒 **CAPTCHA は一度も提示されていない。回避・解決は一切試みていない**<br>🔴 **記録は「*not retrieved*」であって「*not registered*」ではない。**`publicFormDisplay` にも `publicViewAttachment.do` にも一度も到達していないため、**セッション分離の要否を論じる段階に達していない**（＝Batch 18 の取り違え事故は本件では発生しようがない）<br>🔴 **Batch 20 の 6/6 成功を継承しない。`CDX-46` は本ランでは **陰性でも陽性でもなく、経路そのものが落ちている**** |
| 🔴 **同名・関連の別実体（`CDX-43` チェック）** | 🏛 🔴 **規制名前空間での衝突が **2 件**（Part 9 の全 288 条を列挙して確定）：**<br>🏛 **① **§9.47 `Hudson River Region`**（ニューヨーク州）<br>🏛 **② **§9.264 `Upper Hudson`**（ニューヨーク州）<br>🔴 **→ `Hudson` は**カリフォルニアの生産者名であると同時に、ニューヨークの AVA 名の構成語**である。matcher が地名辞書と生産者辞書を同じ空間で引くなら偽陽性が出る<br>🔴 **③ さらに重大な衝突：**他社ラベル上の `Hudson Vineyards` 畑名表示**（27 社・上記）。これは同名の**別法人**ではなく、**同一の畑が別の producer 値の下に現れる**型である<br>⚠️ **カリフォルニア州登記での同名法人の悉皆列挙は **できなかった**（SOS が 403）。したがって「稼働中の同名ワイン法人が他に無い」とは**言えない**** |
| ⚠️ 🔴 **ドメイン（2 つ・状態が違う）** | ✅ **① `hudsonranch.com` —— **A `138.197.213.123`**・HTTP 200・WordPress ＋ Yoast SEO。**本体**<br>⚠️ 🔴 **② `hudsonvineyards.com` —— **A `209.17.116.163`**。**HTTPS は失敗**（提示証明書が `CN = *.hostingplatform.com`、Sectigo 発行、**`notAfter` = 2022-09-12 ＝ 期限切れ**、SAN に `hudsonvineyards.com` を**含まない**）。**HTTP では 200 で `https://hudsonranch.com/` に転送される**<br>🔴 **→ 別法人の乗っ取りではなく、**ホスティング業者の共用証明書が張られたまま放置された自社エイリアス**である。`CDX-43` の「ドメインは生産者キーではない」に該当するが、**本件では同一運営者に帰着した**<br>🔴🔴 **③ `store.hudsonranch.com` —— **DNS が解決しない**（`dig` で A も CNAME も **0 件**、`curl (6) Could not resolve host`）。**にもかかわらず本体サイトは今もここへリンクしている**（下記）** |
| 🔴🔴 **サイトの技術的性格 —— 生産者側の欠陥** | 🔴 **本体サイトの `/trade-kit/` は「**Current Release Wines**」として **`2021 Chardonnay` Tech Sheet PDF** と **`2019 Phoenix` Tech Sheet PDF**、および両者の High-Res Bottle Photo をリンクしている。**この 4 本のリンク先はすべて `https://store.hudsonranch.com/assets/…`** であり、**当該ホストは解決しない**。→ **蔵のトレードキットは現在 4 リンクすべてが機能しない**<br>🔴 **同様に、ナビゲーションの `Purchase` / `Wines` / `Membership` も `store.hudsonranch.com/Wines` 等を指しており、**EC 導線が全面的に切れている**<br>🔴 **`/collection/` `/collection/wines/` `/privacy-policy/` `/trade-kit/` 等の本文は**購入テーマ付属の Lorem ipsum とダミーメール `vino@elated-themes.com` のまま**。26 頁中、実質的な自社原稿を持つのは `/`, `/the-owners/`, `/team/`, `/about-us/`, `/visit/`, `/stories/`, `/press/`, `/randall/`, `/trade-kit/`, `/membership/` の **10 頁程度**<br>🔴 **→ 本ドシエのワイン事実が**ほぼ全て Internet Archive 由来（📄）**になっているのは、この欠陥の直接の帰結である。THÉSEUS 側の欠陥ではない**<br>📄 **旧 EC は WineDirect 製（フッター「**Winery Ecommerce by WineDirect**」・URL 形式 `/product/<slug>`）** |
| ✅ **住所・連絡先** | ✅ **全頁フッターで一貫：**`5398 Carneros Hwy Napa, CA 94559`** ／ **`707 255-1345`** ／ `info@hudsonranch.com`（注文用に `order@hudsonranch.com` も）。📄 旧 EC フッターも `5398 Carneros Highway Napa, CA 94559`（`Hwy` / `Highway` の差のみ）。**表記の割れは無い**（Leclerc Briant と対照的）** |
| 🏢 **親会社** | 🔴 **存在しない。**オーナーは創業者夫妻 **Lee Hudson** と **Cristina Salas-Porras Hudson** 本人であり、蔵の全記述が一貫している。⚠️ ただし持分構成を裏づける登記は取得できていない（上記 SOS 403）** |

---

## Overview

✅ **アメリカ合衆国カリフォルニア州、ナパ・ヴァレー南端の **Carneros District**。
サンパブロ湾の北に広がる **2,000 エーカーの農場（ranch）**のうち、**200 エーカーがブドウ畑**である。**

✅ 🔴 **Hudson の自己規定は、ワイナリーではなく **農場（farm）** である。逐語 ——
「**Producing world-class wine grapes for exceptional wines and Tuscan olives for verdant oil,
raising **heritage breed pigs, lamb and chickens**, and growing a diverse array of seasonal fruits and
vegetables for our grocery store, **Hudson Greens & Goods**, our farm encapsulates the true sense of wonder,
possibility, and enthusiasm with which we start each day.**」**

🔴🔴 **接客上もっとも重要な一点 —— **Hudson は「ワイナリー」である前に「ブドウ生産者」である**。
✅ 逐語：「**Hudson Vineyards' premium grapes are **sold to 27 wineries** in Napa and Sonoma counties,
some of which produce wines from specific vineyard sites identified as distinct and
**bear the 'Hudson Vineyards' designation on their labels**.**」**
✅ **自社ボトリングの開始は **2004 年**（📄 SF Chronicle の Esther Mobley 評を蔵が `/visit/` に引用：
「**After decades of selling his fruit to other wineries, Hudson began making wines of his own in 2004**」）。
**畑の創業 1981 年から 23 年遅れている。****

### 📄 🔴 製品の全体像（**Archive で悉皆列挙した**）

🔴 **蔵の現行サイトには製品一覧が存在しない（`/collection/` はダミー）。したがって
📄 **旧 EC の `/product/<slug>` を Internet Archive CDX で全件列挙**した。ワイン系の slug は
**2011〜2023 年の各ヴィンテージにわたり約 130 件**。銘柄名を正規化すると次のとおり：**

| 系統 | 銘柄 | 性格 |
|---|---|---|
| **白（品種名のみ）** | 🔴 **`Chardonnay`** | **キュヴェ名を持たない**エステート・シャルドネ（**行 1 の系列**） |
| **白（区画名つき）** | `Little Bit Chardonnay` / `Ladybug Chardonnay` / `Seashell Chardonnay` / `La Doña Chardonnay` | **単一区画**。ラベルに区画名を刷る |
| **白（キュヴェ名）** | `White Study` | 「**inspired by the wines of Northeast Italy**」 |
| **白（希少品種）** | `Aleatico` | 赤品種から造る白 |
| **赤（キュヴェ名）** | 🔴 **`Phoenix`** | **ボルドー系ブレンド**（**行 2**） |
| **赤（キュヴェ名）** | `Old Master` | **Cabernet Franc 主体**のブレンド |
| **赤（キュヴェ名）** | `Pick Up Sticks` | Grenache |
| **赤（畑名）** | `Laughing Lands Merlot` | 単一畑 Merlot |
| **赤（品種名のみ）** | `Grenache` / `Syrah` / `Cabernet Sauvignon` | 品種名のみ |
| **ロゼ** | `Grenache Rosé` | — |
| **食品** | `Olio Nuovo` / `Titi's Extra Virgin Olive Oil` / `Hudson Honey` / `Pipina's Vinegar` | 農場の産物 |

🔴🔴 **この一覧が §Important Cuvées の判定の土台である —— **Hudson は「品種名のみ」と「固有名」を
意識的に使い分ける蔵**であり、`Chardonnay` が前者、`Phoenix` が後者に属する。**

---

## History

| 年 | 出来事 | 経路 |
|---|---|---|
| **1981** | **Lee Hudson** が Carneros の土地を取得し **Hudson Vineyards** を創業。植栽開始 | ✅ `/the-owners/`「**founding Hudson Vineyards in 1981**」／`/about-us/`「**Since we first began planting Hudson Ranch and Hudson Vineyards in 1981**」 |
| **1981 以前** | Lee Hudson：University of Arizona で園芸学 B.S. → **ブルゴーニュ Morey-St-Denis の Domaine Dujac で Jacques Seysses に師事** → UC Davis 大学院（栽培・醸造） | ✅ `/the-owners/` |
| ⚠️ **1980 年代〜** | **果実を他社に販売する時代**（自社ボトリングなし） | ✅ 蔵散文（⚠️ 開始年・取引先の具体は蔵が書かない） |
| **1989** | `Old Master` 区画に Cabernet Franc / Merlot を植栽…**とは書かれていない** | ⚠️ **未確認**。区画の植栽年は取得資料に無い |
| **2004** | 🔴 **自社ボトリング開始** | ✅ `/visit/` 引用（SF Chronicle） |
| **2006** | `Little Bit` 区画を植栽 | 📄 **2019 Little Bit Chardonnay テックシート**「**The Little Bit vineyard, planted in 2006**」 |
| **2008** | **Kelly Macleod** が栽培部門に参加（現 VP of Operations） | ✅ `/team/` |
| ⚠️ **2016 年頃** | 📄 EC 上の最古のワイン商品頁は **2011 Old Master**（マグナム）。ヴィンテージ別に見て `Phoenix` の初出は **2016** | 📄 Archive CDX（⚠️ **EC 上の初出であって、実際の初ヴィンテージとは限らない**） |
| 🔴 **2017** | 🔴 **山火事が地所を襲う** —— `Phoenix` の**命名の由来** | 📄 **2019 Phoenix テックシート**逐語：「**The wine was named after the 2017 wildfires swept through the estate, miraculously avoiding the original buildings from the 1980s. Like a Phoenix rising from the ashes, the Hudson family came out of the ordeal unharmed.**」 |
| **2018-09-01** | ✅ **ワイナリー（施設）開業** | ✅ `/press/` 引用逐語：「**On Sept. 1, Lee and Cristina Salas-Porras Hudson and their team opened the doors to Napa's newest winery**」 |
| **2021-05** | **Peter Willmert** が CEO 就任 | ✅ `/trade-kit/`「**Press Release, May 2021 — Peter Willmert Named CEO Hudson Napa Valley**」／`/team/` |
| **2023-07-31** | Wine Spectator「California's Greatest Chardonnay Vineyards」に掲載 | ✅ `/press/` |
| ⚠️ **時期不明** | **Andrew Holve** が醸造長に就任し **Clayton Kirchhoff** を継ぐ | ✅ `/team/`（⚠️ **年が書かれていない**。→ §Open Questions 3） |

### 🔴 醸造の系譜（本蔵で最も語る価値のある事実）

✅ 🔴 **`/team/` 逐語：「**Andrew, a seasoned winemaker who most recently served as Head Winemaker for
Newton Vineyards, **succeeded Clayton Kirchhoff**. … He works alongside Lee and Cristina, CEO Peter Willmert,
and closely collaborates with **John Kongsgaard, Hudson's founding winemaker and current consulting winemaker**.**」**
🔴 **→ **John Kongsgaard が Hudson の創業醸造家であり、現在も顧問醸造家である**。
カリフォルニア・シャルドネの最重要人物の一人が、この蔵の白の設計者である。**
✅ **Andrew Holve：UC Davis 修士（栽培・醸造）。前職 Newton Vineyards 醸造長。以前に **Ridge / MacRostie / Patz & Hall**。**

---

## Location

| | |
|---|---|
| **Country** | ✅ 🏛 **United States（California）** |
| **County** | 🏛 **Napa County**（🏛 §9.32(c) により Los Carneros 自体は **Napa と Sonoma の 2 郡**にまたがるが、Hudson の所在は Napa 郡側） |
| 🔴 **AVA（規制上の確定）** | 🏛 🔴 **§9.32 `Los Carneros`**（別名 **`Carneros`** も同条が認める。両者とも "terms of viticultural significance"）<br>🏛 🔴 **§9.23 `Napa Valley`** —— **Napa 郡内に限られる**。したがって Hudson の畑は **2 つの AVA の重複域**にある<br>🔴 **ラベル表記 `NAPA VALLEY, CARNEROS` は §4.25(e)(4) の**重複 AVA 表示**（重複域産 85% 以上が要件）** |
| **住所** | ✅ **`5398 Carneros Hwy, Napa, CA 94559`**（＝カリフォルニア州道 12/121 号線沿い） |
| 🔴 **規模** | ✅ 🔴 **農場全体 **2,000 エーカー**／ブドウ畑 **200 エーカー**。**両方の数字を蔵が複数頁で一貫して書く**（`/randall/`「**two hundred acres of vineyards**」／`/visit/`「**The 2,000-acre Hudson Ranch**」／テックシート定型文「**200 acres of estate vineyards**」）<br>⚠️ **品種別・区画別のエーカー配分は蔵が公表していない（26 頁の範囲で 0 件）** |
| ✅ **立地の論理** | ✅ 逐語：「**Hudson Vineyards lies in Napa Valley's Carneros District … The **cooling breezes off the Bay of San Francisco** allow the grapes a **longer hang time** in which to develop flavor and intensity, **without sacrificing acidity and true balance**.**」<br>✅ **テックシート定型文：「**situated in the heart of the **rolling hills** of Napa Valley's Carneros District**」—— 平地ではなく丘陵である点を蔵は強調する** |

### 📄 区画（**テックシートから機械的に確定**）

| 区画名 | 品種 | 出典 | 備考 |
|---|---|---|---|
| **Little Bit** | Chardonnay | 📄 2019 Little Bit / 2021・2022 Chardonnay | 🔴 **2006 年植栽。地所の南端、サンパブロ湾を望む。Lee Hudson の孫娘 Elizabeth Marley Hudson の愛称に由来**（逐語：「**Named after Lee Hudson's granddaughter, Elizabeth Marley Hudson, affectionately known as "Little Bit"**」） |
| **Ladybug** | Chardonnay | 📄 2020 Ladybug / 2021・2022 Chardonnay | 単一区画ボトリングもある |
| **Seashell**（`North Seashell`） | Chardonnay | 📄 2019 Seashell / 2021・2022 Chardonnay | ⚠️ **2021 シートは `North Seashell`、2022 シートは `Seashell` と書く**（同一区画の表記ゆれか、北区画の指定かは不明） |
| **Good Hand** | Chardonnay | 📄 2021・2022 Chardonnay | 単独ボトリングは Archive の範囲に無い |
| **La Doña** | Chardonnay | 📄 商品 slug `2020-LaDona-Chardonnay-1-5L` | テックシート未取得 |
| 🔴 **Laughing Lands** | Merlot | 📄 **2019 Phoenix**（構成畑）／`Laughing Lands Merlot` 単独ボトリングあり | |
| 🔴 **Church** | ⚠️ 不明 | 📄 **2019 Phoenix**（構成畑） | 単独ボトリングなし |
| 🔴 **Diablo** | ⚠️ 不明 | 📄 **2019 Phoenix**（構成畑） | 単独ボトリングなし |
| 🔴 **Old Master** | **Cabernet Franc ＋ Merlot** | 📄 **2019 Phoenix**（構成畑）／`Old Master` 単独ボトリングあり | ✅ `/stories/` 逐語：「**Well before we planted the **Merlot and Cabernet Franc vines** whose fruit we blend to make our **Old Master** wine, we'd been struggling to make Pinot Noir**」 |

✅ 🔴 **土壌 —— `/stories/` 逐語が品種と土壌の対応まで書く：「**These turned out to be **Merlot, which thrives on
Huichica formation soil**, rich in alluvial, bay and river deposits, and **Cabernet Franc, which loves** the …**」。
さらに「**our Merlot flourishes on clay-rich soil and requires plenty of air flow, especially in our cool Carneros climate**」。**
✅ **`/randall/` は地質を写真作品の題として掲げる：「**NEROLY SANDSTONE WITH SCALLOP SHELL FOSSIL**」
（＝Neroly 層の砂岩に**ホタテの化石**）—— 湾成堆積の地であることを示す。**
⚠️ 🔴 **`/stories/` が明かす失敗史：「**we'd been struggling to make **Pinot Noir****」——
**Carneros の代名詞である Pinot Noir が、この地所では上手くいかなかった**。だから Merlot と Cabernet Franc に切り替えた。
これが `Phoenix` と `Old Master` の存在理由である。**

---

## Farming

### ✅ 蔵が自分で書いていること（`/about-us/` 全文が農法の宣言である）

✅ **「**our endeavor has been to grow **for taste and diversity**; encouraging a **polyculture** using
**ethical, responsible farming practices**.**」**
✅ **「**We insist on farming **holistically**, focusing our efforts on the **ecology of the complete farm**,
rather than responding to issues **fragmentally**.**」**
✅ 🔴 **具体的な実務（数値を伴うもの）：**
- ✅ 🔴 **「**We spread **600 tons of compost annually** throughout Hudson Ranch**」**
- ✅ **「**sow **beneficial green manures** such as **bell beans, oats and peas**; maintaining a
  **permanent cover crop** in the vineyards**」**
- ✅ **「**integrated pest management**」（IPM）／**「**the encouragement of **native grasses**, use of **bird boxes**,
  **setbacks from waterways**, the planting of trees and various restoration practices**」**
- ✅ **「**our water leaves the farm **as clean as when it first arrived**」**
- ✅ **「**daily analysis of weather and **Carneros' famed winds**」**

✅ **収穫は**夜間手摘み** —— `/stories/` 逐語：「**nights we begin picking around midnight under lights to
guarantee our delivery of **cool fruit to the winery by 5:00 in the morning**. A single person in our harvest crew
can handpick **1 ½ tons of grapes** in a sh…**」。テックシートも全件が「**picked by hand at night**」と書く。**

### 🔴🔴 認証について —— **言ってはならないこと**（`CDX-76`）

🔴 **取得した 26 頁の範囲で、**認証を示す語は 1 件も無い** —— `organic` / `Organic` / `biodynamic` /
`Demeter` / `CCOF` / `certified` / `Napa Green` / `Fish Friendly Farming` / `SIP`、いずれも **0 件**。**
🔴 **テックシート 13 件の実読でも、認証ロゴ・認証機関名は **1 件も刷られていない**。**
⚠️ 🔴 **一方、蔵は `sustainable` の語を使う** —— `/team/`「**Her focus is on **sustainable farming**…**」（Kelly Macleod の紹介）、
および 📄 SF Chronicle 引用「**is a leader in **sustainable farming****」（＝**第三者の評**であって蔵の主張ではない）。
🔴🔴 **→ 判定：**Hudson の農法は「多品目・堆肥・被覆作物・IPM を軸とした自主的な取り組み」であり、
**第三者認証は本書の取得範囲では一切確認されていない**。**
🔴 **したがって OBP 2 行について **「オーガニック」「ビオディナミ」「認証を受けた」は言ってはならない**。
`CDX-76`（認証はキュヴェ単位で付与され生産者単位で保存される）を持ち出すまでもなく、**そもそも認証の証拠が無い**。**
⚠️ **⚠️ 到達不能は不在の証拠ではない。CCOF / Napa Green 等の登録簿を本書は**照会していない**（→ §Open Questions 4）。
本書が言えるのは「**蔵自身が 26 頁のどこでも認証を主張していない**」という**蔵側の沈黙**までである。**

---

## Winemaking

### 📄 蔵がテックシートで公表する定型項目

📄 **`Vineyards:` / `Clone:` / `Blend:` / `Alcohol:` / `Production:`（ケース数）/ `Retail:`。
古い版はさらに `Harvest:`（収穫日）/ `pH:` / `TA:` を持つ。**

### 🔴 白（Chardonnay 系）

📄 **一貫する手法：「**picked by hand at night, **whole cluster pressed**, and **barrel fermented utilizing
native yeast** … The wine is **stirred regularly while being aged sur lie**, then settled and bottled**」**

| ヴィンテージ | 新樽比率 | 樽 | 熟成 | Alc | 生産量 | 区画 |
|---|---|---|---|---|---|---|
| 📄 **2021** | **60% new** | **François Frères & Damy**（French-forest oak） | **14 か月** | **14.7%** | **1,638 ケース** | Little Bit / Ladybug / **North** Seashell / Good Hand |
| 📄 **2022** | 🔴 **55% new** | 同上 | 🔴 **18 か月** | **14.8%** | **1,574 ケース** | Little Bit / Ladybug / Seashell / Good Hand |
| 📄 2019 Little Bit（対照） | 80% new | French oak | 23 か月・**unfiltered / unfined** | 14.6% | 207 ケース | Little Bit のみ |

📄 🔴 **クローンは全ヴィンテージ **`Heritage Shot Wente`** で一貫する。**
📄 **定型文：「**Our deep understanding of the intricate combinations of **soil, climate, rootstock, clone, and scion**,
combined with our management of each vineyard block, allows us to produce premium wines with an
**intense varietal expression** found only at Hudson.**」**

### 🔴 赤（Phoenix 系）

📄 **一貫する手法：「**The fruit was **picked separately** by hand at night, hand-sorted, destemmed and
**each lot fermented individually** utilizing **native yeast**. … It was bottled **unfiltered and unfined**.**」**

| ヴィンテージ | 構成 | 新樽 | 樽材 | 熟成 | Alc | 生産量 | 小売 |
|---|---|---|---|---|---|---|---|
| 📄 **2018** | **60% Merlot / 40% Cabernet Franc** | **80% new** | Darnajou・François Frères・Sylvain・Taransaud | **20 か月**（15 か月でブレンド） | 14.6% | **1,110 ケース** | $65 |
| 📄 **2019** | **64% Merlot / 18% Cab Sauv / 18% Cab Franc** | **60% new** | Sylvain・Taransaud・Darnajou・Atelier | **23 か月** | 14.7% | **940 ケース** | $85 |
| 📄 🔴 **2021（＝行 2）** | 🔴 **58% Merlot / 28% Cab Sauv / 14% Cab Franc** | ⚠️ 未公表 | ⚠️ 未公表 | ⚠️ 未公表 | **14.4%** | ⚠️ 未公表 | **$85** |
| 📄 2018 Old Master（対照） | **76% Cab Franc / 24% Merlot** | 80% new | Darnajou・François Frères・Sylvain | **22 か月** | 14.7% | **143 ケース** | $95 |

🔴 **観察 ① —— `Phoenix` と `Old Master` は**同じ 2 品種を逆比で組んだ対**である。
Phoenix は Merlot 主体（58〜64%）、Old Master は Cabernet Franc 主体（76%）。
🔴 **Old Master は 143 ケース、Phoenix は 940〜1,110 ケース** —— Old Master が上位・少量である。**
🔴 **観察 ② —— `Phoenix` は Merlot 比率が **60 → 64 → 58%** と動き、2019 から **Cabernet Sauvignon が加わった**。
2018 は 2 品種、2019 以降は 3 品種である。**
🔴 **観察 ③ —— 新樽比率が **80% → 60%** に下がっている（2018 → 2019）。**

### ⚠️ 蔵が公表していないもの（取得範囲）

⚠️ **MLF の有無 **0 件**／培養酵母の使用 **0 件**（「native yeast」とだけ書く）／
2021 Phoenix の樽・熟成月数・生産量 **0 件**／2023 Chardonnay の一切 **0 件**／
`Phoenix` の初ヴィンテージ **0 件**／各区画のエーカー数 **0 件**。**

---

## Style

🔴 **本蔵のスタイルは 2 語で言える —— **「涼しい Carneros の、しかし完熟」**。**

🔴 **アルコール度数を機械抽出すると **14.4 〜 14.8%** に収まり、白も赤も同じ帯にある。
`/the-owners/` の逐語がその設計思想を明示する ——「**The **cooling breezes off the Bay of San Francisco**
allow the grapes a **longer hang time** in which to develop flavor and intensity,
**without sacrificing acidity and true balance**.**」
→ 🔴 **「涼しいから長く吊るせる。長く吊るすから濃い。涼しいから酸が残る」——
**Carneros で 14.7% という一見矛盾した数字の説明が、蔵自身の言葉で用意されている**。これは接客でそのまま使える。**

### 📄 `Chardonnay`（行 1 の系列）

📄 **2021 テックシート逐語：「**The 2021 Chardonnay showcases a combination of **4 distinct blocks** from the
Hudson Estate planted to Heritage Shot Wente clone. We **hand select barrels from each site** to create a
Chardonnay that fully expresses the **elegant and balanced style** of Hudson Vineyards.**」**
📄 **2021 商品頁の追加記述：「**The wine is **rich with bright acidity** and mouthwatering notes of
**citrus, stone fruit, and brioche**.**」（📄 94 points - Lisa Perotti Brown を併記）**
🔴 **→ 蔵が自分のスタイルに与える語は **`elegant and balanced`** であって、`rich` や `powerful` ではない。
Napa の Chardonnay としては**抑制側に自己定位している**。**

### 📄 `Phoenix`（行 2）

📄 **2021 商品頁逐語（**行 2 と同一ヴィンテージ**）：「**Phoenix is a **barrel selection** Bordeaux-style blend
sourced from **multiple vineyard sites** on the Hudson ranch. … This wine showcases a **pleasing, harmonious body**
revealing **both red and dark fruits** and finishes with **great complex structure**.**」**
📄 **2019 テックシートの追加語：「**enticing aromas of **red currant, black cherry, and savory spice** that leads to a
**plush mouthfeel and structured finish**.**」／「**Phoenix is a classic representation of the Hudson Estate**」**
📄 **2018 テックシート：「**aromas of **cedar, cherries, and star anise** evolving into **graphite and candied violets**.
It is **rich in flavor but athletic**, finishing with **firm but very fine tannins**.**」**
🔴 **→ 3 版に共通するのは **「豊かだが重くない」「構造がある」**。蔵の語 `athletic` / `harmonious` /
`plush but structured` はいずれも**果実の量ではなく骨格**を指している。**

📄 **評点（蔵が自ら掲載しているもののみ）：2019 Phoenix ＝ **95 Vinous (Galloni) / 94 Jeb Dunnuck / 93 James Suckling**。
2018 Old Master ＝ **96 Wine Advocate (Perrotti-Brown) / 96 Vinous / 92 Dunnuck**。
⚠️ **行 2 の 2021 Phoenix の評点は取得資料に無い。**

---

## Important Cuvées

### 🔍 OBP 行 1 —— `obp-beverage-2026-08:891f3f348c`

| 項目 | 値 |
|---|---|
| 🔍 **section** | `UNITED STATES \| WHITE > NAPA` |
| 🔍 **印字** | producer `Hudson` ／ wine **`Los Carneros Chardonnay`** ／ vintage **`2023`** ／ **$230** |
| 🔍 **`_parts`** | label **`null`** ／ appellation `los carneros` ／ varietal `chardonnay` |
| 🔍 **状態** | `match_state: unresolved` ／ `confidence 0.0` |

#### 🔴🔴 判定 ①：`label = null` は **`absent`**（4 分類のうち）

📄 🔴 **証拠は**ラベルそのもの**である。2021 Chardonnay のラベル実読（Archive 経由・拡大）：**
> `Hudson`（筆記体） ／ **`CHARDONNAY`** ／ `2021` ／ `NAPA VALLEY, CARNEROS` ／ `ESTATE GROWN`

📄 🔴 **陽性対照（同一ブランド・同一雛形・近接年）—— 2019 Little Bit Chardonnay：**
> `Hudson` ／ **`CHARDONNAY`** ／ 🔴 **`LITTLE BIT`** ／ `2019` ／ `NAPA VALLEY, CARNEROS` ／ `ESTATE GROWN`

🔴🔴 **→ **キュヴェ名を刷る行は実在し、Hudson はそこを使う蔵である**。
エステート Chardonnay ではその行が**空**である。**キュヴェ名は「印字が省かれた」のではなく「存在しない」。**
→ **`absent`。** Dunn 型である。**
🔴 **補強 ①：📄 テックシートの表題は **`2021 Chardonnay`** / **`2022 Chardonnay`**（画像実読）。
ファイル名は `2021EstateChardonnay-NPIHEL.pdf` だが、**文書の可視面は `Estate` を含まない**。
⚠️ `CDX-30`（生産者ドメインは単一の真実源ではない／可視面を見よ）に従い、**ファイル名ではなく表題と画像を採る**。**
🔴 **補強 ②：📄 商品頁の表題も **`2021 Chardonnay`**、SKU は **`21HVCH750`**（`CH` ＝ Chardonnay。
区画物は別 SKU 体系）。**
⚠️ **補強に対する反証の提示（誠実のため）：蔵は**散文では** `Estate Chardonnay` と書くことがある ——
📄 2018 テックシート本文「**The **2018 Hudson Estate Chardonnay** is a richly layered wine…**」、
📄 商品 slug に `2015-Estate-Chardonnay-1-5L-Gift-Box`。
🔴 **しかし `Estate` は**ラベルに刷られておらず**、しかもラベルの下段が既に `ESTATE GROWN` と述べている。
`Estate` は**修飾語**であって**キュヴェ名ではない**。判定は `absent` のまま動かない。**

#### 🔴 判定 ②：メニューの `Los Carneros Chardonnay` は「産地 ＋ 品種」であり、瑕疵ではない

🏛 **`Los Carneros` は **§9.32** の登録 AVA 名（第一名称）。`Chardonnay` は §4.23 の品種名。
**メニューはキュヴェ名の位置に「産地＋品種」を置いたが、そこに置くべきキュヴェ名が存在しない**以上、
これは**メニューが取り得た最善の表記**である。**
🔴 **→ Batch 14 の「1 つの欠陥に 3 つの顔」型のうち、本件は **`absent` の顔**である。
matcher が `label` を分岐の入力に取る限り（`CDX-73`）、この行は永久に `unresolved` に落ちる。
**しかし canonical にレコードが 0 件である以上、仮に label が埋まっていても解決しない。**
**本行の真の未解決理由は `label = null` ではなく、canonical の不在である。**（→ §Canonical Conflict ①）**

#### ⚠️ 判定 ③：**2023 ヴィンテージの生産者資料は取得できなかった**

📄 🔴 **Archive の EC 資産を**悉皆列挙**した結果、テックシート PDF は **22 件**あり、Chardonnay 系の最新は
**`2022EstateChardonnay.pdf`**。商品頁 slug も **`2022-Chardonnay` が最後**で、**`2023-Chardonnay` は存在しない**。**
🔴 **→ **行 1 の 2023 は、生産者資料が 1 件も無い**。本書が示した組成・醸造は **2021 / 2022 の実測**であり、
**2023 への外挿である**。2021→2022 で新樽比率（60→55%）と熟成（14→18 か月）が動いているので、
**2023 が同じである保証はない**。（→ §Open Questions 1）
⚠️ **ただし**銘柄名の判定（`absent`）は 2023 にも及ぶ** —— 2015〜2022 の全ヴィンテージで
エステート Chardonnay は一貫して無名だからである。**

---

### 🔍 OBP 行 2 —— `obp-beverage-2026-08:ce35991a73`

| 項目 | 値 |
|---|---|
| 🔍 **section** | `UNITED STATES \| RED > NAPA` |
| 🔍 **印字** | producer `Hudson` ／ wine **`'Phoenix,' Los Carneros Proprietary Blend`** ／ vintage **`2021`** ／ **$250** |
| 🔍 **`_parts`** | label **`Phoenix`** ／ appellation `los carneros` ／ varietal `proprietary blend` |
| 🔍 **状態** | `match_state: unresolved` ／ `confidence 0.0` |

#### 🔴🔴 判定 ①：`label = Phoenix` は **正しい**。ラベル実読で確認

📄 **2019 Phoenix のラベル実読：`Hudson` ／ **`PHOENIX`** ／ `2019` ／ `NAPA VALLEY, CARNEROS` ／ `ESTATE GROWN`。
**`PHOENIX` はラベルに刷られている。** OBP の `_parts.label` は正確である。**

#### 🔴🔴 判定 ②：`Proprietary Blend` は **メニューの語**。Hudson は使わない

| 主体 | 使う語 | 経路 |
|---|---|---|
| 🔍 **OBP メニュー** | 🔴 **`Proprietary Blend`** | intake |
| 📄 **Hudson（商品頁の構造化欄）** | 🔴 **`Bordeaux Blend`** | Archive `2021-Phoenix-` の `Wine Specs > Varietal` |
| 📄 **Hudson（散文）** | 🔴 **`Bordeaux-style blend`** ／ **`a barrel selection`** | 2019 / 2021 の同一文 |
| 📄 **Hudson のラベル** | 🔴 **何も刷らない**（`PHOENIX` のみ。品種表示も blend 表示も無い） | ラベル実読 |
| ⚠️ **Wine Advocate（第三者・別ワイン）** | ⚠️ `Old Master **Proprietary Red**` | 📄 2018 Old Master シート内の引用 |

🔴 **→ 蔵の 26 頁 ＋ テックシート 13 件を通じて **`proprietary` は 0 件**（唯一の出現は上記の第三者引用で、
しかも **Phoenix ではなく Old Master**）。**`Proprietary Blend` は OBP 側の分類語である。****

#### 🔴🔴 判定 ③：**Ridge Geyserville 型**である（Dominus 型ではない）。**この銘柄で実測した**

📄 🔴 **行 2 と**同一ヴィンテージ**の生産者一次記述（Archive `2021-Phoenix-` 商品頁）逐語：
「**58% Merlot, 28% Cabernet Sauvignon, 14% Cabernet Franc**」**

🏛 **27 CFR §4.23(b) 逐語：「**the name of a single grape variety may be used as the type designation
if **not less than 75 percent** of the wine is derived from grapes of that variety, the entire 75 percent of which
was grown in the labeled appellation of origin area.**」**

| ヴィンテージ | Merlot | **75% を満たすか** | 経路 |
|---|---|---|---|
| 📄 **2018** | **60%** | 🔴 **否** | テックシート実読 |
| 📄 **2019** | **64%** | 🔴 **否** | テックシート実読 |
| 📄 🔴 **2021（＝行 2）** | 🔴 **58%** | 🔴 **否** | 商品頁実読 |

🔴🔴 **→ **Hudson は Phoenix を品種名で表示することが法的にできなかった**。
「名乗れるのに名乗らない」Dominus 型ではなく、「**名乗れない**」Ridge Geyserville 型である。
**ブリーフの指示どおり、前例を転用せずこのラベルで検証した。3 ヴィンテージすべてが同じ結論を返す。****
⚠️ 🔴 **重要な留保：WebSearch の結果要約は「2020 Phoenix ＝ 84% Merlot」と述べた。もし真なら 2020 は
**Dominus 型**になる。しかし ①その数値は**小売由来**であり本書は採用しない（`_sources/hudson/IMPORTER_urls_not_ingested.txt`）
②**蔵自身の EC に 2020 Phoenix の商品頁もテックシートも存在しない**（Archive の slug 一覧は 2019 → 2021 と飛ぶ）。
🔴 **本書は 2020 について**何も主張しない**。行 2 は 2021 であり、2021 は 58% で確定している。**

#### 🔴 判定 ④：`Los Carneros` と `NAPA` セクションの両立（§4.25(e)(4)）

🏛 **§9.32(a) が `Los Carneros` と `Carneros` の**両方**を認めるため、
メニューの `Los Carneros` ／ ラベルの `CARNEROS` ／ 商品頁の `Carneros` は**すべて同じ AVA を指す**。**
🏛 **§9.32(c)（Napa と Sonoma の 2 郡）と §9.23(c)（Napa 郡内）から、Hudson の畑は **2 AVA の重複域**にあり、
ラベルの `NAPA VALLEY, CARNEROS` は §4.25(e)(4) の**重複 AVA 表示**（重複域産 85% 以上）である。**
🔴 **→ **メニューが `> NAPA` セクションに置いたことは正しい。**表記の不一致は 1 件も無い。**

#### 🔴 判定 ⑤：両行とも **canonical に対応レコードが存在しない**

🔍 **928 レコード・`producer == 'Hudson'` が 0 件、部分一致 `hudson` も 0 件。
**したがって両行は「誤マッチ」ではなく「不在」である。** evidence の文言は結論として正しい。**

---

## Staff Notes

### ✅ 卓上で言えること（すべて経路つき）

- 🔴 **「Hudson は**ワインを造る前に、まずブドウを売る人でした**。1981 年に畑を開き、自分のワインを瓶詰めしたのは
  **2004 年**。今でも **Napa と Sonoma の 27 のワイナリー**に果実を売っていて、
  そのうち何社かは**ラベルに『Hudson Vineyards』と畑名を刷ります**」（✅ 蔵散文・逐語）
- 🔴 **「白の設計者は **John Kongsgaard** です。創業時からの醸造家で、**今も顧問**として関わっています」（✅ `/team/`）
- 🔴 **「`Phoenix` という名前は **2017 年の山火事**から来ています。火は地所を通り抜けたのに、
  **1980 年代の最初の建物を奇跡的に避けた**。灰から立ち上がる不死鳥、という意味です」（📄 テックシート逐語）
- 🔴 **「この畑は最初 **Pinot Noir で苦戦した**んです。Carneros なのに。それで **Merlot と Cabernet Franc** に
  切り替えた —— Merlot は Huichica 層の沖積土に、Cabernet Franc は別の土に合った。
  `Phoenix` はその答えです」（✅ `/stories/` 逐語）
- **「アルコールは 14.4〜14.8% ありますが、Carneros は**サンフランシスコ湾からの冷たい風**が入るので、
  **長く吊るしても酸が落ちない**。濃さと張りが同居します」（✅ `/the-owners/` 逐語）
- **「農場は **2,000 エーカー**、うちブドウは **200 エーカー**。豚・羊・鶏を飼い、オリーブ油も搾り、
  野菜も作って自前の食料品店（Hudson Greens & Goods）に出しています」（✅ 逐語）
- **「収穫は**深夜 0 時ごろから照明の下で**始めて、**朝 5 時までに冷えた果実をワイナリーに入れる**」（✅ `/stories/` 逐語）
- **`Chardonnay`（行 1）**：📄 **4 区画（Little Bit / Ladybug / Seashell / Good Hand）／クローンは Heritage Shot Wente ／
  全房圧搾・樽内野生酵母発酵・シュール・リー**（2021: 新樽 60%・14 か月／2022: 新樽 55%・18 か月）
- **`Phoenix`（行 2）**：📄 🔴 **2021 は **Merlot 58% / Cabernet Sauvignon 28% / Cabernet Franc 14%**、
  **14.4%**、区画別に収穫・区画別に発酵、野生酵母、**無濾過・無清澄**
- **「`Phoenix` には**兄弟**がいます。`Old Master` —— 同じ 2 品種を**逆比**（Cabernet Franc 76%）で組んだワインで、
  **年産 143 ケース**しかありません」（📄 テックシート）

### ⚠️ Must-Not-Say（言ってはならないこと）

- 🔴🔴 **「オーガニック」「ビオディナミ」「認証を受けた畑」と言ってはならない。**
  取得した蔵の 26 頁とテックシート 13 件のどこにも、**認証を示す語もロゴも 1 件も無い**。
  蔵が使うのは `polyculture` `holistic` `responsible` であって認証語ではない。
  ⚠️ **`sustainable` は蔵が 1 度（社員紹介文で）使うが、これは**認証名ではなく一般語**である。**
- 🔴🔴 **「Proprietary Blend です」と Hudson の言葉のように言ってはならない。**
  それは**メニューの分類語**である。蔵の語は **`Bordeaux Blend` / `Bordeaux-style blend`**。
  ⚠️ **`Proprietary Red` は Wine Advocate が **`Old Master`** に与えた語であって、Phoenix ではない。**
- 🔴🔴 **「Merlot を名乗らないのは蔵のこだわりです」と言ってはならない。**
  2021 の Merlot は **58%** であり、**§4.23(b) の 75% に届かないので法的に名乗れない**。
  「あえて名乗らない」ではなく「**名乗れない**」。逆の物語を作ってはならない。
- 🔴 **「Chardonnay のキュヴェ名を店が省いています」と言ってはならない。**
  **キュヴェ名は存在しない**（`absent`）。メニューは正しい。
  ⚠️ **逆に「Hudson の Chardonnay には名前が無い」と一般化してもならない** ——
  `Little Bit` `Ladybug` `Seashell` `La Doña` という**区画名つきの Chardonnay が別に存在する**。
  無名なのは**エステート・ブレンドの 1 本だけ**である。
- 🔴 **「Carneros は Sonoma です／Napa ではありません」と言ってはならない。**
  🏛 §9.32(c) により Los Carneros は **Napa と Sonoma の両郡**にまたがり、Hudson は **Napa 郡側**にある。
  ラベルも `NAPA VALLEY, CARNEROS` と刷る。**メニューが NAPA に置いたのは正しい。**
- 🔴 **「Hudson Vineyards のワインです」と、他社ボトルについて言ってはならない（逆も同じ）。**
  `Hudson Vineyards` は**他社ラベル上の畑名表示**としても流通する。OBP 2 行は `ESTATE GROWN` の自社ボトルである。
- ⚠️ 🔴 **2023 Chardonnay の醸造仕様を断定してはならない。**
  本書の新樽比率・熟成期間は **2021 / 2022 の値**であり、**2023 の生産者資料は存在しない**。
  しかも 2021→2022 で新樽 60→55%、熟成 14→18 か月と**実際に動いている**。
- ⚠️ 🔴 **2021 Phoenix の評点・生産量・樽構成を語ってはならない。**取得資料に無い。
  手元の評点（95 Galloni ほか）は **2019** のものである。
- ⚠️ **「2020 ヴィンテージの Phoenix は…」と言ってはならない。**蔵の EC に 2020 Phoenix は存在せず、
  本書は 2020 について何も確認していない。
- ⚠️ **法人名・ボトラー名を語ってはならない。**本書は法人を特定できていない（§Identity）。

### 🔴 価格の観察（接客の温度調整用）

🔍 📄 **行 1：OBP **$230** ／ 📄 蔵の小売 **$75**（2021・2022 とも）→ **約 3.1 倍**
行 2：OBP **$250** ／ 📄 蔵の小売 **$85**（2019・2021 とも）→ **約 2.9 倍**
⚠️ **ヴィンテージが一致しないため厳密な比較ではない（行 1 は 2023、蔵の値は 2021/2022）。**
🔴 **参考：`Old Master` の蔵小売は **$95** で Phoenix より高い。Phoenix は**蔵の最上位ではない**。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

### ① 🔴🔴 **canonical に Hudson が完全に不在である（両行の真の未解決理由）**

🔍 **928 レコード中、`producer == 'Hudson'` が **0 件**、レコード全文への部分一致 `hudson` も **0 件**。
**衝突・偽陽性も 0 件**（`dunn` が `Jeb Dunnuck` を拾ったような false friend は本件では発生していない）。**
🔴 **→ 2 行の `unresolved` は **matcher の失敗ではなく、canonical のカバレッジの穴**である。
`label = null`（行 1）を埋めても解決しない。**行 1 の `label` 問題と `unresolved` は因果で結ばれていない。**
これは `CDX-73` が指摘する「label を分岐の入力に取る規則」の議論とは**別の層の問題**である。**

### ② 🔴 **canonical の `subregion` は AVA 粒度を保持できていない（79/79 で実測）**

🔍 **USA レコードは **79 件**。そのうち **`appellation_id` が `None` のものが 79 件（100%）**。
AVA は自由文の `subregion` にのみ存在し、`Napa Valley — Oakville` のような **em-dash 連結の慣用**で書かれている。**
🔍 🔴 **`carneros` を含むレコードは **2 件**のみ：`hyde-de-villaine-chard`（producer `Hyde de Villaine (HdV)`）と
`ramey-hyde-chard`（producer `Ramey Wine Cellars`）。**どちらも `subregion: Carneros — Hyde Vineyard`**。**
🔴 **→ ここに **Hudson が昇格するときの設計上の分岐**がある：**
- **`Los Carneros` は 🏛 §9.32 の登録 AVA であり、`Carneros` も同条が認める別名である。
  canonical は既に `Carneros` の綴りを採用している（2 件）。Hudson を `Los Carneros` で入れると**同一 AVA が 2 綴りに割れる**。**
- 🔴 **さらに Hudson は **Napa Valley AVA と Los Carneros AVA の重複域**にある。
  `subregion` が単一文字列である限り、**重複を表現できない**。`Napa Valley — Carneros` と書くか
  `Carneros` と書くかで、**Napa 検索に出るか出ないかが変わる**。**
- 🔴 **`Hyde Vineyard` の 2 件が示すとおり、canonical は既に **「畑名を subregion の後段に入れる」**慣用を持つ。
  Hudson が他社ラベルの `Hudson Vineyards` 表示として現れる日には、**同じ形になる**（§Identity）。**

🔒 **本書は `REGISTER.md` を書き換えていない。上記は本ドシエ内の記録である。**

### ③ ⚠️ **intake evidence の分母が誤っている（`CDX-69` の再確認）**

🔍 **2 行の evidence は「canonical **384** 生産者に一致・別名・近似いずれも無し」と印字する。
実測した相異なる `producer` 値は **383** である。**結論（不一致）は正しいが、分母は誤り。****

### ④ ⚠️ **`_parts.varietal` が生産者の語ではなく分類語を保持している**

🔍 **行 2 の `_parts.varietal` は `proprietary blend`。これは**品種でも生産者の語でもない**（Hudson は `Bordeaux Blend`）。
Batch 19 が測った「12 行 / 8 生産者」の一員として、**Hudson で内容が確定した**。
`varietal` 欄が品種名と分類語を混在させていることの実例である。**

---

## Sources

### ✅ 生産者本体（`hudsonranch.com`）—— **sitemap 全 26 URL を悉皆取得、26/26 が HTTP 200**（2026-08-08）

- ✅ `https://hudsonranch.com/robots.txt` —— HTTP 200・173 B・**`Disallow:` は値が空**（禁止経路 0 件）
- ✅ `https://hudsonranch.com/sitemap.xml` → `sitemap_index.xml` → `page-sitemap.xml`（**26 `<loc>`**）
- ✅ 実質的内容を持つ頁：`/`・`/the-owners/`・`/team/`・`/about-us/`・`/visit/`・`/stories/`・`/press/`・
  `/randall/`・`/trade-kit/`・`/membership/`・`/ranch/`・`/hudson-map/`・`/contact/`・`/greens-goods/`・
  `/reservations/`
- ⚠️ **ダミー（テーマ付属の Lorem ipsum）**：`/collection/`・`/collection/wines/`・`/privacy-policy/`・
  `/returns-cancellations/`・`/profile/`・`/cart/`・`/checkout/`・`/product/`・`/reservation/`
- 🔴 `https://hudsonranch.com/trade-kit/` —— **リンク先 4 本がすべて解決しないホストを指す**（下記）

### 📄 Internet Archive（**本ドシエの中核**）—— 2026-08-08 取得

- 📄 **CDX 列挙 ①**：`store.hudsonranch.com*` → **608 行**（`collapse=urlkey`）。うちワインのテックシート PDF は **22 件**（全件を機械列挙）
- 📄 **CDX 列挙 ②**：`hudsonranch.com*` → **1,273 行**
- 📄 **テックシート PDF（13 件を実取得。すべて `file` で PDF を確認・md5 記録）**
  - 📄 `2021EstateChardonnay-NPIHEL.pdf`（ts `20231002021051`・201,583 B・md5 `ea156107d4e333af39f4015a825a0b16`）→ **表題は `2021 Chardonnay`**
  - 📄 `2022EstateChardonnay.pdf`（ts `20250514123404`・176,643 B・md5 `2663f2069f2bca7caae703e108cc1e94`）→ **表題は `2022 Chardonnay`**
  - 📄 `2019Phoenix.pdf`（ts `20221203093222`・215,334 B・md5 `656a70e511dd5aed1a0b68e96d4e2406`）
  - 📄 `2018Phoenix-AGAEWX.pdf`（ts `20210917200611`・214,429 B・md5 `d89f1a2934e540c16eac92ed97eade94`）
  - 📄 `2018OldMaster-MXSGSQ.pdf`（ts `20210618172656`・119,202 B・md5 `80a3ec2aab5a418a77351d8fdfa5bde2`）
  - 📄 `2018Chardonnay-SASNXX.pdf`・`2019EstateChardonnay-CDRUPM.pdf`・`2020EstateChardonnay.pdf`・
    `2019LittleBitChardonnay.pdf`・`2019SeashellChardonnayNew.pdf`・`2019Grenache.pdf`・
    `2018PickUpSticks.pdf`・`2019WhiteStudy-WNWBTT.pdf`
- 📄 **商品頁 HTML（2 件）**
  - 📄 🔴 `store.hudsonranch.com/product/2021-Phoenix-`（ts `20240524063612`）—— **行 2 とヴィンテージ一致**。組成・`Varietal: Bordeaux Blend`・`Appellation: Carneros`・SKU `21HVPHX750`
  - 📄 `store.hudsonranch.com/product/2021-Chardonnay-`（ts `20240716024646`）—— SKU `21HVCH750`
- 📄 `store.hudsonranch.com/Legal/Terms-Of-Use`（ts `20190724021033`）—— 定型文。法人名なし
- 📄 **商品 slug の悉皆列挙**（約 250 件。ワイン系約 130 件）—— §Overview の製品一覧の根拠

### 🔴 PDF の可視面検証（`CDX-30` / Darioush 型ハザードへの対処）

🔴 **13 件中 **4 件はテキスト層がほぼ空**（`2019Phoenix` `2018Phoenix` `2021EstateChardonnay` ほか）。
**`sips` によるレンダリングは黒く潰れた**が、**`pdftoppm -png -r 150` では正常に描画された**。
本書のラベル実読・組成・数値は**すべてこの描画画像から目視で読み取った**（テキスト抽出のみに依存していない）。
🔴 **`2021EstateChardonnay.pdf` は好例である —— ファイル名は `Estate` を含むが、**可視面の表題は `2021 Chardonnay`**。
**ファイル名を信じていれば `absent` 判定を誤っていた。****

### 🏛 規制一次資料（eCFR API）—— 2026-08-08 取得

- 🏛 **`https://www.ecfr.gov/api/versioner/v1/structure/2026-08-01/title-27.json?chapter=I&subchapter=A&part=9`**
  —— HTTP 200・67,370 B。**Part 9 の全 288 節を機械列挙**（推測なし）。
  → **§9.32 `Los Carneros`** ／ **§9.23 `Napa Valley`** ／ **§9.47 `Hudson River Region`** ／ **§9.264 `Upper Hudson`**
- 🏛 **§9.32 全文**（`.../full/2026-08-01/title-27.xml?...&part=9&section=9.32`・4,825 B）
- 🏛 **§9.23 全文**（1,686 B）
- 🏛 **§4.23 全文**（3,258 B）—— 品種表示の 75% 規則
- 🏛 **§4.25 全文**（7,236 B）—— 原産地表示・**(e)(4) 重複 AVA**

### 🔍 THÉSEUS canonical（読み取りのみ）

- 🔍 `migration/out/export/db_wine_canonical.json` —— **928 レコード**を Python で機械走査。
  相異なる `producer` **383**。`Hudson` **0 件**。部分一致 `hudson` **0 件**。
  USA レコード **79 件**・`appellation_id is None` が **79/79**。`carneros` 部分一致 **2 件**。
  🔒 **読み取りのみ。書き込みは一切していない。**

### 🔴 到達できなかった経路（**すべて記録する**）

| 経路 | 結果 | 陽性対照 |
|---|---|---|
| 🔴 **TTB COLA**（`ttbonline.gov/colasonline/publicSearchColasBasic.do`） | 🔴 **HTTP 000。`curl (56) Recv failure: Connection reset by peer`。2 ホスト × `--http1.1`/`--http2` で計 5 回、すべて同一。WebFetch も `unable to verify the first certificate`**<br>🔒 **CAPTCHA は一度も出ていない。回避は試みていない**<br>🔴 **記録は *not retrieved*（≠ *not registered*）** | 🏛 **`https://www.ttb.gov/` は HTTP 200。`https://www.ecfr.gov/` は 302。`https://web.archive.org/` は 200。→ ネットワークは正常で、`ttbonline.gov` 固有の遮断である** |
| ⚠️ **California SOS**（`bizfileonline.sos.ca.gov/api/Records/businesssearch`） | ⚠️ **HTTP 403。Incapsula 型のボット遮断ページ（987 B・`_Incapsula_Resource` スクリプト）**<br>🔒 **遮断の回避は試みていない。経路を放棄した** | — |
| ⚠️ **California ABC ライセンス検索** | ⚠️ **公開頁は JS アプリ（102,650 B・本文に `hudson` は 0 件）。試した 2 API は HTTP 404 / 接続不能** | — |
| ⚠️ **`store.hudsonranch.com`（現行）** | ⚠️ **DNS 不解決（`dig` で A・CNAME とも 0 件）** | ✅ **`hudsonranch.com` は A レコードあり・HTTP 200。DNS 自体は機能している** |
| ⚠️ **`hudsonvineyards.com`（HTTPS）** | ⚠️ **証明書エラー。`CN = *.hostingplatform.com`・SAN に当該ドメインを含まない・2022-09-12 失効** | ✅ **HTTP では 200 で `hudsonranch.com` に転送 → 同一運営者と確定** |

### 🔒 意図的に取得しなかった URL

🔴 **輸入業者・小売・第三者ブログの計 8 URL を `research/producers/_sources/hudson/IMPORTER_urls_not_ingested.txt`
に隔離し、**一度も fetch していない**（Polaner Selections / Wine Access / Total Wine / Wine Spectrum /
Mission Wines / Napa Wine Project / napavalley.wine）。**
🔴 **理由：ブリーフ規定（importer prose は事実を確定しない）。とくに **「2020 Phoenix = 84% Merlot」** という
小売由来の数値は **§4.23(b) の 75% 判定に直結する**ため、採用すれば Dominus 型／Geyserville 型の判定が
汚染される。**本書は生産者一次資料のみで判定した。****
⚠️ **`https://www.sfchronicle.com/...` および Wine Spectator の記事本体も**取得していない**（蔵が `/press/` 内で
引用している範囲のみを使用した）。**

### ⚠️ `CDX-45`（ToS が robots.txt より厳しい）—— **本件でも再発。ただし弱い形**

⚠️ 🔴 **`hudsonranch.com/robots.txt` の `Disallow` は **0 件**（全面許可）。
一方 📄 旧 EC の `Legal/Terms-Of-Use` は逐語で ——
「**This website contains material which is owned by or licensed to us. This material includes, but is not limited to,
the design, layout, look, appearance and graphics. **Reproduction is prohibited other than in accordance with the
copyright notice**, which forms part of these terms and conditions.**」**
🔒 **本書は法的解釈を一切行わない。条項をデータとして記録し、`CDX-45` は **Akio 未決**であると述べるにとどめる。**
🔴 **運用上の措置（裁定ではなく保守側への回避）と、その実費：**
- **① 長文の逐語引用をしていない**（テックシートの散文は要点のみ引用した）。
- **② ラベル画像・ボトル画像を本 repo に転載していない**（`_sources/` のローカルキャッシュに留め、
  ドシエ本文には**文字起こしのみ**を書いた）。
- 🔴 **③ コスト：本 ToS は**すでに DNS が消滅したホスト**のアーカイブ版に付随するものであり、
  現行の `hudsonranch.com` には対応する条項が見当たらない（`/privacy-policy/` は Lorem ipsum）。
  **したがって「どちらの ToS が現に有効か」自体が不明**である。保守側に倒した結果、
  **失ったのは画像の repo 内転載のみ**で、事実の取得量は減っていない。**

---

## Confidence

reached_70: YES
estimated_completeness: 84%
confidence: Medium-High

| 層 | 充足 | 根拠 |
|---|---|---|
| **Identity** | 🔴 **部分（70%）** | ✅ ブランド名・住所・所有者・ドメイン 3 種の状態・`CDX-43` 衝突 2 件を確定。🔴 **法人名は 5 経路すべてで取得できず**（SOS 403 / ABC 不可 / COLA 遮断 / サイト沈黙 / 旧 ToS 定型文）。**裏ラベルのボトラー表示も未取得** |
| **Overview** | ✅ **充足（95%）** | ✅ 蔵散文の逐語 ＋ 📄 EC 商品 slug 悉皆列挙による製品体系 |
| **History** | ✅ **充足（85%）** | ✅ 1981 / 2004 / 2017 / 2018-09-01 / 2021-05 を経路つきで確定。⚠️ Holve 就任年・Phoenix 初年は不明 |
| **Location** | ✅ **充足（95%）** | ✅ 2,000 / 200 エーカー ＋ 🏛 **§9.32 / §9.23 / §4.25(e)(4) を eCFR で確定**（288 条列挙）＋ 📄 区画 9 件 |
| **Farming** | ✅ **充足（80%）** | ✅ 実務が数値つき（堆肥 600 t/年・被覆作物・IPM・夜間収穫）。🔴 **認証は「蔵が主張していない」まで確定。登録簿照会は未実施**（⚠️ 到達不能ではなく**未着手**である点を明記） |
| **Winemaking** | ✅ **充足（85%）** | 📄 テックシート 13 件の実読。白 2 版・赤 3 版の完全な数値。⚠️ 2021 Phoenix の樽・熟成は未公表 |
| **Style** | ✅ **充足（90%）** | 📄 蔵自身の語 3 版分 ＋ 蔵が掲載する評点 |
| **Important Cuvées（OBP 2 行）** | 🔴 **充足（90%）** | 🔴 **行 1 の `absent` は同一雛形の陽性対照で確定。行 2 は同一ヴィンテージの生産者一次記述で組成確定 → Geyserville 型を実測**。⚠️ **行 1 の 2023 ヴィンテージ資料は存在せず、組成は 2021/2022 からの外挿** |
| **Staff Notes ＋ Must-Not-Say** | ✅ **充足（95%）** | ✅ 8 項目の Must-Not-Say がすべて本書内の実測に対応 |
| **Canonical Conflict** | ✅ **充足（90%）** | 🔍 4 件を実測（不在 / AVA 粒度 79-79 / 分母 383 / varietal 分類語） |
| **Sources** | ✅ **充足（95%）** | 取得 URL・md5・タイムスタンプ、未取得 URL と理由、到達不能経路と陽性対照をすべて記載 |

### 判定の理由

🔴 **本ドシエが 70% を明確に超えるのは、**ブリーフが名指しした 5 つの問い全部に、生産者一次資料と
規制一次資料だけで答えが出た**からである。とくに問 1・2 は「証拠の強さ」の点で本バッチ随一である：**
🔴 **問 1（`label = null`）—— **同一ブランド・同一ラベル雛形の中に陽性対照が内在していた**。
`Little Bit` がキュヴェ行を埋め、エステート Chardonnay がその行を空にしている。
外部の前例に頼らず、**1 枚のラベル雛形の中で `absent` と `unprinted` が弁別できた**。**
🔴 **問 2（`Proprietary Blend`）—— **行 2 とヴィンテージまで一致する生産者記述**が取れたため、
判定を転用ではなく実測にできた。しかも 2018 / 2019 / 2021 の 3 点が同じ向きを指す。**
🔴 **問 3（AVA）—— 288 条を列挙して §9.32 に到達し、さらに §4.25(e)(4) が
「NAPA セクションに置く」ことの**根拠条文**であることまで確定した。**

🔴 **一方 84% に留まる理由は 2 つに絞られる：**
🔴 **① **法人（ボトラー）が特定できていない** —— これはブリーフの問 4 の後半であり、
5 経路すべてが遮断・沈黙・不能で終わった。COLA が生きていれば**一撃で解決した**種類の穴である。**
🔴 **② **行 1 の 2023 ヴィンテージの生産者資料が存在しない** —— 銘柄名の判定（`absent`）は
2015〜2022 の全ヴィンテージで一貫しているため 2023 にも及ぶが、**醸造仕様は外挿である**。**

⚠️ **なお本ドシエは、事実のほぼ全てが 📄（Internet Archive）に依存している。
これは調査手法の選択ではなく、**生産者が自分の EC ホストを失ったまま本体サイトからリンクし続けている**
という生産者側の状態の帰結である。`✅`（現行公開）だけで書こうとすれば、
**ワインの組成もラベルも 1 件も書けなかった**。この依存は §Sources に明示した。**

---

## Open Questions

1. ⚠️ 🔴 **行 1 の **2023 Chardonnay** の生産者資料が存在しない。**
   Archive の EC 資産を悉皆列挙した結果、テックシートは `2022EstateChardonnay.pdf` が最後、
   商品 slug も `2022-Chardonnay` が最後で、**2023 は 1 件も無い**。
   本書の新樽比率・熟成期間・生産量は **2021 / 2022 の値**である。
   🔴 **2021→2022 で新樽 60→55%・熟成 14→18 か月と実際に動いているため、2023 への外挿は弱い。**
   → **蔵に直接照会するか、2023 のテックシートが再公開されるのを待つ以外に経路が無い。**

2. ⚠️ 🔴 **法人（ボトラー）が特定できていない。**
   California SOS は **HTTP 403**（Incapsula）、California ABC は API 不到達、
   TTB COLA は **接続リセット**、蔵の `/privacy-policy/` は Lorem ipsum、旧 EC の ToS は定型文。
   🔴 **加えて、取得できたラベル画像は**表ラベルのみ**であり、`BOTTLED BY …` の bonded-winery 表示を持つ
   **裏ラベルは 1 枚も取れていない**。したがって「ラベル上のボトラーが別法人を名乗っているか」も判定不能。**
   → **TTB COLA が復旧した回に `HUDSON` で `publicFormDisplay` を叩けば、
   法人名・許可番号・裏ラベル画像が一度に取れる可能性が高い。次バッチで最優先の再試行対象。**

3. ⚠️ **`Andrew Holve` の醸造長就任年、および `Clayton Kirchhoff` の在任期間が不明。**
   `/team/` は「succeeded Clayton Kirchhoff」とだけ書き、年を書かない。
   🔴 **行 1（2023）と行 2（2021）がどちらの醸造家の手によるものかが決まらない。**
   `John Kongsgaard` が創業以来の顧問である点は確定しているので、**接客上の実害は小さい**。

4. ⚠️ 🔴 **農法の第三者認証について、登録簿を照会していない。**
   本書が確定したのは「**蔵が 26 頁のどこでも認証を主張していない**」という**蔵側の沈黙**までである。
   🔴 **これは「認証が無い」ことの証明ではない。** CCOF・Napa Green・Fish Friendly Farming・
   California Sustainable Winegrowing (CCSW) の各登録簿は**未着手**である（到達不能ではない）。
   → **次に触る者は、これらを陽性対照つきで照会すれば `Farming` を 95% に上げられる。**

5. ⚠️ **`Phoenix` の初ヴィンテージが不明。**
   📄 EC 上の初出は **2016** だが、これは**アーカイブされた商品頁の初出**にすぎない。
   ⚠️ **一方、蔵は「2017 年の山火事から名づけた」と書く。2016 ヴィンテージが 2017 年の火事にちなむのは
   時系列として成立しうる（2016 は 2018 年以降に発売されるため）が、本書はこれを**確認していない**。**
   🔴 **さらに 2020 Phoenix は蔵の EC に商品頁もテックシートも存在しない**（slug が 2019 → 2021 と飛ぶ）。
   **欠番なのか、単にアーカイブされなかっただけなのかは決定できない。**

6. ⚠️ 🔴 **`Hudson Vineyards` の畑名表示を持つ他社ボトルが、canonical に将来入る可能性。**
   蔵は「**27 wineries** に果実を売り、一部は**ラベルに `Hudson Vineyards` と刷る**」と書くが、
   **27 社の社名は公表していない**（26 頁の範囲で 0 件）。
   🔍 **canonical には既に同型（`Hyde Vineyard` を 2 社が畑名表示）が 2 件存在する。**
   → **Hudson を canonical に昇格させる際、`producer: Hudson`（自社ボトル）と
   `subregion: … — Hudson Vineyard`（他社ボトル）を**設計時点で分離**しておく必要がある。**

7. ⚠️ **`Seashell` と `North Seashell` が同一区画か別区画かが不明。**
   📄 2021 シートは `North Seashell`、2022 シートは `Seashell`、単独ボトリングは `Seashell Chardonnay`。
   ⚠️ **表記ゆれか、北側区画の指定かを決める資料が無い。**
