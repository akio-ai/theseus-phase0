# Château La Conseillante

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer` が La Conseillante に当たるレコードは 0 件である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`www.la-conseillante.com`。真正性は §Sources で 2 経路検証済み）
> `📄` **同一ドメインの旧サイトを Internet Archive から復元したもの**（本 run では **使用していない**。`✅` で足りたため）
> `🏛` **公的登録・法令・認証機関**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Pomerol cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ ODG = Syndicat Viticole de Pomerol ／ FGVB の ODG 一覧）
> `🏢` 親会社・機関発行者（**本件では該当なし。La Conseillante に親会社は存在しない** → §Identity）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:4988b06278` ＝ inventory line 1042）
>
> ---
>
> 🔴 **① canonical 上の形は Rieussec と同型 —— 「どこにも無い（absent everywhere）」である。ただし collision の中身が違う。**
> 🔍 **canonical 928 件を全文走査した。`conseillante` に当たるのは 3 件で、いずれも `producer == "Bordeaux"` の `bordeaux-vintage-<年>-guide` レコードである（1964 / 1970 / 1981）。**
> 🔴 **当たっているフィールドは 3 件とも `obp_note` / `obp_note_en` —— 第三者評言の散文本文である。`subregion` ではない。**
> 🔴 **すなわち canonical は La Conseillante を「名前としては 3 度書いている」が「生産者としては 1 度も持っていない」。hit ではなく collision である。**
> 🔴 **matcher 側も空である。`research/out/t-01/mapping.json` で非空 `canonical` を持つ 434 行が参照する `producer:` id は 112 種あり、その中に La Conseillante は無い。line 1042 の `canonical` は `{}` である。**
> 🔍 **shell は 3 段（producer / product / release）立っているが 3 者とも `canonical: {}`。**
> → 🔴 **Batch 21 の Rieussec と**同一の形**（absent everywhere）であり、William Fèvre 型（matcher 側に producer id があり canonical に対応物が無い）とは別である。**
>
> 🔴 **② `_parts.label = null` は `absent` である。ラベル 2 枚で決着した。**
> 🔴 **ラベル・テンプレート対照（本 Batch の既定テスト）を最初に実施した。造り手自身が配布しているボトル画像 2 枚（✅ `LA_CONSEILLANTE-scaled.jpg` / `LA_CONSEILLANTE_DUO-scaled.jpg`、いずれも実体取得・実際に読んだ）は、**同一の 6 スロット書式**である:**
> 🔴 **グラン・ヴァン: `CHATEAU` → `LA CONSEILLANTE` → `N` モノグラム紋章 → `POMEROL` → `HÉRITIERS LOUIS NICOLAS` → `PROPRIÉTAIRES DEPUIS 1871`**
> 🔴 **セカンド: `Duo`（紫の筆記体）→ `DE CONSEILLANTE` → 同じ `N` 紋章 → `POMEROL` → `HÉRITIERS LOUIS NICOLAS` → `PROPRIÉTAIRES DEPUIS 1871`**
> 🔴 **どちらにも**キュヴェ行が無い**。このシャトーはワインを「別のラベル名」で分けており、「同じラベルにキュヴェ名を足す」方式を設計上採っていない。→ `absent`。**
> 🔍 **メニュー側の対照も取れている。`FRANCE | RED > BORDEAUX` 節は **60 行あり、60 行すべてが `product_name == ""`** である（Cheval Blanc / Clinet / Cos d'Estournel / Evangile / Figeac / Giscours / Haut-Brion / La Conseillante / Lafite / Latour / Margaux / Mouton / Palmer）。**
> 🔍 **転記経路の陽性対照も取れている。同じ文書の直前直後の節はキュヴェを現に運んでいる —— Sylvain Cathiard `Aux Thorey`（1002）、Simon Bize `Les Talmettes`（995）、Ganevat `Les Grands Teppes`（1098）、Beaurenard `Le Boisrenard`（1103）。運べるのに運ばなかったのではなく、**運ぶものが無かった**。**
>
> 🔴🔴 **③ `producer_carried`（Batch 21 が Rieussec で命名した未採番の形）が、本件で**最強の形**で成立している。**
> 🔴 **Rieussec では「セカンドも同じ AOC なので排除できない」までだった。本件はそれを一段超える —— **造り手自身の 2017 年テクニカルシートが、グラン・ヴァンとセカンドで同一のフッターを刷っている**。**
> ✅ **`Technical-data-La-Conseillante-2017.pdf` のフッター = `Château La Conseillante ／ Héritiers Louis Nicolas ／ Pomerol`**
> ✅ **`Technical-data-Duo-de-Conseillante-2017.pdf` のフッター = `Château La Conseillante ／ Héritiers Louis Nicolas ／ Pomerol`（**完全に同一**）**
> 🔴 **さらに 2 枚は、面積・所有者・支配人・ディレクター・土壌・植栽比率・平均樹齢・収穫日（メルロ 05/09–22/09、カベルネ・フラン 29/09）・醸造工程・2017 年の霜の記述まで**同文**である。違うのは樽の内訳と最終の分析値だけである。**
> → 🔴 **`La Conseillante` + `Pomerol` + `2017` という OBP の 3 つ組は、**造り手の公式文書のレベルで**グラン・ヴァンと `Duo` のどちらとも整合する。`label` を `absent` と正しく分類してもこの曖昧さは残る。** → §Canonical Conflict ③
>
> 🔴🔴 **④ 認証の温度差 —— ただし Rieussec と符号が逆で、より危険である。**
> 🏛 **Agence Bio: `numeroBio 133614` / Ecocert France / **`etatCertification: ARRETEE`** / `dateEngagement 2017-08-01` / **`dateArret 2018-08-11`**。**
> 🔴 **すなわちこの生産者は 2017 年 8 月 1 日に有機に**参入し**、2018 年 8 月 11 日に**やめた**。2017 年の収穫（9 月 5–29 日）は、この 1 年余りの期間の**内側**にある。**
> 🔴 **だからといって「2017 は有機」では断じてない —— 転換 1 年目（C1）の年であり、AB 表示は法的に不可能で、しかも転換は完了せず中止された。**
> 🔴 **同時に「有機をやったことがない」とも言えない。**両方向に嘘をつける、本プロジェクトで最も危険な形である。** → §Staff Notes ⚠️ ①
> 🏛 **HVE 公式 annuaire: `SC HERITIERS NICOLAS`、認証日 **`10/07/2024`**。2017 には届かない。**
>
> 🔴 **⑤ ポムロールには格付けが無い。これは「無いらしい」ではなく、法令と ODG の 2 系統で実測した。**
> 🏛 **AOC Pomerol の cahier des charges 全文を機械走査した。`cru` / `classement` / `classé` に当たるのは**「déclassement（格下げ申告）」の 3 箇所だけ**であり、格付けを定める条文は 1 つも無い。**
> 🏛 **ODG（Syndicat Viticole de Pomerol）自身の記述: **`Autre spécificité, Pomerol a toujours refusé d'établir un classement.`****
> 🏛 **表示規定（XII 章）が任意で認める追加表示も `Vin de Bordeaux` / `Grand Vin de Bordeaux` の 2 つだけで、文字寸法は AOC 名の 2/3 以下に制限される。** → §Staff Notes ⚠️ ②
>
> 🔴 **⑥ Rieussec と決定的に違う点 —— 2017 年の造り手データが**完全に存在する**。代用の必要が無い。**
> ✅ **`Technical-data-La-Conseillante-2017.pdf`（1 頁、実体取得済み）が、収穫日・醸造・樽・熟成月数・最終ブレンド・収量・アルコール・総酸・pH・その年の気象（4 月 27 日の霜）まで刷っている。**
> 🔴 **本ドシエは 2016 / 2018 の数値を 2017 に流用していない（3 年分を取得して**違っていることを確認した**）。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で challenge に遭遇した。停止した。陽性対照 `www.ttb.gov` は HTTP 200 で正常応答したので、「経路が死んでいる」のではなく「COLA だけが challenge を返した」。** → §Sources
> ⚠️ **② `www.la-conseillante.com` は curl を 403 で拒む。取得はすべて WebFetch 経由に限定した（ラベル画像とテクニカル PDF は `-A` 付き curl で取得できた）。UA 偽装による HTML 突破は行っていない。**
> ⚠️ **③ ODG の公式サイト `www.vins-pomerol.fr` は HTTPS 証明書が別ドメイン（`*.normatech.org`）で、HTTPS では接続できない。HTTP のみで取得した。`mentions-legales.aspx` は .NET 例外（HTTP 500）を返し、発行者の自称を頁上で確認できていない。**発行者同定は FGVB の公式 ODG 一覧（🏛）で代替した。**
> ⚠️ **④ AOC Pomerol の cahier des charges は、2017 年収穫時点で有効だった 2014 年改正版を採用した。2021 年の全国異議手続（PNO）草案は取得したが、草案自身が「最終稿を予断しない」と明記しているので法令としては使っていない。**2021 年以降の統合版に本 run では到達していない（「存在しない」ではない）。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`La Conseillante`**（`producer_heading` / `producer_or_brand`）＋ `classification_text: "Pomerol"` ＋ `vintage_text: "2017"` ＋ `ignored_trailing_numeric: "875"`。**`product_name` は空文字列** |
| **公式表記** | ✅ **`Château La Conseillante`**（`la-conseillante.com`、テクニカルシートのフッター） |
| 🔴 **ラベル実物の文字列** | 🔴 ✅ **グラン・ヴァン（画像実体取得・実読）:**<br>**`CHATEAU` ／ `LA CONSEILLANTE` ／ `N` モノグラム紋章 ／ `POMEROL` ／ `HÉRITIERS LOUIS NICOLAS` ／ `PROPRIÉTAIRES DEPUIS 1871`**<br>🔴 **セカンド（同）: `Duo` ／ `DE CONSEILLANTE` ／ 同紋章 ／ `POMEROL` ／ `HÉRITIERS LOUIS NICOLAS` ／ `PROPRIÉTAIRES DEPUIS 1871`**<br>🔴 **両者ともキュヴェ行が無い。ラベル上のアペラシオン表記は `POMEROL` の 1 語のみ** |
| 🔴 **法人（🏛 公的登録）** | 🏛 **`HERITIERS NICOLAS VITICULTURE` ／ SIREN `781967195` ／ TVA `FR53781967195`**<br>🏛 **`nature_juridique 6599`（＝ société civile の一種。SAS でも SA でもない）／ NAF `01.21Z`（naf25 `01.21Y`）／ `etat_administratif: A`**<br>🏛 **siège SIRET `78196719500012` ＝ **`CHATEAU LA CONSEILLANTE 33500 POMEROL`**（住所そのものがシャトー名）／ `date_debut_activite 2008-01-01`**<br>🏛 **`nombre_etablissements: 1`（＝ **単一拠点。子会社も持株会社も無い**）／ `tranche_effectif_salarie: 03` ／ `liste_idcc: ["7024","9331"]`**<br>🏛 **`finances: null`（開示なし）／ `est_bio: false` ／ `liste_id_bio: null`** ⚠️ **後者 2 つは §Farming の Agence Bio 記録（`ARRETEE`）と整合する**<br>⚠️ **`date_creation: 1900-01-01` は INSEE の既定値であり、設立年として扱わない** |
| 🔴 **社員（🏛 登録）** | 🔴 🏛 **`dirigeants` は **52 名**、全員 `personne physique`、全員が `Associé indéfiniment responsable`。うち 2 名だけが `Gérant et associé indéfiniment responsable` である ——**<br>🏛 **`NICOLAS BERTRAND HENRI JOSEPH`（1959 年生）／ `NICOLAS JEAN-VALMY BERNARD`（1976 年生）**<br>🔴 **この 2 名は ✅ テクニカルシートの `Managers: Dr Bertrand Nicolas & Jean-Valmy Nicolas` と**完全に一致する**。造り手の自称と公的登録が人名レベルで噛み合った**<br>🏛 **残る 50 名は NICOLAS 姓のほか BEAUREPAIRE / BOTET DE LACAZE / DE TROGOFF DU BOISGUEZENNEC / GUILHAUMAUD D'ARFEUILLE / GIRAUD / ROBIN 姓。生年は 1953 年から **2023 年**まで及ぶ**<br>🔴 **すなわちこれは「一族の相続人全員が無限責任社員として名を連ねる社団」である。企業買収された生産者ではない** |
| **親会社** | 🔴 **存在しない。**🏛 **`dirigeants` に法人が 1 つも無く、`nombre_etablissements` は 1。Rieussec（DBR Lafite 傘下・3 階層）とは対極である** |
| **ドメイン** | ✅ 🏛 **`www.la-conseillante.com`。真正性は 2 経路で確認済み（§Sources）** |
| **canonical id** | 🔴 **0 件**（§Canonical Conflict） |
| **store 層 shell** | 🔍 **`rs:pro:421af27a55ced168`（producer）／ `rs:pro:f70aee95eda915ec`（product）／ `rs:rel:ab3a3ca2731f02ca`（release）の 3 段。3 者とも `canonical: {}`、`identity_basis: source_exact`、`source_lines` は 1042 の 1 本のみ** |

### 🔴 🏛 名義の 3 通り —— **同じ経営体が、資料ごとに違う名前で載る**

