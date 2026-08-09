# Domaine Robert Groffier

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Robert Groffier"` を持つレコードは実測 1 件**（`groffier-bonnes-mares-2017`）。**全文字列走査でも同じ 1 件。**`groffier` を全フィールドに走査すると被検レコードは **1 件**、内訳は `id` 1・`producer` 1・`description_en` 1・`obp_note_en` 1・`winemaking_en` 1。**散文フィールドのヒットも全て同一レコードであり、他生産者の混入は 0。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔍 **兄弟レコードは存在しない（1 件のみ）**ため、**「兄弟とバイト同一の散文」という故障型は本生産者では構造的に発生しえない。**md5 照合は 928 件全体に対して実施した（下記 §Canonical Conflict ①）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`domaine-groffier.com` ／ ⚠️ **真正性は経路 ①②③ のいずれでも閉じていない。下記【手順 0-b】を必ず読むこと**） ／ `📄` Archive 復元版（**本生産者では 0 件**） ／ `🏛` **公的登記・法令**（`recherche-entreprises`/SIRENE・`geo.api.gouv.fr`・`cadastre.data.gouv.fr`・INAO 製品頁・Légifrance・INAO cahier des charges・Agence Bio opendata） ／ `🏢` **機関発行者**（Biodyvin・Demeter） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:8df2d4d01f` | `FRANCE \| RED > BURGUNDY` | `"Bonnes-Mares Grand Cru"` | 2017 | $2,600 | `exact` 1.0（`producer:exact` / `cuvee:exact` / `vintage:exact`） |
>
> 🔴 **本書の中心的結論を先に置く——2 軸を分けて報告する。**
> **① JOIN 軸: 正しい。**5 locus（`producer` 完全一致／`producer` 部分一致／全フィールド surname 走査／`id` 部分一致／`name` 部分一致）が**すべて同一の 1 レコードに収束**し、競合候補は 0。`vintage` は `"2017"` の実値であり、本バッチで計測された `"—"`（U+2014）型ではない（⚠️ **ただし同じ `Bonnes-Mares` を名乗る他生産者 4 レコードは全て `vintage: "—"`**。§Canonical Conflict ④）。レコードは 31 フィールドを持ち、`grapes` も在る＝**空スケルトン型でもない。**
> **② CONTENT 軸: 混在。**フィールド単位で **supported 9 / unsupported 9 / contradicted 3**。🔴 **`exact` / 1.0 は 5 バッチ連続で正しさの情報を持たない、が本行でも再現した。**
> 🔴🔴 **そして本行の最大の問題は canonical の中身ではなく、`_parts.label: null` の側にある。**造り手自身のサイトは **`Bonnes-Mares Grand Cru` を名乗る別々の 2 本**を掲げている（通常キュヴェと Cuvées Confidentielles の `« Les Terres Blanches »`）。**メニュー印字 `Bonnes-Mares Grand Cru` は AOC が義務づける最小表記そのものであり、キュヴェを識別する情報を 1 ビットも含まない。**→ **本行はメニューデータだけでは分離不能。物理ラベル確認タスクを起票する（§Important Cuvées）。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（probe は仕事を順序づけるが拒否してはならない）**
>
> **`matchType=domain`（`prefix` + `/*` は使わない）**
> `https://web.archive.org/cdx/search/cdx?url=domaine-groffier.com&matchType=domain&output=json&fl=timestamp,original,statuscode,digest,mimetype`
>
> | 項目 | 実測 |
> |---|---|
> | 陽性対照 `inao.gouv.fr` | ✅ **生存。**最古 `20031130112734` から行が返る（CDX 自体は稼働中） |
> | `domaine-groffier.com` ユニーク URL（`collapse=digest`） | 🔴 **0** |
> | `domaine-groffier.com` 総キャプチャ（`limit=200000`、`collapse` 無し） | 🔴 **0** |
> | 🔴 `limit` 切り詰めの疑い | **無し。**返り値 0 は `limit` 値（200000）と一致しないため、`CDX-183` 型の「limit で黙って切れた」ではない |
> | 📄 レイヤー | 🔴 **存在しない。**本生産者に `📄` は 1 件も無い |
> | 辞退した URL（`CDX-45`） | **0 本**（下記） |
>
> 🔍 **`CDX-45` の判定（辞退ゼロ・コスト実測ゼロ）**
> ⚠️ `domaine-groffier.com/robots.txt` は **HTTP 404 / 3,449 B / `text/html`** を返し、本文は `<title>Page not found</title>` の実 404 頁である。**`CDX-156` 型（`robots.txt` の位置に SPA 殻）ではなく、本文に `User-agent:` は 0 回。**→ **robots による取得制限は宣言されていない。辞退した URL 0 本、失われた被覆 0。**
> ⚠️ `sitemap.xml` / `sitemap_index.xml` も同一の 404 頁（3,449 B）。**サイトマップ列挙は不可能**なので、本書は取得した単一ページ（`/`、3,282,733 B）の全文と埋め込み i18n 辞書のみに依拠する。
>
> ---
>
> 🔴🔴 **【手順 0-b】ドメインの真正性——3 経路すべてが閉じなかった。本書は `✅` を条件付きでしか使わない**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 機関の外部リンク | 🔴 **閉じず。**`grandsbourgognes.com` は当該ドメインへ外部リンクを持たない上、**カート・価格・送料を持つ EC 事業者であり機関ではない**（`info@grandsbourgognes.com`）→ **hard prohibition #2 により事実の出典として使用不可。**⚠️ `vigneron-independant.com` は**陽性対照が死亡**（`arlaud` / `trapet` / `groffier` の 3 クエリが**すべて 62,000 B・可視 4,813 字でバイト同一**）→ **この経路から不在も存在も主張しない。** | ❌ |
> | ② 公的フィシュ本文のメールドメイン | 🔴 **閉じず。**サイト自身が刷るのは **`domaine.groffier@gmail.com`（フリーメール）**。MX レコードは **0 件**（`dig MX` 空）＝ **当該ドメインはメールを受けていない。** | ❌ |
> | ③ RDAP 登録者 ／ 刷られた SIRET・TVA | 🔴 **両方向とも閉じず。**RDAP は登録者を非開示（`registrar: OVH sas` のみ）。**サイト本文に SIRET・SIREN・TVA・mentions légales は 1 件も無い**（14 桁連番 0 件・9 桁連番 0 件・`FR` VAT パターン 0 件）。 | ❌ |
> | 🔴🔴 **RDAP 登録日** | **`registration 2026-07-01T10:28:35Z`**（expiration 2034-07-01）。**本日 2026-08-09 の時点で登録から 39 日。**陰性対照 `zzzq-not-a-model-groffier-xyz.com` → RDAP 404（対照は判別する）。 | 🔴 |
> | 🔍 **「失効ドメインの再登録」型か** | **否と判定。**CDX 総キャプチャ **0**＝ **このドメインには過去のテナントが存在しない。**本バッチで計測された「institution が失効・再登録済みドメインを publish し続けていた」型（前テナントが別事業）**ではない。**初回登録と整合する。 | 🔍 |
> | ⚠️ **代替の裏づけ（経路外・SIRENE 相互照合）** | サイトが刷る住所 **`3 Rte des Grands Crus, 21220 Morey-Saint-Denis`** は 🏛 SIRENE の `VINEXT`（SIRET `80789599000032`）および `SOCIETE DE TRAVAUX VITICOLES…`（SIRET `83287845800013`）の siège **`3 ROUTE DES GRANDS CRUS 21220 MOREY-SAINT-DENIS`** と一致。サイトが名指す **`Nicolas Groffier`** と **`Céline`** は 🏛 SIRENE の役員 **`GROFFIER NICOLAS ROBERT EDMOND`（`DOMAINE ROBERT GROFFIER PERE ET FILS` 社長）**・**`GROFFIER (MAGNIEN) CELINE`（`VINEXT` 取締役）** と一致する。**非自明な 2 名の役員名と住所が登記と合う。** | ⚠️ 補強 |
>
> 🔴 **結論（過小にも過大にも言わない）**: **許された 3 経路はいずれも閉じていない。**したがって本書は当該サイトを「真正性が確立された ✅ 署名層」としては扱わない。一方、**登記との相互照合（住所 ＋ 役員 2 名）は偶然では説明しにくい強さ**があり、「捏造 AI サイト」仮説とも整合しない（捏造サイトが非公開性の高い役員名 `Céline Groffier (Magnien)` を当てる確率は低い）。→ **本書は当該サイトを `✅`（造り手の署名層）として引用するが、引用のたびに「⚠️ 2026-07-01 登録・経路未閉鎖」を背負わせる。**
> 🔴🔴 **そして最も重要な時制の制約: 当該ドメインは 2026-07-01 登録・Archive 捕捉 0 である。したがってサイト上のいかなる記述も 2017 年と同時代の資料ではない。**本 OBP 行のヴィンテージは **2017** であり、**サイトの記述は 9 年後の回顧的自己記述としてしか使えない。**本バッチで有効だった「Archive 版と live 版の md5 一致による日付証明」は、**捕捉が 0 なので実行不可能**（`CDX-197` の前提条件「ドメインは移転したか」に該当）。

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Robert Groffier` ／ `Bonnes-Mares Grand Cru` ／ 2017 ／ $2,600 | 🔍 OBP |
| canonical の `producer` | `Domaine Robert Groffier` | 🔍 |
| 🔴 **登記上の raison sociale** | **`DOMAINE ROBERT GROFFIER PERE ET FILS`** ——**canonical・メニューとも `Père et Fils` を落としている** | 🏛 |
| 造り手の自称 | **`Domaine Robert Groffier Père & Fils — Grands vins de Bourgogne`**（`<title>`）／ フッター `Robert Groffier · Père Fils` | ✅⚠️ |
| SIREN / siège SIRET | **`330763426`** ／ **`33076342600013`** | 🏛 |
| 法形態 / NAF | **`5710`（SAS）** ／ **`01.21Z` Culture de la vigne** | 🏛 |
| 設立 / 状態 | **1984-10-02** ／ **`A`（活動中）・`date_fermeture` 無し** | 🏛 |
| 社長 | **`GROFFIER NICOLAS ROBERT EDMOND`（生 1984-04）** | 🏛 |
| 取締役（法人） | **`VINEXT`（SIREN `807895990`）が Directeur Général** | 🏛 |
| enseigne（商号） | `GROFFIER COLLECTION` ／ `DOMAINE DECELINE` ⚠️ **括弧内は établissement の `nom_commercial` であり alias ではない** | 🏛 |
| 従業員規模 | tranche `01`（2023 年） | 🏛 |
| 住所 | **3 Route des Grands Crus, 21220 Morey-Saint-Denis** | 🏛 ✅ |
| 現行ドメイン | `domaine-groffier.com`（**2026-07-01 登録・AWS ホスト・MX 無し**） | ⚠️ |

**Aliases**: `Robert Groffier`（メニュー）／`Domaine Robert Groffier`（canonical）／`Domaine Robert Groffier Père & Fils`（自称）／`DOMAINE ROBERT GROFFIER PERE ET FILS`（登記）

🔴 **【`Groffier` の名寄せ——全ヒットを登記実体に結び、何をどの軸で排除したかを述べる】**
🏛 `recherche-entreprises` で `GROFFIER` は **total 55 件**（陰性対照 `ZZQXNOTAREALFIRMXYZ` → `total_results: 0`、陽性対照 `Domaine Arlaud` → 4 件。**facet は実在する**）。うち **Côte-d'Or（21）または NAF `01.`/`11.`/`46.34` に該当する 8 実体**を全数列挙する。

| SIREN | 名称 | NAF | 状態 | 期間 | 軸ごとの判定 |
|---|---|---|---|---|---|
| **330763426** | **DOMAINE ROBERT GROFFIER PERE ET FILS** | 01.21Z | **A** | 1984-10-02 – | ✅ **本 OBP 行の生産実体。2017 年に活動中。** |
| 807895990 | `VINEXT`（nom_commercial: `SCDD ROBERT`） | **46.34Z** | A | 2014-10-22 – | ⚠️ **販売会社（négoce）。**🔴 **NAF 46.34Z だけでは排除しない**（本ブリーフの訂正 1）。排除したのは NAF ではなく **①`330763426` が 01.21Z で独立に存在し ②`VINEXT` は `330763426` の DG として従属関係にある**という**構造の軸**。⚠️ **siège établissement の作成日が `2025-12-18`＝ siège 移動が起きている**（`CDX-190` 型の SIRET join 破断リスク） |
| 832878458 | SOCIETE DE TRAVAUX VITICOLES DU DOMAINE ROBERT GROFFIER PERE ET FILS | 01.61Z | A | **2017-10-19** – | ⚠️ **畑作業の役務会社。**🔴 **2017 年 10 月＝当該ヴィンテージの収穫後に設立。したがって 2017 年の栽培作業体制をこの実体で説明してはならない。** |
| **320627102** | GROUPEMENT GROFFIER PERE ET FILS | 01.21Z | **C** | 1980-12-19 – **2019-07-16** | 🔴 **2017 年当時は活動中だった実体。**構成員に `GROFFIER ROBERT`（生 1931）・`GROFFIER SERGE`（生 1953）・`GROFFIER GEORGETTE`（生 1931）。**「ヴィンテージを造った法人はもう存在しないことがある」型に該当しうる**が、`330763426` も 2017 年に活動中であり、**どちらが 2017 年の申告主体かは登記からは決まらない** → `❓` |
| 778237123 | `ROBERT GROFFIER`（個人事業主） | 01.21Z | A | （`1900-01-01` プレースホルダ） | 🔴 **メニューの裸文字列 `Robert Groffier` と大文字化して完全一致するのはこの実体である。**排除の軸は名称ではなく **①住所が番地を持たず ②`nombre_etablissements` 1・従業員 `NN` ③商号・サイト・登記の一致が `330763426` 側にのみ在る**こと。**名称一致だけで選ばない。** |
| 323170662 | `SERGE GROFFIER`（個人事業主） | 01.21Z | A | 1981-01-01 – | ⚠️ **同一街路（Route des Grands Crus）の別の 01.21Z 実体。**別人（Serge、生 1953）。 |
| 431114685 / 408278125 | BERNADETTE PEIRAZEAU (GROFFIER) | 01.1G | C | – | 排除（廃止・別人） |
| 442242368 | SCI DES GRANDS CRUS | 68.20B | A | – | 排除（不動産 SCI。ただし Nicolas Groffier に紐づく） |

🔴 **したがって「1 つの住所に、1 人の gérant のもとで複数の活動実体があり、裸のメニュー文字列が生産実体ではない実体の名称と一致する」型に、本生産者は該当する。**本書は `330763426` を生産実体と判定するが、**その根拠は名称一致ではなく構造（NAF・従属関係・商号・住所）である。**

---

## Overview

⚠️（以下 3 文は ✅ 造り手サイト——**2026-07-01 登録・経路未閉鎖・2017 年とは同時代でない**——に依拠する）
Domaine Robert Groffier Père & Fils は **Morey-Saint-Denis に本拠を置きながら、畑は Chambolle-Musigny と Gevrey-Chambertin にある** Côte de Nuits の家族経営ドメーヌで、19 世紀に **Frédéric Groffier** が創設したと自称する。現在は **Nicolas Groffier**（🏛 SIREN `330763426` 社長・生 1984）が Céline とともに率いる。**8 ヘクタール・100% Pinot Noir・Grand Cru 3 つ**を擁し、**Chambolle-Musigny 1ᵉʳ Cru Les Amoureuses** を看板とする。
🔴 **2014 年ミレジム以降、最新ヴィンテージの半分しか出荷せず、残りは熟成させてから放出する**と造り手は明記する（`« Depuis le millésime 2014, seule la moitié du dernier millésime est commercialisée. Le vin conservé est libéré à maturité »`）。**2026 年のリストに 2017 年のグラン・クリュが載っていることは、この方針と整合する。**

---

## History

⚠️ **本節は造り手の自己記述のみに依拠し、独立の一次確認が取れていない。**
- ✅⚠️ **19 世紀・`Frédéric Groffier`** が創設。「Les premières vignes familiales prennent racine en Côte de Nuits.」
- ✅⚠️ **`Robert Groffier`** の代で「ブルゴーニュの規範」の地位へ。🏛 SIRENE に **`GROFFIER ROBERT`（生 1931）** が `GROUPEMENT GROFFIER PERE ET FILS`（1980 年設立・2019 年廃止）の Administrateur として実在し、**世代の存在自体は登記で裏が取れる。**
- ✅⚠️ **現在は `Nicolas Groffier`**（🏛 生 1984-04）。🏛 `DOMAINE ROBERT GROFFIER PERE ET FILS` の設立は **1984-10-02**。
- ⚠️ **⚠️ 出典が割れる点**: 検索エンジンの要約層は「1950 年代に Jules Groffier が創設」と述べるが、**造り手自身は「XIXᵉ siècle・Frédéric Groffier」と書く。**🔴 **本書は造り手の記述を採り、`Jules` / `1950 年代` は採用しない。**ただし造り手側も独立検証されていないため `❓`。

---

## Location

🏛 **AOC Bonnes-Mares の法的範囲——homologué された décret を名指す**

🔴 **本書は INAO の製品頁本文が名指す homologating act を引用する。**
🏛 **`Décret n° 2011-1685 du 28 novembre 2011 relatif à l'appellation d'origine contrôlée « Bonnes-Mares » — JORF n°0277 du 30 novembre 2011 page 20164 texte n° 53`**（INAO 製品頁 `https://www.inao.gouv.fr/produit/bonnes-mares-7706` の本文。⚠️ **`/produit/7706`（裸 ID）は 404、`/produit/bonnes-mares-7706` は 200** ＝ `CDX-193` 型を再現）。BO 掲載は **`BO n°48 du 02 décembre 2011`**。
🏛 Légifrance（`JORFTEXT000024874255`）は**題名と番号を同一に返す**が、**CDC 本体は収録しておらず**（第 1 条が BO への掲載を述べるのみ）、条文は BO 側にある。

