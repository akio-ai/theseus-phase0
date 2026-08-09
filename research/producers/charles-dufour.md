# Charles Dufour

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、`json.load` で実測 928 要素・`producer` 異なり数 実測 383）を自分で数えた結果:**
> **`producer == "Charles Dufour"` = 実測 1 件**（`dufour-bulles-de-comptoir-12`）／ **`producer == "Charles Dufour / Françoise Martinot"` = 実測 1 件**（`dufour-bistrotage-rose`）。
> **全文字列走査**（`dufour` ／ `martinot` ／ `bistr` ／ `bulles de comptoir` の 4 語）でも **同じ 2 件のみ**。他生産者の混入なし。⚠️ `CDX-69` に従い「canonical 384 生産者」は引用しない。実測は 383。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層**（`bullesdecomptoir.fr` ／ `champagnecharlesdufour.fr` ── 手順 0-b で真正性確認済） ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises`／SIRENE・RDAP AFNIC・`geo.api.gouv.fr`・INAO cahier des charges・Agence Bio opendata） ／ `🏢` **機関発行者**（Ecocert France FR-BIO-01 証明書ポータル） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **2 行（メニューキー 2 種）**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:d340ba9e55` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS` | `'Bulles de Comptoir #12, Caché dans l'Evidence,' Extra Brut` | 印字なし（NV） | $280 | `alias` **0.9**（`producer:exact` / `cuvee:alias` / `vintage:exact`） |
> | `obp-beverage-2026-08:d0a2fcd1c8` | `FRANCE \| SPARKLING > CHAMPAGNE \| ROSÉ` | `'Bistrøtage Rosé B.11,' Extra Brut` | 印字なし（NV） | $560 | 🔴 `unresolved` **0.0**（`producer:exact` / `cuvee:unresolved` / `vintage:unresolved`） |
>
> ---
>
> 🔴🔴 **【本ドシエが存在する理由 ── 2 つのメニューキーは 1 軒か 2 軒か】**
>
> **結論: 1 軒であることは証明できなかった。証明できたのはその逆である ── 2 つのキーは、2 つの別々の登記法人・2 つの別々の有機認証事業者に対応する。したがって本書は 2 行を統合しない。**
>
> | 主体 | SIREN | 法形態 | 登記本社 | Agence Bio | Ecocert 証明書 |
> |---|---|---|---|---|---|
> | 🏛 **`LES VINS DU 7`** | **`519991012`** | SAS（`5710`）・NAF `01.21Z` | 18 rue du Suchot, 10110 Landreville（2026-03-23 以降）／ 旧 **6 rue de la Croix Malot** | 🏛 **numeroBio `100334`**・SIRET `51999101200013`・**LANDREVILLE** | 🏢 `8D7ED663-…`・engagement **2010-06-28** |
> | 🏛 **`DOMAINE FRANCOISE MARTINOT`** | **`520000977`** | SAS（`5710`）・NAF `01.21Z` | 17 rue de la République, 10110 Bar-sur-Seine（2026-04-17 以降）／ 旧 **10 rue de la Croix Malot, Landreville** | 🏛 **numeroBio `104757`**・SIRET `52000097700014`・**LANDREVILLE**・`denominationcourante` = **`DOMAINE FRANCOISE MARTINOT DUFOUR-MARTINOT Françoise`** | 🏢 `A16067DE-…`・engagement **2010-06-28** |
>
> 🔴 **2 法人・2 SIREN・2 numeroBio・2 通の Ecocert 証明書。「1 つの登記法人が両方の名を担っている」という最強の証明形は、ここでは成立しないどころか反証されている。**
>
> ⚠️ **同時に「無関係な 2 軒」でもない。**🏛 SIRENE の `dirigeants` は次を示す:
> - `LES VINS DU 7` の **Président = `DUFOUR CHARLES JEAN ROBERT`（生 1982-09）**
> - `DOMAINE FRANCOISE MARTINOT` の **Président = `MARTINOT FRANÇOISE FERNANDE JUSTINE`（生 1956-02）**、**Directeur Général に同じ `DUFOUR CHARLES JEAN ROBERT`（生 1982-09）と `DUFOUR JULIE`（生 1979-05）**
> - 🏛 `EARL DUFOUR ROBERT ET FILS`（SIREN `351655626`・1989 年設立・4 rue de la Croix Malot）の **Gérant = `DUFOUR (MARTINOT) FRANCOISE FERNANDE JUSTINE`（生 1956-02）**、Liquidateur に Charles（1982-09）と Julie（1979-05）
> - 🏛 `FRANCOISE DUFOUR (MARTINOT)`（SIREN `410023584`・個人事業・1990 年・10 rue de la Croix Malot）
> - 🏛 `VIGNOBLE DES 4 DUFOUR`（SIREN `520110917`・SAS・NAF `01.61Z`＝ブドウ栽培支援サービス・Président Charles Dufour・numeroBio `36360`）
>
> 🔍 **同一の生年月（`1956-02`）と `DUFOUR (MARTINOT)` という登記上の複合姓が、`Françoise Martinot` と `Françoise Dufour` を同一人物として結ぶ。**そのうえで **`Charles Dufour` は `Domaine Françoise Martinot` の Directeur Général である。**
> 🔴 **したがって正しい記述は「1 軒」でも「2 軒」でもなく、「同一家族・同一通り（rue de la Croix Malot）に並ぶ、Charles Dufour が両方の役員を務める 2 つの独立した登記・認証主体」である。**
> ⚠️ **`CDX-45` 系の名寄せ事故を避けるため、canonical の 2 つの `producer` 文字列は統合を提案しない**（§Canonical Conflict ⑤・**escalate only**）。
>
> 🔴 **さらに: この 2 主体を結ぶ 5 番目の SIREN があると誤読してはならない。**🏛 `recherche-entreprises` で `q=MARTINOT&departement=10` は **149 件**を返し、そのうち `CHAMPAGNE ALBIN MARTINOT`（`514070598`・Bar-sur-Seine）・`ZILIOLI-MARTINOT`・`SCEA MARTINOT CLAUDE` など **同県・同業種の別 Martinot が複数実在する。**⚠️ **`Martinot` は Aube 県のブドウ栽培では一般的な姓であり、姓の一致は同一性の証拠にならない。**本書が採ったのは**生年月・登記住所・役員構成の三点一致**のみである。
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`CDX-176` に従い `prefix` + `/*` は使わない）**
>
> | ドメイン | ユニーク URL | 日付幅 | 判定 |
> |---|---|---|---|
> | **`bullesdecomptoir.fr`** | **233** | **2015-12-29 → 2022-06-26** | ✅ **造り手の署名層。本書の一次資料の中心。** |
> | **`champagnecharlesdufour.fr`** | **23** | 2014-02-03 → 2020-10-13 | 📄 **1 頁の名刺サイトのみ。2020 年時点で既に OVH の parking 頁（`__ovhp/`）**＝ `CDX-111` の型。 |
> | `charles-dufour.fr` ／ `champagne-charles-dufour.fr` ／ `lesvinsdu7.fr` ／ `vignobledes4dufour.fr` ／ `domaine-francoise-martinot.fr` ／ `francoisemartinot.fr` ／ `martinot-champagne.fr` ／ `bistrotage.com` | **すべて 0** | ― | 🏛 RDAP も **全て 404（未登録）**。 |
>
> **`bullesdecomptoir.fr` の内訳（実測）**: ステータス `200`:225 / `404`:4 / `-`:4 ／ ホスト `bullesdecomptoir.fr` 176・`www.…` 32・`www.…:80` 25 ／ 年別 2015:6 2016:41 2017:33 2018:14 2020:47 2021:59 2022:33 ／ **PDF 0 本**。
> 🔴 **本文ページ（`.html`）は 22 本を復元し、うち 16 本の本文抽出に成功した**（残り 6 本は Archive 側の一時的 connection refused、再試行で回収済）。
> 🔴 **OBP 2 行のいずれのキュヴェも、この 233 URL の中に存在しない。**捕捉は **`#10 TCHIN TCHIN`（2022-06-26）で止まっており、`#12` には到達していない。**`Bistrøtage` に至っては後述のとおり **0 件**。
>
> 🔍 **`CDX-45` の判定（辞退 0 本・コスト 0）**
> - ✅ `https://bullesdecomptoir.fr/robots.txt` は **HTTP 404**。**禁止する `robots.txt` が存在しない。**（`CDX-156` の「`robots.txt` が SPA 殻を返す」型ではなく、素直な 404 である。）
> - ⚠️ ライブの `https://bullesdecomptoir.fr/` は **HTTP 403**（ブラウザ UA でも同じ）。これは **`robots.txt` による辞退ではなく、サーバ側のボット遮断**である。**両者を混同しない。**本書はライブ本文を取得せず、📄 Archive の同一ドメイン旧版のみを用いた。
> - ⚠️ **📄 `mentions légales` は再利用を制限する**: 「toute reproduction de ceux-ci, totale ou partielle, ou imitation, sans notre accord exprès, préalable et écrit, est interdite」および「Il est formellement interdit de collecter et d'utiliser les informations disponibles sur ce site à des fins commerciales」。
>   🔴 **これは取得の制限ではなく再利用の制限であり、短い出典明示付き引用は許される。**本書は複製せず要約と短い引用にとどめた。**辞退した URL は 0 本、失われた被覆は 0。**
>   🔴🔴 **ただし後段の「商業目的での利用禁止」は、THÉSEUS が飲食店向け商用 DB である以上、公開（`published: true`）の前に判断が要る。**本書は `published: false` の研究記録にとどまる。→ `❓` Open Questions ①
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性（`CDX-93` / `CDX-185`）── 3 経路のうち 2 経路が独立に閉じた**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ③ 🏛 **RDAP ↔ 登記本社** | `https://rdap.nic.fr/domain/bullesdecomptoir.fr` → **registrant `SAS LES VINS DU 7` / `6, rue de la Croix Malot` / `Landreville` / `10110`**（registrar IONOS SE・登録 2014-04-19・失効 2027-04-19）。🏛 SIRENE の `LES VINS DU 7` = SIREN `519991012`・法形態 `5710`（SAS）・Landreville `10110`。**法人名・法形態・番地・コミューン・郵便番号のすべてが一致。** | ✅ **閉じた** |
> | ② ✅ **公式表記本文の SIRET / TVA / メールドメイン** | 📄 `bullescomptoir-mentions.html`（2016-01-14 捕捉・16,695 B）本文: **`SAS Les Vins du 7 / 6 rue de la croix Malot / 10110 Landreville / SIRET 519 991 012 00013 / TVA FR365 199 91012 / contact@bullesdecomptoir.fr`**。🏛 SIRENE の TVA は **`FR36519991012`** ── **サイトが刷る TVA と完全一致し、その下 9 桁は自社 SIREN `519991012` に等しい。**🏛 Agence Bio の SIRET も **`51999101200013`** で刷られた SIRET と一致。 | ✅ **閉じた** |
> | ① 🏢 **機関の外部リンク** | 🏢 Ecocert 証明書ポータル（`certificat.ecocert.com`）は 3 事業者を実名・実住所で掲げるが、**いずれも `siteWebs` が空**。🏛 Agence Bio opendata も 3 件すべて `siteWebs: []`。 | ⚠️ **閉じない（機関側がウェブサイト欄を持たない）** |
>
> 🔴🔴 **`CDX-185` はここでも反証の側に立つ（`CDX-196` の系）。**「シャンパーニュのサイトに刷られた番号は CIVC のものかもしれない」は正しい警告だが、**本件で刷られているのは CIVC の番号ではなく自社の SIRET と TVA であり、両者とも登記と一致する。**したがってこの経路は真正性の証拠として有効である。**節ごとにしか判定できない。**
>
> 🔴🔴 **ドメイン推測の失敗を 1 件実測した（`D-2026-08-08-14` の再現・通算を 1 件押し上げる）。**
> **`charlesdufour.fr` は本生産者のものではない。**RDAP registrant は匿名化（`Ano Nymous`・registrar IKOULA）、ライブ本文（29,936 B）の `<meta name="description">` は **`Charles Dufour, Digital designer currently based in Bordeaux.`**、`keywords` は `directeur artistique, webdesign, UI & UX`。
> **文字列としては最ももっともらしい候補が、実在する無関係な事業であった。**`champagnecharlesdufour.fr` を採れたのは推測ではなく、**✅ 造り手自身の 📄 旧頁 `bullescomptoir-charlesdufour.html` 本文に `www.champagnecharlesdufour.fr` と書かれていたから**である（＝造り手の署名層からの導出）。
>
> ---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字（Row A） | `Charles Dufour` ／ `'Bulles de Comptoir #12, Caché dans l'Evidence,' Extra Brut` ／ $280 | 🔍 OBP |
| メニュー印字（Row B） | `Charles Dufour/Françoise Martinot` ／ `'Bistrøtage Rosé B.11,' Extra Brut` ／ $560 | 🔍 OBP |
| 造り手の自称（ブランド） | **`Champagne Bulles de Comptoir par Charles Dufour`** | ✅ 📄 |
| 造り手の自称（蔵） | **`Champagne Charles Dufour`** | 📄 |
| 取引区分 | 🔴 **`RM 29968-02`（Récoltant-Manipulant）**── 📄 mentions légales 本文に明記 | ✅ 📄 |
| 主たる法人 | **`SAS LES VINS DU 7`**・SIREN **`519991012`**・SIRET（旧）`51999101200013`・TVA `FR36519991012`・設立 **2010-01-01**・状態 **`A`**・NAF `01.21Z` | 🏛 ✅ |
| 第 2 法人（Row B のキー） | **`SAS DOMAINE FRANCOISE MARTINOT`**・SIREN **`520000977`**・SIRET（旧）`52000097700014`・TVA `FR55520000977`・設立 **2010-01-01**・状態 **`A`**・NAF `01.21Z` | 🏛 |
| 家族の旧法人 | **`EARL DUFOUR ROBERT ET FILS`**・SIREN `351655626`・**1989-08-03 設立**・状態 `A`（清算人 Charles・Julie／Gérant Françoise） | 🏛 |
| 栽培支援法人 | **`SAS VIGNOBLE DES 4 DUFOUR`**・SIREN `520110917`・NAF `01.61Z`・numeroBio `36360` | 🏛 🏢 |
| 人物 | **`DUFOUR CHARLES JEAN ROBERT`（生 1982-09）**／**`MARTINOT (DUFOUR) FRANÇOISE FERNANDE JUSTINE`（生 1956-02）**／`DUFOUR JULIE SIMONE GENEVIÈVE`（生 1979-05） | 🏛 |
| 住所 | **rue de la Croix Malot, 10110 Landreville**（4 番地＝EARL／6 番地＝Les Vins du 7／10 番地＝Domaine Françoise Martinot・Vignoble des 4 Dufour） | 🏛 ✅ 📄 |
| コミューン | **Landreville ＝ INSEE `10187` ／ 県 `10`（Aube）／ CP `10110` ／ 人口 395** | 🏛 |
| 連絡 | `contact@bullesdecomptoir.fr` ／ `+33 671 730 207` ／ 📄 **「Vente aux professionnels exclusivement」** | ✅ 📄 |
| 現行ドメイン | ⚠️ **無し。**`bullesdecomptoir.fr` は登録継続中（失効 2027-04-19）だが **ライブは HTTP 403**、`champagnecharlesdufour.fr` は **RDAP 404（失効）** | 🏛 |

