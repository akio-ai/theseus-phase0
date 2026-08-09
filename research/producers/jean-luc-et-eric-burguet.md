# Jean-Luc & Éric Burguet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Jean-Luc & Eric Burguet` という `producer` 値は 0 件である。しかし `Alain Burguet` 名義で `burguet-clos-de-beze-2005` と `burguet-clos-de-beze-2006` が**実在する**（appellation・vintage とも OBP 行と一致）。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者に一致・別名・近似いずれも無し」の「384」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.domainealainburguet.fr`。真正性は 🏛 SIREN 一致ほか 3 ゲートで確認済み、下記 ③）
> `📄` **Internet Archive から復元したもの**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ INAO cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ AFNIC・Verisign RDAP ／ TTB COLA）
> `🏢` **機関発行者**（BIVB ＝ Bureau Interprofessionnel des Vins de Bourgogne / `bourgogne-wines.com` ・ `vins-bourgogne.fr`）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**
>
> | row_id | section | 生産者表記（verbatim） | ワイン表記（verbatim） | vintage | 価格 | matcher |
> |---|---|---|---|---|---|---|
> | `obp-beverage-2026-08:27fc5c2455` | `FRANCE \| RED > BURGUNDY` | `Jean-Luc & Eric Burguet` | `Chambertin-Clos-de-Bèze Grand Cru` | 2005 | $1,400 | `unresolved` / 0.0 |
> | `obp-beverage-2026-08:d2b7001157` | 同上 | 同上 | 同上 | 2006 | $1,000 | `unresolved` / 0.0 |
>
> ---
>
> ## 🔴🔴 ⓪ 手順 0 —— Internet Archive probe（`D-2026-08-08-13`）。**Batch 23 の probe は誤った TLD に当たっていた。**
>
> | | 📄 `domainealainburguet.**com**`（B23 が当てた側） | 📄 🔴 **`domainealainburguet.**fr**`（本 run で発見）** |
> |---|---|---|
> | 🏛 **RDAP** | **Verisign 登録 `2025-04-02` / 失効 2027-04-02 / Gandi** | 🔴 **AFNIC 登録 `2016-09-21` / 失効 `2027-09-21` / handle `DAB68-FRNIC`** |
> | 📄 **CDX URL 数** | **3** | 🔴 **38** |
> | 📄 **CDX 日付幅** | **2025-07-11 のみ（1 日）** | 🔴 **2018-08-09 → 2026-04-19（7 年 8 か月）** |
> | 📄 **PDF 数** | 0 | 0 |
> | 📄 **キュヴェ頁の有無** | **無し** | 🔴 **有り。`/nos-vins/mes-favorites` `…/symphonie` `…/les-champeaux` `…/lavaux-st-jacques` `…/les-rouges-du-dessus` `…/les-pince-vin` が 2026-04-19 に捕捉されている** |
> | 📄 **OBP の 2005/2006 を挟むか** | **挟まない** | 🔴 **挟まない。2016 登録・2018 時点では Gandi パーキング頁（`<base href="https://v4.gandi.net">`、14,364 B）・2022 年にも `img/Parking.jpg` が捕捉されている。実サイトは 2020 年代後半の構築（footer `(c) 2025`）** |
> | **現況（body を読んだ実測）** | **HTTP 200 だがパーキング頁** | ✅ **HTTP 200・Wix・13 頁が現に稼働（`pages-sitemap.xml` 実測 13 `<loc>`）** |
>
> 🔴🔴 **`CDX-125` の再発と是正の実例。** `.fr` は**ドメイン推測で当てたのではない**。📄 **2021-10-16 に捕捉された 🏢 BIVB フランス語フィシュの受入条件欄に、造り手自身が `Uniquement sur rendez-vous : contact@domainealainburguet.fr` と書いていた。** 機関ディレクトリのアーカイブ本文から `.fr` を得て、そこから RDAP と CDX に降りた。**Batch 23 は `.com` を見てパーキング頁を確認し「サイトは一度も存在していない」と結論したが、これは TLD 違いの別ドメインについての正しい観察であって、この生産者についての結論としては誤りだった。**
>
> 🔴 **② 第 2 の probe —— メニューの当のヴィンテージに当てた結果は「届かない」で確定した。**
> 📄 🏢 BIVB フィシュ（`vins-bourgogne.fr` / `bourgogne-wines.com`）の Alain Burguet 頁は **CDX 実測 12 行**、うち Alain 名義の HTTP 200 は **2021-10-16 / 2021-12-05 / 2022-11-28 / 2025-01-25 の 4 件**。**最古が 2021-10-16 で、2005/2006 収穫の 15〜16 年後**。
> 📄 同ドメインで 2011–2016 に捕捉されているのは **`burguet-gilles-…` ＝ 別枝（下記 Identity ②）**であって当家ではない。
> 🔴 **すなわち、2005/2006 収穫について ✅ 造り手の声も 🏢 機関の当時の記載も、archive 層には存在しない。`D-2026-08-08-09` の「発されなかった声は回収できない」がそのまま当たっている。**
>
> 🔴🔴 **③ サイト真正性ゲートは 3 つとも通過した。しかも通過の仕方そのものが本件の核心を指している。**
> ✅ **`www.domainealainburguet.fr/mentions-légales` は `Dénomination ou raison sociale : **SARL DU DOMAINE ALAIN BURGUET** / Numéro de SIREN et lieu d'immatriculation: **394303770** - DIJON (21) / Siège social : 18 rue de l'église 21220 GEVREY CHAMBERTIN` と刷る。**
> 🏛 **INSEE/RNE の `SARL DU DOMAINE ALAIN BURGUET` は SIREN **394303770** / SIRET `39430377000017` / 法形態 `5499`（SARL）/ NAF **`46.34Z` 飲料卸** / siège `18 RUE DE L'EGLISE 21220 GEVREY-CHAMBERTIN` / `date_creation 1994-03-01` / état A。SIREN 9 桁・住所・商号が完全一致。**
> 🏢 **BIVB フィシュの住所・固定電話（`18 Rue de l'Église` / `03 80 34 36 35`）が ✅ サイトの Contact 頁と一致し、フィシュ側の受付メールが当該ドメインである。**
> 🏛 **AFNIC RDAP の登録 2016-09-21 は「2025 年に作った偽サイト」仮説と整合しない。**
> ⚠️ **`CDX-93` 型の痕跡（`lovable-uploads/`・複数法人で同一 GA ID・mentions légales 不在）は 1 つも無い。**GA/UA タグは実測 0 件、ホスティングは Wix、制作は `Stéphanie Macé` / `Bresma. Studio` と開示。
> ⚠️ **ただし CGU 本文に `www.marisson.fr` という**別サイトの文字列が 1 箇所残っている**（テンプレート流用の消し残り）。真正性を否定する所見ではないが、mentions légales の記載は逐語的に信頼しきれない。**
> 🔴🔴 **重要: この公式サイトを法的に発行しているのは栽培法人（EARL）ではなく**飲料卸法人（`46.34Z`）**である。**「domaine 瓶か négoce 瓶か」という本件の中心的な問いは、**造り手自身の法務表示の時点ですでに négoce 側に寄っている。** → §Canonical Conflict ②
>
> 🔴🔴 **④ 中心的な問い（2005 / 2006 の Chambertin-Clos de Bèze は誰が造り誰が瓶詰めしたのか）は、本 run では ❓ のまま残る。** 決められなかった理由を数字で置く:
> - 🏛 **TTB COLA は本 run でも challenge に遭った**（下記 §Sources ⑤）。**ラベル現物・輸入者・承認日は未取得。** 2005/2006 に届き得る唯一の一次経路がこれだった。
> - ✅ **造り手の現行サイトのワインリスト（実測 6 キュヴェ）に Chambertin-Clos de Bèze は 1 度も現れない**（全 13 頁を `b[eè]ze` で grep して 0 ヒット）。
> - 🏢 **一方で BIVB フィシュの「Liste des appellations produites par le domaine」には `CHAMBERTIN-CLOS DE BEZE (vin rouge)` が現に載っている**（2021-10-16 の 📄 archive 版から 2026-08-08 の ✅ live 版まで一貫）。
> - 🔴 **この 2 つは矛盾ではなく、「自社畑のキュヴェ紹介」と「申告アペラシオン一覧」という別種の記載である可能性が高い。しかし本書はそう断定しない。** → §Open Questions 1
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ ① **2005 年・2006 年に関する一次情報は、本 run で 1 件も取れていない。** 記述はすべて「現在の記載」「登記の日付」「法令」のいずれかであり、**近接年の数値を 2005/2006 に代入していない。**
> ⚠️ ② 🏛 INSEE の `dirigeants` は**現在の役員**である。2005/2006 当時の役員構成は本 API では取れない（履歴 API を引いていない）。**「2005 年に誰が gérant だったか」は本書では確定していない。**
> ⚠️ ③ 🏛 INAO の cahier des charges は **2011-10-26 décret n° 2011-1393 で homologué された版**である。`CDX-119`: **2005/2006 収穫を支配したのはこの版ではなく、1937-07-31 décret 系の旧法**である。本書は**版に依存しない条項（アペラシオン名・単一 lieudit・品種・commune）だけ**を 2005/2006 に当て、収量・糖度は**現行版の値として明示して**引く。
> ⚠️ ④ 🏛 HVE は **陽性対照が 1 度落ちた**（`LEFLAIVE` 0 行）。対照を取り直して（`www.louisjadot.com` を持つ `SAS T.P.A.` が実在、Gevrey-Chambertin commune 5 軒が実在）はじめて不在を報告している（`CDX-111`）。