🔴 **CDC 本文の取得と「これは頼んだ CDC か」の検証**
- ⚠️ **`www.inao.gouv.fr/fichier/…` は 404**（陰性対照も 404）。**`extranet.inao.gouv.fr/fichier/PNOCDCBonnes-Mares.pdf` が HTTP 200・`application/pdf`・399,515 B。**🔴 **陰性対照 `…/PNOCDCZZZNotARealAOC.pdf` は HTTP 200 だが `text/html` の 6,900 B** ＝ **status も size も判別子にならず、MIME だけが判別する**（`CDX-192` 型を再現。さらに `PNOCDC-BonnesMares.pdf` 6,898 B・`PNOCDCBonnesMares.pdf` 6,897 B と**要求ファイル名で size が揺れる**ことも再現）。
- 🔴 **取り違え検査（Cassis 型の再現がないことの確認）**: 抽出全文 37,621 字に対し **`Bonnes-Mares` 15 回 ＋ `BONNES-MARES` 2 回 ＝ 折り畳み一致 17 回**。文書冒頭は `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « BONNES-MARES »`。**他 AOC 名は `Musigny` 1・`Chambolle` 1・`Morey` 1・`Meursault` 1 のみで、いずれも本文の該当条項（コミューン列挙）内**。`Cassis` 0・`Clos de Tart` 0・`Charlemagne` 0。→ ✅ **取り違えは起きていない。**
- 🔍 **抽出偽ゼロの対照（3 原因すべてを振った）**: ハイフン折返し `Bonnes -Mares` **0** / `Bonnes- Mares` **0**、U+2010 版 **0**、U+2011 版 **0**、空白版 **0**。ダイアクリティカル・アポストロフィ census は **U+2019 が 248 回 / U+0027 が 38 回**（U+2019 優勢）、ハイフンは **U+002D 554 回 / U+2010 0 回**。**折り畳み正規化での 17 回と生の 15+2 が一致する**ため、**本抽出に偽ゼロは無い。**