🔴 **本件は「同名の別事業者」の罠（`CDX-43`）よりも、**同一事業者の別名義**の罠が強い。**

| 資料 | 刷られている名義 |
|---|---|
| 🔴 ✅ **ラベル実物** | 🔴 **`HÉRITIERS LOUIS NICOLAS`** |
| ✅ **テクニカルシートのフッター** | **`Héritiers Louis Nicolas`** ／ 本文の `Owner:` 欄は **`Famille Nicolas`** |
| 🏛 **企業登録（INSEE/RNE）** | 🔴 **`HERITIERS NICOLAS VITICULTURE`** |
| 🏛 **Agence Bio** | **`HERITIERS NICOLAS VITICULTURE`**（`denominationcourante: null`） |
| 🔴 🏛 **HVE 公式 annuaire** | 🔴 **`SC HERITIERS NICOLAS`** |
| 🔍 **OBP メニュー** | **`La Conseillante`** |

🔴 **`Château La Conseillante` という文字列で公的登録を引いて当たるのは、**住所欄**（`CHATEAU LA CONSEILLANTE 33500 POMEROL`）であって名称欄ではない。**
🔴 **実測: Agence Bio を `?nom=conseillante` で引くと **`nbTotal: 0`** である。同じ API を `?nom=heritiers nicolas` で引くと 1 件当たる。**
🔴 **陽性対照: 同 API `?nom=yquem` は 2 件返す（`SA DU CHATEAU D'YQUEM` ほか）。すなわち `nom=` 経路そのものは生きている。**
→ 🔴 **屋号で公的登録を引いて 0 件だったことは、**登録が無いことの証明にならない**。本件では SIRET で引き直して初めて当たった。** → §Canonical Conflict ⑤(b)

### ⚠️ 🏛 同名・近名の別事業者（`CDX-43`）—— **本件では弱い。ワイン業は 1 件しかない**

🏛 **企業登録を `Conseillante` で引くと `total_results: 27`。NAF `01.21Z`（ブドウ栽培）に絞ると **1 件だけ** である。**

| 🏛 SIREN | 名称 | NAF | 住所 | 判定 |
|---|---|---|---|---|
| 🔴 **781967195** | 🔴 **HERITIERS NICOLAS VITICULTURE** | **01.21Z** | **CHATEAU LA CONSEILLANTE 33500 POMEROL** | 🔴 **本ドシエの対象。01.21Z では唯一** |
| ❌ **899863096** | **LA CONSEILLANTE** | **66.30Z（資産運用）** | **62219 LONGUENESSE（パ=ド=カレー）** | ❌ **完全同名だが金融業。ワインではない** |
| ❌ **499672772 / 538081407 / 501350326** | **SCI LA CONSEILLANTE / SCI CONSEILLANTE** | **68.20B（不動産）** | **76130 / 59491 / 34290** | ❌ **不動産 SCI 群** |
| ❌ **353070097 / 840494082** | **DOMAINE DE CONSEILLANT** | **82.30Z / 68.20B** | **33240 CUBZAC-LES-PONTS ／ 33000 BORDEAUX** | ⚠️ **ジロンド県内で「Domaine de Conseillant」を名乗るが、ブドウ栽培ではない（イベント業・不動産）。`Conseillant` は Cubzac-les-Ponts の**通り名**でもある（`RUE DE CONSEILLANT`）** |

🔴 **`_collision_risk: LOW` という intake の判定は、**ワイン業に限れば正しい**。ただし `Conseillant`（男性形）はジロンド県の地名・通り名として現に存在するので、全文検索では拾う。**

---

## Overview

✅ **Château La Conseillante は、ボルドー右岸ジロンド県ポムロール村の Catusseau 台地にある単一のシャトーである。1871 年以来ニコラ家の所有で、現在も一族の相続人 52 名からなる社団（🏛 `HERITIERS NICOLAS VITICULTURE`）が保有している。畑は約 12 ha、16 区画、メルロ 80% ／ カベルネ・フラン 20%。ポムロールには格付けが存在しないので、階級は無い。**

✅ **造り手が自ら要点として書くもの:**

- ✅ **`Pomerol just would not be Pomerol without La Conseillante at its heart.`**
- ✅ **`With its unique geographical situation on the Catusseau plateau, the vineyard of La Conseillante covers different nuances of soil-type, making up a patchwork of terroirs that is its special hallmark.`**
- ✅ **`La Conseillante is made up of a patchwork of sixteen vineyard plots`**／**`Four soil-types have been categorised within this mosaic of vines`**
- ✅ **`Louis Nicolas bought the property in 1871 when it totalled 12 hectares (30 acres) of vines, shrewdly planted on soils made up of a diversity of clays. Five generations and 147 vintages later, the mosaic of vine plots is still the same.`**
- ✅ **`The Merlot subtly mingles with a small but precious amount of Cabernet Franc to offer inimitable aromatic expression in a wine of great suaveness, elegance, boldness and finesse.`**

⚠️ 🔴 **面積は造り手の内部で 3 通りある —— ✅ 現行サイト「ワイン」頁 `11,79 hectares (29 acres)`／✅ 現行サイト「畑」頁 `12 hectares (nearly 30 acres)`／✅ 2017 年テクニカルシート `11,8 hectares`。**
⚠️ **平均樹齢も 2 通りある —— ✅ 現行サイト `30 years`／✅ 2017 年シート `35 years`（2016・2018 のシートも `35 years`）。**
⚠️ **`CDX-30`（造り手のドメインは単一の真実源ではない）が本件でも成立する。どれか 1 つに丸めない。** → §Open Questions 2

🔍 **THÉSEUS における状態は「完全な不在」である。canonical は La Conseillante を生産者として持たず、matcher も producer id を持たない。canonical はこの名前を 1964・1970・1981 年のボルドー・ヴィンテージ解説の散文の中で 3 度挙げているだけである。**

---

## History

⚠️ **本節は造り手（✅）の沿革頁と、ODG（🏛）および AOC の法令テキスト（🏛）の 3 系統で書いた。第三者の歴史記述・Wikipedia は使用していない。**

### ✅ 造り手の年表

- ✅ **18 世紀 —— `Catherine Conseillan purchased the estate and gave it the feminine version of her surname: La Conseillante.`**🔴 **シャトー名は人名の女性形である。**✅ **彼女は畑を 12 ha に広げた。**
  ✅ **総括シート: `It has been 300 years now since Catherine Conseillan purchased the estate.`**⚠️ **「300 年前」は概数であり、正確な取得年は造り手も書いていない。**
- 🔴 ✅ **1871 年 —— `Brothers Louis Nicolas and Nicolas Nicolas acquired the estate and established Nicolas Frères wine merchant house.`**🔴 **ラベルが刷る `PROPRIÉTAIRES DEPUIS 1871` はこの年である。**
- ✅ **1880 年 —— 息子の Louis Nicolas が排水設備などの技術革新と販路拡大（ロシア向け）を進めた。**
  🔴 ✅ **同人が **1900 年にポムロールの生産者組合の共同創設者**となり、**現在のラベル意匠（`cut-off corners, silver frame and 'N' initial`）を自ら設計した**。**
  🔴 **実測: 取得したラベル画像 2 枚は、まさに**角を落とした八角形の外形・銀の縁取り・中央の `N` モノグラム**を持つ。造り手の記述と実物が一致する。**
- ✅ **1921 年 —— 三代目 Henri と Louis Nicolas。**
- 🔴 ✅ **1953–1960 年 —— 経営形態を改め、**`Héritiers Nicolas` 社を 1960 年 4 月 20 日に設立**。**⚠️ 🏛 **企業登録の `date_creation` は `1900-01-01`（INSEE 既定値）であり、この 1960 年を裏づけていない。造り手の自称として保存する。**
- ✅ **1970 年代 —— Francis と Bernard Nicolas が共同所有者となり、近代的な蔵を建てた。**
- 🔴 ✅ **2001 年 / 2003 年 —— 五代目 Dr Bertrand Nicolas（2001〜）と Jean-Valmy Nicolas（2003〜）が共同支配人に。**🏛 **企業登録の 2 名の `Gérant` と一致（§Identity）。**
- ✅ **2012 年 —— 区画別醸造（`plot-by-plot vinifications`）を可能にする醸造棟を建てた。**
- ✅ **2013 年 —— Michel Rolland がコンサルタントに就任。**
- ✅ **2015 年 —— Marielle Cazaux が Managing Director & Winemaker に就任。**
- 🔴 🏛 **2017-08-01 —— Agence Bio への `dateEngagement`（有機転換の開始）。**
- 🔴 🏛 **2018-08-11 —— 同 `dateArret`（有機転換の中止）。**
- 🏛 **2024-07-10 —— HVE 公式 annuaire の認証日。**

### 🏛 ポムロールの側の歴史 —— **法令テキストと ODG が同じ話をしている**

🏛 **AOC Pomerol の cahier des charges §X（zone との関連）は、この土地の人的要因を自ら記述している:**

- 🏛 **`Le plateau de Pomerol était traversé par deux voies antiques à l'époque romaine.`**
- 🏛 **`le développement du vignoble ne s'est fait qu'à partir du XIIème siècle par l'installation de la première commanderie de l'Ordre des hospitaliers de Saint-Jean de Jérusalem dans la région de Pomerol. L'hospice de Pomerol était une étape pour les pèlerins de Saint-Jacques de Compostelle`**
- 🔴 🏛 **`Un procès verbal, dressé le 7 mai 1761 … établit que son vignoble de Pomerol à base de cépages blancs, avait été replanté en 8 ans avec des cépages rouges, noir de pressac (cot N), bouchet (cabernet franc N) et merlot N.`**
  🏛 **法令は続けて Enjalbert 教授を引く: `Aucun texte, aussi ancien, aussi précis, n'existe en bordelais à ce sujet. Pomerol, c'est une noblesse que je n'avais pas osé imaginer.`**
- 🔴 🏛 **`A la fin du XIXème siècle, après la crise phylloxérique, les replantations transforment profondément le vignoble, le merlot N devient alors prédominant dans la région car le greffage régularise sa production et il s'avère particulièrement adapté aux sols de Pomerol.`**
- 🔴 🏛 **`Dès 1900 les viticulteurs de Pomerol se sont regroupés … en créant un « Syndicat Viticole et Agricole » … Leur objectif : empêcher les viticulteurs des communes voisines « d'étamper leurs barriques au nom de Pomerol ».`**
- 🏛 **ODG 自身も同文の趣旨を書く: `Le Syndicat Viticole et Agricole de Pomerol a été créé en 1900`／`empêcher les Producteurs des communes voisines « d'étamper leurs barriques au nom de Pomerol »`。**
- 🏛 **`Un jugement du tribunal de la Gironde en date du 29 décembre 1928 a permis de fixer les limites géographiques de l'utilisation du nom « Pomerol ». C'est cette aire de production qui a été reprise en 1936 lors de la reconnaissance par décret de l'appellation « Pomerol ».`**
- 🏛 **AOC の初回承認: `initialement reconnue par le décret du 8 décembre 1936`。**

🔴 **ここに 3 層の一致がある —— ✅ 造り手が「Louis Nicolas が 1900 年に組合を共同創設した」と書き、🏛 ODG が「組合は 1900 年に創設された」と書き、🏛 AOC の法令自身が「1900 年から生産者が集まった」と書く。年は 3 系統で一致する。**⚠️ **ただし「Louis Nicolas が創設者の 1 人であること」を裏づけるのは造り手の自称のみである（ODG は創設者名を挙げていない）。**

---

## Location

### 🏛 AOC Pomerol の cahier des charges —— **`D-2026-08-08-03` の本文チェックを 5 候補すべてに実施した**

🔴 **検索が返した候補を落として `file` → **本文の AOC 名** → 頁数 → md5 の順に検分した。結果は下表である。**🔴 **5 件中 2 件が別 AOC、1 件が草案、1 件が**多 AOC 束ね**だった。**

| ファイル | `file` の判定 | 🔴 **本文冒頭の AOC 名** | md5 | 採否 |
|---|---|---|---|---|
| 🔴 **`document_administratif-fea1b54f-…`** | **PDF 1.4・13 頁・167 521 B** | 🔴 **`Cahier des charges de l'appellation d'origine contrôlée « POMEROL »`／`homologué par le décret n° 2011-1613 du 22 novembre 2011 … modifié par décret n° 2014-904 du 18 août 2014`／`Publié au BO du MAAF le 28 août 2014`** | **`509ac200087a866f8c665334fc3f1577`** | 🔴 **採用（2017 年収穫時に有効だった版）** |
| 🔴 ⚠️ **`document_administratif-c17fe7fc-…`** | **`file` は「3 頁」と報告。実際は **88 頁**（`pypdf` 実測）・683 341 B** | 🔴 **1 頁目は確かに `« POMEROL »`（2011 年原始版）。**🔴 **だが 14 頁目以降は `« QUARTS DE CHAUME »`、25 頁目以降 `« BOURGOGNE »`、62 頁目以降 `« JURANÇON »`、74 頁目以降 `« SAINT-JULIEN »`** | **`0fbf1b7caaebf1242979c88c80fc49b2`** | 🔴 ⚠️ **参考のみ。**新種の罠**（下記）** |
| 🔴 ❌ **`document_administratif-c512f50d-…`** | **PDF 1.7・52 頁** | 🔴 **`« Bordeaux supérieur »`** | **`4a5b78abd86b5d99c6f853a30624d40a`** | 🔴 ❌ **別 AOC。不採用** |
| 🔴 ❌ **`document_administratif-d6b2139e-…`** | **PDF 1.7・50 頁** | 🔴 **`« BORDEAUX »`** | **`36e5389d84958a7c8d573694564178c0`** | 🔴 ❌ **別 AOC。不採用** |
| 🔴 ⚠️ **`extranet.inao.gouv.fr/fichier/4-CDC-Pomerol-PNO.pdf`** | **PDF 1.7・17 頁・265 156 B** | 🔴 **`« POMEROL »` だが冒頭に `Procédure nationale d'opposition`＋`AVERTISSEMENT: Cette modification du cahier des charges ne saurait préjuger de la rédaction finale…`** | **`04971219ad8160766514530733f3dd53`** | 🔴 ⚠️ **2021 年の**草案**。法令として使わない** |