🔴 **`CDX-129` の型（ヴィンテージを造った法人がもう存在しない）は立たない。**`LES VINS DU 7`・`DOMAINE FRANCOISE MARTINOT` とも **2010-01-01 設立・現在も `A`・`date_fermeture` は `None`**。両行のワインが造られた期間、両法人とも存在していた。

⚠️ **住所は 2026 年に動いている。**`LES VINS DU 7` の siège は **2026-03-23** に 6 rue de la Croix Malot → **18 rue du Suchot**（同じ Landreville）へ、`DOMAINE FRANCOISE MARTINOT` の siège は **2026-04-17** に Landreville → **Bar-sur-Seine（17 rue de la République）** へ移っている。🔴 **Agence Bio・Ecocert は依然として旧 SIRET／旧住所（ともに Landreville）で登録している** → `CDX-229`。

---

## Overview

✅ **Charles Dufour（1982 年生）は、オーブ県ランドルヴィル（コート・デ・バール、ウルス川流域）の récoltant-manipulant（`RM 29968-02`）。**家族のブドウ畑を継ぎ、2010 年に自身の法人 `Les Vins du 7` を立てて、有機認証（Ecocert FR-BIO-01・**engagement 2010-06-28**）の自然な造りへ全面転換した。

✅ **造り手自身の自己紹介（📄 2015 年捕捉、原文そのまま）**:
> 「Né en 1982. Vit et travaille à Landreville en Champagne. Vignoble de famille originaire de la Vallée de l'Ource dans la Côte des Bar, cultivé en Agriculture Biologique.」
> 英語版: 「**5 ha estate certified Organic with natural wines producing.**」