🔴 **PNO 汚染のクローズ単位判定（「二つの裸整数」署名を全文走査した）**
**単位を伴わない隣接整数対は全文でちょうど 1 箇所**——
`« Le rendement visé à l'article D. 644-25 du code rural est fixé à 35 42 hectolitres par hectare. »`
→ 🔴 **収量条項は引用不能**（35 と 42 のどちらが在効値か PNO からは決まらない）。
→ ✅ **それ以外の条項に当該署名は存在しない。**⚠️ 本ブリーフの反対警告（homologué 版の `50 58` や `189 11 %` は二列表の正当値）に照らしても、**本文書で問題になるのは上記 1 条項のみ**である。以下に引く条項は**いずれも数値を含まない散文条項**であり、条項単位で安全と判定した。

🔴 **Bonnes-Mares は 2 コミューンにまたがる——条文そのもの**
🏛 **CHAPITRE Ier / IV.-Aires et zones… / 1°- Aire géographique**:
> « La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire des communes suivantes du département de la Côte-d'Or : **Chambolle-Musigny et Morey-Saint-Denis**. »

→ ✅ **canonical の「ボンヌ・マールはシャンボールとモレ・サン・ドニにまたがるグラン・クリュ」は条文で支持される。**
🏛 **2°- Aire parcellaire délimitée**: 区画境界は **1965-07-24 および 1988-06-01/02 の comité national の承認**に基づき、**図面は各コミューンの mairie に寄託される**（＝**オンラインの公開登録簿には無い**）。→ 🔴 **「どの区画がどちらのコミューン側か」は本経路では決まらない。**
🏛 **III.-Couleur et types de produit**: 「réservée aux vins tranquilles **rouges**」→ ✅ canonical `color: Rouge` を支持。
🏛 **V.-Encépagement**: **cépage principal `pinot noir N`／cépages accessoires `chardonnay B, pinot blanc B, pinot gris G`（各区画内で合計 15% まで、混植のみ）。**🔴 **＝ AOC は 100% Pinot Noir を要求していない。**（→ Staff Notes ④）
🏛 **XII.-Règles de présentation et étiquetage / 2°**:
> « La mention **« grand cru »** doit **obligatoirement** figurer sur l'étiquette. Cette mention est portée immédiatement au-dessous du nom de l'appellation en caractères au plus égaux […] aux deux tiers de ceux utilisés pour le nom de l'appellation. »