🔴🔴 **新種の罠を 1 つ摘出した —— `D-2026-08-08-03` の「本文で AOC 名を読む」を、**1 頁目だけで済ませると通り抜ける**形がある。**
🔴 **`c17fe7fc` は 1 頁目が正しく `« POMEROL »` である。だがファイルの 85% は他の 4 つの AOC であり、`file` は頁数を「3」と誤報する。BO-AGRI は複数 AOC の cahier des charges を**1 つの PDF に束ねて**公開することがある。**
→ 🔴 **チェックは「1 頁目の AOC 名」ではなく「**ファイル全体に現れる AOC 名の集合**」で行う必要がある。** → §Canonical Conflict ⑤(a)

### 🏛 採用版（2014-08-18 改正）の、このボトルに効く規定

| 項目 | 🏛 CDC の規定（原文） |
|---|---|
| **初回承認** | **`initialement reconnue par le décret du 8 décembre 1936`** |
| **色・タイプ** | 🔴 **`L'appellation d'origine contrôlée « Pomerol » est réservée aux vins rouges tranquilles.`**（赤のスティルのみ。白も甘口も泡もない） |
| 🔴 **地理的追加名称** | 🔴 **`II. ― Dénominations géographiques et mentions complémentaires : Pas de disposition particulière.`**（**追加名称の規定そのものが無い**） |
| 🔴 **アペラシオン地域** | 🔴 **`la commune de Pomerol, la partie du territoire de la commune de Libourne prévue par le jugement du tribunal civil de Bordeaux en date du 29 décembre 1928, limitée au nord par la rivière la Barbanne, à l'est par la limite de la commune de Pomerol, au sud par le ruisseau de Tailhas, à l'ouest par la route départementale 910 …`**＋ Lalande-de-Pomerol の 1 区画 |
| 🔴 **品種** | 🔴 **`cabernet franc N, cabernet-sauvignon N, cot N (ou malbec ou pressac), merlot N, petit verdot N`**（この 5 つのみ） |
| **植栽密度** | **最低 `5500 pieds/ha`、畝間 `≤ 2 m`、株間 `≥ 0,80 m`** |
| **剪定** | **`taille en Guyot simple ou Guyot double` ／ `cordon de Royat` ／ `taille à longs bois (astes)`。1 株最大 `10 yeux francs`** |
| 🔴 **最低果汁糖度** | 🔴 **メルロ `194 g/L`、他品種 `180 g/L`** |
| 🔴 **最低自然アルコール** | 🔴 **`11 %`** |
| 🔴 **収量** | 🔴 **`49 hl/ha`／`rendement butoir 60 hl/ha`** |
| **マロラクティック** | **`teneur en acide malique inférieure ou égale à 0,30 gramme par litre`（＝ MLF の完了が事実上の要件）** |
| 🔴 **出荷** | 🔴 **`les vins sont mis en marché à destination du consommateur à partir du 15 novembre de l'année qui suit celle de la récolte`**／蔵出し間の流通は翌年 `31 mars` 以降 |
| 🔴 **表示（XII 章）** | 🔴 **義務は AOC 名の記載のみ。任意で認められるのは `Vin de Bordeaux` / `Grand Vin de Bordeaux` の「より大きい地理的単位」だけで、文字寸法は AOC 名の 2/3 以下。**🔴 **格付け・階級に関する規定は 1 文も無い** |

🔴 **機械走査の結果（実測）: 本 CDC 全文で `cru` / `classement` / `classé` に当たるのは**3 箇所のみ**で、いずれも「`Déclaration de déclassement`（格下げ申告）」の文脈である。ポムロールの階級を定める条文は存在しない。**

### 🏛 ODG（Syndicat Viticole de Pomerol）の実測値

🏛 **発行者は 🏛 FGVB の公式 ODG 一覧で同定した: **`ODG / SV DE POMEROL ／ 8 rue Tropchaud – 33500 POMEROL ／ www.vins-pomerol.fr ／ 管理組織 QUALI-BORDEAUX`**。**

| 項目 | 🏛 ODG の記述（原文） |
|---|---|
| **アペラシオン面積** | **`Surface : 813 hectares de vignes en A.O.C.`** |
| 🔴 **申告所有者数** | 🔴 **`Propriétaires déclarants : 138`** |
| **ボルドー全体に占める比** | **`l'une des plus petites aires de production du bordelais (0,7% de la surface du vignoble de Bordeaux)`** |
| 🔴 **格付け** | 🔴 **`Autre spécificité, Pomerol a toujours refusé d'établir un classement.`** |
| **生産量** | **`2011 : 33 580 hl` ／ `2010 : 30 100 hl`** ⚠️ **これ以降の年次は頁上に無い** |
| **流通** | **`La distribution des vins de Pomerol est assurée à environ 70% par le négoce de Libourne et de Bordeaux.` ／ `Marché français 40% / Export 60%`** |
| **境界** | **北＝ruisseau de la Barbanne ／ 東＝ポムロールとサンテミリオンの村界 ／ 南＝Libourne-Bergerac 鉄道と Libourne 市街 ／ 西＝D 910** |

🔴 **La Conseillante の畑（約 12 ha）は、アペラシオン全体 813 ha の **約 1.5%** に当たる（🔍 算術。ODG も造り手もこの比率を書いていないので、机上で言うときは自分の計算だと断ること）。**

### 🏛 地質・気候（法令 §X の記述）

- 🏛 **`Le relief relativement plat de l'appellation, s'inclinant peu à peu vers la vallée de l'Isle au confluent avec la Dordogne, est le résultat de la destruction totale des formations tertiaires carbonatées par la rivière l'Isle`**
- 🔴 🏛 **`D'est en ouest, entre 30 et 40 mètres d'altitude, la haute terrasse du Günz est composée de sables, graviers et galets rubéfiés reposant, à des profondeurs variables, sur les formations argileuses tertiaires riches en smectites, puis entre 20 et 25 mètres, s'étagent les moyennes terrasses du Riss`**
- 🏛 **`Le climat … est océanique tempéré … Sa situation au nord-est de la Gironde lui confère des nuances continentales perceptibles par des températures plus élevées en été et en automne, favorisant la maturation des raisins.`**
- 🏛 **`Cette zone géographique jouxte celles de « Saint-Emilion » au sud-est et de « Lalande de Pomerol » au nord, dont elle est séparée par le ruisseau de La Barbanne.`**

🔴 **法令の言う「スメクタイトに富む第三紀粘土層の上に載る礫」は、✅ 造り手の言う `60% grey clay and 40% sandy gravel` ／ `subsoils containing iron oxide deposits` と整合する。層は違うが矛盾していない。**

---

## Farming

### 🔴 🏛 Agence Bio —— **SIRET 完全一致で 1 件。だが状態は `ARRETEE` である**

🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?siret=78196719500012` → `nbTotal: "1"`
🔴 **陽性対照: 同 API を `?siret=38480928100015`（Château d'Yquem）で引いて `nbTotal: 1` / `SA DU CHATEAU D'YQUEM` を得た。経路は生きている。**

| 項目 | 🏛 登録値 |
|---|---|
| **`numeroBio`** | **`133614`** |
| **`raisonSociale`** | **`HERITIERS NICOLAS VITICULTURE`**（`denominationcourante: null`） |
| **`siret`** | **`78196719500012`** |
| **`codeNAF`** | **`0121Z`** ／ **`activites`: `Production`** ／ **`productions`: `GP.Viticulture.SGP.Viticulture`** |
| **住所** | **`130 ROUTE DE CATUSSEAU`、`33500 POMEROL`、`codeCommune 33328`（`Siège social` ＋ `Lieux de vente`）** |
| 🔴 **`certificats`** | 🔴 **`FR-BIO-01` / `Ecocert France` / **`etatCertification: ARRETEE`** / `dateEngagement: 2017-08-01` / `dateNotification: 2017-07-31T22:00:00Z` / **`dateArret: 2018-08-11`** / `dateSuspension: null`** |
| **`datePremierEngagement`** | 🔴 **`2017-08-01`** |
| **`dateMaj`** | **`2019-08-30`** |
| **`siteWebs`** | **`[]`**（空。⚠️ HVE annuaire 側は逆にドメインを持っている。§Sources） |
| **`venteAnnuaire`** | **`venteProsGros: true`、他はすべて false（＝ネゴス経由の卸のみ）** |

🔴 **企業登録側とも整合する: 🏛 `est_bio: false` ／ `liste_id_bio: null`。すなわち INSEE は現在この事業者を有機事業者として扱っていない。**

### 🔴 🏛 HVE —— **公式 annuaire に載っている。ただし 2024 年である**

🏛 **出典 = `data.gouv.fr` の公式データセット `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`、リソース `annuaire-des-exploitations-hve-juin-2025.csv`（`2025-06-01` 時点、latin-1、実測 **25 329 データ行** ＋ヘッダ 1 行）。**

🔴 **該当行（原文のフィールド順）:**
🔴 🏛 **`SC HERITIERS NICOLAS ; 130 Rue de Catusseau ; 33500 ; Nouvelle-Aquitaine ; Gironde ; POMEROL ; www.la-conseillante.com ;  ; VITICULTURE ; NON ; 10/07/2024`**

🔴 **陽性対照（経路が生きていること）: 同 annuaire で `Commune == POMEROL` は **23 行**。`SC PETRUS`・`SCEA CHATEAU CLINET`・`SCEA CHÂTEAU L'EGISE CLINET`・`EARL CHÂTEAU CERTAN DE MAY`・`SCEA LE CLOS DU BEAU PÈRE` などが並ぶ。ジロンド県全体では 2 132 行。**
🔴 **陰性側の確認: `conseillante` を含む行はこの 1 行だけである（同名別事業者の混入は無い。Rieussec とは違い `CDX-43` の実害は出なかった）。**
🔴 **注目: この公的登録は **`www.la-conseillante.com` を事業者の公式サイトとして刷っている**。ドメイン真正性がこの経路でも取れた（§Sources）。**

⚠️ **名称と住所の表記ゆれ: annuaire は `SC HERITIERS NICOLAS` / `130 Rue de Catusseau`、Agence Bio は `HERITIERS NICOLAS VITICULTURE` / `130 ROUTE DE CATUSSEAU`。**`Rue` と `Route` が食い違う**。番地・郵便番号・コミューンは一致するので同一拠点と判断したが、表記は 1 つに丸めない。**

### 🔴🔴 温度差（temporal trap）—— **Rieussec とは符号が逆で、両方向に嘘をつける**

| 認証 | 🏛 日付 | 2017 年産に届くか |
|---|---|---|
| 🔴 **有機（Ecocert / Agence Bio）** | 🔴 **`dateEngagement 2017-08-01` → `dateArret 2018-08-11`** | 🔴 **収穫（2017-09-05〜09-29）は**期間の内側**にある。しかし転換 1 年目であり、AB 表示は不可能。しかも転換は完了せず中止された** |
| **HVE** | **`10/07/2024`** | 🔴 **届かない** |
| ⚠️ **ISO 14001 / HVE 3（SME 枠）** | ⚠️ **✅ 造り手は `Since 2016, La Conseillante has implemented a series of undertakings to reduce its environmental impact` ／ `ISO 14001 and HVE 3 certification within the SME programme` と書くが、**取得年月日を書いていない**** | ❓ **2017 に届くかは不明。日付が無いので判断できない** |

🔴 **したがって OBP の 2017 について:**
🔴 **「オーガニックです」と言ってはならない —— 転換 1 年目であり認証ワインではない。**
🔴 **「オーガニックではありません」とも言ってはならない —— その年、この生産者は公的に有機転換に登録されていた。**
🔴 **「HVE です」と言ってはならない —— HVE の公的認証日は 2024 年である。**
🔴 **`CDX-76`（認証はキュヴェ単位に及び、生産者単位に格納される）に加えて、**「認証が始まって終わった年」という第 3 の状態**が本件で初めて出た。**Moussé・Giraud・Dauvissat・d'Yquem・Rieussec に続く 6 例目の温度差だが、**中止（`ARRETEE`）を含む例は初めて**である。** → §Staff Notes ⚠️ ①

### ✅ 栽培の実務（認証とは別の話）

