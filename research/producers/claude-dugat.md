# Claude Dugat

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Claude Dugat"` を持つレコードは実測 1 件**（`claude-dugat-griotte-2015`）。
> 🔍 **全文字列走査（NFKD 分解＋結合文字除去＋小文字化で `dugat`）は 4 レコードに当たる。**内訳は `claude-dugat-griotte-2015` ＋ **`Domaine Dugat-Py` の 3 件**（`dugat-py-vv-2021` / `dugat-py-mazis` / `dugat-py-chambertin`）。**他生産者の散文への混入は 0 件。**
> 🔴 **ブリーフが警告した「姓の全文走査が英語散文フィールドで 100% 偽陽性を返す」型は、本生産者では立たなかった。**フィールド別に分解した実測は下表のとおりで、`description_en` / `obp_note_en` / `tasting_en` に当たった 3 件は**すべて Dugat 姓を実際に名乗る 2 生産者のレコード自身**であり、無関係な生産者の引用ではない。**判別子がフィールドであるという原則は正しいが、「散文ヒット＝偽陽性」は成り立たない。フィールド別に分解して、当たったレコードの `producer` を見るまで判定できない。**
>
> | 走査 locus | ヒット数 | 当たったレコード |
> |---|---|---|
> | `producer` 完全一致 `"Claude Dugat"` | **1** | `claude-dugat-griotte-2015` |
> | `producer` 部分一致 `dugat` | **4** | 上記 ＋ `Domaine Dugat-Py` 3 件 |
> | `id` 部分一致 `dugat` | **4** | 同上 |
> | `name` 部分一致 `dugat` | **0** | — |
> | 全フィールド走査（フィールド別分解） | **4 レコード** | `id` 4 ／ `producer` 4 ／ `description_en` 3 ／ `obp_note_en` 3 ／ `obp_note` 2 ／ `tags` 2 ／ `tasting_en` 2 ／ `winemaking_en` 1 |
>
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ 384 は引用しない（`CDX-69`）。
> 🔍 `subregion == "Gevrey-Chambertin"` の canonical レコードは実測 **10 件**（9 生産者）。
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（`recherche-entreprises` / SIRENE・INAO cahier des charges・Légifrance / JORF・Agence Bio opendata・RDAP） ／ `🏢` **機関発行者**（INAO 製品ページ・Demeter） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 🔴🔴 **本書に `✅` は 1 つも無い。造り手の署名層は存在しないことを証明した（【手順 0】【手順 0-b】）。**
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:3a4fd61157` | `FRANCE \| RED > BURGUNDY` | `"Griotte-Chambertin Grand Cru"` | 2015 | **$4,800** | `exact` **1.0**（`producer:exact` / `cuvee:exact` / `vintage:exact`） |
>
> 🔍 **`_parts.label` は `null`、`_parts.appellation_display` = `Griotte-Chambertin`、`_parts.rank` = `Grand Cru`。印字文字列は裸の AOC 名であり、キュヴェ名を含まない。**
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`prefix` + `/*` は使わない）**
>
> `https://web.archive.org/cdx/search/cdx?url=<domain>&matchType=domain&output=json&fl=original&collapse=urlkey&limit=5000`
>
> | ドメイン | ユニーク URL | 判定 |
> |---|---|---|
> | `claudedugat.com` | **0** | 捕捉なし |
> | `claudedugat.fr` | **0** | 捕捉なし |
> | `domaineclaudedugat.com` | **0** | 捕捉なし |
> | `lagibryotte.com` | **0** | 捕捉なし |
> | `gibryotte.fr` | **0** | 捕捉なし |
> | 🔴 `claude-dugat.com` | **57**（生ロー 218・全て `200`） | **2004-04-10 → 2008-05-13。全て NameBargain.com の駐車ページ。**下記 |
> | 🔴 `dugat.fr` | **351** | **無関係な実在事業。**下記 |
>
> **陽性対照**: `vins-bourgogne.fr` は `limit=20000` に対し **20,000 ちょうど**を返した。🔴 **これは `CDX` の `limit=N` 無告知打ち切りの再現である**（ブリーフの警告どおり。丸い上限値に一致した計数は計数ではない）。**Archive は本 session 中、生存していた。**
>
> 🔴 **`claude-dugat.com` の 2004-04-10 捕捉本文を実際に読んだ。**`<title>` = **`Namebargain.com :: CLAUDE-DUGAT.COM :: Parked Domain`**、本文 = 「This domain name was recently registered at NameBargain.com」＋広告リンク列（Insurance / Home Loan / Credit Cards / Travel / **Wine** …）。**本文中の `gevrey` / `bourgogne` / `chambertin` / `vin` はいずれも 0 回。**218 捕捉すべてが `200` である。⚠️ **HTTP 200 の 218 連発は「サイトがあった」の証拠にならない。**現在は RDAP 404（未登録）。
>
> 🔴 **`dugat.fr` は登記されているが、造り手のものではない。**RDAP: 登録 **2006-05-09**、エンティティに **`SOCIETE DU GARAGE DUGAT`** と `REGIS DUGAT`。🏛 `recherche-entreprises` で `SOCIETE DU GARAGE DUGAT` = SIREN **`320279540`**・**63100 CLERMONT-FERRAND**・NAF **`45.11Z`（自動車販売）**。**ブルゴーニュとは無関係の自動車商である。**→ ブリーフの「それらしいドメインが実在の無関係事業を返す」の **4 例目**。
>
> ⚠️ **`gevrey-chambertin.fr` も踏んではならない。**RDAP: 登録 **2026-07-31T16:31:39Z**（9 日前）、registrant = **`Ano Nymous`**、registrar OVH。HTTP は `000`（応答なし）。**コミューンでも ODG でもない、直近の匿名登録である。**
>
> **辞退した URL（`CDX-45`）: 0 本。**取得対象となる造り手ドメインが存在しないため、`robots.txt` 判定の対象が発生しなかった。**測定コスト 0。**
>
> ---
>
> 🔴 **【手順 0-b】ドメインの真正性 —— 3 経路すべてが「対象なし」で閉じた**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 機関の外部リンク | 🏢 INAO 製品ページ `griotte-chambertin-7721` は**生産者を一切列挙しない**（AOC の規範文書のみ）。🏢 BIVB は sitemap を 2 本（`bourgogne-wines.com` 4,194 URL ／ `vins-bourgogne.fr` 5,704 URL）実測したが、**`dugat` を含む URL は両方で 0、生産者ディレクトリ自体が sitemap に存在しない。** | **リンク元なし** |
> | ② 公式フィシュ本文のメールドメイン | 🏛 Agence Bio に当該 3 SIRET の登録が無く（下記 Farming）、フィシュが存在しない。🏢 Demeter `adherents-sitemap.xml` にも無し。 | **フィシュなし** |
> | ③ RDAP 登録者 ／ 刷られた SIRET・TVA | **候補ドメイン 12 本を RDAP 照会。**`claudedugat.{com,fr}` / `domaineclaudedugat.{com,fr}` / `claude-dugat.{com,fr}` / `lagibryotte.{com,fr}` / `gibryotte.{com,fr}` は**全て 404（未登録）**。登記されている `dugat.fr` / `dugat.com` は**無関係な登録者**。 | **真正なドメインなし** |
>
> ✅ **結論: Claude Dugat は造り手署名層（自社サイト）を持たない。これは検索の失敗ではなく、証明された不在である。**
> 🔴 **したがって本書は「一次の造り手記述ゼロ」を前提に書かれた sub-bar ドシエである。パディングはしていない。**⚠️ **『Claude Dugat 公式サイト』を名乗るページに出会ったら、それは造り手のものではない**（ブリーフの「捏造 AI 公式サイトは薄い生産者ほど危険」に該当する典型例）。

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| メニュー印字 | `Claude Dugat` ／ `Griotte-Chambertin Grand Cru` ／ 2015 ／ $4,800 | 🔍 OBP |
| 造り手の自称 | ❓ **取得不能。**署名層が存在しない | ❓ |
| **醸造法人（2015 年ヴィンテージの実体）** | **`SCEV DUGAT CLAUDE`** | 🏛 |
| SIREN ／ siège SIRET | **`413375478`** ／ **`41337547800018`** | 🏛 |
| 設立 ／ 状態 | **1997-05-01** ／ **`A`（活動中）・`date_fermeture` = `null`** | 🏛 |
| NAF ／ 法形態 | **`01.21Z` Culture de la vigne** ／ **`6597`（SCEV）** | 🏛 |
| 雇用者区分 ／ 労働協約 | **`caractere_employeur: O`** ／ **IDCC `7024`（農業）** | 🏛 |
| Gérante | **`DUGAT (GILON) MARIE-THÉRÈSE ALICE MONIQUE`（生 1959-12）** | 🏛 |
| 無限責任社員 | **`DUGAT CLAUDE FERNAND ROGER`（生 1956-07）／`DUGAT BERTRAND RENÉ MAURICE`（生 1982-03）／`DUGAT LAETITIA`（生 1979-03）／`GIBASSIER (DUGAT) JEANNE MICHELLE PAULETTE`（生 1986-04）** | 🏛 |
| 住所 | **1 place de la Cure, 21220 Gevrey-Chambertin**（commune INSEE `21295`・`47.227039, 4.964127`） | 🏛 |
| 有機認証 | **無し**（Agence Bio 3 SIRET とも 0 件・陽性対照生存） | 🏛 |
| ドメイン | **無し**（12 本 RDAP 照会・全滅） | 🏛 |

### Aliases

- 🔴🔴 **`Dugat` は別名にも正規化キーにもしてはならない。**🏛 `recherche-entreprises` を commune `21295`（Gevrey-Chambertin）に facet して実測した結果、**`Dugat` を名に含む登記実体は 10 件**あり、**うち 6 系統が別々の主体**である。

| SIREN | 名称 | NAF | 住所 | 状態 | 本書との関係 |
|---|---|---|---|---|---|
| **`413375478`** | **`SCEV DUGAT CLAUDE`** | **`01.21Z`** | 1 place de la Cure | `A` | ✅ **本 OBP 行の醸造主体** |
| 🔴 `348009473` | 🔴 **`CLAUDE DUGAT`**（entrepreneur individuel） | `68.20B` | **1 place de la Cure（同一住所）** | `A` | 🔴 **同名・同住所の別実体** |
| 🔴 `449156512` | 🔴 **`LA GIBRYOTTE`** | `47.25Z` | **1 place de la Cure（同一住所）** | `A` | 🔴 **同住所・別法人**（gérante = Laetitia DUGAT） |
| `399001957` | `SAS DUGAT-PY` | `01.21Z` | `[NON-DIFFUSIBLE]` | `A` | **別生産者**（メニュー別行） |
| `451008817` | `SARL DUGAT-PY` | `47.25Z` | `[NON-DIFFUSIBLE]` | `A` | **別生産者** |
| `828709295` | `SCEV DOMAINE SEGUIN DUGAT` | `01.21Z` | 4 rue de Paris | `A` | **別家系・別住所** |
| `392992244` | `FRANCOISE DUGAT` | `01.21Z` | 4 rue des Gémeaux | `A` | **別実体** |
| `334091212` | `MAURICE DUGAT` | `01.1G` | 6 place de la Cure | **`C`（廃止）** | 前世代（未突合） |
| `332014539` | `THERESE HUMBERT (DUGAT)` | `01.1G` | rue de Plantéligone | **`C`** | 別実体 |
| `799008495` | `ANNE SEGUIN (DUGAT)` | `01.21Z` | 4 rue de Paris | **`C`** | 別実体 |

🔴 **除外した軸を明示する（NAF 単独では除外していない）。**

- `348009473`（**同名 `CLAUDE DUGAT`・同住所**）を醸造主体から外した根拠は **NAF `68.20B` 単独ではない。**① **`caractere_employeur: N`**（従業員なし）② **労働協約の登録なし**（`liste_idcc: null`。SCEV は農業協約 `7024`）③ **`est_entrepreneur_individuel: true`**（個人事業）④ **設立 1977-02-01 で SCEV（1997）より 20 年古い**。**この 4 軸が揃って初めて「Claude Dugat 個人が保有する不動産／土地の器」と読める。**⚠️ **ブリーフの訂正 ①（NAF `46.34Z` でも生産者でありうる）を踏まえ、NAF は 4 軸のうちの 1 つとしてしか使っていない。**
- `449156512`（**`LA GIBRYOTTE`・同住所**）は **NAF `47.25Z`（飲料小売）・gérante Laetitia DUGAT・2003 年設立**。🔴 **同じ屋根の下に別の商流が存在する。**⚠️ **本 OBP 行がこの法人の名で流通した商品でないことを、本書は証明していない**（→ Open Questions・Staff Notes ⑤）。
- `399001957` / `451008817`（**Dugat-Py**）は **SIREN が全く別**であり、`[NON-DIFFUSIBLE]` の住所を持つ。**別生産者のドシエ（`domaine-dugat-py.md`）が別途書かれる。本書は触れない。**
- `828709295` / `392992244`（Seguin Dugat / Françoise Dugat）は **住所が別**（4 rue de Paris ／ 4 rue des Gémeaux）。

🔴 **法人承継のハザードは本生産者では立たない。**`SCEV DUGAT CLAUDE` は **1997-05-01 設立・現在 `A`・`date_fermeture: null`。2015 年の収穫時に、この同一 SIREN が存在していた。**⚠️ ただし `nombre_etablissements` は `2`（`ouverts: 2`）と返る一方、SIRET 検索で得られる `matching_etablissements` は siège 1 件のみである。**第 2 事業所の SIRET は特定できていない**（→ Open Questions）。

---

## Overview

🏛 Gevrey-Chambertin（Côte-d'Or 21220）1 place de la Cure に本拠を置く **SCEV DUGAT CLAUDE**（SIREN `413375478`、1997 年設立、NAF `01.21Z`）が名乗る造り手である。ジェランテは Marie-Thérèse DUGAT、無限責任社員に Claude DUGAT 本人と子世代 3 名（Laetitia / Bertrand / Jeanne）が名を連ねる **家族経営の SCEV** である。

🔴 **この造り手は自らの言葉を一切公開していない。**候補ドメイン 12 本の RDAP、Internet Archive CDX（`matchType=domain`）、INAO・BIVB・Demeter・Agence Bio の各登録簿を陽性対照つきで走らせたが、**造り手が署名した記述は 1 行も回収できなかった。**したがって本書の Overview / Farming / Winemaking / Style は **法令（AOC の cahier des charges）と公的登記だけで書ける範囲**に厳しく限定されている。

🏛 OBP 行の `Griotte-Chambertin Grand Cru` は **Gevrey-Chambertin コミューン 1 村のみを地理的範囲とする単独のグラン・クリュ AOC** であり、**décret n° 2011-1443 du 3 novembre 2011（JORF n°0257 du 5 novembre 2011, p. 18673, texte n°38）** によって cahier des charges が homologué されている（BO agriculture n°46 du 17 novembre 2011）。**赤の静酒のみ**、**ラベルへの `grand cru` 表記は義務**である。

---

## History

⚠️ **造り手側の史料は存在しない。**🏛 登記から言えるのは以下だけである。

- **1977-02-01** — `CLAUDE DUGAT`（個人事業、SIREN `348009473`、1 place de la Cure）登記。
- **1997-05-01** — **`SCEV DUGAT CLAUDE`（SIREN `413375478`）設立。**現在の醸造主体。
- **2003-06-27** — 同住所に **`LA GIBRYOTTE`（SIREN `449156512`、NAF `47.25Z`）** 設立、gérante Laetitia DUGAT（生 1979）。
- **同 1 place de la Cure に隣接する 6 place de la Cure** に `MAURICE DUGAT`（SIREN `334091212`、1948-11-14 登記、現在 `C`）が存在した。⚠️ **前世代との血縁関係は登記からは読めない。本書は主張しない。**

⚠️ 🏛 INAO の cahier des charges が述べる**appellation の**歴史（造り手の歴史ではない）:「L'appellation d'origine contrôlée « Griotte-Chambertin », quant à elle, est reconnue, par décret, en 1937」（**1937 年 7 月 31 日の décret による初回承認**）。それ以前、1931 年の **jugement du tribunal de Dijon** が「Griotte-Chambertin」名での販売慣行を appellation d'origine として認め、地理的境界を定めた。**現行の parcellaire は 1984 年 5 月 17・18 日の comité national 会期で承認されたもの**である。

---

## Location

🏛 **cahier des charges IV.1° より（原文）:**
> 「La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire de la commune de Gevrey-Chambertin dans le département de la Côte-d'Or」

- **1 コミューンのみ。**Côte de Nuits、Dijon の南。
- 🏛 **parcellaire**: 「Les vins sont issus exclusivement des vignes situées dans l'aire parcellaire de production telle qu'approuvée par l'Institut national de l'origine et de la qualité lors de la séance du comité national compétent des **17 et 18 mai 1984**」
- 🏛 **地質（PNO 2026 の lien 節）**: 「un replat formé par un niveau de **calcaire dur du Bajocien (Jurassique moyen), le « calcaire à entroques »**」。基盤の上に「une couche peu épaisse (quelques décimètres à 1 mètre) d'épandages mêlant des éboulis, abondants et parfois grossiers, à des **argiles et limons rouges**」。土壌は「peu évolués, généralement carbonatés et peu épais, **bien drainants**, malgré leur forte teneur en argile」。
- 🏛 **単一の lieu-dit**: 「Les parcelles délimitées pour la récolte des raisins sont situées dans **le seul petit lieudit « En Griotte »**」
- 🏛 **気候**: 「océanique frais」、年降水量 **約 750 mm**、年平均気温 **10.5 °C**、東向き（soleil levant）。

⚠️ **上記の地質・気候・lieu-dit の記述は 2026 年 6 月 18 日付 PNO（改正案）本文にのみ在り、2015 年当時の在効テキスト（2010 年版 PNO ＝ décret 2011-1443 の原案）には存在しない。**本書は**規範**としてではなく**INAO による当該テロワールの記述**として引く。

🔍 **canonical の `subregion: "Gevrey-Chambertin"` は法令と一致する（supported）。**

---

## Farming

🔴🔴 **有機・ビオディナミとは言えない。3 系統の登録簿を陽性対照つきで実測した。**

**🏛 Agence Bio（opendata）**

| 照会 | 結果 |
|---|---|
| 陰性対照 `?siret=99999999999999` | **`nbTotal: 0`** ✅ 有効 |
| 陽性対照 `?nom=leflaive` | **`nbTotal: 4`**（`SCE DOMAINE LEFLAIVE` 77824531600014 / `datePremierEngagement` 1998-07-16 / `certificats[].etatCertification` = **`ENGAGEE`** ほか） ✅ 生存 |
| `?siret=41337547800018`（SCEV DUGAT CLAUDE） | **`nbTotal: 0`** |
| `?siret=34800947300011`（CLAUDE DUGAT 個人） | **`nbTotal: 0`** |
| `?siret=44915651200013`（LA GIBRYOTTE） | **`nbTotal: 0`** |

🔴🔴 **`?nom=dugat` は 7 件を返すが、Gevrey の 3 実体は 1 件も含まれない。**ブリーフの警告（`?nom=` は部分一致で過剰返却する・**返ってきた `siret` を比較せよ**）が最も危険な形で立った:

> `numeroBio 155480` / `raisonSociale: "DUGAT CLAUDE"` / `datePremierEngagement 1998-03-03` / `certificats[0].etatCertification: "ARRETEE"`

**名前だけ見れば完全一致である。だが `siret` は `50502509800011`。**🏛 `recherche-entreprises` で SIREN `505025098` を引くと **`CLAUDE DUGAT`・NAF `01.47Z`・`LD LA CHAUX 63330 SAINT-MAURICE-PRÈS-PIONSAT`（Puy-de-Dôme）・2008 年設立・状態 `C`（廃止）**、Agence Bio の `productions` は **`01.47.11 Poulets, vivants`** と **`01.19.10.13 Parcours herbeux`**、`annuaireActivites` は **`Elevage de volaille de chair`**。
🔴 **これはブルゴーニュから 300 km 離れた、廃業した有機鶏農家である。**`siret` を比較せずに `?nom=` の 1 件目を採れば、**「Claude Dugat は 1998 年から有機認証」という完全に虚偽の記述**が生まれる。

**🏢 Demeter**: `adherents-sitemap.xml` を実測（HTTP 200 / 130,694 B / `text/xml`）、**会員 URL 993 本**。陽性対照 5 件生存（`chapoutier` ×9・`pontet-canet` ×1・`huet` ×1・`rossignol-trapet` ×1・`pommard` ×1）、陰性対照 `/adherents/zzz-not-a-member-xyz/` → **404**。**`dugat` 0 件・`gibryotte` 0 件。**⚠️ **これは「認証されていない」ではなく「見つからない」である**（会員は登記実体スラッグで索引される）。**登記名 `SCEV DUGAT CLAUDE` とブランド名の両方で照会したうえでの 0 である。**

**⚠️ Biodyvin**: `biodyvin.com/les-vignerons/` は **HTTP 404 / 196 B**、`/vignerons/` `/nos-vignerons/` `/sitemap_index.xml` も同じ 404/196 B。**会員名簿の経路を特定できなかった。陽性対照が取れないため、Biodyvin については不在を報告しない。**

⚠️ **`recherche-entreprises` の `complements.est_bio: false` は根拠に使っていない**（ブリーフの警告どおり、有効な認証のみを追う指標であり、失効を偽陰性で潰す）。**判断は Agence Bio の 3 SIRET 直接照会 `nbTotal: 0` に置いている。**

🏛 **法令が課す栽培条件（2015 年在効。2010 年版と 2026 年案で同一）:**
- **植栽密度**: 「une densité minimale à la plantation de **9000 pieds par hectare**」、畝間 **1.25 m 以下**
- **収穫**: 「Les vins sont issus de raisins récoltés **manuellement**」（**手摘み義務**）
- **charge maximale moyenne à la parcelle**: **8000 kg/ha**

❓ **これ以外の栽培（除草剤・耕耘・被覆作物・防除）について、造り手は何も公表していない。**

---

## Winemaking

🏛 **法令が定める範囲（2015 年在効 ＝ décret n° 2011-1443 が homologué した cahier des charges）。**下表の数値は **2010 年版 PNO（décret 2011-1443 の原案、version 2.2 du 17/09/2010）と 2026 年版 PNO の双方で一致する値**のみを挙げている。

| 項目 | 値 | 出典 |
|---|---|---|
| 色・タイプ | **静酒・赤のみ**（「réservée aux vins tranquilles rouges」） | 🏛 両版一致 |
| 主要品種 | **pinot noir N** | 🏛 両版一致 |
| 補助品種 | **chardonnay B / pinot blanc B / pinot gris G**、**混植のみ**、各区画 **15% 上限** | 🏛 両版一致 |
| 収量（rendement） | **45 hl/ha** | 🏛 下記注 |
| 収量上限（butoir） | **53 hl/ha** | 🏛 両版一致 |
| 糖度下限 | **198 g/L 果汁** | 🏛 下記注 |
| 自然アルコール度下限 | **11.5 % vol** | 🏛 両版一致 |
| 植栽密度 | **9000 pieds/ha 以上** | 🏛 両版一致 |
| ラベル | **`grand cru` の表記は義務**（appellation 名の直下、文字高・幅とも appellation 名の 2/3 以下） | 🏛 2010 年版 XII.2° |

🔴🔴 **収量 45 hl/ha と糖度 198 g/L には、PNO 特有の抽出事故が絡む。**2010 年版 PNO はテキスト抽出すると **「est fixé à 37 45 hectolitres par hectare」** および **「inférieure à 189 198 grammes par litre」** と出る。**これは PNO が「削除される値を打ち消し線、新しい値を太字」で刷るためで、書式が抽出で消え、旧値と新値が空白 1 個で連結される。**素朴な正規表現は **`37` と `189`（= 改正前の旧値）** を拾う。2026 年版 PNO は改正後の値だけを **`45` / `198`** と刷る。**2011 年の homologation で 37→45、189→198 に引き上げられたと読むのが両版に整合する。**→ `CDX-329`

⚠️ **醸造の実務（除梗率・発酵温度・樽・新樽比率・熟成月数・清澄・濾過）について、造り手は何も公表していない。**🔴 **canonical の `aging: "18 months barrel (60% new oak)"` および `winemaking` の「新樽 60%・18 ヶ月」に対応する一次典拠は、本書の全走査で 1 件も見つからなかった**（→ Canonical Conflict ③）。

---

## Style

⚠️ **造り手自身のスタイル記述は存在しない。**以下は 🏛 INAO の appellation 記述であり、**この造り手のワインの描写ではない。**

🏛「Ces facteurs naturels induisent une fertilité modérée, un régime hydrique particulièrement bien équilibré」／「L'usage est d'élever les vins plusieurs mois, ce qui leur confère une grande aptitude à la conservation」／「Ce vignoble bénéficiant de la mention « grand cru », **petit par sa superficie**, est mondialement connu pour ses vins, à **l'élégance et au fruité exceptionnels**」

🔴🔴 **「グリオット（サワーチェリー）に由来する名前だから、チェリーの風味がある」と言ってはならない。**🏛 INAO の cahier des charges（2026 年版 PNO、lien 節）は語源を**明確に否定する方向で**書いている:

> 「Le toponyme dérive d'un terme bourguignon, **« cras », ou « criot »**, qui désigne habituellement **des lieux avec des sols très pierreux**, comme ce lieudit, dont la pente relativement forte s'accompagne d'une grande pierrosité.」

⚠️ **この語源記述は 2026 年版 PNO にのみ在り、2015 年在効テキストには無い**（`toponyme` / `criot` とも 2010 年版で 0 件）。**したがって「INAO は 2015 年当時そう言っていた」とは言えない。言えるのは「appellation を所管する機関自身の現行文書が、石の多い土地を指す語だとしている」までである。**

---

## Important Cuvées

### `Griotte-Chambertin Grand Cru` 2015 —— OBP 行のワイン（$4,800）

🏛 **AOC としての事実**
- **単一グラン・クリュ AOC**。Gevrey-Chambertin 1 村、**単一 lieu-dit「En Griotte」**。
- 🏛 **appellation 全体の規模**: 「Le vignoble couvre, **en 2009**, une superficie **d'un peu plus de 2,50 hectares**, pour une **production annuelle moyenne de 100 hectolitres**」
  ⚠️ **出典は 2026 年版 PNO（改正案）の lien 節。2010 年版 PNO には面積の記述が無い**（`superficie` 実測 0 件）。**したがって「2015 年時点の公式面積」としては引けない。**
  🔍 **100 hl/年 ≒ 全生産者合計で年間およそ 13,300 本である。**この 1 行は $4,800 の説明に最も効く数字だが、**造り手 1 軒の生産量ではない。**

🔴🔴 **「ジュヴレ最小のグラン・クリュ」は誤りである。**同一世代（2026-06-18 付）・同一基準年（2009）の INAO cahier des charges 9 本を実測して並べた:

| AOC | superficie（2009） | production moyenne |
|---|---|---|
| Charmes-Chambertin | 環境 29 ha | 1100 hl |
| Chambertin | > 13 ha | 450 hl |
| Mazis-Chambertin | 約 9 ha | 300 hl |
| Latricières-Chambertin | > 7 ha | 270 hl |
| Chapelle-Chambertin | > 5.50 ha | 150 hl |
| Ruchottes-Chambertin | > 3 ha | 120 hl |
| **Griotte-Chambertin** | **> 2.50 ha** | **100 hl** |
| 🔴 **Mazoyères-Chambertin** | 🔴 **約 2 ha** | 🔴 **65 hl** |
| Chambertin-Clos de Bèze | ❓ 未取得（2026 年版 PDF が 404 / 6,920 B の HTML を返す） | ❓ |

🔴 **Mazoyères-Chambertin（約 2 ha）が Griotte-Chambertin（2.50 ha 超）より小さい。**Mazoyères は独立した décret と独立した cahier des charges を持つ**別個のグラン・クリュ AOC** である（Charmes-Chambertin として申告することも認められるため統計上見えにくいが、AOC としては別）。**「Griotte はジュヴレ最小のグラン・クリュ」は、INAO 自身の数字で反証される。**

🔴🔴 **この行が 1 本のワインを指すことを、本書は証明できていない。**
- 🏛 cahier des charges **II.-Dénominations géographiques et mentions complémentaires** は、2010 年版で「**Pas de dispositions complémentaires**」、2026 年版で「Le nom de l'appellation d'origine contrôlée peut être suivi de la mention « grand cru »」。**いずれの版にも、lieu-dit・climat・キュヴェ名を appellation に付す制度上の枠は無い。**
- **したがって AOC の側から 2 本を区別する手段は無い。**⚠️ **一方、造り手が同一 AOC から複数のロットを別のファンタジー名で瓶詰めすることを法令は禁じていない。**
- **造り手が Griotte-Chambertin を何本の商品として出しているかは、署名層が存在しないため確認できなかった。**
- 🔴 **`_parts.label` は `null`、印字は裸の AOC 名である。メニューのデータだけでは、この行を「造り手の唯一の Griotte」と断定できない。**
  → **物理ラベル確認タスクを起票する。**推測でキュヴェ名を補完してはならない。

**🏛 TTB COLA は使えなかった（不在を報告しない）。**`ttbonline.gov` に `curl`（実ブラウザ UA）で照会。**陽性対照 `BOLLINGER`・`CHAMBERTIN` の双方が死亡。**4 照会すべてが HTTP 200 / **47.6–49.6 kB** / 本文に **「Please enable JavaScript」** を含み、`Total Matching Records:` 行が存在しない。⚠️ **これはブリーフが記録した「第 6 の沈黙形態」の再現である**（サイズ帯はブリーフの 44–47 kB よりやや大きく実測された）。**日付範囲は 2012-01-01〜2024-12-31（15 年未満）としており、入力拒否ではない。**🔴 **COLA からは何の不在も主張しない。**

---

## Staff Notes

**core 3 —— これだけ言えば $4,800 の説明として false は無い**

1. 🏛 **「ジュヴレ・シャンベルタンのグラン・クリュ、Griotte-Chambertin。畑は 1 村の中の 1 つの小さな lieu-dit『En Griotte』だけで、appellation 全体で 2.5 ヘクタール余り、年間の平均生産量は 100 ヘクトリットル——全生産者を合わせて年におよそ 13,000 本強しかありません。」**（INAO の cahier des charges 本文の数字。**造り手 1 軒の数字ではないと必ず添える**）
2. 🏛 **「品種はピノ・ノワール、収穫は法令で手摘みが義務、基準収量 45 hl/ha、植栽密度は 1 ヘクタールあたり 9,000 株以上。1937 年に AOC として認められ、現在の区画は 1984 年に確定したものです。」**
3. 🏛 **「造り手は Gevrey-Chambertin の place de la Cure にある家族経営の SCEV で、Claude Dugat 本人と 3 人の子世代が社員に名を連ねています。ただしこのドメーヌは自社サイトも公式資料も一切公開していないので、醸造の詳細については確かなことを申し上げられません。」**（**沈黙を弱点ではなく事実として渡す。これが improvisation の最大の予防になる**）

**⚠️ 絶対に言ってはならないこと（must-not-say）**

⚠️ ① 🔴🔴 **「ジュヴレ最小のグラン・クリュ」と言わない。**INAO 自身の cahier des charges（同一世代・同一基準年）で **Mazoyères-Chambertin が約 2 ha** と Griotte（2.50 ha 超）より小さい。**言ってよいのは「最も小さいグラン・クリュのひとつ」「2.5 ヘクタール余り」まで。**canonical の日本語・英語の両 `description` と `terroir` がこの誤りを刷っている。
⚠️ ② 🔴🔴 **「グリオット＝サワーチェリーだから、チェリーの風味」という語源話をしない。**INAO の現行 cahier des charges は語源を **ブルゴーニュ語 « cras » / « criot »＝石の多い土地** としている。**「名前の由来はチェリーです」は、appellation の所管機関の記述と正面から食い違う。**言うなら「語源には諸説あり、INAO 自身は『石の多い場所』を指す古語だとしています」。
⚠️ ③ 🔴🔴 **「オーガニック」「ビオディナミ」と絶対に言わない。**🏛 Agence Bio に **3 つの SIRET すべてで登録 0 件**（陰性対照 0・陽性対照 4 件生存）。Demeter の会員 993 件にも無し。🔴 **さらに危険なのは、Agence Bio を名前で引くと「DUGAT CLAUDE / 1998 年から有機」という完全一致のレコードが返ることである。それは Puy-de-Dôme の廃業した有機養鶏農家（SIRET `50502509800011`・NAF `01.47Z`・productions =「Poulets, vivants」）で、別人である。**
⚠️ ④ 🔴🔴 **Dugat-Py の話を混ぜない。**メニューには **`Dugat-Py`（Gevrey-Chambertin 2021・$600）** が別行で載っている。**SIREN が全く別**（`399001957` / `451008817` vs `413375478`）で、**Dugat-Py は Agence Bio に登録がある（`SAS DUGAT-PY` numeroBio 151497・`datePremierEngagement` 2012-02-22・`certificats[].etatCertification: ENGAGEE`）が、Claude Dugat には無い。**🔴 **有機の話を隣の行から持ってこない。**さらに Gevrey には `SCEV DOMAINE SEGUIN DUGAT`・`FRANCOISE DUGAT` も実在する。**「Dugat といえば」で括らない。**
⚠️ ⑤ ⚠️ **同じ住所に別法人 `LA GIBRYOTTE`（SIREN `449156512`・NAF `47.25Z`・2003 年設立）がある。**ドメーヌ元詰めと同住所の別商流を、本書は分離できていない。**「間違いなくドメーヌ元詰めです」と断定しない。**聞かれたら「ボトルを確認します」。
⚠️ ⑥ 🔴 **「新樽 60%・18 ヶ月熟成」と言わない。**canonical はそう書いているが、**本書の全走査で一次典拠が 1 件も出なかった。**造り手は醸造条件を一切公表していない。**数字を言うなら法令の数字だけにする。**
⚠️ ⑦ 🔴 **「97 点」と言わない。**canonical の `points: 97` に**評価者名も媒体名も年も無い**。誰の 97 点か言えない点数は、$4,800 の卓では出さない。
⚠️ ⑧ ⚠️ **「年産数百ケースのドメーヌ」と言わない。**canonical の `description` の表現だが典拠が無く、**appellation 全体でも年 100 hl（≒13,300 本）** である以上、数字の桁を誤らせやすい。
⚠️ ⑨ ⚠️ **「ピノ・ノワール 100%」を *AOC の規則として* 言わない。**法令は **chardonnay B / pinot blanc B / pinot gris G を混植で 15% まで**認めている。**このボトルが 100% ピノかどうかは造り手が公表しておらず、確認できない。**言うなら「法令上の主要品種はピノ・ノワールです」。
⚠️ ⑩ ⚠️ **2015 年ヴィンテージの作柄を断定しない。**canonical は「非凡な温暖・凝縮ヴィンテージ」「a masterpiece」と書くが、**本書は 2015 年ブルゴーニュについて公的一次資料を取得していない**（BIVB は年齢確認ゲートで本文に到達できず）。
⚠️ ⑪ ⚠️ **「公式サイトをご覧ください」と言わない。存在しない。**`claude-dugat.com` は 2004–2008 年に **NameBargain の駐車ページ**だった痕跡があるだけで現在は未登録、`dugat.fr` は **Clermont-Ferrand の自動車商**、`gevrey-chambertin.fr` は **9 日前の匿名登録**である。**「Claude Dugat 公式」を名乗るページが出てきたら疑う。**

---

## Akio's Insight

---

## Canonical Conflict

🔒 **本節は記録のみである。canonical も matcher も一切変更していない。**

🔍 **対象は 1 レコード: `claude-dugat-griotte-2015`（`producer: "Claude Dugat"`）。同一生産者の重複レコードは無い（実測 1 件）。**

### ① ✅ JOIN は正しい。CONTENT も骨組みではない。—— 2 軸を分けて報告する

🔴 **`exact` / `1.0` は正しさの情報を持たない、が、本行では JOIN は実際に正しかった。**

| 照合 locus | メニュー | canonical | 判定 |
|---|---|---|---|
| producer | `Claude Dugat` | `Claude Dugat` | ✅ 完全一致 |
| cuvee | `Griotte-Chambertin`（正規化後） | `name: "Griotte-Chambertin"` | ✅ 完全一致 |
| vintage | `2015` | `vintage: "2015"` | ✅ 完全一致 |
| 印字全文 | `Griotte-Chambertin Grand Cru` | `classification: "Griotte-Chambertin Grand Cru"` | ✅ **バイト同一** |

🔍 **CONTENT 軸: 骨組みではない。**当該レコードは canonical 全体に現れる 52 キーのうち **28 キーを保持**し、`description` / `description_en` / `tasting` / `terroir` / `winemaking` / `food_pairings` / `obp_note` をすべて持つ。**本バッチで報告された「JOIN は正しいが `grapes` すら無い骨組み」型ではない。**
🔴 **したがって本行の問題は欠落ではなく、内容の誤りと無典拠である。**以下 ② ③ で分けて報告する。

### ② 🔴🔴 **`description` / `description_en` / `terroir` / `terroir_en` の中核主張が INAO 一次文書に矛盾する**

| フィールド | canonical の記述 | 一次実測 | 判定 |
|---|---|---|---|
| `description` | 「グリオット・シャンベルタンは**ジュヴレ最小のグラン・クリュ（2.7ha）**」 | 🏛 CDC:「**un peu plus de 2,50 hectares**」（2009）。**Mazoyères-Chambertin は約 2 ha でより小さい** | 🔴 **contradicted（2 点とも）** |
| `description_en` | 「Griotte-Chambertin is **Gevrey's smallest grand cru (2.7ha)** — **uniquely cherry-fruited**」 | 同上。加えて 🏛 CDC は語源を « cras » / « criot »＝**石の多い土地**とする | 🔴 **contradicted** |
| `terroir` | 「最小のジュヴレ・グラン・クリュ（**2.7ha**）」 | 同上 | 🔴 **contradicted** |
| `terroir_en` | 「Gevrey's **smallest** grand cru (**2.7ha**). **Limestone soils** adjacent to Chambertin」 | 🏛 CDC:「calcaire dur du Bajocien」を基盤としつつ、表土は「**argiles et limons rouges**」「forte teneur en argile」。「Limestone soils」は基盤と表土を取り違えている | 🔴 **面積は contradicted / 土壌は partially contradicted** |

🔍 **`2.7 ha` という数値は、本書が到達したどの一次資料にも現れない。**INAO の 2026 年版 PNO が「2,50 ha 超」、2010 年版 PNO には面積の記述自体が無い。**出所不明の数値である。**

### ③ ⚠️ **無典拠フィールド（unsupported。矛盾ではない）**

| フィールド | canonical | 判定 |
|---|---|---|
| `aging: "18 months barrel (60% new oak)"` | — | 🔴 **unsupported。**造り手は醸造条件を非公表、登録簿にも無い |
| `winemaking` / `winemaking_en`（「新樽 60%」「超少量生産」「Tiny production」） | — | 🔴 **unsupported** |
| `points: 97` | — | 🔴 **unsupported かつ帰属不明。**評価者・媒体・年のいずれも無い（canonical 928 件中 262 件が `points` を持つ） |
| `description`「年産わずか数百ケース」/ `description_en`「just a few hundred cases per year」 | — | ⚠️ **unsupported。**appellation 全体で年 100 hl（≒13,300 本） |
| `description`「2015年はブルゴーニュで非凡な温暖・凝縮ヴィンテージ」 | — | ⚠️ **unsupported**（本書は 2015 年作柄の公的一次資料を取得していない） |
| `grapes: ["Pinot Noir 100%"]` | 🏛 法令は補助白 3 品種を混植 15% まで許容 | ⚠️ **AOC 規則としては誤り。**当該ボトルの実セパージュとしては **unverifiable** |
| `drinking_window: "2025–2050"` / `serving_temp` / `glassware` / `food_pairings` | — | ⚠️ **サービス提案であり事実主張ではない。**本書は判定しない |

### ④ ✅ **一次に照らして supported なフィールド**

`producer` ／ `name` ／ `vintage` ／ `country: "France"` ／ `region: "Burgundy"` ／ **`subregion: "Gevrey-Chambertin"`**（🏛 CDC IV.1° の単一コミューンと一致）／ **`color: "Rouge"`**（🏛「réservée aux vins tranquilles rouges」）／ **`classification: "Griotte-Chambertin Grand Cru"`**（🏛 `grand cru` 表記は義務）／ `type: "Wine"`。
🔍 **supported 9 / contradicted 4 / unsupported 7。**

### ⑤ 🔍 **matcher について記録のみ（実装は行わない）**

- 🔴 **`proposed_canonical_cuvee_id: "cuvee:claude-dugat-griotte-chambertin"` は dereference しない。**canonical の `id` 集合に `cuvee:claude-dugat-griotte-chambertin` も `claude-dugat-griotte-chambertin` も存在しない（実レコードは `claude-dugat-griotte-2015`）。**ブリーフの「297 行中 1 行しか解決しない」の再現。join key に使っていない。**
- 🔴 **`proposed_canonical_producer_id: "producer:claude-dugat"` も dereference しない。**
- 🔍 **`CDX-135` の観点**: 本行では `classification` がメニュー印字と**バイト同一**である。**ただし本行は `name` 側で既に exact 解決しているため、`CDX-135` の損失（`classification` を照合に使わないことによる取りこぼし）は本行では発生していない。**`CDX-135` の証拠としては中立な事例として記録する。
- 🔍 `_collision_risk: "LOW"` は妥当。⚠️ **ただし「Dugat」という文字列の衝突リスクは、canonical 内では LOW でも、実世界の登記では HIGH である**（Gevrey 1 村に 6 系統）。**`_collision_risk` は canonical 内部の指標であって、名寄せの安全性の指標ではない。**

---

## Sources

**🏛 公的登記・法令**
- `https://recherche-entreprises.api.gouv.fr/search?q=Dugat&code_commune=21295&limite=25` — Gevrey-Chambertin の Dugat 系登記 10 件（陽性対照 `Domaine Leflaive` 11 件生存／陰性対照 `code_commune=99999` → `total_results: 0`）
- 同 API・SIREN `413375478` / `348009473` / `449156512` / `505025098` の各詳細（dirigeants・siège・complements）
- `https://opendata.agencebio.org/api/gouv/operateurs/?siret=…` — 3 SIRET とも `nbTotal: 0`（陰性対照 `99999999999999` → 0／陽性対照 `?nom=leflaive` → 4）
- 同 API `?nom=dugat` → 7 件（うち `numeroBio 155480` は Puy-de-Dôme の養鶏業者。**`siret` 比較で棄却**）
- 🏛 **Décret n° 2011-1443 du 3 novembre 2011 relatif à l'AOC « Griotte-Chambertin »** — JORF n°0257 du 5 novembre 2011, p. 18673, texte n°38。cahier des charges は **BO agriculture n°46 du 17 novembre 2011** に掲載。⚠️ `legifrance.gouv.fr` は `curl` に **HTTP 403 / 5,603 B** を返す（**そこでの語句カウント 0 はブロックであって不在ではない**）
- 🏛 `https://extranet.inao.gouv.fr/fichier/pno-cdc-Griotte-Chambertin-cn260618.pdf`（**859,168 B / 15 頁 / md5 `02b2305ce1cc30bc8aaca1f0f1b81c08`**）—— ⚠️ **2026-06-18 の comité national 意見に基づく PNO（改正案）。在効テキストではない。**
- 📄 `https://web.archive.org/web/20241225035609id_/https://extranet.inao.gouv.fr/fichier/PNOCDCGriotte-Chambertin.pdf`（**399,926 B / 12 頁 / version 2.2 du 17/09/2010**）—— **décret 2011-1443 の原案。2015 年在効テキストに最も近い公開文書。**
- 🏛 兄弟 AOC の同世代 cahier des charges 8 本（Chambertin / Chapelle / Charmes / Latricières / Mazis / Mazoyères / Ruchottes ＝ 取得成功、Chambertin-Clos de Bèze ＝ 404）
- 🏛 RDAP: `rdap.nic.fr`（.fr）／`rdap.verisign.com/com/v1`（.com）—— 候補 12 ドメイン

**🏢 機関発行者**
- `https://www.inao.gouv.fr/produit/griotte-chambertin-7721`（HTTP 200 / 396,646 B）
- `https://www.demeter.fr/adherents-sitemap.xml`（200 / 130,694 B / 993 会員・陽性対照 5 件・陰性対照 404）
- `https://www.bourgogne-wines.com/sitemap.xml`（4,194 URL）／`https://www.vins-bourgogne.fr/sitemap.xml`（5,704 URL）—— **`dugat` 0 件**

**⚠️ 沈黙・到達不能**
- TTB COLA: 4 照会すべて HTTP 200 / 47.6–49.6 kB / 「Please enable JavaScript」。**陽性対照 `BOLLINGER`・`CHAMBERTIN` とも死亡** → **不在を報告しない**
- `biodyvin.com`: 会員名簿の経路を特定できず（4 URL とも 404 / 196 B）→ **不在を報告しない**
- `vins-bourgogne.fr` の Griotte-Chambertin 製品フィシュ: 年齢確認ゲートで本文に到達不能
- `data.inpi.fr`: HTTP 403
- `eur-lex` / eAmbrosia: SPA 殻（HTTP 404 で HTML 1,881 B）

**🔍 THÉSEUS 内部**
- `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）
- `migration/out/export/db_wine_canonical.json`（実測 928 要素・`producer` 異なり 383）

⚠️ **本書の計数はすべて 2026-08-09 の自前実測である。姉妹ドシエの数値は引用していない。**

---

## Confidence

| セクション | 根拠の層 | 完成度 |
|---|---|---|
| Identity | 🏛 SIRENE（法人・SIREN・SIRET・NAF・dirigeants 5 名・住所・設立日）＋ 同名 6 系統の分離を 4 軸で明示 | **95%** |
| Overview | 🏛 のみ。✅ ゼロ | **70%** |
| History | 🏛 登記の日付列 ＋ 🏛 CDC の appellation 史（1931 判決 / 1937 décret / 1984 parcellaire）。⚠️ **造り手の家族史は取得不能** | **50%** |
| Location | 🏛 CDC IV.1°・2°・lien 節（単一コミューン・単一 lieu-dit・地質・気候）が完全 | **95%** |
| Farming | 🏛 法令条件（手摘み義務・9000 pieds/ha・8000 kg/ha）＋ 有機不在を 3 登録簿・陽性対照つきで確定。⚠️ **実際の栽培は不明** | **75%** |
| Winemaking | 🏛 法令数値 8 点を 2 世代の CDC で相互確認。🔴 **造り手の実務は完全に不明** | **60%** |
| Style | 🏛 appellation 記述のみ。🔴 **造り手固有のスタイル記述ゼロ** | **40%** |
| Important Cuvées | 🏛 AOC 事実 ＋ 兄弟 8 AOC との面積比較で canonical の中核主張を反証。⚠️ **単一キュヴェかどうか未確定 → 物理ラベル課題** | **75%** |
| Staff Notes | core 3 ＋ must-not-say 11 項。**全項が自前実測に紐づく** | **95%** |
| Canonical Conflict | 🔍 全 28 保持キーを supported / unsupported / contradicted に分解（9 / 7 / 4） | **100%** |
| **総合** | | **🔴 76%** |

reached_70: YES

**帯**: **Medium**。🔴 **`✅` 層がゼロであることを証明したうえでの 76% である。**🏛 は独立に 5 系統（SIRENE / Légifrance-JORF / INAO CDC ×10 本 / Agence Bio / RDAP）、🏢 が 3 系統、📄 が 1 本（2010 年版 CDC の Archive 復元）。
**天井の理由**: **造り手が一次記述を一切公開していないため、`History` / `Winemaking` / `Style` は構造的に上限に当たる。**これは調査の不足ではなく、証明された不在である。
**bar を超えられた理由**: **$4,800 の卓で必要なのは「言えること」より「言ってはならないこと」であり、must-not-say 11 項のうち 4 項（最小グラン・クリュ／語源／有機／Dugat-Py 混同）が canonical の現在の記述を直接止める。**

---

## Open Questions

1. ❓🔴 **Claude Dugat は Griotte-Chambertin を 1 本だけ瓶詰めしているか。**🏛 cahier des charges は lieu-dit・キュヴェ名の付記を制度として持たないため、**AOC の側からは 2 本を区別できない。**造り手の署名層が無く確認できなかった。**→ 物理ラベル確認タスクを起票（推測でキュヴェ名を補完しない）。**
2. ❓🔴 **`aging: "18 months barrel (60% new oak)"` と `points: 97` の出所。**本書の全走査で 0 件。**誰が言った 60% / 97 点か。**
3. ❓🔴 **`2.7 ha` の出所。**INAO の 2 世代の CDC はいずれも 2.7 を刷らない（2026 年版は「2,50 ha 超」、2010 年版は面積の記述なし）。
4. ❓ **本 OBP 行のボトルは `SCEV DUGAT CLAUDE` の元詰めか、同住所の `LA GIBRYOTTE`（SIREN `449156512`・NAF `47.25Z`）経由か。**登記だけでは分離できない。**ラベルの mis en bouteille 表記で決まる。**
5. ❓ **`SCEV DUGAT CLAUDE` の第 2 事業所の SIRET。**`nombre_etablissements_ouverts: 2` だが `matching_etablissements` は siège 1 件しか返さない。⚠️ **siège drift による Agence Bio の偽陰性リスクが完全には潰せていない**（siège SIRET と個人 EI・GIBRYOTTE の計 3 本では 0 を確認済）。
6. ❓ **`MAURICE DUGAT`（SIREN `334091212`・6 place de la Cure・1948 年登記・現在 `C`）と Claude Dugat の関係。**登記からは血縁が読めない。
7. ❓ **Chambertin-Clos de Bèze の 2026 年版 cahier des charges。**`pno-cdc-Chambertin-Clos-de-Beze-cn260618.pdf` は HTTP 200 で **6,920 B の HTML**（PDF ではない）を返す。**面積比較表の 1 行が欠けている。**⚠️ **ただし Griotte 最小説の反証は Mazoyères（約 2 ha）で既に成立している。**
8. ❓ **2015 年のブルゴーニュ作柄について、公的一次資料（BIVB / INAO / FranceAgriMer）で確認できる記述。**BIVB は年齢確認ゲートで本文に到達できなかった。
9. ❓ **Biodyvin 会員名簿の正しい経路。**4 URL とも 404 / 196 B で陽性対照が立たない。
10. ❓ **カタカナ表記。**canonical は「クロード・デュガ」。**一次音源は未取得。**