🔴🔴 **これが本行の核心である。**メニュー印字 `Bonnes-Mares Grand Cru` は **AOC が義務づける最小表記そのもの**であり、**キュヴェの識別情報を含まない。**🏛 **II.-Dénominations géographiques et mentions complémentaires は「Pas de dispositions complémentaires」**＝ **この AOC には下位の地理的呼称が制度上存在しない。**したがって造り手が同一 AOC から複数本を出す場合、**区別は AOC 制度の外側（商標的なキュヴェ名）にしか現れない。**

🔍 **ドメーヌの所在とキュヴェの所在は別**: 🏛 SIRENE の siège は **Morey-Saint-Denis**。✅⚠️ 造り手は「Le domaine est établi à Morey-Saint-Denis. Ses vignes, toutes en Côte de Nuits, se déploient sur les terroirs de **Chambolle-Musigny et de Gevrey-Chambertin**」と書く。🔴 **canonical の `subregion: "Chambolle-Musigny"` は「ドメーヌの所在地」としては誤りである**（§Canonical Conflict ②）。

🏛 **区画番号の照合（cadastre、facet を証明したうえで）**
✅⚠️ 造り手は Bonnes-Mares を **`parcelle 0266`**、Chambertin を **`parcelles 0075 / 0074`** とする。
🏛 `cadastre.data.gouv.fr`（陰性対照 commune `99999` → **404 / 51 B**、判別する）で **Chambolle-Musigny `21133`（2,551 区画）**・**Morey-Saint-Denis `21442`（3,206 区画）**・**Gevrey-Chambertin `21295`（6,358 区画）** を取得。
🔴 **`numero == "0266"` は 3 コミューンすべてで 0 件だった——が、これは偽ゼロである。**facet 検証の結果、当該データセットの `numero` は**ゼロ詰めされない**（長さ分布 1〜3 桁、`"248"`, `"29"`, `"2"`）。**`numero == "266"` に直すと Chambolle-Musigny 5 件・Morey-Saint-Denis 5 件。**
→ 🔴 **したがって「区画番号 0266」だけでは区画は一意に定まらない**（`section` が無ければキーにならない。Chambolle 側は section `A`/`AB`/`AH`/`AK`/`AM` の 5 候補、最大は `21133000AB0266` の 9,748 m²）。**造り手の記述は cadastre 上で確認も反証もできない。**⚠️ **`0075`/`0074` も同様**（Gevrey-Chambertin で `74` 30 件・`75` 26 件）。
→ 🔴 **結論: 「Groffier の Bonnes-Mares が Chambolle 側にある」は本書では確立できない。**canonical の `terroir`「シャンボール側」は**未裏づけ**である（§Canonical Conflict ②）。

---

## Farming

🔴 **認証登録簿——すべて陽性対照つき。ヒットしなかったものは「未登録（not found）」であり「無認証」ではない。**

| 登録簿 | 陽性対照 | 陰性対照 | `Groffier` の実測 |
|---|---|---|---|
| 🏛 **Agence Bio** opendata | `nom=arlaud` → **nbTotal 10** ✅ | `siret=99999999999999` → **nbTotal 0** ✅（`00000000000000` は無効な対照なので使っていない） | 🔴 **`nom=groffier` → 0。**さらに **6 つの SIRET すべてで 0**（`33076342600013` / `83287845800013` / `80789599000032` / `77823712300014` / `32317066200015` / `32062710200017`）。**旧実体・現実体の両方を照会済み。** → **未登録** |
| 🏢 **Biodyvin** `/fr/liste-des-membres-biodyvin.html`（200 / 114,521 B） | `zind` 1・`trapet` 2・`huet` 1・`arlaud` 1 ✅ | — | 🔴 **`groffier` 0** → **未登録** |
| 🏢 **Demeter** `adherents-sitemap.xml`（993 件） | Chapoutier 9・Pontet-Canet 1・Huet 1・Rossignol-Trapet 1・Château de Pommard 1・**`sas-domaine-arlaud-pere-et-fils` 1** ✅ | `/adherents/zzz-not-a-member-xyz/` → **404** ✅ | 🔴 **`groffier` 0。**⚠️ 登記名スラッグでも探した（Demeter は SIRENE raison sociale をキーにする）が 0 | **未登録** |

⚠️ **`est_bio` は使っていない**（`recherche-entreprises` の `est_bio: false` は*有効な*認証のみを追い、失効を偽陰性にする——本ブリーフの計測済み警告）。全 6 実体で `est_bio: false` だったが、**本書はこれを証拠として一切用いない。**

✅⚠️ **造り手自身が述べる栽培思想**（🔴 **認証の主張ではない**）:
> « **La concentration par les raisins, et non en cave.** »
> 「De la récolte à la mise en bouteille, Nicolas Groffier exploite le domaine dans un profond respect de la vigne et de la terre. Les vignes, enracinées en profondeur, puisent leurs nutriments dans la richesse du sol […] **Petits rendements, raisins mûrs et sains, élevage tout en retenue**」

✅⚠️ **土壌**: 「Huit hectares enracinés dans un **sol brun calcaire**」（ドメーヌ全体）。**Bonnes-Mares 区画は「entre terres rouges et blanches」**（赤い土と白い土の**あいだ**）。
🔴 **時制の警告**: **これらはすべて 2026-07 公開のサイトの記述であり、2017 年の栽培実務を述べたものではない。**さらに 🏛 畑作業の役務会社 `832878458` は **2017-10-19 設立**＝ **2017 年収穫後**。**2017 年ヴィンテージの作業体制を現在の体制で説明してはならない。**