- ✅ **`More than 80% organic and/or biocontrol products`**（有機・生物防除資材が 8 割超）
- ✅ **`Biodynamic farming and phytotherapy`**（ビオディナミとフィトテラピー）⚠️ **範囲・面積・開始年は書かれていない。「ビオディナミの生産者」と言い切れる根拠は無い**
- ✅ **`7000 vines per hectare on average`**（🏛 CDC の下限 `5500 pieds/ha` を上回る）
- ✅ **`16 plots`／`Four soil-types have been categorised within this mosaic of vines`／`the oldest of which was planted in 1958`**
- ✅ **`60% Grey clay`／`40% Sandy gravel`／`subsoils containing iron oxide deposits`**
- 🔴 ✅ **収穫は手摘み・低容量の平箱 —— `by hand, in low-capacity, open trays`（2016・2017・2018 の 3 年とも同文）**
- 🏛 **⚠️ ただし手摘みは AOC Pomerol の**義務ではない**（CDC に手摘み規定は無い。Sauternes とは違う）。したがってこれは造り手の選択であり、卓上で言う価値がある。**

---

## Winemaking

🔴 **本節は造り手の 2017 年テクニカルシート（✅、実体取得・pdftotext で全文読解）を主とし、総括シートと現行サイトを補助に置く。**

### 🔴 ✅ 2017 年の実務（このボトルそのもの）

| 項目 | ✅ 2017 シートの記述 |
|---|---|
| 🔴 **収穫日** | 🔴 **`merlot 05/09 to 22/09 – Cabernet Franc 29/09`**（手摘み、低容量の平箱） |
| **醸造** | **`Pre-fermentary cold-maceration for 4 days, vatted for 27 days`**（発酵前低温浸漬 4 日、醸し 27 日） |
| **発酵槽** | **`22 epoxy coated concrete tanks, fully temperature controlled`**（区画数 16 に対して槽 22。区画別醸造） |
| 🔴 **樽** | 🔴 **`70% new barrels, 30% one year old barrels`** |
| 🔴 **熟成期間** | 🔴 **`16 months`** |
| 🔴 **最終ブレンド** | 🔴 **`85% Merlot & 15% Cabernet Franc`**（⚠️ **植栽比率 80/20 とは違う**） |
| 🔴 **収量** | 🔴 **`34.5 hl/ha`**（🏛 CDC の上限 `49 hl/ha` を大きく下回る） |
| 🔴 **アルコール** | 🔴 **`13.5°`** |
| **総酸** | **`3,6 g/L`** |
| **pH** | **`3,65`** |

### 🔴 隣接ヴィンテージとの差 —— **代用してはいけないことの実測証拠**

🔴 **2016・2018 のシートも取得して並べた。「毎年同じ」ではないことが数字で出る:**

| | **2016** | 🔴 **2017** | **2018** |
|---|---|---|---|
| **収穫（メルロ）** | **22/09–13/10** | 🔴 **05/09–22/09** | **19/09–01/10** |
| **樽** | **70% 新樽 / 30% 1 年樽** | 🔴 **70% 新樽 / 30% 1 年樽** | 🔴 **70% 新樽 / 27% 1 年樽 / **3% アンフォラ**** |
| **熟成** | **18 か月** | 🔴 **16 か月** | **18 か月** |
| **ブレンド** | **80 M / 20 CF** | 🔴 **85 M / 15 CF** | **83 M / 17 CF** |
| **収量** | **39.5 hl/ha** | 🔴 **34.5 hl/ha** | **32 hl/ha** |
| **アルコール** | **14°** | 🔴 **13.5°** | **14.5°** |
| **総酸** | **3,35 g/L** | 🔴 **3,6 g/L** | **3,3 g/L** |
| **pH** | **3,65** | **3,65** | **3,65** |

🔴🔴 **決定的な 1 点 —— **アンフォラは 2018 年に初めて現れる**。**
🔴 **✅ 現行サイトの「ワイン」頁は `70% new barrels / 27% second-fill barrels / 3% amphoras` と書いているが、これは**現行（2018 年以降）の姿**であって 2017 ではない。2017 シートは `70% / 30%`、アンフォラ 0 である。**
→ 🔴 **現行サイトの醸造記述を 2017 のボトルに適用してはならない。** → §Staff Notes ⚠️ ③

### ⚠️ ✅ 総括シート（年を持たない記述）との食い違い

⚠️ **✅ `LaConseillante_FicheGenerique_UK.pdf` は `60-80% New French oak barrels` ／ `18 months` ／ `40 000 bottles` と書く。**
⚠️ **✅ 現行サイト「ワイン」頁は `3 500 à 4 500 cases per vintage`（＝ 42 000〜54 000 本）と書く。**
⚠️ **年産は造り手の内部で一致しない（40 000 本 対 42 000〜54 000 本）。丸めない。** → §Open Questions 3

### ✅ 造り手の姿勢

- ✅ **`Harvested, vinified and aged separately, they provide the precious raw material that will be skilfully brought together in the final blend, when the true nature of each individual terroir and the precision work performed in each task come beautifully into focus.`**（区画別に収穫・醸造・熟成し、最後に組み立てる）
- ✅ **`An increasingly proactive and caring approach in the vineyard offers grapes which express with ever greater distinction the characteristics of each plot of vines.`**
- ✅ **醸造チームの言葉として引かれる、Pascal Ribéreau-Gayon 教授の指針: `The finest qualities of La Conseillante are its elegance and its finesse…, nothing should be done to stop these qualities expressing themselves to the full.`**
- ✅ **歴代の助言者: `Professors Emile Peynaud and Pascal Ribereau-Gayon`、`Gilles Pauquet`、`Jean-Claude Berrouet`。現在は `Michel Rolland`（2013 年〜、`Native of Pomerol`）。**
- ✅ **`Patrick Argutti`、Cellarmaster（2001 年〜、前職は Château Pavie に 15 年）。**
- ✅ **`Marielle Cazaux`、Managing Director & Winemaker（2015 年〜、ENITA Bordeaux とボルドー大学、前職は Pomerol の Château Petit-Village）。**
- ⚠️ **✅ 現行サイトは `0% Sulphites` という数字を掲げているが、何に対する 0% なのか（無添加なのか、特定工程なのか）を説明していない。**このまま卓上で言わない**。** → §Open Questions 4

---

## Style

🔴 **本節は造り手自身の言葉のみ。第三者の評点・評言は一切採用しない。**

🔴 ✅ **2017 についての、造り手自身の評（シート原文、これが唯一の一次記述である）:**
🔴 ✅ **`With its wonderfull aromatics and silky tannic texture, 2017 is a superb classic La Conseillante vintage.`**
🔴 **（`Duo` 版は綴りが直っており `With its wonderful aromatics and silky tannic texture, 2017 is a superb, classic La Conseillante vintage.`。**評言そのものが 2 本で同一である** —— §Canonical Conflict ③）**

✅ **造り手が語るシャトーの一般的な様式:**
- ✅ **`The Merlot subtly mingles with a small but precious amount of Cabernet Franc to offer inimitable aromatic expression in a wine of great suaveness, elegance, boldness and finesse.`**
- ✅ **`The finest qualities of La Conseillante are its elegance and its finesse`**（Ribéreau-Gayon）

⚠️ **比較のため、造り手が別の年について書いた文（**2017 のものではない**）:**
⚠️ **2016: `Dark in color, with anintense aromatic expression. It is a wine with a magnificent balance and an exceptional length.`**
⚠️ **2018: `stunningly aromatic with blue and black fruits coming to the fore, such as blackcurrants, blueberries and blackberries mingling with floral and spicy notes. … This is a vintage with succulent flesh and cocoa powder-like powdery tannins. The wine's ageing potential is around 30 years.`**
🔴 **2018 の `around 30 years` という熟成ポテンシャルは 2018 についての記述である。2017 に流用しない。造り手は 2017 について飲み頃を 1 語も書いていない。**

---

## Important Cuvées

### ✅ 造り手のレンジ —— **2 本。両方が AOC Pomerol である**

| ワイン | ラベル上の文字列（実読） | アペラシオン | 位置づけ | 出典 |
|---|---|---|---|---|
| 🔴 **`Château La Conseillante`** | 🔴 ✅ **`CHATEAU` ／ `LA CONSEILLANTE` ／ `N` 紋章 ／ `POMEROL` ／ `HÉRITIERS LOUIS NICOLAS` ／ `PROPRIÉTAIRES DEPUIS 1871`** | 🔴 **Pomerol** | 🔴 **グラン・ヴァン** | ✅ **画像実体取得済み** |
| 🔴 **`Duo de La Conseillante`** | 🔴 ✅ **`Duo`（紫の筆記体）／ `DE CONSEILLANTE` ／ 同 `N` 紋章 ／ `POMEROL` ／ `HÉRITIERS LOUIS NICOLAS` ／ `PROPRIÉTAIRES DEPUIS 1871`** | 🔴 **Pomerol（**同一 AOC**）** | 🔴 **セカンドワイン** | ✅ **画像実体取得済み** |

🔴 ⚠️ **造り手の内部で名前が割れている —— ✅ サイトの「ワイン」頁と millésime 一覧は **`Duo de La Conseillante`** と書き、✅ テクニカル PDF のファイル名も `Technical-data-Duo-de-Conseillante-2017.pdf`（`La` 無し）、🔴 **実物のラベルは `Duo` ／ `DE CONSEILLANTE`（`La` 無し）** である。3 通りある。**⚠️ **どれか 1 つに丸めない。**
🏛 **なお AOC 側は追加名称を認めていない（`Dénominations géographiques et mentions complémentaires : Pas de disposition particulière.`）ので、`Duo` は AOC 上の名称ではなくブランド名である。**

✅ **millésime 一覧の実測（造り手サイト）:**
✅ **`Château La Conseillante` = 2001, 2002, 2009–2023 の 17 年分。**🔴 **2017 は在る。**
✅ **`Duo de La Conseillante` = 2012–2023 の 12 年分。**🔴 **2017 は在る。**

### 🔴 OBP 1 行 —— `obp-beverage-2026-08:4988b06278`

🔍 **【store 層 / `research/out/t-01/inventory.json`】line 1042:**
```
document: beverage_menu_bottles.doc / menu: WINE / section_path: ["FRANCE | RED", "BORDEAUX"]
section_start_page: 17 / layout: producer_heading
producer_heading: "La Conseillante" / producer_or_brand: "La Conseillante"
product_name: ""            ← 空文字列
classification_text: "Pomerol"
vintage_text: "2017" / ignored_trailing_numeric: "875"
original_raw_line: "2017\t\tPomerol\t\t\t\t\t\t\t\t875"
flags: []
```
🔍 **【intake 層】`normalized_producer: "conseillante"` / `normalized_cuvee: "Pomerol"`（🔴 **アペラシオンがキュヴェ欄に正規化されている**）/ `_parts.label: null` / `appellation: "pomerol"` / `_collision_risk: LOW` / `confidence: 0.0`。**
🔍 **【store 層 / `mapping.json`】line 1042 の `canonical` は `{}`。**
🔍 **【store 層 / `shells.json`】3 段の shell（`rs:pro:421af27a55ced168` / `rs:pro:f70aee95eda915ec` / `rs:rel:ab3a3ca2731f02ca`）がいずれも `canonical: {}`、`verification_status: unverified`、`first_seen 2026-07-29`。**

| # | 行 | 価格 | 🔍 canonical | 🔴 実際に何のワインか |
|---|---|---|---|---|
| **1** | **`2017  Pomerol`**（line 1042） | **$875** | 🔴 **不在（absent everywhere）。producer レコード 0 件・matcher の producer id 無し** | 🔴 **AOC Pomerol、2017 年、Château La Conseillante の造ったワイン。**<br>🔴 **グラン・ヴァン `Château La Conseillante` である蓋然性が高いが、**印字だけでは `Duo de La Conseillante` を排除できない**（Duo も AOC Pomerol・同一生産者・2017 が存在し、ラベルのアペラシオン行も同じ `POMEROL`）。**<br>🔴 **Rieussec 案件と違い、**排除できるワインが 1 本も無い**。造り手のレンジは 2 本しかなく、その 2 本が同一 AOC だからである。**<br>⚠️ **$875 はグラン・ヴァンを示唆するが、価格は証拠として弱い（`chateau-rieussec.md` Open Question 1 と同じ扱い）** |

### 🔴 `_parts.label = null` の分類 —— **`absent`**

🔴 **`CDX-62` / `CDX-73` の 4 分類のうち `absent` である。根拠は 3 つ、いずれも実測:**

1. 🔴 **ラベル・テンプレートにキュヴェ行が無い（本 Batch の既定テスト）。**✅ **造り手が配布する 2 本のボトル画像を実際に読んだ。両者は同一の 6 スロット書式で、スロットは「（`CHATEAU`）＋ワインの固有名 → 紋章 → アペラシオン → 所有者名 → `PROPRIÉTAIRES DEPUIS 1871`」である。**🔴 **キュヴェを刷る欄が設計上存在しない。このシャトーはワインを「別のラベル名」で分けており（`LA CONSEILLANTE` 対 `DUO DE CONSEILLANTE`）、「同じラベルにキュヴェ名を足す」方式を採っていない。したがってグラン・ヴァンにキュヴェ名は存在しない。**
2. 🔍 **メニュー節内の対照。**🔍 **`FRANCE | RED > BORDEAUX` 節は 60 行あり、**60 行すべてが `product_name == ""`** で、ワイン欄にアペラシオンが入っている（13 生産者）。ボルドー節の書式そのものである。**
3. 🔍 **転記経路の陽性対照。**🔍 **同一文書の前後の節はキュヴェを現に運んでいる —— `Aux Thorey`（Cathiard、1002）／ `Les Talmettes`（Bize、995）／ `Les Grands Teppes`（Ganevat、1098）／ `Le Boisrenard`（Beaurenard、1103）。転記はキュヴェを運べる。運ぶものが無かっただけである。**