---

## Identity

### 🏛 法人 —— 5 法人が 1 つの住所に積み上がっている

🏛 `recherche-entreprises.api.gouv.fr`（すべて 2026-08-08 取得。**NAF による事前絞り込みはしていない**）。

| # | 🏛 SIREN | 登記名 | 法形態 / NAF | 所在 | 状態 / 設立 / 終了 |
|---|---|---|---|---|---|
| ① | **304408164** | **ALAIN BURGUET** | **1000（個人事業主 EI）／ `01.1G` ブドウ栽培（旧コード）** | **18 RUE DE L'EGLISE 21220 GEVREY-CHAMBERTIN** | 🔴 **état C ／ 事業所 `date_creation 1986-06-24` ／ `date_fermeture` 🔴 **2004-12-31** ／ 法人閉鎖 2010-07-31** |
| ② | **394303770** | 🔴 **SARL DU DOMAINE ALAIN BURGUET** | **5499（SARL）／ 🔴 `46.34Z` 飲料卸** | 同上 | **état A ／ `1994-03-01`** |
| ③ | **397545609** | **SCI ALAIN BURGUET** | **6540（SCI）／ `68.20B` 不動産賃貸** | 同上 | **état A ／ `1994-06-01`** |
| ④ | **482595501** | 🔴 **DOMAINE ALAIN BURGUET** | **6597（EARL）／ `01.21Z` ブドウ栽培** | 同上 | 🔴 **état A ／ `date_creation` 🔴 **2005-01-01**** |
| ⑤ | **794528281** | **JLB** | **5710（SAS）／ `64.20Z` 持株会社** | 同上 | **état A ／ `2013-06-24`** |

🔴🔴 **① と ④ の継ぎ目は 2005 収穫の真上に落ちている（`CDX-129` の 3 度目の実例）。** 🏛 個人事業主 `ALAIN BURGUET` の事業所は **2004-12-31 に閉鎖**され、🏛 EARL `DOMAINE ALAIN BURGUET` は **2005-01-01 に設立**されている。**1 日の隙間もない移行**である。
🔴 **したがって「2005 年産を造った法人」と「2004 年産を造った法人」は登記上の別法人である。** ⚠️ **ただし登記は「誰が瓶に名前を刷ったか」を語らない。** → §Canonical Conflict ①

🏛 **役員（`dirigeants`。すべて現在時点の登記）:**

| 法人 | 🏛 役員 |
|---|---|
| ① ALAIN BURGUET（EI） | **`BURGUET ALAIN`（生年欄 null）** |
| ② SARL DU DOMAINE…（`46.34Z`） | 🔴 **`BURGUET JEAN-LUC`（生年 `1975-10`）＝ `Gérant`** |
| ③ SCI ALAIN BURGUET | 🔴 **`BURGUET ALAIN CLAUDE GILBERT MARIE`（生年 `1950-02`）＝ `Associé indéfiniment responsable`／`BURGUET JEAN-LUC PAUL YVON`（`1975-10`）＝ `Gérant`／`SARL DU DOMAINE ALAIN BURGUET`（法人）＝ `Associé`** |
| ④ DOMAINE ALAIN BURGUET（EARL） | 🔴 **`BURGUET JEAN-LUC PAUL YVON`（`1975-10`）＝ `Gérant et associé indéfiniment responsable`／`JLB`（法人 SAS）＝ `Associé indéfiniment responsable`** |
| ⑤ JLB（SAS） | **`BURGUET JEAN-LUC PAUL YVON`（`1975-10`）＝ `Président de SAS`** |

🔴🔴 **メニュー表記の 2 人のうち、🏛 登記に現れるのは Jean-Luc だけである。** 🏛 `q=eric burguet` を Côte-d'Or（`departement=21`）で引くと **`total_results` 実測 0**（陽性対照 `q=leflaive` は全国 116 件、陰性対照 `q=zzzqqxnonexistent` は 0 件。両対照とも期待どおり）。
🔴 **すなわち `Éric Burguet` は、少なくとも現在の Côte-d'Or の企業登記において、いかなる法人の役員としても現れない。** ⚠️ **これは「Éric が存在しない」ことでも「関与していない」ことでもない。**登記に載るのは gérant / associé indéfiniment responsable であって、被用者や有限責任社員は載らない。**「未取得」であって「未登録」ではない。**
🔴 **Jean-Luc の名は `JEAN-LUC PAUL YVON`。第 3 名 `YVON` は下記②の祖父の名と一致する。**

### ⚠️ 同姓の別枝 —— **Gevrey-Chambertin 村内にもう 1 本の Burguet 家系がある**（`CDX-43`）

🏛 `q=burguet&departement=21` の実測 `total_results` **11**。うち別住所の 3 法人:

| 🏛 SIREN | 登記名 | NAF | 住所 | 状態 |
|---|---|---|---|---|
| **778221408** | **YVON BURGUET** | `01.1G` | 🔴 **31 RUE DE LA CROIX DES CHAMPS 21220 GEVREY-CHAMBERTIN** | **état C ／ `date_fermeture` 🔴 `1991-01-30`** |
| **379682107** | **GILLES BURGUET** | `01.21Z` | **同 31 RUE DE LA CROIX DES CHAMPS** | **état C ／ 1990-01-01 → 2016-09-30** |
| **439143660** | **SCI AUX CORVEES** | `68.20B` | **同 31 RUE DE LA CROIX DES CHAMPS** | **état A ／ 2001-08-23 ／ Gérant `BURGUET GILLES`（`1947-04`）** |
| **809008394** | **NICOLAS BURGUET** | 🔴 `46.34Z` | 🔴 **ZA LA NOUROY 21220 GEVREY-CHAMBERTIN** | **état A ／ 2015-01-01 ／ Gérant `BURGUET NICOLAS MARCEL ALFRED`（`1976-05`）** |

🔴🔴 **`YVON BURGUET`（`01.1G`、21220 Gevrey）の登記終了日 `1991-01-30` は、✅ 造り手が自サイトに書く「En 1991, Yvon son père décède, Alain hérite 1,5 hectares」と**独立に一致する**。** ✅ 造り手の物語と 🏛 登記が、互いを知らないまま同じ年を指している。**本書で最も硬い年代確認である。**
⚠️ **31 rue de la Croix des Champs の Gilles Burguet（1947 年生）は Alain（1950 年生）と近い世代の同姓であり、📄 archive では `vins-bourgogne.fr` の**別フィシュ**（`burguet-gilles-gevrey-chambertin-21220`、2011 / 2012 / 2016 に捕捉）を持っていた。** 🔴 **`CDX-103` の罠がここに実在する。`burguet` + `gevrey` だけで探索すると、2011–2016 の archive では Gilles の方しか出てこない。** 帰属はキュヴェ名（`Mes Favorites` / `Symphonie`）と住所（`18 rue de l'Église`）で決めること。**ドメイン文字列でも姓でも決めない。**
⚠️ **`NICOLAS BURGUET`（1976 年生、`46.34Z`、2015 年設立、別住所）も混同源である。**本書はこの人物と当家の血縁関係を確認していない。
⚠️ 🏛 **HVE annuaire に `SCEV CHAMPAGNE BURGUET`（02310 Crouttes-sur-Marne, Aisne）が実在する。**シャンパーニュの完全な別家。

### Canonical Name / Aliases