---

## Winemaking

⚠️ **造り手は醸造の技術数値（新樽比率・熟成月数・MLF・酵母・除梗率）を一切公表していない。**サイトが述べるのは思想（「濃縮は蔵ではなく葡萄で」「élevage tout en retenue」＝抑制された熟成）のみ。
✅⚠️ **Cuvées Prestige のみ製法が語られる**: 「**une à deux pièces** seulement, vinifiées, élevées et **mises en bouteille à la main**」。
✅⚠️ **2022 年ミレジム以降**、Les Amoureuses は **Argile / Sable / « Le Mariage »** が「vinifiées, élevées et mises en bouteille **séparément**」＝ **別々の醸造・熟成・瓶詰め。**🔴 **2017 年には適用されない（造り手が明示的に 2022 年からと書いている）。**
🔴 **canonical の `aging: "18 months barrel (30% new oak)"` は造り手のどこにも無く、しかも canonical 内で他生産者 3 レコードとバイト同一である**（§Canonical Conflict ③）。**この数値を口にしてはならない。**

---

## Style

✅⚠️ **ドメーヌの自己規定**: 「la signature est celle de la **finesse et de la longue garde**」「Des vins qui demandent qu'on ait la patience d'attendre leur maturité」。
✅⚠️ **Bonnes-Mares について造り手が発した語（これが全部）**: 「**Puissance, minéralité et garde**」／EN 版「**Power, minerality and ageing**」。
🔴 **canonical の `tasting`（ダークチェリー・プラム・バイオレット・スパイス・ガリック・なめし革）は、造り手が本キュヴェについて発した 3 語のいずれとも一致しない。**⚠️ 誤りとまでは言えないが**層が違う**（造り手由来ではない）。
🔴 **canonical の「ミュジニーより力強く、しかしシャンボールの繊細さ」は比較トレード言説であり、一次出典を本書は 1 件も取得できなかった。**

---

## Important Cuvées

✅⚠️ **造り手サイトが掲げる全ラインナップ（埋め込み i18n 辞書のキーで機械的に列挙。`cd_*` = 通常、`pr_*` = Cuvées Prestige）**

| 段 | キュヴェ | 造り手の記述 |
|---|---|---|
| 01 Bourgogne | Bourgogne Passetoutgrain | Pinot Noir ＋ Gamay |
| 01 Bourgogne | Bourgogne Côte d'Or « Les Jardins de Marie Léa » | 100% Pinot Noir・「dédié aux filles de la maison」 |
| 02 Village | Gevrey-Chambertin Les Seuvrées | 「charpenté et épicé」 |
| 03 1ᵉʳ Cru | Chambolle-Musigny 1ᵉʳ Cru Les Hauts-Doix | 「Voisines des Amoureuses」 |
| 03 1ᵉʳ Cru | Chambolle-Musigny 1ᵉʳ Cru Les Sentiers | 「**Aux confins des Bonnes-Mares**」 |
| 03 1ᵉʳ Cru | Les Amoureuses · **Argile** | 「Sur la part argileuse du climat」 |
| 03 1ᵉʳ Cru | Les Amoureuses · **Sable** | 「Sur la part sableuse du climat」 |
| **04 Grand Cru** | 🔴 **Bonnes-Mares Grand Cru** | 「**Né de la parcelle 0266, entre terres rouges et blanches.** Puissance, minéralité et garde」／EN: 「**A limited release of 300 bottles.**」 |
| 04 Grand Cru | Chambertin Clos de Bèze Grand Cru | 「Hommage à Mᵐᵉ et M. Robert Groffier」 |
| **Prestige** | 🔴🔴 **Bonnes-Mares Grand Cru · « Les Terres Blanches »** | 「Née de la rencontre, **sur la parcelle 0266**, des terres rouges et des terres blanches […] **une à deux pièces**, vinifiées et élevées **à part**, mises en bouteille à la main」 |
| Prestige | « Le Mariage » — Chambolle-Musigny 1ᵉʳ Cru Les Amoureuses | 「une à deux pièces tout au plus」・**600 本限定** |
| Prestige | Chambertin Grand Cru | 「Sur les parcelles 0075 et 0074 […] certains millésimes, qu'une à deux pièces」 |

### 🔴🔴 OBP 行の帰属——分離不能。物理ラベル確認タスクを起票する

**事実の積み上げ**:
1. 🏛 CDC XII.2° により、`Bonnes-Mares` のラベルには **`grand cru` の表示が義務**。→ メニュー印字 `Bonnes-Mares Grand Cru` は **法定最小表記**。
2. 🏛 CDC II により、この AOC に**下位の地理的呼称は存在しない**。→ 区別は AOC 制度の外にしか出ない。
3. ✅⚠️ 造り手サイトは **`Bonnes-Mares Grand Cru` を名乗る本を 2 本**掲げる（通常 300 本 ／ Prestige `« Les Terres Blanches »` 1〜2 pièces）。**サイトの内部データ構造でも `cd_bonnesmares` と `pr_bonnesmares` の 2 キーに分かれている。**
4. 🔍 OBP 行の `_parts.label` は **`null`**、`_parts.rank` は `"Grand Cru"`、`printed_rest` は `"Bonnes-Mares Grand Cru"`。→ **メニュー側にキュヴェ識別情報が無い。**
5. ⚠️ **`« Les Terres Blanches »` が 2017 年ミレジムに存在したかは不明。**造り手は Amoureuses の分割については「**Depuis le millésime 2022**」と明記するが、**Bonnes-Mares の Prestige については開始年を書いていない。**→ **2017 年に存在しなかったとも、したとも言えない。**
6. ⚠️ **COLA では判定できなかった**（下記）。

🔴 **結論: この行は canonical のレコードが「通常の Bonnes-Mares」を指しているという前提で書かれているが、メニューデータだけではそれを確定できない。**
📋 **物理ラベル確認タスク（起票）**: 現物ボトルのラベルを確認し、**appellation 名の直下に `grand cru` 以外の文字列（特に `Les Terres Blanches`）が印刷されているか**、および**背ラベルの生産本数・瓶番号**を撮影する。$2,600 という価格帯は 300 本の通常キュヴェとしても、1〜2 pièces の Prestige としても説明可能であり、**価格は判別子にならない。**

🏛 **TTB COLA——本セッションでは判定不能（不在を報告しない）**
`productOrFancifulName` × `productNameSearchType` の **B / F / E すべて**を `BONNES-MARES` と `GROFFIER` について実行（`brandName` は fake facet なので結果に使わない。実測でも count 行を返さず）。
🔴 **陽性対照 `BOLLINGER` が B / F / E すべてで `Total Matching Records:` 行を返さなかった。**日付幅を 15 年 / 10 年 / 5 年 / 無指定と振っても同じ（＝ **`CDX-207` の「>15 年は入力拒否」型ではない**）。size は 44,005〜49,025 B とクエリごとに揺れる。
🔴 **本文を可視化して沈黙形態を同定した: 312 字の `« Please enable JavaScript to view the page content. Your support ID is: … What code is in the image? »` ＝ CAPTCHA を伴う bot 検知チャレンジ殻である。**（🔒 CAPTCHA は解かない。）
→ ✅ **陽性対照が死んでいるため、COLA から不在は一切主張しない。**