🔴 **`unprinted` ではない（刷られなかったキュヴェが存在しない）。`section_carried` でもない（識別情報は `source_section` ではなく `producer_heading` にある）。`unknown` でもない（ラベル 2 枚で決着した）。**
🔴 **名前から推論していない。ラベル実物・節内 60 行・隣接節の陽性対照の 3 点で決めた。**

### 🔴🔴 残る欠陥 —— **`producer` 欄の過積載（`producer_carried`）が Rieussec より強く出ている**

🔴 **`absent` と正しく分類してなお、この行は目的のワインを一意に指せない。Batch 21 が Rieussec で記述した形の**そのままの延長**である。ただし本件は 3 点で強い:**

| | **Rieussec（Batch 21）** | 🔴 **La Conseillante（本件）** |
|---|---|---|
| **同一 AOC のワイン数** | **2〜3 本（グラン・ヴァン / Carmes / 📄 de Cosse）** | 🔴 **2 本。だが**レンジ全体が 2 本**なので、曖昧さが逃げ場なく 100% を覆う** |
| **排除できるワイン** | **`R de Rieussec` を AOC 違い（`BORDEAUX BLANC SEC`）で排除できた** | 🔴 **1 本も排除できない。両方 `POMEROL`** |
| **造り手の一次文書** | **2020 の資料が存在しなかった** | 🔴🔴 **2017 の資料が両方存在し、**フッターが完全に同一**（`Château La Conseillante ／ Héritiers Louis Nicolas ／ Pomerol`）。しかも収穫日・気象記述・評言まで同文である** |

🔴 **すなわち `producer=La Conseillante` + `appellation=Pomerol` + `vintage=2017` という 3 つ組は、**造り手の公式文書の水準で**両方のワインと整合する。区別できるのは樽の内訳（70/30 対 50/50）と分析値（85M・34.5hl/ha・13.5° 対 80M・34hl/ha・13°）だけで、そのどれもメニューには刷られていない。**
⚠️ **本ドシエは番号を開かない。形として記述するにとどめる。** → §Canonical Conflict ③

---

## Staff Notes

### 🔴 芯 3 点（これだけ言えば、嘘をつかずに卓上で話せる）

🔴 **① ポムロールには格付けが無い。「ポムロールの 1 級」も「グラン・クリュ・クラッセ」も存在しない。**
🏛 **ODG（Syndicat Viticole de Pomerol）自身の言葉: `Autre spécificité, Pomerol a toujours refusé d'établir un classement.`（ポムロールはこれまで一貫して格付けの制定を拒んできた）**
🏛 **AOC の cahier des charges 全文を走査しても、格付けを定める条文は 1 つも無い（`classement` は「déclassement＝格下げ申告」の文脈にしか現れない）。**
🏛 **表示規定が任意で認める追加表示は `Vin de Bordeaux` / `Grand Vin de Bordeaux` の 2 つだけである。**
🔴 **言い換えるなら「ポムロールは 813 ha・申告所有者 138 軒の小さなアペラシオンで、階級ではなく個々のシャトーの評判で並ぶ」。これは 🏛 で全部裏が取れる。**

🔴 **② 家は 1871 年からニコラ家。買収されていない。ラベルがそう刷っている。**
🔴 ✅ **ラベル実物の最下段が `HÉRITIERS LOUIS NICOLAS ／ PROPRIÉTAIRES DEPUIS 1871` である（グラン・ヴァンもセカンドも同じ）。**
🏛 **企業登録も裏づける —— `HERITIERS NICOLAS VITICULTURE`（SIREN `781967195`）は法人株主を 1 つも持たず、**52 名の自然人の無限責任社員**で構成される。うち 2 名の `Gérant` は `NICOLAS BERTRAND` と `NICOLAS JEAN-VALMY` で、✅ テクニカルシートの `Managers: Dr Bertrand Nicolas & Jean-Valmy Nicolas` と一致する。**
✅ **名前の由来も言える: `Catherine Conseillan purchased the estate and gave it the feminine version of her surname: La Conseillante.`（シャトー名は 18 世紀の女性所有者の姓の女性形）。**
🔴 ✅ **ラベル意匠（角を落とした八角形・銀の縁・`N` のモノグラム）は 1880 年代に Louis Nicolas 自身が設計したもので、実物にそのまま残っている。**

🔴 **③ 2017 は「霜の年」だが、この畑は自力でしのいだ。造り手が自分で書いている。**
🔴 ✅ **2017 シート原文: `During the night of April 27, a wave of frost hit Bordeaux's vineyards. The estate's team had anticipated the situation and organized substantial frost prevention measures : small fires around the perimeter of the vineyard to heat the atmosphere and a helicopter to push out the freezing cold air. As a result of these preventive measures, La Conseillante's vineyard was only lightly affected by this late frost.`**
🔴 **すなわち「畑の周囲で小さな火を焚き、ヘリコプターで冷気を押し出した」。これは造り手の一次記述であり、**2017 年ボルドーの話題に対する最強の卓上資産**である。**
🔴 ✅ **数値も全部言える: 手摘み（メルロ 9/5–9/22、カベルネ・フラン 9/29）、区画別に 22 基のコンクリート槽、新樽 70% ＋ 1 年樽 30% で 16 か月、最終ブレンド メルロ 85% / カベルネ・フラン 15%、収量 34.5 hl/ha、アルコール 13.5%。**
✅ **造り手の評: `With its wonderfull aromatics and silky tannic texture, 2017 is a superb classic La Conseillante vintage.`**

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ 🔴 **① 2017 について「オーガニックです」と言わない。同時に「オーガニックではありません」とも言わない。**
🏛 **Agence Bio: `dateEngagement 2017-08-01` → `dateArret 2018-08-11`、`etatCertification: ARRETEE`。**
🔴 **2017 年の収穫はこの期間の内側にあるが、**転換 1 年目**であって認証ワインではなく、しかも転換は完了せず 2018 年に中止された。**
🔴 **「有機認証です」は嘘。「有機をやっていません」も嘘。**言うなら「2017 年当時、この蔵は有機転換に登録していた。ただし転換は完了せず、このワインは有機認証ワインではない」まで**。それも聞かれた時だけでよい。**
🏛 **`HVE` も言わない —— 公的認証日は `10/07/2024` である。**

⚠️ 🔴 **② 「ポムロールの 1 級」「グラン・クリュ・クラッセ」「格付けシャトー」と言わない。**
🏛 **ポムロールに格付けは存在しない（上記 芯①）。ボルドー左岸の 1855 年格付けも、サンテミリオンの Grand Cru Classé も、ポムロールには一切及ばない。**
🔴 **右岸だから隣のサンテミリオンと同じだろう、は誤り —— サンテミリオンには格付けがあり、ポムロールには無い。この 2 つは隣接するが制度が違う。**
🏛 **`Grand Vin de Bordeaux` という表示は AOC が任意表示として認めているので、それがラベルにあっても階級ではない。**

⚠️ 🔴 **③ 現行サイトの醸造の数字を 2017 に当てない。特に「アンフォラ」。**
🔴 **✅ 現行サイトは `70% new barrels / 27% second-fill / 3% amphoras` と書くが、これは 2018 年以降の姿である。**
🔴 **✅ 2017 シートは `70% new barrels, 30% one year old barrels`、**アンフォラ 0**。アンフォラは 2018 年のシートで初めて現れる。**
🔴 **熟成期間も違う（2017 = **16 か月**、2016 と 2018 = 18 か月、総括シート = 18 か月）。**

⚠️ 🔴 **④ 「これは Château La Conseillante（グラン・ヴァン）です」と断定しない。**
🔴 **メニューが刷るのは `La Conseillante / Pomerol / 2017` の 3 要素だけである。セカンドの `Duo de La Conseillante` も **AOC Pomerol・同一生産者・2017 が存在**し、ラベルのアペラシオン行も同じ `POMEROL` である。**
🔴 **Rieussec 案件では `R de Rieussec` を AOC 違いで排除できたが、**本件は排除できるワインが 1 本も無い**。**
🔴 **$875 はグラン・ヴァンを示唆するが、価格は証拠として弱い。**ラベルの一番上の行を読めば 1 秒で決まる**（`CHATEAU LA CONSEILLANTE` か `Duo` か）。**

⚠️ 🔴 **⑤ 畑の面積・樹齢・年産を 1 つの数字で断定しない。造り手の内部で割れている。**
⚠️ **面積: ✅ `11,79 ha`（ワイン頁）／ ✅ `12 ha`（畑頁）／ ✅ `11,8 ha`（2017 シート）。**
⚠️ **平均樹齢: ✅ `30 years`（サイト）／ ✅ `35 years`（2017 シート）。**
⚠️ **年産: ✅ `40 000 bottles`（総括シート）／ ✅ `3 500 à 4 500 cases`＝ 42 000〜54 000 本（サイト）。**
🔴 **言うなら「約 12 ヘクタール」「およそ 4 万本台」と幅で言う。**

⚠️ 🔴 **⑥ 「ビオディナミの生産者です」と言わない。**
✅ **造り手が書くのは `Biodynamic farming and phytotherapy` という 1 行だけで、**対象面積も開始年も認証も書いていない**。Demeter / Biodyvin は照会していない（＝「持っていない」とも言わない）。**
✅ **同じ文脈の `More than 80% organic and/or biocontrol products` は数字が明示されているので、こちらは言える。**

⚠️ 🔴 **⑦ 「0% Sulphites（亜硫酸無添加）」と言わない。**
✅ **✅ 現行サイトに `0% Sulphites` という表示があるが、**何に対する 0% なのかを造り手が説明していない**。ワインの亜硫酸無添加を意味する記述はどこにも無い。裏が取れるまで使わない。**

⚠️ 🔴 **⑧ セカンドの名前を 1 つに固定しない。**
⚠️ **✅ サイト本文 `Duo de La Conseillante` ／ ✅ PDF ファイル名 `Duo-de-Conseillante` ／ 🔴 **実物ラベルは `Duo` ＋ `DE CONSEILLANTE`（`La` 無し）**。3 通りある。**

⚠️ 🔴 **⑨ 「Château Figeac の姉妹シャトーです」と言わない。**
✅ **✅ 造り手が書いているのは `Jean-Valmy Nicolas … Also Joint-General Manager of Château Figeac` —— **人物が両方の共同支配人である**という事実だけである。**
🏛 **企業登録は La Conseillante の法人（781967195）に法人社員を 1 つも示さない。**資本関係の証拠は無い**。人の兼任を資本の系列と言い換えない。**

⚠️ 🔴 **⑩ 「THÉSEUS の DB に載っています」と言わない。**
🔍 **canonical 928 件に La Conseillante の生産者レコードは 0 件、matcher の 112 producer id にも無い。DB はこの名前を「1964 年・1970 年・1981 年のボルドー・ヴィンテージ解説の散文の中で 3 度挙げている」だけである。**

⚠️ **⑪ 公式サイトを案内するときに `vins-pomerol.fr` を HTTPS で開かせない。**
⚠️ **ODG の公式サイトは HTTPS 証明書が別ドメイン（`*.normatech.org`）で、`https://` では接続できない。**造り手の公式サイトは `https://www.la-conseillante.com/` で正常に開く**ので、案内するならこちらにする。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

| 走査 | 結果 |
|---|---|
| 🔴 **`producer` が `La Conseillante` に当たるレコード（部分一致・大小無視）** | 🔴 **0 件** |
| 🔴 **全レコードの全フィールドを JSON 文字列化して `conseillante`（大小無視）に当てる** | 🔴 **3 件。いずれも hit ではなく collision（下記 ①）** |
| 🔍 **`research/out/t-01/mapping.json` の非空 `canonical` を持つ 434 行が参照する `producer:` id** | 🔍 **112 種。La Conseillante は含まれない** |
| 🔍 **`research/store/t-01/shells.json`（1047 shell）で La Conseillante を持つ shell** | 🔍 **3 件（producer / product / release）。3 件とも `canonical: {}`** |
| 🔍 **`research/out/t-01/inventory.json`（768 行）** | 🔍 **1 行（line 1042）** |

---

### 🔴 ① **collision であって hit ではない —— 3 件すべてが第三者評言の散文中である**

| レコード | 🔴 **`conseillante` が入っているフィールド** | 内容 |
|---|---|---|
| **`bordeaux-vintage-1964-guide`** | 🔴 **`obp_note` / `obp_note_en`** | **`ポムロール：La Conseillante / La Fleur-Pétrus（他）`／`Pomerol: La Conseillante / La Fleur-Pétrus (and others)`** |
| **`bordeaux-vintage-1970-guide`** | 🔴 **`obp_note` / `obp_note_en`** | **1970 年の「ベストワイン」列挙の中（ポムロール）** |
| **`bordeaux-vintage-1981-guide`** | 🔴 **`obp_note` / `obp_note_en`** | **`La Conseillante / Pétrus / VCC（ポムロール）`／`La Conseillante / Pétrus / VCC (Pomerol)`** |