🔍 **規模は 5 ha。**⚠️ **これは造り手が英語版に 1 度だけ書いた数字で、本書が取得した全 16 頁のうち面積に触れるのはこの 1 箇所のみ**（`hectare` の出現は **0 回**、`5 ha` が **1 回**）。**更新年次は不明**であり、現在の面積は ❓。

✅ **商流は業務用に限定される**: 📄 contact 頁「Vente aux professionnels exclusivement」。さらに 🏛 Agence Bio の `venteAnnuaire` も **`venteProsGros: true` / `venteParticuliers: false`** で一致する（2 法人とも）。

🔴 **すべてのキュヴェが限定リリースで、売り切れたら二度と無い。**✅ 造り手の言葉:
> 「Chaque cuvée est produite en tirage limité … Once they're sold out, they're gone forever. I don't have any left.」

---

## History

✅ **家系のブドウ畑はウルス川流域（Vallée de l'Ource）に由来する**と造り手自身が書く（📄 2015）。

🏛 **登記はこれと整合する。**`EARL DUFOUR ROBERT ET FILS`（SIREN `351655626`）は **1989-08-03 設立**、Gérant は **Françoise Dufour（旧姓 Martinot、生 1956-02）**。⚠️ **登記は親子関係を明示していない**が、Charles（1982-09）と Julie（1979-05）が同 EARL の清算人であり、Charles が `Domaine Françoise Martinot` の Directeur Général である。

🔴 **世代交代の年は 2010 年に集中する。**`LES VINS DU 7`・`DOMAINE FRANCOISE MARTINOT`・`VIGNOBLE DES 4 DUFOUR` の **3 法人が 2010-01-01 に一斉に設立**され、🏛 Agence Bio 上の **有機転換 engagement も 2 法人とも `2010-06-28` で同日**（notification も `2011-04-03` で同日）。**同じ年に、法人の作り直しと有機転換が同時に行われている。**

✅ **造りの側でも 2010 年が起点である。**#4 以降のすべての `Bulles de Comptoir` が「**Assemblage perpétuel des vins du domaine … depuis 2010**」（2010 年からの永続ブレンド／ソレラ）と書く。

📄 **転換前の姿が 1 本だけ残っている。**シリーズ最初期の **`[prélude]`（récolte 2006）** は、原料の出所をこう書く:
> 「Vin issu de raisins cultivés sans désherbant et sans engrais chimique (**par EARL Robert Dufour & fils**)」
🔴 **すなわち 2006 年時点では、原料は家族の EARL のもので、表現は「除草剤・化学肥料不使用」であって「有機認証」ではない。**⚠️ **`Bulles de Comptoir` の全ロットが有機認証であるかのように語ってはならない。**

---

## Location

🏛 **Landreville ＝ INSEE `10187` ／ 県 `10`（Aube）／ CP `10110` ／ 人口 395 ／ 中心座標 `4.4659, 48.0755`。**`geo.api.gouv.fr` は正しく返す（同一パラメータの陽性対照 `Troyes` = `10387`・人口 62,088 も返る）。

✅ **造り手が公表する畑の内訳（📄 `#9 tradition` / `#10 tchin tchin` 頁、両者で一字一句同じ）**:
> 「**Sols argilo-calcaire du Jurassique Supérieur (Côte des Bar)**」
> 「**Crus terroirs de la Vallée de l'Ource, Landreville (80%) Celles sur Ource (10%) Essoyes (10%)**」

🏛 **3 コミューンとも実在し、いずれもウルス川流域に隣接する**: Landreville `10187`（4.466, 48.076）／ **Celles-sur-Ource `10070`**（4.421, 48.070）／ **Essoyes `10141`**（4.543, 48.047）。

🏛 **法令における「Côte des Bar」の定義（cahier des charges AOC Champagne、X.1° a）**── **2 版を独立に取得し、本文一致を確認した**:
> 「― la **Côte des Bar** entrecoupée de multiples vallées, réunissant le **Bar-sur-Aubois** à l'est et le **Bar séquanais** à l'ouest, **dans l'Aube et la Haute-Marne**.」

**抽出の生存証明（`CDX-132` 対策・`pdftotext -layout`、81,701 字 / 81,481 字）**: 文書内対照語 `commune` 28/28、`Aube` 5/5、`Ambonnay` 1/1、`CHAMPAGNE` 2/2、`Côte des Bar` 1/1。**ダイアクリティカル除去の前後でカウント不変**、**`CHAM PAGNE` 型の空白注入は 0 件**。**抽出は生きている。**

🔴 **その生きた抽出において、`Landreville` / `Celles-sur-Ource` / `Essoyes` / `Villenauxe` の出現は 2 版とも 0 件である。**
⚠️ **これは「これらの村が Champagne でない」ことを意味しない。**CDC IV は生産地域そのものを列挙せず **`« les territoires délimités par l'article 17 de la loi du 6 mai 1919 »`** に委任するからである（`CDX-186` / `CDX-196`（b）の型：**節を指定せずには CDC がコミューンを列挙するか否かは決まらない**）。**本書は法令からコミューンの帰属を主張せず、造り手自身の記述に依る。**

🔴🔴 **canonical `dufour-bistrotage-rose` の `subregion` = `"Villenauxe-la-Grande — Côte des Bar"` は、本調査のどの資料にも裏づけが無い。**
🏛 **Villenauxe-la-Grande ＝ INSEE `10420` ／ CP `10370` ／ 中心座標 `3.5428, 48.5951`。**同じオーブ県だが、**Landreville から大圏距離で実測 89.4 km 北西**にあり、CDC が Côte des Bar を構成すると書く **Bar-sur-Aubois（東）にも Bar séquanais（西）にも属さない。**
🔍 **造り手の全 16 頁における `villenauxe` の出現は 0 回。**🏛 **2 法人の Agence Bio 登録住所はいずれも Landreville `10187`。** → §Canonical Conflict ③ ／ `CDX-224`

---

## Farming

🏛 **有機認証（rule 10：範囲・期日・主体の 3 点をそろえる）**

