# Champagne Georges Laval

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Georges Laval"` のレコードは **3 件** 存在する。**「どこにも無い」型ではない。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`georgeslaval.fr`。真正性は §Sources で登記照合済み）
> `📄` **同一造り手ドメインの旧版を Internet Archive から復元したもの**（`georgeslaval.fr` の旧キャプチャ ＋ 旧ドメイン `georgeslaval.com`。`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Champagne cahier des charges ／ Règlement délégué (UE) 2019/33 ／ Agence Bio opendata ／ HVE 公式 annuaire ／ TTB COLA）
> `🏢` **機関発行者**（Comité Champagne = `champagne.fr` ／ AIVABC・FRAB Champagne-Ardenne）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:ff6a27c59a` ＝ inventory `source_line_no` 366）
>
> ---
>
> ## 🔴 Phase 23 Step 0 —— Internet Archive probe（本ドシエの選定根拠そのもの）
>
> `D-2026-08-08-09`（品質予測子＝**一次発信がかつて存在し回収可能か**）に従い、**Georges Laval と Emmanuel Brochet の両者**について CDX probe を先に実行した。**その数字が Laval を選ばせた。**
>
> | ドメイン | 帰属 | archived URL 数 | 期間 | キュヴェ別／技術／畑ページ | 2017 を跨ぐか |
> |---|---|---|---|---|---|
> | `georgeslaval.fr` | 🔴 **Laval 本人（現行）** | **683** | **2013-11 → 2026-05** | ✅ **有**（`category/cuvees/les-hautes-chevres-brut-nature-2009/`・`les-cuvees-biologiques-2/`・`vigne-biologique/`・`mentions-legales`・`importateurs`・区画地図 PNG） | ✅ **跨ぐ**（2017 年内に 52 キャプチャ） |
> | `georgeslaval.com` | 🔴 **Laval 本人（旧・2006 取得、現在もメールドメイン）** | **59** | **2008-05 → 2012-06** | ✅ **有**（`pages/cuvees.php`・`pages/vignes.php`・`pages/esprit.php` ＋ **PDF 3 本**: 2009 年価格表・Ecocert 証明書 2008-2009・AIVABC 広報 2008） | ✗（2012 で停止） |
> | `champagnegeorgeslaval.com` / `champagne-georges-laval.com` / `georges-laval.com` / `georgeslaval.net` / `champagnegeorgeslaval.fr` | — | **0** | — | — | — |
> | `emmanuelbrochet.com` | **Brochet 本人** | 🔴 **3**（`/`・`favicon.ico`(404)・`splash.swf`） | **2011-01 のみ** | ✗ **皆無**（Flash スプラッシュ 1 枚） | ✗ |
> | `champagnebrochet.com` | ⚠️ 転送のみ | **3**（すべて 302） | 2011–2011 | ✗ | ✗ |
> | `emmanuel-brochet.com` / `champagne-emmanuelbrochet.com` / `emmanuelbrochet.fr` / `champagneemmanuelbrochet.com` / `lemontbenoit.com` | — | **0** | — | — | — |
> | ⚠️ `champagne-brochet.com` | 🔴🔴 **別人（同姓の罠）** | **312** | 2010 → 2025 | ✅ 有（キュヴェ別技術 FT PDF 20 本） | ✅ 跨ぐ |
>
> 🔴🔴 **`champagne-brochet.com` は Emmanuel Brochet ではない。** 掲載キュヴェは `Dizygotes` / `Héritage` / `Signature` / `Éphémère` / `Coteaux` / `Ratafia` / `hbh-1er-cru-2008`（＝ **Brochet-Hervieux**、Écueil の別法人）である。Emmanuel Brochet のキュヴェ（`Le Mont Benoît` / `Les Hauts Meuniers` / `Haut Chardonnay` / `Rosé d'Assemblage`）は 1 つも無い。**probe の「よく出た方」を機械的に採ると、姓が一致するだけの別生産者のドシエを書いてしまう。** → §Canonical Conflict ⑥ / CODEX 候補
>
> 🔴 **判定: Georges Laval を選ぶ。** 一次発信の回収可能量が **683 + 59 = 742 URL 対 3 URL**、期間が **18 年（2008–2026）対 1 日**、そして Laval 側だけが **キュヴェ別ページ・区画地図・価格表 PDF・Ecocert 証明書 PDF** を残している。**Brochet は「発されなかった声」に極めて近い。** Batch 22 の Ulysse Collin（52%）と同型である。
>
> ⚠️ **ただし本 probe は Brochet について「一次発信が無い」ことを証明したのであって、「Brochet が語らない造り手である」ことを証明したのではない。** Brochet は Instagram を主たる発信路にしている可能性がある（未検証・§Open Questions 7）。
>
> ---
>
> 🔴 **① canonical は本件を持っている —— しかも matcher が 1 文字で取り逃している。**
> 🔍 **canonical 928 件中 `producer == "Georges Laval"` は 3 件。うち 1 件が `laval-les-hautes-chevres-2017`＝ `Les Hautes Chèvres Cumieres 1er Cru Brut Nature` / vintage `2017` / color `Blanc de Noirs` / classification `Brut Nature Premier Cru`。**OBP 行と millésime・格付・ドザージュ・色がすべて一致する。**
> 🔴🔴 **それでも `obp-beverage-2026-08:ff6a27c59a` は `match_state: unresolved` / `confidence: 0.0` である。** evidence 欄が刷るのは `'Georges Laval' の canonical キュヴェ 2 件に一致無し: 'Les Hauts Chèvres'` の 1 行のみ。
> 🔴🔴 **原因はメニュー側の 1 文字である。** OBP は `Les Haut**s** Chèvres`、造り手・canonical は `Les Haut**es** Chèvres`（`chèvre` は女性名詞なので `hautes` が正）。同じ行の Brochet `Les Hauts Meuniers`（`meunier` は男性名詞なので `hauts` が正）は同じラベル語包含ルールで `confidence 0.9` に通っている。**すなわち規則は生きていて、綴りだけが落ちた。** → §Canonical Conflict ①
> 🔴 **`CDX-87` の鏡像である。** `CDX-87` は曖昧一致に `exact` を刻む偽陽性、本件は **millésime・rank・dosage・色がすべて一致するのに near-miss すら記録されない偽陰性**。`_collision_risk: LOW` は実測で正しいが、この失敗には何の役にも立っていない。
>
> 🔴 **② canonical が持っている中身は、造り手の層と正面から矛盾する。**
> 🔴🔴 **canonical の 3 レコードすべてが「ビオディナミ農法（デメター認証）／ Biodynamic farming (Demeter certified)」と書いている。** ✅ 造り手自身は一度もビオディナミともデメターとも書いていない。🏛 Agence Bio の認証機関は **Ecocert France（FR-BIO-01）**、区分は **AB（有機）** のみ。**デメター認証は本書のどの層からも確認できない。** → §Canonical Conflict ②・§Staff Notes ⚠️①
> 🔴 **canonical `laval-les-hautes-chevres-2017` の `grapes: ["Pinot Noir 60%", "Pinot Meunier 40%"]` は、造り手のどの層にも根拠が無い。** ✅📄 造り手が Hautes Chèvres について明示した比率は **一度も無い**（後述の millésime 別記述はセパージュの**構成**を書くが比率を書かない）。
> 🔴 **canonical は `Les Chênes` の 2017 と 2018 を持つ。** ✅📄 造り手が Les Chênes について明示した millésime は **2002 / 2004 / 2008 / 2009 / 2014 / 2019 / 2021** であり、**2017 も 2018 も一度も現れない。** → §Canonical Conflict ③
>
> 🔴 **③ 2017 年の Hautes Chèvres が実在したかは、本 run では決着していない。**
> 🔴 **造り手の層が明示した Hautes Chèvres の millésime は `2004`・`2009`・`2012`・`2013`・`2018`・`2021` の 6 つ。2017 は 1 度も現れない。**
> 🔴 **ただしこれは「無かった」の証明ではない。** 📄 `les-cuvees-biologiques-2/` は **2018-02-24 から 2023-12-01 までの全キャプチャで本文が同一（md5 は異なるが本文差分なし・2013 年産の記述のまま）**、2024-05 のキャプチャで初めて 2018 年産に飛ぶ。**サイトが約 6 年間更新されていない区間に 2014〜2017 が丸ごと落ちている。** すなわち **観測されなかっただけ**である。
> 🔴 **決着に必要だったのは 🏛 TTB COLA（実際に印字されたラベルの millésime）だが、本 run では 3 アクションすべてが challenge で止まった（後述）。** **not retrieved ≠ not registered。**
> → 🔴 **本書は「2017 の Hautes Chèvres が存在した」とも「存在しなかった」とも書かない。** メニューを正しいとも誤りとも仮定していない。 → §Open Questions 1
>
> 🔴 **④ `BLANC DE NOIRS` という節見出しは、造り手の層に照らして「2017 なら整合的」だが「Hautes Chèvres なら常に真」ではない。**
> ✅📄 Hautes Chèvres のセパージュは millésime ごとに変わっている ——
> 📄 **2009: Pinot Noir 古木のみ（1930 植樹）／造り手自身が `un très grand champagne Blanc de Noirs` と明記** → **blanc de noirs**
> 📄 **2012: Pinot Meunier のみ（1930–1959 植樹）** → blanc de noirs
> 📄 **2013: Pinot Meunier 古木のみ（1930–1971 植樹）** → blanc de noirs
> 📄 **2018: Meunier（1965/1967 植樹・台木 34EM と 3309C）＋ Pinot Noir（1981 植樹・台木 SO4）** → blanc de noirs
> ✅ **2021: `provient des 3 cépages`（三品種）** → 🔴 **blanc de noirs ではない**（Chardonnay を含む）
> → 🔴 **2013 と 2018 に挟まれる 2017 は blanc de noirs である蓋然性が高い。だが「Hautes Chèvres = blanc de noirs」は生産者スコープの命題としては偽である。** → §Staff Notes ⚠️⑤
>
> 🔴 **⑤ `_parts.appellation_display` にアペラシオンが入っていない —— 入っているのはドザージュ区分である。**
> 🔍 **`ff6a27c59a`: `_parts.appellation = ""` / `_parts.appellation_display = "Brut Nature"` / `_parts.style = "brut nature"` / `_parts.rank = "Premier Cru"`。**
> 🔍 **同一節の Brochet 2 行も同型（`appellation_display = "Extra Brut"` ×2）。3 行とも `appellation` は空文字列。**
> 🔴 **`Brut Nature` / `Extra Brut` は 🏛 Règlement délégué (UE) 2019/33 附属書 III が定める**残糖表示語**であって、アペラシオンではない。3 本とも AOC は `Champagne` である。**
> 🔴 **これは `CDX-89`（アペラシオンがキュヴェ欄に入る）とは別事象である。** `CDX-89` は 2 つの実在フィールドの取り違え、本件は **実在しない値の捏造ではなく、スパークリング行で `appellation` が構造的に空になり `appellation_display` が style の複写になっている**という正規化器の設計欠落。`_parts.style` に同じ文字列が既に入っていることが陽性対照になる。 → §Canonical Conflict ④ / CODEX 候補
> 🔍 **陽性対照: `research/store/t-01/shells.json` の shell `rs:pro:82759b311724cb50` は同じ原文行から `classification_text: "Premier Cru Brut Nature"` を正しく分類語として保持している。すなわち欠落は OBP intake の `_parts` 正規化器に局在し、shell 層には及んでいない。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① 🏛 TTB COLA は本 run で 3 アクションすべてが challenge に遭遇した。停止した。** `publicSearchColasBasic.do`（support ID なし・bobcmn チャレンジ）／`publicSearchColasAdvanced.do`（support ID `5964387807088978411`）／`publicFormDisplay.do`（support ID `5964387807083496136`）。**3 件目は「あなたが人間かどうかを判定する質問」＝ CAPTCHA 画像を返した。CAPTCHA は突破しない。** `CDX-46` / `D-2026-08-08-02` の「アクション単位」規定に従い各 1 回だけ試行し、そこで止めた。**not retrieved であって not registered ではない。**
> 🔴 **測定された被覆コスト: (a) 2017 年 Hautes Chèvres の実在可否、(b) ラベル実物の印字文字列、(c) 🔴 RM 番号（récoltant-manipulant 番号）。(c) は Batch 22 が Ulysse Collin で失った当のものである。** → §Open Questions 1・2・3
> ⚠️ **② RM 番号は他のどの層からも取れなかった。** ✅ 造り手サイトが `wp-content/uploads/2014/01/GeorgesLaval-*.png` として持つ 2 枚（md5 `377135f3cc659794f199d11a3341731e` / `a135eec4a4d17f44c19680047202bb83`、いずれも 170×172 PNG）は**ラベル写真ではなく山羊の意匠ピクトグラム**であり、小活字は写っていない。🏢 Comité Champagne の annuaire にも Laval は無い（後述・陽性対照あり）。
> ⚠️ **③ 栽培面積が造り手の層の内部で矛盾している。** ✅ `vigne-biologique/` は **「trois hectares et demi」（3.5 ha）／年産 2 万本／従業員 Raphaël・Dylan**、✅ `vincent-laval-vigneron/` は **「2,5 hectares」／9 000 本／3 人**。**同一サイト・同一時点の 2 頁が食い違う。** 数字を平均していないし、片方を採ってもいない。 → §Open Questions 4
> ⚠️ **④ Ecocert 証明書 PDF（📄 2008-2009 年版）は取得できたが、本文がスキャン画像でテキスト層を持たない（`pdftotext` の抽出結果 0 文字）。証明書番号・有効期間を読めていない。** md5 `d8567abd2204fba64341316c46ac4ab4`。OCR は行っていない。
> ⚠️ **⑤ ドメーヌの現行サイトは HTTPS が機能しない（TLS ハンドシェイク後に応答が止まる）。HTTP で取得した。** これ自体は真正性の否定材料ではない（§Sources で登記照合済み）が、記録する。

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Georges Laval`**（`producer_heading` / `producer_or_brand`）＋ `product_name: "Les Hauts Chèvres"` ＋ `classification_text: "Premier Cru Brut Nature"` ＋ `vintage_text: "2017"` ＋ `ignored_trailing_numeric: "960"`。節は `CHAMPAGNE \| BLANC DE NOIRS`（`section_start_page: 10`）、`source_line_no: 366` |
| 🔴 **綴りの差** | 🔴 **OBP `Les Hauts Chèvres` ／ 造り手 ✅📄 `Les Hautes Chèvres`（一貫）／ canonical `Les Hautes Chèvres`。** OBP 側だけが `Hauts`。`chèvre` は女性名詞なので `Hautes` が正 |
| **公式表記** | ✅ **`Champagne Georges Laval`**（`georgeslaval.fr` のヘッダ・フッタ・mentions légales すべて）／ ✅ メールは `champagne@georgeslaval.com`（旧ドメインを保持） |
| 🔴 **法人（🏛 公的登録・現行）** | 🔴 🏛 **SIREN `885357178` ／ siège SIRET `88535717800015` ／ `liste_enseignes: ["EARL GEORGES LAVAL"]`**<br>🏛 **住所 `16 RUELLE DU CARREFOUR 51480 CUMIERES`（commune INSEE `51202`、`49.072250, 3.925378`）**<br>🏛 **`date_creation: 2020-06-01` ／ `nature_juridique: 6598` ／ `activite_principale: 01.21Z`（`naf25 01.21Y`）／ `etat_administratif: A` ／ `tranche_effectif_salarie: 02`（2023 基準）／ `liste_idcc: ["7024"]` ／ TVA `FR86885357178`**<br>🏛 **`complements.est_bio: true` ／ `liste_id_bio: [47891]`** |
| 🔴 **法人（🏛 公的登録・2017 年収穫時）** | 🔴🔴 **2017 年産は現行法人の下では造られていない。**<br>🏛 **SIREN `399628148` ／ SIRET `39962814800021` ／ `VINCENT LAVAL`（個人事業）／ 同一住所 ／ `date_creation: 1995-01-02` ／ `date_fermeture: 2020-05-31` ／ `etat_administratif: C` ／ NAF `01.21Z`**<br>→ 🔴 **1995-01-02 〜 2020-05-31 が Vincent Laval 個人事業の期間。2017 年収穫はこの中にある。** |
| 🔴 **法人（🏛 公的登録・創業者）** | 🏛 **SIREN `304703598` ／ SIRET `30470359800017` ／ `GEORGES LAVAL`（個人事業）／ 同一住所 ／ `date_debut_activite` = `date_fermeture` = **`1996-12-31`** ／ `etat_administratif: C` ／ NAF `01.1G`（旧コード）／ dirigeant `LAVAL GEORGES`**<br>🔴 **登記上の廃止日 1996-12-31 は、✅ 造り手が書く「1996 年に引き継いだ」と一致する。** |
| **役員（🏛 登録）** | 🏛 **`LAVAL VINCENT JEAN-MARIE`（1969 年生・登記上の生月は現行法人 `1969-01`／旧個人事業 `1969-12` と食い違う ⚠️）— Gérant** |
| **ドメイン** | ✅ **`georgeslaval.fr`** — 🏛 RDAP `registration 2013-11-18T16:54:36Z` / `expiration 2026-11-18` / registrant `ANO00-FRNIC`（匿名化）/ technical `OVH5-FRNIC` / NS `dns106.ovh.net`・`ns106.ovh.net` / A `213.186.33.82`（OVH）<br>📄 **`georgeslaval.com`** — 🏛 RDAP `registration 2006-04-11T12:47:11Z` / `expiration 2028-04-11` / NS `*.DNS.GANDI.NET`。**現在もメールドメインとして生きている** |
| 🔍 **canonical id** | 🔴 **3 件存在**: `laval-les-hautes-chevres-2017` ／ `laval-les-chenes-2017` ／ `laval-les-chenes-2018`（§Canonical Conflict） |
| 🔍 **store 層 shell** | 🔍 **`rs:pro:82759b311724cb50`（product）／ `rs:rel:d006ceb98382fce3`（release）。両者とも `identity_basis: source_exact`、`status: research_pending`、`published: false`、`source_lines` は 366 の 1 本のみ** |
| 🔍 **matcher** | 🔍 **`research/out/t-01/mapping.json` の `source_line_no 366` は `resolved_to: "research_shell"` / `canonical: {"producer": "producer:georges-laval"}`。**生産者は解決している。キュヴェが解決していない。** |

### 🔴 🏛 3 世代・3 法人の連続性 —— 登記だけで読み取れる範囲

| 期間 | 法人 | SIREN | 状態 |
|---|---|---|---|
| 〜 **1996-12-31** | `GEORGES LAVAL`（個人事業） | 304703598 | 🏛 廃止 |
| **1995-01-02 〜 2020-05-31** | `VINCENT LAVAL`（個人事業） | 399628148 | 🏛 廃止 ／ 🔴 **2017 年収穫はここ** |
| **2020-06-01 〜 現在** | `EARL GEORGES LAVAL` | 885357178 | 🏛 現存 |

🔴 **1995–1996 の 2 年間は父子の登記が重なっている。** ✅ 造り手が書く「1996 年に引き継いだ」は登記の廃止日と一致し、Vincent の登記開始（1995-01-02）はその 1 年前である。**移行期間が登記に残っている。**
⚠️ **住所は 3 法人すべて `16 ruelle du Carrefour 51480 Cumières` で不変。**

---

## Overview

✅ **フランス・シャンパーニュ、ヴァレ・ド・ラ・マルヌのキュミエール村（Cumières、AOC Champagne の `premier cru` 表示が認められる 42 コミューンの 1 つ）に本拠を置く RM 型の小規模生産者。**
✅ **「Descendant d'une des plus anciennes familles de vignerons cumariots (depuis 1694)」——造り手自身が 1694 年からのキュミエール vigneron 家系を名乗る。**
✅ **Georges Laval が 1971 年に有機栽培へ転換。1996 年に息子 Vincent Laval が引き継ぎ、現在に至る。**
🏛 **Agence Bio 上の有機認証への `datePremierEngagement` は `1995-03-15`、認証機関は Ecocert France（`FR-BIO-01`）。**
✅ **年産規模は造り手の記述で 9 000〜20 000 本（頁により食い違う・⚠️）。畑は 2.5〜3.5 ha（同）。**
✅ **全キュヴェが樽発酵・自然酵母・無補糖（シャプタリザシオン無し）・無清澄・無濾過。Cumières / Les Chênes / Les Hautes Chèvres / Les Longues Violes は Brut Nature（ドザージュ 0）、アッサンブラージュの Garennes のみ 1 g/L。**

🔴 **THÉSEUS 的な位置づけ**: 本件は Batch 22 の「沈黙する造り手」型（Coche-Dury / Ulysse Collin）**ではない**。**造り手は 2008 年から 2026 年まで一次発信を続けており、しかもキュヴェ別・区画別・瓶数入りで書いている。** 一方で **更新が数年単位で飛ぶ**ため、特定の millésime が層の空白に落ちる。**「声はある。ただし連続していない。」**

---

## History

| 年 | 出来事 | 層 |
|---|---|---|
| **1694** | ✅ 造り手自ら「キュミエールで最も古い vigneron 家系の 1 つ（depuis 1694）」と記す | ✅ |
| **1931** | ✅ 「Les Hautes Chèvres に歴史的には 3 アールの区画を持っていた」 | ✅ |
| **1930 年代** | 📄 Hautes Chèvres の最古の Pinot Noir が 1930 年植樹（2009 年産の原料） | 📄 |
| **1947 / 1964 / 1984** | ✅ Les Longues Violes のセレクション・マサル植樹 —— **Meunier 1947（台木 3309C）／ Pinot Noir 1964（台木 41B）と 1984（台木 SO4）** | ✅ |
| **1971** | ✅ **Georges Laval が有機栽培へ転換。** きっかけは 📄 **クストー（Commandant Cousteau）のルポルタージュで、耕作の無い北極の氷から農薬が検出されると知ったこと**。当時シャンパーニュで自然な栽培・醸造を行う者は 10 人に満たなかった | ✅📄 |
| **1995-01-02** | 🏛 `VINCENT LAVAL`（SIREN 399628148）登記開始 | 🏛 |
| **1995-03-15** | 🏛 **Agence Bio 上の `datePremierEngagement`。以後の全記録がこの日付を引き継ぐ** | 🏛 |
| **1996** | ✅ **Vincent Laval が事業を引き継ぐ**（「En reprenant le domaine en 1996…」）／ 🏛 `GEORGES LAVAL`（SIREN 304703598）は `1996-12-31` 付で廃止 | ✅🏛 |
| **2003 〜 2020** | ✅ **Les Longues Violes に一切の施肥を行わなかった 18 年間**（「aucune fertilisation n'est apportée au sol」） | ✅ |
| **2006-04-11** | 🏛 `georgeslaval.com` 取得（RDAP） | 🏛 |
| **2008-05-01** | 📄 旧サイト最初のキャプチャ | 📄 |
| **2008-09-08** | 🏢 **「Vignes biologiques ouvertes」—— 5 つの有機ドメーヌが同業者に畑を公開し 180 名（うち生産者 120 名超）が来訪。写真キャプションに「Raisins biologiques le 8 septembre chez M. Laval」「Le groupe de viticulteurs à Cumières (51)」。**同年のシャンパーニュ地方の有機は 32 ドメーヌ／160 ha 超 | 🏢（AIVABC / FRAB Champagne-Ardenne 広報 PDF・📄 経由） |
| **2013-11-18** | 🏛 `georgeslaval.fr` 取得（RDAP） | 🏛 |
| **2014-01** | 📄 現行 WordPress サイト公開（`© 2014` のフッタが 2026 年現在も残る） | 📄 |
| **2014-01-31** | 📄 **「2009 が旧 Pinot Noir 古木による Hautes Chèvres の最後の millésime。次は 2012 で、Pinot Meunier（1930–1959 植樹）。2017 年まで蔵から出さない」** | 📄 |
| **2018-02 〜 2023-12** | 🔴 📄 **キュヴェ頁の本文が凍結（2013 年産の記述のまま約 6 年）** | 📄 |
| **2020-05-31 / 2020-06-01** | 🏛 個人事業 `VINCENT LAVAL` 廃止 → **`EARL GEORGES LAVAL`（SIREN 885357178）設立** | 🏛 |
| **2022-11-22** | 🔴 🏛 **Agence Bio: 旧記録（numeroBio 149948）が `ARRETEE`／`dateArret 2022-11-22`。同日に新記録（numeroBio 47891）が `dateNotification 2022-11-22T16:42:51Z` で通知。**同日の名義移管であり、認証の中断ではない**（両記録とも `dateEngagement 1995-03-15` を保持） | 🏛 |
| **2024-05** | 📄 キュヴェ頁が 2018 年産へ更新 | 📄 |
| **2025-10-03** | ✅ 現行キュヴェ頁の `lastmod`（2021 年産・2023 年産の記述） | ✅ |

---

## Location

✅ **キュミエール（Cumières）、マルヌ県、エペルネから 4 km（旧サイト 📄 は「5 km」と書く ⚠️）、マルヌ川右岸。**
✅ **「Les coteaux en amphithéâtre exposés plein sud, la typicité du sol, la craie du sous-sol et le chaud microclimat」——円形劇場状の真南向き斜面、白亜の下層土、温暖な微気候。これらが Cumières を Premier Cru たらしめたと造り手は書く。**
📄 **旧サイト: 「Cumières は伝統的にシャンパーニュで最初に黒ブドウの収穫を開始する村である」。**

🏛 **統計上の位置**: siège 座標 `49.072250, 3.925378`（INSEE、commune code `51202`）。

### 🔴 ✅ 区画（造り手自身の lieux-dits 地図・実体取得）

✅ **`wp-content/uploads/2017/12/Map-Lieux-dits-Cumières-Champagne-Georges-Laval.png`（760×637 PNG、md5 `28558f102fbb83b29f1ad5cb2435365c`）を実体取得して読んだ。**

| 区画 | 地図上の位置 | 造り手の記述 |
|---|---|---|
| **Les Hautes Chèvres** | 🔴 村の**西・上方**、Les Longues Violes の直上 | ✅ 「au-dessus du village de Cumières, à mi-côte supérieure, sur sol **argilo-calcaire**」「Nous y cultivons **la plus grande partie de nos parcelles**」／ 📄 旧記述では「Réputé pour la qualité de ses **Pinots**」 |
| **Les Longues Violes** | 🔴 Hautes Chèvres の直下・隣接 | ✅ 「La parcelle mythique … appartient à la famille Laval depuis plusieurs générations. Son sol est **vierge de toute application de pesticide de synthèse, d'herbicide, d'engrais chimique**, mes aïeux n'en ont jamais utilisé」 |
| **Les Chênes** | 🔴 村の**東**、Ay 街道と Hautvillers 街道の間、Hautvillers 修道院の下 | ✅ 「situé sur la partie Est du village … à mi-côteau exposée plein sud, **sous-sol de craie sous une mince couche de terre argilo-limoneuse**, culture bio depuis fort longtemps」 |

🔴 ✅ **Hautes Chèvres の統合史（造り手自身の記述）**: 「historiquement nous avions une parcelle de **3 ares en 1931**, aujourd'hui après plusieurs échanges et acquisitions, nous y avons **un peu plus d'un hectare composé de 17 parcelles contiguës**」。
→ 🔴 **1 ha 強／17 の連続区画。「単一区画（single vineyard）」ではなく「単一 lieu-dit（17 区画の集合）」である。** → §Staff Notes ⚠️④

🔴 **アッサンブラージュ用の Garennes は Cumières 外を含む** —— ✅ 「les terroirs de **Chambrecy, Damery, Cumières et Hautvillers**」。**Garennes は Premier Cru を名乗れない**（Chambrecy と Damery は premier cru コミューン一覧に無い）。

---

## Farming

### 🏛 認証 —— 日付で押さえる

| 項目 | 値 | 層 |
|---|---|---|
| 認証機関 | **Ecocert France** | 🏛 Agence Bio ／ ✅ 造り手（`FR-BIO-01` を明記） |
| EU 管理番号 | **`FR-BIO-01`** | 🏛 ／ ✅ |
| **`datePremierEngagement`** | 🔴 **`1995-03-15`** | 🏛 |
| 旧記録（numeroBio **149948** ／ SIRET `39962814800021`） | `etatCertification: ARRETEE` ／ **`dateArret: 2022-11-22`** ／ `dateEngagement: 1995-03-15` ／ `dateNotification: 2004-04-14` | 🏛 |
| 現記録（numeroBio **47891** ／ SIRET `88535717800015`） | `etatCertification: ENGAGEE` ／ `dateArret: null` ／ `dateSuspension: null` ／ `dateEngagement: 1995-03-15` ／ `dateNotification: 2022-11-22T16:42:51.643Z` | 🏛 |

🔴 **`CDX-76` / `CDX-90` の型どおり `ARRETEE` と `dateArret` が出た。だが本件では中断ではない。** 旧記録の `dateArret`（2022-11-22）と新記録の `dateNotification`（2022-11-22T16:42:51Z）が**同一日**であり、かつ**両記録とも `dateEngagement 1995-03-15` を保持している**。**2020-06-01 の法人形態変更（個人事業 → EARL）に伴う名義移管である。**
🔴 **したがって 2017 年収穫は `1995-03-15`（engagement）〜 `2022-11-22`（旧記録 arrêt）の窓の内側にある。** **2017 年産を「有機認証」と呼ぶことは、この層に照らして支持される。**

⚠️ 🔴 **ただし Agence Bio の 2 記録は SIRET と raison sociale が交差している。**
- numeroBio **47891** → SIRET `88535717800015`（🏛 INSEE では enseigne が **`EARL GEORGES LAVAL`**）に **`raisonSociale: "GEORGES LAVAL"`**
- numeroBio **149948** → SIRET `39962814800021`（🏛 INSEE では **`VINCENT LAVAL` 個人事業・2020-05-31 廃止**）に **`raisonSociale: "EARL GEORGES LAVAL"`**
→ 🔴 **2 つの登録簿で法人名が入れ替わっている。SIRET を主キーにして初めて気づく（`CDX-85` の運用が効いた事例）。** → §Canonical Conflict ⑤ / CODEX 候補

🏛 **現記録（47891）の生産区分・2026 年管理年度**: `Raisin de cuve` = C1/C2/EAC/CS/**AB** ／ `Vins de raisin` = **AB**/EAC ／ 活動 = `Production` + `Préparation` ／ `mixite: "Non"`（非混合経営＝全面積が有機）。
🏛 **旧記録（149948）の 2022 年管理年度**は `Vins mousseux, issus de raisin frais` に **AB** を持つ —— **発泡ワインとして有機認証されていた期間が登録簿上に残っている。**

### 🏛 HVE —— 不在（陽性対照つき）

🏛 **HVE 公式 annuaire（`annuaire-des-exploitations-hve-juin-2025.csv`、md5 `19eb9c2c48978f71f08eee0b1898e5ae`、実測 25 446 行）。**
🔴 **`D-2026-08-08-10` に従い `grep` は一切使っていない。** ファイルは UTF-8 でデコード失敗（`0xe9` at position 43）、**`latin-1` で明示デコードして Python で読んだ。**
🏛 **`LAVAL` を含む行 39 件。うち Georges Laval / Vincent Laval / EARL Georges Laval は 0 件。**
🏛 **陽性対照: 郵便番号 51 を含む行 1 981 件。うち commune が `CUMIERES` の行は 1 件（`EI VIVIER COLINE; ;51480;Grand Est;MARNE;CUMIERES;;;Viticulture;NON;06/05/2025`）。**→ **経路は生きており、キュミエールのデータは実在する。Laval が登録されていないのが実測である。**
→ 🔴 **HVE は有機（AB）とは別スキームであり、AB 認証者が HVE を取らないのは通常である。「HVE ではない」ことは欠格ではない。だが「HVE のワイン」と言ってはならない。**

### ✅ 栽培の実際

✅ **品種**: Pinot Noir・Pinot Meunier（黒）＋ Chardonnay（白）の 3 品種。
✅ **樹齢**: 「La moitié du vignoble a plus de trente ans et certaines vignes ont plus de **quatre-vingts ans**」（📄 2009 年時点の旧記述は「70 年以上」——**時間の経過と整合**）。
✅ **土壌**: 有機質堆肥（compost）による自然施肥のみ。「satisfaire **a minima** les besoins de la vigne」。耕起し、草生は刈り取りで管理。
✅ **防除**: 「préparations à base de **minéraux**, le moins possible」（📄 2009 年の旧記述は「cuivre et soufre essentiellement」＋植物・岩石粉・微量元素・生物殺虫剤）。
✅ **手作業**: taille / ébourgeonnage / épamprage / palissage / rognage / effeuillage / écœurage / vendanges をすべて手で行う。「rognages sont effectués à la main … pour éviter le tassement du sol」。
✅ **人員密度**: 「plus d'une personne par hectare」。
🔴 ✅ **近隣の農薬からの防衛が制度化されている** ——
  ✅ ① 隣人の畑 **約 30 アール**を自社の資材で自ら防除している（📄 2009 年から同一の記述）
  ✅ ② Hautes Chèvres での区画統合（3 ares → 17 区画 1 ha 超）
  ✅ ③ 🔴 **CIVC（Comité Champagne）の協力を得て、航空防除業者に対し有機区画から 15 m 以上離すよう働きかけた**
✅ **Vincent Laval は Association des Champagnes Biologiques（ACB）に参画。** ✅ 連絡先頁のフッタに「Membre de l'Association des Champagnes Biologiques」と `www.champagne-biologique.org`。
⚠️ **`champagne-biologique.org` は本 run で接続できなかった（HTTP 000・DNS/TLS いずれも応答なし）。ACB 側の名簿による裏取りはできていない。**

🔴 **ビオディナミ／デメターについて**: ✅📄🏛 **どの層にも一度も現れない。** canonical の 3 レコードだけが「Demeter certified」と書く。 → §Canonical Conflict ②

---

## Winemaking

### 🏛 法定の枠（AOC Champagne cahier des charges、2017 年収穫時に有効な版）

🏛 **典拠**: `Cahier des charges de l'AOC « Champagne »`、**décret n° 2010-1441 du 22 novembre 2010** を décret 2011-1326 / 2012-204 / 2013-1067 / **2014-1183** で改正、**BO AGRI 2014-10-16 公示**（md5 `91fdd8e941870ac3b0cbe3d3be2359a9`、26 頁）。
🔴 **`D-2026-08-08-03` / `CDX-92` の適用**: 本文冒頭で AOC 名を読んだ —— **`« Champagne »` 単独。他 AOC の束ね（bundle）ではない。** 本文中に出現する AOC 名は `Champagne` のみ。
⚠️ **別に取得した `PNOCDCAOC-Champagne-20190619.pdf`（28 頁、md5 `73501cc16856b42aece0d6e88252a6b1`）は 2019-06-18/19 の国家異議申立手続（PNO）の草案であって homologué された条文ではない。** 本書は **BO AGRI 2014 版**を典拠に用い、PNO 版は照合用にのみ保存した（Premier Cru コミューン一覧は両者一致）。