---

## Staff Notes

**core 3（この 3 つだけ覚えれば床に立てる）**
1. 🏛 **Bonnes-Mares は 2 つの村にまたがる唯一級のグラン・クリュ**——`Chambolle-Musigny` と `Morey-Saint-Denis`（décret n° 2011-1685、CHAPITRE Ier IV.1°）。**Groffier はモレ・サン・ドニに本拠を構えつつ、畑はシャンボールとジュヴレに広がる。**
2. ✅⚠️ **2014 年以降、このドメーヌは各ヴィンテージの半分しか出荷せず、残りを熟成させてから放出する。**「2017 年がいま出ている」ことは在庫の古さではなく**蔵の方針**として説明できる——これが $2,600 の最も誠実な語り方。
3. ✅⚠️ **造り手が Bonnes-Mares について言う言葉は 3 語だけ**——「**Puissance, minéralité et garde**（力強さ・ミネラリティ・熟成能力）」。**8 ha・100% Pinot Noir・Grand Cru 3 つ・現当主 Nicolas Groffier。**

⚠️ **must-not-say（本ドシエは薄い。だからここが最重要）**
1. ⚠️ 🔴 **「新樽 30%・18 か月熟成」と言わない。**造り手は熟成仕様を**一切公表していない。**この数値は canonical にしか無く、**しかも canonical 内で他生産者 3 レコード（Denis Bachelet ×2、Simon Bize ×1）とバイト同一**の定型文字列である。
2. ⚠️ 🔴 **「シャンボール・ミュジニーのドメーヌ」と言わない。**🏛 登記 siège も ✅ 自称も **Morey-Saint-Denis**。言うなら「**モレ・サン・ドニに本拠を置き、畑はシャンボールとジュヴレにある**」。
3. ⚠️ 🔴 **「この区画はシャンボール側」と言わない。**AOC の区画図は mairie 寄託でオンラインに無く、cadastre では造り手の言う `parcelle 0266` が **section 無しでは一意に定まらない**（Chambolle 5 候補・Morey 5 候補）。**造り手自身も「entre terres rouges et blanches」としか書かず、村を名指していない。**
4. ⚠️ 🔴 **「Bonnes-Mares は 100% ピノ・ノワールでなければならない」と言わない。**🏛 CDC V は主要品種 pinot noir N に加え **chardonnay B / pinot blanc B / pinot gris G を各区画 15% まで（混植のみ）**認める。**「この造り手が 100% ピノ・ノワールで造っている」は言えるが、「AOC が要求している」は誤り。**
5. ⚠️ 🔴 **「オーガニック／ビオディナミ」と言わない。**🏛 Agence Bio（6 SIRET ＋ 名称で 0）・🏢 Biodyvin（0）・🏢 Demeter（0）——**いずれも陽性対照が生きた上でのゼロ。**ただし言えるのは「**登録が見つからない**」までで、「無認証」とは言わない。✅ 造り手も認証を主張していない（述べるのは「profond respect de la vigne et de la terre」という思想のみ）。
6. ⚠️ 🔴 **「ミュジニーより力強い」と言わない。**一次出典が 1 件も無い。造り手の 3 語（puissance / minéralité / garde）に留める。
7. ⚠️ 🔴 **Les Amoureuses の「Argile / Sable / Le Mariage」を 2017 年の話にしない。**✅ 造り手は分割を「**Depuis le millésime 2022**」と明記している。**2017 年の Amoureuses は分かれていない。**
8. ⚠️ 🔴🔴 **「このボトルが通常キュヴェである」と断定しない。**造り手は `Bonnes-Mares Grand Cru` を名乗る本を **2 本**出しており（通常 300 本 ／ Prestige `« Les Terres Blanches »`）、**AOC はラベルに `grand cru` を義務づける以外の区別を持たない。**メニュー印字とメニューデータ（`_parts.label: null`）では**分離できない。**聞かれたら「**現物のラベルを確認します**」。
9. ⚠️ **スコア「95 点」を口にしない。**canonical の `points: 95` に帰属先（評価者・媒体・日付）が無い。
10. ⚠️ **「創業 1950 年代・Jules Groffier」と言わない。**✅ 造り手自身は「**XIXᵉ siècle・Frédéric Groffier**」と書く。⚠️ ただし造り手側も独立検証されていないので、創業譚は踏み込まず「**19 世紀からの家族経営**」に留めるのが安全。

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。**

🔍 **canonical 実測 1 レコード**: `groffier-bonnes-mares-2017`（31 フィールド）

### ① ✅ **バイト同一の散文は存在しない——ただし `aging` だけは他生産者と同一である**

🔍 **md5 照合（散文 11 フィールド × 928 レコード、同一フィールド間および交差）**

| 結果 | 実測 |
|---|---|
| レコード全体（`id` を除く正規化 JSON）の双子 | **0 件** |
| `description` / `description_en` / `obp_note` / `obp_note_en` / `tasting` / `tasting_en` / `terroir` / `terroir_en` / `winemaking` / `winemaking_en` の衝突 | 🔴 **0 件**（すべて本レコード固有） |
| 🔴 `aging` の衝突 | **3 件。**`"18 months barrel (30% new oak)"` が **`bachelet-cote-de-nuits-2006`・`bachelet-gevrey-1991`（Domaine Denis Bachelet）**・**`bize-latricières-2021`（Domaine Simon Bize et Fils）** とバイト同一 |

✅ **したがって本生産者は「兄弟レコードの散文を丸ごと持たされている」故障型（型 b）ではない。**⚠️ **ただし `aging` は 4 レコード・3 生産者・4 アペラシオン（Bonnes-Mares / Côte de Nuits-Villages / Gevrey-Chambertin / Latricières-Chambertin）・vintage 1991〜2021 の 30 年幅にわたって同一値**であり、**個別取材の産物ではありえない。**`aging` の異なり数は 358 件中 219 種＝**定型文の再利用が全体的に起きている。**

### ② 🔴 **`subregion` と `terroir` が造り手・登記と矛盾する**

| フィールド | canonical | 一次側 | 判定 |
|---|---|---|---|
| `subregion` | `Chambolle-Musigny` | 🏛 SIRENE siège **Morey-Saint-Denis** ／ ✅ 「Le domaine est établi à **Morey-Saint-Denis**」 | 🔴 **contradicted**（ドメーヌ所在地として）。⚠️ 「アペラシオンの一部が Chambolle にある」という読みなら誤りではないが、**同じ `Bonnes-Mares` を持つ他 4 レコードは `subregion` に `Bonnes-Mares` 系の値を入れており、値の意味が canonical 内で揺れている** |
| `terroir` | 「ボンヌ・マール・グラン・クリュ、**シャンボール側**」 | ✅ 造り手は村を名指さず「**entre terres rouges et blanches**」。🏛 cadastre は `parcelle 266` を Chambolle 5・Morey 5 で返し**一意化しない**。🏛 AOC 区画図は mairie 寄託でオンライン非公開 | 🔴 **unsupported**（反証もできない） |
| `terroir`（土壌） | 「**赤みがかった**石灰岩・粘土土壌」 | ✅ ドメーヌ全体は「sol **brun** calcaire」、当該区画は「**entre** terres rouges **et blanches**」 | 🔴 **contradicted**（**赤と白の「あいだ」を「赤」に潰している**。しかも Prestige キュヴェの名は `« Les Terres Blanches »` ＝**白い土**である） |