| 主体 | 範囲 | 期日 | 認証機関 | 層 |
|---|---|---|---|---|
| **`LES VINS DU 7`**（numeroBio `100334`・SIRET `51999101200013`） | **Production ＋ Préparation**／`Raisin de cuve`・`Vins de raisin`・`Prairie permanente`／annuaire 区分 **`Viticulture`** | **engagement `2010-06-28`**・notification `2011-04-03`・**`ENGAGEE`**（`dateSuspension` / `dateArret` とも `null`）・`anneeReferenceControle` **2026** | **Ecocert France `FR-BIO-01`** | 🏛 🏢 |
| **`DOMAINE FRANCOISE MARTINOT`**（numeroBio `104757`・SIRET `52000097700014`） | **Production ＋ Préparation**／`Raisin de cuve`・`Vins de raisin`／annuaire 区分 **`Viticulture`** | **engagement `2010-06-28`**・notification `2011-04-03`・**`ENGAGEE`**・`anneeReferenceControle` **2026** | **Ecocert France `FR-BIO-01`** | 🏛 🏢 |
| **`VIGNOBLE DES 4 DUFOUR`**（numeroBio `36360`・SIRET `52011091700017`） | **Préparation のみ**・annuaire 区分 **`Entreprise de transformation Agro-Alimentaire - Cave`** | engagement **`2021-11-25`** | **Ecocert France `FR-BIO-01`**（🏢 証明書頁で「Fabricant & Transformateur」「Certification Agriculture biologique Europe (EU) 2018/848」を確認） | 🏛 🏢 |

✅ **造り手自身の表示も一致する。**キュヴェ頁は年代により 2 通りの文言を使い分ける（**この差は意味を持つ**）:
- **`Vin issu de raisins de l'Agriculture Biologique certifié par ECOCERT SAS FR-BIO-01`**（＝**原料が有機**。#2・#3・#4・#5・#6、rosexpress14/15、hors série）
- **`Vin Biologique` / `FR-BIO-01 Agriculture France`**（＝**ワインとして有機**。#7・#8・#9・#10、joli coin）
🔴 **前者から後者への切り替わりは #6 → #7 の間、すなわち 2017 年前後に起きている。**⚠️ **古いロットに「有機ワイン」と言わない。**

🔍 **測定した不在（推測ではない）**: 造り手の全 16 頁で **`biodynam` の出現は 0 回**。🏛 Agence Bio・Ecocert とも **ビオディナミ（Demeter / Biodyvin）の記載なし**。⚠️ **ビオディナミとは言わない。**

⚠️ **造り手は栽培作業そのもの（除草・施肥・防除・樹齢・仕立て）を一切公表していない。**取得した 16 頁は醸造仕様に集中しており、圃場管理の記述は「Agriculture Biologique」の一語に尽きる。→ `❓` Open Questions

---

## Winemaking

🔴 **本節はすべて造り手自身がキュヴェ頁に刷った仕様である（📄 同一ドメイン旧版）。**⚠️ **OBP の 2 行（`#12` と `Bistrøtage`）については、造り手の記述が存在しない。**下表は**シリーズの確立した手法**であって、当該 2 本の仕様ではない。

✅ **`Bulles de Comptoir` の骨格（#4 以降で不変）**
- **`Assemblage perpétuel des vins du domaine depuis 2010`** ── 2010 年に始まる**永続ブレンド（ソレラ）を foudre で維持**し、そこへ最新収穫の一部を継ぎ足して tirage する。造り手自身が英語で **`solera`** と書く（#10）。
- **セパージュ: `pinot noir (60%), chardonnay (30%), pinot blanc (10%)`**（#8・#9・#10 で明示。#4〜#7 は比率なしで同じ 3 品種）
- **`Ferments indigènes`（野生酵母）／`Wild yeast fermented`**
- 🔴 **`malolactic achieved` ── マロラクティック発酵は「行われる」。**「Les fermentations alcooliques et malo-lactiques sont naturelles」。🔍 **`malo` の出現は全 16 頁中 12 頁・計 28 回。反対の記述は 0 回。**
- **樽（fûts / pièces bourguignonnes）と大樽（foudres）で 1 年前後シュール・リー**、`soutirage à l'air`（空気に触れさせる澱引き）を経て tirage。**`sans collage`（無清澄）・`sans filtration`（無濾過）**（⚠️ ただし #3 `nouveau souffle` だけは **`une filtration`** と明記＝例外）
- **`Dosage extra brut … sans soufre ajouté`（SO₂ 無添加）**

🔍 **ドザージュは年を追って下がっている（実測）**

| キュヴェ | 収穫 | tirage | 開始デゴルジュマン | ドザージュ | 総 SO₂ |
|---|---|---|---|---|---|
| `[prélude]` | 2006 (100%) | 2007-07 | 2009-06 | `< 6 g/l` | 無添加 |
| `#2 bien vivant` | 2010 (100%) | 2011-10 | 2013-02 | `< 6 g/l` | 無添加 |
| `#3 nouveau souffle` | 2011 / 2010 (40%) | 2012-12 | 2014-03 | `< 6 g/l` | 無添加 |
| `hors série rosexpress` | 2011 (100%) | 2012-12 | 2014-03 | `< 6 g/l` | 無添加 |
| `#4 vinorama` | 2013 (20%) + 2010–11 (80%) | 2014-10 | 2016-01 | `< 4 g/l` | 無添加 |
| `#5 c'est joli !` | 2014 (80%) + réserve 2010–13 | 2015-08 | 2017-01 | `< 4 g/l` | 無添加 |
| `face b rosexpress14` | 2014 (100%) | 2015-08 | 2017-01 | `< 4 g/l` | 無添加 |
| `#6 la benjamine 2.0` | 2015 (80%) + réserve 2010–14 | 2016-10 | 2018-01 | `< 4 g/l` | 無添加 |
| `face b rosexpress15` | 2015 (100%) | 2016-10 | 2018 春 | `< 4 g/l` | 無添加 |
| `#7 assemblage` | 2016 (80%) + réserve 2010–15 | 2017-11 | 2019-03 | `< 4 g/l` | 無添加 |
| `face b orange sanguine` | 2016 (100%) | 2017-11 | 2019 春 | `< 4 g/l` | 無添加 |
| `face b joli coin` | 2017 (100%) | 2018-10 | 2020-01 | `< 3 g/l` | 無添加 |
| `#8 stillleben` | 2017 (85%) + réserve 2010–16 (15%) | 2019-10（秋） | 2020-01 | `< 3 g/l` | 無添加 |
| `#9 tradition` | 2018 (80%) + réserve 2010–17 (20%) | 2019-10 | 2021-01 | `< 2 g/l`（英語版は `< 3 g/l`）⚠️ | **`Total SO2 < 10 mg`** |
| `#10 tchin tchin` | 2019 (80%) + solera 2010–18 (20%) | 2020-11 | 2022-01 | `< 2 g/l` | **`Total SO2 < 15 mg`** |

⚠️ **`#9 tradition` はフランス語版が `< 2g/l`、英語版が `< 3g/l` と食い違う。**🔒 本書はどちらが正しいか主張しない。→ `❓`

🔴 **tirage からデゴルジュマン開始までの実測は 14〜20 か月であり、シリーズを通じて 24 か月に届いたことは一度も無い。**（最短 `#10` = 14 か月、最長 `[prélude]` = 23 か月）→ §Canonical Conflict ② ／ `CDX-226`

🔍 **測定した不在**: 全 16 頁で **`amphore` / `amphora` の出現は 0 回**、**`pinot gris` の出現は 0 回**、**`kimmeridg` の出現は 0 回**（造り手が書くのは `Jurassique Supérieur`）。

---

## Style