| 層 | 表記 |
|---|---|
| **OBP メニュー（verbatim）** | `Jean-Luc & Eric Burguet` |
| ✅ **造り手のサイト表題・footer** | **`Domaine Alain Burguet`**（`(c) 2025 Domaine Alain Burguet`） |
| ✅ **造り手の本文（1 箇所だけ揺れる）** | ⚠️ **`L'histoire du domaine **Jean-Luc Burguet** est un exemple de la transmission familiale viticole`** |
| 🏢 **BIVB** | **`Domaine Burguet Alain`**（分類 **`Négociant`**） |
| 🏛 **登記（現行の栽培法人）** | **`DOMAINE ALAIN BURGUET`（EARL）** |
| 🏛 **登記（サイト発行者・卸法人）** | **`SARL DU DOMAINE ALAIN BURGUET`** |
| 🔍 **canonical（既存 2 レコード）** | **`Alain Burguet`** |

🔴 **`Jean-Luc & Éric Burguet` という文字列を、この 6 層のどれもそのままには持っていない。** ✅ **造り手自身は 2 人の名を「1999 年に加わった Alain の息子たち」として本文で明示するが、それを瓶やドメーヌの名としては使っていない。** → §Canonical Conflict ①

---

## Overview

✅ Gevrey-Chambertin 村、教会通り 18 番地。**Alain Burguet が 1974 年に、他人の畑の世話を引き受けるところから始めた家である。** ✅ 造り手自身の言葉では「畑を持たない者が、少しずつ小さな区画を買い足して」出来た蔵で、村名 Gevrey-Chambertin の 2 つのキュヴェ —— `Symphonie` と、古樹の `Mes Favorites` —— が長く看板だった。🏢 BIVB フィシュも今なお「主に Gevrey-Chambertin village を、`Symphonie` と `Mes Favorites`（vieilles vignes）の 2 キュヴェで造る」と書く。

✅ **1999 年に息子 Jean-Luc と Éric が加わり、2011 年に Alain が引退して兄弟に譲った。2023 年から Jean-Luc が単独で経営を引き継ぎ、現在 9.85 ha。** OBP メニューの `Jean-Luc & Eric Burguet` という表記は、**この兄弟 2 人がドメーヌの現役だった時期の呼称に対応している可能性が高い**が、⚠️ **2005/2006 のラベルにこの文字列が実際に刷られていたかは、本 run では確認できていない（ラベル現物・COLA とも未取得）。**

🔴 **本書が扱う 2 本は、この蔵の「看板」ではない。** ✅ 造り手の現行ワインリスト 6 品目に Chambertin-Clos de Bèze は無く、🏢 BIVB の申告アペラシオン一覧にだけ在る。**Grand Cru の Clos de Bèze は、この家にとって village の Gevrey とは性格の違う 1 本である。**

---

## History

| 年 | 出来事 | 層 |
|---|---|---|
| **1974** | ✅ **`Alain Burguet a posé les premières pierres du domaine en aidant les propriétaires de vignobles plus âgés à entretenir leurs vignes.`** 村の年長の所有者の畑を手伝うところから始め、少しずつ小区画を買い足した | ✅ |
| **1970 年代** | ✅ **`l'un des premiers viticulteurs du village à réintroduire le labour de ses vignobles et à permettre à l'herbe de les recouvrir`** —— 村で最初期に耕起と草生を戻した 1 人 | ✅ |
| **1980 年代〜** | ✅ **`agriculture intégrée, combinant des méthodes biodynamiques et biologiques, tout en ayant recours, en cas de force majeure, à des traitements de synthèse`** | ✅ |
| **1986-06-24** | 🏛 個人事業主 `ALAIN BURGUET` の事業所登記 | 🏛 |
| **1991** | ✅ **`En 1991, Yvon son père décède, Alain hérite 1,5 hectares.`** ／ 🏛 `YVON BURGUET`（21220 Gevrey, `01.1G`）の登記終了 **`1991-01-30`** —— **2 層が独立に一致** | ✅ 🏛 |
| **1994-03-01** | 🏛 **`SARL DU DOMAINE ALAIN BURGUET`（`46.34Z` 飲料卸）設立** = **négoce の器がこの時点で在る** | 🏛 |
| **1994-06-01** | 🏛 `SCI ALAIN BURGUET`（`68.20B`）設立 = 土地保有の器 | 🏛 |
| **1999** | 🔴 ✅ **`En 1999, les fils d'Alain, Jean-Luc et Éric, rejoignent l'aventure familiale.`** | ✅ |
| **2004** | ✅ **`Achat de raisins sur 31,5 ares depuis 2004`**（Vosne-Romanée 1er Cru `Les Rouges du Dessus`）= **買い葡萄の実践がこの年から始まっている** | ✅ |
| 🔴 **2004-12-31 → 2005-01-01** | 🏛 **個人事業主 `ALAIN BURGUET` 閉鎖 → EARL `DOMAINE ALAIN BURGUET` 設立。OBP の 2005 収穫はこの継ぎ目の真上** | 🏛 |
| **2011** | ✅ **`En 2011, après avoir transmis les rênes à ses enfants, Alain se retire, laissant la fratrie poursuivre l'œuvre familiale.`** —— **兄弟 2 人体制の始点** | ✅ |
| **2013-06-24** | 🏛 持株 SAS `JLB` 設立（Président = Jean-Luc） | 🏛 |
| **2016-09-21** | 🏛 AFNIC に `domainealainburguet.fr` 登録。📄 **ただし 2018・2022 の捕捉はいずれも Gandi パーキング頁** | 🏛 📄 |
| **2023** | ✅ **`En 2023, il reprend la gestion du domaine, qui s'étend sur 9,85 hectares`** —— **Jean-Luc 単独へ** | ✅ |
| **2025–2026** | ✅ Wix の現行サイト公開（footer `(c) 2025`）／📄 2026-04-19 に全 13 頁が archive 捕捉 | ✅ 📄 |

🔴 **2005 / 2006 に関する記述はこの表に 1 行も無い。** ✅ 造り手の年表は 1999 の次が 2011 へ飛ぶ。**兄弟が「加わっていた」が「まだ譲られていない」6 年間の真ん中に、OBP の 2 本が落ちている。** → §Open Questions 2

---

## Location

🏛 **AOC `Chambertin-Clos de Bèze`** —— 本書が拠った一次資料は **BO-Agri 掲載の cahier des charges（décret n° 2011-1393 du 26 octobre 2011、JORF du 29 octobre 2011）**。
⚠️ **`D-2026-08-08-03` の手順どおり本文で AOC 名を読んだ。取得した PDF（28 頁・md5 `7ade5c9d7b50527c2fada0b31e836a3d`）は複数 AOC を束ねた官報であり、`pdftotext -layout` 実測 9,577 行のうち先頭は `CLAIRETTE DU LANGUEDOC` である。当該章は 2828 行目から始まる `Cahier des charges de l'appellation d'origine contrôlée « CHAMBERTIN-CLOS DE BEZE »`。**`file` を信じて先頭を読んでいたら別 AOC を引用していた。**

🔴 **法定表記は « Chambertin-Clos de Bèze »。ハイフンは `Chambertin` の直後に 1 つだけで、`Clos de Bèze` は繋がない。**
⚠️ **OBP メニューは `Chambertin-Clos-de-Bèze` と**ハイフン 2 つ**で刷る。法令表記ではない。** ⚠️ **canonical 側は `Chambertin-Clos de Bèze`（Burguet 2 件、法令一致）と `Chambertin Clos de Bèze`（`rousseau-clos-de-beze`、ハイフン 0）で**内部で割れている**。** → §Canonical Conflict ③

🏛 **cahier des charges 本文（逐語）:**
- 🔴 **`Les parcelles délimitées pour la récolte des raisins sont situées dans le seul lieudit « Clos de Bèze ».`** —— **単一 lieu-dit。区画は 1 つの囲いの中にしか無い。**
- **`La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Gevrey-Chambertin dans le département de la Côte-d'Or.`**
- **`Le nom de l'appellation d'origine contrôlée peut être suivi de la mention « grand cru ».`** → 🔴 **OBP が `Grand Cru` を刷るのは法令上正しい。**
- **`L'appellation d'origine contrôlée « Chambertin-Clos de Bèze » est réservée aux vins tranquilles rouges.`**
- **区画確定: `l'aire parcellaire de production telle qu'approuvée par l'Institut national de l'origine et de la qualité lors de la séance du comité national compétent des 17 et 18 mai 1984.`**
- **`Le vignoble couvre, en 2009, une superficie de près de 15 hectares, pour une production annuelle moyenne de 500 hectolitres.`** 🔴 **AOC 全体で 15 ha しかない。**