🔴 **3 レコードとも `producer == "Bordeaux"` である。当たっているのは `subregion` ではなく、**第三者評言の散文本文**である。**
🔴 **これは Batch 21 の Rieussec で観測されたのと**同じ形**である（あちらは 2 件、`obp_note` と `description_en`）。すなわち canonical の `bordeaux-vintage-*-guide` レコード群は、**ボルドーの著名生産者名を散文の中に多数保持している**。生産者名で canonical を全文走査すると、この群が構造的に偽陽性を出す。**
🔴 **走査は必ずフィールド名まで報告すること。`subregion` に当たったと報告していたら、この事実は消えていた。**
→ 🔴 **`D-2026-08-05-08`（部分文字列の誤検出）の典型だが、性質はより悪い —— 誤検出の原因が「たまたま似た文字列」ではなく「**canonical が第三者の評言としてこの生産者を実際に称賛している**」ことにあるからである。**

---

### 🔴 ② **absent everywhere —— Rieussec と同型**

| 層 | La Conseillante の有無 |
|---|---|
| **canonical（`db_wine_canonical.json`、928 件）** | 🔴 **無し（producer レコード 0）** |
| **matcher（`mapping.json` の `canonical` 内 producer id、112 種）** | 🔴 **無し** |
| **store shell（`shells.json`、1047 shell）** | 🔍 **3 shell 有り。ただし `canonical: {}`** |
| **inventory 転記（`inventory.json`、768 行）** | 🔍 **1 行有り（line 1042）** |

🔴 **すなわち La Conseillante は「メニューから転記され、shell まで立ったが、canonical にも matcher にも一度も到達していない」。**
🔴 **intake の evidence 文字列（`canonical 384 生産者に一致・別名・近似いずれも無し: 'La Conseillante'`）はこの点では正しい。**⚠️ **ただし分母が誤っている —— 実測 383（`CDX-69`）。かつ「一致・別名・近似いずれも無し」という言い方は、上記 ① の散文中の 3 回の言及を隠してしまう。**
🔴 **`D-2026-08-05-14`（Abreu 先例）に従い、これは conflict ではなく **gap** として記録する。番号は開かない。**

🔴 **本 gap の性質を 1 つ付け加える —— 🔍 **canonical にポムロールの生産者は 1 軒も無い**（`producer` 異なり 383 を全走査して確認）。canonical がポムロールを知っているのは `bordeaux-vintage-*-guide` の散文の中だけである。🏛 ポムロールは 813 ha・申告所有者 138 軒のアペラシオンであり、canonical はその 0 軒を持つ。**
🔍 **かつ OBP は同じ節でポムロールを 3 本売っている（Clinet 2017 / Evangile 2018 / La Conseillante 2017）。在庫と canonical の乖離はこの 1 軒に限らない。**

---

### 🔴🔴 ③ `producer` 欄の過積載（`producer_carried`）—— **Rieussec が命名した形の、より強い実例**

🔴 **`_parts.label = null` は `absent` で正しく分類できた（§Important Cuvées）。だが行はなお一意でない。原因は label 欄ではなく **producer 欄** にある。**

🔴 **形の記述（`chateau-rieussec.md` §Canonical Conflict ③ の記述をそのまま継承する）:**
> **ボルドー型の生産者では、`producer` 欄の 1 語が「生産者」と「ワインの固有名」を同時に担う。同一生産者が同一アペラシオンで複数のワインを出す場合（グラン・ヴァン＋セカンド）、`producer` + `appellation` + `vintage` の 3 つ組はそれらを区別できない。`label` を `absent` と正しく判定しても、この曖昧さは残る。**

🔴 **本件が Rieussec の記述に**追加する**もの:**

1. 🔴 **曖昧さが**逃げ場なく 100% を覆う**場合がある。**Rieussec ではレンジ 4 本のうち 1 本（`R`）を AOC 違いで排除できた。La Conseillante のレンジは 2 本しかなく、その 2 本が同一 AOC なので、**排除率 0%** である。
2. 🔴🔴 **曖昧さが**造り手の一次文書の水準で**成立する。**`Technical-data-La-Conseillante-2017.pdf` と `Technical-data-Duo-de-Conseillante-2017.pdf` は、フッター（`Château La Conseillante ／ Héritiers Louis Nicolas ／ Pomerol`）・面積・所有者・支配人・ディレクター・土壌・植栽比率・平均樹齢・収穫日・醸造工程・気象記述・評言まで**同文**である。造り手自身が、セカンドの資料にグラン・ヴァンの名をフッターとして刷っている。
3. 🔴 **したがって「造り手の一次資料を当たれば区別がつく」という一般的な期待が、本件では成り立たない。**区別できるのは樽の内訳と最終分析値だけで、そのどれもメニューには印字されない。**

🔴 **Batch 21 で提案された第 5 型 `overloaded`（Zind-Humbrecht：法定表示が label 欄に融合）の鏡像である点は変わらない。あちらは label 欄の過積載、こちらは producer 欄の過積載。**
🔴 **`_parts.label` の 4 分類は「label 欄が null である理由」を分類する枠組みであり、「label が null でも行が一意でない理由」は枠組みの外にある。本件はその外側の 2 例目である。**
⚠️ **`unnumbered — CTO's call`。本ドシエは修正を実行していない。**

---

### 🔴 ④ intake の正規化に 1 点、形として気になる箇所がある

🔍 **`_parts` は `appellation: "pomerol"` を正しく抽出しているが、同じ行の `normalized_cuvee` は **`"Pomerol"`** である（`printed_rest` も `"Pomerol"`）。**
🔴 **すなわち同一の文字列が「アペラシオン」と「キュヴェ」の両方に格納されている。`_parts.label` は `null` なので分解自体は正しく行われているが、`normalized_cuvee` はその結果を反映していない。**
⚠️ **これは `cuvee_state: unresolved` で運用上は止まっているが、**下流が `normalized_cuvee` を読むと「Pomerol という名前のキュヴェ」になる**。Batch 14 が「1 つの欠陥の 3 つの顔」と呼んだ形の 1 面である。**
⚠️ **形として記述するのみ。番号は開かない。修正は実行していない。**

---

### 🔴 ⑤ 工学的所見（記録のみ。調査しない）

🔴 **(a) BO-AGRI の「複数 AOC 束ね PDF」——`D-2026-08-08-03` の 1 頁目チェックを通り抜ける。**
🔍 **`info.agriculture.gouv.fr/boagri/document_administratif-c17fe7fc-…/telechargement`（md5 `0fbf1b7caaebf1242979c88c80fc49b2`、683 341 B）は、1 頁目が `Cahier des charges de l'appellation d'origine contrôlée « POMEROL »` である。**
🔴 **ところが実体は **88 頁**で、`« QUARTS DE CHAUME »`（14 頁〜）・`« BOURGOGNE »`（25 頁〜）・`« JURANÇON »`（62 頁〜）・`« SAINT-JULIEN »`（74 頁〜）を含む**5 AOC の束ね**である。同じ日（2011-11-22）に homologué された複数の décret をまとめて 1 ファイルで公開したものと見える。**
🔴 **さらに `file` はこの PDF の頁数を **「3 pages」** と誤報する（`pypdf` の実測は 88）。頁数を `file` で確認する運用は、この形に対して無力である。**
🔴 **実害の可能性: この束ねを「Pomerol の CDC」として全文検索すると、Saint-Julien の条文や Bourgogne の条文が Pomerol の規定として混入しうる。本 run では別途 13 頁の単独版（`fea1b54f`、md5 `509ac200087a866f8c665334fc3f1577`）を採用してこれを回避した。**
⚠️ **`D-2026-08-08-03` は「本文で AOC 名を読む」と定めているが、**1 頁目だけを読むと通る**。チェックは「ファイル全体に現れる AOC 名の集合が 1 つであること」に強める必要がある。CODEX 候補として記録する。調査はしていない。**

🔴 **(b) `CDX-78` の機構を別の登録簿で**確認した**。ブリーフの latin-1 説ではなく、`grep` のバイナリ判定説が正しい。**
🔍 **HVE 公式 annuaire（`annuaire-des-exploitations-hve-juin-2025.csv`、3 240 226 B、25 329 データ行）に対する実測:**

| コマンド | 結果 |
|---|---|
| **`grep -i -c "conseillante" hve.csv`** | 🔴 **出力なし・exit 1** |
| 🔴 **`grep -c "" hve.csv`（純粋な行数。陽性対照）** | 🔴 **出力なし・exit 1** ← **対照そのものが落ちる** |
| **`LC_ALL=C grep -i -c "conseillante" hve.csv`** | 🔴 **出力なし・exit 1**（ロケールは無関係） |
| 🔴 **`grep -a -i -c "conseillante" hve.csv`** | 🔴 **`1`・exit 0** |
| 🔴 **`grep -a -c "" hve.csv`** | 🔴 **`25446`** |
| **Python `csv` + `encoding='latin-1'`** | 🔴 **同じ 1 行を返す（`grep -a` と完全一致）** |

🔴 **機構をさらに 1 段特定した —— このファイルに **NUL バイトは 1 つも無い**（実測 0 個）。UTF-8 として最初に破綻するのは **オフセット 43、ヘッダ行の `Région` の `é`（0xE9）** である。**
🔴 **すなわち `grep` は「1 行目の不正 UTF-8 バイト」を見てファイル全体をバイナリと判定し、以後**一切の出力を抑止する**。だから `grep -c ""` すら黙る。**
→ 🔴 **ブリーフが Batch 22 に伝えた訂正（「latin-1 が原因ではなく grep のバイナリ判定が原因であり、陽性対照が同じ経路で無効化される」）は、**本 run で別の生産者・別の検索語により再現・追認された**。`LC_ALL=C` が効かないことも追認した。**
🔴 **本 run は登録簿を一度も `grep` で判定していない。すべて Python で明示デコードした。**
⚠️ **CODEX 候補として記録する。調査はしていない。**

🔴 **(c) 公的登録の「名称」検索が屋号では引けない。陽性対照つき。**
🔍 **Agence Bio API `?nom=conseillante` → **`nbTotal: 0`**。`?nom=heritiers nicolas` → **1 件**。`?siret=78196719500012` → **1 件**。**
🔍 **陽性対照: `?nom=yquem` → **2 件**（`SA DU CHATEAU D'YQUEM` ほか）。`nom=` 経路は生きている。**
🔴 **原因は登録名義が屋号と違うことである（🏛 `HERITIERS NICOLAS VITICULTURE` 対 ✅ `Château La Conseillante`）。HVE annuaire では第 3 の名義 `SC HERITIERS NICOLAS` が使われる。**
🔴 **これは (b) と**別の機構**の偽陰性である（エンコーディングではなく名寄せ）。しかも (b) と違い `grep -a` では直らない。**
⚠️ **本プロジェクトの「陰性には陽性対照を」という規律は、**対照が同じ名寄せ経路を通る**場合にも無効化される（屋号で対照を取れば対照も落ちる）。SIRET など安定識別子での再確認を運用に組み込むべきかは設計判断である。CODEX 候補として記録する。**

🔴 **(d) ブリーフが指示した機関名が、公的一覧では別の団体だった。**
🔍 **ブリーフは「Conseil des Vins de Saint-Émilion, Pomerol, Fronsac」を Pomerol の公式団体として挙げた。**
🏛 **実測: FGVB（Fédération des Grands Vins de Bordeaux）の公式 ODG 一覧では、Pomerol の ODG は **`ODG / SV DE POMEROL`（8 rue Tropchaud – 33500 POMEROL、`www.vins-pomerol.fr`、管理組織 QUALI-BORDEAUX）** である。`CONSEIL DES VINS DE FRONSAC` は Fronsac の ODG、`Conseil des Vins de Saint-Emilion` はサンテミリオン系 4 AOC の ODG であり、いずれも Pomerol の ODG ではない。**
🔴 **「Saint-Émilion, Pomerol, Fronsac」を冠する組織は観光ルート／広域プロモーションの枠であって、AOC の管理団体ではない。**本ドシエは ODG を FGVB の公的一覧で同定してから使った。**
⚠️ **形として記録するのみ。**

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09`）

| ドメイン | 判定 | 根拠 |
|---|---|---|
| ✅ 🔴 **`www.la-conseillante.com`** | ✅ 🔴 **採用（造り手署名層）。**2 経路で真正性が閉じた**** | ✅ **(1) `mentions-legales` が発行者番号として **`78196719500012`** を掲げ、住所 `130, Rue de Catusseau 33500 Pomerol`、連絡先 `chateau@la-conseillante.com`、ホスト `Architecte Web – Le Pré Catelan Bat F – 78 allée Jean Jaurès 31000 Toulouse` を名乗る。**<br>🏛 **これは INSEE/RNE の `HERITIERS NICOLAS VITICULTURE` の **siège SIRET と完全一致**する。**<br>🔴 🏛 **(2) さらに独立に、HVE 公式 annuaire の該当行が `Site internet` 欄に **`www.la-conseillante.com`** を刷っている。造り手の自称と公的登録の双方向で一致した** |
| ⚠️ 🏛 **`www.vins-pomerol.fr`** | ⚠️ **限定採用（ODG＝法定の管理団体として）** | 🏛 **FGVB の公式 ODG 一覧が `ODG / SV DE POMEROL ／ 8 rue Tropchaud – 33500 POMEROL ／ www.vins-pomerol.fr` と刷っている（発行者同定はこの経路で行った）。**<br>⚠️ 🔴 **ただし HTTPS 証明書が `*.normatech.org` で、`https://` では接続不能。HTTP のみ。`mentions-legales.aspx` は .NET 例外（HTTP 500）を返し、頁上の自称は取れなかった** |
| ⚠️ **`la-conseillante.com`（www 無し）** | ⚠️ **curl は 403（CDN）。WebFetch は `www` 付きに解決** | **`robots.txt` を curl で読めなかった。UA 偽装による突破は行っていない** |
| ❌ **`laconseillante.com` / `chateau-la-conseillante.com`** | ❌ **不存在** | **TLS の SNI が一致せず、証明書に当該ホスト名が無い。実体無し** |
| 🔴 ❌ **小売・négociant・評論・オークション** | 🔴 **事実源として全面却下** | 🔴 **検索結果に現れたが 1 つも開いていない。本ドシエに 1 語も入っていない**<br>🔴 **Wikipedia は使用していない（プロジェクト全体で禁止）** |