### ③ 🔴 **フィールド単位の全数判定（supported 9 / unsupported 9 / contradicted 3）**

| フィールド | 値 | 判定 | 根拠 |
|---|---|---|---|
| `producer` | `Domaine Robert Groffier` | ⚠️ **incomplete** | 🏛 登記は `DOMAINE ROBERT GROFFIER PERE ET FILS` |
| `name` | `Bonnes-Mares` | ✅ supported | 🏛 CDC I |
| `vintage` | `2017` | ✅ supported | 🔍 実値（`"—"` 型ではない） |
| `country` / `region` | France / Burgundy | ✅ supported | 🏛 CDC IV.1°（Côte-d'Or） |
| `subregion` | Chambolle-Musigny | 🔴 **contradicted** | 上記 ② |
| `color` | Rouge | ✅ supported | 🏛 CDC III「vins tranquilles rouges」 |
| `classification` | `Bonnes-Mares Grand Cru` | ✅ supported | 🏛 CDC XII.2°（`grand cru` は表示義務）。⚠️ **ただしメニュー印字とバイト同一**（`CDX-135` の型） |
| `grapes` | `Pinot Noir 100%` | ✅ supported | ✅ 造り手「100% Pinot Noir」。🔴 **ただし AOC 要件ではない**（CDC V は 15% まで白 3 品種を許す） |
| `aging` | `18 months barrel (30% new oak)` | 🔴 **unsupported** | ✅ 造り手は非公表。**他 3 レコードとバイト同一の定型** |
| `winemaking` / `winemaking_en` | 「グロフィエの伝統的醸造。18ヶ月樽熟成（新樽30%）」 | 🔴 **unsupported** | 同上 |
| `description` / `_en`「シャンボール・ミュジニーの名門ドメーヌ」 | — | 🔴 **contradicted** | 🏛 SIRENE ／ ✅ 自称とも Morey-Saint-Denis |
| `description` / `_en`「ボンヌ・マールとレ・ザムルーズに優れた区画」 | — | ✅ supported | ✅ 造り手の全ラインナップに両方在り |
| `description` / `_en`「シャンボールとモレ・サン・ドニにまたがる」 | — | ✅ **supported** | 🏛 **CDC CHAPITRE Ier IV.1° 逐語** |
| `description` / `_en`「ミュジニーより力強く、シャンボールの繊細さ」 | — | 🔴 **unsupported** | 一次出典 0 件 |
| `description` / `_en`「2017年の豊かなヴィンテージ」 | — | 🔴 **unsupported** | 一次出典 0 件 |
| `tasting` / `tasting_en` | ダークチェリー・プラム・バイオレット・スパイス・ガリック・なめし革 | 🔴 **unsupported** | ✅ 造り手の語は「puissance / minéralité / garde」の 3 語のみ |
| `obp_note` / `obp_note_en` | 同上の香味語 ＋「傑出した一本」 | 🔴 **unsupported** | 同上 |
| `points` | `95` | 🔴 **unsupported** | 帰属先（評価者・媒体・日付）が無い。canonical 928 件中 262 件が `points` を持つ |
| `drinking_window` | `2025–2040` | 🔴 **unsupported** | 一次出典 0 件 |
| `dosage` | `N/A — Still Wine` | ✅ supported | 🏛 CDC III（vin tranquille） |
| `food_pairings` / `glassware` / `serving_temp` / `indicator` / `tags` / `obp_format` | — | — | 🔍 THÉSEUS の提供慣行であり事実主張ではない。判定対象外 |

🔴 **総括: JOIN は正しく、レコードは充実しているが、その充実の中身は「AOC 法令から演繹できる部分は正しく、造り手固有の部分はほぼ全て裏づけが無い」という構造をしている。**`exact` / `1.0` は本行でも正しさの情報を持たなかった。

### ④ ⚠️ **`Bonnes-Mares` を名乗る他 4 レコードは全て `vintage: "—"`（型 d）——本行の範囲外だが記録する**

| id | producer | vintage | フィールド数 | `grapes` |
|---|---|---|---|---|
| `leroy-bonnes-mares` | Domaine Leroy | 🔴 `"—"` | 27 | `None` |
| `auvenay-bonnes-mares` | Domaine d'Auvenay | 🔴 `"—"` | 23 | `None` |
| `roumier-bonnes-mares` | Domaine Georges & Christophe Roumier | 🔴 `"—"` | 23 | `None` |
| `hudelot-baillet-bonnes-mares` | Domaine Hudelot-Baillet | 🔴 `"—"` | 23 | `None` |

⚠️ **4 件とも `grapes` が `None`。**🔒 **本書は他生産者のレコードを一切変更せず、担当外として記録のみ行う。**

### ⑤ 🔍 **matcher について記録のみ**
- `evidence` の 3 行（トークン集合一致 ×2、`canonical に vintage 2017 実在（保有: 2017）`）は**いずれも本書の実測と一致する。**`_collision_risk: "LOW"` も**レコード数の観点では妥当**（候補 1 件）。
- 🔴 **ただし `_collision_risk` が見ているのは canonical 側の衝突だけで、造り手側の「同一 AOC 2 本」という現実の衝突は見えていない。**（→ `CDX-368`）
- 🔴 `proposed_canonical_cuvee_id: "cuvee:domaine-robert-groffier-bonnes-mares"` / `proposed_canonical_producer_id: "producer:domaine-robert-groffier"` は **canonical の実 `id`（`groffier-bonnes-mares-2017`）に dereference しない。**既知欠陥の再現。join キーとして使っていない。

---

## Sources