🏛 **栽培・収量（⚠️ 2011 年版の値。2005/2006 収穫を支配した値ではない）:**
- 植密度 **最低 9,000 pieds/ha**、畝間 ≤1.25 m、株間 ≥0.50 m
- 剪定 **8 yeux francs/pied 上限**（cordon de Royat 等の短梢、または Guyot simple）
- **charge maximale moyenne à la parcelle 8,000 kg/ha** ／ 欠株上限 20 % ／ **灌漑禁止**
- **糖度 最低 198 g/L**、**自然アルコール最低 11.5 %**
- 🔴 **rendement **42 hL/ha** ／ rendement butoir **49 hL/ha**** —— Grand Cru らしい低さ
- 品種: **主要 pinot noir N**、補助 chardonnay B / pinot blanc B / pinot gris G（畑内混植のみ、区画あたり合計 15 % まで）

🏛 **歴史（cahier des charges の「facteurs humains」章。三次資料ではなく法令本文である）:**
- **`Le « Clos de Bèze » est connu dès le VIIème siècle. Il appartient alors à l'abbaye de Bèze`** → 12 世紀に Chapitre de Langres へ
- **1730 年以降、Gevrey に来た négociant `JOBERT` が畑の経営を集め、ついに単独所有者となり、自分の名に好みの cru の名を足して `JOBERT DE CHAMBERTIN` を名乗った。1789 年の革命で没収・競売・分割。**
- **1931 年の判決が `Clos de Bèze-Chambertin` を、1932 年の判決が `Chambertin-Clos de Bèze` または `Chambertin` の名での販売を認めた。AOC は 1937 年の décret で認められた。**
- 🔴 **`Le « Clos de Bèze » est le premier « cru » de Bourgogne apparu dans l'histoire.`** —— **ブルゴーニュで史上最初に現れた cru である、と法令自身が書いている。**
- 🏛 **`Chambertin-Clos de Bèze` の名で申告された葡萄は `Chambertin` として名乗ることもできる**（1932 年判決由来。🏛 AOC `Gevrey-Chambertin` の cahier des charges も、Clos de Bèze を含む 9 つの Grand Cru が `Gevrey-Chambertin premier cru`（climat 名なし）を名乗り得ると規定する）。→ **Staff Notes ⚠️ ③**

✅ **蔵の所在**（2026-08-08 実測）: `18 Rue de l'Église, 21220 Gevrey-Chambertin` ／ 🏢 BIVB の GPS `47.22648, 4.96786` ／ 🏛 登記の座標 `47.226620556, 4.9677964081`（**3 層一致**）。

---

## Farming

🔴🔴 **本節には、本 run で最も価値のある実測がある —— 造り手の自己申告が 📄 archive 上で 1 度書き換わっている。**

| 取得日 | 層 | 文言（逐語） |
|---|---|---|
| 📄 **2021-10-16** | 🏢 BIVB（archive） | 🔴 **`Nous conduisons la vigne **en bio** sans l'utilisation de désherbants, nos sols sont labourés.`** |
| 📄 **2022-11-28** | 🏢 BIVB（archive） | 🔴 **`Nous conduisons la vigne **lutte raisonnée** sans désherbants, nos sols sont labourés.`** |
| 📄 **2025-01-25** | 🏢 BIVB（archive） | **同上（`lutte raisonnée`）** |
| ✅ **2026-08-08** | 🏢 BIVB（live・EN） | ⚠️ **`The vineyard is managed without weedkillers and the soil is ploughed.`** —— **英訳では `lutte raisonnée` も `bio` も消えている** |

🔴 **2021 年 10 月から 2022 年 11 月のあいだに、「en bio」という自己申告が「lutte raisonnée」に差し替えられた。** これは第三者の書き換えではなく、🏢 BIVB のフィシュが「Vous êtes le propriétaire de cet établissement ?」で事業者本人に編集させる欄である。

🏛 **Agence Bio opendata の実測（`opendata.agencebio.org/api/gouv/operateurs/`、2026-08-08）:**

| クエリ | `nbTotal` |
|---|---|
| **陽性対照 `?nom=leflaive`** | ✅ **4**（`SCE DOMAINE LEFLAIVE` 他）—— **経路は生きている** |
| `?siret=39430377000017`（SARL 卸） | **0** |
| `?siret=48259550100016`（EARL 栽培） | **0** |
| `?siret=39754560900018`（SCI） | **0** |
| `?siret=79452828100015`（JLB） | **0** |
| `?siret=30440816400024`（旧 EI Alain Burguet） | **0** |
| `?nom=burguet` | **0** |

🔴 **5 つの SIRET と名前検索の全部で 0 件。陽性対照は 4 件返る。** ⚠️ **これは「有機認証の記録が取得できなかった」であって「有機的な栽培をしていない」ではない**（`CDX-123`）。⚠️ **ただし `datePremierEngagement` を持つ操作者が 1 人も返らない以上、`en bio` は**認証を伴う主張ではなかった**と読むのが素直である。そして 🔴 **その主張は造り手自身によって撤回されている。**

🏛 **HVE 公式 annuaire**（`static.data.gouv.fr` の `annuaire-des-exploitations-hve-juin-2025.csv`、md5 `19eb9c2c48978f71f08eee0b1898e5ae`、3,240,226 B）:
- ⚠️ **`CDX-98` 遵守: `csv.reader`（Python 標準 `csv` モジュール、`delimiter=';'`）で読んだ。実測 25,330 行。`grep` は使っていない。`CDX-78` の再現を避けるため、UTF-8 デコードが `position 43` の `0xE9` で落ちることを確認したうえで latin-1 で明示デコードした。**
- **`BURGUET` を含む行 2 件 —— どちらも当家ではない**（`SCEV CHAMPAGNE BURGUET` @ Aisne ／ `KAMMERER LOIC YANNICK` の住所文字列 `Le Burguet` @ Haute-Vienne）。
- ⚠️ **陽性対照の取り直し（`CDX-111`）**: 最初に置いた `LEFLAIVE` は **0 行**で落ちた。**登録簿が生きていることを、`www.louisjadot.com` を Site internet 欄に持つ `SAS T.P.A.`（21200 Beaune）と、`GEVREY-CHAMBERTIN` commune の 5 軒（`SAS DOMAINE GALLOIS` / `SCEV DOMAINE HUMBERT` / `SAS SYLVIE ESMONIN` / `EARL DOMAINE MARCHAND FRÈRES` / `EARL DOMAINE TRAPET-ROCHELANDET`）で確認してから不在を報告している。**
- 🔴 **すなわち: 同じ村の 5 軒は載っているが Burguet は載っていない。** ⚠️ **HVE は opt-out の任意登録簿であり、不在に signal は無い**（`CDX-123`）。

✅ **造り手が現に書いている栽培（2026-08-08 実測）:**
- **`Alain Burguet fut l'un des premiers viticulteurs du village à réintroduire le labour de ses vignobles et à permettre à l'herbe de les recouvrir dès les années 1970.`**
- **`Depuis les années 1980, le domaine a adopté une agriculture intégrée, combinant des méthodes biodynamiques et biologiques, tout en ayant recours, en cas de force majeure, à des traitements de synthèse.`**
- **`Culture proche des cycles biologiques et lunaire`** ／ **`Rendements limités pour garantir une maturité optimale`** ／ **`Patrimoine de vieilles vignes`**
- **`Mon père, Alain Burguet, a initié une viticulture responsable, raisonnée et de bon sens, que je perpétue.`**（Jean-Luc の一人称）

🔴 **3 層が一貫している唯一の点は「除草剤を使わず耕す」である。** 🏢 BIVB（2021 も 2022 も 2026 も）・✅ 自サイト（1970 年代からの labour）・**認証は無い**。**客に言えるのはここまでで、それ以上は言えない。** → §Staff Notes ⚠️ ①

---

## Winemaking

✅ **すべて造り手自身の現行記載**（`/vinification` および各キュヴェ頁、2026-08-08 実測）。⚠️ **2005/2006 収穫にこれを当ててはならない。** 2011 年に Alain が引退し 2023 年に Jean-Luc が単独になった後の記述である。