| 規定 | 値 | 本件への効き |
|---|---|---|
| 🔴 **`premier cru` 表示** | 🏛 「en vertu des usages locaux, loyaux et constants」、42 コミューン一覧に **`Cumières`** が明記 | 🔴 **OBP の `Premier Cru` は法定根拠を持つ**（ちなみに同一覧に `Villers-aux-Nœuds` = Brochet の村も在る） |
| 🔴 **lieu-dit 表示** | 🏛 「qu'il s'agisse du nom d'un **lieu-dit cadastré**」「que celui-ci figure sur la **déclaration de récolte**」「L'indication d'un lieu-dit n'est autorisée que si **tous** les raisins … proviennent du lieu-dit considéré」 | 🔴 **`Les Hautes Chèvres` を名乗るには当該 lieu-dit 100% でなければならない。地籍上の lieu-dit であることも要件** |
| 🔴 **blanc de noirs** | 🏛 「Les vins peuvent être blancs（issus de l'assemblage de raisins blancs et raisins noirs、issus seulement de raisins blancs [**blanc de blancs**]、ou **seulement de raisins noirs [blanc de noirs]**）」 | 🔴 **黒ブドウのみ。2021 年産 Hautes Chèvres（3 品種）は定義上 blanc de noirs ではない** |
| 搾汁率 | 🏛 **160 kg の葡萄から débourbé 果汁 102 L まで**。bourbes は 1〜4% | |
| 収量 | 🏛 **12 400 kg/ha**（rendement）※年ごとに省令で減じうる | ✅ 造り手の実測は 📄 2009 年 Hautes Chèvres で **30 hl/ha**、✅ 2021 年 Hautes Chèvres で **2 000 kg/ha** —— **法定上限の 1/6** |
| 成熟度 | 🏛 **果汁糖度 143 g/L 未満は「bonne maturité」と認められない** ／ 最低自然アルコール **9%** | ✅ 造り手の実測: 📄 2009 年 Hautes Chèvres `11,5%`、✅ 2021 年 Les Chênes `11% Alc/Vol.` |
| 🔴 **熟成** | 🏛 **tirage から最低 15 か月**（非 millésimé）／ 🔴 **millésimé は最低 36 か月** ／ **dégorgement は tirage から 12 か月未満では不可** | 🔴 **2017 年産 millésimé なら最速でも 2021 年頃の出荷。OBP の 2017 という millésime 表示は法的に矛盾しない** |
| millésimé の量的制限 | 🏛 **当該年の生産量の 80% 以下**でなければならない | |
| millésime の表示位置 | 🏛 **コルクとラベルの双方に表示され、請求書・同行書類にも記載される** | 🔴 **COLA が取れれば決着した論点（§Open Questions 1）** |