⚠️ **造り手はテイスティング・ノートを一切公表していない。**取得した 16 頁は**セパージュ・収穫年・醸造工程・tirage / dégorgement の日付・ドザージュ**だけを刷る。**香りや味わいを語る文は 1 文も無い。**
🔴 **したがって canonical の `tasting`（金柑・洋梨・白桃・イチゴ・オレンジの皮…）に造り手の裏づけは無い。**誤りとは限らないが**層が違う**。§Canonical Conflict ④

✅ **造り手の言葉から確実に言えるスタイルの骨格**は、香味語ではなく**構造**である:
- **ソレラ（2010 年からの永続ブレンド）を軸にした、ロットごとに異なるノン・ヴィンテージ**
- **樽発酵・野生酵母・MLF 完了・無清澄・無濾過**
- **エクストラ・ブリュット（近年 < 2〜3 g/l）かつ SO₂ 無添加、総 SO₂ 10〜15 mg 以下**
- **ロゼは「vin de presse ＋ pinot noir のキュヴェ」の組み立て**（`rosexpress` 系は `œil de perdrix`）**あるいは全房セミ・カルボニックのマセラシオン**（`orange sanguine` = 7 日間、`joli coin` = 4 日間）

🔍 **ラベルは毎ロット別のイラストレーターが描く**（Emmanuel Pierre／Guillaume Reynard／Philippe Dabasse／Harriet Sharpe／Aiste Gureviciute／Elise Pavelot／Joan Hudson／Vroni Von Manz／Asphalt Dune）。**「毎回ラベルが違う」はブランドの中核であり、造り手自身が全頁でイラストレーター名をクレジットしている。**

---

## Important Cuvées

✅ **`Bulles de Comptoir` は番号付きシリーズ ＋ `face b`（別枠のロゼ／マセラシオン）＋ `hors série` の 3 系統。**造り手が公表した全ラインナップ（📄 実測）:

| 系統 | キュヴェ | 位置づけ |
|---|---|---|
| 前史 | **`[prélude]`**（récolte 2006） | シリーズ最初期。原料は `EARL Robert Dufour & fils`、**有機認証前** |
| série | **`#2 bien vivant`** / **`#3 nouveau souffle`** / **`#4 vinorama`** / **`#5 c'est joli !`** / **`#6 la benjamine 2.0`** / **`#7 assemblage`** / **`#8 stillleben`** / **`#9 tradition`** / **`#10 tchin tchin`** | 番号順。#4 以降がソレラ由来 |
| face b | **`rosexpress14`** / **`rosexpress15`** / **`orange sanguine`** / **`joli coin`** | ロゼ・マセラシオン系 |
| hors série | **`rosexpress`**（récolte 2011） | 番号外 |

🔴 **`#1` の頁は Archive に存在しない**（`la série` のナビゲーションも `[prélude] → #2 → #3` と続く）。❓ **`#1` が存在したのか、`[prélude]` が実質の #1 なのかは確定できない。**

🔴🔴 **OBP Row A ＝ `#12 Caché dans l'Évidence` は、造り手の公表資料に存在しない。**Archive の捕捉は **`#10`（2022-06-26）で止まる**。⚠️ **`#11` も `#12` も、この 233 URL のどこにも現れない。**
🔍 **したがって `#12` について本書が言えるのは、シリーズの型（ソレラ・野生酵母・MLF 完了・無清澄無濾過・SO₂ 無添加・エクストラ・ブリュット）だけであり、`#12` 固有の数値は一切言えない。**

🔴🔴 **OBP Row B ＝ `Bistrøtage Rosé B.11` は、さらに強い沈黙である。**
🔍 **`bistro` という文字列は、造り手の全 16 頁・233 URL で 0 回。**`martinot` も **0 回**。
🏛 **`bistrotage.com` / `francoisemartinot.fr` / `domaine-francoise-martinot.fr` / `martinot-champagne.fr` は Archive CDX **すべて 0 行**、RDAP **すべて 404（未登録）**。
⚠️ **`Bistrøtage` の `ø` はデンマーク語等の字母であり、フランス語の正書法には無い。**メニューが刷る綴りが**ラベル上の意匠的な綴り**なのか、**メニュー側の装飾**なのかを、本書は判定できない。canonical 側は `Bistrotage`（ø なし）と書く。
❓ **`B.11` の意味は不明。**🔍 **造り手のロット命名は 2 系統ある** ── 番号（`#2`…`#10`）と**収穫年サフィックス**（`rosexpress14` = 収穫 2014、`rosexpress15` = 収穫 2015）。**後者の型なら `B.11` は「ベース 2011」を指しうるが、これは機構の指摘であって証拠ではない。断定しない。**
🔴 **→ 物理ラベル確認タスクを起こす（`§Open Questions` ③）。メニュー・データだけでは、この行を確定できない。**

🏛 **TTB COLA は本セッションで測定不能である（陰性を報告してはならない）。**
`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search` に 6 クエリを投げ、全件 HTTP 200・44,929〜47,721 B を返したが、**本文は `Please enable JavaScript to view the page content. Your support ID is: …` の CAPTCHA 殻**であった。
🔴 **陽性対照 `%BOLLINGER%`（47,721 B）も同じ殻を返して落ちた。**`Total Matching Records:` は 6 件すべてで **不在**。**したがって「Charles Dufour の COLA が無い」とは言わない。**本セッションでは**測っていない**。→ `CDX-227`

---

## Staff Notes

⚠️ ① 🔴🔴 **「Charles Dufour と Françoise Martinot は同じ蔵」と言わない。また「無関係な別の蔵」とも言わない。**
言ってよいのは事実だけである ── 🏛 **`Les Vins du 7`（SIREN `519991012`）と `Domaine Françoise Martinot`（SIREN `520000977`）は別々の登記法人・別々の有機認証事業者で、ランドルヴィルの同じ通り（rue de la Croix Malot）に並び、Charles Dufour が両方の役員を務める。Françoise Martinot は登記上 `Dufour (Martinot)` の複合姓を持ち、家族の EARL の Gérant である。**
**接客の一言としては「同じ一家が、ランドルヴィルの同じ通りで営む 2 つの登録上別の蔵です」が事実に最も近い。**

⚠️ ② 🔴🔴 **「マロラクティック発酵をしない」と絶対に言わない。**造り手は全キュヴェで **`malolactic achieved` / 「les fermentations … malo-lactiques sont naturelles」** と明記する（12 頁・28 回）。**canonical `dufour-bulles-de-comptoir-12` の `winemaking` は「マロラクティック発酵なし」と書いており、これは造り手の記述の反転である。**

⚠️ ③ 🔴 **「ピノ・グリを使う」と言わない。**造り手の公表セパージュは一貫して **ピノ・ノワール 60% / シャルドネ 30% / ピノ・ブラン 10%**。**`pinot gris` は全 16 頁で 0 回。**canonical は 2 レコードとも `Pinot Gris` を含むが、裏づけが無い。
✅ **「ピノ・ブランを使う」は言ってよい**（24 回・7 頁）。**シャンパーニュで珍しいのはピノ・ブランのほうである。**

⚠️ ④ 🔴 **「アンフォラを使う」と言わない。**`amphore` / `amphora` は **0 回**。造り手が書く容器は **fûts（樽）・pièces bourguignonnes・foudres（大樽）・cuves（タンク）** のみ。

⚠️ ⑤ 🔴 **「澱の上で 24 か月以上」と言わない。**造り手が公表する **tirage → デゴルジュマン開始は実測 14〜20 か月**で、24 か月に達したロットは一つも無い。**言えるのは「樽で約 1 年シュール・リー熟成のあと瓶詰め、瓶内でさらに 1 年強寝かせてロットごとに順次デゴルジュマン」。**