- **収穫日は `fixée 100 jours à l'avance au moment de la floraison de la vigne`**（開花時に 100 日先を決める）。**`Nous optons pour des vendanges plus tardives afin d'obtenir une maturité optimale`**
- 🔴 **選果は 3 段階**: ① 畑で房を選ぶ ② **4 m の振動選果台で 5 人が房のまま選る** ③ **égreneur（除梗粒選機）で 100 % 除梗し、健全な果粒だけを残す**。**`Nous mettons en cuve les baies entières pour éviter de produire du jus grâce à un convoyeur.`**（コンベアで果粒を潰さず槽へ）
- **`Macération et fermentation naturelle (sans levure, ni enzyme, ni acide tartrique)`** ／ **`sans contrôle de température`** ／ **`cuvaisons longues (de trois à quatre semaines)`** ／ 日々の remontage と pigeage
- 🔴 **`décuvage traditionnel, sans écarter le jus de presse : il est intégré au jus de goutte`**（プレスジュースを捨てずフリーランに戻す）
- **樽熟 `16 à 22 mois`・`deux hivers en fûts`・`sur lies, sans soutirage`・樽は静置**
- 🔴 **`Nous suivons le calendrier lunaire pour organiser le soutirage ainsi que la mise en bouteilles, effectués par gravité et sans filtration.`**
- **`Nous utilisons des doses minimes de SO2`**（各キュヴェ頁で反復）
- ⚠️ **`sans collage ni filtration`** —— 🏢 BIVB フィシュも 2021 年から一貫して **`Nous ne filtrons pas les vins.`** と書く。**無濾過は 2 層で一致する数少ない項目。**

⚠️ **樽熟期間が 2 層で食い違う。** 🏢 BIVB は **`12 à 18 mois`**（2021・2022・2026 とも）、✅ 自サイトは **`16 à 22 mois`**。**どちらかに丸めていない。** → §Open Questions 3

---

## Style

✅ 造り手の自己記述: **`Souvent décrits comme élégants, complexes et bien structurés ; nos vins ont considérablement évolué ces dernières années. Nous sommes de grands admirateurs de la pureté aromatique, de la fraîcheur et de la précision.`**
🔴 **`ont considérablement évolué ces dernières années` は造り手自身が書いた「昔と今は違う」という宣言である。2005/2006 の瓶に現行スタイルの説明を当てられない根拠が、造り手の側にある。**

🏛 **AOC `Chambertin-Clos de Bèze` の法定官能記述**（cahier des charges 本文。三次評価ではない）:
> **`Les vins sont d'un rouge intense et profond et peuvent présenter des reflets violets dans leur jeunesse. Les notes aromatiques qui dominent au nez, rappellent généralement les fruits rouges (framboise, groseille), les fruits noirs (cassis), et elles se mêlent souvent à notes florales (rose, violette), de sous-bois, de réglisse ou d'épices. En bouche, la concentration apporte une sensation de puissance, d'équilibre et d'harmonie. […] Ils se caractérisent par une très grande longévité.`**

⚠️ **第三者（評論・小売）のテイスティング評価は本書に 1 件も採っていない**（ブリーフ §1-4）。**2005/2006 の当該ボトルの官能情報は 0 である。**

---

## Important Cuvées

### 🔴 OBP 行との紐付け

| OBP row_id | メニュー表記 | ✅ 造り手のリストに在るか | 🏢 BIVB 申告一覧に在るか | 🔍 canonical | 判定 |
|---|---|---|---|---|---|
| `obp-beverage-2026-08:27fc5c2455`（2005 / $1,400） | `Chambertin-Clos-de-Bèze Grand Cru` | 🔴 **無い**（全 13 頁 grep で 0 ヒット） | ✅ **有る**（`CHAMBERTIN-CLOS DE BEZE (vin rouge)`） | 🔴 **`burguet-clos-de-beze-2005` が `producer: "Alain Burguet"` で実在** | ❓ **瓶詰め主体・ラベル文字列とも未確定** |
| `obp-beverage-2026-08:d2b7001157`（2006 / $1,000） | 同上 | 🔴 **無い** | ✅ **有る** | 🔴 **`burguet-clos-de-beze-2006` が同上** | ❓ **同上** |

🔍 **`research/store/t-01/shells.json`（実測 1,047 shell）にこの 2 本は 4 つの shell として正しく階層化されている**: `rs:pro:309bec159435af70`（producer）→ `rs:pro:62cf5485948b6eff`（product）→ `rs:rel:31be0cbe9404f9d3`（2005）／ `rs:rel:4507d5d283d38eea`（2006）。**全て `status: research_pending` / `canonical: {}` / `verification_status: unverified`。重複ではない。**
🔍 **`research/out/t-01/mapping.json` に `burguet` は 0 ヒット。** マッピングは未生成。

### ✅ 造り手の現行キュヴェ（実測 6 品目・すべて 100 % Pinot Noir）

| キュヴェ | 格 | 面積 | 平均樹齢 | 熟成 | 特記 |
|---|---|---|---|---|---|
| **Les Pince Vin** | Bourgogne | **1.60 ha** | 45 年 | 16–18 か月・**新樽 0 %** | Gevrey と Brochon の **5 climat**（Les Pince Vin / Vigne Blanche / Grands Champs / Genevrière / Pressonier） |
| 🔴 **Mes Favorites** *(Vieilles Vignes)* | Gevrey-Chambertin | **4 ha** | 🔴 **75 年** | 18 か月・新樽 30–50 % | 🔴 **`La Cuvée Signature du Domaine`**。Gevrey と Brochon の **13 climat**（En Reniard / Les Corvées / Jouise / Champerrier ほか）。**コンクリート槽** |
| **Symphonie** | Gevrey-Chambertin | **3.15 ha** | 50 年 | 16–18 か月・新樽 20–40 % | Combe de Lavaux の扇状地。**コンクリート槽** |
| **Les Champeaux** | Gevrey-Chambertin **1er Cru** | 🔴 **18 ares・900 本** | 37 年 | 18 か月・新樽 33 % | 東向き斜面 **標高 335 m**・表土が薄く母岩が近い |
| **Lavaux Saint-Jacques** | Gevrey-Chambertin **1er Cru** | 🔴 **9.21 ares** | **65 年** | 16–18 か月・**新樽 50 %** | Bathonien の石灰質＋`Ostrea Acuminata` を含むマルヌ |
| **Les Rouges du Dessus** | Vosne-Romanée **1er Cru** | 🔴 **31.5 ares** | 50 年 | 16–18 か月・新樽 35–50 % | 🔴 **`Achat de raisins sur 31,5 ares depuis 2004`** ＝ **買い葡萄。Echezeaux Grand Cru の上手、標高 300 m** |

🔴🔴 **`Les Rouges du Dessus` の一行が本件の鍵の 1 つである。** ✅ **造り手自身が「2004 年から買い葡萄で造っている」と書いている。** 🏢 **BIVB フィシュも `Nous produisons aussi du Vosne Romanée, Vosne 1er Cru, Meusault (négoce).` と 2021 年から一貫して書く。** 🏛 **négoce 法人は 1994 年から在る。**
🔴 **したがって「2005/2006 の Clos-de-Bèze が買い葡萄／買いワインだった」という筋は、この家の実務として**あり得た**。** ⚠️ **しかし「あり得た」と「そうだった」は違う。本書はここを ❓ のまま残す。**（🔒 Akio 指示。`CDX-130` は記録のみ。）

⚠️ **🏢 BIVB の申告一覧には ✅ 現行サイトに無い appellation が 3 つ載る: `MEURSAULT (vin blanc)` / `VOSNE-ROMANEE (vin rouge)` / `CHAMBERTIN-CLOS DE BEZE (vin rouge)`。**（`GEVREY-CHAMBERTIN 1ER CRU - Champeaux` `- Lavaut Saint-Jacques`、`VOSNE-ROMANEE 1ER CRU - Les Rouges`、`BOURGOGNE`、`GEVREY-CHAMBERTIN` は両層に在る。）
⚠️ **🏢 BIVB の綴りは `Lavaut Saint-Jacques`、✅ 造り手は `Lavaux St Jacques`。同一 climat の 2 表記。**

---

## Staff Notes

### 芯 3 点

**① この家は「畑を持たずに始めた人」の家である。**
✅ Alain Burguet は 1974 年に、村の年長の栽培者の畑の手入れを引き受けるところから始めた。相続で受け取ったのは 1991 年に父 Yvon が亡くなったときの **1.5 ha** だけで、残りは少しずつ買い足したものである。🔴 **これは 🏛 登記（`YVON BURGUET` の 1991-01-30 登記終了）が独立に裏づけている、本書で最も硬い事実の 1 つ。** 看板は Grand Cru ではなく **村名 Gevrey の古樹キュヴェ `Mes Favorites`（平均樹齢 75 年・4 ha・13 climat のアッサンブラージュ）** である。