🏛 **ドザージュ区分（Règlement délégué (UE) 2019/33、附属書 III）**
- 🔴 **`brut nature` / `pas dosé` / `dosage zéro`: 残糖 3 g/L 未満、かつ **二次発酵後に糖を一切加えていない**もののみ**
- **`extra brut`: 0〜6 g/L**
- `brut`: 12 g/L 未満 ／ `demi-sec`: 32〜50 g/L
→ 🔴 **OBP の `Brut Nature` は EU 規則上の表示語である。アペラシオンではない。** → §Canonical Conflict ④

### ✅ 造り手の実際

| 工程 | 記述 | 層 |
|---|---|---|
| 収穫 | ✅ 手摘み。「vendangées à la main dans la bonne humeur par nos amis vendangeurs, **nourris, abreuvés et logés à domicile**」 | ✅ |
| 圧搾 | ✅ **伝統的シャンパーニュ式圧搾機 2 台（2 000 kg / 3 200 kg）** | ✅（📄 2009 年は「notre pressoir traditionnel champenois」＝ 1 台） |
| 発酵 | ✅ **デブルバージュ後、樽（fûts de chêne）で、蔵の低温下で自然に。補糖なし（sans chaptalisation）。自然酵母（📄「levures indigènes naturelles」）** | ✅📄 |
| 清澄 | ✅ **「clarification naturelle … sans aucun produit de décoloration, sans collage et sans filtration」** | ✅ |
| 🔴 **脱色（旧・現の相違）** | 🔴 📄 **2009 年の旧サイト: 「Nous décolorons nos jus avec des lies de Chardonnay, tradition disparue !」——シャルドネの澱で果汁を脱色していると明記** ／ ✅ **現行サイト: 「sans aucun produit de décoloration」** → ⚠️ **同一造り手の 2 時点が食い違う。どちらも消していない。** | 📄 vs ✅ |
| 樽の管理 | ✅ **収穫から瓶詰めまで毎週ウイヤージュ（ouillage）** | ✅ |
| アッサンブラージュ | ✅ **品種・lieu-dit ごとに別々に醸し、tirage の直前にアッサンブラージュする** | ✅ |
| 瓶内熟成 | ✅ **キュヴェにより 16〜100 か月シュール・リー** | ✅ |
| ルミュアージュ | ✅ **ピュピトルで約 30 日、手作業** | ✅ |
| ドザージュ | ✅ **Cumières / Les Chênes / Les Hautes Chèvres / Les Longues Violes = Brut Nature（sans sucre ajouté）／ Garennes Extra Brut = 1 g/L の**有機ブドウ糖**／ Garennes Demi-Sec = 40 g/L** | ✅ |
| MLF | ⚠️ **造り手はマロラクティック発酵について一言も書いていない。**canonical の「No MLF」は本書のどの層からも確認できない | ⚠️ |