### ✅ 造り手が現に公開しているもの（すべて 2026-08-08 取得）

- ✅ `https://www.la-conseillante.com/en/`（ハブ。9 タブ）
- ✅ `https://www.la-conseillante.com/en/histoire/`（Catherine Conseillan・1871・1880・1900 の組合・ラベル意匠・1921・1960-04-20・1970 年代・2003・2012）
- ✅ `https://www.la-conseillante.com/en/le-domaine-de-la-conseillante/`（🔴 **12 ha・16 区画・4 土壌型・1958 年植樹・`Since 2016` の環境施策・`ISO 14001 and HVE 3 certification within the SME programme`・`More than 80% organic and/or biocontrol products`・`Biodynamic farming and phytotherapy`**）
- ✅ `https://www.la-conseillante.com/en/les-garants-du-style/`（🔴 **Bertrand Nicolas 2001〜／Jean-Valmy Nicolas 2003〜（HEC・Figeac 共同支配人）／Henri Nicolas（家族会）／Marielle Cazaux 2015〜／Patrick Argutti 2001〜／Michel Rolland 2013〜／歴代 Peynaud・Ribéreau-Gayon・Pauquet・Berrouet**）
- ✅ `https://www.la-conseillante.com/en/notre-vin/`（🔴 **`11,79 hectares`・`80% merlot 20% cabernet franc`・`60% Grey clay / 40% Sandy gravel`・`70% new barrels / 27% second-fill / 3% amphoras`・`22 concrete vats`・`3 500 à 4 500 cases`・`30 years`・`7000 vines per hectare`・`0% Sulphites`・2 本のワイン名**）
- ✅ `https://www.la-conseillante.com/en/le-repertoire-des-millesimes/`（🔴 **グラン・ヴァン 17 年分（2001, 2002, 2009–2023）／`Duo` 12 年分（2012–2023）。両方に 2017 が在る**）
- ✅ `https://www.la-conseillante.com/en/telechargement/`（PDF 3 本と画像 14 点の一覧）
- ✅ `https://www.la-conseillante.com/en/mentions-legales/`（🔴 **発行者番号 `78196719500012`**）
- 🔴 ✅ **テクニカルシート（実体取得・`file` で PDF を検証・`pdftotext -layout` で全文読解）:**
  - 🔴 `…/wp-content/uploads/2021/04/Technical-data-La-Conseillante-2017.pdf`（PDF 1.4・1 頁・224 344 B）→ **本ドシエの中核**
  - 🔴 `…/Technical-data-Duo-de-Conseillante-2017.pdf`（PDF 1.4・1 頁・246 602 B）→ 🔴 **`producer_carried` の決定的証拠**
  - `…/Technical-data-La-Conseillante-2016.pdf`（226 733 B）／ `…-2018.pdf`（226 269 B）→ **代用禁止の実測根拠**
  - ✅ `…/2020/11/LaConseillante_FicheGenerique_UK.pdf`（22 977 B）→ **総括シート（`40 000 bottles`・`60-80%` 新樽・`18 months`・`35 years`）**
  - ⚠️ `…/2021/04/La-Conseillante-Primeurs-2020.pdf`（11 頁・228 308 B）→ **2020 年プリムール。本ドシエでは使用していない（対象ヴィンテージが違う）**
- 🔴 ✅ **ラベル／ボトル画像（実体取得・`file` で JPEG を検証・**実際に画像を読んだ**）:**
  - 🔴 `…/2024/06/LA_CONSEILLANTE-scaled.jpg`（1707×2560、250 279 B）→ **`CHATEAU / LA CONSEILLANTE / N 紋章 / POMEROL / HÉRITIERS LOUIS NICOLAS / PROPRIÉTAIRES DEPUIS 1871`**
  - 🔴 `…/2024/06/LA_CONSEILLANTE_DUO-scaled.jpg`（1706×2560、243 689 B）→ **`Duo / DE CONSEILLANTE / 同紋章 / POMEROL / HÉRITIERS LOUIS NICOLAS / PROPRIÉTAIRES DEPUIS 1871`**

### 🏛 公的登録・法令一次資料（すべて 2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Conseillante&per_page=25`** | 🔴 **`total_results: 27`。金融・不動産・地名（`RUE DE CONSEILLANT`）に広く分布** |
| 🏛 **同 `?q=La Conseillante&activite_principale=01.21Z`** | 🔴 **`total_results: 1`。`HERITIERS NICOLAS VITICULTURE`（住所欄が `CHATEAU LA CONSEILLANTE`）のみ** |
| 🔴 🏛 **同 `?q=781967195`** | 🔴 **SIREN / `nature_juridique 6599` / TVA `FR53781967195` / siège SIRET `78196719500012` / NAF `01.21Z` / `nombre_etablissements: 1` / `est_bio: false` / `liste_id_bio: null` / `finances: null` / **`dirigeants` 52 名**（`Gérant` は `NICOLAS BERTRAND HENRI JOSEPH` と `NICOLAS JEAN-VALMY BERNARD` の 2 名のみ）** |
| 🔴 🏛 **`opendata.agencebio.org/api/gouv/operateurs/?siret=78196719500012`** | 🔴 **`nbTotal: 1`。`numeroBio 133614` / Ecocert France / **`ARRETEE`** / `dateEngagement 2017-08-01` / **`dateArret 2018-08-11`** / `130 ROUTE DE CATUSSEAU 33500 POMEROL` / `siteWebs: []`** |
| 🏛 **同 `?siret=38480928100015`（陽性対照）** | **`nbTotal: 1` / `SA DU CHATEAU D'YQUEM`。経路が生きていることの確認** |
| 🔴 🏛 **同 `?nom=conseillante` / `?nom=heritiers nicolas` / `?nom=yquem`** | 🔴 **`0` / `1` / `2`。屋号検索の偽陰性と、その陽性対照（§Canonical Conflict ⑤(c)）** |
| 🔴 🏛 **`static.data.gouv.fr/.../annuaire-des-exploitations-hve-juin-2025.csv`** | 🔴 **3 240 226 B・25 329 データ行。**`SC HERITIERS NICOLAS ; 130 Rue de Catusseau ; 33500 ; Nouvelle-Aquitaine ; Gironde ; POMEROL ; www.la-conseillante.com ; ; VITICULTURE ; NON ; 10/07/2024`**。POMEROL 23 行・ジロンド 2 132 行（陽性対照）。**Python latin-1 で明示デコード。`grep` は一切使っていない**** |
| 🏛 **`www.data.gouv.fr/api/1/datasets/?q=Haute Valeur Environnementale annuaire`** | **現行リソース URL の同定（旧 URL は 146 B の HTML を返した）** |
| 🔴 🏛 **`info.agriculture.gouv.fr/boagri/document_administratif-fea1b54f-…/telechargement`** | 🔴 **AOC Pomerol CDC（2014-08-18 改正版）。PDF 1.4・13 頁・167 521 B・md5 `509ac200087a866f8c665334fc3f1577`。**本文で AOC 名を確認済み**。採用版** |
| 🔴 ⚠️ **同 `-c17fe7fc-…`** | 🔴 **1 頁目は Pomerol（2011 年原始版）だが実体は **88 頁・5 AOC の束ね**。`file` は「3 頁」と誤報。md5 `0fbf1b7caaebf1242979c88c80fc49b2`。参考のみ（§Canonical Conflict ⑤(a)）** |
| 🔴 ❌ **同 `-c512f50d-…` / `-d6b2139e-…`** | 🔴 **本文は `« Bordeaux supérieur »` / `« BORDEAUX »`。**別 AOC。不採用**。md5 `4a5b78ab…` / `36e5389d…`** |
| 🔴 ⚠️ **`extranet.inao.gouv.fr/fichier/4-CDC-Pomerol-PNO.pdf`** | 🔴 **2021 年の**草案**（`Procédure nationale d'opposition`＋`AVERTISSEMENT`）。17 頁・md5 `04971219ad8160766514530733f3dd53`。**法令として使っていない**** |
| 🏛 **`fgvb.fr/wp-content/uploads/2023/01/Annexe-1-Liste-des-ODG-OC-20230109.pdf`** | 🔴 **公式 ODG 一覧。`ODG / SV DE POMEROL ／ 8 rue Tropchaud – 33500 POMEROL ／ www.vins-pomerol.fr ／ QUALI-BORDEAUX`（§Canonical Conflict ⑤(d)）** |
| 🔴 🏛 **`vins-pomerol.fr/pages/fr/vignoble/aoc.aspx`** | 🔴 **`Surface : 813 hectares` ／ `Propriétaires déclarants : 138` ／ **`Pomerol a toujours refusé d'établir un classement.`** ／ `0,7% de la surface du vignoble de Bordeaux` ／ 生産量 2011: 33 580 hl・2010: 30 100 hl ／ 輸出 60%** |
| 🏛 **同 `/pages/fr/vignoble/vignoble.aspx` ／ `/pages/fr/syndicat/syndicat.aspx`** | **ローマ期の 2 街道・ホスピタル騎士団・サンティアゴ巡礼路・1900 年の組合創設** |

### 🔴 TTB COLA —— **本 run で probe した。challenge に遭遇したので停止した**

🔴 **`D-2026-08-07-04` / `D-2026-08-08-02` / `D-2026-08-08-07` に従い、他の生産者・他の agent・他の batch から何も継承せず、自分で叩いた。**

