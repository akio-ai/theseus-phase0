# Bernard Moreau et Fils

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
>
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）の自前カウント**
> - **`producer` 完全一致 `"Bernard Moreau et Fils"` → 実測 1 件**（`moreau-bourgogne-blanc-2020`）
> - **全文字列走査 `bernard moreau` → 実測 1 件**（同上）／**`moreau` → 実測 2 件**（同上 ＋ `marie-courtin-resonance-2015`。後者は `description_en` に Champagne / Polisot の `Dominique Moreau-Courtin` が出るだけで**無関係**）
> - **生産者が隠れていた第 3・第 4 locus の個別走査**: `classification`（フィールド実在 856/928）→ **0 件**／`subregion`（928/928）→ **0 件**／`name`（928/928）→ **0 件**／`id`（928/928）→ **1 件**／`description`（854/928）→ **0 件**／`description_en`（854/928）→ **2 件**／`terroir`（345/928）→ **0**／`obp_note`（854/928）→ **0**／`winemaking`（344/928）→ **0**
> - 🔍 **`source_section` は canonical に 1 レコードも存在しない（実測 0/928）**。`CDX-135` の「キュヴェ名が節に繰り上がる」機構は本件に適用されない。
> - ✅ **GAP は無い。この生産者の canonical レコードは 1 件で全部である。**⚠️ **intake `evidence` の「canonical キュヴェ 1 件」は本件では正しい。**🔴 **ただし同じ `evidence` が刷る「canonical 384 生産者」は誤り —— `producer` 異なり数は実測 383（`CDX-69`）。本書は 384 を引用しない。**
>
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手の署名層** ／ `📄` **Internet Archive から復元した同一ドメインの旧版** ／ `🏛` **公的登記・法令**（INSEE-RNE・`recherche-entreprises`・INSEE avis de situation・INAO・Agence Bio opendata・HVE annuaire (data.gouv)・AFNIC RDAP・TTB COLA） ／ `🏢` **機関発行者**（BIVB / Vins de Bourgogne） ／ `⚠️` 出典が割れる／沈黙 ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-09 ／ 担当 OBP 行: **1 行**
>
> | source_row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:317e09878b` | `FRANCE \| WHITE > BURGUNDY` | `Bourgogne` | 2020 | $200 | `unresolved` / 0.0（`producer_state: exact` ／ `cuvee_state: unresolved` ／ `vintage_state: unresolved`） |
>
> 🔍 **メニュー原文（`research/out/t-01/inventory.json`、`beverage_menu_bottles.doc` p.12、read-only）**
> `source_line_no 490`: `producer_heading` = `Bernard Moreau & Fils` ／ **`product_name` = `""`（空）** ／ `classification_text` = `Bourgogne` ／ `original_raw_line` = `2020\t\tBourgogne\t\t\t\t\t\t\t\t200`
> ✅ **`_parts.label: null` はパーサの誤りではない。メニューに `product_name` が刷られていないことの忠実な写像である。**（本行は「キュヴェ名を提案しなかった 292 行」の側であり、`cuvee_state: unresolved` は**この一点については正しい振る舞い**である。）
>
> 🔴 **`&` と `et` の差は matcher 挙動を一切説明しない。**intake `evidence` 第 1 行が **`正規化トークン集合一致: 'Bernard Moreau & Fils' ≡ 'Bernard Moreau et Fils'`** と明記しており、`producer_state` は `exact` で通っている。**未解決なのはキュヴェだけである。**（`&`/`et` は本行では無害。以降 追わない。）
>
> ---
>
> 🔴🔴 **【本ドシエの中心 ①】キュヴェが未解決なのは、canonical にレコードが無いからではない。ある。**
> 🔍 **canonical `moreau-bourgogne-blanc-2020` は、`producer` = `Bernard Moreau et Fils`（完全一致）／`vintage` = `2020`（完全一致）／`color` = `Blanc`（OBP 節 `WHITE` と一致）／`classification` = `Bourgogne Blanc`（印字 `Bourgogne` ＋ 節の色）である。**
> 🔴 **すなわち 4 軸すべてが揃っているのに `cuvee_state: unresolved` になっている。**→ `CDX-257`
>
> 🔍 **系統的であることを実測した（intake 704 行）。`source_wine_raw` が厳密に `Bourgogne` の行は 4 本、そのすべてが `cuvee_state: unresolved` である（0/4）。**
>
> | row_id | 生産者印字 | VT | producer_state | canonical に対応レコードが在るか |
> |---|---|---|---|---|
> | `c981cc1780` | Alex Moreau | 2023 | `unresolved` | 🔴 **無い**（正当な unresolved） |
> | **`317e09878b`** | **Bernard Moreau & Fils** | **2020** | **`exact`** | 🔴🔴 **在る（`moreau-bourgogne-blanc-2020`・生産者/年/色 一致）** |
> | `d0b3d88650` | Paul Pillot | 2023 | `unresolved` | 🔴 **無い** |
> | `764ae9ddd4` | Pierre-Yves Colin-Morey | 2020 | `exact` | 🔴🔴 **在る（`pycm-bourgogne-blanc-2020`・生産者/年/色 一致）** |
>
> 🔍 **対照（同じ matcher が解いた例）**: `Simon Bize & Fils` の `'Les Champlains,' Bourgogne` 2022 は `cuvee_state: exact` で解けている。**差は「`_parts.label` が在るか」だけ**であり、**label が null のとき matcher はアペラシオンをキュヴェ名の候補に降ろさない。**
> 🔴 **したがって取りこぼしは「アペラシオンだけが刷られ、canonical のキュヴェ名が `<アペラシオン> Blanc` である」型に限局している。実測 2 件が該当。**
> 🔒 **`D-2026-08-09-03` に従い、本書は matcher コードを一切読んでいない。実装は提案しない。記録して先へ進む。**
>
> ---
>
> 🔴🔴 **【本ドシエの中心 ②】「造り手」を名乗る法人は、ブドウ栽培法人ではない。**
> 🏛 **メニューが刷る `Bernard Moreau & Fils` に対応する公的登記上の実体は、SIREN `443328042`『BERNARD MOREAU ET SES FILS』の enseigne『BERNARD MOREAU ET FILS』であり、その NAF は `46.34Z` 飲料卸である。同法人は 2023-05-02 に消滅している。**
> 🔴 **CP 21190 に `Bernard Moreau` を名乗るブドウ栽培法人（`01.21Z`）は存在しない。**→ §Identity / §History
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ（`matchType=domain`。`prefix` ＋ `/*` は使っていない）**
>
> | ドメイン | CDX ユニーク URL | 日付幅 | status 内訳 | 判定 |
> |---|---|---|---|---|
> | **`bernardmoreau.fr`** | **50** | **2004-09-11 → 2017-10-06** | 200:43 / 404:7 | 🔴🔴 **造り手ではない（下記）** |
> | `domaine-bernard-moreau.fr` | **0** | — | — | 🔴 CDX 応答本体 3 バイト（空配列）。**存在しない** |
> | `domainebernardmoreau.com` | **0** | — | — | 🔴 同上 |
> | `bernard-moreau.fr` | **0** | — | — | 🔴 同上 |
> | 🔴 **造り手の声が回収可能な URL 数** | 🔴 **0** | | | |
> | 📄 造り手 PDF 数 | **0** | | | |
> | 🔴 OBP のヴィンテージ（2020）を挟む造り手の捕捉 | 🔴 **無し** | | | |
> | 辞退した URL（`CDX-45`） | 🔴 **0 本。**`vins-bourgogne.fr/robots.txt` は本文に `User-agent:` を実見（SPA 殻ではない）。`Disallow` 群は `/gallery_files/…` `/accueil/actualites/` `/espace-prive/` 等で、**本書が使ったディレクトリ経路（`/vignerons-savoir-faire/…`）を一切含まない。**`inao.gouv.fr/robots.txt` も同様に本文実見・該当なし。**したがって measured cost = $0（辞退が発生していない）。** | | | |
>
> 🔴🔴 **`bernardmoreau.fr` は「機関の外部リンクだけでは足りない」ことの実測例である（本ブリーフの校正注どおり）。**
> | 実測 | 値 |
> |---|---|
> | 🏛 **AFNIC RDAP `rdap.nic.fr/domain/bernardmoreau.fr`** | 🔴🔴 **`registration` = `2025-10-27T02:57:36Z`**／`expiration` `2026-10-27`／`status` `client transfer prohibited`／registrant `ANO00-FRNIC`（匿名） |
> | 📄 **Archive の最終捕捉** | **2017-10-06** |
> | 📄 **2004-09-11 捕捉（11,837 B）の `<title>`** | **`Entreprise générale du batiment, maison et rénovation en poitou charente : Bernard Moreau`** —— **ポワトゥ＝シャラントの建築・改修業者。ワインとは無関係。** |
> | **ライブ（2026-08-09）** | 🔴 **HTTP 301 / 本文 0 バイト**（md5 `d41d8cd98f00b204e9800998ecf8427e` ＝ 空ファイル） |
>
> 🔴🔴 **現在の登録（2025-10-27）は、アーカイブに残る全資料（2004–2017）より 8 年後である。CDX の 50 URL は現在の登録者の資料ではないし、そもそも造り手の資料でもない。**
> 🔴 **`CDX-258`: CDX の年幅だけでは「そのドメインの声」を主張できない。RDAP の `registration` を必ず conjoin し、依拠する資料より前であることを確認せよ。**
> ⚠️ **姉妹ドシエ `alex-moreau.md`（同 2026-08-09）は同ドメインを「HTTP 200 / 11,179 B / `<title>` = `Les Oiseaux Jardiniers`」と記録している。本 run の実測は 301 / 0 B である。**🔴 **どちらも誤りではありえる状態で、これは 2025-10 に再登録された直後のドメインが churn していることと整合する。いずれにせよ「造り手ではない」という結論は両実測で一致する。**
>
> ---
>
> 🔴 **【手順 0-b】ドメイン真正性 —— 許された 3 経路のどれが閉じたか**
>
> | 経路 | 実測 | 判定 |
> |---|---|---|
> | ① 🏢 **機関ディレクトリの外部リンク**（BIVB / Vins de Bourgogne） | 🔴 **`Bernard Moreau` のフィシュは存在しない。**（下記の陽性対照・facet 証明つき） | 🔴 **閉** |
> | ② 🏢 **フィシュ本文のメールドメイン** | 🔴 **フィシュが無いため本文が無い** | 🔴 **閉** |
> | ③ 🏛 **RDAP registrant ↔ INSEE siège 住所の一致** | 🔴 **候補ドメインが 1 本も得られないため起動不能。**（唯一 CDX が在った `bernardmoreau.fr` は RDAP registrant が匿名 `ANO00-FRNIC` かつ registration 2025-10-27 で、siège とも 2020 年産とも接続しない） | 🔴 **閉** |
> | ⚠️ 補助 | 🏛 **HVE annuaire には `Site internet` 列が実在する**（本 run で列名を実見）。**当該生産者は HVE に無いため使えなかった**が、他生産者では経路になりうる | — |
>
> 🔴🔴 **したがって本書に `✅`（造り手の署名層）は一行も無い。ドメイン推測は行っていない。**
>
> 🏢 **BIVB ディレクトリ実測（`vins-bourgogne.fr` `/vignerons-savoir-faire/…/vignerons-et-maisons-de-bourgogne,2398,9212.html`、`args` = base64(`comp_id=1407&action=viewResultats&id=&|`) に POST）**
>
> | 照会 | 実測 |
> |---|---|
> | `nom=BERNARD MOREAU` | 🔴 **AUCUN（0 フィシュ）** |
> | `nom=MOREAU` | **7 フィシュ** —— Domaine du Clos Moreau (71640 St-Martin-sous-Montaigu) / Domaine Moreau Christian Père et Fils (89800 Chablis) / Domaine Moreau David (21590 Santenay) / **Maison Moreau J. et Fils (89800 Chablis)** / Domaine Moreau Louis (89800 Beine) / Domaine Moreau Michel (71640 Givry) / Domaine Moreau-Naudet (89800 Chablis)。🔴 **Chassagne-Montrachet の Moreau は 0。** |
> | 🔴 **`ville=CHASSAGNE-MONTRACHET`（決定的）** | **15 フィシュ** —— Amiot Guy et Fils / Bachelet Vincent / Bachelet-Ramonet Père et Fils / Bader-Mimeur / Bouard-Bonnefoy / Château de la Maltroye / LACROIX Patrick Et Fille / **Vincent et Sophie MOREY** / Famille Picard / Gagnard Jean-Noël / Jouard Vincent et François / Lamy-Pillot / Les Héritiers Saint-Genys / Pillot Fernand & Laurent / Pillot Jean et Fils。🔴 **`Moreau` は 1 軒も無い（`MOREY` は在る）。** |
> | ✅ **陽性対照 A（同一エンドポイント・同一パラメータ `nom=`）** | `nom=RAMONET` → **1 フィシュ**（Domaine Bachelet-Ramonet Père et Fils / 21190）。**生存。** |
> | ✅ **facet 証明（`ville=`）** | 既知陽性 `ville=CHABLIS` → **61 フィシュ**／無効値 `ville=ZZZZZZ` → **AUCUN**。🔴 **`ville` facet は実在し、0 を返しうることを証明した。**（`CDX-149` 型の「未知 facet で全件」ではない） |
>
> 🔴 **`CDX-259`: 姉妹ドシエが記録した `comp_id=1406&action=viewResultats` エンドポイントは、本 run では自らの陽性対照を含む全照会に HTTP 404（1,894 B）を返した。**生きているのは `comp_id=**1407**` である。**かつ `nom=MOREAU` の件数も 6 ではなく 7（`Maison Moreau J. et Fils` が増える）。**「過去ドシエの動いた URL は永続経路ではない」がまた成立した。
>
> ---
>
> 🔴 **使えなかった層 —— 🏛 TTB COLA はブロックされた。不在を報告してはならない。**
> **`ttbonline.gov/colasonline/publicSearchColasBasicProcess.do?action=search&…&searchCriteria.productNameSearchType=B&searchCriteria.productOrFancifulName=…`（日付幅 2011-01-01 → 2026-08-09、記憶が記録する成功時パラメータ）**
> | 照会 | HTTP | bytes | `Your support ID is` | `Total Matching Records:` |
> |---|---|---|---|---|
> | ✅ **陽性対照 `BOLLINGER`** | 200 | **49,902** | 🔴 **2 回** | 🔴 **無し** |
> | 陰性対照 `ZZQXQZ` | 200 | 49,050 | 🔴 2 回 | 無し |
> | `MOREAU` | 200 | 46,650 | 🔴 2 回 | 無し |
> 🔴🔴 **陽性対照が死んでいる。COLA 照会は本 run で一度も成立していない。したがって本書は「COLA に登録が無い」と書かない**（`CDX-111`）。
> 🔴 **COLA が使えていれば本ドシエ最大の `❓`（2020 年ボトルのラベル名義とキュヴェ表記）は一度に解けた可能性が高い。これが本 run で失われた最大の情報である。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | **`Bernard Moreau & Fils`**（🔍 `producer_heading` / `producer_or_brand` とも同一） |
| **Canonical Name（現行）** | **`Bernard Moreau et Fils`** ⚠️ **§Canonical Conflict `C-1`〜`C-3` を読むまで alias を追加してはならない** |
| 🏛 **公的登記で唯一これに対応する実体** | **enseigne `BERNARD MOREAU ET FILS`**（SIRET `44332804200025` に付与） |
| 🏛 **法人名（Dénomination・INSEE avis 本文）** | **`BERNARD MOREAU ET SES FILS`**（🔴 **`SES` が入る。メニュー・canonical の表記とは異なる**） |
| 🏛 **SIREN** | **`443328042`** |
| 🏛 **法形態 / NAF** | **SARL `5499`（sans autre indication）／ `46.34Z` Commerce de gros (commerce interentreprises) de boissons** 🔴 **＝ 飲料卸。`01.21Z` Culture de la vigne ではない。** |
| 🏛 **設立 / 状態** | **2002-09-01 ／ `C`（cessée）・`date_fermeture` `2023-05-02`**（`CDX-141` に従い一件レコードから読んだ） |
| 🏛 **Gérant（登記記載）** | **`MOREAU ALEXANDRE PIERRE`（生 1975-09）** 🔴 **`Bernard` ではない** |
| 🏛 **établissement（実測 2 件・全件引いた）** | **`44332804200017`／`3 RTE DE CHAGNY 21190 CHASSAGNE-MONTRACHET`／2002-09-01 開設 → 2021-09-16 閉鎖／🔴 enseigne 欄 なし**<br>**`44332804200025`（siège）／`21 RTE DE SANTENAY 21190 CHASSAGNE-MONTRACHET`／2021-09-16 開設 → 2023-05-02 閉鎖／🔴 `Enseigne: BERNARD MOREAU ET FILS`** |
| 🏛 **座標（INSEE・siège）** | `46.93633908, 4.7324755978`／commune code `21150` |
| ✅ **公式サイト** | 🔴 **無し（3 経路すべて閉。§手順 0-b）** |
| 🏛 **有機事業者登録** | 🔴 **無し**（Agence Bio・2 SIRET とも `nbTotal: 0`。陽性対照生存。§Farming） |
| 🔍 **canonical id** | **`moreau-bourgogne-blanc-2020`（1 件のみ）** |

🔴🔴 **【この行を他の Moreau から切り離した根拠 —— 登記実体 ＋ コミューンで縛った】**
🏛 **`recherche-entreprises` `q=moreau&code_postal=21190` → `total_results` 実測 26。うち denomination に `MOREAU` を含むのは 16 社。**
🔴 **CP `21190` は 1 つの村ではない。**実測で Chassagne-Montrachet・Puligny-Montrachet・Meursault・Corpeau・Ebaty・Merceuil・Mavilly-Mandelot・Corcelles-les-Arts を含む。**郵便番号だけでは村を縛れない。**

**🔴 除外したもの（すべて `Moreau` を名乗るが、本行の造り手ではない）**

| SIREN | 名称 | NAF | 所在 | 除外理由 |
|---|---|---|---|---|
| `420075160` | **ALEX MOREAU** | **`01.21Z` 栽培** | 21 rte de Santenay, **Chassagne-Montrachet** | 🔴 **別 SIREN・活動中・別ドシエ（`alex-moreau.md`）。同じ gérant を共有するが法人は別。** |
| `883235822` | **BENOIT MOREAU** | `01.21Z` 栽培 | **ZAC du Pré Fleury, 5 rue Aligoté**, Chassagne-Montrachet | 🔴 **別住所・別 SIREN・`est_bio: true`。**「シャサーニュの Moreau ＝ ビオ」は**この人**の話。 |
| `307888123` | BERNARD MOREAU | 🔴 `68.20B` **不動産賃貸** | rte de Chagny, Chassagne-Montrachet | 🔴 **名前は最も近いが、ワインではなく不動産。1999-12-10 設立・2019-06-30 閉鎖。** |
| `307679845` | MARCEL MOREAU | `01.1G` | rte de Santenay, Chassagne-Montrachet | ⚠️ 設立 `1900-01-01` は INSEE の既定値。唯一の établissement は 1994-06-08 閉鎖。 |
| `428693485` | MARIE-LOUISE MOREAU (MAGNIN) | `70.2B` | Place de l'Europe, Chassagne-Montrachet | 別業種・2006 閉鎖 |
| `450937099` / `524821113` | MOREAU OENOLOGIE / — CONSEILS | `71.20B` 試験分析 | **71150 Chassey-le-Camp** | 🔴 **醸造コンサル。村も県も違う。** |
| `493132658` | BERANGERE MOREAU | `70.21Z` | 21190 **Puligny-Montrachet** | 別業種・別村 |
| `433012317` | HELENE MOREAU (BERTRAND) | `86.21Z` 医業 | 21190 **Meursault** | 別業種 |
| `429082191` | DANIEL MOREAU | `68.20B` | **84800 L'Isle-sur-la-Sorgue** | 県が違う |
| 他 | MICHEL / CATHERINE / HERVE / SEVERINE / EMILIE 各 MOREAU | 45.4J・70.3A・47.61Z 等 | 21190 各村 | 全て別業種 |

🏢 **BIVB 側で除外したもの**: Clos Moreau（71640）／Moreau Christian Père et Fils（89800 Chablis）／Moreau David（21590 Santenay）／**Maison Moreau J. et Fils（89800 Chablis）**／Moreau Louis（89800 Beine）／Moreau Michel（71640 Givry）／Moreau-Naudet（89800 Chablis）。**7 軒すべて Chassagne-Montrachet ではない。**
🔍 **canonical 側で除外したもの**: `marie-courtin-resonance-2015`（`description_en` の `Dominique Moreau-Courtin`・Champagne / Polisot）。
🔍 **本 repo の既存ドシエで隣接するもの**: `alex-moreau.md`・`caroline-morey.md`・`pierre-yves-colin-morey.md`・`jean-claude-ramonet.md`・`paul-pillot.md`。**いずれも別生産者。`Moreau` の部分一致で結合してはならない**（§Canonical Conflict `C-3`）。

---

## Overview

🔴 **本ドシエが一次資料で確定できたのは、次の 4 系統だけである。**

**①** 🏛 **メニューが刷る `Bernard Moreau & Fils` に対応する公的登記上の実体は 1 つだけ存在する ——** SIREN `443328042`『BERNARD MOREAU ET SES FILS』（Chassagne-Montrachet 21190）で、**enseigne が `BERNARD MOREAU ET FILS`**、**NAF は `46.34Z` 飲料卸**、**2023-05-02 に消滅**している。→ §Identity / §History
**②** 🏛 **CP 21190 に `Bernard Moreau` を名乗るブドウ栽培法人（`01.21Z`）は 1 社も存在しない。**同名で最も近い `BERNARD MOREAU`（SIREN `307888123`）は不動産賃貸業である。→ §Identity
**③** 🔍 **OBP 行は canonical `moreau-bourgogne-blanc-2020` と生産者・ヴィンテージ・色・アペラシオンの 4 軸で一致しているのに `cuvee_state: unresolved` になっている。**取りこぼしは「アペラシオンだけが刷られた行」に限局し、intake 全体で 0/4 が解けていない。→ 冒頭 ／ `CDX-257`
**④** 🏛 **3 つの公的登録簿（Agence Bio・`recherche-entreprises` の `est_bio`・HVE annuaire）が一致して、この法人に有機・HVE の認証を記録していない。陽性対照は 3 経路とも生存。**→ §Farming

🔴🔴 **`✅`（造り手自身の言葉）は本書に一行も無い。**
⚠️ **したがって、栽培の実践・醸造・区画・面積・樹齢・スタイルについて、本書は何も主張しない。**
🔴 **canonical レコードが持つ prose（家族経営ドメーヌ／古樽 10 ヶ月／89 点／テイスティングノート）には、本調査で見つかった一次資料が 1 つも無い。**→ §Canonical Conflict `C-1`

---

## History

🔴 **本書の「歴史」は、すべて 🏛 登記の日付である。造り手が語った沿革は一行も取得していない。**

| 🏛 日付 | 出来事（**登記が述べたことのみ**） |
|---|---|
| **1900-01-01** | `MARCEL MOREAU`（SIREN `307679845`・`01.1G`・rte de Santenay, Chassagne-Montrachet）の登記上の création 日付。⚠️ **INSEE の既定値であり創業年ではない。**唯一の établissement は **1994-06-08 閉鎖**。 |
| **1998-09-01** | `ALEX MOREAU`（SIREN `420075160`・`01.21Z` 栽培）設立。最初の établissement は **3 route de Chagny**。 |
| **1999-12-10** | `BERNARD MOREAU`（SIREN `307888123`・🔴 `68.20B` **不動産賃貸**・route de Chagny）登記。 |
| **2002-09-01** | 🔴 **`BERNARD MOREAU ET SES FILS`（SIREN `443328042`・`46.34Z` 飲料卸）設立。**établissement `44332804200017` は **3 RTE DE CHAGNY** ——『ALEX MOREAU』と同じ通り。🔴 **この établissement に enseigne 欄は無い。** |
| **2019-06-30** | `BERNARD MOREAU`（`307888123`）閉鎖。 |
| **2019-07-31** | `ALEX MOREAU` が 3 route de Chagny を閉じ、**21 route de Santenay** へ siège 移転。 |
| 🔴🔴 **2020（本行のヴィンテージ）** | 🏛 **`BERNARD MOREAU ET SES FILS` は活動中。**当時の唯一の稼働 établissement は **`44332804200017`／3 RTE DE CHAGNY** であり、🔴 **この時点で登記上 enseigne は付与されていない。** |
| **2020-04-30** | `BENOIT MOREAU`（SIREN `883235822`・SAS・`01.21Z`）設立。**ZAC du Pré Fleury, 5 rue Aligoté** —— 別の場所。 |
| **2021-02-12** | `L'ARLESIENNE`（SIREN `894093798`・`01.21Z`）設立。`BENOIT MOREAU` と同住所。 |
| 🔴 **2021-09-16** | **`BERNARD MOREAU ET SES FILS` が 3 rte de Chagny を閉じ、`21 RTE DE SANTENAY` に siège（`44332804200025`）を開く。🔴 enseigne `BERNARD MOREAU ET FILS` が登記に現れるのは、この日以降である。** |
| 🔴🔴 **2023-05-02** | **`BERNARD MOREAU ET SES FILS` 消滅**（entreprise cessée／établissement fermé、INSEE avis 本文で実見）。 |
| **2026-08-09 現在** | 🔴 **同 SIREN は `C`。**`ALEX MOREAU` と `BENOIT MOREAU` は `A`。 |

🔴 **`CDX-263`: `liste_enseignes` は établissement 単位の属性であり、それ自身の開閉日を持つ。**
🔴🔴 **本行のヴィンテージ 2020 の時点で稼働していた établissement（`…00017`）には enseigne が無く、メニュー文字列と一致する `BERNARD MOREAU ET FILS` は 2021-09-16 開設の別 établissement にしか付いていない。**
⚠️ **これは「2020 年にその商号が使われていなかった」ことの証明ではない。**enseigne は SIRENE の記録項目であって、商標でも表示義務でもない。**登記が言えるのは「2020 年時点の登記には無い」ことだけである。**→ `❓` Open Questions 2

⚠️🔴 **登記が述べて「いない」こと（本書は主張しない）**
- **`Bernard Moreau` という人物が実在したか、`Alexandre Pierre Moreau` の父か。**登記に親子関係の記載は無い。
- **どの法人が 2020 年産を栽培・醸造・瓶詰めしたか。**⚠️ 🏛 **INSEE avis 本文の明示的警告**: `« A l'exception des informations relatives à l'identification de l'entreprise, les renseignements figurant dans ce document, en particulier le code APE, n'ont de valeur que pour les applications statistiques »`。**NAF `46.34Z` は「この法人が栽培していない」ことを意味しない。**→ `❓` Open Questions 3
- **`Benoît Moreau` が `Alexandre` の兄弟か。**

---

## Location

| | |
|---|---|
| **Country** | France 🏛 |
| **Region** | Bourgogne — Côte de Beaune 🏛 |
| 🏛 **Commune（登記 siège）** | **Chassagne-Montrachet（CP 21190・INSEE commune code `21150`）** |
| 🏛 **住所（siège・2021-09-16 → 2023-05-02）** | **21 RTE DE SANTENAY, 21190 CHASSAGNE-MONTRACHET** |
| 🏛 **住所（2002-09-01 → 2021-09-16。🔴 2020 年産の時点）** | **3 RTE DE CHAGNY, 21190 CHASSAGNE-MONTRACHET** |
| 🏛 **座標（INSEE）** | `46.93633908, 4.7324755978` |
| ⚠️ **本行のワインの原産地** | 🔴 **AOC `Bourgogne` は Chassagne-Montrachet より遙かに広い広域アペラシオンである。**「造り手の住所が Chassagne」と「ワインが Chassagne 産」は別のことである。**本調査は区画を 1 つも確定していない。** |

⚠️🔴 **本 run では AOC `Bourgogne` の cahier des charges 本文を取得できていない（後述の罠）。したがって本書は AOC Bourgogne の法的定義（範囲・cépage・収量・熟成／販売開始日）を一切引用しない。**
🔒 **記憶から書けば捏造になる。書かない。**→ `❓` Open Questions 4

🔴 **`CDX-262`（AOC Bourgogne CDC が取れなかった理由 —— 2 段の罠）**
- 🏛 **`extranet.inao.gouv.fr/fichier/PNOCDC-Bourgogne.pdf` は HTTP 200 / `application/pdf` / **241,758 B** / md5 `fc3e8dfaa6e8c8af39dad619bf56a117` を返す。`pdfinfo` は `Title: Version 2 / Author: INAO / CreationDate: 2012-02-21`。**
  🔴 **しかし `pdftotext -layout` の抽出は 2 ページ・**2,275 字**の `EXTRAIT DU CAHIER DES CHARGES … « BOURGOGNE »` で、中身は `IV.-3° Aire de proximité immédiate` の Rhône 県コミューン一覧だけである。**
  ✅ **抽出生存の対照**（`CDX-132` 対策）: `BOURGOGNE` **2 件**・`proximité immédiate` **1 件**・`Rhône` **1 件** はヒットし、`Encépagement` / `mise en marché` / `élevage` / `Rendement` / `Chardonnay` はすべて **0**。🔴 **「抽出が死んでいる」のではなく「その条項が文書に無い」を分離できた。**
- 🔴🔴 **`extranet.inao.gouv.fr/fichier/<存在しない名>.pdf` は HTTP 404 を返さない。実測 7 本（`CDCBourgogne` `CDC-Bourgogne` `CDC-Bourgogne-consolide` `CDCAOCBourgogne` `CDC_Bourgogne` `cdc-bourgogne` `CDCBourgogne_2011` `AOCBourgogne`）がすべて **HTTP 200 ／ `text/html;charset=UTF-8` ／ 6,892〜6,903 B** を返した。**
  🔴 **しかもバイト数が要求ファイル名によって微妙に変わる（本文にファイル名がエコーされる）ため、「サイズが一定なら 404」という判別子も効かない。**MIME 型（`application/pdf` か否か）だけが有効な判別子である。
- 🔴 **`ec.europa.eu/agriculture/eambrosia/…/api/…` は HTTP 404 を Angular SPA の `index.html`（1,881 B）として返す。**API 経路も閉じた。
- 🔴 **`inao.gouv.fr/produit/6087` は HTTP 404 を **49,793 B** の HTML で返す**（`CDX-145` の再現）。

---

## Farming

🔴 **この節は 3 つの公的登録簿だけで構成されている。造り手の実践については何も主張しない。**
🔴 **認証を「生産者レベルの真偽値」として扱わない。以下はすべて 機関 × 期間 × scope × 法人 の 4 軸で書いてある。**
🔴 **ブリーフの校正注に従い、`est_bio` を単独では信用せず、Agence Bio 本体で `etatCertification` と `datePremierEngagement` を読んだ。**

### 🏛 ① Agence Bio 事業者レジストリ（`opendata.agencebio.org/api/gouv/operateurs/`）

| 照会（**同一パラメータ `siret=`**） | 対象 | 結果 |
|---|---|---|
| `siret=44332804200025` | **BERNARD MOREAU ET SES FILS** siège（2021–2023） | 🔴 **`nbTotal: 0`** |
| `siret=44332804200017` | 同 旧 établissement（**2002–2021。🔴 2020 年産の時点**） | 🔴 **`nbTotal: 0`** |
| ✅ **陽性対照（同一パラメータ `siret=`）** | `88323582200029`（`BENOIT MOREAU`） | ✅ **`nbTotal: 1`。生存。**`numeroBio 29334`／Ecocert France／`etatCertification: ENGAGEE`／`dateEngagement 2021-06-01` |
| ✅ **facet 証明（無効値）** | `siret=99999999999999` | ✅ **`nbTotal: 0`。facet は実在し、0 を返しうる。** |

🔴 **`CDX-137` に従い siège だけでなく `nombre_etablissements`（実測 2）分の SIRET を全件引いた。**

🔴🔴 **`CDX-260` —— 陰性対照の選び方で誤警報が出る（本 run で実測）**
**`siret=00000000000000` は `nbTotal: 0` ではなく `nbTotal: 2` を返す。**返るのは実在レコード（`numeroBio 21299` **BIENS DE GAIA**／33380 Mios、`numeroBio 18268`）で、**その `siret` フィールドが文字どおり `"00000000000000"` である。**
🔴 **すなわち「ゼロ埋め SIRET」を陰性対照にすると、facet が壊れているという誤った結論に達する。正しい陰性対照は `99999999999999` である（実測 0）。**

**追加照会（別パラメータ・独自の対照つき）**: `departements=21&nom=MOREAU` → **`nbTotal: 2`**、両方とも Chassagne-Montrachet：
- `numeroBio 29334` **BENOIT MOREAU**／SIRET `88323582200029`／Ecocert France／**`ENGAGEE`**／`dateEngagement 2021-06-01`／`dateArret: None`
- `numeroBio 26136` **L'ARLESIENNE**／SIRET `89409379800029`／Ecocert France／🔴 **`ARRETEE`**／`dateEngagement 2021-04-21`／🔴 **`dateArret 2025-04-14`**

⚠️ **facet の挙動を証明した**: `nom=MOREAU` 単独 → **140**。`zzz=1&nom=MOREAU` → **140**。🔴 **未知パラメータは黙って無視される（全 137,025 件が返るのではない）。したがって `departements=21` の効き目は 140 → 2 という縮小で確認できている。**

🔴🔴 **`CDX-261` —— ブリーフの校正注を実測で裏づけた。**
🏛 **`recherche-entreprises` は SIREN `894093798`（L'ARLESIENNE）に `est_bio: false` を返す。**
🏛 **一方 Agence Bio は同社に `numeroBio 26136` を持ち、`etatCertification: ARRETEE`・`dateArret 2025-04-14` を記録している。**
✅ **すなわち `est_bio` は「現に有効な認証」を追っており、失効した証書は `false` として読める。校正注は正しい。`est_bio: false` を有機不在の証拠に使ってはならない。**

### 🏛 ② `recherche-entreprises` の `complements.est_bio`（⚠️ 上記の理由により補助証拠にとどめる）

| SIREN | 法人 | `est_bio` |
|---|---|---|
| **`443328042`** | **BERNARD MOREAU ET SES FILS** | 🔴 **`false`** |
| `420075160` | ALEX MOREAU | `false` |
| `883235822` | BENOIT MOREAU | ✅ `true` |
| `894093798` | L'ARLESIENNE | 🔴 **`false`（実際は `ARRETEE` の記録あり ↑）** |

### 🏛 ③ HVE — `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`（data.gouv、**au 01/06/2025**）

🔴 **`grep` していない。**`data.gouv` API でリソース URL を取得 → CSV **3,240,226 B** を取得 → Python で明示 decode（**`utf-8-sig` は position 43 で失敗 → `latin-1`**）→ `csv.DictReader`（delimiter `;`）。**実測 25,329 行・11 列**（`Nom ou Raison sociale` / `Adresse` / `Code Postal` / `Région ` / `Département` / `Commune` / **`Site internet`** / `Activité principale animale` / `Activité principale végétale` / `Vente directe` / `Date de certification`）。

| 照会 | 結果 |
|---|---|
| ✅ **陽性対照 `SAS T.P.A.`** | ✅ **1 行。生存。**`21200 BEAUNE` |
| `Nom ou Raison sociale` に `MOREAU`（全国） | **30 行。うち `Code Postal` が `21` 始まりは 0 行。** |
| `Commune` に `CHASSAGNE` | **7 行。**🔴 **うち `CHASSAGNE-MONTRACHET`（21190）は 2 行のみ**（`SAS DOMAINE BACHELET-RAMONET`・`SARL BADER-MIMEUR`）。**残り 5 行は `LACHASSAGNE`（69480）4 行と `CHASSAGNE`（43230）1 行。** |

🔴 **`CDX-265`: コミューン名の部分一致は静かに崩れる。`CHASSAGNE` は `LACHASSAGNE` を 4 件呑み込んだ（郵便番号を見なければ 7 軒と誤読する）。**
⚠️ **本節の HVE の不在は `2025-06-01` 時点のスナップショットに対するものである。それ以前・以降については何も言えない。**🔴 **とりわけ本法人は 2023-05-02 に消滅しており、2025-06 のスナップショットに載らないのは当然でもある。したがって HVE の 0 は本件では弱い証拠にすぎない。**

### 🔴 結論（この節が主張できる最大値）

🔴 **Agence Bio は、本法人の 2 つの SIRET いずれにも、有効な認証も失効した認証も記録していない（`nbTotal: 0` × 2、陽性対照生存、facet 証明済み）。**
⚠️🔴 **これは「有機的な栽培をしていない」ことの証明ではない。認証は opt-in であり、登録の不在は実践の不在を意味しない。**🔴 **加えて本法人の NAF は栽培ではなく卸であり、そもそも Agence Bio が捕捉する層と重ならない可能性がある。**
🔴🔴 **そして最も重要なのは —— この村の「Moreau」で有機認証を持つのは `Benoît Moreau` の側だという事実である。**→ §Staff Notes ⚠️ ⑤
⚠️ **🏢 Demeter / Biodyvin は照会していない**（`CDX-123`: opt-in 名簿の不在は signal ではなく、陽性対照が取れない）。
🔴 **認証日と 2020 ヴィンテージの突合**: 本法人には認証日そのものが無い。⚠️ **参考として、`Benoît Moreau` の `dateEngagement` は 2021-06-01 であり、これは 2020 年収穫より後である。仮に取り違えて「ビオ」と言えば、年の上でも誤りになる。**

---

## Winemaking

🔴 **本調査は醸造について造り手の記述を一行も取得していない。**
**全房・圧搾・発酵容器・樽・新樽比率・バトナージュ・熟成月数・SO2・瓶詰め・分析値 —— いずれも主張しない。**

⚠️🔴 **canonical `moreau-bourgogne-blanc-2020` は `aging: "10 months old barrel"`／`winemaking: "シャルドネ100%。古樽での発酵・熟成。"`／`grapes: ["Chardonnay 100%"]` を持つが、本調査ではこれらを裏づける一次資料を 1 件も見つけていない。**→ §Canonical Conflict `C-1`
🔴 **AOC `Bourgogne` の法定下限（熟成・販売開始日・最低アルコール・収量）も、cahier des charges 本文を取得できていないため引用しない。**→ §Location の罠 ／ `❓` Open Questions 4

---

## Style

🔴 **本ドシエはスタイルについて一切主張しない。**
**造り手のテイスティングノートは存在せず（公式サイト未発見・BIVB フィシュ無し）、🏢 機関のノートも取得できていない。**
⚠️🔴 **canonical はテイスティングノート（`tasting` / `tasting_en`）・`points: 89`・`drinking_window: "Now–2026"` を持つが、出典を伴わない。**🔴 **ソムリエがこれを「造り手の言葉」として読み上げてはならない。**→ §Staff Notes ⚠️ ⑦⑧

---

## Important Cuvées

### 🔍 OBP 掲載分（THÉSEUS intake より・**全 1 本**）

| # | source_row_id | 印字（`classification_text`） | `product_name` | VT | 価格 | canonical 対応 |
|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:317e09878b` | **`Bourgogne`** | 🔴 **空** | **2020** | **$200** | 🔴 **`moreau-bourgogne-blanc-2020`（`name` / `classification` とも `Bourgogne Blanc`・`vintage 2020`・`color Blanc`）。生産者・年・色・アペラシオンの 4 軸一致。**にもかかわらず `cuvee_state: unresolved`（→ `CDX-257`） |

🔍 **canonical のキュヴェは 1 件で全部である**（`producer` 完全一致 1 件・全文走査 1 件・4 locus 個別走査でも増えない）。**GAP は無い。**

🔴🔴 **【この行はメニューデータだけでは分離できない】**
**メニューは `product_name` を空で刷っており、印字はアペラシオン `Bourgogne` のみである。**
🔴 **「この蔵が AOC Bourgogne の白を 2020 年に 1 種類しか造っていない」ことを、本調査は証明できていない。**
- ✅ **造り手の署名層 0 行**（公式サイト不在・3 経路すべて閉）
- ✅ **🏢 BIVB フィシュ 0 件**（この蔵のレンジを機関が公表していない）
- 🔴 **🏛 TTB COLA は陽性対照が死亡（ラベル表記を確定できる唯一の経路が使えなかった）**

⚠️🔴 **したがって「複数ありうるか」は、あるとも無いとも言えない。証拠が両方向とも無い。**
🔴🔴 **本書はキュヴェ名を推論しない。**`Bourgogne Blanc` という canonical 名は**印字 `Bourgogne` ＋ メニュー節の色 `WHITE` から機械的に整合するだけ**であって、造り手がそう呼んでいる証拠ではない。
🔴🔴 **→ 物理ラベル確認タスクを起票する（下記）。**

> **📋 物理ラベル確認タスク（`PL-BMF-01`）**
> **対象**: `obp-beverage-2026-08:317e09878b`（Bernard Moreau & Fils / Bourgogne / 2020 / $200）
> **確認事項**: ① 表ラベルの生産者名義の完全な綴り（`ET FILS` か `ET SES FILS` か、`Domaine` の有無） ② **AOC 表示の完全形**（`Bourgogne` 単独か、`Bourgogne Côte d'Or` 等の地理的呼称付きか） ③ **キュヴェ名／畑名の有無** ④ 裏ラベルの瓶詰業者名・住所・EU 事業者番号（🏛 SIREN `443328042` と `420075160` のどちらか、あるいは第三者か） ⑤ 有機／HVE のロゴの有無と認証機関番号
> **理由**: 🔴 **②③ が canonical のキュヴェ名 `Bourgogne Blanc` を裏づけるか否かを決める唯一の手段。④ が §Canonical Conflict `C-1` と `❓` Open Questions 3 を同時に解く。**
> **代替**: 🏛 **TTB COLA が復旧すれば ①〜④ は遠隔で解ける**（本 run では陽性対照死亡）。輸入元テクニカルシートは ⑤ と ③ に届く可能性がある。

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① シャサーニュ＝モンラッシェに登記のある名義の、広域ブルゴーニュの白。2020 年。**
「**ブルゴーニュの広域アペラシオンの白**で、**2020 年**です。
**名義はシャサーニュ＝モンラッシェに登記があります**が、**ブルゴーニュ広域は村よりずっと広い産地**ですので、
**畑がシャサーニュの中にあるとは限りません。そこはこちらで確認できておりません。**」

**② 畑名・キュヴェ名がリストに無いのは、抜けではない。メニューにもラベル情報がそこまで無い。**
「**このワインは、造り手名と『ブルゴーニュ』という産地名、そして年号だけで載っております。**
**キュヴェ名や畑名はリストに刷られておりません。**
**ご希望でしたら、ボトルの実物をお持ちしてラベルをご覧いただけます。**」

**③ 同じページの『アレックス・モロー』とは別の名義。『ブノワ・モロー』はまた別の造り手。**
「**同じブルゴーニュ白のページに『アレックス・モロー』もございますが、リストは 2 つを別の造り手として載せています。**
**フランスの商業登記でも、別の登録番号を持つ別法人です。**
**それ以上の関係については、こちらから確かなことは申し上げられません。**」

### 追加で使える一手

- **年の話に逃がす**: 「**2020 年のブルゴーニュ白**です。**今夜のリストには 2020 年のブルゴーニュ白が複数ございます**ので、**飲み比べていただくこともできます。**」（🔍 実測: `Jean-Claude Ramonet` `Pierre-Yves Colin-Morey` にも 2020 の Bourgogne Blanc が canonical に在る）
- **価格の位置づけ**: 「**$200**。**同じページのアレックス・モローのブルゴーニュが $180、ピエール＝イヴ・コラン＝モレのブルゴーニュが 2020 年です。**」（🔍 いずれも実測値。**格付けの優劣は言わない。**）
- **確認を申し出る**: 「**造り手について、こちらで公式に確認できている情報が限られております。**
  **ボトルをお持ちして、ラベルをご一緒に確認させていただくこともできます。**」

### ⚠️ 言ってはいけないこと（**一次資料の裏が無い／出典が沈黙している**）

🔴 **本ドシエは薄い。薄いドシエほどスタッフが即興する。以下は「言わない」ことの一覧である。**

1. 🔴🔴 **「ベルナール・モローが息子たちと営む家族経営のドメーヌです」と言わない。**
   **canonical の英文（`Bernard farming alongside his sons`）がそう書いているが、本調査はこれを裏づける一次資料を 1 件も見つけていない。**
   🏛 **確認できているのは、この名義に対応する登記実体が SIREN `443328042`『BERNARD MOREAU ET SES FILS』（NAF `46.34Z` 飲料卸・gérant は `MOREAU ALEXANDRE PIERRE`）であり、2023-05-02 に消滅していることだけである。**
2. 🔴🔴 **「シャサーニュ＝モンラッシェのワインです」と言わない。**
   **これは AOC `Bourgogne`（広域）であって、AOC `Chassagne-Montrachet` ではない。**登記住所が Chassagne であることと、葡萄が Chassagne 産であることは別。**区画は 1 つも確定していない。**
3. 🔴🔴 **「アレックス・モローの別ラベル／改名／分家です」と言わない。**
   **2 つは別 SIREN の別法人で、1998 年から 2023 年まで並存していた。**gérant が同一人物であることは登記に在るが、**改称・分割・承継の記録を本調査は取得していない。**
4. 🔴🔴 **「オーガニック」「ビオ」「ビオディナミ」と言わない。**
   **Agence Bio は 2 SIRET とも `nbTotal: 0`（陽性対照生存・facet 証明済み）。**
   🔴 **とりわけ危険: 同じ村の `Benoît Moreau` は Ecocert の有機登録（`numeroBio 29334`・`ENGAGEE`・2021-06-01）を持つ。「シャサーニュのモローはビオ」は別人の話であり、しかも 2021 年からの話なので 2020 年産には届かない。**
   （**登録が無いことは実践していないことの証明ではない。実践については何も言わない。**）
5. 🔴🔴 **「モロー」だけで呼ばない。**
   🏢 **BIVB には Moreau 姓の生産者が別に 7 軒（Chablis 3・Beine・Santenay・Givry・St-Martin-sous-Montaigu）ある。**🏛 **CP 21190 には Moreau を名乗る法人が 16 社ある。**
   **Chablis の Moreau、Santenay の Moreau と混ざる。必ずフルネームで言う。**
6. 🔴 **創業年・面積・区画数・年産・樹齢を言わない。**
   **`2002-09-01` は「法人の設立日」であって「ドメーヌの創業年」ではない。**
7. 🔴 **醸造（古樽・熟成 10 ヶ月・シャルドネ 100%）を造り手の事実として語らない。**
   **canonical にはそう書いてあるが、出典が無い。**⚠️ **「シャルドネ 100%」ですら、AOC Bourgogne 白の cahier des charges 本文を本調査は取得できていないため、法令の裏づけを持っていない。**
8. 🔴 **テイスティングノート（グリーンアップル／白い花／石灰岩ミネラル）を造り手の言葉として語らない。**
   **canonical の記述であり、造り手の署名層は 1 行も無い。**（自分の口で「私の印象では」と言うのは可。**造り手の言葉として引かない。**）
9. 🔴 **「89 点」など第三者点数を言わない。** **canonical の `points: 89` に出典が無い。**
10. ⚠️ **「飲み頃は 2026 年まで」と言わない。** **canonical の `drinking_window` に根拠が無い。**
11. ⚠️ **`bernardmoreau.fr` を「造り手のサイト」として案内しない。**
    🏛 **RDAP の registration は 2025-10-27（registrant 匿名）。**📄 **アーカイブに残る 2004 年の実体はポワトゥ＝シャラントの建築・改修業者。**🔴 **ライブは 301 / 本文 0 バイト。**
12. ⚠️ **「公式サイト／輸入元サイトに載っている」と言わない。** **本調査は公式サイトを 1 つも確認していない。**
13. ⚠️ **「TTB に登録が無い」と言わない。** 🔴 **COLA は陽性対照（`BOLLINGER`）が死んでおり、照会が一度も成立していない。不在は報告できない。**

---

## Akio's Insight

---

## Canonical Conflict

🔴 **3 件を escalate する。いずれも本書では実行していない。**

### `C-1` — 🔴🔴 `moreau-bourgogne-blanc-2020` の prose 全体に一次資料の裏づけが無い（`CDX-264`）

① **conflicting canonical IDs**: `moreau-bourgogne-blanc-2020`（衝突相手は「実世界の一次資料」であり、他 canonical ID ではない）
② **なぜ重複／欠陥に見えるか**: 同レコードは `description` / `description_en` / `tasting` / `tasting_en` / `terroir` / `winemaking` / `aging` / `points: 89` / `drinking_window` / `obp_note` / `food_pairings` / `glassware` / `serving_temp` を**すべて埋めている**。しかし本調査は **`✅` 造り手の署名層を 1 行も回収できておらず、🏢 機関のフィシュも存在しない。**⚠️ **`confidence_note` フィールドは同レコードに無い。**
③ **証拠**: 🏢 **BIVB `ville=CHASSAGNE-MONTRACHET` → 15 フィシュ、Moreau は 0**（陽性対照 `CHABLIS`=61 / `RAMONET`=1 生存、facet 証明 `ZZZZZZ`=AUCUN）。✅ **公式サイトは許された 3 経路すべてで導出不能。**🏛 **COLA は陽性対照死亡（照会不成立）。**🏛 **登記上、この名義の実体は NAF `46.34Z` 飲料卸で 2023-05-02 に消滅、gérant は `Bernard` ではなく `MOREAU ALEXANDRE PIERRE`。**したがって `description_en` の現在形 `« is a respected family estate … Bernard farming alongside his sons »` は、**2026 年時点で成り立たない可能性が高い記述である。**
⚠️ **ただし本書は「この記述が誤りだ」とは言わない。**「family estate」「Bernard farming alongside his sons」は登記が肯定も否定もしない語である。**言えるのは「出典が無い」ことである。**
④ **OBP への影響**: 🔴 **中〜高。**この 1 行はメニュー上ほぼ情報を持たない（`product_name` 空）ため、**スタッフが読み上げる文言は事実上 canonical の prose そのものになる。**裏づけの無い prose がそのままフロアの発話になる。
⑤ **推奨（未実行）**: **prose を過去形／ヴィンテージ時点の記述に改めるか、`confidence_note` を付して「造り手の一次資料未確認」と明示する。**🔒 **canonical は read-only。本書は書き換えていない。**
⑥ **Confidence**: **Medium-High**（「出典が無い」ことの測定は High。prose の当否判断そのものは造り手の一次資料が要るため Medium）
🔍 **なお本件は `alex-moreau.md` の `C-2` が「`Bernard Moreau et Fils` のドシエ担当者に引き渡すべき」として起票したものである。本書が引き取り、証拠を追加して再起票した。**

### `C-2` — 🔴🔴 `Bourgogne Blanc` 2020 が producer 違いで 3 レコード並んでいる（名前結合での collapse リスク）

① **conflicting canonical IDs**: `moreau-bourgogne-blanc-2020` ／ `ramonet-bourgogne-blanc-2020` ／ `pycm-bourgogne-blanc-2020`
② **なぜ重複に見えるか**: 🔍 **3 件とも `name` = `Bourgogne Blanc`、`classification` = `Bourgogne Blanc`、`vintage` = `2020`、`color` = `Blanc` が**バイト同一**である。異なるのは `producer` と `id` だけ。**（加えて `bize-champlains-2022` `galeyrand-*` `cyprien-arlaud-*` も `classification` が `Bourgogne Blanc` / `Bourgogne AOC`。）
③ **証拠**: 上記すべて 928 レコードの実測。🔍 **OBP 側でも `source_wine_raw == "Bourgogne"` の 4 行のうち 2 行がこの 3 件のいずれかに対応する。**
④ **OBP への影響**: 🔴 **高。**`producer_id` を伴わない `name` / `classification` 一致でキュヴェを解こうとすると、**$200 の Moreau と Ramonet と Pierre-Yves Colin-Morey が 1 レコードに潰れる。**🔴 **`CDX-211` が実測した「$420 と $460 が 1 レコードに潰れる」と同型であり、こちらは 3 者である。**
⑤ **推奨（未実行）**: **キュヴェ解決は必ず `producer_id` で先に絞ってから行うこと。`name` / `classification` 単独をキーにしない。**⚠️ **`CDX-257` を修正する際、この制約を同時に満たさなければ、取りこぼしの修正が誤結合の生成に変わる。**
⑥ **Confidence**: 🔴 **High**（3 件のフィールド値を実測で照合）

### `C-3` — 🔴 `Moreau` 単独を alias / 正規化キーにしてはならない

① **conflicting canonical IDs**: 該当なし（将来のリスク。`marie-courtin-resonance-2015` が近接）
② **なぜ衝突に見えるか**: 🔍 **canonical 全文走査で `moreau` は 2 件ヒットし、うち 1 件は Champagne / Polisot の `Dominique Moreau-Courtin`（`marie-courtin-resonance-2015` の `description_en`）で、本件と無関係。**
③ **証拠**: 🏢 **BIVB `nom=MOREAU` → 7 フィシュ**（Chablis 3・Beine・Santenay・Givry・St-Martin-sous-Montaigu。**Chassagne 0**）。🏛 **`recherche-entreprises` `q=moreau&code_postal=21190` → `total_results` 26、うち denomination に MOREAU を含む 16 社。**🔍 **本 repo には `alex-moreau.md` `caroline-morey.md` `pierre-yves-colin-morey.md` が既に在る。**
④ **OBP への影響**: 🔴 **`Moreau` を alias にした瞬間、Chablis の `Christian Moreau` / `Louis Moreau` / `Moreau-Naudet`、Santenay の `David Moreau`、Champagne の `Moreau-Courtin`、そして同一メニュー上の `Alex Moreau` と衝突する。**
⑤ **推奨（未実行）**: **`Bernard Moreau et Fils` の alias に `Moreau` 単独・`Moreau et Fils`・`Bernard Moreau` を入れない。**⚠️ **`Bernard Moreau` 単独ですら危険である —— 🏛 CP 21190 には SIREN `307888123`『BERNARD MOREAU』（不動産賃貸）が実在した。**✅ **`Bernard Moreau & Fils`（メニュー表記）と `Bernard Moreau et Ses Fils`（登記 dénomination）は安全な alias 候補。**
⑥ **Confidence**: 🔴 **High**

---

## Sources

🔴 **`✅`（造り手自身の一次資料）は 0 件。以下はすべて 🏛 公的登記・法令、または 🏢 機関。**

| 資料 | 発行者 | 実測 | 取得した情報 |
|---|---|---|---|
| 🏛 `recherche-entreprises.api.gouv.fr/search?q=443328042&limite_matching_etablissements=100` | DINUM / INSEE-RNE | HTTP 200 / `total_results: 1` | **SIREN・NAF `46.34Z`・SARL `5499`・設立 2002-09-01・`date_fermeture 2023-05-02`・gérant `MOREAU ALEXANDRE PIERRE`（生 1975-09）・`nombre_etablissements: 2`・siège `liste_enseignes: ["BERNARD MOREAU ET FILS"]`・`est_bio: false`** |
| 🏛 同 `?q=moreau&code_postal=21190&per_page=25` | 同 | `total_results: 26` | **21190 の Moreau 系 16 社の全列挙と除外**（§Identity の表） |
| 🏛 同 `?q=420075160` / `?q=domaine bernard moreau` | 同 | 1 / 5 | `ALEX MOREAU` の状態／🔴 **`domaine bernard moreau` は当該 SIREN を返さない（返るのは無関係 5 社）** |
| ✅ 同 **facet 証明** | 同 | 🔴 **`code_postal=99999` は HTTP 400 を返す** | **`code_postal` facet は検証されており、誤値で黙って 0 を返さない**（`recherche-entreprises` の既知トラップは本 run では再現せず） |
| 🏛 `api-avis-situation-sirene.insee.fr/identification/pdf/44332804200025` | **INSEE** | **190,408 B PDF**・md5 `0b2ba8b092269ac9325bb1b9207ccd01` | 本文実見: `Entreprise cessée depuis le 02/05/2023`／`Dénomination BERNARD MOREAU ET SES FILS`／🔴 **`Enseigne BERNARD MOREAU ET FILS`**／`21 RTE DE SANTENAY` |
| 🏛 同 `/44332804200017` | INSEE | **182,634 B PDF**・md5 `baf4fcba94eee4f95fad1b5af2b59588` | 本文実見: `Etablissement fermé depuis le 16/09/2021`／`3 RTE DE CHAGNY`／🔴 **Enseigne 欄そのものが無い（2020 年産の時点）** |
| 🏛 `opendata.agencebio.org/api/gouv/operateurs/?siret=…` ×2 ＋ 対照 ×3 | **Agence Bio** | 0 / 0 ＋ ✅ 陽性 `88323582200029`=1 ＋ ✅ 陰性 `99999999999999`=0 ＋ 🔴 `00000000000000`=**2** | **有機登録の不在**／`CDX-260`（ゼロ埋め SIRET は実データ） |
| 🏛 同 `?departements=21&nom=MOREAU` / `?nom=MOREAU` / `?zzz=1&nom=MOREAU` | Agence Bio | 2 / 140 / **140** | `BENOIT MOREAU` `ENGAGEE` 2021-06-01／`L'ARLESIENNE` **`ARRETEE` `dateArret 2025-04-14`**／**未知 facet は黙って無視される** |
| 🏛 HVE `annuaire-des-exploitations-hve-juin-2025.csv`（static.data.gouv.fr、リソース URL は data.gouv API 経由で取得） | 農業省 / data.gouv | **3,240,226 B**・**25,329 行 / 11 列**（latin-1・`csv.DictReader`・delimiter `;`） | ✅ **陽性対照 `SAS T.P.A.` 生存**／`MOREAU` 30 行中 CP 21xxx は 0／`CHASSAGNE` 7 行中 21190 は 2 行（`CDX-265`） |
| 🏢 `vins-bourgogne.fr` 生産者ディレクトリ（`comp_id=**1407**&action=viewResultats` に POST） | **BIVB** | `nom=BERNARD MOREAU` → **AUCUN**／`nom=MOREAU` → **7**／`ville=CHASSAGNE-MONTRACHET` → **15** | 🔴 **`Bernard Moreau` のフィシュは存在しない。**✅ 陽性対照 `RAMONET`=1・`CHABLIS`=61 生存／✅ facet 証明 `ville=ZZZZZZ`=AUCUN |
| 🏢 同 `robots.txt` | BIVB | 本文に **`User-agent:` を実見**（SPA 殻ではない） | `Disallow` 群は `/gallery_files/…` `/accueil/actualites/` `/espace-prive/` 等。**本書の使用経路を含まない → `CDX-45` の辞退 0 本・コスト $0** |
| 🏛 `rdap.nic.fr/domain/bernardmoreau.fr` | **AFNIC** | HTTP 200 / 11,410 B | 🔴🔴 **`registration 2025-10-27T02:57:36Z`**／registrant `ANO00-FRNIC`（匿名）／`client transfer prohibited` |
| 📄 `web.archive.org/cdx` ×4 ドメイン（`matchType=domain`）＋ `…20040911031251id_/…` | Internet Archive | 50 / 0 / 0 / 0 ＋ 11,837 B | 🔴 **`bernardmoreau.fr` の 2004 年の実体は建築・改修業者。造り手ではない。**使用は「別事業者である」証明のみ |
| ⚠️ 🏛 `extranet.inao.gouv.fr/fichier/PNOCDC-Bourgogne.pdf` | INAO | **241,758 B**・md5 `fc3e8dfaa6e8c8af39dad619bf56a117`・抽出 **2,275 字 / 2 頁** | 🔴 **AOC Bourgogne の CDC ではなく `IV.-3°` の Rhône 県コミューン一覧のみ。使用していない。** |
| 🔍 `migration/out/export/db_wine_canonical.json`（read-only） | THÉSEUS | **928 レコード / `producer` 異なり 383** | 本生産者 **1 件**／`Bourgogne Blanc` 2020 の producer 違い **3 件**／`source_section` **0/928** |
| 🔍 `obp_intake_normalized_20260804.json`（read-only） | THÉSEUS | **704 行** | 本行 1 件／`source_wine_raw == "Bourgogne"` の **4 行が全て `cuvee_state: unresolved`** |
| 🔍 `research/out/t-01/inventory.json`（read-only） | THÉSEUS | `source_line_no 490` | **`product_name` が空であることの原典確認** |

**🔴 ブロックされた／使用しなかった資料（記録として残す）**
- 🔴🔴 **🏛 TTB COLA** — **陽性対照 `BOLLINGER` を含む全照会が HTTP 200 / `Your support ID is` ×2 のチャレンジ本文。`Total Matching Records:` は一度も出現しない。**→ **不在は報告しない**（`CDX-111`）。
- 🔴 **🏛 `extranet.inao.gouv.fr/fichier/<name>.pdf`** — 存在しない名を 7 本試し、**すべて HTTP 200 / text/html / 6,892–6,903 B**（`CDX-262`）。
- 🔴 **🏛 `ec.europa.eu/agriculture/eambrosia/…/api/…`** — HTTP 404 を Angular SPA の `index.html`（1,881 B）で返す。
- 🔴 **🏛 `inao.gouv.fr/produit/6087`** — HTTP 404 が **49,793 B** の HTML（`CDX-145` 再現）。
- 🔴 **`bernardmoreau.fr`** — 別事業者。造り手の資料としては使用していない。
- 🚫 **小売・輸入元・アグリゲータ・雑誌・ブログ** — 一件も使用していない（`official_sources_only`）。
- 🔍 **姉妹ドシエ `alex-moreau.md`** — 🔴 **事実の出典としては使用していない。**本書の登記・Agence Bio・HVE・BIVB・CDX はすべて本 run で自前に再測定した。**参照したのは「どの経路を試したか」という手順情報のみであり、件数が食い違った 2 点（BIVB 6 vs 7、HVE MOREAU 39 vs 30）は本書の実測値を採る。**

---

## Confidence

reached_70: YES

| 節 | % | Confidence | 理由 |
|---|---|---|---|
| **Identity** | **90%** | **High** | 🏛 SIREN・2 SIRET 全件・NAF・法形態・設立/閉鎖日・gérant・enseigne とその**日付窓**まで INSEE 本文で確定。**除外表で 16 社＋BIVB 7 軒を明示的に排除。**❓ 造り手名義の実像は未確定 |
| **Overview** | **80%** | **Medium-High** | 確定した 4 系統を明示し、確定していない領域を明示 |
| **History** | **60%** | **Medium** | 🏛 登記の日付 11 件。⚠️ **造り手が語った沿革は 0 行**。血縁・承継は主張しない |
| **Location** | **55%** | 🔴 **Medium-Low** | commune・住所 2 件（**2020 年時点の住所を特定**）・INSEE 座標は High。🔴 **AOC `Bourgogne` の法的定義は本文未取得のため引用していない。区画・面積は 0** |
| **Farming** | **70%** | **Medium** | 🏛 **3 登録簿 × 陽性対照 3 本すべて生存・facet 証明済み**。不在は有効。⚠️ **実践については 0**。🔴 **`Benoît Moreau` との判別と「2021 年からの認証は 2020 年産に届かない」が本節の価値** |
| **Winemaking** | **5%** | 🔴 **Very Low** | 🔴 **一次資料 0。canonical の記述は出典無しとして退けた。法令下限すら引用できていない** |
| **Style** | **0%** | 🔴 **None** | 一行も無い |
| **Important Cuvées** | **75%** | **Medium-High** | 🔍 **canonical 1 件が全部であることを 4 locus 走査で確定（GAP 無し）。4 軸一致にもかかわらず未解決であることを実測。**🔴 **分離不能を明言し、物理ラベルタスク `PL-BMF-01` を起票。**❓ キュヴェ名は未確定 |
| **Staff Notes** | **90%** | **High** | 芯 3 点 ＋ ⚠️ 13 項目。**⚠️ の ①②④⑤ が本ドシエの実質** |
| **Canonical Conflict** | **95%** | **High** | 3 件・6 フィールド完備 |
| 🔴 **総合** | 🔴 **71%** | **Medium** | **バーは超えた。ただし超え方が特殊である。** |

🔴🔴 **バー（「ソムリエがフロアで嘘を言わずに語れる」）の超え方について**
**本ドシエの価値の大半は「語れること」ではなく、「語ってはいけないことを、公的登記の根拠つきで確定したこと」にある。**
🔴 **この 1 行はメニュー上ほぼ情報を持たない（`product_name` が空）。したがって、放置すればスタッフは canonical の prose を読み上げる。その prose には出典が 1 つも無い。**
🔴 **加えてこの造り手は、同じページの `Alex Moreau`、同じ村の有機認証を持つ `Benoît Moreau`、Chablis と Santenay の 5 軒の Moreau に挟まれている。この 3 方向を取り違えないことが、このリストで最も価値のある一点である。**

⚠️ **`Winemaking` 5% ／ `Style` 0% は埋めていない。**
**`D-2026-08-08-14` に従い、一般論で水増ししていない。**🔴 **不足はすべて「造り手の署名層が 1 行も回収できなかったこと」と「AOC Bourgogne の cahier des charges 本文が取れなかったこと」に由来する。**
🔴 **最短の解決路は ① 物理ラベル（`PL-BMF-01`） ② TTB COLA の復旧 ③ 輸入元テクニカルシート の順である。**

---

## Open Questions

1. 🔴🔴 **2020 年産のボトルには、どの名義・どのキュヴェ表記が刷られているか。**
   **メニューは `product_name` を刷らず、canonical は `Bourgogne Blanc` と呼ぶが出典が無い。**
   → **物理ラベルタスク `PL-BMF-01`。🏛 TTB COLA が復旧すれば遠隔で解ける（本 run は陽性対照死亡）。**
2. 🔴 **enseigne `BERNARD MOREAU ET FILS` は 2020 年に使われていたか。**
   🏛 **登記上、この enseigne は 2021-09-16 開設の établissement `…00025` にしか付いていない。2020 年に稼働していた `…00017` には enseigne 欄が無い。**
   ⚠️ **enseigne の登記が無いことは商号の不使用を意味しない。**→ **INPI-RNE の直接照会（要認証）またはラベル実物。**
3. 🔴 **2020 年産を栽培・醸造・瓶詰めしたのはどの法人か。**
   🏛 **`443328042` は NAF `46.34Z`（卸）、`420075160`（ALEX MOREAU）は `01.21Z`（栽培）。**⚠️ **NAF は統計上の分類にすぎない（INSEE avis 本文の明示的警告）。登記からは決まらない。**
   → **裏ラベルの瓶詰業者表示（`PL-BMF-01` ④）。**
4. 🔴 **AOC `Bourgogne` の cahier des charges 本文が取得できていない。**
   **`PNOCDC-Bourgogne.pdf` は 2 頁の抜粋（Rhône コミューン一覧）。INAO の他の命名パターン 7 本はすべて HTTP 200 の HTML エラー頁。eAmbrosia の API は SPA 殻。**
   → **BO-Agri（`info.agriculture.gouv.fr/gedei/…`）の直接参照が要る。**🔴 **これが取れるまで、本書は cépage・収量・熟成・販売開始日を一行も書けない。**
5. 🔴 **この蔵は 2020 年に AOC Bourgogne の白を 1 種類しか造っていないのか。**
   **証拠が両方向とも無い**（造り手の署名層 0・BIVB フィシュ 0・COLA 不成立）。🔴 **したがって本行は、メニューデータだけでは第 2 のワインから分離できない。**→ `PL-BMF-01` ②③
6. 🔴 **`MOREAU ALEXANDRE PIERRE`（生 1975-09）と、法人名に現れる `Bernard`、そして `MOREAU BENOIT JEAN-BAPTISTE`（生 1980-03）の関係。**
   **登記は 3 者の血縁を一切述べない。**→ **一次資料が出るまで語らない。**
7. 🔴 **公式サイトは存在するか。**
   **許された 3 経路すべてが閉じた（🏢 BIVB にフィシュ無し → 外部リンクもメールドメインも無い／候補ドメイン不在で RDAP 経路 起動不能）。**
   → **輸入元への照会が最短。**
8. 🔴 **区画・面積・樹齢・年産は 1 件も確定していない。**
9. 🔴 **`CDX-257` を修正する際、`C-2`（`Bourgogne Blanc` 2020 が 3 producer に跨る）を同時に満たさなければ、取りこぼしの修正が誤結合の生成に変わる。**
   🔒 **実装は本書の担当範囲外。実行していない。**