---

## Style

✅ **造り手自身の言葉での像**:
- ✅ 「des grands vins de Champagne, **purs, complexes, de belle longueur minérale, reflets de leur terroir d'origine**」（📄 2009–2023 の定型句）
- ✅ Les Chênes 2021: 「**finesse, structure complexe, persistance minérale, saline**」
- ✅ Garennes: 「L'harmonie entre **matière, structure, fraîcheur, gourmandise**, est la signature de notre cuvée Garennes」
- ✅ 土壌の説明の中で 「La vigne puise ainsi les oligo-éléments essentiels à la **structure, la minéralité, la salinité, la finesse** du vin」

✅ **供出温度**: 現行 **12–14°C**、ワイングラスで（📄 2009 年の旧記述は **10–12°C**、「verres à vin（type INAO）、verres tulipes ou flûtes」）。⚠️ **造り手自身が上げている。現行値を採る。**
✅ **熟成**: 「Comme tout grand vin, le champagne Georges Laval peut se conserver plusieurs années en cave.」

⚠️ **第三者の官能評価は本書に一切採っていない。** ✅ 造り手の `revue-de-presse` 頁は現在 Facebook 埋め込みのみで本文を持たず（「Aucune publication Facebook récente à afficher」）、📄 過去の `revuedetail.php?id=*`（旧ドメイン、2009–2012）と `.fr` の記事 4 本（Gault & Millau No.70 2014/2015 冬号 ／ Le Point n°2203, 2014-12-04〜10 ／ Yannick Alléno による記事 ／ Gault-Millau 2008）は**存在が確認できるだけで、本文は第三者著作物である。引用していない。**