⚠️ ⑥ **「キンメリジャン」は造り手の言葉ではない。**造り手が書くのは **`Sols argilo-calcaire du Jurassique Supérieur`（上部ジュラ紀の粘土石灰質）**。⚠️ **キンメリジャンは上部ジュラ紀の一階であり矛盾はしないが、造り手はそう書いていない。**「シャブリと同じ地質」も造り手の言葉ではない。

⚠️ ⑦ 🔴 **`Bistrøtage Rosé B.11` については「造り手の公表資料が存在しない」と正直に言う。**造り手のサイト全体で `bistro` は 0 回。**シリーズ（Bulles de Comptoir）の仕様をこの 1 本に持ち込まない。**「B.11 はベース 2011 の意味です」も**言わない**（未確認）。**$560 という価格に見合う説明を、推測で埋めない。**

⚠️ ⑧ **「ビオディナミ」と言わない。**言えるのは **Ecocert FR-BIO-01 の有機認証（2 法人とも engagement 2010-06-28、2026 年の管理年次で `ENGAGEE`）**まで。

⚠️ ⑨ **古いロットに「有機ワイン」と言わない。**#6 までは **`Vin issu de raisins de l'Agriculture Biologique`（原料が有機）**、#7 以降が **`Vin Biologique`（ワインとして有機）**。造り手自身が表示を切り替えている。

⚠️ ⑩ **「毎ロット違う」は言ってよいが、その根拠はソレラである。**✅ 造り手は「2010 年からの永続ブレンド（solera）に最新収穫を継ぎ足す」と書く。**「毎回まったく別のワイン」ではなく「同じ永続ブレンドが年ごとに姿を変える」が正しい。**

⚠️ ⑪ 🔴 **「モンゲ」「コート・デ・ブラン」等と混同しない。所在はランドルヴィル（オーブ県・コート・デ・バール、ウルス川流域）。**canonical の一方が書く **`Villenauxe-la-Grande` は実測 89.4 km 離れており、造り手の資料に 0 回しか出てこない**（＝一度も出てこない）。

⚠️ ⑫ **「蔵元サイトを見てください」と案内しない。**`bullesdecomptoir.fr` は **ライブが HTTP 403**、`champagnecharlesdufour.fr` は **失効済**。**現在アクセスできる公式サイトは無い。**

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。escalate only ── 勝者を選ばず、重複も統合しない。**

🔍 **canonical 実測 2 レコード**: `dufour-bulles-de-comptoir-12`（`producer: "Charles Dufour"`）／ `dufour-bistrotage-rose`（`producer: "Charles Dufour / Françoise Martinot"`）

---

**① 🔴🔴 `winemaking` がマロラクティック発酵を反転させている**

- ① 対象 ID: **`dufour-bulles-de-comptoir-12`**
- ② 何が問題か: `winemaking` が **「マロラクティック発酵なし」**、`winemaking_en` が **`No malolactic fermentation.`** と書く。
- ③ 証拠: ✅ 造り手は全キュヴェ頁で **`Wild yeast fermented and malolactic achieved.`** ／ 「Les fermentations alcooliques et **malo-lactiques** sont naturelles (ferments indigènes)」と明記。🔍 `malo` の出現は **16 頁中 12 頁・計 28 回、反対の記述は 0 回**。
- ④ OBP 影響: **$280 の行。**MLF の有無は酸の印象・料理合わせ・保存性の説明に直結し、ソムリエが客前で最も口にしやすい技術語である。**現状の canonical をそのまま読むと必ず虚偽になる。**
- ⑤ 推奨（**実行しない**）: `winemaking` / `winemaking_en` から MLF 否定文を除去し、造り手の `malolactic achieved` に置換。
- ⑥ 確度: **High。**造り手の一次記述が 12 頁で一貫。

---

**② 🔴 `aging` と一部の技術値に一次的裏づけが無い（両レコード）**

| フィールド | canonical の記載 | ✅ 造り手の記述 | 判定 |
|---|---|---|---|
| `aging`（両レコード） | `24+ months sur lie` | **樽で約 12 か月シュール・リー。tirage → デゴルジュマン開始は実測 14〜20 か月** | 🔴 **24 か月に達したロットは 0** |
| `dosage`（両レコード） | `Extra Brut — 2–4 g/L` | **近年は `< 2 g/l`（#9・#10）、中期 `< 4 g/l`、初期 `< 6 g/l`** | ⚠️ 帯としては近いが、**`#12` の値は非公表** |
| `winemaking`（`…-12`） | **「アンフォラや古樽を使用するロットもある」** | 🔍 **`amphore` / `amphora` = 0 回。**容器は fûts / pièces bourguignonnes / foudres / cuves のみ | 🔴 **裏づけ無し** |
| `winemaking`（`…-12`） | 「手作業デゴルジュマン」 | ✅ 「dégorgées **par lots successifs**」（＝ロットごとに順次）。**手作業とは書いていない** | ⚠️ **裏づけ無し** |
| `winemaking`（両） | 「低SO₂」／「自然酵母」 | ✅ `sans soufre ajouté`・`Total SO2 < 10〜15 mg`・`ferments indigènes` | ✅ **一致** |
| `terroir`（`…-12`） | 「ランドルヴィル（畑の約80%）、セル＝シュル＝ウルス、エソワ」 | ✅ **`Landreville (80%) Celles sur Ource (10%) Essoyes (10%)`** | ✅ **一致（このフィールドは正確）** |
| `terroir`（`…-12`） | 「**キンメリジャン石灰岩土壌（シャブリと同じ地質）**」 | ✅ **`Sols argilo-calcaire du Jurassique Supérieur`**。🔍 `kimmeridg` = **0 回** | ⚠️ **矛盾はしないが造り手の語ではない** |

- ④ OBP 影響: 中。`aging` と容器はソムリエが説明に使う。 ⑤ 推奨（**実行しない**）: 裏づけの無い 4 値を `Unknown` に落とす。 ⑥ 確度: **High**（`amphore` 0 回・24 か月超 0 ロットは機械的に測定）。

---

**③ 🔴🔴 `dufour-bistrotage-rose` の `subregion` が地理的に成立しない**

- ① 対象 ID: **`dufour-bistrotage-rose`**
- ② 何が問題か: `subregion` = **`"Villenauxe-la-Grande — Côte des Bar"`**。同一生産者のもう 1 レコードは **`"Landreville — Côte des Bar"`**。**canonical 内部で 1 対 1 に割れている。**
- ③ 証拠: 🏛 `geo.api.gouv.fr` ── Villenauxe-la-Grande `10420`（CP `10370`・`3.5428, 48.5951`）と Landreville `10187`（CP `10110`・`4.4659, 48.0755`）は **大圏距離 89.4 km**。🏛 CDC X.1° a) は Côte des Bar を **`Bar-sur-Aubois`（東）と `Bar séquanais`（西）** の結合として定義し、Villenauxe はそのいずれでもない。🔍 造り手の全 16 頁で **`villenauxe` = 0 回**。🏛 **`Domaine Françoise Martinot` の Agence Bio 登録住所は Landreville `10187`**（Ecocert 証明書も同じ）。
- ④ OBP 影響: **$560 の行。**産地はメニュー説明の第一情報である。
- ⑤ 推奨（**実行しない**）: `subregion` を `Landreville — Côte des Bar` に寄せる案が自然だが、**Row B の生産主体は別法人であり、その畑がランドルヴィルにあると造り手が明言した資料を本書は取得していない。**したがって推奨は **`Unknown` への降格**にとどめる。
- ⑥ 確度: **「Villenauxe が誤り」は High／「Landreville が正しい」は Medium。**

---

**④ ⚠️ 両レコードの `tasting` / `description` / `obp_note` に造り手の裏づけが無い**