**② メニューの `Jean-Luc & Eric Burguet` は「兄弟 2 人の時代」を指す名前である。**
✅ 造り手自身が書く: **1999 年に Alain の息子 Jean-Luc と Éric が加わり、2011 年に Alain が引退して兄弟に譲り、2023 年から Jean-Luc が単独で引き継いだ。** 🏛 現在の登記で 5 法人すべての役員に立つのは **Jean-Luc（1975 年 10 月生）だけ**で、Éric は Côte-d'Or の企業登記に現れない（陽性・陰性対照つきで実測）。**「今の蔵の名は `Domaine Alain Burguet`、動かしているのは Jean-Luc」と言えばよい。**

**③ Clos de Bèze は「ブルゴーニュで史上最初に現れた cru」で、AOC 全体が 15 ha しかない。**
🏛 cahier des charges 本文が **`Le « Clos de Bèze » est le premier « cru » de Bourgogne apparu dans l'histoire`** と書き、**7 世紀の Bèze 修道院所有**に遡り、**区画は `le seul lieudit « Clos de Bèze »` の中だけ**、**2009 年時点で約 15 ha・年産平均 500 hL**、**収量 42 hL/ha（butoir 49）**。$1,400 / $1,000 という値付けの背景はここにある。

### ⚠️ 言ってはいけないことリスト

⚠️ **① 「ビオ（有機）です」と言ってはならない。**
🏛 Agence Bio に **5 SIRET すべてと名前検索で 0 件**（陽性対照は 4 件返る）。🏛 HVE annuaire にも無い（同村 5 軒は載っている）。🔴 **さらに、🏢 BIVB のフィシュにあった `en bio` という自己申告は、2021 年 10 月から 2022 年 11 月のあいだに造り手自身の手で `lutte raisonnée` に書き換えられている。** 言ってよいのは **「除草剤を使わず、土を耕している」「1970 年代から耕起と草生を戻した先駆者の 1 人だと本人が言っている」**まで。**認証の話は出さない。**

⚠️ **② 「2005/2006 も同じ造りです」と言ってはならない。**
✅ 現行サイトの醸造記述（100 % 除梗・3 段選果・égreneur・16–22 か月・月齢に合わせた無濾過瓶詰め）は **2023 年に Jean-Luc が単独で引き継いだ後の記述**である。✅ 造り手自身が **`nos vins ont considérablement évolué ces dernières années`** と書いている。**2005/2006 の造りは本書では未取得。**

⚠️ **③ 「Chambertin と同じものです」とも「まったく別物です」とも言い切らない。**
🏛 1932 年の判決以来、**Clos de Bèze の葡萄は `Chambertin` として名乗ることもできる**（逆は不可）。🏛 Gevrey-Chambertin の cahier des charges は Clos de Bèze を含む 9 Grand Cru が `Gevrey-Chambertin premier cru`（climat 名なし）に降りることも認める。**「法的には Chambertin を名乗る権利も持つ、歴史的にはより古い囲い」**という言い方に留める。

⚠️ **④ 「ドメーヌ元詰めです」と言ってはならない。**
🏢 BIVB はこの事業者を **`Négociant`** に分類し、✅ 造り手の法務表示（mentions légales）が挙げる発行主体は **`SARL DU DOMAINE ALAIN BURGUET`（🏛 NAF `46.34Z` 飲料卸）**である。✅ 造り手は買い葡萄のキュヴェ（`Les Rouges du Dessus`、2004 年から）を明示し、🏢 BIVB も `Vosne Romanée, Vosne 1er Cru, Meursault (négoce)` と書く。🔴 **そして Clos de Bèze は ✅ 造り手の自社キュヴェ一覧に載っていない。** **「この蔵は自社畑と買い葡萄の両方を扱う。この 1 本がどちらかは確認が取れていない」と言う。**

⚠️ **⑤ 同姓を混同しない。**
🏛 Gevrey-Chambertin 村内に **`31 rue de la Croix des Champs` の Burguet 家（Yvon → Gilles、Gilles は 1947 年生）** が別に在り、📄 2011–2016 の BIVB アーカイブにはこちらのフィシュしか無い。さらに **`NICOLAS BURGUET`（1976 年生・`46.34Z`・2015 年設立・ZA La Nouroy）**、**`SCEV CHAMPAGNE BURGUET`（Aisne 県）** も別家。**当家の識別子は `18 rue de l'Église` と `Mes Favorites` / `Symphonie`。**

⚠️ **⑥ 綴りを法令表記だと言わない。**
🏛 法定表記は **`Chambertin-Clos de Bèze`**。メニューの `Chambertin-Clos-de-Bèze` はハイフンが 1 つ多い。**客に訂正を求める話ではないが、印刷物や説明文を新規に作るときは法令表記に寄せる。**

---

## Akio's Insight

---

## Canonical Conflict

### ① `CDX-130` —— **canonical に正解が在るのに matcher が両行を落とした**

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `CDX-130`（🔒 **既に `docs/state/CODEX_TASKS.md` の「Batch 24 — pre-research documentation of `CDX-130`」節に記録済み・commit `341d825`。本書は当該ファイルを一切編集していない**） |
| **なぜ重複／取り違えに見えるか** | OBP の `Jean-Luc & Eric Burguet` を正規化すると `{jean, luc, eric, burguet}`。canonical 側は `Alain Burguet` ＝ `{alain, burguet}`。**共通トークンは `burguet` のみで、`alain` と `{jean, luc, eric}` は一族の**世代差**である。matcher はこれを別生産者と判定し、`appellation` と `vintage` が両方一致するレコードを見ずに `unresolved` / 0.0 を返した。** |
| **evidence** | 🔍 canonical 実測: `burguet-clos-de-beze-2005` / `burguet-clos-de-beze-2006`、いずれも `producer: "Alain Burguet"` / `name: "Chambertin-Clos de Bèze"` / `subregion: "Chambertin-Clos de Bèze"` / `classification: "Grand Cru"`。OBP 行の `_parts.appellation_display` は `Chambertin-Clos-de-Bèze`、`_parts.rank` は `Grand Cru`、`normalized_vintage` は `2005` / `2006`。**appellation・rank・vintage が 3 つとも一致している。** ／ intake の `evidence` 文字列は「canonical **384** 生産者に一致・別名・近似いずれも無し」— ⚠️ **384 は実測 383 の誤り（`CDX-69`）で、本件では母数表示まで誤っている。** ／ 🏛 登記: `ALAIN BURGUET`（EI・**2004-12-31** 終了）→ `DOMAINE ALAIN BURGUET`（EARL・**2005-01-01** 設立）、現 gérant は **`BURGUET JEAN-LUC PAUL YVON`（1975-10）**。✅ 造り手サイト: **`En 1999, les fils d'Alain, Jean-Luc et Éric, rejoignent l'aventure familiale`** / **`En 2011 […] Alain se retire, laissant la fratrie poursuivre l'œuvre familiale`**。 |
| **OBP への影響** | **2 行・$2,400 分が `unresolved`。** canonical 側の 2 レコードは `producer` / `name` / `vintage` / `classification` しか持たず、`description` も `tasting_note` も `obp_note` も無い**骨組みレコード**である。仮に紐付いても、**客に出せる情報は増えない。** |
| **推奨解決策（🔴 実行しない）** | ① matcher に「同一姓＋同一 appellation＋同一 vintage」で候補を落とさず**低信頼の候補として提示する**経路を設ける。② `Alain Burguet` の別名として `Domaine Alain Burguet` / `Jean-Luc Burguet` / `Jean-Luc & Éric Burguet` を検討する。⚠️ **ただし ② は「Alain 名義の瓶」と「兄弟名義の瓶」を同一視することになり、本 run はその同一性を証拠で確認できていない。alias 追加は瓶詰め主体の確定を待つべきである。** |
| **confidence** | **matcher が実在レコードを落としたこと自体 = HIGH（実測）。「両者が同一の瓶詰め者である」= UNRESOLVED（本 run では未確認）。** |

### ② `Alain Burguet` は栽培法人か卸法人か —— **canonical の `producer` 文字列は法人を指していない**