---

## Important Cuvées

### 🔴 Les Hautes Chèvres（OBP 該当行）

✅ **lieu-dit**: キュミエール村の上方、mi-côte supérieure、**粘土石灰質（argilo-calcaire）**。
✅ **面積**: 1 ha 強／**17 の連続区画**（1931 年には 3 アール）。「Nous y cultivons la plus grande partie de nos parcelles」——**ドメーヌ最大の畑**。
📄 **「Réputé pour la qualité de ses Pinots」**（2009–2024 の定型句）。
✅ **馬耕**: 📄 2014 年の専用頁「Le sol y est labouré à la charrue tractée par un **cheval ardennais**」——アルデンヌ馬による犂耕。

🔴 **millésime 別の一次記述（造り手の層のみ。網羅ではない）**

| millésime | セパージュ | 本数・熟成 | 層 |
|---|---|---|---|
| **2004** | ⚠️ 記述なし（旧サイトのキュヴェ一覧に名のみ） | — | 📄 |
| **2009** | **Pinot Noir 古木（1930 植樹）のみ** ／ 造り手が **`un très grand champagne Blanc de Noirs`** と明記 | **1 257 本**、収量 **30 hl/ha**、自然度数 **11,5%**、樽 10 か月、蔵で 4 年以上、**2014 年 6 月出荷** | 📄 |
| **2012** | **Pinot Meunier（1930–1959 植樹）** —— 「2009 が旧 Pinot Noir 古木による最後の millésime」 | 「Les bouteilles se reposent dans la cave et **n'en sortiront qu'en 2017**」 | 📄 |
| **2013** | **Pinot Meunier 古木（1930–1971 植樹）**、「très faible rendement」 | 「Les **480 premières bouteilles** ont patienté **50 mois sur lattes** avant leur dégorgement」 | 📄 |
| 🔴 **2014・2015・2016・2017** | 🔴 **造り手の層に記述が一切無い。** サイト本文が 2018-02 〜 2023-12 の間 2013 年産のまま凍結していた区間に相当する | — | ⚠️ |
| **2018** | **Meunier（1965・1967 植樹／台木 34EM・3309C）＋ Pinot Noir（1981 植樹／台木 SO4）** | **1 626 本**、2023 年 8 月出荷 | 📄 |
| **2021** | 🔴 **`provient des 3 cépages`（三品種）**、収量 **2 000 kg/ha** | **1 776 本**、**2025 年 3 月デゴルジュマン** | ✅ |

🔴 **OBP 行（2017・$960）について本書が言えること**
- 🔴 **millésime `2017` の Hautes Chèvres を、造り手の層は肯定も否定もしていない。** 存在しないとは書けない（凍結区間の観測欠落）。存在するとも書けない（一次記述が無い）。
- 🔴 **`BLANC DE NOIRS` は 2013 と 2018 の間なら整合的**（両側とも黒ブドウのみ）。ただし 2021 年産では偽になる。
- 🔴 **`Premier Cru` は 🏛 法定根拠あり**（Cumières は premier cru コミューン）。
- 🔴 **`Brut Nature` は ✅ 造り手が Hautes Chèvres について明示している**（「1 776 bouteilles de Hautes-Chèvres 2021 **Brut Nature**」／2013 年産・2018 年産も同様）。
- 🔴 **`Les Hauts Chèvres` の綴りは誤り。** 造り手・canonical とも `Les Hautes Chèvres`。

### ✅ Cumières Premier Cru（Brut Nature）

✅ **キュミエール村全体を映す基幹キュヴェ。3 品種。樽 8 か月（📄 旧記述は「douze à huit mois」）。無補糖。**
✅ **2025 年時点の実数: 2021 年産のジェロボアム 100 本・マグナム 980 本を 2025 年 3 月デゴルジュマン。2023 年収穫由来のボトル 10 420 本を 2026 年 1 月デゴルジュマン予定。**
📄 **2024 年時点: 「Quant aux bouteilles, l'année 2021 ne nous a pas permis d'en produire」——2021 年はボトル（750ml）を造れなかった。** 大瓶のみが存在する。
📄 **2009 年価格表（旧ドメイン PDF）**: Cumières Premier Cru Brut Nature のハーフ 21,00 € ／ ボトル 40,00 € ／ マグナム 84,00 € ／ ジェロボアム（**Brut**、Brut Nature ではない）200,00 € ／ **Cumières Premier Cru Rosé Brut Nature マグナム 110,00 €**。
📄 **同 PDF の署名**: 「**Depuis 1971, le Champagne Georges LAVAL est issu de l'Agriculture Biologique. Contrôlé et certifié par Ecocert Sas.**」

### ✅ Les Chênes（Blanc de Blancs, Brut Nature）

✅ **Chardonnay 100%。村の東、真南向き mi-côteau、薄い粘土シルト層の下は白亜。**
✅ **2021 年産: 「concentration extraordinaire」、自然度数 11% Alc/Vol.、樽 6 か月、マグナム 551 本のみ、2025 年 3 月デゴルジュマン予定。**
📄 **2019 年産: ボトル 1 727 本＋マグナム 30 本、2023 年 8 月出荷。**
📄 **2014 年産: 「séjournent trois ans et demi en cave sur lies」／「1776 bouteilles de Chênes ont été créées en 2014」。**
📄 **2002 年産: 1 776 本、2007 年 1 月出荷、自然度数 11,8%、樽 10 か月、蔵で最低 4 年。**
🔴 **造り手が言及した Les Chênes の millésime: 2002 / 2004 / 2008 / 2009 / 2014 / 2019 / 2021。**⚠️ **2017 と 2018 は一度も現れない**（canonical はこの 2 つを持つ・§Canonical Conflict ③）。
✅ **「Élaborée uniquement les années exceptionnelles」——例外的な年にしか造らない。**

### ✅ Les Longues Violes（Brut Nature）

✅ **「La parcelle mythique … appartient à la famille Laval depuis plusieurs générations」。**
✅ **Meunier のセレクション・マサル 1947 年植樹（台木 3309C）／ Pinot Noir 1964 年（41B）と 1984 年（SO4）。**
🔴 ✅ **「De 2003 à 2020, aucune fertilisation n'est apportée au sol … Ceci est unique en Champagne.」——18 年間無施肥。造り手自身が「シャンパーニュで唯一」と書いている（自己申告である）。**
✅ **2014 年産: 1 020 本、**9 年間シュール・ラット**、2024 年 3 月デゴルジュマン。**
📄 **2016 年産: 922 本、6 年超シュール・ラット、2023 年デゴルジュマン、2023 年 8 月出荷。**

### ✅ Garennes（Extra Brut / Demi-Sec）

✅ **唯一のアッサンブラージュ・キュヴェ。Meunier・Pinot Noir・Chardonnay、Chambrecy / Damery / Cumières / Hautvillers の 4 テロワール、2013〜2023 年のワイン、樹齢 1〜20 年の樽で熟成。**
✅ **ドザージュ: Extra Brut = 有機ブドウ糖 1 g/L ／ Demi-Sec = 40 g/L。**
✅ **2025 年 11 月に 9 340 本デゴルジュマン予定。**
📄 **2024 年時点: 2013〜2021 年のワイン、樽 1〜10 年、12 083 本、2023 年 8 月出荷。**
📄 **2018 年時点: 「la petite nouvelle du domaine」——2015 年 Chambrecy の Meunier に Cumières のリザーブワイン（2011・2013・2014）を合わせ、4 400 本。**
🔴 **Chambrecy と Damery は premier cru コミューンではないため、Garennes は Premier Cru を名乗れない。**

### 📄 過去に存在し、現在は無いキュヴェ