- ③ 証拠: ✅ **造り手はテイスティング・ノートを一切公表していない**（取得 16 頁に香味を語る文が 0 文）。canonical の「金柑、洋梨、白桃、スパイス、オレンジの皮」「イチゴ、オレンジの皮、…複雑な花のニュアンス」は造り手に由来しない。
- ⚠️ **誤りとは限らないが層が違う。**`obp_note` の「ピノ・ブランやピノ・グリなど…忘れられた品種」は、**ピノ・ブランは正しく、ピノ・グリは裏づけが無い**（`pinot gris` = 0 回）。**1 文の中で半分だけが正しい。**
- ④ OBP 影響: 中。 ⑤ 推奨（**実行しない**）: ピノ・グリの言及を除去。テイスティングは 🔍 由来の明示。 ⑥ 確度: High。

---

**⑤ 🔴🔴 生産者レイヤーの分裂 ── ただし本書は統合を推奨しない**

- ① 対象 ID: **`dufour-bulles-de-comptoir-12`（`producer: "Charles Dufour"`・`producer_id: producer:charles-dufour`）** ／ **`dufour-bistrotage-rose`（`producer: "Charles Dufour / Françoise Martinot"`・`producer_id: producer:charles-dufour-francoise-martinot`）**
- ② なぜ重複に見えるか: **`id` の接頭辞が両方 `dufour-` で共通**、`producer` 文字列は一方が他方の**部分文字列**（`"Charles Dufour"` ⊂ `"Charles Dufour / Françoise Martinot"`）。**素朴な部分文字列名寄せなら必ず 1 件に潰れる。**
- ③ 証拠: 🏛 **2 つの独立した SIREN（`519991012` / `520000977`）、2 つの numeroBio（`100334` / `104757`）、2 通の Ecocert 証明書（`8D7ED663-…` / `A16067DE-…`）、2 つの TVA（`FR36519991012` / `FR55520000977`）。**同時に 🏛 **役員は重なる**（Charles Dufour が前者の Président、後者の Directeur Général）。
- ④ OBP 影響: **統合すれば $280 の行と $560 の行が 1 レコードに潰れうる。**これは `CDX-211` で実測された「価格の異なる 2 本が 1 レコードに潰れる」型と同一である。
- ⑤ 推奨（**実行しない**）: **統合しない。**2 つの `producer` を残したまま、**「同一家族・共通役員の別法人」という関係を表現する新フィールド（例: `producer_group`）**を検討する。🔒 **本書は設計を提案するのみで実装しない。**
- ⑥ 確度: **「別法人であること」は High**（登記・認証とも二重に独立）。**「1 軒として扱うべきか」は未決。**

---

**⑥ 🔍 matcher について記録のみ（`CDX-221`）**

- Row A: `cuvee_state: alias`。メニュー `Bulles de Comptoir #12, Caché dans l'Evidence` ⊆ canonical `Bulles de Comptoir #12 "Caché dans l'Évidence" Extra Brut`。**アクセント（`e`/`é`）と引用符を跨ぐ包含判定は働いている。マッチ先そのものは正しい。**⚠️ **ただし `alias` / 0.9 は正しさの情報を持たない**（上記 ①〜④ が同一レコードから出ている）。
- Row B: 🔴 **`cuvee_state: unresolved` / `0.0`。だが canonical はこのキュヴェを保持している**（`dufour-bistrotage-rose` = `Bistrotage Rosé Extra Brut`）。
  🔍 **落ちた理由は 2 つの機械的差分**: ① メニュー `Bistrøtage` の **`ø`** が canonical の `o` に正規化されていない（`é`→`e` は効いているのに `ø`→`o` は効いていない）／ ② メニュー側の末尾トークン **`B.11`** が canonical 名に無く、包含判定が成立しない。
  🔴 **`producer_state` は `exact` で通っているため、生産者は当たり、キュヴェだけ落ちている。**canonical にレコードが在るのに `unresolved` になる、**回収可能な取り落とし**である。
  ⚠️ **ただし `CDX-135` の教訓に従い、素朴な全文一致拡張は推奨しない。**`prose` フィールドは matching から除外必須。

---

## Sources

**✅📄 造り手の署名層（`bullesdecomptoir.fr` ── RDAP registrant `SAS LES VINS DU 7` と mentions légales の SIRET / TVA で真正性を二重に確認済。ライブは 403 のため Archive の同一ドメイン旧版で復元）**
- CDX `matchType=domain`: **233 ユニーク URL / 2015-12-29 → 2022-06-26**
- `…/bullescomptoir-mentions.html`（📄 2016-01-14・16,695 B）── `RM 29968-02` / `SAS Les Vins du 7` / `SIRET 519 991 012 00013` / `TVA FR365 199 91012` / `contact@bullesdecomptoir.fr`
- `…/bullescomptoir-charlesdufour.html`（📄 2015-12-29・14,061 B）── 生年 1982・Landreville・Vallée de l'Ource・**5 ha**・`www.champagnecharlesdufour.fr`
- `…/bullescomptoir-contact.html`（📄 2015-12-29・13,662 B）── 業務用限定・限定リリース方針
- `…/bullescomptoir-laserie.html`（📄 2015-12-29・22,238 B）── シリーズ構成
- キュヴェ 12 頁: `prelude`・`bienvivant`・`nouveausouffle`・`vinorama`・`cestjoli`（+`page10`）・`benjamine`・`assemblage`・`stilllben`・`page18`(=`#9 tradition`)・`tchintchin`・`horsserie3`・`rosexpress`・`rosexpress2`(+`page11`)・`orangesanguine`・`jolicoin`
- 📄 `champagnecharlesdufour.fr`（2014-02-03・1,307 B）── 「Champagne Charles Dufour, rue de la Croix Malot 10110 Landreville」＋ `contact@champagnecharlesdufour.fr`

**🏛 公的登記・法令**
- `recherche-entreprises.api.gouv.fr/search` ── `q=CHARLES DUFOUR&departement=10`（9 件）／`q=MARTINOT&departement=10`（**149 件**）／SIREN 直引き 5 件の `dirigeants` 込み全文
- `rdap.nic.fr/domain/…` ── 12 ドメイン照会。`bullesdecomptoir.fr` = **registrant `SAS LES VINS DU 7` / 6 rue de la Croix Malot / Landreville 10110**（陽性対照 `afnic.fr` は AFNIC 実名を返す）
- `geo.api.gouv.fr/communes` ── Landreville `10187` / Celles-sur-Ource `10070` / Essoyes `10141` / Villenauxe-la-Grande `10420` / Bar-sur-Seine `10034`（陽性対照 `Troyes` = `10387`・人口 62,088）
- `opendata.agencebio.org/api/gouv/operateurs/` ── `siret=51999101200013`（numeroBio `100334`）／`siret=52000097700014`（`104757`）／`siret=52011091700017`（`36360`）／`nom=MARTINOT`（7 件）
- `extranet.inao.gouv.fr/fichier/3-CDC-Champagne-PNO.pdf`（**928,728 B**・md5 `c0d8200339c7f377e53f7558c2424ee1`）
- `extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf`（**568,833 B**・md5 `73501cc16856b42aece0d6e88252a6b1`・homologué 版）── **2 版で X.1° a) の本文一致を確認**

**🏢 機関発行者**
- `certificat.ecocert.com/entreprise/8D7ED663-8E95-4F45-B74C-89910EC663FC`（`LES VINS DU 7`）
- `certificat.ecocert.com/entreprise/A16067DE-9264-449D-BDA2-2C630D6ABEF4`（`DOMAINE FRANCOISE MARTINOT`）
- `certificat.ecocert.com/entreprise/1A92B19C-19ED-4CD7-8F74-FFAA93114AB2`（`VIGNOBLE DES 4 DUFOUR`・30,823 B・「Fabricant & Transformateur」「EU 2018/848」）