**✅ 造り手の署名層（⚠️ `domaine-groffier.com` — 2026-07-01 登録・許された 3 経路いずれも未閉鎖・Archive 捕捉 0。登記との住所＋役員 2 名の一致でのみ補強）**
- `https://domaine-groffier.com/`（HTTP 200 / 3,282,733 B / `<title>` = `Domaine Robert Groffier Père & Fils — Grands vins de Bourgogne`）。可視テキスト 7,593 字 ＋ 埋め込み i18n 辞書（FR/EN、`cd_*` / `pr_*` キー）。

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr` — `GROFFIER` total 55（陽性対照 `Domaine Arlaud` 4、陰性対照 0）。SIREN `330763426` / `807895990` / `832878458` / `320627102` / `778237123` / `323170662` / `442242368` の各詳細。
- `https://www.inao.gouv.fr/produit/bonnes-mares-7706`（HTTP 200 / 390,927 B）— **homologating act を本文で名指す**: `Décret n° 2011-1685 du 28 novembre 2011`, `JORF n°0277 du 30 novembre 2011 page 20164 texte n° 53`, `BO n°48 du 02 décembre 2011`。⚠️ `/produit/7706`（裸 ID）は 404。
- `https://www.legifrance.gouv.fr/loda/id/JORFTEXT000024874255`（WebFetch）— 題名・番号を確認。⚠️ CDC 本体は非収録。
- `https://extranet.inao.gouv.fr/fichier/PNOCDCBonnes-Mares.pdf`（HTTP 200 / `application/pdf` / 399,515 B）— ⚠️ **PNO 草案**。取り違え検査（`Bonnes-Mares` 折り畳み 17 回・他 AOC 名 ≤1 回）と抽出偽ゼロ対照（ハイフン／ダイアクリティカル／アポストロフィ）を通過。**「二つの裸整数」署名は収量条項 1 箇所のみ**で、本書が引用した条項（IV.1° / III / V / XII.2° / II）はいずれも汚染されていない。
- `cadastre.data.gouv.fr` communes `21133` / `21442` / `21295`（陰性対照 `99999` → 404 / 51 B）。⚠️ `numero` は**ゼロ詰めされない**。
- `geo.api.gouv.fr` — INSEE `21133` Chambolle-Musigny / `21442` Morey-Saint-Denis / `21295` Gevrey-Chambertin。
- `opendata.agencebio.org` — 陽性対照 `nom=arlaud` 10、陰性対照 `siret=99999999999999` 0。**Groffier は 6 SIRET ＋ 名称で 0。**

**🏢 機関発行者**
- Biodyvin `https://www.biodyvin.com/fr/liste-des-membres-biodyvin.html`（200 / 114,521 B）— 陽性対照 4 系統通過・`groffier` 0。
- Demeter `https://www.demeter.fr/adherents-sitemap.xml`（993 件）— 陽性対照 5 系統通過・陰性対照 404・`groffier` 0。

**⚠️ 到達したが事実の出典として使用しなかったもの**
- `grandsbourgognes.com` — **EC 事業者**（カート・価格・送料・`info@`）。hard prohibition #2 により事実の出典に用いない。**キュヴェ構成の傍証としても本文に引いていない。**
- `vigneron-independant.com` — 🔴 **陽性対照死亡**（`arlaud`/`trapet`/`groffier` が 62,000 B でバイト同一）。**不在も存在も主張しない。**
- `ttbonline.gov` COLA — 🔴 **陽性対照 `BOLLINGER` が B/F/E すべてで count 行を返さず、本文は CAPTCHA チャレンジ殻。不在を主張しない。**
- 検索エンジンの要約層（「1950 年代 / Jules Groffier」）— 一次資料ではないため採用せず、造り手の自己記述と食い違う点のみ `❓` に記録。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 全 8 実体を列挙し軸ごとに判定 ＋ ✅ 自称 | **95%** |
| Overview | ✅⚠️（2026 年サイト・経路未閉鎖） | **60%** |
| History | ✅⚠️ 自己記述のみ／🏛 世代の実在のみ裏づけ／⚠️ 創業譚が割れる | **45%** |
| Location | 🏛 **décret n° 2011-1685 を名指し、CDC 5 条項を条項単位で安全判定のうえ逐語引用** ＋ 🏛 cadastre ＋ 🏛 INSEE | **95%** |
| Farming | 🏛 3 登録簿すべて陽性・陰性対照つきで「未登録」を確定 ／ ✅⚠️ 思想のみ・技術詳細なし ／ 🔴 2017 年への時制制約を明示 | **75%** |
| Winemaking | 🔴 造り手が全面的に非公表。canonical の数値は定型と判明 | **35%** |
| Style | ✅⚠️ 造り手の 3 語のみ | **40%** |
| Important Cuvées | ✅⚠️ 全 12 キュヴェを機械的に列挙 ＋ 🔴 **OBP 行の分離不能を法令・データ両面から確定し物理ラベルタスクを起票** | **85%** |
| Canonical Conflict | 🔍 **31 フィールド全数を supported/unsupported/contradicted で判定 ＋ 928 レコード md5 照合** | **100%** |

reached_70: YES

**帯**: **Medium-High**。🏛 が独立に 6 系統（SIRENE / INAO 製品頁 / Légifrance / INAO CDC / cadastre / Agence Bio）、🏢 が 2 系統、いずれも対照つき。**中心命題（① JOIN は正しい ② CONTENT は混在 ③ OBP 行はメニューデータでは分離不能）はすべて一次資料と自前の計測で立っている。**
**天井の理由**: ✅ 層が**単一の 39 日齢ドメイン**しか無く、**許された 3 経路のいずれも閉じず、Archive 捕捉が 0 で日付証明も不可能**。造り手が醸造仕様を全面非公表であるため `Winemaking` / `Style` は構造的に上限に当たる。**これは調査の不足ではなく、証拠の側の上限である。**

---

## Open Questions

1. ❓🔴 **`Bonnes-Mares Grand Cru « Les Terres Blanches »` は 2017 年ミレジムに存在したか。**造り手は Amoureuses の分割を「Depuis le millésime 2022」と明記する一方、**Bonnes-Mares の Prestige については開始年を書いていない。**→ **本 OBP 行がどちらの本かは現物ラベル確認までは決まらない。**
2. ❓🔴 **2017 年ヴィンテージの申告主体はどの法人か。**🏛 `DOMAINE ROBERT GROFFIER PERE ET FILS`（`330763426`、活動中）と `GROUPEMENT GROFFIER PERE ET FILS`（`320627102`、**2019-07-16 廃止**）が**ともに 2017 年に活動中の 01.21Z 実体**だった。登記からは決まらない。
3. ❓ **`domaine-groffier.com` の真正性を閉じる経路。**mentions légales / SIRET の掲出、または機関（BIVB・ODG・Vignerons Indépendants のいずれか）からの外部リンクが確認できれば `✅` を無条件化できる。**2026-07-01 以前にドメーヌが別ドメインを持っていたか**も未解決（Archive 捕捉 0・ドメイン推測は禁止のため未探索）。
4. ❓ **canonical `aging: "18 months barrel (30% new oak)"` の出所。**造り手に無く、**3 生産者・4 レコードで共有される定型**。誰が最初に入れたか。
5. ❓ **canonical `points: 95` の帰属先**（評価者・媒体・日付）。
6. ❓ **Groffier の Bonnes-Mares 区画がどちらのコミューンにあるか。**AOC 区画図は mairie 寄託でオンライン非公開、cadastre は `numero` のみでは一意化しない。**mairie（Chambolle-Musigny / Morey-Saint-Denis）への照会が唯一の経路。**
7. ❓ **創業譚**——✅「XIXᵉ siècle / Frédéric Groffier」対 ⚠️ 検索要約層「1950 年代 / Jules Groffier」。**一次資料未取得。**
8. ❓ **TTB COLA における Groffier のラベル登録。**本セッションは CAPTCHA チャレンジで陽性対照が死亡。**別 session/IP での再試行が必要。**