📄 **`Les Meuniers de la Butte` Brut Nature**（2009 年価格表に 150,00 € で掲載）。現行サイトに無い。
📄 **`Cumières Premier Cru Rosé` Brut Nature**（マグナム）——📄 2006 年出荷分は「rosé de macération 60% ＋ Chardonnay 6% ＋ Pinot Noir ＋ Cumières Rouge、2002・2003・2004 の 3 収穫から、ボトル 1 002 本・マグナム 55 本」。**現行サイトに無い。**
📄 **`Cumières Rouge`（Coteaux Champenois の静止赤）**——📄 「Pinot Meunier 古木（70 年）と Pinot Noir を clayette で選果、全房を足で踏み、自然酵母、10 日間のキュヴェゾン、樽 10 か月＋タンク 10 か月、無補糖・無清澄・無濾過。成熟が優れた年のみ」。**現行サイトに無い。**
→ ⚠️ **これらが廃止されたのか、単に頁から落ちただけかは判らない。**

---

## Staff Notes

### 芯 3 点

🔴 **① 1971 年は「認証」ではなく「決断」の年である。**
「1971 年から有機」は造り手自身が 📄 2009 年の価格表にも ✅ 現行サイトにも刷っている**事実の主張**である。しかし 🏛 Agence Bio 上の認証エンゲージメントは **1995-03-15**。**24 年のずれは嘘ではなく、シャンパーニュで有機認証の枠組みができる前から Georges Laval がそれをやっていた、という順序を表している。** きっかけは 📄 クストーのルポルタージュ —— 耕作の無い北極の氷から農薬が出る、という一報。「En 1971, le choix est courageux. Pendant des années, ils seront moins d'une dizaine en Champagne.」

🔴 **② この畑は「隣から守る」ことを設計に組み込んでいる。**
✅ 隣人の畑 30 アールを自費で防除する。✅ Hautes Chèvres では 1931 年の 3 アールを 17 区画 1 ha 超へ統合した。✅ CIVC を通じて航空防除を 15 m 以上離させた。**有機であることが、自分の区画の内側の話では済まないという認識が、3 つの具体的な手当てとして残っている。** Longues Violes については 2003–2020 の 18 年間、施肥そのものを止めている。

🔴 **③ 数字が小さく、そして造り手自身が数える。**
✅ Hautes Chèvres 2021 = **1 776 本**。✅ Les Chênes 2021 = **マグナム 551 本のみ**。✅ Longues Violes 2014 = **1 020 本、9 年シュール・ラット**。📄 Hautes Chèvres 2013 = **最初の 480 本、50 か月シュール・ラット**。📄 Cumières 2021 = **ボトルは造れず、ジェロボアム 100 本とマグナム 980 本だけ**。**造り手はキュヴェごとに瓶数とデゴルジュマン月を書く。ゲストに出せる数字はここにしかない。** 収量も法定 12 400 kg/ha に対し ✅ 2 000 kg/ha（2021 Hautes Chèvres）。

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ **① 「ビオディナミ」「デメター認証」と言ってはならない。**
🏛 Agence Bio の認証は **Ecocert France / FR-BIO-01 / AB**。✅ 造り手はビオディナミともデメターとも一度も書いていない。**canonical の 3 レコードが「Biodynamic farming (Demeter certified)」と書いているが、本書のどの層からも裏が取れない。** → §Canonical Conflict ②

⚠️ **② 「2017 年のオート・シェーヴルは○○である」と語ってはならない。**
🔴 **造り手の層に 2017 年の Hautes Chèvres の記述は無い。** 春霜で減収した、Pinot Noir 60%／Meunier 40% である、3 年以上シュール・リーである —— **canonical はこれらを書いているが、どれも一次層に無い。** 🏛 TTB COLA が取れていれば決着したが、本 run では CAPTCHA で止まった。**ゲストに millésime の内容を聞かれたら「造り手が公表している他年の情報」として 2013／2018／2021 を話し、2017 については在庫の実物ラベルを見るのが正しい。**

⚠️ **③ 「1971 年から認証有機」と言ってはならない。**
認証は 🏛 **1995-03-15** から。1971 年は**実践の開始**。**この 2 つを 1 つの文にまとめない。**

⚠️ **④ 「単一畑（single vineyard）」と言い切ってはならない。**
✅ Les Hautes Chèvres は **17 区画の集合で 1 ha 強**。**単一 lieu-dit ではあるが単一区画ではない。** 🏛 cahier des charges の lieu-dit 表示規定は「当該 lieu-dit 100%」を求めるが、区画数は問わない。

⚠️ **⑤ 「オート・シェーヴル＝ブラン・ド・ノワール」と一般化してはならない。**
✅ **2021 年産は 3 品種**（Chardonnay を含む）。2009／2012／2013／2018 は黒ブドウのみ。**millésime に紐づけずに言うと誤りになる。**

⚠️ **⑥ 「RM（récoltant-manipulant）である」と断定してはならない。**
🔴 **RM 番号を本 run では回収できていない**（COLA は CAPTCHA、造り手サイトの画像はラベル写真ではなくピクトグラム、🏢 Comité Champagne の annuaire には Laval が無い）。**実態としては自作自醸の grower だが、ラベル上の小活字（RM/NM/RC）の実物確認はできていない。** → §Open Questions 3

⚠️ **⑦ ドザージュを「ゼロ」と数値で言い切る前に、キュヴェを確かめること。**
✅ Brut Nature は Cumières / Les Chênes / Les Hautes Chèvres / Les Longues Violes。✅ **Garennes は Extra Brut で 1 g/L、Demi-Sec は 40 g/L。** 🏛 EU 規則上 `brut nature` は「3 g/L 未満**かつ**二次発酵後の加糖なし」であって「0 g/L」の意味ではない。

⚠️ **⑧ 面積・年産本数を単一の数字で言ってはならない。**
✅ 造り手サイトの 2 頁が **2.5 ha / 9 000 本** と **3.5 ha / 20 000 本** で食い違う。**どちらか一方を選んで言わない。**

⚠️ **⑨ 「無清澄・無濾過・無脱色」を全期間に遡らせてはならない。**
✅ 現行サイトは「sans aucun produit de décoloration」だが、📄 2009 年の旧サイトは **「Nous décolorons nos jus avec des lies de Chardonnay」** と書いていた。**古い在庫について現行の記述を当てはめない。**

⚠️ **⑩ 第三者の評点・評言を出さない。** 本書は第三者の官能評価を一切採っていない。

---

## Akio's Insight

🖋 *（Akio 専用。空欄のまま。）*

---

## Canonical Conflict

🔴 **本節は escalation のみである。canonical・`REGISTER.md`・`mapping.json`・`shells.json` を一切書き換えていない。**

### ① 🔴🔴 1 文字の綴り差による matcher 偽陰性 —— `CDX-87` の鏡像

- 🔍 OBP `obp-beverage-2026-08:ff6a27c59a`: `match_state: unresolved` / `cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence: 0.0`。
- 🔍 canonical `laval-les-hautes-chevres-2017` は **producer / vintage(2017) / rank(1er Cru) / dosage(Brut Nature) / color(Blanc de Noirs) がすべて一致する**。
- 🔍 差は `Les Haut**s** Chèvres`（OBP）対 `Les Haut**es** Chèvres`（canonical・造り手）の 1 文字のみ。
- 🔍 **陽性対照**: 同一節・同一書式の `obp-beverage-2026-08:d48ec39f6f`（Brochet `Les Hauts Meuniers`）は同じ「ラベル語の完全包含（一意）」ルールで `confidence 0.9` に通っている。**規則は生きている。**
- 🔴 **問題は失敗の仕方である。** `vintage_state` まで `unresolved` に落ちており（canonical は 2017 を実際に持つ）、**near-miss の痕跡が evidence に一切残らない**。`_collision_risk: LOW` は実測で正しいが、この失敗の検出には寄与しない。
- 🔴 **`CDX-87` は「曖昧一致に `exact` を刻む」偽陽性。本件は「ほぼ完全一致を `0.0` に落として無言で捨てる」偽陰性。同じ比較器の両端である。**
- **escalate**: 綴り距離 1〜2 の候補を `near_miss` として evidence に残す規則が要るか。

### ② 🔴🔴 canonical の「Demeter certified / ビオディナミ」は本書のどの層からも裏が取れない

- 🔍 canonical `laval-les-chenes-2018` / `laval-les-chenes-2017` の `winemaking`: **「ビオディナミ農法（デメター認証）」/「Biodynamic farming (Demeter certified)」**。`laval-les-hautes-chevres-2017` の `terroir`/`tags` も **「バイオダイナミック農法」/「Biodynamic」**。
- 🏛 Agence Bio（SIRET 2 件・numeroBio 47891 / 149948）: 認証機関は **Ecocert France / FR-BIO-01**、区分 **AB**。**Demeter への言及なし。**
- ✅ 造り手サイト全 12 頁・📄 旧ドメイン 4 頁・📄 2009 年価格表 PDF: **「biodynamie」「Demeter」の語が 1 度も出現しない。** 常に「agriculture biologique」「culture biologique」「Ecocert」。
- **escalate**: canonical 3 件の biodynamic/Demeter 記述の典拠開示。

### ③ 🔴 canonical の `Les Chênes` 2017 / 2018 は造り手の層に現れない

- 🔍 canonical: `laval-les-chenes-2017`（`aging: "4+ years sur lie"`）・`laval-les-chenes-2018`（`aging: "3+ years sur lie"`）。
- ✅📄 造り手が Les Chênes について明示した millésime: **2002 / 2004 / 2008 / 2009 / 2014 / 2019 / 2021**。**2017・2018 は 0 回。**
- ✅ 造り手は「Élaborée uniquement les années exceptionnelles」と書いており、**毎年造るキュヴェではない**。
- ⚠️ ただし §Important Cuvées のとおり造り手サイトには 2014–2017 の観測欠落がある。**不在の証明ではない。**
- **escalate**: canonical の 2 件は OBP 行に紐づいていない（OBP に Les Chênes 行は無い）。典拠不明のまま canonical に居ることの是非。