| 項目 | 内容 |
|---|---|
| **なぜ衝突に見えるか** | 🔍 canonical の `producer: "Alain Burguet"` は 🏛 **3 つの実在法人のどれとも一致しない**（`ALAIN BURGUET` EI は 2004 年末に閉鎖、`DOMAINE ALAIN BURGUET` は EARL、`SARL DU DOMAINE ALAIN BURGUET` は `46.34Z` の卸）。 |
| **evidence** | ✅ 公式サイトの mentions légales が挙げる発行主体は 🏛 SIREN `394303770`＝**卸法人**。🏢 BIVB はこの事業者を **`Négociant`** に分類。✅ 造り手は買い葡萄キュヴェを明示。🔴 **一方で Clos de Bèze は ✅ 自社キュヴェ一覧に無く 🏢 申告一覧にだけ在る。** |
| **OBP への影響** | **「domaine 瓶か négoce 瓶か」が決まらないため、Staff Notes で断定できない（⚠️ ④ に反映済み）。** |
| **推奨解決策（🔴 実行しない）** | canonical の生産者エンティティに `legal_entity`（SIREN）と `bottling_type`（domaine / négoce / unknown）を持たせ、**`unknown` を正当な値として認める**。⚠️ **本 run のような「機関は Négociant と言い、造り手は自社畑の物語を書く」ケースはブルゴーニュでは常態である。** |
| **confidence** | **MEDIUM（各層の記載は実測。統合解釈は未確定）。** |

### ③ 🔍 canonical 内部の綴り揺れ

| 項目 | 内容 |
|---|---|
| **evidence** | 🔍 `burguet-clos-de-beze-2005` / `-2006` は **`Chambertin-Clos de Bèze`**（🏛 法令一致）。🔍 `rousseau-clos-de-beze` は **`Chambertin Clos de Bèze`**（ハイフン 0、法令不一致）。OBP メニューは **`Chambertin-Clos-de-Bèze`**（ハイフン 2）。**同一 AOC が 3 通りに書かれている。** |
| **OBP への影響** | **appellation 単位の集計・検索・matcher の文字列比較が、同じ Grand Cru を 3 つに割る。** |
| **推奨解決策（🔴 実行しない）** | 🏛 INAO の法定表記 **`Chambertin-Clos de Bèze`** を appellation の正規形とし、他 2 形を表示別名にする。 |
| **confidence** | **HIGH（3 つとも実測）。** |

---

## Sources

**すべて 2026-08-08 取得。キャッシュ: `research/producers/_sources/jean-luc-et-eric-burguet/`（gitignore・byte 無改変）。**

### ✅ 造り手の署名層（真正性ゲート 3/3 通過）

| URL | HTTP / bytes | 備考 |
|---|---|---|
| `https://www.domainealainburguet.fr/robots.txt` | 200 / 562 B | **`User-agent: * / Allow: /`。取得は許諾されている**（`Disallow` は `*?lightbox=` のみ） |
| `https://www.domainealainburguet.fr/` | 200 / 561,230 B | |
| `…/le-domaine` | 200 / 749,946 B | 年表・価値観 |
| `…/vinification` | 200 / 576,317 B | 醸造 |
| `…/nos-vins` | 200 / 538,281 B | **キュヴェ 6 品目。Clos de Bèze は無い** |
| `…/nos-vins/{les-pince-vin, symphonie, mes-favorites, les-champeaux, lavaux-st-jacques, les-rouges-du-dessus}` | 各 200 / 538–547 KB | 面積・樹齢・新樽比率 |
| `…/mentions-légales` | 200 / 525,609 B | 🔴 **SIREN `394303770`** |
| `…/contact` `…/nous-trouver` | 200 / 546,781・506,400 B | `contact@domainealainburguet.fr` |
| `…/sitemap.xml` → `…/pages-sitemap.xml` | 200 / 254・1,501 B | **13 `<loc>` 実測** |
| **陰性対照** | — | 全 13 頁を `b[eè]ze` で grep → **0 ヒット** |

### 🏢 機関（BIVB）

| URL | HTTP / bytes / md5 | 備考 |
|---|---|---|
| `https://www.bourgogne-wines.com/robots.txt` | 200 / 696 B | フィシュ配下は `Disallow` されていない |
| `https://www.bourgogne-wines.com/sitemap.xml` | 200 / 1,387,087 B | **`<loc>` 実測 4,194。`burguet` を含むのは 2 件のみ** |
| **EN フィシュ**（`…/passionate-men-and-women/burguet-alain-gevrey-chambertin-21220,2507,9363.html?&args=…`） | 200 / 88,629 B / md5 `231b61a3aa44a179e20db916e0dc7cc6` | 🔴 **`Négociant` 分類・申告 appellation 8 件・`CHAMBERTIN-CLOS DE BEZE` を含む** |
| ⚠️ **陰性対照** | 200 / 73,564 B | 🔴 **ID を推測した URL（`,2515,9269`）は HTTP 200 を返したが、実体は `vinifying-and-ageing-wine-key-stages` へのリダイレクトだった（`CDX-106`）。sitemap から実 URL を取り直した。** |

### 📄 Internet Archive

| CDX クエリ | 結果 |
|---|---|
| `domainealainburguet.com` domain / limit 1000 | **3 URL・2025-07-11 の 1 日のみ**（562 B の JSON） |
| 🔴 `domainealainburguet.fr` domain / limit 1000 | 🔴 **38 URL・2018-08-09 → 2026-04-19** |
| `vins-bourgogne.fr` + `filter=urlkey:.*burguet.*` | **12 行**（Alain 6・Gilles 6）。**Alain の HTTP 200 は 2021-10-16 / 2021-12-05 / 2022-11-28 / 2025-01-25 の 4 件** |
| `bourgogne-wines.com/…/burguet-alain-…` prefix | **0 行**（EN 側は 1 度も捕捉されていない） |
| **陽性対照** `bourgogne-wines.com` domain / limit 5 | **200・最古 2005-05-05**（CDX 経路は生きている） |

| 復元した本文 | bytes / md5 |
|---|---|
| `…20211016082723id_/…burguet-alain-…` | 78,461 B / `1af422c02b7542987f8ba1e1fee8b371` — 🔴 **`en bio` / `contact@domainealainburguet.fr`** |
| `…20211205014155id_/…contactez-le-vigneron/burguet-alain…` | 64,636 B / `af8e9ee19919d63bfdf48e6fe9dc3704` |
| `…20221128111432id_/…burguet-alain-…` | 97,050 B / `6045a6f017e36ea9654eccfea891b617` — 🔴 **`lutte raisonnée` に変化** |
| `…20250125153054id_/…burguet-alain-…` | 89,911 B / `6adf938b973a800e0f1020cacf565cb1` |
| `…20180809091936id_/http://domainealainburguet.fr/` | 14,364 B — **Gandi パーキング頁**（`<base href="https://v4.gandi.net">`） |
| ⚠️ **陰性対照** | **`args` を落とした URL は 2 回とも HTTP 404 / 151,427 B の archive エラー頁を返した（両者 byte 完全同一）。`CDX-106` / `CDX-86` の型。exact original URL を CDX から取り直した。** |

### 🏛 公的登記・法令

| 経路 | 結果 |
|---|---|
| `recherche-entreprises.api.gouv.fr/search?q=…` | `burguet` **614** ／ `alain burguet` **16** ／ `domaine alain burguet` **3** ／ `jean-luc burguet` **6** ／ `eric burguet` **10**（Côte-d'Or の当家は 0） ／ `burguet&departement=21` **11** ／ 🔴 **`eric burguet&departement=21` = 0** |
| **陽性対照** `q=leflaive` | **116**（`DOMAINES LEFLAIVE` ほか） |
| **陰性対照** `q=zzzqqxnonexistent` | **0** |
| SIREN 個別: `304408164` / `482595501` / `394303770` / `397545609` / `794528281` | 各 200 / 3.0–3.5 KB（`dirigeants` 込み） |
| 🏛 **INAO CDC**（BO-Agri `document_administratif-7b3c14e3-4105-489a-91a6-3e8b7ee78017/telechargement`） | **200 / 1,406,536 B / md5 `7ade5c9d7b50527c2fada0b31e836a3d` / PDF 1.6・28 頁 / `pdftotext -layout` 9,577 行。**⚠️ **`D-2026-08-08-03`: 先頭は `CLAIRETTE DU LANGUEDOC`。当該章は 2828 行目。** |
| ⚠️ **陰性対照（INAO）** | 🔴 **`extranet.inao.gouv.fr/fichier/{PNOCDCChambertinClosdeBeze, PNOCDC-ChambertinClosDeBeze, PNOCDCChambertin-ClosDeBeze, PNOCDCClosdeBeze, …}.pdf` は **5 通りすべて HTTP 200** を返したが、`file` は全部 `HTML document`（6,899–6,914 B）。`CDX-106` の教科書的な再現。** ／ `https://www.inao.gouv.fr/fichier/PNOCDCChambertin-Clos-de-Beze.pdf` は **404 / 49,819 B の HTML**。 |
| 🏛 参考 CDC（対照として取得） | `PNOCDCChambertin.pdf`（398,829 B / md5 `42da18e1e84b9fef502c620dd1906654` / 本文 AOC 名 `« Chambertin »` 15 回で単一）／ `PNOCDCGevreyChambertin.pdf`（452,802 B / md5 `3618ea70d074e7f1092bb4749e5425b4` / `« Gevrey-Chambertin »` 20 回。**`« Chambertin-Clos de Bèze »` は 166 行目に 1 回、premier cru への降格条項として出る**） |
| 🏛 **Agence Bio** | 上表のとおり **全 0 件・陽性対照 4 件** |
| 🏛 **HVE annuaire** | `annuaire-des-exploitations-hve-juin-2025.csv` **200 / 3,240,226 B / md5 `19eb9c2c48978f71f08eee0b1898e5ae`**。`csv.reader`（`delimiter=';'`、latin-1 明示デコード）で **25,330 行**。当家 0 件。 |
| 🏛 **RDAP** | AFNIC `domainealainburguet.fr` **200 / 7,071 B**（registration `2016-09-21T08:02:12Z`）／ Verisign `domainealainburguet.com` **200 / 2,697 B**（registration `2025-04-02T12:30:49Z`） |