**⚠️ 沈黙・不到達（測定した不在／測定できなかった不在を区別する）**
- 🔴 **測定できなかった不在**: **TTB COLA。**6 クエリすべてが JS/CAPTCHA 殻（44,929〜47,721 B）。**陽性対照 `%BOLLINGER%` も落ちた。したがって COLA からは何の不在も報告しない。** → `CDX-227`
- 🔍 **測定した不在（有効な不在）**: 造り手の全 16 頁における `bistro` **0 回**、`martinot` **0 回**、`villenauxe` **0 回**、`pinot gris` **0 回**、`amphore`/`amphora` **0 回**、`kimmeridg` **0 回**、`biodynam` **0 回**、`hectare` **0 回**（対照: `pinot noir` 43 回、`malo` 28 回、`pinot blanc` 24 回、`chardonnay` 24 回 ── **コーパスは生きている**）
- 🏛 **RDAP 404（未登録）**: `charles-dufour.fr`・`champagne-charles-dufour.fr`・`champagnecharlesdufour.fr`・`lesvinsdu7.fr`・`vignobledes4dufour.fr`・`domainefrancoisemartinot.fr`・`bistrotage.fr`・`bulles-de-comptoir.fr`・`les-vins-du-7.fr`
- 🔴 **`charlesdufour.fr` は取得したが採らない。**実在する**無関係な事業**（ボルドーのデジタル・デザイナー）である。
- ⚠️ **Agence Bio・Ecocert とも `siteWebs` 欄が空**であり、経路 ①（機関の外部リンク）はこの生産者では閉じない。
- ⚠️ **造り手は Instagram へリンクする**（📄 2020 年版のアイコン）が、一次発信の検証可能性を担保できないため採らない。
- 🚫 **輸入業者・小売・雑誌の記述は事実の出典として一切採らない。**`Bistrøtage` について流通側の記述は存在するが、**本書はそれを事実に変換しない。**造り手は沈黙している、と書く。

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE 5 法人 ＋ 🏛 RDAP ＋ ✅ mentions légales（SIRET / TVA 一致）＋ 🏢 Ecocert | **100%** |
| Overview | ✅ 造り手の自己紹介 ＋ 🏛 Agence Bio（商流）／⚠️ 面積 5 ha は 1 箇所・年次不明 | **80%** |
| History | 🏛 登記 3 法人の設立年 ＋ 🏛 有機転換日 ＋ 📄 `[prélude]` の転換前記述 | **80%** |
| Location | ✅ 造り手の cru 内訳（80/10/10）＋ 🏛 INSEE 3 コミューン ＋ 🏛 CDC X.1° a) | **90%** |
| Farming | 🏛 Agence Bio ＋ 🏢 Ecocert（範囲・期日・主体の 3 点そろう）／🔴 **圃場管理の記述は造り手が非公表** | **70%** |
| Winemaking | ✅ 15 ロットの仕様を日付単位で一次確認（表）／⚠️ **OBP 2 行そのものの仕様は非公表** | **75%** |
| Style | 🔴 **造り手はテイスティング・ノートを一切書かない。**構造的上限 | **50%** |
| Important Cuvées | ✅ 15 キュヴェを網羅／🔴 **`#12` と `Bistrøtage` は造り手資料に不在**・🏛 COLA は測定不能 | **60%** |
| Canonical Conflict | 🔍 2 レコード × 全技術フィールドを一次記述に機械照合（語数カウント付き） | **100%** |
| **総合** | | **🔴 78%** |

reached_70: YES

**帯**: **Medium-High。**
✅ 一次層は厚い（同一ドメインの 16 頁・15 ロットの技術仕様を日付単位で復元）。🏛 は独立に 5 系統（SIRENE / RDAP / INSEE geo / INAO CDC / Agence Bio）、🏢 が 1 系統（Ecocert）。**ドメインの真正性は経路 ②（自社 SIRET / TVA と登記の一致）と経路 ③（RDAP registrant と登記本社の一致）が独立に閉じている。**
**70% を満たす根拠**: ソムリエは Row A について、蔵の同定・所在・有機認証・シリーズの造り（ソレラ・野生酵母・MLF 完了・無清澄無濾過・SO₂ 無添加・エクストラ・ブリュット）を**虚偽なしに**語れる。**must-not-say リストが 12 項目あり、canonical をそのまま読むと必ず踏む 3 つの地雷（MLF なし／ピノ・グリ／アンフォラ）を封じてある。**
**天井の理由**: ①**造り手が香味を一切書かない**ため `Style` が構造的に 50% で止まる。②**OBP 2 行のキュヴェ（`#12`・`Bistrøtage`）が、造り手の公表資料に存在しない。**Archive は `#10`（2022）で止まり、`Bistrøtage` は 0 件。③ **TTB COLA が本セッションで測定不能**であり、米国流通側の一次確認ができていない。

---

## Open Questions

1. ❓🔴 **`bullesdecomptoir.fr` の mentions légales が定める「商業目的での情報利用の禁止」を、THÉSEUS（飲食店向け商用 DB）の `published: true` 段階でどう扱うか。**本書は要約と短い出典明示引用にとどめ、`published: false` の研究記録として置く。🔒 **Akio の裁定事項。**
2. ❓🔴🔴 **`Bulles de Comptoir #12 "Caché dans l'Évidence"` の実仕様（セパージュ比率・収穫年・ソレラ比率・tirage / dégorgement・ドザージュ）。**造り手の公表資料は `#10`（2022）で止まる。**`#11` も `#12` も存在しない。**canonical が持つ値の出所は不明。
3. ❓🔴🔴 **`Bistrøtage Rosé B.11` ── 物理ラベル確認タスクを起こす。**判定すべきは 4 点: ① ラベル上の生産者表記は `Charles Dufour` 単独か、`Charles Dufour / Françoise Martinot` の併記か ② 綴りは `Bistrøtage`（ø）か `Bistrotage` か ③ `B.11` の意味（ベース年か、ロット番号か） ④ ラベル記載の RM / NM 番号はどちらの法人のものか。**メニュー・データだけでは確定できない。**
4. ❓ **`Domaine Françoise Martinot`（SIREN `520000977`）は自社名義でどのワインを出しているか。**🏛 有機認証は `Production ＋ Préparation`・`Vins de raisin` を持ち、独立した醸造主体である。**しかし造り手の署名層に一度も現れない。**
5. ❓ **`#1` は存在したか。**Archive のナビゲーションは `[prélude] → #2 → #3` と続き、`#1` の頁が無い。
6. ❓ **`#9 tradition` のドザージュ ── フランス語版 `< 2 g/l` と英語版 `< 3 g/l` のどちらが正しいか。**同一頁内で食い違う。
7. ❓ **現在の栽培面積。**造り手が書いた `5 ha` は 📄 2015 年捕捉の英語版に 1 度だけ。3 法人体制の現在の合計面積は不明。
8. ❓ **圃場管理の実際**（除草・施肥・防除・樹齢・仕立て・収量）。造り手は「Agriculture Biologique」以上を公表していない。
9. ❓ **TTB COLA における `Charles Dufour` / `Bistrotage` のラベル承認と米国輸入者。**本セッションは CAPTCHA 殻に阻まれ**測定できていない**（陽性対照も落ちた）。**別セッションで陽性対照 `%BOLLINGER%` の生存を確認したうえで再測定すること。**
10. ❓ **2026 年の 2 件の siège 移転の意味** ── `LES VINS DU 7` は 2026-03-23 に 18 rue du Suchot へ、`DOMAINE FRANCOISE MARTINOT` は 2026-04-17 に Bar-sur-Seine へ。**事業再編か単なる住所整理か、登記からは読めない。**