### ④ 🔴 `_parts.appellation_display` にドザージュ区分が入る（スパークリング行の構造的欠落）

- 🔍 該当 3 行すべて: `_parts.appellation = ""`、`_parts.appellation_display ∈ {"Brut Nature","Extra Brut"}`、`_parts.style` に同一文字列の小文字版。
- 🏛 `Brut Nature` / `Extra Brut` は Règlement délégué (UE) 2019/33 附属書 III の**残糖表示語**。3 本の AOC はいずれも `Champagne`。
- 🔍 **陽性対照（局在の証明）**: 同じ原文行から生成された shell `rs:pro:82759b311724cb50` は `classification_text: "Premier Cru Brut Nature"` を正しく分類語として保持する。**欠落は OBP intake の `_parts` 正規化器に限局する。**
- 🔴 **`CDX-89`（アペラシオンがキュヴェ欄に入る）とは別事象。** `CDX-89` は 2 つの実在値の取り違え。本件は **`appellation` が空のまま `appellation_display` が `style` の複写になる**という、スパークリング行に固有の設計欠落。
- **escalate**: `appellation_display` が空でよいのか、`Champagne` を入れるべきか、フィールドを分けるべきか。

### ⑤ 🔴 Agence Bio と INSEE で SIRET ↔ 法人名が交差している

| numeroBio | SIRET | Agence Bio の `raisonSociale` | 🏛 INSEE 上の実体 |
|---|---|---|---|
| **47891** | `88535717800015` | `GEORGES LAVAL` | **enseigne `EARL GEORGES LAVAL`**（SIREN 885357178・2020-06-01 設立・現存） |
| **149948** | `39962814800021` | **`EARL GEORGES LAVAL`** | `VINCENT LAVAL` 個人事業（SIREN 399628148・**2020-05-31 廃止**） |

- 🔴 **名前で照合すると「EARL Georges Laval」が廃止済み SIRET に紐づいて見える。** SIRET を主キーにして初めて向きが判る（`CDX-85` の運用が実際に効いた事例）。
- **escalate**: 登録簿間の法人名不整合を Research Layer 側でどう記録するか。

### ⑥ 🔴🔴 Archive probe の同姓罠 —— `champagne-brochet.com` は Emmanuel Brochet ではない

- 📄 `champagne-brochet.com`: 312 URL / 2010–2025 / キュヴェ別技術 FT PDF 20 本。**probe の数値だけ見れば最良である。**
- 🔴 掲載キュヴェは `Dizygotes` `Héritage` `Signature` `Éphémère` `Coteaux` `Ratafia` `hbh-1er-cru-2008` `adele-millesime-2013` —— **Brochet-Hervieux（Écueil）**のもの。Emmanuel Brochet（Villers-aux-Nœuds）のキュヴェは 1 つも無い。
- 🔴 **Emmanuel Brochet 本人のドメイン `emmanuelbrochet.com` は 3 URL（2011-01 の 1 日、Flash スプラッシュのみ）。**
- 🔴 **probe を「ドメイン名に生産者名が含まれるか」で組むと、姓が一致するだけの別法人を最良候補として返す。** `CDX-93`（捏造ドメイン）とは別で、こちらは**実在する別人の実在サイト**。
- **escalate**: Step-0 probe に「キュヴェ名による帰属確認」を必須化するか。

### ⑦ 🔍 matcher は生産者を解決している

- 🔍 `research/out/t-01/mapping.json` の `source_line_no 366`: `resolved_to: "research_shell"` / `canonical: {"producer": "producer:georges-laval"}`。
- 🔍 shell 2 段（`rs:pro:82759b311724cb50` product ／ `rs:rel:d006ceb98382fce3` release）とも `canonical.producer_id` を持つ。**producer 段の shell は本 run で見つからなかった**（`shells.json` 内の `Laval` 出現は 2 回のみ）。
- **escalate**: producer 段 shell の有無（Jamet では 3 段あった）。

---

## Sources

### ✅ 造り手署名層 —— 真正性ゲート（`D-2026-08-05-09` / `CDX-93`）

🔴 **Batch 22 は `ulysse-colin.com` という 1 文字違いの AI 捏造サイトを掴んだ。薄い造り手ほど汚染された検索空間にいる。本件は硬い識別子 4 つの収束で通した。**

| 識別子 | ✅ サイト側 | 🏛 登記側 | 一致 |
|---|---|---|---|
| **住所** | `16, ruelle du Carrefour / 51480 CUMIERES`（mentions légales・contact 両頁） | `16 RUELLE DU CARREFOUR 51480 CUMIERES`（SIRET `88535717800015` siège／SIRET `30470359800017`／SIRET `39962814800021` すべて同一） | ✅ **完全一致** |
| **人名** | `Vincent Laval`（`vincent-laval-vigneron/` 頁の署名）／ 創業者 `Georges Laval` | Gérant `LAVAL VINCENT JEAN-MARIE`（1969 生）／ 旧個人事業 dirigeant `LAVAL GEORGES` | ✅ **一致** |
| **有機認証** | `Ecocert (FR-BIO-01)` を本文に明記 | Agence Bio: `Ecocert France` / `FR-BIO-01` / numeroBio 47891 | ✅ **一致** |
| **ホスティング** | mentions légales: `Hébergeur : OVH, 2 rue Kellermann, 59100 ROUBAIX` | RDAP: technical contact `OVH5-FRNIC`、NS `dns106.ovh.net`／A レコード `213.186.33.82`（OVH） | ✅ **一致** |
| **ドメイン年齢** | — | 🏛 RDAP: `.fr` **2013-11-18**（Archive 初出 2014-01 と整合）／ `.com` **2006-04-11**（Archive 初出 2008-05 と整合） | ✅ **整合** |
| **メールドメイン** | `champagne@georgeslaval.com`（現行 `.fr` サイト上）／ 📄 2009 年価格表 PDF にも同一アドレス | `.com` は 2028-04-11 まで登録継続 | ✅ **17 年の連続性** |

🔍 **解析 ID / favicon の横断再利用チェック**: 全 12 頁が **`UA-47679808-1` 単一プロパティ**。他法人との共有は本 run では観測されず。favicon は `wp-content/uploads/2014/01/GeorgesLaval-CumieresPremierCru*.png`（自ドメイン上の自製画像・md5 `377135f3cc659794f199d11a3341731e`）で、汎用テンプレート由来ではない。⚠️ `/favicon.ico` 直接は 302 で空。
🔴 **制作者の署名も残っている**: mentions légales に `Conception : Emmanuel LARRAT (module-etrange.com)` / `Création graphique : Emmanuelle BOUSSEL` ＋ 固定電話。**AI 生成サイトはこの種の第三者個人名と電話番号を刷らない。**
→ 🔴 **真正性ゲート: 通過。**

### 取得したもの

| 層 | ソース | 検証 |
|---|---|---|
| ✅ | `http://georgeslaval.fr/` 全 12 頁（home / les-cuvees-biologiques-2 / vigne-biologique / vincent-laval-vigneron / mentions-legales / contact / importateurs / revue-de-presse / degustation / hautes-chevres-2009 / category 頁 / 1971 頁） | HTTP 200 ×12 |
| ✅ | `sitemap_index.xml` + post/page/category/attachment sitemap（全 URL を列挙。サイト実体は post 10・page 11・category 8・attachment 53） | **列挙による網羅（推測なし）** |
| ✅ | 区画地図 `Map-Lieux-dits-Cumières-Champagne-Georges-Laval.png` | 760×637 PNG / md5 `28558f102fbb83b29f1ad5cb2435365c` |
| ✅ | キュヴェ意匠 2 枚 | 170×172 PNG / md5 `377135f3cc659794f199d11a3341731e`・`a135eec4a4d17f44c19680047202bb83`（**互いに異なる。replay なし**） |
| 📄 | `georgeslaval.fr/les-cuvees-biologiques-2/` の 12 キャプチャ（2018-02-24 / 2019-04-09 / 2019-12-09 / 2020-09-06 / 2021-01-19 / 2021-07-27 / 2022-01-18 / 2022-08-17 / 2023-02-03 / 2023-06-10 / 2023-12-01 / 2024-05-24） | **12 個の md5 すべて相異** → Archive 側の replay なし（`CDX-86` 型の陽性対照） |
| 📄 | 旧ドメイン `georgeslaval.com` の `pages/cuvees.php`・`vignes.php`・`esprit.php`・`contact.php`（2009 年キャプチャ） | md5 4 種相異 |
| 📄 | 旧ドメイン PDF 3 本: `ChampagneGeorgesLaval.pdf`（2009 年価格表・md5 `01e323061802a6a80cfbbc8f5dc63e85`）／ `CertificatEcocert2008-2009.pdf`（md5 `d8567abd2204fba64341316c46ac4ab4`・⚠️ テキスト層なし）／ `vignes_biologique_ouvertes 2008.pdf`（🏢 AIVABC 広報・md5 `ba43f44c451b17d381a87dd5126ee890`） | `file` で PDF 検証 |
| 🏛 | INSEE/RNE `recherche-entreprises.api.gouv.fr`: SIREN `885357178`・`304703598`・`399628148` を**個別 SIREN 照会**、加えて `q=LAVAL&code_postal=51480` を 2 頁列挙（35 件） | 🔴 **`CDX-95` に従い NAF での一次スクリーニングを行っていない**（行っていれば `01.1G` の旧法人 2 件を落としていた） |
| 🏛 | Agence Bio opendata: **`?siret=` で 2 件**（`88535717800015`・`39962814800021`）。`CDX-85` に従い名前照会は主経路にしていない | `nbTotal: 1` ×2 |
| 🏛 | HVE annuaire CSV（2025-06-01 版、25 446 行、md5 `19eb9c2c48978f71f08eee0b1898e5ae`） | 🔴 **`grep` 不使用。`latin-1` 明示デコードで Python 読み。**陽性対照: CUMIERES 行 1 件実在 |
| 🏛 | BO AGRI `Cahier des charges AOC « Champagne »`（décret 2010-1441 ほか、BO AGRI 2014-10-16、26 頁、md5 `91fdd8e941870ac3b0cbe3d3be2359a9`） | 🔴 **本文で AOC 名を読んだ = `Champagne` 単独。bundle ではない**（`D-2026-08-08-03`/`CDX-92`） |
| 🏛 | INAO `PNOCDCAOC-Champagne-20190619.pdf`（28 頁、md5 `73501cc16856b42aece0d6e88252a6b1`） | ⚠️ **homologué 版ではなく 2019 年 PNO 草案**。照合用にのみ保存 |
| 🏛 | Règlement délégué (UE) 2019/33、附属書 III（EUR-Lex CELEX:32019R0033） | ドザージュ表示語の法定定義 |
| 🏢 | Comité Champagne `champagne.fr`: `sitemap.xml` を 8 頁分取得し **4 962 URL を列挙**、うち `annuaire-caves-champagne/` **540 件を全数列挙** | 下記 |