### 🏛 TTB COLA（`CDX-46`・本バッチの 1 回再試行）

| 対象 | 結果 |
|---|---|
| **陽性対照** `https://www.ttb.gov/` | ✅ **HTTP 200 / 118,518 B**（通常頁） |
| `https://ttbonline.gov/robots.txt` | 🔴 **challenge shell。48,820 B。support ID `5964387807083668552`** |
| `https://www.ttbonline.gov/colasonline/publicSearchColasBasic.do` | 🔴 **challenge shell。52,648 B。support ID `5964387807083668568`** |

🔴 **`BURGUET` / `ALAIN BURGUET` / `DOMAINE ALAIN BURGUET` の 3 クエリを別々に投げる段階に到達していない**（検索頁自体が challenge）。**ラベル画像は 1 枚も取得していない**（`CDX-86` の md5 記録は該当なし）。
🔴 **したがって本書は「COLA に登録が無い」とは書かない。「本 run では未取得」である。** 🔴 **2005/2006 のラベル文字列・輸入者・承認日に届き得た唯一の経路がこれであり、それが閉じたことが本書の天井を決めている。**

### 🚫 辞退した URL

**0 件。** 本 run で取得した全ドメイン（`domainealainburguet.fr` / `bourgogne-wines.com` / `vins-bourgogne.fr` / `web.archive.org` / `recherche-entreprises.api.gouv.fr` / `opendata.agencebio.org` / `static.data.gouv.fr` / `info.agriculture.gouv.fr` / `extranet.inao.gouv.fr` / `rdap.nic.fr` / `rdap.verisign.com`）について、`robots.txt` による禁止も ToS による自動取得禁止条項も確認されなかった。**`CDX-45` の論点（ToS が複製を禁じるときの 📄 Archive 層の可否）は本 run では発火していない。**
⚠️ **すなわち本書の欠落は「取らなかったから」ではなく「存在しないか、challenge で塞がれていたから」である。**

---

## Confidence

```yaml
reached_70: true
estimated_completeness: 0.76
confidence: medium
```

| 節 | 完成度 | 天井を決めた要因 |
|---|---|---|
| **Identity** | **0.95** | 🏛 登記 5 法人・役員・生年・同姓 4 系統まで実測。⚠️ 2005/2006 当時の役員構成のみ未取得 |
| **Overview** | **0.85** | ✅ 造り手の一次記述で足りている |
| **History** | **0.80** | ✅ 年表 ＋ 🏛 登記日付で二重化。🔴 **1999→2011 の空白（＝ OBP の 2 本が落ちる期間）が埋まらない** |
| **Location** | **0.90** | 🏛 CDC 本文を逐語で確保。⚠️ 2011 年版であり 2005/2006 を支配した版ではない |
| **Farming** | **0.85** | 📄 archive で自己申告の**変化を日付つきで**押さえた ＋ 🏛 認証 2 経路を陽性対照つきで実測。⚠️ 区画ごとの実務は不明 |
| **Winemaking** | **0.70** | ✅ 現行記述は詳細。🔴 **2005/2006 に当てられない。**⚠️ 樽熟期間が 2 層で不一致 |
| **Style** | **0.45** | 🔴 **当該 2 本の官能情報 0。**🏛 法定官能記述と ✅ 自己記述の一般論しか無い（三次資料は不採用） |
| **Important Cuvées** | 🔴 **0.55** | 🔴🔴 **本書の天井。現行 6 キュヴェは面積・樹齢・新樽比率まで取れたが、OBP の 2 本＝ Chambertin-Clos de Bèze は ✅ 造り手の一覧に存在せず、🏢 申告一覧に名があるだけ。区画面積・年産本数・熟成・瓶詰め主体、すべて未取得** |
| **Staff Notes** | **0.90** | 芯 3 点・⚠️ 6 項目とも実測に紐づいている |
| **Canonical Conflict** | **0.95** | 3 件を 6 項目で escalate 済み |

🔴🔴 **`estimated_completeness = 0.76` は 70 % バーを超えているが、超え方が偏っている。** 生産者としての Burguet 家は **🏛 登記と ✅ 一次発信でよく解像した**。しかし **OBP に載っている当の 2 本については、瓶詰め主体すら決まっていない。** ボトル単位で測れば 0.76 ではなく **0.4 台**である。
🔴 **`D-2026-08-08-12` の「予測子の第 3 項」に照らすと、本件は次のとおり:** ① **声は発された** —— ただし **2016 年以降**であって 2005/2006 ではない。② **回収可能** —— `.fr` に切り替えた瞬間に 38 URL が開いた。③ **回収は許された** —— 辞退 0 件、robots も ToS も塞いでいない。🔴 **①〜③ がすべて成立してなお 2005/2006 に届かないのは、その年について**一次発信がそもそも一度も存在しなかった**からである。天井は権利でも技術でもなく、沈黙で決まっている。**

---

## Open Questions

1. 🔴🔴 **2005 / 2006 の Chambertin-Clos de Bèze は、自社畑（domaine）か買い葡萄／買いワイン（négoce）か。** —— 🏢 BIVB は事業者を `Négociant` と分類し申告一覧に当 AOC を載せる。✅ 造り手は自社キュヴェ一覧に載せず、買い葡萄のキュヴェは別に明示する（`Les Rouges du Dessus`、2004 年から）。🏛 卸法人は 1994 年から在る。**決着には TTB COLA のラベル現物か、Clos de Bèze の区画所有／賃借を示す一次資料が要る。** 🔒 **`CDX-130` の枠内では推測で埋めない。**
2. 🔴 **`Jean-Luc & Éric Burguet` という文字列は、実際にラベルに刷られていたのか。** ✅ 造り手は兄弟を年表で名指しするが、蔵の名としては `Domaine Alain Burguet` を使い続けている。⚠️ **2011 年に Alain が引退して兄弟体制になったのだとすれば、2005/2006 収穫の瓶に兄弟名を刷る動機は説明を要する。**（négoce ラベルなら別名義はあり得る —— これは仮説であって結論ではない。）
3. ⚠️ **樽熟期間 `12 à 18 mois`（🏢 BIVB）と `16 à 22 mois`（✅ 自サイト）の食い違いは、時期の違いか、キュヴェの違いか、フィシュの更新漏れか。**
4. ⚠️ **`en bio` → `lutte raisonnée` の書き換え（2021-10 と 2022-11 のあいだ）は、実務の変更か、記載の是正か。** 🏛 Agence Bio に記録が 1 件も無いことは後者を示唆するが、確認していない。
5. ⚠️ **Éric Burguet は現在どこに居るのか。** 🏛 Côte-d'Or の企業登記に現れず、✅ 造り手は 2023 年以降を「Jean-Luc が引き継いだ」としか書かない。**兄弟体制の終わり方は、どの層も書いていない。**
6. ⚠️ **`31 rue de la Croix des Champs` の Gilles Burguet（1947 年生）と当家の血縁関係。** 🏛 `YVON BURGUET` が同住所であることから、**Gilles は Alain の兄弟で、Yvon の畑を分けた側**という筋が立つ。**しかし登記は親子・兄弟関係を明示しない。確認していない。**
7. ⚠️ **2005/2006 収穫を支配した cahier des charges の版（1937 décret 系）を取得していない。** 本書の収量・糖度は 2011 年版の値である。