| probe | エンドポイント | 結果 |
|---|---|---|
| 🔴 **陽性対照** | **`GET https://www.ttb.gov/`** | 🔴 **HTTP 200 / 118 520 B / `<title>Home | TTB: Alcohol and Tobacco Tax and Trade Bureau</title>`。**正常な本物の頁**。すなわち TTB そのものは到達可能である** |
| 🔴 **A** | **`GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 46 754 B / md5 `11773e8ca36246141d67edcdfc7886bd`。**本文に `TSPD` ×5、`captcha` ×2、`CAPTCHA` ×2、`image/png` ×3、`Audio` ×6、`support ID` ×2。F5/BIG-IP の TSPD interstitial**（`window["bobcmn"]` を含む難読化 JS）** |

🔒 🔴 **CAPTCHA に遭遇したため、この経路を**その時点で停止した**。解答も回避も試みていない。検索の POST も `publicFormDisplay` も**一度も叩いていない**。**
🔴 **したがって COLA については **not retrieved** と記録する。**not registered ではない。**
🔴 ⚠️ **`CDX-46` / `D-2026-08-08-07`（session-scoped）への本 run の寄与: **陽性対照 `www.ttb.gov` は 200 で正常だったのに、`ttbonline.gov` の COLA 基点は challenge を返した**。すなわち「TTB 全体が落ちている」のではなく「COLA だけが challenge を出している」状態が、本 session に確かに存在した。バイト数 46 754 B は Batch 21 が報告した 43.7–48.3 KB のレンジに収まる。⚠️ **形として記録するのみ。一般化しない。****

### 🔴 意図的に取得しなかった URL

| URL | 理由 |
|---|---|
| 🔴 **`la-conseillante.com/en/where-to-find-our-wines/` の先にある輸入元・小売** | 🔴 **小売・流通。`§2d` により事実源として使用しない。頁自体を開いていない** |
| 🔴 **`wine-searcher.com` / `thewinecellarinsider.com` / 各種評論・オークションサイト** | 🔴 **アグリゲータ・評論。検索結果に現れたが 1 つも開いていない** |
| 🔴 **`en.wikipedia.org` の該当項目** | 🔴 **Wikipedia はプロジェクト全体で禁止** |
| ⚠️ **`la-conseillante.com` の Twitter / Facebook / Instagram（`@laconseillante`）** | ⚠️ **造り手のアカウントだが、SNS は署名層として本シリーズで採用していない。開いていない** |
| ⚠️ **`La-Conseillante-Primeurs-2020.pdf`（取得済みだが未使用）** | ⚠️ **2020 年ヴィンテージの資料であり、本件の 2017 とは無関係。**取得はしたが内容を本文に一切引いていない**（`_sources` には残してある）** |
| ⚠️ **`Duo` の 2012–2016 / 2018–2023 各年シート** | ⚠️ **時間内に取得していない。**「取得しなかった」であって「存在しない」ではない**** |
| ⚠️ **ISO 14001 / SME プログラムの認証登録簿** | ⚠️ **照会先を特定できていない。造り手の自称（日付なし）のまま保存した** → §Open Questions 5 |
| ⚠️ **`CDX-45` に該当する ToS 制限** | 🔴 **本 run では **1 件も遭遇しなかった**。取得したドメイン（`la-conseillante.com`・`recherche-entreprises.api.gouv.fr`・`opendata.agencebio.org`・`static.data.gouv.fr`・`info.agriculture.gouv.fr`・`extranet.inao.gouv.fr`・`fgvb.fr`・`vins-pomerol.fr`）のいずれについても、複製を禁ずる ToS 文言に当たっていない。**法的解釈は一切行っていない** |

**キャッシュ先**: `research/producers/_sources/chateau-la-conseillante/`（gitignored）
（`insee_*.json` ／ `agencebio_*.json` ／ `hve/hve.csv` ／ `inao/cdc_*.pdf` ＋ `*.txt` ＋ `extranet_pomerol.pdf` ／ `tech/tech_2016|2017|2018.pdf` ＋ `.txt` ＋ `duo_2017.pdf` ＋ `LaConseillante_FicheGenerique_UK.pdf` ＋ `La-Conseillante-Primeurs-2020.pdf` ／ `labels/*.jpg` ＋ `*_top.png` `*_label.png` `duo_bottom.png` ／ `cola/probeA.html` `pc_ttbgov.html` ／ `odg_list.pdf` ／ `vinspomerol.html`）

---

## Confidence

reached_70: YES
estimated_completeness: 88%
confidence: Medium-High

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **瓶詰め法人を SIREN `781967195` / SIRET `78196719500012` で確定し、`nature_juridique 6599`・単一拠点・法人社員ゼロまで押さえた。**🔴 **`dirigeants` 52 名を全数取得し、2 名の `Gérant` が造り手の自称する共同支配人と人名レベルで一致することを確認した。**🔴 **ドメイン真正性を「造り手の mentions légales が刷る SIRET」と「HVE 公的 annuaire が刷るドメイン」の**双方向**で閉じた。**⚠️ **持分比率は登録が公表しないので unconfirmed（Rieussec と同じ制約）** |
| ✅ **Overview** | ⚠️ **Medium-High** | ✅ **面積・区画数・土壌・植栽比率・所有史が造り手の現行文で取れた。**⚠️ **面積が 3 通り、平均樹齢が 2 通り、年産が 2 通りに割れており（`CDX-30`）、どれも丸められない** |
| ✅ **History** | ✅ **Medium-High** | ✅ **18 世紀の Catherine Conseillan から 2015 年の Cazaux 就任まで、造り手の年表が連続している。**🔴 **1900 年の組合創設を ✅ 造り手・🏛 ODG・🏛 AOC 法令の 3 系統で一致確認した。**⚠️ **1960-04-20 の会社設立は造り手の自称のみで、企業登録が裏づけていない。Catherine Conseillan の取得年も「約 300 年前」の概数どまり** |
| 🔴 **Location** | 🔴 **High** | 🔴 **AOC Pomerol の CDC を 5 候補すべて本文検分し、2 件が別 AOC、1 件が草案、1 件が**5 AOC 束ね**であることを摘出したうえで単独版を採用した。**🔴 **「ポムロールに格付けが無い」を法令の全文走査（`classement` は déclassement のみ）と ODG の明文の 2 系統で確定した。**🏛 **813 ha / 138 軒 / 地質・気候まで institutional で取れた** |
| 🔴 **Farming** | 🔴 **High** | 🔴 **Agence Bio を SIRET 完全一致で引き（陽性対照つき）、**`ARRETEE` と `dateArret 2018-08-11` という中止の事実**まで取った。**🔴 **HVE を公式 annuaire 25 329 行から Python latin-1 デコードで確認し（`grep` を一切使わず）、POMEROL 23 行・ジロンド 2 132 行の陽性対照を取った。**🔴 **2017 年収穫と 3 認証の時系列を確定した。**⚠️ **ビオディナミの範囲・ISO 14001 の日付は取れていない** |
| 🔴 **Winemaking** | 🔴 **High** | 🔴🔴 **対象ヴィンテージ（2017）の造り手一次文書が完全に存在し、収穫日・浸漬・槽・樽・熟成月数・最終ブレンド・収量・アルコール・総酸・pH をすべて取得した。**🔴 **さらに 2016・2018 を並べて「年で動く」ことを実測し、現行サイトの記述（アンフォラ 3%）が 2017 には当たらないことを確定した。**⚠️ **年産だけが造り手内部で食い違う** |
| ⚠️ **Style** | ⚠️ **Medium** | 🔴 **2017 についての造り手の評言が 1 文だけ存在し、それを正確に引いた。**⚠️ **1 文しかない。第三者は使えないので、それ以上の官能記述は書いていない。**🔴 **2016・2018 の豊かな記述を 2017 に流用していない**（流用すれば見かけは厚くなるが嘘になる）** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **`_parts.label = null` を `absent` と、**ラベル実物 2 枚＋節内 60 行＋隣接節の陽性対照 4 本**で決着させた。**🔴 **レンジが 2 本しかないこと、その 2 本が同一 AOC であること、造り手の 2017 シートのフッターが同一であることを実測し、`producer_carried` の残存曖昧さを正確に切り分けた。**⚠️ **どちらのワインかは物理ラベルでしか決まらない** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 件全走査で absent everywhere を確定し、collision 3 件の**実際のフィールド**（`obp_note` / `obp_note_en`）を特定した。**🔴 **`CDX-78` の機構を別の登録簿で再現し、NUL 不在・ヘッダ行の 0xE9 まで特定してブリーフの訂正を追認した。**🔴 **BO-AGRI の束ね PDF という新種の罠、屋号検索の偽陰性、ODG の誤同定を、いずれも陽性対照つきで記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say 11 項目。格付けを言わせない、認証を 2017 に結ばせない（かつ逆方向にも言わせない）、現行の醸造値を 2017 に当てさせない、セカンドと断定的に区別させない、Figeac を系列と言わせない、の 5 経路を塞いだ** |
| **総合** | 🔴 **Medium-High — staff-usable。reached_70: YES（~88%）。** | 🔴 **本ドシエは Batch 21 の Rieussec より高い。理由は 1 つ、**対象ヴィンテージの造り手一次文書が存在した**ことである。**<br>**卓上で言えるのは「ポムロールに格付けは無い」「1871 年からニコラ家、ラベルにそう刷ってある」「2017 は霜の年で、火とヘリコプターで守った」「メルロ 85 / カベルネ・フラン 15、13.5 度、収量 34.5」まで、すべて造り手か法令か ODG で裏が取れている。**<br>**欠けているのは ① どちらのワインか（物理ラベルで決着する）、② ビオディナミ・ISO 14001 の範囲と日付、③ 年産の確定値、④ COLA、⑤ 2017 の官能記述が 1 文しかないこと。**<br>🔴 **①③④ は「言わない」で回避でき、② は照会先が特定できていない。⑤ は造り手が書いていないという**証明された不在**であって、調査の手抜きではない。** |

---

## Open Questions

1. 🔴 **【物理ラベル・タスク】目の前のボトルは `Château La Conseillante` か `Duo de La Conseillante` か。**
   🔴 **メニューの `La Conseillante / Pomerol / 2017` は両方と整合する。造り手の 2017 年テクニカルシートさえフッターが同一なので、**紙の上では決まらない**。**
   🔴 **ラベルの一番上の行を読めば 1 秒で決まる —— `CHATEAU LA CONSEILLANTE` か `Duo` か。**
   🔴 **`$875` はグラン・ヴァンを示唆するが、価格は証拠として弱い（`chateau-rieussec.md` Open Question 1 と同じ扱い）。**

2. ⚠️ **畑の面積・平均樹齢は結局いくつか。**
   ⚠️ **面積: ✅ `11,79 ha`（ワイン頁）／ ✅ `12 ha`（畑頁）／ ✅ `11,8 ha`（2017 シート）。**
   ⚠️ **平均樹齢: ✅ `30 years`（サイト）／ ✅ `35 years`（2016・2017・2018 の 3 シートすべて）。**
   ⚠️ **シート側は 3 年連続で `35 years` のまま更新されていないので、**シートの値が固定文言である可能性**もある。どちらが現況かを述べる資料に到達していない。**

3. ⚠️ **年産は 4 万本か、4.2〜5.4 万本か。**
   ⚠️ **✅ 総括シート `40 000 bottles` ／ ✅ 現行サイト `3 500 à 4 500 cases per vintage`。**
   ⚠️ **前者がグラン・ヴァンのみ、後者が `Duo` 込みなのかもしれないが、造り手はどちらの範囲かを書いていない。**

4. ⚠️ **`0% Sulphites` は何に対する 0% か。**
   ✅ **✅ 現行サイトの「ワイン」頁に数値として掲げられているが、説明が 1 語も無い。**
   🔴 **ワインの亜硫酸無添加を意味する記述はどこにも無い。誤読すると重大な虚偽になるので、裏が取れるまで使わない。**

5. ⚠️ **`ISO 14001` と `HVE 3` は、いつ取得され、2017 に届くのか。**
   ✅ **造り手は `Since 2016, La Conseillante has implemented a series of undertakings` ／ `ISO 14001 and HVE 3 certification within the SME programme` と書くが、**取得年月日を書いていない**。**
   🔴 🏛 **一方 HVE 公式 annuaire の認証日は `10/07/2024` である。造り手の「SME 枠の HVE 3」と annuaire の 2024 年が同じ認証を指すのか、SME（Système de Management Environnemental）の集団認証と個別認証が別物なのかが不明である。**
   ⚠️ **ISO 14001 の認証登録簿の照会先を本 run では特定できていない。**

6. 🔴 **有機転換はなぜ 1 年で中止されたのか（2017-08-01 → 2018-08-11）。**
   🏛 **Agence Bio は `dateArret` を持つが理由を持たない。`dateSuspension` は null なので、**制裁による停止ではなく自主的な取り下げ**と読めるが、断定しない。**
   ✅ **造り手のサイトは有機転換に一度も言及していない（`Biodynamic farming and phytotherapy` とは書くが `organic certification` とは書かない）。**
   🔴 **2017 は霜の年であり、その後 2018 はボルドーでベト病が激しかった年として知られるが、**因果を述べる一次資料に到達していない**。推測を書いていない。**

7. 🔴 **`Duo de La Conseillante` の正しい名前はどれか。**
   ⚠️ **✅ サイト本文 `Duo de La Conseillante` ／ ✅ PDF ファイル名 `Duo-de-Conseillante` ／ 🔴 実物ラベル `Duo` ＋ `DE CONSEILLANTE`。**
   🔴 **かつ `Duo` は 2012 年が初ヴィンテージ（millésime 一覧の実測）だが、造り手の沿革頁は `Duo` の創設に 1 語も触れていない。**

8. 🔴 **【工学】BO-AGRI の「複数 AOC 束ね PDF」に、`D-2026-08-08-03` をどう強化するか。**
   🔍 **`c17fe7fc` は 1 頁目が正しく `« POMEROL »` でありながら、実体は 88 頁・5 AOC の束ねだった。`file` は頁数を「3」と誤報した。**
   🔴 **「本文で AOC 名を読む」を 1 頁目で済ませると通り抜ける。「ファイル全体に現れる AOC 名の集合が単一であること」に強めるべきかは設計判断である。CTO に上げる。**

9. 🔴 **【工学】屋号で公的登録を引いた 0 件を、どう扱うか。**
   🔍 **Agence Bio `?nom=conseillante` は 0 件、`?nom=heritiers nicolas` は 1 件、SIRET 指定は 1 件。陽性対照 `?nom=yquem` は 2 件で経路は生きている。**
   🔴 **`CDX-78`（エンコーディング）とは**別の機構**の偽陰性であり、`grep -a` では直らない。屋号と登記名が違う生産者（ボルドーでは多数）に対して、陽性対照を屋号で取ると対照も同時に落ちる。**
   🔴 **SIRET など安定識別子での再確認を運用に組み込むべきかは設計判断である。CTO に上げる。**

10. 🔴 **canonical にポムロールを何軒入れるか。**
    🔍 **canonical の 383 生産者にポムロールの生産者は **0 軒** である。canonical がポムロールを知っているのは `bordeaux-vintage-*-guide` の散文の中だけである。**
    🔍 **一方 OBP は同じ節でポムロールを 3 本売っている（Clinet 2017 / Evangile 2018 / La Conseillante 2017）。**
    🏛 **ポムロールは 813 ha・申告所有者 138 軒。canonical の設計上、アペラシオンの軒数を基準に埋めるのか OBP の在庫を基準に埋めるのかは方針判断である。**