### 🏢 Comité Champagne —— 不在（ただし絶対値としては読めない）

🏢 **`champagne.fr` の annuaire を 540 件全数列挙した。`laval` を含むのは `champagne-laval-louis` と `champagne-michel-laval` の 2 件（🏛 INSEE で `CHAMPAGNE MICHEL LAVAL` SIREN 522447457 は Boursault 所在。別法人）。Georges Laval は無い。**
🔴 **陽性対照が二重に効いた** —— `champagne-tarlant`・`champagne-bollinger`・`champagne-james-geoffroy` は在る（**経路は生きている**）。**一方で Bérêche / Vilmart / Egly-Ouriet も同じく不在である。**
→ 🔴 **この annuaire は「訪問可能なカーヴ」のオプトイン名簿であり、生産者の網羅登録簿ではない。不在は生産者身分について何も言わない。RM 番号もここからは取れない。**
🏛 **`champagne.fr/robots.txt` は `Disallow: /core/`・`/profiles/` のみ。sitemap の取得は許容範囲。**

### ⚠️ 取得できなかったもの／意図的に取得しなかった URL

| URL / 経路 | 理由 | 失ったもの（測定値） |
|---|---|---|
| 🏛 `ttbonline.gov/colasonline/publicSearchColasBasic.do` | **F5/TSPD challenge（`bobcmn`）**。`CDX-46`/`D-2026-08-08-02` に従い 1 回で停止 | ↓ |
| 🏛 `ttbonline.gov/colasonline/publicSearchColasAdvanced.do` | **challenge。support ID `5964387807088978411`** | ↓ |
| 🏛 `ttbonline.gov/colasonline/publicFormDisplay.do` | **challenge ＋ CAPTCHA 画像（"This question is for testing whether you are a human visitor"）。support ID `5964387807083496136`。CAPTCHA は突破しない** | 🔴 **① 2017 年 Hautes Chèvres の実在可否 ② ラベル実印字文字列 ③ RM 番号。**COLA は本件で唯一 ③ を返しうる経路だった** |
| 🚫 Wikipedia（検索結果に現れた場合） | **方針により全面禁止。開いていない** | — |
| ⚠️ `champagne-biologique.org`（ACB） | **HTTP 000 / 接続不可**（robots による拒否ではない） | ACB 会員名簿による裏取り |
| ⚠️ `facebook.com/ChampagneGeorgesLaval` | **造り手が自ドメインから誘導しているが、造り手ドメインではない。`✅` 層に入らない。取得していない** | 直近の出荷情報・millésime 告知の可能性 |
| ⚠️ 輸入業者 33 社の商品頁（✅ `importateurs/` 頁に列挙。米国は Transatlantic Bubbles / Perman Wines / One World Imports / Caveau Selections / Beaune Imports / Potomac Selections の 6 社） | **輸入業者は造り手署名層でも機関発行者でもない。方針（official sources only）により本文の典拠にしていない** | 2017 年の実在を示しうる商業情報 |
| ⚠️ 📄 旧ドメインの `revuedetail.php?id=*`（15 件）・`.fr` の press 記事 4 本 | **第三者著作物。存在のみ記録し、本文を引用していない** | 第三者評言 |

### 🔴 `CDX-45`（ToS vs robots）—— 本件では発生していない

🔴 **`georgeslaval.fr` の `robots.txt` は Yoast 既定の `User-agent: * / Disallow:`（空 = 全許可）＋ sitemap 宣言のみ。`Disallow` 行は 1 本も無い。**
🔴 **サイト全 11 page ＋ 10 post を列挙したが、CGU / Conditions générales / Terms of Service に相当する頁は存在しない。** mentions légales の唯一の制限文言は **「Les photos et dessins du site ne sont pas libres de droit.」**（画像の著作権主張）であり、**自動取得やデータマイニングを禁じる条項ではない。**
→ 🔴 **`CDX-45` の判断は本件では不要だった。robots・ToS とも取得を妨げていない。したがって「ToS が複製を禁じるとき 📄 Archive 層を使ってよいか」という派生問題も本件では発生しない。**
⚠️ **ただし本書は造り手の画像 3 枚（区画地図・意匠 2 枚）を実体取得している。「libres de droit ではない」の宣言に照らし、`_sources/` へのキャッシュに留め、公開物への転載は行っていない。**

---

## Confidence

```
reached_70: YES
estimated_completeness: 79%
confidence: Medium
```

| セクション | 完成度 | 根拠 |
|---|---|---|
| Identity | **95%** | 🏛 3 法人・3 SIRET・役員・TVA・座標・RDAP ×2 まで確定。2017 年収穫が旧法人（SIREN 399628148）の下であることまで確定 |
| Overview | **85%** | ✅ 一次記述で構成。⚠️ 面積・年産が造り手内部で矛盾 |
| History | **90%** | 🏛 登記日付・🏛 認証日付・📄 Archive タイムスタンプで年表が固定。1694 年のみ自己申告 |
| Location | **90%** | ✅ 造り手自身の lieux-dits 地図を実体取得。3 区画の位置・土壌・面積・統合史まで |
| Farming | **90%** | 🏛 Agence Bio の全フィールド（engagement / arrêt / 生産区分 / 管理年度）＋ 🏛 HVE 不在を陽性対照つきで証明 |
| Winemaking | **85%** | 🏛 法定枠（AOC 2014 年版＋EU 2019/33）と ✅ 実務の双方。⚠️ MLF が不明、⚠️ 脱色の記述が新旧で矛盾 |
| Style | **60%** | ✅ 造り手の自己記述のみ。第三者官能評価を採らない方針のため上限が低い |
| Important Cuvées | **75%** | ✅📄 5 キュヴェ＋廃止 3 キュヴェを瓶数・デゴルジュマン月つきで。🔴 **ただし OBP の 2017 だけが空白** |
| Staff Notes | **95%** | 芯 3 点＋must-not-say 10 項。すべて層に紐づく |
| Canonical Conflict | **95%** | 7 件を escalate。うち ①②④⑥ は新規の CODEX 候補 |
| Sources | **90%** | 真正性ゲート 6 識別子で通過。COLA の欠損を測定値つきで開示 |
| **総合** | 🔴 **79%** | **bar 超（70%）。上限を切っているのは (a) 🏛 COLA が CAPTCHA で 3 アクションとも止まり 2017 年の実在・ラベル実印字・RM 番号を取れなかったこと、(b) 造り手サイトが 2018-02〜2023-12 の約 6 年間凍結しており 2014–2017 が観測欠落であること、(c) 第三者官能評価を方針上採らないこと。**(a) と (b) はいずれも**証明された不在ではなく観測の不在**であり、そう明記した** |

---

## Open Questions

1. 🔴🔴 **`Les Hautes Chèvres 2017` は実在したか。** 造り手の層は 2013 と 2018 を持ち、2014–2017 は観測欠落（サイト凍結）。🏛 COLA が唯一決着させうる経路だが本 run では CAPTCHA。**在庫実物のラベル 1 本で終わる問いでもある。**
2. 🔴 **2017 年産（もし在るなら）のセパージュ・収量・デゴルジュマン月・瓶数。** 造り手は他の全 millésime についてこれらを公表している。**2017 だけが無い。**
3. 🔴 **RM 番号（ラベル小活字の `RM`/`NM`/`RC` ＋ 6 桁）。** Batch 22 が Ulysse Collin で失ったのと同じもの。経路は (a) COLA ラベル画像、(b) 実物ボトル、(c) 輸入業者の裏ラベル画像（方針上不採用）。
4. ⚠️ **栽培面積と年産本数。** ✅ サイト内で 2.5 ha / 9 000 本 と 3.5 ha / 20 000 本 が併存。**造り手に聞く以外の解決路が見えない。**
5. ⚠️ **マロラクティック発酵の可否。** 造り手が一言も書いていない。canonical は「No MLF」と書く（典拠不明）。
6. ⚠️ **脱色（シャルドネの澱による）を現在も行っているか。** 📄 2009 年は「行う」、✅ 現行は「一切の脱色剤を使わない」。**「澱による脱色」は「脱色剤」ではないので、両立しうる。判定していない。**
7. ⚠️ **Emmanuel Brochet の一次発信は本当に存在しないのか。** 本 probe は 7 ドメインを叩いて `emmanuelbrochet.com` の 3 URL（2011 年・Flash）しか得ていない。**Instagram 等のプラットフォーム上に一次発信がある可能性は排除できていない。** Brochet の 2 行（`d48ec39f6f` / `2855601a67`）は未着手のまま残る。
8. ⚠️ **Ecocert 証明書 PDF（📄 2008-2009 年版）の証明書番号と有効期間。** スキャン画像でテキスト層なし。OCR していない。
9. ⚠️ **`Les Meuniers de la Butte` / `Cumières Premier Cru Rosé` / `Cumières Rouge` は廃止されたのか、頁から落ちただけか。** 📄 2009 年には存在、✅ 現行サイトに無い。
10. ⚠️ **ACB（Association des Champagnes Biologiques）会員名簿。** `champagne-biologique.org` が本 run で接続不可。✅ 造り手の自己申告のみ。
