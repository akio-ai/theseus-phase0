# Château L'Évangile

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない（GAP）。**
> 🔍 **実測（`migration/out/export/db_wine_canonical.json`、Python で明示 decode・要素数 928）:**
> **`producer` 完全一致（`Evangile` / `Château L'Évangile` / `L'Évangile` / `Chateau L'Evangile`）= 0 件。**
> **5 locus 走査（`producer` / `name` / `classification` / `region` / `id`、いずれも NFD 分解して発音区別符号を除去のうえ小文字化）= 全 locus 0 件。**
> 🔍 **locus PRESENCE を先に実測（`CDX-149` 系）: `producer` 928/928 ・`name` 928/928 ・`region` 928/928 ・`id` 928/928 ・`classification` 856/928。**
> **→ 本行が当たり得た locus は 4 本が全件在り、`classification` だけが 72 件欠ける。すなわち「locus が無いから 0」ではない。0 は本物である。**
> 🔴 **全文字列走査（全フィールド・同じ正規化）= 3 件ヒット。⚠️ しかし 3 件とも `producer` は `"Bordeaux"` である**
> （`bordeaux-vintage-1975-guide` / `-1979-guide` / `-1983-guide`、いずれも `classification` = `Vintage Reference — Parker's Bordeaux`）。
> **ヒット箇所は `description_en` / `tasting_en` / `obp_note` / `obp_note_en` という散文フィールドのみ。**
> ✅ **`D-2026-08-09`（散文ヒットを自動的に偽と扱ってはならない）に従い、3 件それぞれの `producer` を確認した上で判定した:**
> **この 3 件は「本生産者のレコード」ではなく「Parker のヴィンテージ総評が本生産者に言及している」だけである。したがって GAP の結論は変わらない。**
> 🔴 **ただしこの散文は無価値ではない —— canonical 内で本生産者を指す唯一の文字列がここにあり、その綴りは `l'Évangile`（冠詞つき・アクサン付き）である。メニューの `Evangile` とは別形である。**
> 🔍 **アポストロフィ対照（`D-2026-08-09` の 3 原因対照）: canonical 全体で U+2019 は 4 個・U+0027 は 3,481 個。本件のヒットは U+0027 側（`l'Évangile` ×2 / `l'Evangile` ×6、`vangile` 総計 8 出現）。**
> **一方 ✅ 造り手の署名層は U+2019（`Château L’Évangile`）である。🔴 素朴な文字列一致は綴り 1 文字で 0 になる。**
> 🔍 canonical の `producer` 異なり数は **実測 383**。⚠️ **384 は引用しない**（`CDX-69`。なお本行の intake `evidence` は「canonical 384 生産者」と刷っている ＝ 誤り）。
> 🔒 **gap は conflict ではない（`CDX-23`）。canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手側の署名層** —— **`www.lafite.com`（Les Domaines Barons de Rothschild (Lafite) が編集責任者として自ら名乗るサイト。真正性は下表 §手順 0-b で閉じた）**
> `📄` **同一ドメインの旧版（Internet Archive 復元）** —— **本書では 2018-09-28 捕捉の `/en/the-chateaus/chateau-levangile/` を主に用いる（2018 年内に status 200 の捕捉が 27 本）**
> `🏛` **公的登記・法令・機関一次資料** —— **`recherche-entreprises.api.gouv.fr`（SIRENE/RNE）、BODACC（annonces-commerciales）、Agence Bio OpenData、INAO 製品頁および AOC Pomerol cahier des charges、TTB COLA、Verisign RDAP**
> `🏢` **機関発行者** —— 本書では該当なし（Demeter / Biodyvin はいずれも「不在」の測定であって発行物ではない）
> `⚠️` 出典が割れる／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: **2026-08-09** ／ 担当 OBP 行: **1 行**
>
> | source_row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:f7fd925a49` | `FRANCE \| RED > BORDEAUX` | producer `"Evangile"` ／ wine `"Pomerol"` | 2018 | $1,320 | `unresolved` / **0.0**（`producer:unresolved` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> 🔍 **`_parts.label` は `null`。`_parts.appellation` = `pomerol`、`printed_rest` = `Pomerol`。`proposed_canonical_producer` は intake ファイル上で実際に `null`**（オーケストレータのプロンプトが `proposed_canonical_producer` と称して渡した `"Evangile"` は **生の印字文字列**であり、パイプラインの提案ではない。ブリーフの既知欠陥に該当。ファイル側を採った）。
> ⚠️ **`confidence` 0.0 はここでは情報を持たない。**`vintage_state` も `unresolved` であり、`confidence` は `vintage_state` に対する AND ゲートだと既に測定されている。**0.0 は「矛盾がある」ことの証拠ではない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`CDX-176` に従い `prefix` + `/*` は使わない）**
>
> 🔴 **まず「造り手固有ドメイン」の探索から報告する。ドメイン推測は 0-for-42 なので、推測は測定として記録し、根拠には使わない。**
>
> | 候補ドメイン | CDX ユニーク URL | 判定 |
> |---|---|---|
> | `chateau-levangile.com` | **0** | 造り手の発信は存在しない |
> | `chateau-levangile.fr` | **0** | 同上 |
> | `levangile.com` | **185,144** | 🔴 **無関係の第三者サイト。**綴りが合っているだけで、これを採れば `D-2026-08-08-14` の「実在する無関係な事業」を 3 度目に踏む |
> | `evangile.com` | **303** | 🔴 同上。⚠️ **`évangile` は普通名詞であり、ドメイン一致は本件では特に無力である** |
> | **`lafite.com`** | **30,986** | ✅ **採用。**下表 §手順 0-b の経路 ②・③ で閉じた |
>
> **`https://web.archive.org/cdx/search/cdx?url=lafite.com&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,mimetype&collapse=urlkey&limit=200000`**
>
> | 項目 | 実測 |
> |---|---|
> | ユニーク URL（`collapse=urlkey`） | **30,986** |
> | 🔴 truncation 対照（`CDX-218`） | **`limit=30000` では戻り値がちょうど 30,000 だった。**丸い値＝切り捨ての疑いとして `limit=200000` で再走査し **30,986** を得た。**本書は 30,986 のみを引用する** |
> | 日付幅 | **1997-07-04 → 2026-07-28** |
> | ステータス内訳 | 200:27,766 / 301:2,202 / 404:715 / `-`:131 / 302:105 / 400:19 / 401:19 / 502:15 |
> | ホスト内訳 | `www.lafite.com` 23,018 ／ `www.lafite.com:80` 7,546 ／ `winedirectory.lafite.com` 271 ／ `rieussecaparisdiary.lafite.com` 78 ／ `analytique.lafite.com` 46 ／ `lafite.com` 11 |
> | 年別（抜粋） | 2012:2,140 2013:2,214 2014:2,672 2015:2,187 2016:628 **2017:1,293 2018:1,304 2019:360** 2020:276 2021:628 2022:1,741 2023:1,562 2024:3,104 2025:3,049 2026:214 |
> | PDF | 48 |
> | `vangile` を含む URL | **446**（年別: 2009:71 2012:63 2013:34 2014:30 2015:13 2016:10 **2017:8 2018:8** 2019:1 2021:13 2022:23 2023:81 2024:29 2025:14 2026:4） |
> | 🔴 **OBP のヴィンテージ（2018）を挟む捕捉** | **有り、かつ厚い。**当該蔵の頁 `/en/the-chateaus/chateau-levangile/` 単独で **2017–2020 に 92 捕捉**、**2018 年内だけで status 200 が 27 本** |
> | 本書が採った 📄 | **`20180928015228` / status `200` / digest `DDRUNY7ZFJJ6KIOASXGZXD42XWNCDU7Y`**（`…id_/` 生取得 45,696 B・md5 `ef25438ead9f081f70105e9c63109373`・本文抽出 6,326 文字） |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定 —— 辞退ゼロ・実測コスト $0**
> ✅ `https://www.lafite.com/robots.txt`（**172 B**・HTTP 200）。**本文に `User-agent: *` を目視確認**（`CDX-156` の「`robots.txt` が SPA 殻」型ではない）。
> **内容は Yoast ブロックで `Disallow:`（値なし ＝ 禁止パスなし）＋ `Sitemap: https://www.lafite.com/sitemap_index.xml` のみ。**
> **禁止パスが 1 本も無いため、辞退すべき URL が存在しない。したがって本ドシエの `CDX-45` 事例は「制限なし・コスト 0」である**（両極端のうち $0 側。制限外の兄弟 path の有無を論じるまでもない）。
>
> 🔴 **【手順 0-b】ドメイン真正性 —— 3 経路のどれが閉じたか**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 機関の外部リンク | 🏛 Agence Bio の operateur レコード（numeroBio `143380`）の `siteWebs` は **空配列**。🏛 INAO 製品頁は事業者個社をリンクしない | ❌ **閉じない** |
> | ② 公的フィシュ／造り手資料本文のメールドメイン | 📄 2018-09-28 捕捉の当該蔵頁「Useful information」に **`levangile@lafite.com`** が印字されている。同頁の住所 `Château L'Évangile 33500 POMEROL` と座標 `44.925793 / -0.19203` は、🏛 SIRENE の siège（`CHATEAU L EVANGILE 33500 POMEROL` / `44.925660527,-0.192465613`）および 🏛 Agence Bio の adresse（`CHATEAU L EVANGILE` `33500` `POMEROL` / `44.9257549,-0.19203829`）と一致する | ✅ **閉じた** |
> | ③ RDAP registrant または印字 SIRET/TVA | 🏛 RDAP（Verisign）: `lafite.com` 登録 **1997-01-20**、registrar **Gandi SAS**、registrant は redact。⚠️ **registrant では閉じない。**しかし ✅ `https://www.lafite.com/fr/mentions-legales/` が **「Raison sociale : Les Domaines Barons de Rothschild (Lafite), Société en commandite par actions / 領番号 `308 382 928-RCS Bordeaux` / 40-50 cours du Médoc 33300 Bordeaux」** を印字。🏛 SIRENE で SIREN `308382928` = `DOMAINES BARONS DE ROTHSCHILD (LAFITE)`・nature juridique `5308`（société en commandite par actions）・siège `40-50 COURS DU MEDOC 33300 BORDEAUX`・TVA `FR44308382928` と **社名・法形・住所とも一致**。🔴 **さらに決定的なのは、その同じ SIREN `308382928` が、🏛 RNE 上で `CHATEAU L'EVANGILE`（SIREN `781966957`）の `Associé indéfiniment responsable` として登記されていることである** | ✅ **閉じた（経路 ③ の「印字 SIRET/TVA」側）** |
>
> 🔴 **経路 ② と ③ が独立に閉じた。**⚠️ **ただし `lafite.com` は本蔵の固有ドメインではなくグループの企業サイトである。**本書の ✅ は「本蔵の署名」ではなく「本蔵の登記上の無限責任社員の署名」である。**この区別を消さない。**
> ⚠️ **RDAP 登録日 1997-01-20 は、本書が依拠する全資料（最古 2018）に先行する。**`D-2026-08-09`（ドメイン失効・再登録による第三者化）は、少なくとも 1997 以降の連続所有が RDAP 上で切れていない本ドメインでは踏んでいない。

## Identity

**Canonical Name（本書の提案）: `Château L'Évangile`**

🔴 **メニューは裸の `Evangile` を刷っている。造り手の名も登記名も、いずれも裸ではない。実測した 4 つの形は次のとおりで、どれも別物である。**

| 層 | 実測された文字列 | 出典 |
|---|---|---|
| 🏛 **登記名（raison sociale）** | **`CHATEAU L'EVANGILE`**（全角なし・大文字・アクサンなし・U+0027） | SIRENE / RNE、SIREN `781966957` |
| 🏛 **Agence Bio の denomination courante** | **`CHATEAU L'EVANGILE COUDERC Juliette`** | Agence Bio OpenData、numeroBio `143380` |
| ✅ **造り手の表記（ラベル・サイト）** | **`Château L’Évangile`**（`Ch` にアクサン・`É` にアクサン・**アポストロフィは U+2019**） | `www.lafite.com`（現行）／📄 2018 版も同形 |
| 🏛 **米国 TTB COLA の BRAND 欄** | **`EVANGILE`**（裸・大文字・アクサンなし）／ および **`CHATEAU L EVANGILE`**（アポストロフィ無し） | TTB COLA（下記） |

🔴 **本ドシエ最大の収穫 ① —— メニューの裸の `Evangile` は「省略」ではなく、米国流通層に実在する登録ブランド文字列である。**
🏛 **TTB COLA を `productOrFancifulName` ＋ `productNameSearchType` の B / F / E 全 3 値で走査した（`brandName` は fake facet なので使わない）。陽性対照 `BOLLINGER` = 295 件で生存を確認した上での測定である。**

| 検索語 | B | F | E | 得られた行 |
|---|---|---|---|---|
| `EVANGILE` | **1** | **沈黙（count 行なし）** | **1** | TTB ID `22152001001037` / serial `220006` / permit `NY-I-21554` / 完了 **2022-06-03** / **BRAND 欄 = `EVANGILE`** / origin `FRANCE` / class `TABLE RED WINE` |
| `CHATEAU L EVANGILE` | **2** | 沈黙 | **2** | `13156001000045`（`NY-I-763`・2013-07-24）／ `15143001000040`（`NC-I-15183`・2015-06-17）。いずれも BRAND 欄 = `CHATEAU L EVANGILE` |
| `L EVANGILE` | 沈黙 | 沈黙 | 沈黙 | —— |
| `BLASON` | 31 | 1 | 32 | 🔴 **`VANGILE` を含む行は 0。**セカンドワインの米国ラベル登録は 2012–2026 の範囲に存在しない |
| `BLASON DE L EVANGILE` | 沈黙 | 沈黙 | 沈黙 | —— |

🔍 **したがって「メニューが裸なのはソムリエの手抜き」ではない。米国側の輸入ラベル登録簿が、2022 年時点でブランドを裸の `EVANGILE` として保持している。メニューキーはその層と同形である。**
⚠️ **ただし本行のヴィンテージは 2018 であり、上の 3 件はいずれも 2018 年産の COLA ではない**（2013 / 2015 / 2022 の完了日）。**COLA は「この名前で米国に入る」ことを示すが、「この 1 本」を特定しない。**

**Aliases（本書が観測した実在文字列のみ。合成しない）**
- `Evangile`（🔍 OBP メニュー印字 ／ 🏛 TTB COLA 2022 の BRAND 欄）
- `CHATEAU L'EVANGILE`（🏛 SIRENE / RNE）
- `Château L’Évangile`（✅ 造り手）
- `l'Évangile` / `l'Evangile`（🔍 canonical の Parker 由来散文内。U+0027）
- ⚠️ **`L'Évangile`（`Château` 抜き・冠詞あり）は造り手自身が本文で多用する**（📄 2018 版・✅ 現行とも）。**別名として実在する。**
- ❌ **`Domaine L'Évangile` / `Château Evangile`（冠詞なし）は、いずれの層でも観測されなかった。作らない。**

**🏛 法人同定（すべて `recherche-entreprises.api.gouv.fr` / SIRENE・RNE 実測、2026-08-09 取得）**

| 項目 | 値 |
|---|---|
| SIREN | **`781966957`** |
| SIRET（siège・唯一の établissement） | **`78196695700016`** |
| TVA | **`FR18781966957`** |
| NAF | **`01.21Z` Culture de la vigne**（NAF2025 = `01.21Y`） |
| 本社所在 | `CHATEAU L EVANGILE`、`33500 POMEROL`、commune INSEE **`33328`**、département `33` |
| 座標 | `44.925660527, -0.192465613` |
| nature juridique | **`6599`** |
| état administratif | **`A`（活動中）** ／ `date_fermeture` = **`null`** |
| date de création（INSEE） | `1900-01-01`（INSEE の旧法人プレースホルダ）／ établissement の `date_debut_activite` = `2008-01-01` |
| 🏛 BODACC の `dateCommencementActivite` | **`1951-08-31`** |
| établissement 数 | **1**（開設 1 / 閉鎖 0） |

✅ **法人継承（本バッチの主要ハザード）の確認結果: 継承は起きていない。**
🏛 **BODACC `annonces-commerciales` を `registre like '781966957'` で走査 —— 全 5 件、1987 年以降の全公告が同一 SIREN 上にある。**
`2011-11-13`（増資・`dateEffet` 2011-09-08）／ `2012-10-28`・**`2018-07-22`**・`2020-11-04`・`2024-06-18`（いずれも「modification survenue sur l'administration」）。
🔴 **廃止・合併・新 SIREN への振替の公告は 1 件も無い。したがって「2018 年ヴィンテージを造った法人」と「現在の法人」は同一であり、旧 SIRET での再照会は不要である**（本バッチの他生産者と異なり、ここでは分岐しない）。
⚠️ **ただし `2018-07-22` の公告は「administration に変更が生じた」とだけ述べ、内容を述べていない。**2018 年に経営体制の登記変更があったこと自体は 🏛 で確定するが、**何が変わったかは BODACC からは言えない**（→ §Open Questions 2）。

## Overview

🏛✅ **Château L'Évangile は、ジロンド県ポムロール村（INSEE `33328`）に本社を置く SIREN `781966957` の栽培経営体（NAF `01.21Z`）で、AOC Pomerol の赤ワインのみを産する。**
✅📄 **畑は 22 ha、ポムロール台地南東部の砂利表層に載る。北はシャトー・ペトリュスの畑に接し、南はサンテミリオンのシュヴァル・ブランと小道 1 本で隔てられているだけである**（造り手自身の記述。2018 版・現行版で同文）。
🏛 **2018 年ヴィンテージ当時も現在も、本社は同一法人・同一 SIRET のもとにあり、🏛 RNE 上の無限責任社員は `LES DOMAINES BARONS DE ROTHSCHILD (LAFITE)`（SIREN `308382928`）と `SOCIETE DU CHATEAU RIEUSSEC`（SIREN `471204503`）である。**
✅ **DBR (Lafite) がドュカス家から本蔵を取得したのは 1990 年**（造り手が 2018 版・現行版の双方で明記）。
⚠️ **本蔵は独自ドメインを持たず、発信はすべてグループサイト `lafite.com` 上で行われる。**

## History

✅📄 **以下はすべて造り手自身の記述（📄 2018-09-28 版と ✅ 現行版で内容が一致する箇所のみ採用した）。**

- **リブルヌ出身の Léglise 家**が、18 世紀半ばのポムロール葡萄畑の形成に関与し、本蔵の起源となった。
- **1741 年の地籍（land registry）に `Fazilleau` の名で現れる。**
- 19 世紀初頭、**約 13 ha** の規模で **Isambert** という弁護士に売却され、彼が **`L'Évangile`** と命名した。
- **1862 年、Paul Chaperon が取得。**第二帝政様式の館を建て、蔵の名声を築いた。
- **1900 年頃 Chaperon 没後、その子孫 Ducasse 家が 1990 年まで所有。**
- **1957 年、Louis Ducasse** が、前年（1956 年）の霜害で疲弊した畑を引き継ぎ、植え替えて再建した。
- **1982 年、その未亡人 Simone Ducasse** が家業を継続。
- **1990 年、Simone Ducasse は後継者として Baron Eric de Rothschild を選び、DBR (Lafite) が取得した。**
- 📄 **DBR 取得直後の変更として、造り手は「グラン・ヴァンの選別強化」と「セカンドワイン `Blason de L'Évangile` の創設」を挙げる。**
- 📄 **1998 年に畑の修復・部分更新計画に着手、2004 年に醸造所とカーヴの全面改修が完了した。**
- ✅ **2020 年以降、DBR (Lafite) は本蔵の運営を Juliette Couderc に委ねている。**🔴 **2018 年ではない。**

⚠️ **1868 年の Cocks & Féret 第 2 版で「Premier Cru du Haut-Pomerol」として掲載された、という記述は造り手自身のもの（📄・✅ 双方）。🔴 これは 19 世紀の商業年鑑の記載であって、公的な格付けではない。§Staff Notes の must-not-say を参照。**

## Location

🏛 **行政: ジロンド県ポムロール（commune INSEE `33328`、CP `33500`）。座標 `44.9257 / -0.1920`（SIRENE・Agence Bio・造り手フィシュの 3 層が一致）。**
🏛 **Agence Bio は本経営体に 2 つの住所を保持する: siège `CHATEAU L EVANGILE`（`33328`）と、活動地 `Chemin de Maillet`（`33500 Pomerol`、`44.929274 / -0.18043199`）。**

🏛 **AOC Pomerol の法的枠組（clause ごとに確認した）**

- 🔴 **在効の同定: INAO 製品頁（`https://www.inao.gouv.fr/produit/pomerol-16531`、426,066 B）の本文が homologation を名指ししている ——「`Arrêté du 12 octobre 2021 homologuant le cahier des charges de l'appellation d'origine contrôlée Pomerol - JORF n°0245 du 20 octobre 2021 Texte n°42`」、および「`Cahier des charges de l'AOP Pomerol homologué par l'arrêté du 12 octobre 2021, publié au JORF du 20 octobre 2021 - BO n°43 du 21 octobre 2021`」。**
  ⚠️ **`D-2026-08-09`（「INAO 製品頁は PNO しかリンクしない」は一般節としては誤り）の再現例である。本頁は本文で homologating act を名指ししている。**
- ⚠️ **一方、当該頁から実際に取得できる CDC PDF は `https://extranet.inao.gouv.fr/fichier/4-CDC-Pomerol-PNO.pdf`（265,156 B・`application/pdf`）1 本のみで、これは PNO（2021-06-02 の全国委員会意見を受けた国内異議手続版）である。**
- ✅ **「開いた文書が頼んだ文書か」の対照（`D-2026-08-09` の Chambolle→Cassis 事例）: 抽出 44,761 文字中 `Pomerol` 42 回・`POMEROL` 4 回、`Cassis` 0 回・`Chambolle` 0 回。頭書は「CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTROLÉE « POMEROL »」。取り違えは起きていない。**
- ✅ **soft-404 対照: `extranet.inao.gouv.fr/fichier/ZZZ-notexist-xyz.pdf` は HTTP `200` / `6,896 B` / **`text/html`**、`…/CDC-Pomerol.pdf`（存在しない綴り）も `200` / `6,891 B` / `text/html`。🔴 status も size も判別子にならず、MIME 型だけが判別する（`D-2026-08-09` の再現）。本書が採った PDF は `application/pdf` である。**
- 🔴 **PNO 数値対照: 「裸の整数 2 つ」署名の探索で 11 組を検出したが、`('8','000')`・`('5','500')`・`('35','000')` のように桁区切りの分割であり、改訂の痕跡ではない。⚠️ それでも本書は PNO から単独数値を引かない**（`rendement` 49 hl/ha・`rendement butoir` 60 hl/ha は本文に出るが、**homologué 版で確認していないので引用しない**）。

**引用する clause（構造的記述のみ。PNO と INAO 製品頁が独立に一致する範囲）**

| clause | 内容 |
|---|---|
| **I（起源）** | 🏛 **AOC は当初 `décret du 8 décembre 1936` により認定された。** |
| **II 地理的呼称・補足表示** | 🏛 **「`Pas de disposition particulière`（特段の定めなし）」。**→ CDC 上、Pomerol には下位呼称も等級表示も存在しない |
| **III 色・製品型** | 🏛 **「AOC « Pomerol » は赤の静止ワインに限る」** |
| **IV 地理的範囲** | 🏛 **ポムロール村全域 ＋ リブルヌ市の一部**（1928-12-29 のボルドー民事裁判所判決による境界。北＝ラ・バルバンヌ川、東＝ポムロール村境、南＝タイヤス川、西＝県道 910／Beauséjour 大通り／Georges Clémenceau 通り／Docteur-Nard 通り／ヨーロッパ大通り／リブルヌ–ベルジュラック鉄道） |
| **V 品種** | 🏛 **cabernet franc N、cabernet-sauvignon N、cot N（malbec / pressac）、merlot N、petit verdot N** |
| **VI 栽培** | 🏛 **植栽密度 5,500 本/ha 以上、畝間 2 m 以下、株間 0.80 m 以上。剪定は Guyot simple / Guyot double 等で、Lorenz 9 期（展葉期）までに完了** |
| **XII 表示** | 🏛 **より大きな地理単位として «Vin de Bordeaux» / «Grand Vin de Bordeaux» を併記できる** |

🔴 **ヴィンテージとの日付照合（本バッチの必須手順）: OBP 行は 2018 年産であり、上記 CDC の homologation（2021-10-12）は 3 年後である。**
**本書が引いた 6 つの clause はいずれも構造的事項（呼称の不存在・色・地理・品種・密度・表示）であり、🏛 INAO 製品頁の平文とも一致するが、⚠️ 2018 年収穫時に適用された版の条文そのものは確認していない。数値条項（収量等）を 2018 年の規則として述べてはならない。**

## Farming

🔴 **本ドシエ最大の収穫 ② —— この蔵は有機だが、2018 年のこの 1 本は有機ではない。**

🏛 **Agence Bio OpenData（`?siret=78196695700016`、返却 `nbTotal: 1`、返却 `siret` が要求値とバイト一致）**

| 項目 | 値 |
|---|---|
| numeroBio | **`143380`** |
| raison sociale | `CHATEAU L'EVANGILE` |
| **`datePremierEngagement`** | **`2018-06-06`** |
| certificats[].organisme | **Ecocert France** |
| **`certificats[].etatCertification`** | **`ENGAGEE`**（🔴 top-level `etatCertification` は `null`。`D-2026-08-09` に従い nested を読んだ） |
| certificats[].dateEngagement | `2018-06-06`（notification `2018-05-29`） |
| productions | `01.21.12 Raisin de cuve` ／ `01.91 Jachère…` ／ **`11.02 Vins de raisin`** |
| **`etatProductions[].etatProduction`** | **`AB`**、ただし **`anneeReferenceControle: 2026`** |
| siteWebs | **`[]`（空）** |

✅ **facet 実在の証明（`D-2026-08-06` 系）:** `?siret=99999999999999` → **`nbTotal: 0`**（`00000000000000` は無効な陰性対照なので使っていない）。**陽性 1 件・陰性 0 件が同一 facet で取れているので、この 0 も 1 も信じてよい。**
🔍 `recherche-entreprises` の `est_bio` は **`true`**、`liste_id_bio` は **`[143380]`** で Agence Bio と一致。⚠️ **ただし `est_bio` は現在の有効性しか表さないので、本書は日付の根拠に使わない。**

🔴 **2018 年との照合 —— これが本節の要点である。**
🏛 **最初のエンゲージメントは `2018-06-06`。すなわち 2018 年の生育期のさなかに転換を開始している。`AB` という状態は `anneeReferenceControle: 2026` に紐づく現在の値であって、2018 年の値ではない。**
🔴 **したがって「2018 年のシャトー・レヴァンジルは有機認証ワインである」とは言えない。**言えるのは **「この蔵は 2018 年 6 月に有機転換に着手し、現在は Ecocert のもとで AB 認証を保持している」** までである。
✅ **造り手側の記述もこれと整合する: 「Château L'Évangile is also the first of the Domaines Barons de Rothschild Lafite estates to use organic farming methods」（現行 ✅）。🔴 対して 📄 2018-09-28 版には organic / bio の語が本文に一切現れない（`organic` 0 回・`bio` は文脈外）。転換開始が 2018 年であることと、造り手の発信が後年に始まったことが一致する。**

✅ **その他の栽培記述（現行 ✅。⚠️ すべて 2026 年時点の記述であり、2018 年に遡らせてはならない）**
- **セパージュ（現行）: メルロ 79% / カベルネ・フラン 20% / カベルネ・ソーヴィニヨン 1%。**
- 🔴 **📄 2018 版のセパージュは異なる: 「Merlot (80%) と、カベルネ・フランの地元名である "Bouchet" (20%)」。カベルネ・ソーヴィニヨンの記載は無い。**→ **2018 年の 1 本を語るなら 80/20 が造り手の当時の言い分である。**
- **22 ha・43 区画。**区画名は建物（Maison, Cuvier）・地名（Catusseau, Chantecaille, Jean Faure）・地形（La Pointe）に由来する（現行 ✅）。📄 2018 版も **22 ha**（区画数の記載なし）。
- **土壌 3 単位（現行 ✅）: 台地上部の膨潤性粘土（pelosols）／礫質粘土〜礫質砂／低位の砂質優勢。**📄 2018 版は **「純礫を含む砂質粘土、下層に鉄分残渣」** と表現しており、⚠️ **記述の粒度が違う（矛盾ではないが、同一の文にはならない）。**
- **区画の大部分は草生栽培。2 km の生垣に沿う生物多様性。5 基の巣箱。**（現行 ✅）
- ✅ **「Organic farming, biodynamic experiments」——「ビオディナミの実験」であって認証ではない。**
  🏛 **Demeter `adherents-sitemap.xml` = 993 会員（陽性対照 `pontet-canet` 1・`chapoutier` 9 が通る）に `evangile` / `rothschild` / `lafite` は 0。**
  🏛 **Biodyvin `/fr/liste-des-membres-biodyvin.html`（114,521 B、陽性対照 `zind` 1・`trapet` 2・`huet` 1 が通る）にも `evangile` 0・`rothschild` 0。**
  🔴 **両者とも「見つからない」であって「認証されていない」ではない。ただし陽性対照が生きた上での 0 なので、会員名簿上の不在は測定として確定している。**
- ✅ **B Corp 加盟は 2023 年 12 月。**🔴 **2018 年の 5 年後であり、この 1 本には掛からない。**

## Winemaking

📄 **2018-09-28 版の造り手記述（ヴィンテージ 2018 に最も近い署名層）**
- 醸造所とカーヴは **2004 年に区画別選別に適するよう再建**された。
- 各区画の葡萄はロット別に分けて発酵させ、発酵終了時にグラン・ヴァン適性を判定する。
- 発酵は **ルモンタージュと管理されたマセラシオン**、頻繁なテイスティングを伴う伝統的手法。
- **発酵後、オーク樽で 18 か月熟成。**
- **グラン・ヴァンとセカンド `Blason de L'Évangile` の平均生産量は合計 5,000 ケース。**
- 収穫は手摘み。

✅ **現行（2026）の追加記述: 「樽以外の容器 —— フードル、アンフォラ、コンクリートタンク —— を用いてヴィンテージごとの個性に合わせる」。**
🔴 **これは 2026 年の記述である。📄 2018 版には foudre / amphore / béton の語が無い。2018 年の 1 本にアンフォラを語ってはならない。**

⚠️ **新樽比率・MLF・酵母・SO2・ブレンド比（当該ヴィンテージ）は、✅ にも 📄 にも無い。** 本書は補わない（→ §Open Questions）。

## Style

📄✅ **造り手自身の言い方（2018 版・現行版とも同じ引用を用いている）: 古い版の『Grands Vins de Bordeaux』が本蔵を「a full, elegant wine with an incomparable bouquet and finesse（豊満で優雅、比類ない芳香と繊細さ）」と評した、という自己引用。**
✅ **現行の自己記述: 「A balanced, powerful and round, sharp, and gentle wine（均衡し、力強く丸く、鋭く、やさしい）」。**
📄 **セパージュ由来の役割分担も造り手が説明している: メルロ＝果実味・ボディ・しなやかさ、カベルネ・フラン（"Bouchet"）＝繊細さと骨格。**
🏛 **AOC 側の一般記述（INAO 製品頁）: 「メルロが主体で、力強さ・複雑さと黒系果実／スミレ／トリュフの香味をもたらす。口中は豊かで長く、硬さがない」。**
⚠️ **2018 年ヴィンテージ固有のテイスティング記述は、✅ にも 📄 にも存在しない。第三者評は本書では採らない。**

## Important Cuvées

🔴 **本ドシエ最大の収穫 ③ —— OBP 行はメニュー情報だけではグラン・ヴァンとセカンドを分離できない。これは行の欠陥ではなく Bordeaux ブロックの構造である。**

🔍 **Batch 12 の Bordeaux 所見を、自分の行で再検証した結果:**
- ✅ **再現した:** OBP の `FRANCE | RED > BORDEAUX` は **69 行**あり、**`_parts.label` は 69 行すべて `null`**（実測）。**本行の印字 `Pomerol` は AOC の名称そのものであって、キュヴェ名ではない**（🏛 CDC 第 I 条・第 III 条）。
- 🔴 **ブリーフの記述を 1 点訂正する（rule 12）: ブリーフは姉妹エージェントの `clinet` を「もう 1 つの Pomerol 行」と書いているが、704 行中 Pomerol 行は 3 本ある** —— `obp-beverage-2026-08:28020a9223`（Clinet 2017）、**`…:f7fd925a49`（Evangile 2018、本書）**、`obp-beverage-2026-08:4988b06278`（La Conseillante 2017）。**「2 つ」は誤り。**

✅ **本蔵はセカンドワインを出しており、その名は `Blason de L'Évangile` である。**（📄 2018 版の「The Wines」欄に `Château L'Évangile — Pomerol` と `Blason de L'Évangile — Pomerol` が 2 本並列で載る。✅ 現行版も「The second wine, Blason de L'Évangile」と明記。）

| キュヴェ | AOC | 造り手の記述 | 層 |
|---|---|---|---|
| **`Château L'Évangile`**（グラン・ヴァン） | 🏛 **AOC Pomerol** | 区画別選別の上位ロット。樽熟 18 か月（📄 2018） | ✅📄 |
| **`Blason de L'Évangile`**（セカンド） | 🏛 **AOC Pomerol（同一）** | 📄 2018:「グラン・ヴァンと同じタンクから選ばれる。特性は似るが熟成ポテンシャルは低い」／ ✅ 現行:「兄と似た特性。樽熟成はより短く、若いうちに楽しむワイン」／ 📄 **DBR による 1990 年取得後の創設** | ✅📄 |

🔴 **分離不能の測定（ブリーフが要求した測定）**
- 🔍 **`blason` を OBP 704 行の全フィールドに対して走査（NFD 正規化）= 0 件。**
- 🔍 **`blason` を canonical 928 レコードの全フィールドに対して走査 = 1 件、ただし `dissan-1855`（Château d'Issan のレコード内散文）であり本蔵とは無関係。**
- 🔍 **対照（走査が生きていることの確認）: 同じ関数で `lafite` は OBP 13 行 / canonical 19 件を返す。**
- 🔴 **すなわち `Blason de L'Évangile` という文字列は、OBP のどの層にも canonical のどの層にも存在しない。**
- 🔴 **かつ両者は同じ AOC Pomerol であり、メニューの印字 `Pomerol` は両者に等しく当てはまる。価格 $1,320 は状況証拠にすぎず、証拠ではない。**
- 🔒 **したがって本書は本行をグラン・ヴァンに黙って寄せない。実ラベル案件として §Open Questions 1 に送る（`D-2026-08-06-04`。coverage の定義は「嘘を言わずに語れること」であり、この未決は完了を妨げない）。**

## Staff Notes

**core 3**

1. **どこの何か。** ✅🏛 **ポムロール（ジロンド県、AOC 1936 年認定）の 22 ha のシャトー。畑の北はペトリュス、南は小道 1 本を隔ててサンテミリオンのシュヴァル・ブラン。**メルロ主体（造り手の 2018 年当時の言い分で 80%）にカベルネ・フラン（地元名 "Bouchet"）。
2. **誰の持ち物か。** 🏛 **登記上、SIREN `781966957`「CHATEAU L'EVANGILE」の無限責任社員は `LES DOMAINES BARONS DE ROTHSCHILD (LAFITE)`（SIREN `308382928`）と `SOCIETE DU CHATEAU RIEUSSEC`（SIREN `471204503`）。**✅ **DBR (Lafite) は 1990 年にドュカス家から取得した。**現在の gérant は 🏛 **Anna Saskia Esther Maria de Rothschild（1987 年生、`Gérant et associé indéfiniment responsable`）**。
3. **このボトルの話し方。** 📄 **2018 年当時の造り手記述で言えるのは「区画別に発酵させ、選別の上、樽で 18 か月」「グラン・ヴァン＋セカンドで平均 5,000 ケース」まで。**⚠️ **2018 年産固有のテイスティングノートは造り手にも無い。**

⚠️ **must-not-say（この 1 本について、言ってはいけないこと）**

1. 🔴 **「グラン・クリュ・クラッセ」「プルミエ・クリュ」等の格付けを言わない。**🏛 **INAO 製品頁の断定:「Pomerol は世界で最も高名な appellation の一つでありながら、`il n'existe pas de classement de ses crus`（その crus の格付けは存在しない）」。**🏛 **CDC 第 II 条も「Pas de disposition particulière」であり、地理的呼称も補足表示も定めていない。**
2. 🔴 **とりわけ「Premier Cru du Haut-Pomerol」を格付けとして言わない。**✅ **造り手自身がこの語を掲げているが、その出典は 1868 年の Cocks & Féret 第 2 版という商業年鑑の記載である。**造り手の言い方を借りるなら **「19 世紀の書物にそう載っていた」** までで止める。
3. 🔴 **2018 年のこの 1 本を「ビオ」「オーガニック」と言わない。**🏛 **Agence Bio の `datePremierEngagement` は `2018-06-06`（転換の着手日）で、`AB` 状態の参照年は `2026`。**言えるのは「2018 年に有機転換に着手し、現在は Ecocert の AB」まで。
4. 🔴 **「ビオディナミ」と言わない。**✅ 造り手の語は **「biodynamic experiments（実験）」**。🏛 **Demeter 会員名簿 993 件・Biodyvin 会員名簿のいずれにも不在**（両者とも陽性対照が通った上での 0）。
5. 🔴 **「B Corp のワイナリー」と言うなら年を添える。**✅ **加盟は 2023 年 12 月**で、この 2018 年の瓶より 5 年後である。
6. 🔴 **2018 年の造りを Juliette Couderc の仕事として語らない。**✅ **彼女に運営が委ねられたのは 2020 年。**📄 **2018 年当時の造り手フィシュが名指すのは `Eric Kohler`（ボルドー・シャトー群のテクニカル・ディレクター）と `Jean Pascal Vazart`（オペレーション・マネージャー）である。**
7. 🔴 **アンフォラ／フードル／コンクリートを 2018 年の話にしない。**✅ 現行サイトの記述であり、📄 2018 版には無い。
8. 🔴 **「ロートシルト」を一括りにしない。**🏛 **本蔵の社員は `DOMAINES BARONS DE ROTHSCHILD (LAFITE)` SIREN `308382928`（siège ボルドー）。`BARON PHILIPPE DE ROTHSCHILD SA` は SIREN `459202644`（siège ポイヤック）の別法人である。**ムートンと同じ持ち主だとは言わない。
9. 🔴 **グラン・ヴァンだと断定しない。**本蔵はセカンド **`Blason de L'Évangile`** を出しており、**それも AOC Pomerol である。**メニューの印字（`Evangile` / `Pomerol` / `2018`）はどちらとも両立する。**卓上では「シャトー・レヴァンジルの 2018 年」と言い、実ラベルを見るまで grand vin と断定しない。**
10. ⚠️ **セパージュを 1 通りに言い切らない。**✅ 現行 79/20/1、📄 2018 版 80/20。**2018 年の 1 本なら 80/20 が造り手の当時の言い分。**
11. ⚠️ **「レヴァンジル（L'Évangile）」は「福音書」の意だが、命名の由来は造り手が述べていない。**📄✅ が述べるのは「19 世紀初頭に弁護士 Isambert がそう命名した」ことだけである。由来譚を足さない。

## Akio's Insight

## Canonical Conflict

**なし。**

🔍 **理由:** canonical 928 レコード中、`producer` / `name` / `classification` / `region` / `id` の 5 locus いずれにも本生産者は 0 件であり（locus PRESENCE は 928/928/856/928/928 で、`classification` 以外は全件在る）、重複しうるレコードが存在しない。
🔴 **これは GAP であって conflict ではない（`CDX-23`）。**canonical への昇格提案は本書の範囲外であり、実行もしていない。
⚠️ **参考として記録:** canonical にポムロールの生産者レコードは **`bourgneuf-pomerol`（`Château Bourgneuf` / `name` = `Pomerol` / `classification` = `Pomerol`）の 1 件のみ**存在する。🔍 **このレコードは `name` に AOC 名をそのまま入れる形をとっており、本行が canonical に昇格される際の形の先例になりうる。**🔒 **本書はこれを提案しない（escalate のみ）。**

## Sources

**✅ 造り手側の署名層（`www.lafite.com`。真正性は §手順 0-b の経路 ②・③ で閉じた）**
- `https://www.lafite.com/robots.txt`（172 B・`User-agent: *` / `Disallow:` 空 / sitemap 宣言）
- `https://www.lafite.com/sitemap_index.xml`（1,028 B・子サイトマップ 6 本）→ `page-sitemap.xml`（101 URL）／ `domaine-sitemap.xml`（**272 URL**）
- `https://www.lafite.com/domaines/chateau-levangile/read/`（163,136 B）— 沿革・畑・コミットメント・ワイン（本書の ✅ 現行記述の主要出典）
- `https://www.lafite.com/domaines/chateau-levangile/`（140,152 B）／ `…/observe/`（165,392 B）／ `…/taste/`（138,281 B）／ `…/discover/`（137,242 B）
  ⚠️ **`observe` / `taste` / `discover` の 3 頁は本文が事実上空**（`hectare` 0・`Merlot` 0・`Blason` 0）。**内容は `read/` に集中している。**
- `https://www.lafite.com/fr/mentions-legales/`（144,760 B）— `Les Domaines Barons de Rothschild (Lafite)` / `308 382 928-RCS Bordeaux` / 資本 12,100,320 € / 40-50 cours du Médoc 33300 Bordeaux / `dbr@lafite.com`
- 🔴 **現行サイトに `Blason de L'Évangile` の専用頁は存在しない**（`domaine-sitemap.xml` 272 URL に無く、各 domaine の下位は `read/observe/taste/discover/contact` のみ）。**セカンドの独立頁は 📄 層にしか残っていない。**

**📄 Internet Archive（同一ドメインの旧版）**
- CDX `matchType=domain`: **30,986 ユニーク URL / 1997-07-04 → 2026-07-28**
- **`https://web.archive.org/web/20180928015228id_/http://www.lafite.com/en/the-chateaus/chateau-levangile/`**（45,696 B・md5 `ef25438ead9f081f70105e9c63109373`・digest `DDRUNY7ZFJJ6KIOASXGZXD42XWNCDU7Y`）— **2018 年ヴィンテージ当時の造り手記述の主要出典**
- 📄 に残るセカンドの旧 URL 群（63 本）。例: `http://www.lafite.com/eng/Bordeaux-Estates/Chateau-L-Evangile/Blason-de-l-Evangile/2010`、`http://www.lafite.com/fre/Domaines-bordelais/Chateau-L-Evangile/Blason-de-l-Evangile/2011`

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search?q=781966957` — SIREN `781966957` / SIRET `78196695700016` / TVA `FR18781966957` / NAF `01.21Z` / commune `33328` / 状態 `A` / dirigeants 4（内 personne morale 3）
- `recherche-entreprises.api.gouv.fr/search?q=308382928` — `DOMAINES BARONS DE ROTHSCHILD (LAFITE)` / `5308` / 1974-01-01 / TVA `FR44308382928`
- `recherche-entreprises.api.gouv.fr/search?q=Baron Philippe de Rothschild` — `BARON PHILIPPE DE ROTHSCHILD SA` SIREN `459202644`（別法人であることの確認）
- ⚠️ **facet の実在確認:** `q=Chateau L'Evangile` → `total_results: 1`（唯一の一致）。対して `q=EVANGILE` → **1,291 件**（宗教団体・不動産 SCI・ラジオ局等）。🔴 **裸の `EVANGILE` は普通名詞であり、登記簿検索でも判別子にならない。SIREN で当てた。**
- BODACC `annonces-commerciales` `where=registre like '781966957'` — **全 5 件**（2011-11-13 / 2012-10-28 / **2018-07-22** / 2020-11-04 / 2024-06-18）。`dateCommencementActivite` `1951-08-31`
- `opendata.agencebio.org/api/gouv/operateurs/?siret=78196695700016` → `nbTotal: 1`、numeroBio `143380`、`datePremierEngagement` `2018-06-06`、`certificats[].etatCertification` `ENGAGEE`（Ecocert France）／ 陰性対照 `?siret=99999999999999` → `nbTotal: 0`
- `https://www.inao.gouv.fr/produit/pomerol-16531`（426,066 B・`Pomerol` 48 回）— **arrêté du 12 octobre 2021 / JORF n°0245 du 20 octobre 2021 texte n°42 / BO n°43 du 21 octobre 2021**、および「`il n'existe pas de classement de ses crus`」
- `https://extranet.inao.gouv.fr/fichier/4-CDC-Pomerol-PNO.pdf`（265,156 B・`application/pdf`・抽出 44,761 字・`Pomerol` 42 / `Cassis` 0 / `Chambolle` 0）— **⚠️ PNO。構造条項のみ引用し、数値は引用していない**
- `ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search` — `EVANGILE` B=1/F=沈黙/E=1、`CHATEAU L EVANGILE` B=2/F=沈黙/E=2、`L EVANGILE` 3 型とも沈黙、`BLASON` B=31/F=1/E=32（`VANGILE` 含む行 0）。**陽性対照 `BOLLINGER` E=295 で生存確認済み**
- `rdap.verisign.com/com/v1/domain/lafite.com` — registration `1997-01-20`、registrar `Gandi SAS`、registrant redact

**⚠️ 沈黙・不在（陽性対照つき）**
- 🏛 **Demeter `adherents-sitemap.xml`（993 会員。陽性対照 `pontet-canet` 1・`chapoutier` 9）に `evangile` / `lafite` / `rothschild` = 0**
- 🏛 **Biodyvin `/fr/liste-des-membres-biodyvin.html`（114,521 B。陽性対照 `zind` 1・`trapet` 2・`huet` 1）に `evangile` / `rothschild` = 0**
- 🏛 **Agence Bio の `siteWebs` = 空配列**（機関の外部リンク経路 ① が使えなかった理由）
- ⚠️ **`chateau-levangile.com` / `.fr` は Archive CDX 0 行。本蔵固有のウェブ発信は歴史上存在しない。**
- 🔴 **`levangile.com`（185,144 URL）・`evangile.com`（303 URL）は無関係の第三者。綴りの近さは根拠にならない。**
- ⚠️ **`winedirectory.lafite.com`（271 URL、捕捉は 2023 年以降のみ）は 2018 年ヴィンテージ期をカバーしない。**
- ⚠️ **2018 年の技術データ（新樽比率・MLF・収穫日・ブレンド比・生産本数の単独値）は ✅ にも 📄 にも無い。第三者散文で埋めない。**

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE/RNE ＋ ✅ mentions légales ＋ 🏛 COLA（4 形の実測）＋ 🔍 canonical 走査 | **100%** |
| Overview | ✅ ＋ 📄 ＋ 🏛（3 層で座標・住所一致） | **95%** |
| History | ✅ と 📄 が独立に一致（1741 / 1862 / 1957 / 1982 / 1990 / 2020） | **90%** |
| Location | 🏛 CDC 第 I・III・IV・V・VI・XII 条 ＋ 🏛 INAO 製品頁 ＋ 🏛 INSEE / Agence Bio 座標／⚠️ 2018 年在効版の条文は未確認 | **85%** |
| Farming | 🏛 Agence Bio（日付確定）＋ ✅ ＋ 🏛 Demeter / Biodyvin 陰性（陽性対照つき）／⚠️ 2018 年当時の栽培記述は 📄 に無い | **90%** |
| Winemaking | 📄 2018 版に 5 点（区画別発酵・ルモンタージュ・樽 18 か月・5,000 ケース・手摘み）／⚠️ 新樽率・MLF・当該年ブレンドは非公表 | **70%** |
| Style | ✅📄 の自己記述 ＋ 🏛 AOC 一般記述／⚠️ 2018 年固有のノートは不在 | **65%** |
| Important Cuvées | ✅📄 でセカンド名を確定 ＋ 🔍 OBP 704 / canonical 928 の両層走査（対照つき）／🔴 grand vin か second かは未決（実ラベル案件） | **85%** |
| Canonical Conflict | 🔍 5 locus × PRESENCE 実測 ＋ 全文字列走査の field 分解 | **100%** |
| **総合** | | **🔴 88%** |

reached_70: YES

**帯**: **High**。🏛 が独立に 6 系統（SIRENE/RNE・BODACC・Agence Bio・INAO 製品頁・INAO CDC・TTB COLA・RDAP）、✅ が 6 頁、📄 が 2018 年ヴィンテージ期に直接かかる捕捉 27 本。**ドメイン真正性は経路 ② と ③ が独立に閉じた。**
**天井の理由**: ①本蔵は固有ドメインを持たず、発信がグループサイト 1 本に集約されているため、キュヴェ単位・ヴィンテージ単位の一次記述が構造的に薄い。②現行サイトが `Blason de L'Évangile` の専用頁を廃しており、セカンドの一次記述は 📄 層にしか残っていない。③ 2018 年在効の CDC 条文（数値条項）に到達していない。

## Open Questions

1. 🔴 ❓ **`obp-beverage-2026-08:f7fd925a49` の実物は `Château L'Évangile` か `Blason de L'Évangile` か。**メニューの印字（`Evangile` / `Pomerol` / `2018`）は 🏛 AOC 名であり両者に等しく当てはまる。`_parts.label` は `null`。`blason` は OBP 704 行・canonical 928 レコードのどちらにも存在しない（対照 `lafite` は 13 / 19 でヒット）。**→ 実ラベル案件。卓上で推定しない。**
2. ❓ **🏛 BODACC `2018-07-22`「modification survenue sur l'administration」の内容。**2018 年に登記上の経営体制変更があったことは確定するが、公告本文は内容を述べない。📄 2018-09 の造り手フィシュは `Eric Kohler` / `Jean Pascal Vazart` を名指すのみで、gérant を述べない。**→ INPI RNE の履歴（要認証）でしか解けない。**
3. ❓ **2018 年ヴィンテージの実ブレンド比・新樽比率・MLF・収穫日・生産本数。**✅ にも 📄 にも無い。📄 の「5,000 ケース」はグラン・ヴァン＋セカンドの**平均合計**であって 2018 年の実数ではない。
4. ❓ **2018 年収穫時に在効だった AOC Pomerol の cahier des charges（数値条項）。**INAO からダウンロードできるのは 2021 年 PNO のみで、homologué 版（arrêté du 12 octobre 2021）の本文も、それ以前の版も取得できていない。**→ Légifrance の直接照会が必要。**
5. ❓ **メニューキーが裸の `Evangile` である経路。**🏛 TTB COLA の BRAND 欄に 2022-06-03 完了の `EVANGILE`（permit `NY-I-21554`）が実在し、同形である。**機構は在るが、この店の 2018 年在庫がその登録経路で入ったかは確認していない。**
6. ❓ **canonical の Parker ヴィンテージ・ガイド 3 件（1975 / 1979 / 1983）の散文に本蔵が現れることを、昇格時にどう扱うか。**🔍 現状これらは `producer: "Bordeaux"` の疑似レコードであり、本蔵のレコードではない。🔒 escalate のみ。
7. ❓ **有機転換の完了年（AB 表示が可能になった最初のヴィンテージ）。**🏛 Agence Bio は `datePremierEngagement 2018-06-06` と現在の `AB`（参照年 2026）しか保持せず、C1/C2/C3 の遷移年を持たない。**→ Ecocert の証明書本体でしか解けない。**
8. ❓ **`SOCIETE DU CHATEAU RIEUSSEC`（SIREN `471204503`）が本蔵の無限責任社員である理由と、その登記日。**🏛 RNE は現在の状態しか返さず、2018 年時点で同じ構成だったかは確認できていない（`2018-07-22` の公告と関係する可能性がある）。**→ 2018 年の所有構造は「DBR (Lafite) が 1990 年に取得し、以後 SIREN は同一」までしか言えない。**
