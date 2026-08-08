# Domaine Coche-Dury

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine Coche-Dury"` のレコードは 3 件ある。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者が現に公開している造り手署名層** → 🔴 **本件では 0 バイトである。§Identity で不在を証明する**
> `📄` **同一ドメインの旧サイトを Internet Archive から復元したもの** → 🔴 **本件では対象ドメインが存在しないため 0 件（§Sources に判断を明記）**
> `🏛` **公的登録・法令・認証機関**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ INAO の AOC Meursault cahier des charges ／ Agence Bio opendata ／ 米国財務省 TTB Public COLA Registry）
> `🏢` **業界の公的団体・機関発行**（BIVB＝Bureau Interprofessionnel des Vins de Bourgogne 公式サイトマップ）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:0434d98e5f` ＝ inventory index 290 / `source_line_no: 521`）
>
> ---
>
> 🔴 **① 本件は Batch 22 唯一の `match_state: exact` / `confidence: 1.0` 行である。結論は正しい。しかし evidence 文字列が述べる理由は誤っている。**
> 🔍 **格納されている evidence 行は `正規化トークン集合一致: 'Coche-Dury' ≡ 'Domaine Coche-Dury'` である。**
> 🔴 **これはトークン集合の「一致」ではない。`{coche, dury}` と `{domaine, coche, dury}` は等しくない。実際に成立しているのは `domaine` を除去したうえでの**包含**である（`normalized_producer` は `"coche dury"`）。**
> 🔍 **判定そのものは救われている —— canonical 383 生産者のうち `coche` を含むのは `Domaine Coche-Dury` ただ 1 件であり、包含の相手は一意に決まる。**🔴 **したがって「状態は正しいが理由の記述が誤っている」型（Batch 15–20 が繰り返し検出した形）であって、Batch 19 の false `exact` ではない。**
>
> 🔴 **② 第 2 evidence 行 `名称トークン集合一致: 'meursault' ≡ 'Meursault'` は、La Conseillante 型と同一の形である。**
> 🔍 **`_parts.appellation = "meursault"` / `_parts.appellation_display = "Meursault"` / `_parts.printed_rest = "Meursault"` / `normalized_cuvee = "Meursault"` —— 同じ 1 語が 4 つのフィールドに入っている。**
> 🔍 **相手の canonical レコード `coche-dury-meursault-2013` の `name` も `"Meursault"` である。**
> 🔴 **すなわち「キュヴェ名」を読むダウンストリームは、アペラシオン名をキュヴェ名として受け取る。La Conseillante 担当が今バッチで報告した形と同型であることを確認した。**⚠️ **ただし本件は Bourgogne であり、村名がそのままワイン名になるのは**正しい表示**でもある。誤りは「値」ではなく「同じ値が cuvée 欄と appellation 欄の両方に置かれ、区別できなくなっている」ことにある。** → §Canonical Conflict ③
>
> 🔴 **③ `_parts.label = null` は `absent` である。ラベル現物で決着した。**
> 🏛 **米国 TTB Public COLA Registry から、承認済みラベル画像 3 枚を実体取得した（各画像とも新規セッションで取得し md5 は 3 種すべて相異）。**
> 🏛 **村名ムルソー（COLA `14145001000022`、画像 `CocheDuryMeursaultVillagesFront.jpg`、md5 `d124615994297f0971fb9fd02e95d369`）に刷られているのは上から `MISE EN BOUTEILLES À LA PROPRIÉTÉ` → `PRODUIT DE FRANCE` → **`Meursault`** → `APPELLATION MEURSAULT CONTRÔLÉE` → `WHITE BURGUNDY WINE` → `J.-F. COCHE-DURY` → `PROPRIÉTAIRE-VITICULTEUR À MEURSAULT (CÔTE-D'OR)` → `ALC. 12.5% BY VOL.` の 8 要素のみで、**クリマ／リュー＝ディ行は存在しない**。**
> 🏛 **同じテンプレートの兄弟（COLA `14145001000021`、画像 `CocheDuryMeursaultRougeotsFront.jpeg`、md5 `a4e04932457e31d28c551f4288c09c46`）には、`APPELLATION MEURSAULT CONTRÔLÉE` の直下に **`LES ROUGEOTS`** の 1 行が入る。デザインは完全に同一で、その 1 行だけが増える。**
> 🔴 **すなわちこのドメーヌのラベル書式には**リュー＝ディ行が設計上存在する**。村名ムルソーはその行を空にしている。ラベル・テンプレート対照の答えは「兄弟は刷る／このワインは刷らない」ではなく、「**このワインには刷るべき小地名が無い**」である。**
> 🔍 **メニュー節内対照も同じ方向を指す。`FRANCE | WHITE > BURGUNDY` 節 154 行のうち 101 行が `_parts.label` を持ち、53 行が `null` である。この節は小地名を持つ行を `'Les Luchets,' Meursault` のように**引用符つきで前置して刷る**慣行を持っており、同じ Roulot が `Meursault`（label=null）と `'Les Luchets,' Meursault`（label=`Les Luchets`）の**両方**を出している。転記経路は小地名を運べる。運ぶものが無かっただけである。**
> → 🔴 **`unprinted` でも `section_carried` でもない。名前から推論したのではなく、**ラベル画像 2 枚の差分**と**節内 154 行の慣行**で決めた。→ `absent`。**
>
> 🔴 **④ ただし残余リスクを 1 つ明示しておく —— 公的登録の側では、この区別は実際に潰れている。**
> 🏛 **COLA `14145001000021`（実体は Les Rougeots）と `14145001000022`（実体は村名）は、いずれも `7. FANCIFUL NAME` が**空欄**、`14. WINE APPELLATION IF ON LABEL` が**ともに `MEURSAULT`** である。構造化フィールドだけを読むと 2 本は同一に見え、区別できるのは添付ラベル画像だけである。**
> 🏛 **さらに COLA `14283001000157` は `14. WINE APPELLATION` が `MEURSAULT`・fanciful 空欄でありながら、添付画像のファイル名は `15 Coche Dury Meursault Perrieres front.jpg`（＝プルミエ・クリュ）である。**
> 🔴 **したがって「アペラシオン欄にムルソー・キュヴェ欄が空」という状態は、村名・リュー＝ディ・プルミエ・クリュの**3 段すべて**を吸い込みうる。OBP 行の `absent` 判定はメニュー節内慣行によって支えられているのであって、`label = null` それ自体は何も保証しない。** → §Canonical Conflict 工学的所見

> 🔴 **⑤ 生産者著作層（`✅`）は 0 バイトである。「見つからなかった」ではなく「存在しないことを確かめた」。**
> 🔴 **`coche-dury.com` は実在し HTTP 200 を返すが、内容はフランスのレジストラ **Solidnames** によるドメイン売買・管理の宣伝ページである（`<title>` は空、外部リンクは `solidnames.fr` / `solidplaces.fr` のみ）。**
> 🏛 **WHOIS: `Creation Date: 2024-05-19T21:48:25Z` / `Registrar: Key-Systems GmbH` / `Registrant Organization: REDACTED FOR PRIVACY` / NS は `NS1-3.DNSRES.NET`。**🔴 **2024 年登録であり、2013 年のボトルとは何の関係もない。**
> 🔴 **`cochedury.com` は GoDaddy の `forsale.godaddy.com` へ 301 する売出し中ドメイン（`Creation Date: 2011-02-24` / `Domains By Proxy, LLC` / US）。**
> 🔴 **`coche-dury.fr` / `domaine-coche-dury.com` / `coche-dury.net` は DNS 解決しない。**
> ⚠️ **Ulysse Collin 担当が今バッチで報告した「1 文字違いドメインの AI 生成偽公式サイト」は、本件では**発見されなかった**。本件で見つかったのは偽サイトではなく**レジストラのパーキング**である。仮説（沈黙する生産者ほど情報の空白が捏造で埋まる）は本件では**再現しなかった**。ただし `coche-dury.com` は日本語・英語圏の検索から「公式サイトらしきもの」として到達しうるため、`CDX-43` の亜種として記録する。** → §Staff Notes ⚠️
>
> 🔴 **⑥ 機関も代弁していない。これが本件の中心的な測定結果である。**
> 🏢 **BIVB（ブルゴーニュワイン公式生産者間組織）の公式サイトマップ 4,194 URL を全件走査した。`winegrowers-and-expertise/passionate-men-and-women/` 配下の生産者フィッシュは **1,167 件**、うち `meursault-21190` は **53 件**である。**
> 🔴 **その 53 件に `Coche-Dury` は無い。**一方、同じ 53 件に **`roulot`**（同格のムルソー名門）と **`coche-bizouard-alain`**（同姓の別生産者）と **`michelot`** は在る。**
> 🔴 **すなわち「BIVB が Meursault を薄くしか収録していない」のではない。**53 軒を収録したうえで Coche-Dury だけが居ない**。陽性対照が同一村・同一姓で 2 件成立している。**
> 🔴 **Batch 21 の仮説「ドシエ品質の予測子は、機関がその生産者を代弁して発信しているか否かであって、知名度でも価格でもない」に対し、本件は**予測どおりの陰性**を返した。$4,400 という本バッチ最高価格、世界的知名度、それでも `✅` も `🏢` も空である。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run では**開いていた**。陽性対照 `https://www.ttb.gov/` は HTTP 200 / 118,519 バイトの実 HTML、`publicSearchColasBasic.do` も 200 で、検索 POST・詳細頁・ラベル画像すべてが challenge 無しで通った。**🔴 **これは `CDX-46` / `D-2026-08-08-07` の「session-scoped」判定と整合する。他の run へ一般化しない。**
> ⚠️ **② ラベル画像キャッシュ不具合（同一セッション内で前回リクエストの画像が返る）は本 run では**再現しなかった**。ただし予防手順は守った —— 画像 1 枚ごとに cookie jar を破棄して新規セッションを張り、md5 を取った。3 枚の md5 はすべて異なる。**
> ⚠️ **③ INAO の cahier des charges は、取得できたのが 2025 年 6 月 11・12 日の全国委員会意見に基づく **PNO（procédure nationale d'opposition）版**である。本文冒頭に `Cette modification du cahier des charges ne saurait préjuger de la rédaction finale` と明記された**非最終稿**であり、改定提案が太字・取消線で本文中に混在する。`pdftotext` では書式が落ちるため、**どの語が提案でどの語が現行かを本書は分離できていない**。**
> ⚠️ **したがって規約由来の数値は「AOC Meursault の規約が定める水準」としてのみ記し、**2013 年産のこのボトルの属性として断定しない**。なお同 PDF は現行の根拠を自ら明記している —— 🏛 `homologué par le décret n° 2011-1689 du 28 novembre 2011, JORF du 30 novembre 2011`。2013 年収穫に適用されるのはこの 2011 年版である。**
> ⚠️ **④ `D-2026-08-08-03` の強化版テスト（「1 頁目が正しい」ではなく「文書全体の AOC 名集合が単一」）を実施した。全 19 頁・62,415 文字を走査し、`appellation d'origine contrôlée « … »` 形で現れる AOC 名は `MEURSAULT` / `Meursault` のみ、他アペラシオンの混入は 0 件。**合格**。**
> ⚠️ **⑤ HVE 公式 annuaire は URL が HTTP 404 で、本 run では**未取得**。「HVE を持たない」とは言えない。`not retrieved` であって `not registered` ではない。**
> ⚠️ **⑥ 2013 年産固有の技術数値（収穫日・収量実績・アルコール分・樽比率）は**どこからも取れていない**。近接ヴィンテージや他キュヴェの値を代入していない。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Coche-Dury`**（`producer_heading` / `producer_or_brand`）＋ `classification_text: "Meursault"` ＋ `vintage_text: "2013"` ＋ `ignored_trailing_numeric: "4400"`。🔴 **`product_name` は空文字列**（`research/out/t-01/inventory.json` index 290）<br>🔍 原文行: `2013\t\tMeursault\t\t\t\t\t\t\t\t4400`（`beverage_menu_bottles.doc` / `source_line_no: 521` / セクション開始頁 12） |
| **canonical 表記** | 🔍 **`Domaine Coche-Dury`**（3 レコードすべてで同一。表記ゆれ無し） |
| 🔴 **ラベル実物の文字列** | 🏛 **村名ムルソー: `Meursault` ／ `APPELLATION MEURSAULT CONTRÔLÉE` ／ `WHITE BURGUNDY WINE` ／ **`J.-F. COCHE-DURY`** ／ `PROPRIÉTAIRE-VITICULTEUR À MEURSAULT (CÔTE-D'OR)`**<br>🔴 **ラベルは `Domaine` を冠さない。刷られているのは `J.-F. COCHE-DURY` である**<br>🏛 **プルミエ・クリュ: `Meursault-Perrières` ／ `APPELLATION MEURSAULT 1ᵉʳ CRU CONTRÔLÉE` ／ `J.-F. COCHE-DURY` ／ `ALC. 13% BY VOL.`** |
| 🔴 **法人（🏛 公的登録）** | 🏛 **`COCHE-DURY` ／ SIREN `408788461` ／ SIRET（siège）`40878846100015` ／ TVA `FR21408788461`**<br>🏛 **`nature_juridique 5202`（société en nom collectif＝SNC）／ NAF `01.21Z`（naf25 `01.21Y`）＝ブドウ栽培 ／ `etat_administratif: A`（活動中）**<br>🏛 **住所 `25 RUE CHARLES GIRAUD 21190 MEURSAULT` ／ 座標 `46.9749536847912, 4.7810371800769` ／ commune code `21412`**<br>🏛 **`date_creation: 1996-07-01` ／ 事業所の `date_debut_activite: 2008-01-01`**<br>🏛 **`nombre_etablissements: 1`（開設中 1）—— 事業所は 1 つだけである**<br>🏛 **`tranche_effectif_salarie: "11"` ／ `annee_tranche_effectif_salarie: "2023"` ／ `caractere_employeur: "O"`**<br>🏛 **`liste_idcc: ["7024"]`（農業系の労働協約が登録されている）**<br>🔴 🏛 **`complements.est_bio: false` ／ `liste_id_bio: null`**<br>🏛 **`finances: null`（SNC は財務公示義務が無く、売上・利益は公表されていない）**<br>🏛 **INSEE 更新 `2025-12-06` ／ RNE 更新 `2026-07-21`** |
| 🔴 **役員（🏛 RNE、現時点）** | 🏛 **`COCHE RAPHAËL DANIEL JEAN-NOËL`（生年月 `1982-01`）— `Gérant et associé indéfiniment et solidairement responsable`**<br>🏛 **`RACINES`（SIREN `981315807`、法人）— 同じく `Gérant et associé indéfiniment et solidairement responsable`**<br>⚠️ 🔴 **これは**現在**の登録状態であり、2013 年時点の体制ではない。§History 参照 |
| 🔴 **関係法人** | 🏛 **`RACINES` ／ SIREN `981315807` ／ SAS（`5710`）／ NAF `66.30Z`（資産運用管理）／ `date_creation: 2023-10-18` ／ 住所は Coche-Dury と同一 `25 RUE CHARLES GIRAUD 21190 MEURSAULT`**<br>🏛 **`Président de SAS`: `COCHE RAPHAËL DANIEL JEAN-NOËL`（1982）／ `Directeur Général`: `COCHE (GAUFFROY) CHARLINE`（1988）**<br>🔴 **2023 年設立。2013 年のボトルとは無関係である** |
| **ドメイン** | 🔴 **ドメーヌ自身のサイトは存在しない**（上記 ④・下表参照） |
| **canonical id** | 🔍 **3 件**: `coche-dury-meursault-2013` ／ `coche-dury-corton-charlemagne` ／ `coche-dury-perrieres`（§Canonical Conflict） |
| **store 層 shell** | 🔍 **2 段しか無い** —— `rs:pro:2101782ac944524b`（`level: product`）と `rs:rel:941e234644121fee`（`level: release`）。🔴 **`level: producer` の shell は存在しない**（shells.json 全 1,047 件の内訳は producer 120 / product 442 / release 485）。両 shell とも `canonical: {"producer_id": "producer:domaine-coche-dury"}`、`identity_basis: source_exact`、`verification_status: unverified`、`source_lines` は 521 の 1 本のみ |
| **matcher 出力** | 🔍 `research/out/t-01/mapping.json` index 250 ＝ `{"source_line_no": 521, "resolved_to": "research_shell", "shell_id": "rs:pro:2101782ac944524b", "canonical": {"producer": "producer:domaine-coche-dury"}}`。🔴 **`canonical` は空ではない。Rieussec 型（absent everywhere）でも William Fèvre 型（matcher にだけ id がある）でもなく、`hit` である** |

### 🔴 生産者著作層が存在しないことの証明

| ドメイン | DNS | HTTP | 実体 | 判定 |
|---|---|---|---|---|
| 🔴 **`coche-dury.com`** | 🔴 **解決する**（`5.22.145.16` / `5.22.145.121`、IPv6 `2a00:18e0:5:2:...`） | 🔴 **200 / 4,197 バイト** | 🔴 **レジストラ Solidnames のドメイン売買・管理宣伝ページ。`<title>` は空。本文はフランス語で `Ce nom de domaine a été déposé par l'un des clients de Solidnames, « registrar » spécialisé dans la surveillance, le rachat et la gestion de noms de domaine.`** | 🔴 **生産者著作ではない。`CDX-43` 亜種として記録** |
| ❌ **`cochedury.com`** | 解決する（GoDaddy 系） | **403 → `forsale.godaddy.com`** | **売出し中の駐車ドメイン。`Creation Date: 2011-02-24` / `Domains By Proxy, LLC` / US** | ❌ **実体無し** |
| ❌ **`coche-dury.fr`** | ❌ **解決せず** | — | — | ❌ |
| ❌ **`domaine-coche-dury.com`** | ❌ **解決せず** | — | — | ❌ |
| ❌ **`coche-dury.net`** | ❌ **解決せず** | — | — | ❌ |

🔴 **すなわち Coche-Dury は「サイトを畳んだ生産者」ではなく「自分のサイトを一度も持たなかった生産者」である。**
🔴 **そして Rieussec と違い、代わりに発信する親会社も存在しない。SNC は独立の家族会社であり、上位に持株会社は無い（`nombre_etablissements: 1`、`dirigeants` に企業は `RACINES` のみで、それも 2023 年設立の同一住所・同一人物の資産管理法人である）。**

### ⚠️ 🔴 同名・近名の別事業者（`CDX-43`）—— **`Coche` はムルソーの姓であり、村内に複数の生産者が現存する**

🏛 **企業登録を `Coche Meursault` で引くと 21190 Meursault 所在で 8 件が返る。**

| 🏛 SIREN | 名称 | NAF | 住所 | `est_bio` | 判定 |
|---|---|---|---|---|---|
| 🔴 **408788461** | 🔴 **COCHE-DURY** | **01.21Z** | **25 rue Charles Giraud** | 🔴 **false** | 🔴 **本ドシエの対象** |
| ⚠️ **412782179** | ⚠️ **DOMAINE COCHE FABIEN** | **01.21Z** | **5 rue de Mazeray** | 🔴 **true** | 🔴 **別の生産者。有機認証を**持つ**。混同の最大の罠** |
| ❌ **449646827** | **MAISON COCHE FABIEN** | 46.34Z（卸） | 5 rue de Mazeray | false | ❌ 上記の商社部門 |
| ❌ **982164402** | **GFA FABIEN COCHE** | 68.20B | 5 rue de Mazeray | false | ❌ 同家の農地保有会社（2023 設立） |
| ❌ **306351636** | **GEORGES COCHE** | 01.21Z | 4 rue du Cromin | false | ❌ 別のブドウ栽培者 |
| ❌ **778232769** | **DEBORD COCHE** | 01.1G | 21190 Meursault | false | ❌ 別事業者 |
| ❌ **331482927** | **ALAIN COCHE** | 68.20B（不動産） | 9 rue André Ropiteau | false | ❌ ワインではない |
| ❌ **433935350** | **SCI AU CREUX DU COCHE** | 68.20B | 2 rue de la Gare | false | ❌ 不動産。社名の `Coche` は姓ですらない可能性 |

🔴 **さらに `Coche-Bizouard` は企業登録の名称検索では 0 件だが、実在する（旧称・現名称の差と思われる）。証拠は 2 系統ある:**
🏛 **TTB COLA に `EARL ALAIN COCHE-BIZOUARD`（permit `DC-I-297`）、`ALAIN COCHE BIZOUARD` / `COCHE BIZOUARD`（permit `PA-I-15121`、キュヴェ `LORMEAU` / `LE LIMOZIN`）が多数登録されている。**
🏢 **BIVB 公式生産者名鑑にも `coche-bizouard-alain-meursault-21190` のフィッシュが実在する。**
🔴 **つまり `Coche-Bizouard` は「BIVB に載っているムルソーの Coche」であり、`Coche-Dury` は「BIVB に載っていないムルソーの Coche」である。この非対称が本件の核心である。**

⚠️ 🔴 **`%COCHE%` によるワイルドカード検索は、ワインと無関係の `RICOCHET CELLARS`（カリフォルニア、`BWN-CA-15533`）も拾う。部分一致だけで同定してはならない。**

---

## Overview

🔴 **本節は薄い。ドメーヌ自身による自己規定・理念・規模の記述は、公的にも私的にも 1 バイトも公開されていない。**

🏛 **公的登録から言えることは以下に限られる —— Domaine Coche-Dury は、フランス・ブルゴーニュ、コート・ド・ボーヌのムルソー村（Côte-d'Or 県 21190）に本拠を置く、**société en nom collectif（SNC、合名会社）**として登記された家族経営のブドウ栽培事業者である（SIREN `408788461`、NAF `01.21Z`）。**

🏛 **事業所は 1 つだけで、登記住所と生産の場所が分かれていない（Rieussec のように「登記は都市部・生産は村」という二重構造を取らない）。**
🏛 **2023 年基準の従業者規模区分は `11`（INSEE の区分コード）で、雇用者である（`caractere_employeur: "O"`）。**
🏛 **法人としての売上・利益は公表されていない（SNC には公示義務が無く、API の `finances` は `null`）。**

🏛 **ラベルの自称は `PROPRIÉTAIRE-VITICULTEUR À MEURSAULT (CÔTE-D'OR)`（＝ムルソーの自作農・栽培者）であり、ネゴシアンではないことを自ら宣言している。**
🏛 **さらに `MISE EN BOUTEILLES À LA PROPRIÉTÉ`（元詰め）を刷る。**
🔴 **この 2 行は「ドメーヌ元詰めの自作農」という以上のことを言っていない。それがドメーヌ自身が公に述べていることのほぼ全部である。**

⚠️ **canonical の `description` は「ムルソー最高の生産者」「低収量、厳格な選果、長期樽熟成（18〜24ヶ月）、手作業のみ」等を記すが、**本書はこれらの出典を確認できていない**。§Canonical Conflict ① と §Staff Notes ⚠️ を参照。**

---

## History

🔴 **本節は登記の年表しか持たない。創業年・世代交代の経緯は、公的資料からは取れていない。**

### 🏛 登記による確定事項

| 年月日 | 事実 | 出典 |
|---|---|---|
| **1996-07-01** | 🏛 **法人 `COCHE-DURY`（SIREN 408788461）が創設された** | INSEE/RNE |
| **2008-01-01** | 🏛 **siège 事業所（SIRET 40878846100015）の `date_debut_activite`** | INSEE/RNE |
| **2023-10-18** | 🏛 **`RACINES`（SAS、SIREN 981315807）が同一住所に設立。`Président` = Raphaël Coche、`Directeur Général` = Charline Coche（旧姓 Gauffroy）** | INSEE/RNE |
| **現時点（RNE 更新 2026-07-21）** | 🏛 **`COCHE-DURY` の gérant は Raphaël Daniel Jean-Noël Coche（生年月 1982-01）と法人 `RACINES` の 2 者** | INSEE/RNE |

⚠️ 🔴 **`date_creation: 1996-07-01` を「創業年」と読んではならない。**これは現在の法人格が登記された日であり、ブドウ栽培の開始年ではない。フランスの登記は法人設立日しか持たない。**
⚠️ 🔴 **canonical 3 レコードはいずれも `founded_year: 1920` を持ち、`confidence_note` に `Founded in the 1920s by Léon Coche but exact year not specified` と自ら書いている。**本書はこの 1920 年を裏づける一次資料を取得できていない**。§Staff Notes ⚠️ ②。**

### ⚠️ 世代交代について本書が言えること・言えないこと

🏛 **言えること: 現在の gérant は 1982 年生まれの Raphaël Coche であり、登記上の代表者は彼である。**
🏛 **言えること: 米国 TTB に登録されたブランド名は年代とともに `J.F. COCHE-DURY` 系（`J.F` / `J-F` / `J. F.` / `J.-F.` の表記ゆれ多数）と `DOMAINE COCHE-DURY` 系と `COCHE DURY` 系が併存し、**2000 年の登録から 2020 年の登録まで一貫して `J.-F.` 名義が使われ続けている**（例: COLA `08032001000050`、承認日 2020-10-09、ブランド `J.- F. COCHE-DURY`）。ラベル上の名義は代替わりによって書き換えられていない。**
🔴 **言えないこと: Jean-François Coche が引退した年、Raphaël への継承が完了した時期、2013 年収穫時点で誰が醸造の責任者だったか。**⚠️ **canonical は「2010 年引退」と記すが、本書はこれを一次資料で確認できていない。§Staff Notes ⚠️ ③。**

⚠️ 🔴 **ドメーヌ名 `Coche-Dury` の複合姓（Coche 家と Dury 家の婚姻に由来する形）についても、公的資料からは裏が取れていない。ブルゴーニュの複合姓の一般則から推測することはしない。**

---

## Location

### 🏛 座標まで確定している

| 項目 | 値 | 出典 |
|---|---|---|
| **国** | **France** | 🏛 INSEE |
| **地域圏** | **Bourgogne-Franche-Comté**（région code `27`） | 🏛 INSEE |
| **県** | **Côte-d'Or**（`21`） | 🏛 INSEE |
| **村（commune）** | 🔴 **Meursault**（INSEE commune code `21412`、郵便番号 `21190`） | 🏛 INSEE |
| **番地** | 🔴 **25 rue Charles Giraud** | 🏛 INSEE |
| **座標** | 🔴 **`46.9749536847912, 4.7810371800769`** | 🏛 INSEE |
| **EPCI** | `200006682` | 🏛 INSEE |

### 🏛 AOC Meursault の法的な地理（cahier des charges 由来）

🏛 **`La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Meursault dans le département de la Côte-d'Or.`**
🔴 **すなわち AOC Meursault は**ムルソー村 1 村のみ**で完結する。収穫・醸造・熟成のすべてが村内で行われなければならない。**

🏛 **村内の区画境界（aire parcellaire）は、村名については **2000 年 5 月 25・26 日**、プルミエ・クリュについては **2001 年 9 月 5・6 日**の全国委員会で承認され、図面はムルソー村役場に寄託されている。**
⚠️ **したがって「Coche-Dury がどの地筆を持っているか」は、村役場の紙資料に当たらないと確定しない。本書は未取得。**

🏛 **`aire de proximité immédiate`（醸造・熟成に限った例外区域）は Côte-d'Or 県の 120 超のコミューンと Rhône 県・Saône-et-Loire 県等に及ぶ広大なもので、Aloxe-Corton・Puligny-Montrachet・Monthelie・Pommard・Auxey-Duresses を含む。**
🔍 **これは Coche-Dury が TTB に登録している他アペラシオン（Monthélie、Auxey-Duresses、Pommard、Puligny-Montrachet、Corton-Charlemagne、Volnay、Bourgogne）をムルソーの蔵で醸造・熟成できる法的根拠にあたる。**⚠️ **ただし実際にムルソーの 1 事業所で全部を醸造しているかは、登記の `nombre_etablissements: 1` から**推測できるだけ**で確認していない。**

### 🏛 AOC Meursault のプルミエ・クリュ・クリマ公式リスト（19 件）

🏛 **cahier des charges `II. - Dénominations géographiques et mentions complémentaires` の `LISTE DES CLIMATS`:**

`Blagny` ／ `Charmes` ／ `Clos des Perrières` ／ `Genevrières` ／ `La Jeunellotte` ／ `La Pièce sous le Bois` ／ `Le Porusot` ／ `Les Bouchères` ／ **`Les Caillerets`** ／ `Les Cras` ／ `Les Gouttes d'Or` ／ `Les Plures` ／ `Les Ravelles` ／ `Les Santenots Blancs` ／ `Les Santenots du Milieu` ／ **`Perrières`** ／ `Porusot` ／ `Sous Blagny` ／ `Sous le Dos d'Ane`

🔴 **重要 —— `Les Rougeots` はこのリストに**無い**。したがって `Meursault Les Rougeots` はプルミエ・クリュではなく、村名 AOC に地籍リュー＝ディ名を添えた表示である。**
🔴 **同様に、TTB に現れる `Les Vireuils`（COLA 詳細のシリアル `14CDMV` が示唆）や `Les Enseignères`（Puligny-Montrachet 側）もクリマ・リストの外にある。**

🏛 **地質の記述（cahier des charges `X. - Lien`）: プルミエ・クリュの区画は `sur la partie basse des versants, où les sols sont moyennement fertiles et sont développés sur les « calcaires de Chassagne » ou les marnes du Jurassique moyen, et localement sur les épandages graveleux du piémont`。**
🏛 **気候: `Le climat est dominé par une tendance océanique fraîche` ／ 年間降水量 `environ 750 millimètres` ／ 年平均気温 `10,5°C` ／ モルヴァン山塊の東側でフェーン効果による熱的優位と降水不足。**
⚠️ **これらは AOC 全体の記述であり、Coche-Dury の区画に固有の値ではない。**

---

## Farming

🔴 **本節は「法が定める最低条件」と「認証登録簿の不在」で構成される。**ドメーヌの実際の栽培方法は 1 項目も取れていない。**

### 🔴 🏛 有機・ビオディナミ認証: **登録が無い（陽性対照つきで確定）**

| 経路 | クエリ | 結果 |
|---|---|---|
| 🔴 **Agence Bio opendata（対象）** | `?siret=40878846100015` | 🔴 **`{"nbTotal":0,"items":[]}`** |
| ✅ **Agence Bio opendata（陽性対照）** | `?siret=41278217900011`（= **DOMAINE COCHE FABIEN**、同一村・同一姓・INSEE `est_bio: true`） | ✅ **`nbTotal: 1` ／ `numeroBio 16237` ／ 認証機関 `Bureau Alpes contrôles` ／ `etatCertification: ENGAGEE` ／ `activites: ["Production","Préparation"]`** |
| 🔴 **INSEE/RNE（対象）** | SIREN `408788461` | 🔴 **`complements.est_bio: false` ／ `siege.liste_id_bio: null`** |

🔴 **陽性対照が同一村・同一姓・同一 NAF で通っている。したがって「登録簿が届かない」のではなく「Coche-Dury が登録簿に居ない」である。**

🔴 **`CDX-78` 対策の実施状況: 本 run では Agence Bio・INSEE ともに JSON API（UTF-8）から取得しており、ダウンロードした登録簿を `grep` していない。latin-1 CSV 経路そのものを使っていないため、当該欠陥は発生していない。**
🔴 **ただしブリーフの第 2 の偽陰性機構（名称キーの登録簿が別商号の生産者を取りこぼす）は**本 run で再現した** —— Agence Bio の `?nom=coche` は 27 件を返すが、その中に **`DOMAINE COCHE FABIEN` は含まれない**（`COCHELIN`・`COCHET`・`COCHENNEC` 等が並ぶ）。SIRET 照会では 1 件で確実に当たる。**名称照会は使ってはならない**ことが実測で確認された。**

⚠️ **HVE（Haute Valeur Environnementale）の公式 annuaire は本 run で HTTP 404 のため**未取得**。`not retrieved` であって `not registered` ではない。**
⚠️ **Demeter / Biodyvin（ビオディナミ認証団体）は本 run で**未照会**。**
⚠️ 🔴 **したがって本書が言えるのは「Agence Bio の有機登録簿に居ない」までである。「ビオディナミではない」とは**言っていない**（ビオディナミの実践は有機登録を必ずしも伴わない）。しかし逆に「ビオディナミである」と言う根拠も 1 つも無い。**

### 🏛 AOC Meursault が法的に課している栽培条件

⚠️ **以下は AOC の規約が全生産者に課す条件であり、Coche-Dury 固有の選択ではない。また PNO 版からの抽出のため、改定提案が混じっている可能性がある（§調査上の制約 ③）。**

| 項目 | 規約の定め |
|---|---|
| **品種（白）** | 🏛 主要品種 `chardonnay B` と `pinot blanc B`。加えて `Aligoté B` / `Melon B` / `Sacy B` が INAO・ODG・事業者間の協定署名を条件に認められる |
| **品種の比率** | 🏛 `Aligoté B, Melon B, Sacy B` と `César N` は**栽培面積の 10% かつ 1 ha まで** |
| **植栽密度** | 🏛 **最低 9,000 本/ha**、畝間 ≤1.25 m、株間 ≥0.50 m |
| **剪定（白）** | 🏛 短梢（cordon de Royat / 双腕コルドン）で**1 株あたり眼数 ≤10**、または長梢ギュイヨ・サンプルで **≤8** |
| **葉面高** | 🏛 畝間の **0.6 倍以上**、下限は地上 0.30 m 以上 |
| **最大平均収穫量（白）** | 🏛 **10,500 kg/ha** |
| **欠株率** | 🏛 **20% まで** |
| **草生** | 🏛 **枕地（tournières）の半分以上の恒久草生が義務** |
| **土壌** | 🏛 **表土・下層土・形態の実質的改変は禁止**（通常の deep ploughing を除く） |
| **灌漑** | 🔴 🏛 **`L'irrigation est interdite.` —— 灌漑は禁止** |
| **フラベサンス・ドレ対策** | 🏛 植栽・補植は温湯処理等の健全苗で行う。フィトプラズマ黄化症の発症株は翌年 3 月 31 日までに抜根 |

### 🏛 収量と成熟度

| 区分 | 収量 | 上限収量（butoir） | 最低糖度 | 最低自然アルコール |
|---|---|---|---|---|
| **AOC Meursault 白** | 🏛 **57 hl/ha** | 🏛 **64 hl/ha** | 🏛 **178 g/L** | 🏛 **11%** |
| **AOC Meursault 赤** | 🏛 50 hl/ha | 🏛 58 hl/ha | 🏛 180 g/L | 🏛 10.5% |
| **Premier Cru 白** | 🏛 **55 hl/ha** | 🏛 **62 hl/ha** | 🏛 **187 g/L** | 🏛 **11.5%** |
| **Premier Cru 赤** | 🏛 48 hl/ha | 🏛 56 hl/ha | 🏛 189 g/L | 🏛 11% |

🏛 **若木は、定植の翌々年（7/31 までに定植した場合）から AOC を名乗れる。**

⚠️ 🔴 **canonical の「低収量」という記述について: 本書は Coche-Dury の**実際の収量**を 1 度も取得していない。上表は AOC の上限であって、このドメーヌの実績ではない。**

---

## Winemaking

🔴 **本節は極めて薄い。ドメーヌ自身が公表した醸造の記述は存在しない。取れたのは「ラベルに刷られた文言」と「規約が課す条件」だけである。**

### 🔴 ラベルに刷られている造り手由来の文言（🏛 経由で取得した造り手著作テキスト）

🏛 **`Les Rougeots` のラベル右下に **`CE VIN N'A PAS SUBI DE FILTRATION`** が刷られている（COLA `14145001000021` の添付画像を実読）。**
🏛 **同じ文言は COLA `14038001000236`（`DOMAINE J.F. COCHE-DURY` / Corton-Charlemagne / vintage 2001）の第 19 欄「外国語表記の翻訳」に申告されている —— `TRANSLATION OF "CE VIN N'A PAS SUBI DE FILTRATION" IS "THIS WINE HAS NOT BEEN FILTERED"`。**
🔴 **すなわち**このドメーヌの一部のワインは無濾過で瓶詰めされ、その旨をラベルに明示している**。これは造り手自身の文言であり、第三者の評言ではない。**
🔴 **⚠️ ただし決定的な留保がある —— **村名ムルソーのラベル（`14145001000022`）には、この 1 行が刷られていない**。取得した画像を実読して確認した。したがって「Coche-Dury は無濾過である」と一般化してはならない。確認できたのは `Les Rougeots` と Corton-Charlemagne（2001）である。**

### 🏛 アルコール分（ラベル申告値）

| ワイン | ALC | 出典 |
|---|---|---|
| **Meursault（村名）** | 🏛 **12.5% BY VOL.** | COLA `14145001000022` 画像＋第 13 欄 |
| **Meursault-Perrières** | 🏛 **13% BY VOL.** | COLA `14163001000713` 画像 |
| **Corton-Charlemagne（vintage 2001）** | 🏛 **13**（第 13 欄） | COLA `14038001000236` |

⚠️ 🔴 **これらは**それぞれのラベルが承認された時点**の値であり、**2013 年産の値ではない**。村名ムルソーの COLA `14145001000022` は第 15 欄「ラベル上のヴィンテージ」が**空欄**であり、どの年の瓶に貼られたかを特定できない。2013 のアルコール分は**未取得**である。**

### 🏛 規約が課す醸造条件（AOC 全体）

🏛 **`Les vins sont vinifiés conformément aux usages locaux, loyaux et constants.`**
🏛 **赤のマロラクティック発酵: 瓶詰め時点でリンゴ酸 ≤0.4 g/L。**⚠️ **白については規約に対応する定めが無い。したがって「白の MLF を行うか」は規約からは決まらない。**
🏛 **醸造・熟成は原則ムルソー村内、例外的に `aire de proximité immédiate` 内で可。**
🔴 🏛 **ラベル表示規則: `L'indication du cépage est interdite sur l'étiquetage.` —— **品種名をラベルに記すことは禁止**。**
🔍 **これは TTB COLA の第 10 欄 `GRAPE VARIETAL(S)` が Coche-Dury の全レコードで `N/A` になっていることと完全に整合する。法（INAO）と米国側登録（TTB）の 2 層が独立に同じ事実を示した。**

### 🔴 取れていないもの（代用していない）

⚠️ **新樽比率・樽の容量・樽熟成期間・バトナージュの有無と頻度・酵母・清澄と濾過の運用（村名について）・圧搾方式・発酵温度・瓶詰め時期。**
⚠️ 🔴 **canonical は「225L 樽での発酵・熟成（18〜24ヶ月）」「新樽 20〜30%」「バトナージュ」「無清澄・低濾過」を記すが、本書はこれらの出典を確認していない。§Staff Notes ⚠️ ⑤。**

---

## Style

🔴 **本節は意図的にほぼ空にする。**

🔴 **Coche-Dury の味わいを記述した文章を持っているのは、輸入元・小売・評点媒体・オークションハウスだけである。ブリーフはそれらを事実の証拠として認めていない。埋めれば創作になる。**

🏛 **法から言える範囲で確定していること:**
- 🏛 **AOC Meursault の白は `Vins tranquilles blancs`（非発泡の白ワイン）である。**
- 🏛 **主要品種は Chardonnay B と Pinot Blanc B であり、補助品種は合計で栽培の 10%・1 ha を超えられない。**したがって実質的にシャルドネ主体の白である。**
- 🏛 **最低自然アルコールは 11%、実際のラベル申告は村名で 12.5%。**
- 🏛 **土壌は「Chassagne 石灰岩」または中期ジュラ紀のマルヌ、局所的に山麓の礫質堆積。気候は冷涼な海洋性で年平均 10.5°C。**

⚠️ 🔴 **2013 年ヴィンテージの性格については、本書は何も持っていない。canonical は「2013年は清涼感のある張りのあるムルソー」と記すが、出典は Wine Advocate の評点コメント（92点）であり、ブリーフ上これは事実の証拠ではない。§Staff Notes ⚠️ ⑥。**

---

## Important Cuvées

### 🔴 OBP 行が指すもの

🔍 **OBP 行 `obp-beverage-2026-08:0434d98e5f` ＝ `Coche-Dury` / `Meursault` / `2013` / $4,400。**
🔴 **本書の結論: これは**AOC Meursault の村名（village）白**である。プルミエ・クリュではなく、リュー＝ディ名を冠したものでもない。**

**根拠は 3 系統:**

1. 🔍 **メニュー節内慣行。**`FRANCE | WHITE > BURGUNDY` 節 154 行は、小地名を持つ行を `'Les Luchets,' Meursault` のように引用符つきで前置する。同じ Roulot が `Meursault`（label=null）と `'Les Luchets,' Meursault`（label=`Les Luchets`）を**両方**出しており、この節は 2 者を区別する能力を実際に行使している。Coche-Dury 行には引用符部が無い。
2. 🏛 **ラベル現物。**Coche-Dury の村名ムルソーは実在し、その承認済みラベルにはクリマ／リュー＝ディ行が無い（COLA `14145001000022`）。同じテンプレートの `Les Rougeots` にはその行がある（COLA `14145001000021`）。
3. 🏛 **法。**`Les Rougeots` は AOC Meursault のクリマ公式リスト 19 件に無く、村名 AOC＋地籍リュー＝ディ表示である。一方、リュー＝ディを刷る場合は cahier des charges XII-2°-b に従い「地籍上の lieu-dit であること」「収穫申告に記載されていること」「プルミエ・クリュのクリマ名と同一でないこと」「指定された地番の区画由来でないこと」が要求され、**文字の大きさは AOC 名の半分以下**でなければならない。🔴 **取得した `Les Rougeots` ラベル画像で、`LES ROUGEOTS` が `Meursault` より明確に小さく刷られていることを実読で確認した。法文とラベルが逐語で整合している。**

⚠️ 🔴 **残余リスク: 公的登録の構造化フィールドの側では、村名・リュー＝ディ・プルミエ・クリュが同じ「アペラシオン=MEURSAULT / キュヴェ欄=空」に潰れる（§preamble ④）。上の判定はメニュー側の慣行に依拠している。もし OBP の転記元がこの慣行を守っていない行が 1 行でもあれば、判定は揺らぐ。**

### 🏛 ドメーヌの実際の生産範囲（TTB 登録から機械的に列挙）

🔴 **ドメーヌが公表していないため、**米国に輸出するために国家に登録した記録**から逆算した。以下はすべて `COCHE-DURY` / `J.F. COCHE-DURY` / `J-F COCHE DURY` / `DOMAINE COCHE-DURY` 名義の承認済み COLA に第 14 欄または fanciful 欄として現れたものである。**

| アペラシオン／表示 | 色 | 確認した COLA 例 |
|---|---|---|
| 🔴 **Meursault（村名）** | 白 | `14145001000022`（画像 `CocheDuryMeursaultVillagesFront.jpg`）、`14163001000706`、`14216001000394` |
| 🔴 **Meursault `Les Rougeots`（リュー＝ディ）** | 白 | `14145001000021`（画像実読）、`14163003000019`、`00293003000019`（2000 年） |
| 🔴 **Meursault `Les Caillerets`** | 白 | `14163003000021`、`14245001000256`、`00319002000166`（2000 年、`CALLERETS` と誤綴） |
| 🔴 **Meursault `Perrières` / `Meursault-Perrières`** | 白 | `14163001000713`（画像実読）、`14038001000245`（vintage 1989）、`14060001000103`、`00262002000180`（2000 年） |
| 🔴 **Corton-Charlemagne（グラン・クリュ）** | 白 | `14038001000236`（vintage 2001）、`00277002000149`（2000 年）、`01053003000012` |
| **Puligny-Montrachet `Les Enseignères`** | 白 | `14145001000023`（画像 `CocheDuryEnseigneres.jpg`）、`14163001000708`、`11349001000254` |
| **Auxey-Duresses** | 赤 | `14145001000020`（画像 `CocheDuryAuxeyDuressesFront.jpg`）、`00277002000150` |
| **Monthélie** | 赤 | `14145001000088`（画像 `CocheDuryMonthelieFront.jpg`） |
| **Pommard `Les Vaumuriens`** | 赤 | `14245001000058`、`11354001000374` |
| **Volnay** | 赤 | `00319002000164` |
| **Bourgogne** | 赤 | `00319002000165` |
| **Meursault rouge** | 赤 | `00277002000157` |
| **Côte de Beaune** | 赤 | `12011001000272` |

🔴 **canonical が持つ 3 レコードのうち `Corton-Charlemagne` と `"Les Perrières"` は、この表と整合する実在の生産品である。**
🔴 **ただし Corton-Charlemagne は Aloxe-Corton / Pernand-Vergelesses / Ladoix-Serrigny にまたがる別のグラン・クリュ AOC であり、AOC Meursault ではない。**OBP 行のボトルではありえない**。**

⚠️ 🔴 **`Meursault rouge` が実在する点に注意。AOC Meursault は `Vins tranquilles blancs ou rouges` を認めており（cahier des charges III）、赤も名乗れる。OBP 行はメニュー節が `WHITE` であるため白と判定できるが、`Meursault` という文字列だけでは色は決まらない。**

⚠️ 🔴 **TTB の `class/type` は色の証拠にならない（ブリーフの警告を実測で確認）。COLA `00277002000157` は品名 `COCHE-DURY MEURSAULT ROUGE`（赤）でありながら class/type は `81 TABLE WHITE WINE`、逆に `14163003000019` の `LES ROUGEOTS`（白のリュー＝ディ）は `81`、`14095001000428` 系の `LES ROUGEOTS` は `80 TABLE RED WINE` と登録されている。**同一キュヴェが白と赤の両方に分類されている**。TTB class/type をスタイルの根拠に使ってはならない。**

---

## Staff Notes

### 芯 3 点（言ってよいこと。すべて 🏛 経路で裏が取れている）

🔴 **① 「ムルソー村の 25 rue Charles Giraud にある、事業所ひとつだけの家族の合名会社です。」**
🏛 **SIREN `408788461` ／ SNC ／ `nombre_etablissements: 1` ／ 現 gérant は 1982 年生まれの Raphaël Coche。**
🔴 **これは登記で確定しており、規模・体制の話として安全に出せる。**「ムルソーに 12ha」等の面積は**言わない**（未確認）。**

🔴 **② 「ラベルには `J.-F. COCHE-DURY` と、`PROPRIÉTAIRE-VITICULTEUR À MEURSAULT`（ムルソーの自作農）と刷られています。ネゴシアンではなく、自分の畑のブドウを自分で瓶詰めしている、という宣言です。」**
🏛 **米国 TTB 承認済みラベル画像を実読して確認した文言。`MISE EN BOUTEILLES À LA PROPRIÉTÉ`（元詰め）も同じラベルにある。**
🔴 **`Domaine` はラベルに刷られていない。メニューの `Coche-Dury` はラベルの表記に近い。**

🔴 **③ 「このボトルは村名のムルソーです。同じ蔵の上のクラス —— `Les Perrières`（プルミエ・クリュ）や `Corton-Charlemagne`（グラン・クリュ）—— とは別物で、ラベルの作りからして違います。村名のラベルには畑の名前を刷る行がありません。」**
🏛 **ラベル画像 3 枚の実読で確認: 村名は壺の意匠＋畑名行なし、`Les Rougeots` は同じ意匠に畑名行が 1 行増える、`Perrières` は紋章の意匠で `Meursault-Perrières` と `APPELLATION MEURSAULT 1ᵉʳ CRU CONTRÔLÉE`。**
🔴 **接客上これが最も強い —— 「ラベルを見れば分かる」という話は、客の目の前に現物がある場面でそのまま使える。**

**（補足として出せる 🏛 事実）**
- 🏛 **「AOC ムルソーは、収穫も醸造も熟成もムルソー村の中で完結させる決まりです。」**
- 🏛 **「ブルゴーニュのこのクラスでは、ラベルに品種名を書くことが規約で禁じられています。シャルドネと書けないのです。」**（`L'indication du cépage est interdite sur l'étiquetage.`）
- 🏛 **「灌漑は禁止です。」**
- 🏛 **「ムルソーのプルミエ・クリュのクリマは公式に 19 個。`Perrières` と `Les Caillerets` はその中、`Les Rougeots` は外（村名の区画名）です。」**

---

### ⚠️ 言ってはいけないこと（must-not-say）

🔴 **本ドシエは薄い。薄いドシエほどスタッフは埋めにいく。以下は「もっともらしいが、本書が裏を取れていない／取れないと確認した」ものである。**

⚠️ 🔴 **① 「ビオディナミです」「オーガニックです」と言ってはならない。**
🏛 **Agence Bio の有機登録簿に SIRET `40878846100015` は**存在しない**（`nbTotal: 0`）。同一村・同一姓の `DOMAINE COCHE FABIEN`（SIRET `41278217900011`）は `nbTotal: 1` で返る —— 陽性対照は通っている。**
🏛 **INSEE/RNE の `est_bio` も `false`、`liste_id_bio` も `null`。**
🔴 **canonical の `obp_note` は「🍇 栽培: ビオディナミ的管理、手摘み。」と書いている。**この文をそのまま客に読んではならない。**

⚠️ 🔴 **② 「1920 年創業」と断定してはならない。**
🔍 **canonical の `founded_year: 1920` は、同じレコードの `confidence_note` が自ら `exact year not specified` と認めている推定値である。**
🏛 **登記が持つのは `date_creation: 1996-07-01`（現法人）だけである。**

⚠️ 🔴 **③ 「ジャン=フランソワが 2010 年に引退し、息子ラファエルが継いだ」と断定してはならない。**
🏛 **登記で言えるのは「現在の gérant が 1982 年生まれの Raphaël Coche である」ことだけ。引退年も継承時期も一次資料で未確認。**
🔴 **さらに 2020 年承認の COLA でもブランド名は `J.- F. COCHE-DURY` のままである。ラベル名義は代替わりに追随していない。「今はラファエルの名前のワインです」も**誤り**である。**

⚠️ 🔴 **④ 「2013 年ヴィンテージだから◯◯」と語ってはならない。**
🔴 **本書は 2013 年産に固有の数値・記述を 1 つも取得していない。収穫日も収量も分析値も不明である。**
🔴 **なお `RACINES`（2023 年設立）は 2013 年のボトルと無関係であり、話に混ぜてはならない。**

⚠️ 🔴 **⑤ 醸造の数字を言ってはならない。**
🔴 **「新樽 20〜30%」「225L 樽で 18〜24ヶ月」「バトナージュ」「無清澄・低濾過」「0.35ha」「0.21ha」「12ha」—— これらはすべて canonical に書かれているが、本書は 1 つも一次資料で確認できていない。**
🔴 **無濾過について言えるのは「`Les Rougeots` と 2001 年の Corton-Charlemagne のラベルに `CE VIN N'A PAS SUBI DE FILTRATION` が刷られている」ところまでで、**村名ムルソーのラベルにはこの文言が無い**（画像で確認済み）。したがって「このボトルは無濾過です」は**言えない**。**

⚠️ 🔴 **⑥ 評点・評言を事実として語ってはならない。**
🔴 **canonical の `points: 92` と `Flint/burnt match nose...` は Wine Advocate の評言である。「フリント、燧石、白桃、タンジェリン」という味の描写も同じ出典に由来する。**
🔴 **「ムルソー最高の生産者」「コルトン=シャルルマーニュの最高峰」も第三者の評価であって、蔵の自称ではない（蔵は何も自称していない）。**

⚠️ 🔴 **⑦ ムルソーの別の `Coche` と混同してはならない。**
🔴 **`Domaine Coche Fabien`（5 rue de Mazeray）、`Georges Coche`（4 rue du Cromin）、`Coche-Bizouard`（`Lormeau` / `Le Limozin` を出す）はすべて**別の生産者**である。**
🔴 **とりわけ `Domaine Coche Fabien` は**有機認証を持っている**。「コシュのところは有機だよね」は、別の蔵の話である。**

⚠️ 🔴 **⑧ `coche-dury.com` を公式サイトとして案内してはならない。**
🔴 **同ドメインは 2024 年 5 月 19 日登録のレジストラ Solidnames による**ドメイン売買・管理の宣伝ページ**である。ドメーヌとは無関係。`cochedury.com` は GoDaddy の売出し中ドメイン。**
🔴 **ドメーヌ公式サイトは**存在しない**。「公式サイトによると」で始まる話は、すべて出所不明である。**

⚠️ 🔴 **⑨ 「ブルゴーニュワイン委員会（BIVB）の生産者名簿にも載っている名門」と言ってはならない。**
🏢 **BIVB 公式サイトマップの生産者フィッシュ 1,167 件、ムルソー 53 件に **Coche-Dury は無い**。同じ 53 件に `roulot` と `coche-bizouard-alain` は在る。**

⚠️ **⑩ 「HVE 認証を持っていない」と言ってはならない。**
⚠️ **HVE annuaire は本 run で取得できていない（HTTP 404）。**未取得**であって**未登録**ではない。**

---

## Akio's Insight

---

## Canonical Conflict

### ① ⚠️ canonical 3 レコードの記述が第三者評言に由来しており、出所が保存されていない

- **衝突する id**: `coche-dury-meursault-2013` ／ `coche-dury-corton-charlemagne` ／ `coche-dury-perrieres`
- **なぜ問題か**: 3 レコードとも `description` / `tasting` / `obp_note` に、評点媒体の評言（`Wine Advocate 92 points` とその引用）、未確認の技術数値（新樽 20〜30%、225L 樽 18〜24ヶ月、0.35ha、0.21ha、12ha）、未確認の認証記述（「ビオディナミ的管理」）、未確認の年（`founded_year: 1920`）、そして市場価格レンジ（`$2,000〜$8,000+/本`）を含む。いずれも `sources_or_citations` を持たない。
- **証拠**: 🏛 Agence Bio SIRET 照会 `nbTotal: 0`（陽性対照 `nbTotal: 1` 成立）／ 🏛 INSEE `est_bio: false`／ 🔍 レコード自身の `confidence_note` が `founded_year` について `exact year not specified` と自認。
- **OBP への影響**: `obp_note` はそのまま接客文として設計されているため、未検証の断定が客に届く経路が開いている。とくに「ビオディナミ的管理」は登録簿と矛盾する。
- **推奨解決（実行していない）**: 3 レコードの `description` / `obp_note` から、出典を持たない技術数値・認証記述・評点引用を分離し、`sources_or_citations` を要求するか、`confidence_note` に「未検証」を明示する。**本書は canonical を一切書き換えていない。**
- **確度**: **High**（矛盾は登録簿の陽性対照つきで確定）

### ② 🔴 `coche-dury-corton-charlemagne` の `appellation_id` が誤っている

- **衝突する id**: `coche-dury-corton-charlemagne`
- **なぜ問題か**: 🔍 このレコードは `name: "Corton-Charlemagne"` / `subregion: "Corton-Charlemagne"` / `classification: "Grand Cru"` を持ちながら、`appellation_id: "appellation:meursault"` を持つ。**Corton-Charlemagne は Aloxe-Corton / Pernand-Vergelesses / Ladoix-Serrigny にまたがる独立のグラン・クリュ AOC であり、AOC Meursault ではない。**
- **証拠**: 🏛 AOC Meursault の cahier des charges は `La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Meursault` と定め、クリマ公式リスト 19 件に Corton-Charlemagne は含まれない。🔍 兄弟レコード `coche-dury-perrieres` も同じ `appellation:meursault` を持つが、そちらは Meursault Premier Cru なので**正しい**。誤っているのは Corton-Charlemagne だけである。
- **OBP への影響**: 現時点では無い（OBP 行が指すのは `coche-dury-meursault-2013`）。ただしアペラシオン単位の集計・推薦・フィルタが Corton-Charlemagne を Meursault として数える。
- **推奨解決（実行していない）**: `appellation:corton-charlemagne` への修正、または当該 id が canonical に存在するかの確認。
- **確度**: **High**

### ③ 🔴 `normalized_cuvee` にアペラシオン名が入る（La Conseillante 型と同型）

- **衝突する id**: intake 行 `obp-beverage-2026-08:0434d98e5f` ／ canonical `coche-dury-meursault-2013`
- **なぜ問題か**: 🔍 `_parts.appellation = "meursault"`、`_parts.appellation_display = "Meursault"`、`_parts.printed_rest = "Meursault"`、`normalized_cuvee = "Meursault"`、`proposed_canonical_cuvee = "Meursault"`、canonical `name = "Meursault"` —— 同一文字列が 6 箇所に入り、**アペラシオン欄とキュヴェ欄が同一値で区別できない**。`normalized_cuvee` を読むダウンストリームは、アペラシオン名をキュヴェ名として受け取る。
- **証拠**: 🔍 intake JSON の実測。🔍 節内 154 行でも同じ形が 53 行ある（`Bourgogne` / `Chablis` / `Montrachet` / `Corton-Charlemagne` 等がそのまま `normalized_cuvee` に入る）。
- 🔴 **La Conseillante 担当の報告と同型であることを確認した。ただし本件は Bourgogne であり、村名がワイン名を兼ねるのは**表示として正しい**。誤りは値ではなく「同じ値が 2 つの意味の欄に置かれ、以後区別できない」構造にある。**
- **OBP への影響**: `Coche-Dury / Meursault` と `Roulot / Meursault` と `Armand Heitz / Meursault` と `Olivier Leflaive Frères / Meursault` は、`normalized_cuvee` の上で全部同じ「Meursault というキュヴェ」に見える。
- **推奨解決（実行していない）**: `normalized_cuvee` を「アペラシオンと同値のときは null にする」か、`cuvee_is_appellation: true` のフラグを持たせる。**本書は実行していない。**
- **確度**: **High**

### ④ ⚠️ `coche-dury-perrieres` の `name` にリテラルの二重引用符が入っている

- **衝突する id**: `coche-dury-perrieres`
- **なぜ問題か**: 🔍 `name` の値は `"\"Les Perrières\""` であり、**文字列そのものに `"` 文字が 2 つ含まれている**。兄弟の `coche-dury-meursault-2013`（`"Meursault"`）と `coche-dury-corton-charlemagne`（`"Corton-Charlemagne"`）は引用符を含まない。同一生産者の 3 レコード内で表記規則が割れている。
- **証拠**: 🔍 `migration/out/export/db_wine_canonical.json` の実測。
- **OBP への影響**: 現時点では無い（OBP 行は Meursault を指す）。将来 `Perrières` で照合が走ると、引用符の有無で不一致になる。
- **推奨解決（実行していない）**: 記録のみ。**修正しない**（ブリーフの指示による）。
- **確度**: **High**

### ⑤ ⚠️ evidence 文字列が述べる照合理由が、実際の照合と一致しない

- **衝突する id**: intake 行 `obp-beverage-2026-08:0434d98e5f`
- **なぜ問題か**: 🔍 `evidence[0] = "正規化トークン集合一致: 'Coche-Dury' ≡ 'Domaine Coche-Dury'"`。トークン集合 `{coche, dury}` と `{domaine, coche, dury}` は等しくない。実際に成立しているのは接頭辞 `domaine` を落としたうえでの包含である。**判定（`exact` / 1.0）は canonical 383 生産者中 `coche` を含むのが 1 件しかないため結果的に正しいが、evidence の記述は誤っている。**
- **証拠**: 🔍 canonical 全 928 レコードを走査し、`producer` に `coche` を含む値は `Domaine Coche-Dury` の 1 種のみであることを実測。🔍 `normalized_producer` は `"coche dury"` である。
- **OBP への影響**: 直接の影響は無い。ただし evidence をレビューの根拠に使う運用では、「一致」と書かれた包含判定が検証を素通りする。Batch 15–20 が繰り返し検出した形と同一である。
- **推奨解決（実行していない）**: evidence 文言を実際の演算（包含／接頭辞除去）に合わせる。
- **確度**: **High**

### ⑥ ⚠️ producer-level shell が存在しない

- **衝突する id**: `rs:pro:2101782ac944524b`（`level: product`）／ `rs:rel:941e234644121fee`（`level: release`）
- **なぜ問題か**: 🔍 `research/store/t-01/shells.json` 全 1,047 件の内訳は producer 120 / product 442 / release 485 だが、**Coche-Dury には producer レベルの shell が無い**。product と release の 2 段しか無い。Rieussec は 3 段（producer / product / release）を持っていた。
- **証拠**: 🔍 shells.json 全走査で `coche` に当たるのは上記 2 件のみ。
- **OBP への影響**: 生産者単位の研究成果（本ドシエ）を掛ける先が store 層に無い。
- **推奨解決（実行していない）**: 記録のみ。
- **確度**: **High**

### 🔧 工学的所見（記録のみ。調査しない）

🔴 **(a) `_parts.label = null` は 3 つの異なる階層を吸い込む —— しかも公的登録の側でも同じ潰れ方をする。**
🏛 **TTB COLA の構造化フィールドで、`14. WINE APPELLATION IF ON LABEL = MEURSAULT` かつ `7. FANCIFUL NAME = 空欄` という組み合わせが、実際には (i) 村名ムルソー（`14145001000022`）、(ii) リュー＝ディ `Les Rougeots`（`14145001000021`）、(iii) プルミエ・クリュ `Perrières`（`14283001000157`）の**3 階層すべて**に現れる。区別できるのは添付ラベル画像のファイル名と内容だけである。**
🔴 **すなわち「アペラシオン欄が埋まりキュヴェ欄が空」という状態は、THÉSEUS の intake に固有の欠陥ではなく、**ラベル情報を構造化するシステムに共通の縮退**である。番号は開かない。形だけ記録する。**

🔴 **(b) 同一キュヴェが TTB `class/type` の白と赤の両方に登録されている。**
🏛 **`LES ROUGEOTS`（白の Meursault リュー＝ディ）は COLA `14163003000019` で `81 TABLE WHITE WINE`、`14095001000428` 系で `80 TABLE RED WINE`。逆に `COCHE-DURY MEURSAULT ROUGE`（`00277002000157`）は `81 TABLE WHITE WINE`。**
🔴 **`class/type` をスタイル・色の証拠に使ってはならない。ブリーフの警告を本 run で独立に再現した。**

🔴 **(c) COLA 詳細頁の応答が ttbid によって決定的に割れる。**
🏛 **同一セッション・同一パラメータ形式で、`14163003000019` と `14163003000021` は `An error has occurred in the system. / Unable to process request.` を返し、他の 14 件は正常に返った。検索結果一覧にはこの 2 件も正常に出ている。**
🔴 **すなわち「詳細が引けない = 登録が無い」ではない。一覧に出て詳細が引けない**第 3 の状態**が存在する。**

🔴 **(d) 名称キーの登録簿照会が、陽性対照ごと落ちる機構を本 run で再現した。**
🏛 **Agence Bio `?nom=coche` は 27 件を返すが、**確実に登録されている `DOMAINE COCHE FABIEN` を含まない**（返るのは `COCHELIN` / `COCHET` / `COCHENNEC` 等）。同一事業者は `?siret=41278217900011` では 1 件で確実に返る。**
🔴 **名称照会は偽陰性を返し、しかも「名前で引いたら陽性対照も出なかった」という形で検証をすり抜ける。**SIRET/SIREN で引くこと**。**

🔴 **(e) INAO の PNO 版 PDF は「現行版」と誤読されうる形をしている。**
🏛 **`pno-cdc-AOC-Meursault-cn250612.pdf` は 19 頁の完全な cahier des charges 本文を含み、`file` は正しく PDF と報告し、全文の AOC 名集合は `MEURSAULT` 単一（`D-2026-08-08-03` 強化版テスト合格）。しかし冒頭に `AVERTISSEMENT` があり、`ne saurait préjuger de la rédaction finale` と明記された**非最終稿**である。改定提案は太字、削除提案は取消線で本文中に混在しており、`pdftotext` を通すと**書式が落ちて提案と現行が区別できなくなる**。**
🔴 **すなわち「全文の AOC 名が単一である」というテストに合格しても、なお**版の正しさ**は保証されない。ブリーフが報告した「非最終稿が homologated 版に見える」事例を独立に再現した。**

---

## Sources

### ✅ 生産者著作層（producer-authored）

🔴 **0 件。存在しない。**§Identity の不在証明を参照。

### 📄 Internet Archive（same-domain restoration）

🔴 **0 件。**
🔴 **本 run では Internet Archive を**一度も呼んでいない**。理由は 2 つで、いずれも「ToS 判断を回避した」のではなく「対象が無い」である:**
🔴 **(i) 復元すべき同一ドメインが存在しない。`coche-dury.com` は 2024 年登録のレジストラ・パーキングであり、ドメーヌのサイトが在ったドメインではない。`coche-dury.fr` / `domaine-coche-dury.com` / `coche-dury.net` は DNS 解決すらしない。**
🔴 **(ii) したがって「制限的 ToS のサイトを IA 経由で読むか」という Batch 22 で 3 通りに割れている論点に、本件は**そもそも到達していない**。本書はこの論点について立場を取っていない。Akio 裁定待ちのまま据え置く。**

### 🏛 公的登録・法令・認証（実際に取得したもの）

| # | URL / クエリ | 取得結果 | 保存名 |
|---|---|---|---|
| 1 | `https://recherche-entreprises.api.gouv.fr/search?q=Coche-Dury&per_page=25` | **HTTP 200 / 12,006 B / `total_results: 2`** | `insee_search_coche-dury.json` |
| 2 | 同 `?q=Coche Meursault` | **HTTP 200 / `total_results: 8`**（村内の `Coche` 全件） | `insee_Coche_Meursault.json` |
| 3 | 同 `?q=981315807`（RACINES） | **HTTP 200 / `total_results: 1`** | `insee_racines.json` |
| 4 | 同 `?q=Coche-Bizouard` | **HTTP 200 / `total_results: 0`** ⚠️ 実在するが名称検索に出ない | `insee_Coche-Bizouard.json` |
| 5 | 同 `?q=Fabien Coche` / `?q=Julien Coche` / `?q=Bizouard Meursault` | **HTTP 200** | `insee_Fabien_Coche.json` 他 |
| 6 | `https://opendata.agencebio.org/api/gouv/operateurs/?siret=40878846100015` | 🔴 **HTTP 200 / `{"nbTotal":0,"items":[]}`** | `agencebio_siret.json` |
| 7 | ✅ **陽性対照** 同 `?siret=41278217900011` | ✅ **HTTP 200 / `nbTotal: 1`（DOMAINE COCHE FABIEN / Bureau Alpes contrôles / ENGAGEE）** | `ab_ctrl.json` |
| 8 | ⚠️ 同 `?nom=coche` | **HTTP 200 / `nbTotal: 27`** ⚠️ 陽性対照が含まれない（偽陰性機構の再現） | `ab_nom.json` |
| 9 | `https://extranet.inao.gouv.fr/fichier/pno-cdc-AOC-Meursault-cn250612.pdf` | **HTTP 200 / 952,374 B / PDF 19 頁 / 本文 62,415 字**。⚠️ **PNO（非最終）版** | `inao_pno_meursault.pdf` ＋ `.txt` |
| 10 | ✅ **陽性対照** `https://www.ttb.gov/` | ✅ **HTTP 200 / 118,519 B / `text/html`** | `ttb_home.html` |
| 11 | `https://ttbonline.gov/colasonline/publicSearchColasBasic.do` | **HTTP 200 / 39,060 B（検索フォーム。challenge 無し）** | `ttb_cola_home.html` |
| 12 | COLA basic search `%COCHE%` / 1999-01-01〜2013-12-31 | **HTTP 200 / `Total Matching Records: 416`** | `ttb_cola_a.html` |
| 13 | COLA basic search `%COCHE%` / 2012-01-01〜2026-08-08 | **HTTP 200 / `Total Matching Records: 630`** | `ttb_cola_b.html` |
| 14 | COLA basic search `%COCHE%DURY%` / 2014-01-01〜2018-12-31 | **HTTP 200** | `ttb_cola_1418_p1.html` |
| 15 | COLA 詳細 16 件（`viewColaDetails.do?action=publicFormDisplay&ttbid=…`） | **14 件 HTTP 200・正常 ／ 2 件（`14163003000019` `14163003000021`）はシステムエラー** | `cola_<ttbid>.html` |
| 16 | 🔴 **ラベル画像**（各回 cookie jar 破棄 → 新規セッション → 詳細頁 → 画像） | 🔴 **3 件とも HTTP 200 / `image/jpeg`、md5 は 3 種すべて相異** | 下表 |
| 17 | `https://www.bourgogne-wines.com/sitemap.xml` | 🏢 **HTTP 200 / 1,387,087 B / 4,194 URL** | `bivb_sitemap.xml` |
| 18 | `https://www.bourgogne-wines.com/robots.txt` | **HTTP 200**（sitemap.xml は `Disallow` 対象外） | — |
| 19 | WHOIS `coche-dury.com` / `cochedury.com` | **取得済** | — |
| 20 | `http://coche-dury.com/` | 🔴 **HTTP 200 / 4,197 B（Solidnames パーキング）** | `web_coche-dury.com.html` |
| 21 | `http://cochedury.com/` | **403 → `forsale.godaddy.com`** | `web_cochedury.com.html` |
| ✗ | `https://agriculture.gouv.fr/annuaire-des-exploitations-certifiees-hve` | ⚠️ **HTTP 404 —— 未取得** | `hve.html`（404 頁） |
| ✗ | `https://www.bourgogne-wines.com/recherche/?q=Coche-Dury` | ⚠️ **HTTP 404（URL 形式が違う）。sitemap 全件走査で代替した** | `bivb.html` |

### 🔴 ラベル画像 3 枚（md5 つき。キャッシュ不具合の検証を兼ねる）

| ファイル | COLA | サイズ | md5 | 内容 |
|---|---|---|---|---|
| `label_village.jpg` | `14145001000022` | **382×283 / 33,666 B** | **`d124615994297f0971fb9fd02e95d369`** | 🔴 **村名 Meursault。クリマ行なし** |
| `label_rougeots.jpg` | `14145001000021` | **1572×1200 / 520,858 B** | **`a4e04932457e31d28c551f4288c09c46`** | 🔴 **同テンプレート＋`LES ROUGEOTS` 行＋`CE VIN N'A PAS SUBI DE FILTRATION`** |
| `label_perrieres.jpg` | `14163001000713` | **382×285 / 22,771 B** | **`5ec449baafdaee721013398405fca7fe`** | 🔴 **紋章意匠。`Meursault-Perrières` / `APPELLATION MEURSAULT 1ᵉʳ CRU CONTRÔLÉE` / ALC 13%** |

🔴 **3 つの md5 はすべて異なる。ブリーフが報告した「同一セッション内で 7 ファイルが byte-identical になる」不具合は本 run では**再現しなかった**。ただし予防手順（1 枚ごとに新規セッション）は実施済みであり、不具合が存在しないことの証明にはならない。**

### 🔴 `CDX-45`（ToS が robots.txt より厳しい）—— 意図的に取得しなかった URL

🔴 **本 run で `CDX-45` に該当する遭遇は**発生しなかった**。理由は、取得先が公的機関（INSEE / INAO / Agence Bio / TTB）と公的職業間組織（BIVB）に限られ、いずれも再現制限的な ToS を掲げていないためである。**

🔴 **一方、以下は ToS ではなく**ブリーフのルール 8**（小売・アグリゲータ・評点媒体・オークションは事実の証拠ではない）により、**検索結果に出ても一切開かなかった**:**
- **輸入元・小売のヴィンテージ解説頁**（Coche-Dury の技術情報は事実上ここにしか無い）
- **評点媒体のテイスティング・ノート**（canonical の `92 points` と味の描写の出所）
- **オークションハウスのロット説明**（`0.35ha` / `0.21ha` / `12ha` の出所と推測される）
- **ワイン・アグリゲータのプロデューサー頁**

🔴 **これがコストとして何を意味したか（正直に）: §Winemaking と §Style がほぼ空なのは、探し足りなかったからではない。**この生産者の醸造情報は、規則上使えない層にしか存在しない**。Ulysse Collin 担当が報告した「`CDX-45` のコストが total だった」事例と近いが、本件で遮断したのは ToS ではなく**出典の格**である。**

⚠️ 🔴 **`coche-dury.com` の内容は取得したが、**事実の出典としては一切使っていない**。使ったのは「これはドメーヌのサイトではない」という否定的認定のみである。**

---

## Confidence

reached_70: **NO**
estimated_completeness: **65%**
confidence: **Medium**

| 節 | 充足 | 根拠と限界 |
|---|---|---|
| **Identity** | 🔴 **High（92%）** | 🏛 **SIREN / SIRET / TVA / NAF / 法形式 / 住所 / 座標 / 従業者区分 / 労働協約 / 役員（生年つき）/ 関係法人まで登記で確定。**ラベル実物の文字列も 3 枚で確定**。`CDX-43` を村内 8 件＋TTB＋BIVB の 3 経路で解いた。ドメイン不在も DNS・HTTP・WHOIS の 3 層で証明 |
| **Overview** | ⚠️ **Low（30%）** | 🏛 **法人としての輪郭とラベル自称（`PROPRIÉTAIRE-VITICULTEUR`）のみ。**蔵の自己規定・理念・保有面積は 0**。公表が存在しない |
| **History** | 🔴 **Low（22%）** | 🏛 **登記の 4 点年表のみ。創業年・世代交代の年・複合姓の由来は**未取得**。⚠️ 第三者は書いているが採用しない |
| **Location** | ✅ **High（85%）** | 🏛 **座標まで確定。AOC の法的地理（1 村完結・区画承認日・近接区域）とクリマ公式リスト 19 件・地質・気候を規約から取得。⚠️ **Coche-Dury 自身の保有区画と ha は未取得**（村役場の紙資料） |
| **Farming** | ⚠️ **Medium（55%）** | 🔴 **有機登録簿の**不在**を SIRET 照会＋陽性対照で確定し、`CDX-43` の罠（同姓の Coche Fabien が有機である）を明示した。規約由来の栽培条件 11 項目と収量表を確定。⚠️ **実際の栽培方法は 0**。HVE は**未取得**、Demeter / Biodyvin は未照会 |
| **Winemaking** | 🔴 **Low（25%）** | 🔴 **ラベル文言（無濾過表示・ALC）と規約の表示規則・品種禁止のみ。**醸造の実態はほぼ 0**。⚠️ 無濾過は `Les Rougeots` と 2001 Corton-Charlemagne に限定確認、**村名には無い**ことも確認済み |
| **Style** | 🔴 **Very Low（12%）** | 🔴 **意図的にほぼ空。**味の記述を持つのは評点媒体と小売だけであり、採用を拒否した**。埋めれば創作になる |
| **Important Cuvées** | ✅ **High（90%）** | 🔴 **OBP 行を**ラベル画像 2 枚の差分**と**節内 154 行の慣行**と**規約の表示規則**の 3 系統で村名と確定。ドメーヌの生産範囲 13 種を TTB 登録から機械的に列挙。⚠️ 2013 年産固有のラベルは特定できていない |
| **Staff Notes ＋ Must-Not-Say** | ✅ **High（88%）** | 🔴 **芯 3 点すべてに 🏛 経路（うち 2 点はラベル現物）。Must-Not-Say 10 項目、うち登録簿由来 2・`CDX-43` 由来 1・ドメイン由来 1・「未取得であって未登録ではない」1 |
| **Canonical Conflict** | ✅ **High（92%）** | 🔴 **6 件＋工学的所見 5 件。うち `appellation_id` 誤り・literal quote・evidence 文言誤り・producer shell 不在は本 run の実測 |
| **Sources** | ✅ **High（95%）** | 🔴 **取得 URL を全件・md5 と陽性対照つきで列挙。未取得 2 件を `not retrieved` として隔離。不採用層を分類つきで明示 |
| **Open Questions** | ✅ **High** | 下記 |

### 🔴 なぜ 70% に届かないか（正直な説明）

🔴 **本書は「調べ足りない」ドシエではない。**`✅` レイヤーがこの世に存在しないことを 3 経路（DNS / HTTP / WHOIS）で証明し、`🏢` レイヤーが存在しないことを BIVB 名鑑 1,167 件・ムルソー 53 件の全件走査＋同一村同一姓の陽性対照 2 件で証明した**ドシエである。**

🔴 **bar が要求する 9 節のうち、Identity・Location・Important Cuvées・Staff Notes・Must-Not-Say・Sources・Open Questions の 7 節は充足し、Farming は**半分**（法と認証の不在は確定、実践は不明）まで来ている。届かないのは **Overview・Winemaking・Style** の 3 節である。**
🔴 **そしてこの 3 節は、他のドシエではすべて **`✅` 蔵のサイト本文 / fiche PDF** から埋めてきた。本件にはその素材が 1 バイトも無い。70% への到達は、輸入元・評点媒体の文章を取り込むか、創作するかの二択でしか達成できない。ブリーフはどちらも禁じている。**

### 🔴 予測との照合 —— **これは失敗ではなく測定結果である**

🔴 **本生産者は「期待される失敗」として事前に指名された。Batch 21 の仮説は「ドシエ品質の予測子は、機関がその生産者を代弁して発信しているか否かであって、知名度でも価格でもない」であった。**
🔴 **本バッチ最高価格（$4,400）・世界的知名度を持ちながら、`✅` は 0、`🏢` も 0 であった。**仮説は本件で予測どおりの陰性を返した**。**

🔴 **ただし Ulysse Collin（52%）より 13pt 高い。差を生んだのは 3 つで、いずれも「生産者ではなく国家が持っていた記録」である:**
1. 🏛 **米国 TTB が承認済みラベル画像を保管していた** —— 沈黙する生産者でも、輸出のためにラベルを国家に提出する。**ラベルは造り手の著作物であり、それが第三国の登録簿に保存されていた。**
2. 🏛 **AOC の cahier des charges** —— Ulysse Collin での知見（「法が生産者と機関の代わりに最も table-usable な事実を出す」）は本件でも成立した。とくにクリマ公式リストと**リュー＝ディ表示の文字サイズ規定**が、ラベル画像の読解と逐語で噛み合った。
3. 🏛 **INSEE/RNE が役員の生年まで持っていた** —— 蔵が語らない世代の話に、登記が下限を与えた。

🔴 **逆に本件が新しく示したのは、**「機関が代弁しているか」は BIVB のような名鑑への収録有無で**二値的に測定できる**ということである。BIVB は同じムルソー 53 軒を収録しており、Coche-Dury だけが居ない。これは推測ではなく**列挙による確定**である。今後の生産者選定で、BIVB sitemap への収録有無を**着手前の 1 分の予測子**として使える可能性がある。**⚠️ **ただし本件 1 例では検証にならない。仮説として記録する。**

---

## Open Questions

1. ❓ 🔴 **2013 年産の村名ムルソーに対応する COLA はどれか。** 取得した 16 件の詳細のうち、第 15 欄「ラベル上のヴィンテージ」に値があるのは 3 件だけ（2001 / 1989 / 2009）で、村名ムルソーの `14145001000022` は**空欄**である。2013 を明示する COLA を特定できれば、当該ボトルのアルコール分と輸入元が確定する。
2. ❓ **創業年と `Coche-Dury` という複合姓の由来。** 登記は 1996 年（法人設立）までしか遡らない。canonical の `1920` / `Léon Coche` は一次資料で未確認。
3. ❓ **Jean-François Coche から Raphaël Coche への継承の時期。** 2013 年収穫時点の醸造責任者が誰だったかは、この問いに答えないと言えない。⚠️ TTB のブランド名義は 2020 年でも `J.- F.` のままで、名義からは決まらない。
4. ❓ **HVE 認証の有無。** 公式 annuaire が本 run で HTTP 404。正しい配布 URL を特定して照会し直す必要がある。`not retrieved` を `not registered` に変えてはならない。
5. ❓ **Demeter / Biodyvin の登録有無。** 未照会。canonical の「ビオディナミ的管理」を否定も肯定もできていない（有機登録簿の不在は分かっている）。
6. ❓ 🔴 **`RACINES`（SAS、2023 年設立、NAF 66.30Z、Coche-Dury と同一住所、Président = Raphaël Coche / DG = Charline Coche）は何のための法人か。** 資産管理会社が SNC の無限責任社員になっている構造は、承継の準備にも見えるが、**登記からは目的が読めない**。推測しない。
7. ❓ **Coche-Dury の保有区画と面積。** AOC の区画図はムルソー村役場に紙で寄託されている（cahier des charges IV-2°）。オンラインでは取れない。canonical の `0.35ha` / `0.21ha` / `12ha` は未確認。
8. ❓ 🔴 **BIVB 名鑑への収録有無は、着手前の品質予測子として使えるか。** 本件では「非収録 → 薄い」が成立したが、n=1 である。既存 122 軒のドシエの completeness と BIVB sitemap 収録有無を突き合わせれば、1 回の走査で検証できる。⚠️ **本書は実施していない（範囲外）。**
9. ❓ **`coche-dury.com` を 2024 年に取得した Solidnames の顧客は誰か。** WHOIS は RGPD により redacted。ドメーヌ自身が防衛的に押さえた可能性と、第三者が転売目的で押さえた可能性の両方がある。⚠️ **現状の内容はレジストラの宣伝であり、いずれにせよ生産者著作ではない。**
10. ❓ **AOC Corton-Charlemagne の cahier des charges。** canonical に `coche-dury-corton-charlemagne` がある以上いずれ必要になるが、**OBP 行のボトルではない**ため本 run では取得していない。
