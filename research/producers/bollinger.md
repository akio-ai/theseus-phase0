# Bollinger

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 4 件存在する。928 レコードの export 全体を機械走査し、
> レコード全文（JSON 全体）への部分一致で文字列 `bolling` を持つのは 7 件、そのうち `producer` 欄が `Bollinger` であるものは
> **4 件**であることを実測した。残り 3 件は**別の生産者の英語散文**の中に `Bollinger` の語があるだけである
> （`dom-perignon-2013` `dom-perignon-2010` `alfred-gratien-brut-nv`）。OBP は 2 行。**
> 🔒 **canonical も `REGISTER.md` も intake も migration も docs/state も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.champagne-bollinger.com` 本体・同ドメイン配信の公式 PDF とボトル画像）
> `📄` **生産者著作だが現行サイトから消えている資料** —— **Internet Archive 経由で回収した蔵の旧 fiche technique 2 件**
> `🏛` **公的登録簿／規制一次資料** —— **`recherche-entreprises.api.gouv.fr`（INSEE・RNE）／Agence Bio opendata（Ecocert France FR-BIO-01）／
>    委任規則 (EU) 2019/33 附属書 III A 部（EUR-Lex `CELEX:32019R0033`）／Verisign RDAP／TTB COLA（**到達失敗**）**
> `🏢` **親会社／グループの公表資料** —— 🔴 **本件では**一件も得られていない**。§Identity と §Open Questions 4 を見よ**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 一次資料: **`https://www.champagne-bollinger.com/`**
> 走査元: 🔴 **`robots.txt` は**存在しない**（`https://www.champagne-bollinger.com/robots.txt` は **HTTP 404**、
> 本体は SPA の 404 頁 339,824 B）。したがって `Disallow` は 0 件であり、取得を禁じられた経路は無い。**
> **`sitemap.xml`（76,446 B）は取得でき、`<loc>` **207 件**を機械列挙した —— 言語別に **FR（接頭辞なし）153 / EN 27 / JA 27**。**
> 🔴 **そのうち **FR 21 頁**を選択取得した（本文合計 **177,241 字**・共通ヘッダ／フッタを含む）。
> 🔴 **全 153 頁の一括取得は**意図的に行っていない**。理由は直下の `CDX-45` である。**
> **さらに Internet Archive CDX で `champagne-bollinger.com*` の全履歴 **9,572 行**を列挙し、
> 現行サイトから消えた 📄 fiche technique 2 件（`SC-FR.pdf` / `Fiche technique PN VZ16-EN.pdf`）を回収した。**
>
> 🔴🔴 **`CDX-45` は本件で**再発した**。しかも Philipponnat（Batch 18・不成立）とは**逆向き**である。**
> 🔴 **`robots.txt` が**存在しない**（＝機械可読の制限は 0）のに対し、`/cgu/` と `/mentions-legales/` は
> **データベース sui generis 権に基づく体系的抽出の禁止条項**を持つ。逐語（データとしての引用）——
> 「**Conformément aux dispositions du Code de la propriété intellectuelle sur le droit d'auteur et le droit sui generis
> des bases de données, l'extraction et/ou la réutilisation de la totalité ou d'une partie qualitativement ou
> quantitativement substantielle des éléments et contenus du Site … ainsi que l'extraction ou la réutilisation
> **répétée et systématique** de parties qualitativement ou quantitativement non substantielles … est strictement interdite.**」**
> 🔴 **すなわち ToS は robots.txt（不在＝無制限）より**厳格**である。`CDX-45` の成立条件をそのまま満たす。**
> 🔒 **本書は法的解釈を一切行わない。条項をデータとして記録し、**Akio の裁定は未決である**と述べるにとどめる。**
> 🔴 **本書が取った運用上の措置（裁定ではなく保守側への回避）：①sitemap 153 頁の一括取得を行わず、
> OBP 2 行の解決に必要な **21 頁**に限定した ②蔵の文章を長文引用していない ③本書の否定的計数
> （「0 件」の主張）はすべて**この 21 頁の範囲**と明示する。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— 行 2 `PN VZ15` の `2015` は**ヴィンテージ宣言ではない**。蔵の言葉で決着した。**
> ✅ 🔴 **蔵の `/vin/pn-vz15/` は逐語でこう書く ——
> 「**PN VZ 15 est un **assemblage** constitué de 100% de pinot noir avec pour cru principal Verzenay. Il est associé à
> d'autres villages de la Montagne de Reims comme Aÿ, Bouzy et Tauxières. **L'année 2015 est le socle de cet assemblage
> mais les vins de réserve contribuent** à l'intensité aromatique exceptionnelle du vin, liée notamment à l'utilisation
> de Pinots Noirs élevés en magnums pendant presque 10 ans.**」**
> 🔴 **`socle`（土台）＋`vins de réserve`（リザーヴワイン）＝**複数収穫年のアッサンブラージュ**である。
> 単一収穫年のワイン（millésime）ではない。**
> 📄 ✅ 🔴 **決定的な裏づけ：蔵自身の fiche technique が欄名として **`Base wine: 2016.`** と書く
> （`Fiche technique PN VZ16-EN.pdf`・282,808 B・md5 `f09e1ab3d631041553f237965babc57f`）。
> **蔵は `Vintage` ではなく `Base wine` という欄名を選んでいる。**これは記述ではなく**欄設計**であり、蔵の意図の直接証拠である。**
> ✅ 🔴 **ラベル実読（5 倍拡大）による裏づけ —— **年号は刷られていない**。**
> 🔴 **フロントラベルの記載は上から `CHAMPAGNE BOLLINGER`（金・セリフ）／`PN` 大書＋右肩に `VZ` の下に `16`／
> 最下段に `PRODUCE OF FRANCE` `ÉLABORÉ PAR BOLLINGER · AŸ · FRANCE`、右下に **`BRUT`**。
> **4 桁の年号はどこにも無い。数字は キュヴェ名の内部の `16` だけである。****
> ✅ 🔴🔴 **同一蔵・同一ページ内の**対照実験**が取れた —— 同じ `/vin/pn-vz15/` 頁の「A découvrir aussi」に並ぶ
> `La Côte aux Enfants Champagne 2012` のラベルは、**`LA CÔTE AUX ENFANTS` の下に `2012`、さらに `AŸ · GRAND CRU`** と刷る。
> → 🔴 **同じ蔵で、本当にヴィンテージのワインは 4 桁を刷り、クリュ階級も刷る。PN シリーズは**どちらも刷らない**。**
> → 🔴🔴 **本書の判定：OBP 行 2 の `source_vintage_raw: "2015"` は「ラベル上のヴィンテージ」ではなく
> **キュヴェ名 `VZ15` の内部に埋め込まれたベース年**をメニューが年欄に転記したものである。
> したがって `vintage_state` は、この行については**ヴィンテージ欄としては意味を持たない**。**
> ⚠️ 🔴 **`V-2`/`V-3` 形状の判定：Bollinger は**該当する。ただし Philipponnat とは向きが逆である**。**
> 🔴 **Philipponnat の `L.V.` は「同じヴィンテージが 2 度出る」ため第 4 キーが要る型だった。
> 本件は「**ヴィンテージ欄に入っている値がヴィンテージではない**」型である。鍵が足りないのではなく、**鍵の意味が違う**。**
> ✅ 🔴 **そして canonical は**すでにこれを正しくモデル化している** ——
> `bollinger-pn-vz19` の `vintage` は **`"NV (Base: 2019)"`**、`bollinger-pn-ayc18` は **`"NV (Base: 2018)"`**。
> **設計は存在する。欠けているのはレコードだけである。**（→ §Canonical Conflict ①）**
> 🔒 **`REGISTER.md` には一切書いていない。形状の報告のみ。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— canonical は Bollinger について**過少**である。しかも「真の欠落」と「到達不能」が混在する。**
> 🔍 🔴 **matcher の evidence 逐語「`'Bollinger' の canonical キュヴェ 4 件に一致無し: 'PN VZ15'`」は**正確**である。
> 実測でも `producer == "Bollinger"` は 4 件ちょうどであった。Krug / Dom Pérignon 型の
> 「evidence が canonical の実保有量を過少に述べる」誤りは本件では**発生していない**。**
> ✅ 🔴 **一方、蔵は現在 PN シリーズを **7 版**公開している（`/la-collection/bollinger-pn/` と `sitemap.xml` の機械列挙で確定）——
> `PN VZ15` `PN VZ16` `PN TX17` `PN AYC18` `PN VZ19` `PN TX20` `PN AYC21`。canonical はうち **2 版**しか持たない。**
> → 🔴 **`PN VZ15` は**真の gap** である。Abreu / Soter の「生産者が過少表現」型ではなく、
> 「**シリーズの一部だけが取り込まれた**」型である。**
> ⚠️ 🔴 **ただし同じ蔵に「gap ではなく**到達不能**」の例が同居する ——
> 蔵は `La Côte aux Enfants` を**2 系統**持つ：`/vin/cote-enfants-2015|2016|2019`（**スティルの Coteaux Champenois**）と
> `/vin/cote-enfants-champagne-2012…2016`（**シャンパーニュ**）。canonical が持つのは後者
> （`bollinger-cote-aux-enfants-2013` / `name: La Côte aux Enfants Champagne`）である。
> **2 つはキュヴェ文字列の内部でしか違わない。`La Côte aux Enfants 2013` を「欠落」として追加すれば重複を作る。****
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— dosage は 6 生産者連続で汚染された。**ただし本件の汚染源は特定できた ——
> **蔵自身が言語版ごとに違う数字を出している**。**
>
> | 出典 | Special Cuvée の dosage |
> |---|---|
> | ✅ 🔴 **蔵 FR `/vin/special-cuvee/`** | 🔴 **`Son dosage est modéré, **entre 6 à 7 grammes par litre**.`** |
> | ✅ ⚠️ **蔵 EN `/en/wine/special-cuvee/`** | ⚠️ **`moderately dosed at between **7 and 8** grams per litre`** |
> | ✅ ⚠️ **蔵 JA `/ja/product/special-cuvee/`** | ⚠️ **`ドサージュは1リットルあたり**7〜8グラム**と控えめです`** |
> | 📄 ⚠️ **蔵の旧 fiche（2014 年頃・Archive）** | ⚠️ **`Dosage : modéré, **8 à 9 grammes par litre**.`** |
> | 🔍 🔴 **canonical `bollinger-special-cuvee`** | 🔴 **`Brut — **7-8 g/L**`** |
>
> 🔴 **ブリーフ規則「FR / EN が食い違うときは FR を取る」に従えば、蔵の値は **6 à 7 g/l** である。
> canonical の `7-8 g/L` は **EN / JA 版と一致し、FR 版と食い違う**。→ **canonical は誤り（FR 基準）**。**
> 🔴 **同時にこれは Batch 16 の「生産者自身の資料が自己矛盾」の再現であり、
> かつ Batch 8 Coulée de Serrant 型（EN 版が別の数字を持つ）の**明確な陽性例**である。
> Philipponnat では EN と FR が完全一致して陰性だった。本件は陽性である。**
> ✅ 🔴 **陽性対照（抽出が正しいことの確認）：`PN VZ15` は FR も EN も **7 grammes / 7 grams** で完全一致する。
> 食い違いは Special Cuvée に固有であって、抽出手順の産物ではない。**
> 🔴🔴 **そして本書は**連続記録を正直に折る** —— PN 系の canonical 2 件の dosage は**正しい**：**
>
> | レコード | canonical | ✅ 蔵 FR | 判定 |
> |---|---|---|---|
> | **`bollinger-pn-vz19`** | `Brut — 6 g/L` | ✅ **`son dosage est modéré : 6 grammes par litre`** | ✅ **正しい** |
> | **`bollinger-pn-ayc18`** | `Brut — 6 g/L` | ✅ **`son dosage est modéré : 6 grammes par litre`** | ✅ **正しい** |
> | **`bollinger-cote-aux-enfants-2013`** | `Extra Brut — 4 g/L` | ⚠️ **2013 年版の頁は現行サイトに無い（2012・2014・2015・2016 のみ）。検証不能** | ⚠️ **未検証** |
> | 🔴 **`bollinger-special-cuvee`** | 🔴 **`Brut — 7-8 g/L`** | ✅ 🔴 **`entre 6 à 7 grammes par litre`（FR）** | 🔴 **誤り（FR 基準）** |
>
> → 🔴 **Billecart-Salmon 19 件・Roederer・Laurent-Perrier・Krug・Philipponnat に続く 6 例目ではあるが、
> **「シャンパーニュの canonical は dosage が常に汚染されている」という一般化は本件で反証された**。
> 汚染されたのは **EN 頁から作られた 1 レコードだけ**である。**
> → 🔴 **より有用な仮説への差し替えを提案する：**汚染の相関は「シャンパーニュであること」ではなく
> 「**canonical レコードが蔵の EN 版から作られたこと**」である。本件はその識別に使える。**
>
> 🔴 **`Brut` の法定帯 —— 2 行とも適合する。Krug の先例がそのまま当てはまる。**
> 🏛 **委任規則 (EU) 2019/33 附属書 III A 部を EUR-Lex から実取得し、逐語で確認した ——
> `brut` は「**If its sugar content is less than 12 grams per litre.**」、`extra brut` は「**between 0 and 6**」。**
> 🔴 **Special Cuvée 6〜7 g/l ／ PN VZ15 7 g/l。**どちらも 12 未満であり `Brut` に適合する。
> かつどちらも 6 を超えるので `Extra Brut` は名乗れない。メニューの `Brut` は 2 行とも**正しい**。**
> ✅ 🔴 **ラベルにも `BRUT` が刷られている（PN の 5 倍実読）。**
> 🔴 **Krug の先例（`Brut` を数値宣言なしで刷ることはメニューの瑕疵ではない）を本件でも適用する —— **瑕疵なし**。**
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— Batch 18 型の「publishing regression」が起きている。**
> 📄 🔴 **Internet Archive CDX 9,572 行の機械列挙で、蔵が**かつて キュヴェごとの fiche technique PDF を配信していた**ことを確認した ——
> `SPECIAL CUVEE-FR.pdf` / `-EN.pdf`（2021 年時点）、`Fiche technique PN VZ16-EN.pdf`（2021 年）、
> `LGA 2004/2005/2007/2008/2012`、`BOLLINGER R.D. 2002/2004`、`VVF 2006/2007/2008/2009/2010`、`BOLLINGER ROSE` ほか多数。
> FR / EN / IT の複数言語で配信されていた。**
> 🔴 **現行サイトが配信する PDF は **1 件のみ**である（`bollinger25_rapport_durabilite.pdf`・4,626,367 B・サステナビリティ報告書）。
> **キュヴェ別 fiche technique はすべて消えている。****
> → 🔴 **これが本ドシエの数値層が Philipponnat（fiche 29 件）より薄い**構造的な理由**である。
> 取得努力の不足ではなく、**蔵が公開をやめた**。**
>
> 🔴 **農法 —— 本件は Philipponnat と**正反対**である。「登録簿の方が蔵より多くを語る」。**
> 🏛 🔴 **Agence Bio opendata（`?siret=33459477700016`）：`numeroBio 37260` / `gerant: Charles-Armand de Belenet` /
> 認証機関 `Ecocert France`（`FR-BIO-01`） / `etatCertification: ENGAGEE` / **`datePremierEngagement: 2022-07-21`** /
> 🔴 **`activites: [{"nom": "Production"}]`**（＝Philipponnat の `Préparation` と違い**栽培側**） /
> `productions: [{"nom": "Raisin de cuve", états: AB / C1 / C2 / C3 / CS}]`（＝**転換各段階が混在**） /
> 活動地は `Avenay-Val-d'Or` `Cuis` `Louvois` `Verzenay` `Aÿ-Champagne(16 rue Jules Lobet)` の 5 か所。**
> 🏛 **陽性対照：同 API に `?nom=drappier` を投げると 3 件を SIRET つきで正しく返す。到達失敗ではない。**
> 🏛 **`recherche-entreprises` 側の `complements` にも `est_bio: true` が立つ（2 経路一致）。**
> ⚠️ 🔴 **ところが蔵は自分では**一言も言っていない** —— 取得した FR 21 頁 177,241 字で
> `biologique` **0 件** / `agriculture bio` **0 件**。`/durabilite/` が bio に言及するのは
> 「**買いブドウ供給者を VDC または HVE の認証に向けて伴走する**」という**他者についての記述**だけである。**
> → 🔴 **Philipponnat は「蔵が語り、登録簿が縮小した」。Bollinger は「**登録簿が語り、蔵が黙る**」。逆型である。**
> 🔴🔴 **Batch 10 ルールの発動：`datePremierEngagement 2022-07-21` は
> ①行 2 のベース年 **2015 年の収穫の 7 年後** ②行 1 は **NV でロット年が非公表**（下記）。
> → **2 行とも、農法認証をどちらの方向にも主張してはならない。**「オーガニックです」も
> 「当時は認証がありませんでした」も駄目である。**
>
> 🔴 **Special Cuvée（行 1）について蔵が公表していないもの —— **ロットを日付づける情報が一切無い**。**
> 🔴 **取得した FR 21 頁と 📄 旧 fiche を機械検索した結果：**デゴルジュマン日 0 件 ／ ロット番号 0 件 ／
> ベース年（vendange の年）0 件 ／ リザーヴワインの年別組成 0 件 ／ アルコール度数 0 件**。**
> ✅ **蔵が言うのは比率と期間だけである ——「**une majorité de vins de réserve, conservés pour partie en magnums entre 7 à 15 ans**」
> 「**un temps de maturation en cave plus de deux fois supérieur aux règles de l'Appellation**」。**
> → 🔴 **ブリーフ問 3 の答え：**転記できるものは何も無い**。
> 日付のないメニュー行に日付を与える材料は、蔵の側に存在しない。**ヴィンテージを捏造しない。****
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Bollinger`。表記ゆれ 0。`source_quality_flags` は 2 行とも空** |
| **Canonical Name** | 🔍 **`Bollinger`**（4 レコードすべての `producer` 欄。表記ゆれ 0） |
| 🔴 **蔵の正式表記** | ✅ **散文・キュヴェ名では `Bollinger` 単独（`Bollinger PN` `Bollinger R.D.` `Bollinger Rosé`）。**<br>✅ **法人名・ラベル・`<title>` では `Champagne Bollinger`。全頁の `<title>` は `… \| Champagne Bollinger`、著作権表示は `© 2026 Champagne Bollinger`** |
| 🔴 **ラベル上のブランド名** | ✅ 🔴 **`CHAMPAGNE BOLLINGER`（`CHAMPAGNE` はレタースペースつき小、`BOLLINGER` が金のセリフ体で大）。5 倍拡大で実読**<br>🔴 **その上のガラス面に英国王室御用達紋章 —— `BY APPOINTMENT TO H.M. QUEEN ELIZABETH II / PURVEYORS OF CHAMPAGNE / CHAMPAGNE BOLLINGER S.A.`**<br>🔴 **ネックのキャップシールに `1829`**<br>🔴 **PN のラベル下段：左に容量／度数、中央に `PRODUCE OF FRANCE` `ÉLABORÉ PAR BOLLINGER · AŸ · FRANCE`、右に **`BRUT`****<br>⚠️ 🔴 **実読できたのは `PN VZ 16` のラベルである。**`PN VZ15` そのもののラベル画像は蔵のサイトに存在しない**（下記 ⚠️ 参照）** |
| 🔴 **法人名（SIRET 粒度）** | 🏛 ✅ 🔴 **`CHAMPAGNE BOLLINGER`**<br>🏛 **SIREN `334594777` ／ **SIRET `33459477700016`**（siège・`etat A`）／ NAF `11.02A`（Champagne 製造）／ nature juridique `5599`（SA à conseil d'administration）／ `date_creation` `1986-01-27`**<br>✅ **蔵の `/mentions-legales/` の自己申告：「**Champagne Bollinger – Société anonyme immatriculée auprès du Registre du Commerce et des Sociétés de Reims sous le numéro **334 594 777**, dont le siège est sis **16, rue Jules Lobet – BP 4 – 51160 Aÿ FRANCE** … n° TVA : **FR 19 334 594 777** … Capital social : **4 480 000 €** … n° Siret : **334 594 777 000 16****」**<br>🔴 **→ RCS・SIRET・TVA の 3 つが 🏛 登録簿と**完全一致**する。サイト真正性ゲートはこれで通過（`D-2026-08-05-09` 準拠）**<br>🔴 **`CDX-40` チェック：canonical の producer 文字列 `Bollinger` は ①ラベル（5 倍実読 `CHAMPAGNE BOLLINGER`）②全頁 `<title>`（`Champagne Bollinger`）③`/mentions-legales/` の法人名 ④🏛 登記名 `CHAMPAGNE BOLLINGER` のすべてに実在の証拠経路を持つ。**`CDX-40` 陰性**。**蔵自身も散文とキュヴェ名では `Bollinger` 単独を使う**ので、短縮形の採用も蔵の用法に一致する** |
| ⚠️ 🔴 **同名の別法人（`CDX-43`）** | 🏛 🔴 **姓 `Bollinger` の法人は登録簿全体で **263 件**。**うちシャンパーニュの蔵は **1 件のみ**である<br>🏛 **NAF `11.02A`（Champagne 製造）で `bollinger` を検索すると **2 件**しか返らない —— `CHAMPAGNE BOLLINGER`（`334594777`・稼働）と `SA LANGLOIS CHATEAU`（`665880530`・**閉鎖 `etat C`**・Saumur・NAF `11.02B`）**<br>🏛 ⚠️ **他の 261 件はほぼすべて**アルザス・ロレーヌ圏の同姓の自然人／小企業**である（`67`・`68`・`57`・`88` 番台に集中）。`SARL BOLLINGER (BOULANGERIE-PATISSERIE BOLLINGER)`（パン屋）、`PHOTOGRAPHE CLAIRE BOLLINGER`、`BOLLINGER GROHMANN S.A.R.L.`（構造設計）など**<br>🔴 **→ `CDX-43` は本件では**発動しない**。Philipponnat（同住所に 3 法人・閉鎖済の同名が検索 1 位）と違い、**分離は SIRET 以前に NAF と地理で成立する**。姓の一般性が高いにもかかわらず、シャンパーニュ生産者としての `Bollinger` は一意である**<br>⚠️ **ただし `Claude BOLLING`（`785447160`・ジャズピアニスト・NAF `90.03A`）が部分一致で混入しうる。`bolling` を検索語にする実装では注意が要る** |
| ⚠️ 🔴 **所在（郵便番号が 3 者で割れる）** | ✅ **蔵の `/mentions-legales/`：**`16, rue Jules Lobet – BP 4 – **51160** Aÿ FRANCE`** ／ `+33 (0)3 26 53 33 66` ／ `contact@champagne-bollinger.fr`**<br>🏛 ⚠️ **INSEE / RNE の siège：**`16 RUE JULES LOBET **51150** AY-CHAMPAGNE`****<br>🏛 **Agence Bio の siège：**`16 RUE JULES LOBET **51160** AY-CHAMPAGNE` / `codeCommune 51030`****<br>🔴 **→ 蔵と Agence Bio は `51160`、INSEE だけ `51150`。**Philipponnat では逆に HVE 名簿だけが `51150` を書いた**。同一コミューヌ（`51030` Aÿ-Champagne、2016 年に Aÿ・Mareuil-sur-Aÿ・Bisseuil が合併）に 2 つの郵便番号が同居することに起因する第三者名簿側の記載ゆれとして記録する。**判断には影響しない**** |
| 🔴 **代表** | ✅ 🏛 🔴 **`Charles-Armand de Belenet` —— 蔵の `/mentions-legales/` は `Directeur de publication : Charles-Armand de Belenet`。**🏛 **登録簿の `dirigeants` は `DE BELENET, CHARLES-ARMAND MARIE MICHEL` / qualité **`Directeur Général`****<br>✅ **`/la-maison/`：「**En 2017, Charles-Armand de Belenet devient Directeur Général de Champagne Bollinger.**」**<br>🏛 **Agence Bio も `gerant: Charles-Armand de Belenet` と持つ（3 経路一致）** |
| 🔴 **会長・取締役会** | 🏛 🔴 **`BIZOT, ETIENNE MARIE GUILLAUME` / **`Président du conseil d'administration`****<br>🏛 **他の `Administrateur`：`BIZOT, BERTRAND MARIE CHARLES HENRY` ／ `BOUDOUX D'HAUTEFEUILLE, FRANCOIS-NOEL MARIE JOSEPH` ／ `PREVERAUD DE VAUMAS (FRESSON), CHARLOTTE` ／ `DE LA FERTE SENECTERE (LAW DE LAURISTON BOUBERS), CLAIRE` ／ `DE MONTGOLFIER (STEMART), BÉNÉDICTE MARIE`。会計監査人 `GRANT THORNTON`**<br>✅ 🔴 **これらの姓は蔵の `/la-maison/` の家系記述と**一致する** —— `Christian Bizot`（1978 年就任）、`Claude d'Hautefeuille`（1971 年就任）、`Ghislain de Montgolfier`（1994 年就任・創業者 Joseph Bollinger の玄孫）、`Elisabeth Law de Lauriston-Boubers`（＝Madame Bollinger）。**登記簿の取締役会が、蔵が語る家系そのものである**** |
| 🔴 **所有・グループ関係** | ⚠️ 🔴🔴 **本書は**確定できなかった**。ブリーフの前提（SJB / Société Jacques Bollinger が親会社）を**裏づける一次資料が 1 件も取れていない**。**<br>✅ **蔵側：取得した FR 21 頁で `SJB` **0 件** / `Lanson` **0 件** / `actionnaire` **0 件** / `filiale` **0 件**。「`Jacques Bollinger`」の 5 件はすべて **3 代目当主（1918–1941）** の人物名である**<br>🏛 **登録簿側：`SOCIETE JACQUES BOLLINGER (SJB, GROUPE BOLLINGER)` は**実在する** —— SIREN `335780821` / NAF `70.10Z`（持株会社の活動）/ `75008 PARIS` / `date_creation 1957-01-01` / 会長は `BIZOT`**<br>🏛 🔴 **SJB は `LANGLOIS & HUBERT BROCHARD`（Saumur）、`BORDEAUX LOIRE & CHAMPAGNE DIFFUSION (BOLLINGER DIFFUSION)`、`C.P.E.F.`（Beaune）、`FONCIERE SJB`、`CHARTE SAS`（後 2 者は `51160 AY-CHAMPAGNE`・2024-10-28 設立）の `Président de SAS` として登記されている**<br>🔴🔴 **しかし `CHAMPAGNE BOLLINGER`（`334594777`）の `dirigeants` に SJB は**現れない**。同社は SA（`5599`）であり、取締役は**すべて自然人**である。フランスの公開登録簿は**株主を公開しない**。**<br>→ ⚠️ 🔴 **したがって「SJB が Champagne Bollinger を所有する」は、本書が取得した資料では**証明されていない**。示唆するのは ①SJB の登記別名が `GROUPE BOLLINGER` であること ②両社の要職に同じ `BIZOT` 姓が並ぶこと ③SJB の子会社 2 社が Bollinger と同じ `51160 AY-CHAMPAGNE` にあること —— **いずれも状況証拠である**<br>🔴 **Batch 12 の教訓（状況証拠で寄せない）を適用し、**本書は所有関係を主張しない**。🏢 レイヤーは**空**のままにする。**→ Open Questions 4 |
| ✅ **家系・創業** | ✅ 🔴 **`1829 年 2 月 6 日`、`Athanase de Villermont`（Aÿ 近郊の大所領を相続した貴族。身分ゆえ自ら商売ができない）が、シャンパーニュ酒商の `Joseph dit Jacques Bollinger` と `Paul Renaudin` と組んで **`Renaudin-Bollinger & Cie`** を設立**<br>✅ **`Joseph` が販売、`Paul` がカーヴを担当。歴代：Georges Bollinger（〜1918・Aÿ 市会議員 1891–1918）→ Jacques Bollinger（1918–1941・第一次大戦の飛行士。Tauxières の畑を購入）→ **Elisabeth「Madame」Bollinger**（1941–1971）→ Claude d'Hautefeuille（1971–）→ Christian Bizot（1978–）→ Ghislain de Montgolfier（1994–）→ **Jérôme Philipon（2008–・史上初の家族外）** → Charles-Armand de Belenet（2017–）**<br>🔴 **`1829` は現在もキャップシールとサイトの随所（`1829` 会員プログラム名）に使われる** |
| 🔍 **canonical id** | 🔍 🔴 **4 件。**`bollinger-special-cuvee`（**行 1**）／`bollinger-pn-vz19` / `bollinger-pn-ayc18` / `bollinger-cote-aux-enfants-2013`<br>🔴 **行 2 `PN VZ15` に対応するレコードは**存在しない**（実測）** |
| 🏛 **ドメイン** | 🏛 **`CHAMPAGNE-BOLLINGER.COM` — Verisign RDAP：登録 `2006-10-03`／満了 `2026-10-03`／最終更新 `2026-03-10`／status `client delete/transfer/update prohibited`**<br>⚠️ 🔴 **`champagne-bollinger.fr` は蔵の連絡先メールのドメインとして `/mentions-legales/` に記載されるが、本書では**Web としてアクセスしていない**。`bollinger.fr` は robots.txt 取得時に到達しなかった（`www.champagne-bollinger.com` へ解決）。**なりすまし判定の材料は得ていない**** |
| ⚠️ 🔴 **サイトの技術的性格** | ⚠️ **Nuxt の SSR SPA。`robots.txt` は 404（不在）。存在しない URL は **HTTP 404 で 339,824 B の HTML** を返す —— `CDX-30` の「HTTP 200 で HTML」型とは違うが、**サイズだけを見ると成功と誤認しうる**。本書は全取得で `file` と `content_type` を検証した**<br>⚠️ **末尾スラッシュ無しの URL は S3/CloudFront が **302** を返す。`-L` 無しの取得は 333 B の空応答になる（本書で 20 件が一度これに落ちた）。**次バッチはスラッシュを付けること**** |

---

## Overview

✅ **フランス、シャンパーニュ地方。本拠は **Aÿ**（2016 年に Aÿ-Champagne へ合併）の `16, rue Jules Lobet`。
1829 年 2 月 6 日創業。シャンパーニュに残る数少ない**家族経営**のメゾンの 1 つ、と蔵は自ら書く。**

✅ 🔴 **蔵の自己規定（`/la-maison/`）—— 「5 つの触れうる現実」に自分を還元している：**
✅ **「**Ce style repose sur un socle solide, enraciné autour de **5 réalités tangibles** : **le vignoble Maison** ; **le Pinot Noir** ;
**les Vins de réserve en magnums** ; **les tonneaux** et **le temps****」**
🔴 **これは珍しく**検証可能な形をした**自己規定である。5 つとも数値または物理的対象を伴う。**

### 🔴 5 本柱の実数（すべて蔵の自己申告・逐語）

| 柱 | 蔵が公表する値 |
|---|---|
| ✅ 🔴 **自社畑** | 🔴 **`Les **180 hectares** de vignes de la Maison sont constitués à **85%** de Grands et Premiers crus et sont exploitée par les équipes de vignerons de la Maison sur **7 vignobles distincts** : **Aÿ, Avenay, Tauxières, Louvois et Verzenay** en Pinot Noir autour de la Montagne de Reims, **Cuis** en Chardonnay dans la Côte des Blancs et **Champvoisy** en Meunier dans la Vallée de la Marne.`**<br>✅ **「**Bollinger est l'une des seules Maisons en Champagne à produire elle-même la majorité des raisins utilisés pour ses assemblages.**」** |
| ✅ **ピノ・ノワール** | ✅ **`le Pinot Noir constitue **plus de 60%** du vignoble Bollinger. **Soit l'exacte proportion qu'il occupe dans l'assemblage de Spécial Cuvée !**`** |
| ✅ 🔴 **マグナムのリザーヴ** | 🔴 **`l'exceptionnelle collection de **1 million de magnums** de réserve destinés à l'assemblage de **Special Cuvée et Bollinger Rosé**. Cette méthode unique en Champagne, dont l'utilisation chez Bollinger est **attestée depuis 1890**, est l'un des grands marqueurs du style de la Maison.`**<br>🔴 **「**Bollinger en embouteille certains, **cru par cru, année par année**.**」（`/actualite/magnum-reserve/`）** |
| ✅ 🔴 **樽** | 🔴 **`Elle possède **le plus grand parc de barriques de Champagne avec 4000 pièces** composés de "fûts" et de "pipes", dont certaines sont **vieilles de plus de cent ans**.`**<br>🔴 **`Hors de question d'utiliser des barriques neuves`。すべてブルゴーニュの古樽（シャルドネを仕込んだもの）**<br>✅ **`Gaël Chaunut`、**シャンパーニュ最後の専属樽職人**（`dernier tonnelier à demeure de Champagne`）。逐語：「**Nous utilisons uniquement des tonneaux d'occasion venus de Bourgogne où ils ont déjà vinifié des chardonnays, on évite ainsi le goût boisé du fût neuf**」** |
| ✅ 🔴 **時間** | 🔴 **`tous les vins bénéficient d'une période de vieillissement sur lies **deux à trois fois supérieure** aux règles imposées par l'appellation Champagne`**<br>✅ **`si la vendange n'appelle pas à millésimer, on attend l'année suivante ou même celle d'après`** |

### 🔴 製品体系（✅ `sitemap.xml` 207 URL ＋ 全頁フッターの機械列挙から確定）

| 階層 | 中身 | 位置づけ |
|---|---|---|
| ✅ 🔴 **`Special Cuvée`** | 🔴 **NV 1 本のみ。`/vin/special-cuvee/`** | 🔴 **OBP 行 1 はここ。**蔵の看板 NV。canonical 保有 ✅ |
| ✅ **`Bollinger Rosé`** | ✅ **NV** | ✅ **マグナム・リザーヴを使う 2 本目。canonical 未保有 |
| ✅ 🔴 **`Bollinger PN`** | 🔴 **`/la-collection/bollinger-pn/` の下に **7 版** —— `PN VZ15` `PN VZ16` `PN TX17` `PN AYC18` `PN VZ19` `PN TX20` `PN AYC21`** | 🔴🔴 **OBP 行 2 はここ。**canonical は `VZ19` と `AYC18` の 2 版のみ。**5 版欠落**（うち `VZ15` が OBP 該当）** |
| ✅ **`La Grande Année` / `La Grande Année Rosé`** | ✅ **`/vin/grande-annee-2012|2014|2015|2018` ＋ Rosé 同 4 年** | ✅ **ミレジメ。canonical 未保有 |
| ✅ **`Bollinger R.D.`** | ✅ **`/vin/bollinger-rd-2004|2007|2008`** | ✅ **`La Grande Année` の遅延デゴルジュマン版（`Récemment Dégorgé`）。canonical 未保有 |
| ✅ **`Vieilles Vignes Françaises`** | ✅ **`/vin/vieilles-vignes-francaises-2008|2012|2013|2014|2016`** | ✅ **`Clos Saint-Jacques` と `Chaudes Terres`（Aÿ）の**フィロキセラ未感染・自根**の 2 区画から。canonical 未保有 |
| ⚠️ 🔴 **`La Côte aux Enfants`（2 系統）** | 🔴 **①**シャンパーニュ**：`/vin/cote-enfants-champagne-2012|2013|2014|2015|2016`<br>🔴 **②**スティル（Coteaux Champenois）**：`/vin/cote-enfants-2015|2016|2019`** | ⚠️ 🔴🔴 **canonical が持つのは①（`name: La Côte aux Enfants Champagne`）。**2 系統はキュヴェ文字列の内部でしか違わない** → **gap ではなく unreachable**。追加すれば重複を作る** |
| ✅ **`B13` / `B16`** | ✅ **`/vin/bollinger-b13` `/vin/bollinger-b16`** | ✅ **限定リリース。canonical 未保有 |

🔍 **THÉSEUS における状態は「2 行に対して 4 レコード、うち行 1 に該当するもの 1 件、行 2 に該当するもの **0 件**」。**
🔴 **Philipponnat が「canonical が OBP より**広い**」（12 対 2）だったのに対し、本件は「canonical が蔵より**はるかに狭い**」。
蔵は現行サイトだけで **30 本以上**のワイン頁を持ち、canonical は 4 件である。**

---

## History

⚠️ **前置き。蔵は独立した年表頁を持たない。`/la-maison/` `/actualite/histoire-*`（4 本）`/actualite/vinification-sous-bois/`
`/actualite/magnum-reserve/` `/bcorp/` `/durabilite/` が年を明示する記述を持つ。本節はそれらの記述と公的登録簿だけで構成する。
空白を第三者の記述で埋めることはしない。**

| 年 | 出来事 | 典拠 |
|---|---|---|
| 🔴 **1829-02-06** | 🔴 **`Athanase de Villermont`（Aÿ 近郊の所領を相続した貴族。貴族の身分ゆえ商行為ができない）が、`Joseph dit Jacques Bollinger`（シャンパーニュ酒商）と `Paul Renaudin` と組んで **`Renaudin-Bollinger & Cie`** を設立。Joseph が販売、Paul がカーヴ** | ✅ **`/la-maison/`** |
| ✅ **1829〜** | ✅ **「**Depuis 1829, Champagne Bollinger a toujours vinifié ses meilleurs crus en fûts de chêne.**」（＝木樽仕込みは創業以来）** | ✅ **`/actualite/vinification-sous-bois/`** |
| 🔴 **1890** | 🔴 **マグナムでのリザーヴワイン保存が「**attestée depuis 1890**」。**🔍 ⚠️ **canonical は `1892` と書く（→ §Canonical Conflict ④）** | ✅ **`/la-maison/`** |
| ✅ **1891–1918** | ✅ **`Georges Bollinger`（創業者 Jacques と `Louise-Charlotte Hennequin de Villermont` の子）が Aÿ の市会議員。1916 年に村を敵の略奪から守る** | ✅ **`/la-maison/`** |
| 🔴 **1911** | 🔴🔴 **`Georges Bollinger` の英国代理人が **`Special Cuvée`** の名を提案する ——「**Brut sans année**」ではこの繊細さに見合わないとして。**🔴 **蔵は「**écrit à l'anglaise et sans accent**」（英語綴りでアクセント記号なし＝`Special` であって `Spéciale` ではない）と明記する**<br>⚠️ **同年、フィロキセラ危機がシャンパーニュを襲う（同じ頁が同じ年に置く）** | ✅ **`/vin/special-cuvee/` `/la-maison/`** |
| ✅ **1918–1941** | ✅ **`Jacques Bollinger`（Georges の子・第一次大戦の飛行士）が継承。1923 年に `Elisabeth Law de Lauriston-Boubers` と結婚。新しい celliers を建設し、**Tauxières に畑を購入**して自社畑を拡張** | ✅ **`/la-maison/`** |
| ✅ **1941–1971** | ✅ **`Madame Elisabeth Bollinger` が夫の死後に指揮を執る。戦後、世界を回ってブランドを立て直す**<br>✅ **蔵が引用する彼女の言葉（`London Daily Mail`, **1961-10-17**）：「**Je le bois lorsque je suis joyeuse et lorsque je suis triste …**」** | ✅ **`/la-maison/`** |
| ✅ **1971 / 1978 / 1994 / 2008 / 2017** | ✅ **`Claude d'Hautefeuille`（姪の夫）→ `Christian Bizot`（甥）→ `Ghislain de Montgolfier`（創業者 Joseph の玄孫）→ 🔴 **`Jérôme Philipon`（2008・史上初の家族外の Président）** → `Charles-Armand de Belenet`（2017・Directeur Général）**<br>✅ **Ghislain de Montgolfier は 2007 年に UMC 会長・CIVC 共同会長に選出された、と蔵が書く** | ✅ **`/la-maison/`** |
| 🏛 **1957-01-01** | 🏛 **`SOCIETE JACQUES BOLLINGER (SJB, GROUPE BOLLINGER)` SIREN `335780821` の `date_creation`** | 🏛 **INSEE / RNE** |
| 🏛 **1986-01-27** | 🏛 🔴 **`CHAMPAGNE BOLLINGER` SIREN `334594777` の `date_creation`。**⚠️ **これは**法人としての登記日**であって創業年（1829）ではない。Philipponnat（1955 登記 / 1910 創業）と同じ型** | 🏛 **INSEE / RNE** |
| 🏛 ✅ **2012** | 🏛 ✅ 🔴 **`Entreprise du Patrimoine Vivant` に認定。**✅ **蔵は「**Entreprise du Patrimoine Vivant depuis 2012**」と書き、🏛 登録簿の `complements` にも `est_patrimoine_vivant: true` が立つ（**2 経路一致**）** | ✅ **`/durabilite/`**<br>🏛 **INSEE / RNE** |
| ✅ 🔴 **2020** | 🔴🔴 **`Bollinger PN` シリーズ初登場。**逐語：「**En 2020, Champagne Bollinger révèle une nouvelle cuvée : Bollinger PN.**」<br>🔴 **`PN VZ15` はその**第 1 作**である ——「**Cette édition VZ15 en est la première interprétation.**」**<br>📄 **`PN VZ16` fiche も「**This VZ16 edition is the **second** interpretation from the new collection. **Each year will see a new addition** to the PN collection**」と書く** | ✅ **`/vin/pn-vz15/`**<br>📄 **`Fiche technique PN VZ16-EN.pdf`** |
| ✅ **2022-07-01** | ✅ **`Bicentenaire`（2029 年）の大計画と「新しい環境・社会憲章」を発表** | ✅ **`/bcorp/`** |
| 🏛 🔴 **2022-07-21** | 🏛 🔴 **Agence Bio の `datePremierEngagement`。`Ecocert France`（`FR-BIO-01`）。**🔴 **活動区分は **`Production`**（＝栽培側）、生産物は `Raisin de cuve`、状態は `AB / C1 / C2 / C3 / CS` の混在**<br>⚠️ 🔴 **蔵はこれを**一度も公表していない**（FR 21 頁で `biologique` 0 件）** | 🏛 **Agence Bio opendata** |
| ✅ 🔴 **2023-09** | ✅ 🔴 **`B Corp` 認証取得。**逐語：「**la Maison Bollinger est fière d'obtenir la certification B Corp en **septembre 2023**, conformément à ses objectifs**」「**fruit de plus de deux ans de travail**」「**se soumettre au processus d'évaluation et de vérification **tous les trois ans****」<br>✅ **`Charles-Armand de Belenet` の署名コメントつき** | ✅ **`/bcorp/`** |
| 🏛 **2006-10-03** | 🏛 **`CHAMPAGNE-BOLLINGER.COM` 登録** | 🏛 **Verisign RDAP** |
| ✅ **2025** | ✅ **`Ecole des savoir-faire Bollinger`（認証つき社内学校）を内部展開** | ✅ **`/durabilite/`** |
| ✅ **2029（予定）** | ✅ 🔴 **`Bicentenaire`（創業 200 年）。蔵は「**Les ambitions 2029**」として数値目標を公表する —— 生物多様性等価面積（SET）を **15% → 30%** に、**買いブドウ供給者の 100% を VDC 認証へ**伴走、`prix Madame Bollinger`（年 50,000 €）の創設** | ✅ **`/durabilite/`** |

⚠️ 🔴 **蔵が年を書いていないこと：**`Special Cuvée` のラベル・組成の変遷（dosage が 8–9 → 7–8 → 6–7 と下がった時期）、
`La Côte aux Enfants` をシャンパーニュとして初めて仕込んだ年（canonical は 2012 と書くが蔵の頁で確認できていない）、
`Vieilles Vignes Françaises` の初年、Aÿ 以外の 6 つの vignoble を取得した年（Tauxières のみ Jacques Bollinger 期と分かる）、
🔴 **そして SJB／グループ構造との関係の一切**（→ Open Questions 4）。

---

## Location

| | |
|---|---|
| **Country** | **France** |
| **Region** | **Champagne** |
| 🔴 **蔵の所在** | ✅ 🏛 **`16, rue Jules Lobet, BP 4, 51160 Aÿ`（現 `Aÿ-Champagne` / INSEE コミューヌ `51030`）**<br>⚠️ **郵便番号は 🏛 INSEE のみ `51150`（→ §Identity）** |
| 🔴 **自社畑（蔵の公表値）** | ✅ 🔴 **`180 hectares` / `7 vignobles distincts` / `85% de Grands et Premiers crus`**<br>🔴 **内訳（村と品種を蔵が明示する）：**<br>🔴 **ピノ・ノワール（Montagne de Reims 周辺）：`Aÿ`・`Avenay`（＝Avenay-Val-d'Or）・`Tauxières`・`Louvois`・`Verzenay`**<br>🔴 **シャルドネ（Côte des Blancs）：`Cuis`** ——✅ **蔵は `Cuis` を「**village au nord de la Côte des Blancs, **classé Premier cru****」と自ら書く**<br>🔴 **ムニエ（Vallée de la Marne）：`Champvoisy`**<br>✅ **全ワイン頁に同じ 7 村の地図が埋め込まれている（機械確認：`Champvoisy / Tauxières / Avenay-Val-d'Or / Louvois / Verzenay / Cuis / Aÿ`）** |
| 🏛 **Agence Bio が持つ活動地** | 🏛 🔴 **`Avenay-Val-d'Or (38 place d'armes, 51160)` / `Cuis (5 Rle Richon, 51530)` / `Louvois (15 Rue Michel Le Tellier, 51150)` / `Verzenay (Rue du Moulin, 51360)` / `Aÿ-Champagne (16 Rue Jules Lobet, 51160・siège)`**<br>🔴 **→ **5 か所が蔵の 7 村のうち 5 つと一致する**（`Tauxières` と `Champvoisy` は登録簿側に無い）。**独立 2 経路の相互裏づけ**である** |
| 🔴 **フィロキセラ未感染の 2 区画** | ✅ 🔴 **`le **Clos Saint-Jacques** et celui des **Chaudes Terres** à Aÿ`。**「**Ces vignes **franches de pied** sont travaillées **à la main**, selon la méthode ancienne du **provignage****」**<br>🔴 **ここから `Vieilles Vignes Françaises` が造られる（OBP には無い）** |
| ✅ **`La Côte aux Enfants`** | ✅ **`C'est une colline abrupte, aux abords d'Aÿ : du village, on aperçoit la petite falaise de craie, blanche, en plein vignoble. **Certains la surnomment même « la Romanée-Conti de la Champagne »**.`**<br>⚠️ 🔴 **面積・区画数を現行の `/la-maison/` は書いていない。canonical は `4ha` と書くが、本書は蔵の頁で裏を取れていない** |
| 🔴 **OBP 2 行の産地** | 🔴 **行 1 `Special Cuvée`：✅ **`plus de 85% de Grands et Premiers Crus`** のみ。村は非公表**<br>🔴 **行 2 `PN VZ15`：✅ **`cru principal **Verzenay**` ＋ `Aÿ, Bouzy et Tauxières`**（🏛 Verzenay・Aÿ・Bouzy は Grand Cru 村、**Tauxières は Premier Cru 村**）**<br>🔴 ⚠️ **すなわち PN VZ15 は Grand Cru だけで構成されて**いない**。**そしてラベルにもクリュ階級語は刷られていない**（5 倍実読で `GRAND CRU` `PREMIER CRU` ともに不在）。**メニューも canonical も階級を主張していないので、Philipponnat 型の階級語衝突は本件では発生しない**** |
| ⚠️ **ラベル上の産地表示** | ✅ 🔴 **PN のフロントラベル：`PRODUCE OF FRANCE` と `ÉLABORÉ PAR BOLLINGER · AŸ · FRANCE` のみ（＝生産者所在地）。**村名も階級語も無い**<br>✅ 🔴 **対照：`La Côte aux Enfants Champagne 2012` のラベルは **`AŸ · GRAND CRU`** を刷る。**同じ蔵で刷り分けられている**** |

❓ **公式に無い**: 7 vignoble それぞれの面積、区画名、土壌断面、標高、樹齢、植栽密度、台木、剪定方式、収量、
`La Côte aux Enfants` の面積と区画数、`Clos Saint-Jacques` `Chaudes Terres` の面積、
買いブドウ供給者の村・比率（蔵は「長年の信頼関係」とだけ書く）、`Oger` の拠点の性格（`/durabilite/` に `site d'Oger` の言及があるが説明が無い）。

---

## Farming

### ✅ 蔵が自分で書いていること

✅ **`/durabilite/` は 8 つの約束を柱にする（全ワイン頁のフッターにも掲出される）：
`savoir-faire の彫琢` / `社員の卓越性の育成` / `チームの well-being` / **`生物多様性を守りながら畑を持続させる`** /
`活動のカーボンフットプリント削減` / `循環経済` / `家族の遺産の継承` / `地域エコシステムへの参画`。**

✅ 🔴 **数値目標（`Les ambitions 2029`）——蔵が自分で数字を出している数少ない箇所：**
- 🔴 **生物多様性等価面積（SET）を **15% → 30%** に**
- 🔴 **`Favoriser la viticulture durable en accompagnant **100% des livreurs de raisins** de la Maison vers la certification **VDC**`**
- 🔴 **`charte d'achats responsables`（責任ある購買憲章）の適用**
- ✅ **`prix Madame Bollinger`（地域プロジェクト表彰・年 50,000 €）**

✅ 🔴 **古法の保存 ——「**la Maison se veut conservatrice de méthodes de culture ancestrales avec des parcelles de vignes
**plantées en foule, non greffées et travaillées entièrement à la main**. Ces dernières constituent une mémoire …**」
（＝`en foule` 植え・自根・完全手作業。`Clos Saint-Jacques` と `Chaudes Terres`）**

✅ **手仕事の保存：`entreillage`（整枝）・`remuage manuel sur pupitres`（手動ルミアージュ）・
`dégorgement à la volée`（飛ばし抜栓）を「今も実践する所作」として名指しする。**

### 🏛 🔴 公的登録簿による照合（**陽性対照つき**）—— 本件は「登録簿の方が多くを語る」

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Agence Bio opendata**<br>`opendata.agencebio.org/api/gouv/operateurs/?siret=33459477700016` | 🔴 **1 件ヒット。`CHAMPAGNE BOLLINGER` / `numeroBio 37260` / `gerant: Charles-Armand de Belenet` / `codeNAF 11.02A` / `dateMaj 2025-02-04`**<br>🔴 **`certificats`：`FR-BIO-01` / `Ecocert France` / `etatCertification: ENGAGEE` / **`dateEngagement: 2022-07-21`** / `dateNotification: 2022-07-21`**<br>🔴🔴 **`activites`：**`[{"nom": "Production"}]`**（＝**栽培**。Philipponnat の `Préparation`＝醸造 とは**別区分**）**<br>🔴 **`productions`：`Raisin de cuve` / `etatProductions: AB, C1, C2, C3, CS`（**転換 1〜3 年目・転換中・AB 認証が同時に立つ**＝畑ごとに段階が違う）／`mixite: Non`**<br>🔴 **活動地 5 か所（Avenay-Val-d'Or / Cuis / Louvois / Verzenay / Aÿ）**<br>🔴 **陽性対照：同 API に `?nom=drappier` を投げると 3 件（`DRAPPIER HERARD` / `SASU DRAPPIER TERRE NATURE` / `SAS CHAMPAGNE ANDRE DRAPPIER`）を SIRET つきで返す。到達失敗ではない** |
| 🏛 **`recherche-entreprises` の `complements`** | 🏛 **`est_bio: true` / `est_patrimoine_vivant: true` / `convention_collective_renseignee: true`（`liste_idcc: ["0493"]`）/ `egapro_renseignee: true`**<br>🔴 **`est_bio` が Agence Bio と一致（2 経路）。`est_patrimoine_vivant` が蔵の「EPV depuis 2012」と一致（2 経路）** |
| ⚠️ 🔴 **蔵側の記述との突き合わせ** | 🔴🔴 **蔵は bio を**一言も主張していない** —— 取得した FR 21 頁 177,241 字で `biologique` **0 件** / `agriculture bio` **0 件**。**<br>🔴 **`/durabilite/` が bio 系の認証に触れるのは「**Les experts Bollinger les accompagnent vers une démarche de progrès, en les encourageant notamment à s'inscrire dans la certification **Viticulture Durable en Champagne ou HVE**.**」——**主語は買いブドウの供給者**であり、蔵自身ではない**<br>→ ⚠️ 🔴 **Philipponnat と**完全に逆型**である。あちらは「蔵が bio を語り、登録簿が『醸造だけ・2023 年から』と縮小した」。本件は「**登録簿が栽培の転換を記録し、蔵が黙っている**」** |
| 🏛 ⚠️ **HVE 認証事業者名簿** | ⚠️ 🔴 **本バッチでは照会していない。**理由：蔵は自社の HVE を主張しておらず（供給者に勧めているだけ）、Agence Bio 側で栽培の認証状況が既に取れているため。**「HVE を取得していない」とは一切言わない** |
| 🏛 ⚠️ **Viticulture Durable en Champagne（VDC）** | ⚠️ 🔴 **公開の認証事業者名簿は Batch 18 でも特定できておらず、本バッチでも特定していない。**蔵は自社の VDC を主張していない**（2029 年目標として供給者の 100% を挙げるのみ）** |
| 🏛 ⚠️ **B Corp（B Lab）の公開ディレクトリ** | ⚠️ 🔴 **照会していない。**蔵の自己申告（`/bcorp/`・2023 年 9 月・3 年ごと再評価）が唯一の情報源である。**次バッチの容易な追加照合先** |
| 🏛 ⚠️ **TTB COLA（米国輸入ラベル）** | ⚠️ 🔴 **取得できなかった。**§Sources の「取得できなかったもの」に詳述。🔒 **回避は一切行っていない** |

### 🔴🔴 したがって本書の立場（OBP 2 本への当てはめ）—— Batch 10 ルールの発動

| 認証 | 起点 | 行 2（ベース年 2015） | 行 1（NV・ロット年不明） |
|---|---|---|---|
| 🏛 **Ecocert / AB（`Production` / `Raisin de cuve`）** | 🔴 **2022-07-21** | 🔴 **7 年後。及ばない** | ⚠️ 🔴 **判定不能。**蔵はロットを日付づける情報を一切公表していない**（デゴルジュマン日 0 件・ロット番号 0 件・ベース年 0 件）** |
| ✅ **B Corp** | ✅ **2023-09** | 🔴 **8 年後。及ばない** | ⚠️ 🔴 **同上。かつ B Corp は**企業の認証**であってワインの認証ではない** |
| 🏛 ✅ **EPV（Entreprise du Patrimoine Vivant）** | ✅ **2012** | ✅ 🔴 **2015 年より**前**。この 1 つだけは時系列が通る** | ✅ 🔴 **同様に通る（ただし企業認定であってワインの属性ではない）** |

→ 🔴 **この 2 本については、**bio も B Corp も農法・製法の主張として使ってはならない**。
「オーガニックのシャンパーニュです」も駄目だし、「B Corp のシャンパーニュです」も
（ワインの属性ではないという意味で）卓上では誤解を招く。**
🔴 **Famille Moussé / Krug / Philipponnat で確立した扱いを、そのまま適用する。**

🔴 **言ってよい（＝収穫年に左右されない、蔵の恒常的な実践）：**
**「創業以来ずっと木樽で仕込んでいます。新樽は一切使わず、ブルゴーニュでシャルドネを仕込んだ古樽だけ。
4,000 丁あって、100 年を超えるものもあります。シャンパーニュで最後の専属樽職人が 1 人で面倒を見ています。
リザーヴワインの一部はマグナムで寝かせていて、その蔵書は 100 万本。1890 年から確認できる方法です。」**

🔴 **言わない：**
**「オーガニック（ビオ）です」——登録簿には 2022 年 7 月からの栽培の転換が記録されているが、**蔵は一言も主張していない**。
しかも 2015 年ベースにも、日付の分からない NV ロットにも及ばない。**
**「HVE です」「VDC です」——蔵は自社について主張していない（**買いブドウ供給者に勧めている**だけ）。**
**「B Corp のシャンパーニュです」——B Corp は**企業**の認証であり、瓶の中身の属性ではない。**

❓ **公式に無い**: 被覆作物、堆肥、耕起、収量制限、除草剤・殺虫剤の使用有無（**蔵は Philipponnat と違い一切書かない**）、
転換に入った区画の一覧と面積、SET の現在値の内訳、buy-in 比率の数値。

---

## Winemaking

### 🔴 ✅ OBP 2 本のデータ（**蔵の FR 頁を一次とし、EN / JA / 📄 旧 fiche を対照に置いた**）

| 項目 | 🔴 **`Special Cuvée`（行 1・NV）** | 🔴 **`PN VZ15`（行 2）** |
|---|---|---|
| 🔴 **取得元（一次）** | ✅ **`https://www.champagne-bollinger.com/vin/special-cuvee/`（FR・422,671 B・2026-08-08 取得）** | ✅ **`https://www.champagne-bollinger.com/vin/pn-vz15/`（FR・414,744 B・2026-08-08 取得）** |
| 🔴 **対照** | ✅ **EN `/en/wine/special-cuvee/` ／ JA `/ja/product/special-cuvee/` ／ 📄 `SC-FR.pdf`（Archive・188,457 B・md5 `a2bb9c4a…`）** | ✅ **EN `/en/wine/pn-vz15/` ／ 📄 `Fiche technique PN VZ16-EN.pdf`（Archive・282,808 B・md5 `f09e1ab3…`・**同シリーズの隣接版**）** |
| 🔴 **組成** | ✅ **`60% de Pinot Noir, 25% de Chardonnay et 15% de Meunier`**<br>✅ **`plus de **85%** de Grands et Premiers Crus`**<br>🔴 **FR / EN / JA / 📄 旧 fiche の**4 経路すべてで一致**** | ✅ 🔴 **`100% de pinot noir`。`cru principal **Verzenay**`、`associé à d'autres villages de la Montagne de Reims comme **Aÿ, Bouzy et Tauxières**`**<br>⚠️ 🔴 **村ごとの比率は**非公表**（canonical が `VZ19` に持つ「Verzenay 40%」のような数値は VZ15 には無い）** |
| 🔴🔴 **ヴィンテージの性格** | 🔴 **NV。「**l'assemblage délicat de l'expression d'une vendange et d'une **majorité de vins de réserve**」**<br>🔴 **リザーヴの一部はマグナムで **7〜15 年**（📄 旧 fiche は「**parfois pendant plus de quinze ans**」）** | 🔴🔴 ****NV／複数収穫年**。「**L'année 2015 est le **socle** de cet assemblage mais les **vins de réserve** contribuent …**」**<br>🔴 **リザーヴは「**Pinots Noirs élevés en magnums pendant **presque 10 ans****」**<br>📄 **同シリーズの fiche の欄名は **`Base wine: 2016.`** ——蔵は `Vintage` という語を使わない** |
| 🔴 **Dosage** | ✅ 🔴 **FR：**`entre **6 à 7** grammes par litre`**<br>⚠️ **EN：`between **7 and 8** grams per litre` ／ JA：`**7〜8**グラム`**<br>📄 ⚠️ **旧 fiche：`modéré, **8 à 9** grammes par litre`**<br>🔴 **→ **FR を採る（ブリーフ規則）：6〜7 g/l**** | ✅ 🔴 **FR：`son dosage est de **7 grammes par litre**` ／ EN：`The dosage is **7 grams** per litre`**<br>✅ **→ **FR / EN 完全一致。7 g/l**** |
| 🏛 🔴 **`Brut` の法定適合** | 🏛 ✅ **`brut` = **12 g/l 未満**（(EU) 2019/33 附属書 III A 部・逐語取得）。6〜7 g/l は適合 ✅。**6 を超えるので `Extra Brut`（0–6）は名乗れない**** | 🏛 ✅ **7 g/l は `brut` に適合 ✅。同じく `Extra Brut` 不可**<br>✅ 🔴 **ラベル右下に **`BRUT`** を実読（5 倍拡大）** |
| 🔴 **熟成** | ✅ 🔴 **`un temps de maturation en cave **plus de deux fois supérieur** aux règles de l'Appellation`**<br>⚠️ 🔴 **月数の記載は **FR / EN / JA / 📄 旧 fiche のいずれにも無い**（機械検索で 0 件）**<br>🔍 ⚠️ **canonical の `30-36 months sur lie` は**生産者側に証拠経路が無い**（→ §Canonical Conflict ③）** | ✅ 🔴 **`Son temps de maturation est **deux fois supérieur** aux règles de l'Appellation`**<br>⚠️ **月数・年数の記載なし** |
| ✅ **木樽** | ✅ 🔴 **蔵全体の方針として「**Depuis 1829 … toujours vinifié ses meilleurs crus en fûts de chêne**」「**Hors de question d'utiliser des barriques neuves**」「**uniquement des tonneaux d'occasion venus de Bourgogne où ils ont déjà vinifié des chardonnays**」**<br>⚠️ 🔴 **`Special Cuvée` に樽が何%使われるかは**非公表**** | ⚠️ 🔴 **PN VZ15 の樽比率も**非公表**。**🔍 ⚠️ **canonical が `VZ19` / `AYC18` に持つ `50% barrel fermented` は、蔵の VZ19 / AYC18 頁でも本書は確認していない** |
| ⚠️ **マロラクティック** | ⚠️ 🔴 **公表なし（機械検索 0 件）** | ⚠️ 🔴 **公表なし** |
| ⚠️ **デゴルジュマン日／ロット番号** | ⚠️ 🔴🔴 **公表なし。**`dégorgement` の語は `/durabilite/` の職種名（`dégorgeurs`）と手法名（`dégorgement à la volée`）にしか出ない。**日付を与える材料は存在しない**** | ⚠️ 🔴 **公表なし** |
| ⚠️ **アルコール・pH・TA・生産本数** | ⚠️ 🔴 **すべて公表なし（機械検索 0 件）** | ⚠️ 🔴 **すべて公表なし** |
| ✅ **提供温度** | ✅ **`entre **8 et 10°C**`**<br>📄 ⚠️ **旧 fiche は `entre **10 et 12°C**` —— **蔵が変更した**** | ✅ **`entre **8 et 10°C**`** |
| 🔍 **OBP 価格** | 🔍 **$300** | 🔍 **$380** |

### 🔴🔴 PN シリーズの dosage は**版ごとに動く** —— 実測（蔵の FR 7 頁を機械抽出）

| 版 | ✅ 蔵 FR の逐語 | 🔍 canonical |
|---|---|---|
| 🔴 **`PN VZ15`（行 2）** | 🔴 **`son dosage est de **7** grammes par litre`** | 🔴 **レコード無し** |
| **`PN VZ16`** | **`son dosage est modéré avec **6** grammes par litre`** | **レコード無し**（📄 fiche も `Dosage: Moderate, **6** grams per litre.` で一致） |
| **`PN TX17`** | 🔴 **`son dosage est très faible : seulement **4** grammes par litre`** | **レコード無し** |
| **`PN AYC18`** | **`son dosage est modéré : **6** grammes par litre`** | ✅ **`Brut — 6 g/L` —— **正しい**** |
| **`PN VZ19`** | **`son dosage est modéré : **6** grammes par litre`** | ✅ **`Brut — 6 g/L` —— **正しい**** |
| **`PN TX20`** | **`son dosage est modéré : **8** grammes par litre`** | **レコード無し** |
| **`PN AYC21`** | **`son dosage est modéré : **8** grammes par litre`** | **レコード無し** |

🔴 **Philipponnat が「全ヴィンテージ **4,25 g/l 固定**」だったのに対し、Bollinger の PN は **4 / 6 / 7 / 8 g/l** と動く。
🔴 **したがって「この蔵の dosage は N g/l です」という言い方は本件では**成立しない**。版ごとに見ること。**
✅ 🔴 **そして重要な帰結：`PN TX17` の **4 g/l** は `extra brut`（0–6）の帯に入るが、
🏛 `brut` は「12 g/l 未満」なので **`Brut` を名乗ることも法的に可能**である。ラベルがどちらを刷るかは本書では未確認。**

### 🔴 キュヴェ名の記号体系（蔵の資料から機械的に確定）

| 記号 | 意味 | 典拠 |
|---|---|---|
| **`PN`** | **`Pinot Noir`。**「**Issu exclusivement de Pinot Noir**」** | ✅ **`/vin/pn-vz15/`** |
| 🔴 **`VZ` / `TX` / `AYC`** | 🔴 **`cru principal`（主体となるクリュ）の略号。`VZ` = **Verzenay**、`TX` = **Tauxières**、`AYC` = **Aÿ**** | ✅ **各 `/vin/pn-*/` の「`avec pour cru principal X`」を 7 版すべてで突き合わせて確定** |
| 🔴🔴 **`15` / `16` / `17` / `18` / `19` / `20` / `21`** | 🔴🔴 **`Base wine`（ベースワイン）の年の下 2 桁。**ヴィンテージではない**** | ✅ **`L'année 2015 est le socle de cet assemblage`**<br>📄 **`Base wine: 2016.`（fiche の欄名）** |

---

## Style

🔴 **以下はすべて蔵自身の公式テイスティングノートの逐語（要旨）。第三者の評は原則使わない
（ただし蔵が**自分の頁に掲出している**評点は、その事実だけを記録する）。**

### ✅ `Special Cuvée`（行 1）

| | 蔵の記述 |
|---|---|
| **蔵の一行規定** | ✅ **`Le style Bollinger, densité et subtilité`（ボランジェのスタイル、密度と繊細さ）** |
| **色** | ✅ **`Une robe **dorée**, signe distinctif des **cépages noirs**. Une bulle très fine.`**（黒ブドウ由来の金色、非常に細かい泡） |
| **香り** | ✅ **`Une très belle complexité aromatique avec des arômes de fruits mûrs et d'épices : des notes de **pomme rôtie, de compote et de pêche**.`** |
| **味わい** | ✅ **`une subtile combinaison de **structure, de longueur et de vivacité**. La bulle est **fine comme du velours**. Des arômes de **poire, de brioche et d'épices**, des notes de **noix fraîche**.`** |
| **蔵の位置づけ** | ✅ **`la capacité à recréer **chaque année une cuvée constante en style et en qualité**`**（＝毎年同じものを作る技術そのものが主題） |
| **合わせ** | ✅ **現行頁の「coup de coeur」は `Carpaccio de Saint Jacques et de truffe`**<br>📄 **旧 fiche はより具体的：`Tous les poissons et en particulier les **sushis et sashimis**` / `crevette, langoustine, langouste, homard grillé` / `volailles et viandes blanches` / `**le parmesan, les grands jambons secs**`** |
| ⚠️ **蔵が掲出する第三者評** | ⚠️ 🔴 **`James Suckling **93**/100` と `Revue des Vins de France **91**/100` の 2 つ。**🔍 🔴 **canonical の `points: 92` は**そのどちらでもない**（→ §Canonical Conflict ⑤）**<br>⚠️ **RVF の評は否定的な語を含む（「**la structure sèche un peu en finale**」）。蔵はそれをそのまま載せている** |

### ✅ `PN VZ15`（行 2）

| | 蔵の記述 |
|---|---|
| **蔵の一行規定** | ✅ 🔴 **`L'élégance et le croquant du Pinot Noir de Verzenay`（ヴェルズネイのピノ・ノワールのエレガンスと歯ざわりの良さ）** |
| **年の性格** | ✅ **`La vendange 2015, remarquable en Champagne et particulièrement pour le cépage Pinot Noir.`** |
| **テロワールの寄与** | ✅ 🔴 **`La proportion importante de Verzenay … apporte au vin les caractéristiques des Pinots Noirs de ce terroir : **profondeur, élégance et tension**, associées à une **finale saline**.`** |
| **色** | ✅ **`Une robe délicatement teintée de **reflets dorés**.`** |
| **香り** | ✅ **`À l'ouverture, des arômes de **noyau de cerise, de fruits confiturés et de figue séchée**. Riche et complexe, le nez développe ensuite un registre **grillé et pâtissier**, accompagné de notes d'**aubépine et de poiré**.`** |
| **味わい** | ✅ **`la gourmandise du fruit s'associe à son **croquant** et libère des saveurs de **pêche et d'abricot**, relevées par des notes de **noisette et de fleur d'acacia**. Une belle richesse aromatique conclue par une **finale vive évoquant le yuzu**.`** |
| 🔴 **蔵の飲み手指定** | ✅ 🔴 **`PN VZ15 est un vin **à partager entre passionnés**, à la recherche des **différentes expressions du Pinot Noir** en Champagne.`** —— **蔵自身が「マニア向け」と書いている。卓上でそのまま使える** |
| **温度・熟成** | ✅ **`entre 8 et 10°C`。`Vous pouvez déguster PN VZ15 dès à présent, ou bien choisir de le laisser évoluer en cave.`** |
| ⚠️ **第三者評** | ⚠️ 🔴 **蔵の VZ15 頁には評点の掲出が**無い**（Special Cuvée には有る）** |

🔴 **蔵のシリーズ規定（`/vin/pn-vz15/` 冒頭）——「**L'ambition de cette nouvelle cuvée est de mettre en lumière
les **différentes expressions du Pinot Noir** en le magnifiant sur **plusieurs terroirs**, chacun porteur d'un goût unique.**」
🔴 **すなわち PN シリーズは「単一品種 × 単一クリュ主体 × ベース年」を変数として振る**実験シリーズ**である。
だからこそベース年が名前に入り、ヴィンテージ表示にはならない。名前の設計と製品の設計が一致している。**

---

## Important Cuvées

### 🔍 OBP 該当行（2 行）

#### 行 1 — `obp-beverage-2026-08:010d05b6cd`

| | |
|---|---|
| **節** | 🔍 **`FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS`** |
| **印字** | 🔍 **`Bollinger` / `'Special Cuvée,' Brut` / `source_vintage_raw: null`（正規化 `NV`）** |
| **価格** | 🔍 **`$300`** |
| **状態** | 🔍 **`match_state: alias` / `producer_state: exact` / `cuvee_state: alias` / `vintage_state: exact` / `confidence 0.9` / `source_quality_flags: []` / `_collision_risk: LOW`** |
| **canonical 提案** | 🔍 **`Bollinger` / `Special Cuvée Brut`（`cuvee:bollinger-special-cuvee-brut`）** |
| **evidence（逐語）** | 🔍 **①`正規化トークン集合一致: 'Bollinger' ≡ 'Bollinger'` ②`ラベル語の完全包含（一意）: メニュー 'Special Cuvée' ⊆ canonical 'Special Cuvée Brut'。canonical 側がスタイル語（Brut / Grand Cru 等）を名称に含むだけの表記差。` ③`canonical に vintage NV 実在（保有: NV）`** |
| **`_parts`** | 🔍 **`label = "Special Cuvée"` / `appellation = ""` / `appellation_display = "Brut"` / `printed_rest = "Brut"` / `style = "brut"` / `rank = null`** |

✅ 🔴 **本書の判定：`bollinger-special-cuvee`（`name: Special Cuvée Brut`）に**確定してよい**。**

| 検証 | 結果 |
|---|---|
| ✅ **キュヴェの一意性** | ✅ 🔴 **蔵の全ラインナップ（sitemap 機械列挙）に `Special Cuvée` は **1 本しかない**。ロゼ版も別名（`Bollinger Rosé`）である。**candidate が発生しようがない**** |
| ✅ **綴りと表記** | ✅ 🔴 **蔵の正式表記は `Special Cuvée` —— **`Special` にアクセント記号を付けない**。蔵はその理由まで書く：「**écrit à l'anglaise et sans accent**」（1911 年に英国代理人が名付けたため）。**OBP の印字 `'Special Cuvée,'` は正しい**** |
| ✅ **`Brut` の妥当性** | 🏛 ✅ **蔵 FR の `6 à 7 g/l` は (EU) 2019/33 の `brut`（12 未満）に適合。**メニューが数値を刷らないことは Krug の先例により**瑕疵ではない**** |
| ⚠️ 🔴 **`vintage_state: exact` の意味** | ⚠️ 🔴 **`NV ≡ NV` の一致であり、**正しい**。ただし「NV である」以上のことは何も言っていない。**<br>🔴🔴 **蔵は Special Cuvée のロットを日付づける情報を**何一つ公表していない** —— デゴルジュマン日 0・ロット番号 0・ベース年 0・リザーヴの年別組成 0（FR 21 頁と 📄 旧 fiche を機械検索）。**<br>→ 🔴 **ブリーフ問 3 の答え：**日付のないメニュー行に転記できるものは無い**。**ヴィンテージを推定してはならない**** |
| 🔴 **格納値の突き合わせ** | 🔴 **`dosage` が誤り、`aging` の月数に証拠経路が無い、`house_style` が蔵と矛盾、`points` がどちらの掲出評点とも違う → §Canonical Conflict ②③④⑤** |

#### 行 2 — `obp-beverage-2026-08:a76245c448`

| | |
|---|---|
| **節** | 🔍 🔴 **`FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS`** |
| **印字** | 🔍 🔴 **`Bollinger` / `'PN VZ15,' Brut` / `source_vintage_raw: "2015"`** |
| **価格** | 🔍 **`$380`** |
| **状態** | 🔍 🔴 **`match_state: unresolved` / `producer_state: exact` / `cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence 0.0` / `_collision_risk: LOW`** |
| **evidence（逐語）** | 🔍 **①`正規化トークン集合一致: 'Bollinger' ≡ 'Bollinger'` ②🔴 `'Bollinger' の canonical キュヴェ 4 件に一致無し: 'PN VZ15'`** |
| **`_parts`** | 🔍 **`label = "PN VZ15"` / `appellation_display = "Brut"` / `style = "brut"` / `rank = null`** |

🔴🔴 **本書の判定：**このワインは実在し、蔵の一次資料で完全に同定できる。しかし canonical には**存在しない**。
すなわち **`unresolved` は matcher の失敗ではなく、canonical の欠落を正しく報告したものである。****

| 検証 | 結果 |
|---|---|
| ✅ 🔴 **ワインの実在** | ✅ **`https://www.champagne-bollinger.com/vin/pn-vz15/` が蔵の現行 sitemap に載り、専用頁を持つ。**PN シリーズ 7 版の第 1 作**（`Cette édition VZ15 en est la première interprétation.`）** |
| ✅ 🔴 **メニュー節の妥当性** | ✅ 🔴 **`BLANC DE NOIRS` は**正しい**。蔵は `100% de pinot noir` と明記し、`PN VZ16` の fiche は欄名で `100% Pinot Noir **(Blanc de Noirs)**` と書く** |
| 🔴 **`Brut` の妥当性** | 🏛 ✅ **蔵の `7 grammes par litre` は `brut`（12 未満）に適合。**✅ 🔴 **ラベル右下の `BRUT` を 5 倍拡大で実読** |
| 🔴🔴 **`2015` は何か** | 🔴🔴 ****ベース年であり、ヴィンテージ宣言ではない**。**<br>✅ **①蔵の逐語 `L'année 2015 est le **socle** de cet assemblage mais les **vins de réserve** contribuent …`**<br>📄 **②蔵の fiche の欄名 `**Base wine**: 2016.`（＝蔵は `Vintage` という欄を持たない）**<br>✅ **③ラベルに 4 桁の年号が**刷られていない**（`PN VZ 16` を 5 倍実読。数字はキュヴェ名内部の `16` のみ）**<br>✅ **④同じ蔵の**本物のヴィンテージ**は 4 桁を刷る —— `La Côte aux Enfants Champagne` のラベルは `2012` と `AŸ · GRAND CRU` を刷る（同ページ内の対照実験）**<br>→ 🔴 **`vintage_state` は、この行についてはヴィンテージ欄としての意味を持たない。**`base_year` として扱うべき値である**** |
| ✅ 🔴 **canonical に設計は既にある** | ✅ 🔴 **`bollinger-pn-vz19` の `vintage` は **`"NV (Base: 2019)"`**、`bollinger-pn-ayc18` は **`"NV (Base: 2018)"`**。**canonical はこの型を既に正しくモデル化している**。欠けているのは**レコードだけ**である** |
| 🔴 **gap か unreachable か** | 🔴 ****真の gap** である。**`PN VZ15` は他の PN 版とキュヴェ文字列で明確に分離する（`VZ15` vs `VZ16` vs `TX17` …）。重複を作る危険は無い**<br>⚠️ 🔴 **対照：同じ蔵の `La Côte aux Enfants` はシャンパーニュ版とスティル版が**キュヴェ文字列の内部でしか違わない** ——**そちらは unreachable であって gap ではない**** |
| ⚠️ 🔴 **ラベル実読の限界** | ⚠️ 🔴🔴 **`PN VZ15` **そのもの**のラベル画像は蔵のサイトに**存在しない**。**<br>🔴 **`/vin/pn-vz15/` の PNG 2 点を位置解析した結果、どちらも本文（pos 301,216 の「A découvrir aussi」）より**後ろ**にあり、**関連商品のサムネイル**である —— `PN VZ 16`（pos 304,566）と `La Côte aux Enfants Champagne 2012`（pos 306,120）**<br>🔴 **すなわち本書が読んだのは**隣接版 VZ16 のラベル**である。同一シリーズ・同一意匠だが、**VZ15 の実ラベルは未確認**である**<br>→ **⚠️ この 1 点が本行の判定の唯一の弱点。ただし ①蔵の本文 ②fiche の欄名 の 2 つが**文字による直接証拠**であり、ラベルは補強にすぎない** → Open Questions 1 |

### 🔴 canonical が持つ他の 3 件（OBP 外・参考）

🔍 **`bollinger-pn-vz19`（`NV (Base: 2019)`）／`bollinger-pn-ayc18`（`NV (Base: 2018)`）／`bollinger-cote-aux-enfants-2013`（`2013`）。**
✅ 🔴 **本書が偶発的に確認できた範囲では、PN 2 件の `dosage: 6 g/L` は**いずれも蔵の FR 頁と一致する**（正しい）。**
⚠️ 🔴 **`bollinger-cote-aux-enfants-2013` は**検証できなかった** —— 蔵の現行サイトは
`cote-enfants-champagne-2012 / 2014 / 2015 / 2016` を持つが **2013 だけ無い**。canonical の `Extra Brut — 4 g/L`・`4ha`・
`10+ years sur lie`・`harvested October 10` はいずれも本書では裏を取れていない。**
🔒 **OBP 外レコードの全面検証は本書の範囲外（ブリーフ規則 8）。**

---

## Staff Notes

### ✅ 言ってよいこと

1. ✅ **「アイの家族経営のメゾンで、1829 年 2 月 6 日創業。貴族のヴィレルモンが、自分では商売ができないので、
   酒商のジャック・ボランジェとポール・ルノーダンと組んで作った会社です。」**
2. ✅ 🔴 **「自社畑が 180 ヘクタール、7 つの畑に分かれていて、その 85% がグラン・クリュとプルミエ・クリュ。
   シャンパーニュで**自分の使うブドウの大半を自分で作っている数少ないメゾン**の 1 つです。」**
3. ✅ 🔴 **「木樽仕込みを 1829 年からやめていません。**新樽は一切使わない**——ブルゴーニュでシャルドネを仕込んだ古樽だけ。
   4,000 丁あって、100 年を超えるものもある。シャンパーニュで**最後の専属樽職人**が 1 人で手入れしています。」**
4. ✅ 🔴 **「リザーヴワインの一部をマグナムで寝かせます。蔵書は 100 万本。クリュごと・年ごとに瓶詰めしていて、
   この方法は **1890 年**から確認できると蔵は書いています。」**
5. ✅ 🔴 **「スペシャル・キュヴェはピノ・ノワール 60%、シャルドネ 25%、ムニエ 15%。85% 以上がグラン／プルミエ・クリュ。
   マグナムで **7〜15 年**寝かせたリザーヴが大半を占めます。ドサージュはフランス語版で **6〜7 グラム**。」**
6. ✅ 🔴 **「『スペシャル・キュヴェ』という名前は **1911 年**、英国の代理人が付けました。
   『ブリュット・サン・ザネ（ノン・ヴィンテージ・ブリュット）』ではこの繊細さに見合わない、と。
   だから **`Special` にアクセント記号が付いていない**——英語綴りなんです。」**
7. ✅ 🔴🔴 **「PN VZ15 の **VZ はヴェルズネイ、15 はベースになった年**です。**ヴィンテージ・シャンパーニュではありません。**
   2015 年を土台に、**マグナムで 10 年近く寝かせたピノ・ノワールのリザーヴ**を合わせています。」**
8. ✅ 🔴 **「PN シリーズは 2020 年に始まって、**VZ15 がその第 1 作**です。毎年、主体にするクリュを変えて、
   ピノ・ノワールの違う顔を見せるシリーズ。VZ15 はヴェルズネイ主体に、アイ、ブジー、トーシエールを合わせています。」**
9. ✅ 🔴 **「ヴェルズネイのピノは**深みとエレガンスと張り**、そして**塩気のフィニッシュ**——と蔵が書いています。
   香りはチェリーの種、ジャムにした果実、乾いた無花果。開くとトーストとパティスリー。フィニッシュに**柚子**、と。」**
10. ✅ 🔴 **「蔵自身が『**マニア同士で分け合うワイン**』と書いています。ピノ・ノワールの表情の違いを追いかけたい人向けです。」**
11. ✅ **「どちらも **8〜10℃** で。蔵の推奨です。」**
12. ✅ 🔴 **「ドサージュは PN シリーズでも版ごとに違います。TX17 は 4 グラム、VZ16 と AYC18 と VZ19 は 6 グラム、
    VZ15 は 7 グラム、TX20 と AYC21 は 8 グラム。**『ボランジェは何グラム』という言い方はできません。**」**
13. ✅ **「アイに**フィロキセラを免れた自根の畑**が 2 つ残っています（クロ・サン＝ジャック、ショード・テール）。
    今も**手作業とプロヴィニャージュ（取り木）**で。そこから造るのが『ヴィエイユ・ヴィーニュ・フランセーズ』です。」**
14. ✅ **「マダム・ボランジェは 1941 年から 71 年まで蔵を率いた人です。蔵が今も引用する彼女の言葉があります——
    『嬉しいときにも悲しいときにも飲む。一人のときにも飲むし、人がいるときは義務だと思っている』（1961 年）。」**
15. ✅ **「2012 年から『生きた遺産企業（EPV）』、2023 年 9 月に **B Corp** を取得しています。」**

### ⚠️ Must-Not-Say（言ってはならないこと）

1. 🔴🔴 **「2015 年ヴィンテージのシャンパーニュです」——** **PN VZ15 はヴィンテージ・シャンパーニュではない。**
   `15` は**ベース年**であり、蔵は `socle`（土台）と書き、リザーヴワインを合わせている。
   **ラベルに 4 桁の年号は刷られていない。** メニューの年欄は、キュヴェ名の内部の数字を転記したものである。
   聞かれたら「2015 年を土台にしていますが、ヴィンテージ表記ではありません」と正確に答える。
2. 🔴 **「グラン・クリュのブラン・ド・ノワールです」（PN VZ15 について）——** ヴェルズネイ・アイ・ブジーはグラン・クリュだが、
   **トーシエールはプルミエ・クリュ**である。しかも**ラベルにクリュ階級語は一切刷られていない**（実読済）。
3. 🔴 **「ドサージュ 7〜8 グラムです」（スペシャル・キュヴェについて）——** それは**蔵の英語版と日本語版の数字**である。
   **フランス語版は 6〜7 グラム**。旧 fiche は 8〜9 グラムだった。卓上では「フランス語版で 6〜7 グラム」と言う。
   （canonical の `7-8 g/L` も英語版由来である。）
4. 🔴 **「30〜36 か月熟成です」（スペシャル・キュヴェについて）——** canonical の値であり、
   **蔵は月数を一度も公表していない**（FR / EN / JA / 旧 fiche のすべてで 0 件）。
   蔵の言い方は「**アペラシオン規定の 2 倍以上**」だけである。
5. 🔴 **「オーガニック（ビオ）です」——** 登録簿には 2022 年 7 月からの栽培の転換が記録されているが、
   **蔵は自分では一言も言っていない**（FR 21 頁で `biologique` 0 件）。しかも 2015 年ベースには及ばないし、
   スペシャル・キュヴェは**ロットの年が公表されていない**ので判定できない。
6. 🔴 **「HVE です」「VDC です」——** 蔵が VDC / HVE に言及するのは
   **「買いブドウの供給者を認証に向けて伴走する」**という文脈だけである。自社の認証としては主張していない。
7. 🔴 **「B Corp のシャンパーニュです」——** B Corp は**企業**の認証であって、瓶の中身の属性ではない。
   「メゾンが 2023 年 9 月に B Corp を取得しています」なら正確。
8. 🔴 **「160 ヘクタールです」——** canonical の `house_style` 欄の値。**蔵は 180 ヘクタールと書く**（同じ canonical レコードの
   `terroir` 欄も 180 と書いており、**1 つのレコードの中で矛盾している**）。
9. 🔴 **「1892 年からのマグナム・リザーヴです」——** canonical の値。**蔵は「1890 年から確認できる」と書く。**
10. 🔴 **「92 点です」——** canonical の値。**蔵が自分の頁に掲出しているのは James Suckling 93 点と RVF 91 点**であり、
    92 点はそのどちらでもない。そもそも評点は第三者評価であり、本書は検証していない。
11. 🔴 **「50% を樽で発酵させています」（PN VZ15 について）——** canonical が VZ19 / AYC18 に持つ値であり、
    **VZ15 の樽比率を蔵は公表していない**。「創業以来、最良のクリュは木樽で仕込む蔵です」なら安全。
12. 🔴 **「ヴェルズネイ 40% です」——** canonical が **VZ19** に持つ値である。**VZ15 の村別比率は非公表。**
13. ⚠️ **「アルコール度数は」「pH は」「デゴルジュマンは何年です」——** 蔵は 2 本とも一切公表していない（機械検索で 0 件確認済）。
14. 🔴 **「ソシエテ・ジャック・ボランジェ（グループ・ボランジェ）傘下です」——** **本書は所有関係を確認できていない。**
    SJB という法人は登記簿に実在するが、`CHAMPAGNE BOLLINGER` の役員に SJB は現れず、フランスの公開登記簿は株主を公開しない。
    蔵も一言も書いていない。**確認できていないことを言わない。**
15. ⚠️ **「1829 年に設立された会社です」（法人の話として）——** ブランドの創業は 1829 年だが、
    現在の法人 `CHAMPAGNE BOLLINGER`（SIREN 334594777）の登記は **1986 年**である。
    卓上では「創業 1829 年」で問題ないが、書類の話をするときは混ぜない。
16. 🔴 **「ラ・コート・オー・ザンファンを飲みますか」と勧めるとき——** 蔵は**同名で 2 種類**出している。
    **シャンパーニュ版**と**スティルの赤（コトー・シャンプノワ）**である。必ずどちらか確認する。

---

## Akio's Insight

🖋 **Akio 専用。他者は書かない・書き換えない。**

---

## Canonical Conflict

### 🔴 ① 行 2 は canonical の**欠落**である —— matcher は正しい。設計も既にある

🔍 **行 2 の evidence 逐語：`'Bollinger' の canonical キュヴェ 4 件に一致無し: 'PN VZ15'`。**
🔍 🔴 **実測で裏を取った：928 レコード全文への `bolling` 部分一致は 7 件、うち `producer == "Bollinger"` は **4 件ちょうど**。
残り 3 件（`dom-perignon-2013` `dom-perignon-2010` `alfred-gratien-brut-nv`）は
**別の生産者の `description_en` / `obp_note_en` / `winemaking_en` の中に `Bollinger` の語がある**だけである。**
→ 🔴 **Krug / Dom Pérignon で観測された「evidence が canonical の実保有量を**過少**に述べる」型は本件では**発生していない**。
matcher の報告は正確である。**
✅ 🔴 **そして canonical は `PN` 系の型を**既に正しく持っている** —— `vintage: "NV (Base: 2019)"` / `"NV (Base: 2018)"`。
**スキーマの問題ではなく、レコードが 5 版分（VZ15 / VZ16 / TX17 / TX20 / AYC21）足りないだけである。**
うち `VZ15` が OBP 該当行である。**
⚠️ 🔴 **ただし「Bollinger を埋める」作業を機械的に走らせてはならない。同じ蔵に `La Côte aux Enfants` の
**シャンパーニュ版とスティル版**があり、これはキュヴェ文字列の内部でしか違わない ——**gap ではなく unreachable** である。**
🔒 **canonical は読み取りのみ。1 件も追加していない。**

### 🔴 ② `bollinger-special-cuvee` の `dosage` は誤り —— ただし汚染源が特定できた

| 欄 | canonical | ✅ 蔵 FR（一次） | ⚠️ 蔵 EN / JA | 📄 蔵の旧 fiche | 判定 |
|---|---|---|---|---|---|
| 🔴 **`dosage`** | 🔴 **`Brut — 7-8 g/L`** | ✅ 🔴 **`entre **6 à 7** grammes par litre`** | ⚠️ **`between **7 and 8** grams` / `**7〜8**グラム`** | ⚠️ **`**8 à 9** grammes par litre`** | 🔴 **誤り（FR 基準）。**canonical は EN / JA 版と一致する**** |

🔴 **ブリーフ規則「FR / EN が食い違うときは FR を取る」に従い、蔵の値は **6〜7 g/l** と判定する。**
🔴🔴 **本書の中心的な提案はここにある —— **canonical の `7-8 g/L` は誤植ではなく、EN 頁からの正確な転記である**。
すなわち汚染の原因は「シャンパーニュだから」ではなく「**蔵の英語版から作られたレコードだから**」である。**
✅ 🔴 **この仮説は本件内で検証できる：`bollinger-pn-vz19` と `bollinger-pn-ayc18` の `dosage: 6 g/L` は
**蔵の FR と EN が一致する版**であり、canonical も**正しい**。
すなわち **FR/EN が割れている欄でだけ canonical が外れている**。**
→ 🔴 **`CDX-新規`（提案）：シャンパーニュの canonical における dosage 汚染は、
Billecart-Salmon 19 件・Roederer・Laurent-Perrier・Krug・Philipponnat に続き 6 例目だが、
**「常に汚染されている」という一般化は本件で反証された**。より説明力のある仮説は
**「canonical が生産者の EN 版から作られた欄は、蔵が FR と EN で違う数字を出しているときに外れる」**である。
検出可能な形にするなら「FR 版と EN 版で数値が割れる生産者頁のリスト」を作ればよい。**
🔒 **canonical は読み取りのみ。修正していない。**

### 🔴 ③ `aging: "30-36 months sur lie"` には**生産者側の証拠経路が無い**

🔍 **canonical `bollinger-special-cuvee` の `aging` は `30-36 months sur lie · 2x AOC minimum`。**
🔴 **`winemaking` / `winemaking_en` / `obp_note` にも `30-36ヶ月` `30-36 months` が繰り返し書かれている。**
✅ 🔴 **ところが蔵は月数を**一度も**書いていない —— FR 頁 / EN 頁 / JA 頁 / 📄 旧 fiche（2014 年頃）の
**4 経路すべて**を機械検索して 0 件である。蔵の表現は一貫して
「**un temps de maturation en cave plus de deux fois supérieur aux règles de l'Appellation**」だけである。**
⚠️ 🔴 **`2x AOC minimum` の部分は蔵の記述と一致する（AOC Champagne の NV 最低熟成は 15 か月なので、2 倍＝30 か月）。
すなわち `30-36 months` は**規定から逆算した推定値**でありうる。**それ自体は誤りとは限らない**。**
→ 🔴 **本書が言うのは 1 点：**この数値は蔵の資料に存在しない**。卓上で「30〜36 か月です」と蔵の言葉のように言ってはならない。**
🔴 **`CDX-40` の変種：producer 文字列だけでなく、**数値欄にも「証拠経路の無い値」がある**。
本件は「規定からの逆算値が、生産者の公表値として格納されている」型である。**

### 🔴 ④ 同一レコードの中で `house_style` と `terroir` が矛盾する（160 ha vs 180 ha）

| 欄 | 値 | ✅ 蔵 | 判定 |
|---|---|---|---|
| ✅ **`terroir` / `terroir_en`** | **`180 hectares across seven vineyards, 85% Grand and Premier cru`** | ✅ **`Les **180 hectares** … **7 vignobles distincts** … **85%** de Grands et Premiers crus`** | ✅ **正しい（完全一致）** |
| 🔴 **`house_style`** | 🔴 **`… **160 hectares** cultivated; approximately 100,000 cases per year`** | ✅ **`180 hectares`** | 🔴 **誤り。しかも**同じレコードの別の欄と矛盾する**** |

🔴 **さらに `house_style` の文字列は **4 件の Bollinger レコードすべてに同一のものがコピーされている**（実測）。
`confidence_note`（`Founded date explicitly stated as 6 February 1829 in Aÿ. …`）も同様に 4 件同一である。**
✅ 🔴 **`confidence_note` の内容自体は正しい —— 蔵の `/la-maison/` が「**Le **6 février 1829** est créée la société Renaudin-Bollinger & Cie**」と書く。**
⚠️ 🔴 **`approximately 100,000 cases per year` は蔵の資料に存在しない（FR 21 頁で生産量の記載 0 件）。証拠経路無し。**
→ 🔴 **`CDX-新規`（提案）：**同一レコード内の欄間矛盾を検出する検査が無い**。
`house_style` に `160 hectares`、`terroir` に `180 hectares` が同居していても何もフラグが立たない。
しかも `house_style` は生産者単位でコピーされる欄であり、**1 か所の誤りが全レコードに伝播する**。**

### 🔴 ⑤ その他の格納値

| レコード | 欄 | canonical | ✅ 蔵 | 判定 |
|---|---|---|---|---|
| **`bollinger-special-cuvee`** | **`producer`** | `Bollinger` | ✅ **ラベル・`<title>`・mentions légales・SIRET すべて一致** | ✅ **正しい（`CDX-40` 陰性）** |
| | **`name`** | `Special Cuvée Brut` | ✅ **`Special Cuvée`（アクセント無しの `Special`）＋ ラベルの `BRUT`** | ✅ **正しい** |
| | **`grapes`** | `Pinot Noir 60% / Chardonnay 25% / Meunier 15%` | ✅ **`60% de Pinot Noir, 25% de Chardonnay et 15% de Meunier`** | ✅ **正しい（FR/EN/JA/📄 4 経路一致）** |
| | 🔴 **`dosage`** | 🔴 **`Brut — 7-8 g/L`** | ✅ **`6 à 7 g/l`（FR）** | 🔴 **誤り** → ② |
| | 🔴 **`aging`** | 🔴 **`30-36 months sur lie · 2x AOC minimum`** | ✅ **月数の記載なし。「2 倍以上」のみ** | 🔴 **証拠経路無し** → ③ |
| | **`serving_temp`** | `8-10°C` | ✅ **`entre 8 et 10°C`** | ✅ **正しい**（📄 旧 fiche の `10 à 12°C` から蔵が変更した） |
| | **`subregion`** | `Aÿ` | ✅ **蔵の所在は Aÿ。ただし果実は 7 村から** | ⚠️ **蔵の所在地としては正しい。果実の産地表示としては不正確** |
| | 🔴 **`obp_note` の `1892`** | 🔴 **`1892年から続くリザーヴ・マグナムの伝統` / `dating to 1892`** | ✅ **`attestée depuis **1890**`** | 🔴 **誤り（2 年ずれ）** |
| | 🔴 **`obp_note` の `180ha`** | ✅ **`約180haを自社所有し、その85%が…`** | ✅ **一致** | ✅ **正しい（`house_style` だけが 160 と書く）** |
| | ⚠️ **`points`** | ⚠️ **`92`** | ⚠️ **蔵が自分の頁に掲出するのは **James Suckling 93** と **RVF 91**** | ⚠️ 🔴 **どちらとも違う。第三者評価であり本書は検証しない。ただし「蔵が掲出している数字ではない」ことは記録する** |
| | ⚠️ **`obp_note` の価格** | ⚠️ **`市場価格帯は¥9,000〜13,000前後`** | ⚠️ **蔵は価格を公表していない** | ⚠️ **証拠経路無し。かつ OBP は $300 である** |
| **`bollinger-pn-vz19`** | ✅ **`dosage`** | `Brut — 6 g/L` | ✅ **`6 grammes par litre`** | ✅ **正しい** |
| **`bollinger-pn-ayc18`** | ✅ **`dosage`** | `Brut — 6 g/L` | ✅ **`6 grammes par litre`** | ✅ **正しい** |
| **`bollinger-cote-aux-enfants-2013`** | ⚠️ **全欄** | `Extra Brut — 4 g/L` / `4ha` / `10+ years sur lie` ほか | ⚠️ 🔴 **蔵の現行サイトに **2013 年版の頁が無い**（2012・2014・2015・2016 のみ）** | ⚠️ **検証不能。誤りとも正しいとも言わない** |

🔒 **canonical は読み取りのみ。1 件も編集していない。**

### ⚠️ ⑥ 蔵自身の資料が矛盾する（生産者内部の矛盾）—— Batch 16 型の再現

| 項目 | FR | EN / JA | 📄 旧 fiche |
|---|---|---|---|
| 🔴 **Special Cuvée の dosage** | 🔴 **`6 à 7 g/l`** | ⚠️ **`7 and 8` / `7〜8`** | ⚠️ **`8 à 9 g/l`** |
| **Special Cuvée のリザーヴ magnum 期間** | **`entre 7 à 15 ans`** | **`between 7 and 15 years`** | ⚠️ **`parfois pendant **plus de quinze ans**`** |
| **Special Cuvée の提供温度** | **`8 et 10°C`** | **`8 and 10°C`** | ⚠️ **`10 et 12°C`** |
| ✅ **PN VZ15 の dosage** | ✅ **`7 grammes`** | ✅ **`7 grams`** | — | ✅ **一致（陽性対照）** |

⚠️ 🔴 **時系列で読めば dosage は **8–9 → 7–8 → 6–7** と下がっており、蔵が実際に減らした可能性が高い。
だが **EN と JA が今も `7–8` を出している**以上、これは「更新漏れ」でもある。**
🔴 **どちらであれ本書の扱いは同じ：**FR を採り、EN / JA / 旧 fiche を併記して残す**。**
⚠️ 🔴 **ローカライズの欠陥も 1 件記録する（調査しない）：`/ja/product/pn-vz15/` は
**日本語ではなく英語の本文を返す**（`/ja/product/special-cuvee/` は正しく日本語）。蔵の CMS の問題である。**

### ⚠️ ⑦ intake 側 —— 本件では欠陥を見つけられなかった

🔍 **行 1・行 2 とも `_parts` のパースは**正確**である：**
🔍 **行 1 `{"label": "Special Cuvée", "appellation_display": "Brut", "style": "brut", "rank": null}` —— ✅ 正しい。**
🔍 **行 2 `{"label": "PN VZ15", "appellation_display": "Brut", "style": "brut", "rank": null}` —— ✅ 正しい。
**`rank: null` は正しい**（ラベルにクリュ階級語が無い）。`style: brut` も正しい（7 g/l は法定 `brut` 帯）。**
🔍 **`source_quality_flags` は 2 行とも空で、**これも正しい**（綴りの誤りも階級語の誤りも無い）。**
🔴 **ただし 1 点だけ設計上の指摘がある —— `source_vintage_raw: "2015"` は
**メニューがキュヴェ名の内部の数字を年欄に転記したもの**であり、ラベル上のヴィンテージではない。**
→ 🔴 **`CDX-新規`（提案）：`_parts.label` の末尾に 2 桁数字を持つキュヴェ（`PN VZ15` `PN AYC18` `B13` `B16` …）について、
`source_vintage_raw` がその 2 桁と一致するとき、**それはヴィンテージではなくベース年である可能性が高い**。
canonical 側は既に `"NV (Base: YYYY)"` という表現を持っているので、突き合わせ可能である。
現状は `vintage_state: unresolved` としか出ず、**「年欄の意味が違う」ことがどこにも記録されない**。**
🔒 **matcher は開いていない。挙動の記述にとどめる。**

🔒🔒 **本節の①〜⑦はすべて**報告のみ**である。`migration/out/export/db_wine_canonical.json`・
`research/canonical_conflicts/REGISTER.md`・`obp_intake_normalized_20260804.json`・matcher・`docs/state/` のいずれも
**一切書き換えていない**。本バッチが書いたファイルは `research/producers/bollinger.md` 1 本と、
gitignore される `research/producers/_sources/bollinger/` のキャッシュだけである。**

---

## Sources

### ✅ 生産者著作（本体ドメイン `www.champagne-bollinger.com`）

- ✅ 🔴 **`/robots.txt` —— **HTTP 404（存在しない）**。したがって `Disallow` 0 件・`Crawl-delay` 無し・
  AI エージェント宛の指示文 0 件。**取得を禁じられた経路は 1 つも無い**
- ✅ **`/sitemap.xml`（76,446 B）—— `<loc>` **207 件**を機械列挙。FR（接頭辞なし）**153** / `/en/` **27** / `/ja/` **27**。
  `/sitemap_index.xml` は 404**
- ✅ 🔴 **FR **21 頁**を選択取得（本文合計 **177,241 字**）：
  `/vin/special-cuvee/`（**行 1**）／`/vin/pn-vz15/`（**行 2**）／`/vin/pn-vz16/` `/vin/pn-tx17/` `/vin/pn-ayc18/`
  `/vin/pn-vz19/` `/vin/pn-tx20/` `/vin/pn-ayc21/`（**PN 全 7 版＋1**）／`/la-collection/bollinger-pn/`／
  `/la-maison/`／`/mentions-legales/`／`/cgu/`／`/durabilite/`／`/bcorp/`／`/champagne/`／`/conservation-service/`／
  `/fiche-produit-relative-aux-qualites-et-caracteristiques-environnementales/`／
  `/actualite/magnum-reserve/` `/actualite/vinification-sous-bois/` `/actualite/maison-bollinger/` `/actualite/savoir-faire-durabilite/`**
- ✅ **EN 2 頁（`/en/wine/special-cuvee/` `/en/wine/pn-vz15/`）と JA 2 頁（`/ja/product/special-cuvee/` `/ja/product/pn-vz15/`）
  —— **FR との突き合わせ専用**。数値の一次典拠には使っていない**
- ✅ **`/mentions-legales/`** —— 法人名・RCS `334 594 777`・SIRET `334 594 777 000 16`・TVA `FR 19 334 594 777`・
  資本金 `4 480 000 €`・所在 `16, rue Jules Lobet – BP 4 – 51160 Aÿ`・`Directeur de publication : Charles-Armand de Belenet`
- ✅ **`bollinger25_rapport_durabilite.pdf`（4,626,367 B・`file` で PDF 1.7 と検証済）**
  —— 🔴 **現行サイトが配信する**唯一の PDF**。本書では本文を精読していない**（→ Open Questions 5）
- ✅ 🔴 **ボトル画像 2 点を `/vin/pn-vz15/` から取得し **5 倍に拡大して実読**した ——
  `60aabb.png`（565×1000・**`PN VZ 16`**）と `908b7a.png`（402×712・**`La Côte aux Enfants Champagne 2012`**）。
  🔴 **HTML 内の出現位置を機械測定し、両方とも「A découvrir aussi」（pos 301,216）より後ろにあること
  ＝**関連商品のサムネイル**であることを確認した。`PN VZ15` 自身のボトル画像は同頁に存在しない**

### 📄 生産者著作だが現行サイトから消えている（Internet Archive 経由）

- 📄 🔴 **`SC-FR.pdf`（Special Cuvée の FR fiche technique・2014 年頃）** —
  `https://web.archive.org/web/20140327050426if_/http://www.champagne-bollinger.com/fr_FR/file/32357/product_pdf/file/SC-FR.pdf`
  **188,457 B・1 頁・md5 `a2bb9c4aff3fb37f6d69921e42f7e01d`・`file` で PDF 1.3 と検証済**
- 📄 🔴 **`Fiche technique PN VZ16-EN.pdf`（PN シリーズ第 2 作の fiche・2021 年）** —
  `https://web.archive.org/web/20210703152046if_/https://www.champagne-bollinger.com/media/files/607447a92b87b_Fiche%20technique%20PN%20VZ16-EN.pdf`
  **282,808 B・1 頁・md5 `f09e1ab3d631041553f237965babc57f`・`file` で PDF 1.4 と検証済**
  🔴 **本書の中心的証拠。欄名 `**Base wine: 2016.**` を持つ**
- 📄 🔴 **CDX 走査（`champagne-bollinger.com*`・**9,572 行**）で確認した旧 fiche の一覧（未取得を含む）：
  `SPECIAL CUVEE-FR.pdf` / `-EN.pdf`（2021）、`LGA 2004 / 2005 / 2007 / 2008 / 2012`（FR・EN）、
  `LGAR 2004 / 2005 / 2012`、`BOLLINGER R.D. 2002 / 2004`、`VVF 2006 / 2007 / 2008 / 2009 / 2010`、
  `BOLLINGER ROSE`（FR・EN）、`Dossier-presse-Bollinger.pdf`(IT・UK)、`fiche-cuvee.pdf`。
  🔴 **FR / EN / IT の複数言語で配信されていた。**現行サイトはこれらを 1 件も配信していない****

### 🏛 公的登録簿・規制一次資料

- 🏛 🔴 **`recherche-entreprises.api.gouv.fr`** —
  `?q=334594777` → `CHAMPAGNE BOLLINGER` / SIRET `33459477700016` / NAF `11.02A` / nature `5599` / `date_creation 1986-01-27` /
  `dirigeants`（Bizot ×2・Boudoux d'Hautefeuille・de Belenet・Préveraud de Vaumas・de la Ferté Senectère・de Montgolfier・Grant Thornton） /
  `complements: {est_bio: true, est_patrimoine_vivant: true, liste_idcc: ["0493"]}`。
  `?q=bollinger` → **263 件**。`?q=bollinger&activite_principale=11.02A` → **2 件**（うち 1 件は閉鎖済の Saumur 法人）。
  `?q=societe jacques bollinger` → **13 件**（`SOCIETE JACQUES BOLLINGER (SJB, GROUPE BOLLINGER)` SIREN `335780821` ほか）
- 🏛 🔴 **Agence Bio opendata** — `?siret=33459477700016` → `numeroBio 37260` / `Ecocert France` `FR-BIO-01` /
  `datePremierEngagement 2022-07-21` / `activites: [Production]` / `productions: Raisin de cuve (AB, C1, C2, C3, CS)` /
  活動地 5 か所。**陽性対照 `?nom=drappier` が 3 件を SIRET つきで正しく返す**
- 🏛 **委任規則 (EU) 2019/33 附属書 III A 部** — EUR-Lex `CELEX:32019R0033`（606,835 B）。逐語取得：
  `brut nature` **< 3 g/l（二次発酵後に糖無添加）** / `extra brut` **0–6** / `brut` **< 12** / `extra dry` **12–17** /
  `sec` **17–32** / `demi-sec` **32–50** / `doux` **> 50**
- 🏛 **Verisign RDAP** — `CHAMPAGNE-BOLLINGER.COM`（登録 `2006-10-03` / 満了 `2026-10-03` / 最終更新 `2026-03-10`）
- 🏛 **Internet Archive CDX API** — `champagne-bollinger.com*` の全履歴 **9,572 行**を列挙

### ⚠️ 取得できなかったもの / 読めなかったもの —— **到達不能は不在の証拠ではない**

| 対象 | 結果 |
|---|---|
| 🔴🔴 **TTB Public COLA Registry** | ⚠️ 🔴 **取得できなかった。**<br>🔴 **ブリーフの訂正仕様どおりに試行した —— ①`publicSearchColasBasic.do?action=search` を GET してセッション Cookie を取得 ②`Referer` を付け ③`dateCompletedFrom/To` を **15 年以内**（2012-01-01〜2026-12-31）に収め ④`receivedCodeArray` と `classTypeDesired` を含む完全な form body を `publicSearchColasBasicProcess.do` へ **POST** し ⑤`productOrFancifulName=%BOLLINGER%` と `productNameSearchType=B` を使った。**<br>🔴 **結果：GET・POST とも **HTTP 200** だが、本体は **Imperva の CAPTCHA チャレンジ**である。POST 応答の逐語：**`Your support ID is: 5964387807082193161.`**（GET 側も同型）**<br>🔒 🔴 **回避は一切行っていない（ブリーフ規則 5）。**<br>🔴 **報告：本セッションでも `CDX-46` が**再現した**。Batch 18 の Philipponnat と**同じ結果**である。2 バッチ連続で CAPTCHA に当たっており、`D-2026-08-07-04` の「INTERMITTENT」という性格づけは維持されるが、**直近 2 回は連続で不通**である**<br>⚠️ 🔴 **`publicViewAttachment.do` の取り違えリスク（Hazard 1）には**一切曝露していない** —— 添付を 1 件も取得していないため。md5 検証の対象は Archive 由来の PDF 4 件のみで、**すべて相互に byte-distinct** であることを確認済み |
| ⚠️ 🔴 **`SPECIAL CUVEE-FR.pdf` / `-EN.pdf`（2021 年版）** | ⚠️ 🔴 **Archive から HTTP 200 で返るが、**両方とも正確に 1,048,576 B（= 1 MiB）**で、`pdfinfo` が `Invalid XRef entry` `Missing 'endstream'` を出す。**Archive 側の切り詰めである**。テキスト抽出は 0 バイト**<br>🔴 **→ **使用していない**。代わりに 2014 年版 `SC-FR.pdf`（188,457 B・健全）を使った。**したがって「2021 年時点で蔵が何 g/l と書いていたか」は取れていない**（dosage の変遷の中間点が欠けている） |
| 🔴 **`charte.pdf`（Charte d'éthique）** | 🔴🔴 **`CDX-30` の罠が再現した。**`http://www.champagne-bollinger.com/es/pdf/charte.pdf` は **HTTP 200 で 345,435 B を返す**が、`file` の判定は **`HTML document text`** である（SPA の 404 頁）。**PDF ではない**<br>🔒 🔴 **`file` による本体検証を全ダウンロードに対して行っていたため、**誤って取り込むことはなかった**。Batch 8/9・Batch 18 の教訓がそのまま効いた**<br>⚠️ 🔴 **結果として、ブリーフが挙げる「Charter of Ethics」は**取得できていない**。現行サイトにも `/politique-droits-humains` へのリンクはあるが本書では未取得 |
| ⚠️ 🔴 **`PN VZ15` 自身のボトルラベル画像** | ⚠️ 🔴 **蔵のサイトに**存在しない**。`/vin/pn-vz15/` の PNG 2 点はいずれも「A découvrir aussi」の関連商品サムネイル（`PN VZ 16` と `La Côte aux Enfants Champagne 2012`）である（HTML 内位置で機械確認）**<br>🔴 **本書が読んだのは**隣接版 VZ16 のラベル**。同一シリーズ・同一意匠だが、**VZ15 の実ラベルは未確認**である** → Open Questions 1 |
| ⚠️ 🔴 **`PN VZ15` の fiche technique** | ⚠️ 🔴 **CDX 全 9,572 行を走査したが、`PN VZ15` の fiche は**見つからなかった**。存在が確認できたのは `Fiche technique PN VZ16-EN.pdf` のみ。**「存在しない」とは言わない** |
| ⚠️ 🔴 **FR 153 頁のうち 132 頁** | ⚠️ 🔴 **取得していない。**理由は `CDX-45`（下記）による保守的な運用判断であり、到達不能ではない**<br>🔴 **したがって本書の否定的計数（`biologique` 0 件・`SJB` 0 件・`Lanson` 0 件・月数の記載 0 件など）は、すべて**取得した FR 21 頁 177,241 字の範囲**の測定である。全サイトの主張ではない** |
| 🔴🔴 **`CDX-45`：ToS が robots.txt より厳格** | 🔴 **`robots.txt` は**存在しない**（404）＝機械可読の制限は 0。一方 `/cgu/` と `/mentions-legales/` は逐語でこう定める ——「**Conformément aux dispositions du Code de la propriété intellectuelle sur le droit d'auteur et le droit **sui generis des bases de données**, l'extraction et/ou la réutilisation de la totalité ou d'une partie qualitativement ou quantitativement substantielle des éléments et contenus du Site … ainsi que **l'extraction ou la réutilisation répétée et systématique** de parties qualitativement ou quantitativement non substantielles … est **strictement interdite**.**」**<br>🔒 🔴 **本書は**法的解釈を一切行わない**。条項をデータとして記録し、**Akio の裁定は未決である**と述べる**<br>🔴 **本書が取った保守側への回避（裁定ではない）：①153 頁の一括取得をせず 21 頁に限定 ②長文引用をしない ③否定的計数の範囲を明示する** |
| ⚠️ **`SJB` と `Champagne Bollinger` の資本関係** | ⚠️ 🔴 **フランスの公開登録簿は**株主を公開しない**。`CHAMPAGNE BOLLINGER` の `dirigeants` に SJB は現れない。蔵も一言も書かない。**3 経路すべてで空振り**である** → Open Questions 4 |
| ⚠️ **B Corp 公開ディレクトリ / HVE 名簿 / VDC 名簿 / Demeter** | ⚠️ 🔴 **いずれも照会していない。**蔵が自社について主張していない認証を登録簿で潰す作業は本件では優先しなかった。**「取得していない」とは言わない**（B Corp のみ蔵が主張しているので、次バッチの容易な追加照合先） |
| ⚠️ **`champagne-bollinger.fr`** | ⚠️ **蔵のメールドメインとして `/mentions-legales/` に記載されるが、Web としてアクセスしていない。なりすまし・類似ドメインの判定材料は得ていない** |
| ⚠️ **`bollinger-cote-aux-enfants-2013` の検証** | ⚠️ 🔴 **蔵の現行サイトに 2013 年版の頁が無く（2012・2014・2015・2016 のみ）、CDX でも fiche を発見できなかった。canonical のこのレコードは**検証不能**である** |

⚠️ **本書の OBP 側の値はすべて `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`
（704 行）から機械抽出したものであり、`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
⚠️ 🔴 **`Theseus_Phase0` repo 内に intake JSON は存在しない。次バッチは Desktop 側の絶対パスを使うこと。**
⚠️ **intake の `evidence` 文字列にある `canonical 384 生産者` の類は本書では一度も引用していない。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: YES (~84%)
confidence: High
```

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 🔴 **法人同定が **SIRET 粒度**で完結した（`33459477700016`）。蔵の `/mentions-legales/` の RCS・SIRET・TVA が登録簿と**完全一致**し、サイト真正性ゲートも同時に通過した**<br>🔴 **`CDX-43` を実測して**陰性**と判定 —— 姓 `Bollinger` は登録簿に **263 件**あるが、NAF `11.02A` に絞ると **2 件**（うち 1 件は閉鎖済の別地域法人）。Philipponnat と違い、分離は SIRET 以前に NAF と地理で成立する**<br>🔴 **`CDX-40` 陰性：canonical の `Bollinger` はラベル（5 倍実読）・`<title>`・mentions légales・登記の 4 経路すべてに証拠を持つ**<br>🔴 **登録簿の取締役の姓（Bizot / d'Hautefeuille / de Montgolfier / Law de Lauriston）が蔵の家系記述と一致するという、珍しく強い相互裏づけが取れた**<br>🔴 **減点：**所有・グループ関係が確定できなかった**（1 点）。郵便番号が 3 者で割れる（軽微） |
| 🔴 **Overview** | 🔴 **High** | 🔴 **製品体系を `sitemap.xml` 207 URL の機械列挙から確定。**PN シリーズが 7 版であること**、`La Côte aux Enfants` が**シャンパーニュとスティルの 2 系統**であることを実数で押さえた**<br>🔴 **蔵の自己規定が「5 つの触れうる現実」という**検証可能な形**をしており、5 つとも数値または物理的対象（180 ha / 60% / 100 万本 / 4,000 樽 / 2〜3 倍）に落ちた** |
| ⚠️ **History** | ⚠️ **Medium-High** | ✅ 🔴 **1829-02-06（創業・社名 `Renaudin-Bollinger & Cie`）・1890（マグナム・リザーヴ）・1911（`Special Cuvée` 命名）・1941–1971（Madame Bollinger）・2008（初の家族外 Président）・2017（de Belenet）・2020（PN シリーズ開始）・2023-09（B Corp）が一次資料で確定**<br>🏛 **1957-01-01（SJB 登記）・1986-01-27（Champagne Bollinger 登記）・2006-10-03（ドメイン）・2012（EPV・2 経路）・2022-07-21（bio）が登録簿で確定**<br>⚠️ 🔴 **減点：`Special Cuvée` の組成・dosage の変遷年、`La Côte aux Enfants` をシャンパーニュとして初めて仕込んだ年、7 vignoble の取得年、**SJB との関係の時期**がまったく取れない |
| ⚠️ **Location** | ⚠️ **Medium-High** | ✅ 🔴 **蔵の 7 村（Aÿ / Avenay / Tauxières / Louvois / Verzenay / Cuis / Champvoisy）を品種つきで確定し、🏛 Agence Bio の活動地 5 か所と**独立に突き合わせて一致**を得た**<br>✅ 🔴 **行 2 の産地（Verzenay 主体＋Aÿ・Bouzy・Tauxières）を蔵の逐語で確定し、**Tauxières が Premier Cru であること**から「全部グラン・クリュ」を封じた。かつ**ラベルに階級語が刷られていないこと**を実読で確認した**<br>⚠️ 🔴 **減点：Philipponnat で行った**地籍照合を本件では行っていない**（`La Côte aux Enfants` の面積を蔵が現行頁に書いておらず、照合すべき数値が無い）。区画レベルの情報は蔵がほぼ公表しない |
| ⚠️ **Farming** | ⚠️ **Medium** | 🏛 🔴 **Agence Bio が**陽性対照つきで開通**し、`Production` / `Raisin de cuve` / `AB・C1・C2・C3・CS` / `2022-07-21` という精密な状態を得た。`recherche-entreprises` の `est_bio` とも 2 経路一致**<br>🔴 **Batch 10 ルールの発動条件を数値で確定し、2 行について両方向の主張を封じた**<br>🔴 **「登録簿の方が蔵より多くを語る」という Philipponnat の**逆型**を同定した（本書の一般化可能な収穫）**<br>⚠️ 🔴 **減点が大きい：**蔵は農法をほとんど書かない**。除草剤・殺虫剤・被覆作物・収量制限のいずれについても記述が無い（Philipponnat は全部書いていた）。`/durabilite/` は目標と憲章の頁であって栽培の頁ではない。**ここは資料の不在であって取得の失敗ではない** |
| 🔴 **Winemaking** | 🔴 **Medium-High** | 🔴 **本ドシエの中心。**OBP 2 行**ちょうど**に蔵の専用頁が存在し、組成・dosage・熟成方針・温度を確定した**<br>🔴🔴 **`PN VZ15` の `2015` が**ベース年でありヴィンテージではない**ことを、①蔵の逐語（`socle` ＋ `vins de réserve`）②蔵の fiche の**欄名**（`Base wine:`）③ラベルに年号が無いこと ④同じ蔵の本物のヴィンテージは年号を刷ること、の **4 経路**で決着させた**<br>🔴 **PN 7 版の dosage を機械抽出し、**版ごとに 4 / 6 / 7 / 8 g/l と動く**ことを実測。「この蔵は N g/l」という言い方を封じた**<br>🏛 **`brut` = 12 g/l 未満 を (EU) 2019/33 から実取得し、2 行とも適合すること・`Extra Brut` は名乗れないことを確定した**<br>⚠️ 🔴 **減点：蔵の数値公表が薄い。**樽比率・マロラクティック・デゴルジュマン日・アルコール度数・生産本数が 2 本とも 0 件**。Philipponnat が fiche 29 件を配信していたのに対し、本件は fiche を**全廃**している（publishing regression） |
| ⚠️ **Style** | ⚠️ **Medium-High** | 🔴 **2 本とも蔵の公式テイスティングノートを逐語で取得。**行 2 は蔵自身が「マニア同士で分け合うワイン」と飲み手まで指定しており、卓上でそのまま使える**<br>⚠️ **第三者評点は蔵が掲出している事実だけを記録し、内容は使っていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴🔴 **行 2 を「canonical の**真の gap**」と判定し、**同じ蔵の中に `unreachable` の例（`La Côte aux Enfants` 2 系統）が同居する**ことまで示した。**「Bollinger を埋めよ」を機械的に実行すると重複を作る**という警告を具体的に残せた**<br>🔴 **行 1 は candidate が原理的に発生しない（`Special Cuvée` は蔵に 1 本しかない）ことを sitemap 列挙で示した**<br>🔴 **`V-2`/`V-3` 形状を判定し、Philipponnat とは**向きが逆**（鍵が足りないのではなく鍵の意味が違う）であることを述べた。かつ **canonical に既に `"NV (Base: YYYY)"` という設計がある**ことを実測して、これが設計課題ではなくデータ課題であると確定した**<br>⚠️ **減点：`PN VZ15` 自身のラベルを読めていない（隣接版 VZ16 で代替した） |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴🔴 **dosage の 6 例目を記録しつつ、**「シャンパーニュは常に dosage が汚染」という一般化を本件で反証した** —— PN 2 件は正しく、誤っているのは EN 頁から作られた 1 件だけである。**より説明力のある仮説（FR/EN が割れる欄で外れる）に差し替えた**<br>🔴 **`aging: 30-36 months` に**生産者側の証拠経路が無い**ことを 4 経路の機械検索で確定した（`CDX-40` の数値欄への拡張）**<br>🔴 **`house_style` の `160 ha` が**同一レコードの `terroir` の `180 ha` と矛盾**し、しかも 4 レコードにコピーされていることを実測した**<br>🔴 **`1892` vs `1890`、`points: 92` が蔵の掲出値のどちらでもないことも個別に判定した** |
| 🔴 **Staff Notes** | 🔴 **High** | 🔴 **15 の言ってよいこと、**16 の Must-Not-Say**。「2015 年ヴィンテージです」「グラン・クリュのブラン・ド・ノワールです」「ドサージュ 7〜8 グラム」「30〜36 か月」「オーガニック」「HVE」「B Corp のシャンパーニュ」「160 ヘクタール」「1892 年」「92 点」「50% 樽発酵」「ヴェルズネイ 40%」「SJB 傘下」の 13 の誤りを個別に塞いだ**<br>🔴 **`La Côte aux Enfants` の 2 系統についても卓上の注意を残した** |
| **総合** | 🔴 **High — staff-usable。** | 🔴 **言えること：この蔵が何者か（1829-02-06 創業・家族経営・自社畑 180 ha / 7 村・SIRET `33459477700016`・取締役会が家系そのもの・4,000 樽と最後の専属樽職人・100 万本のマグナム・リザーヴ）、OBP 2 行が**どのワインか**（行 1 = `Special Cuvée` NV に確定、行 2 = `PN VZ15`・蔵に実在するが canonical に無い）、🔴🔴 **行 2 の `2015` がヴィンテージではなくベース年であること**（4 経路で決着）、2 本の組成と dosage、`Brut` が法定帯に適合すること、ラベルに何が刷られ何が刷られていないか（5 倍実読）。**<br>🔴 **言えないこと：米国輸入ラベルの内容（COLA が CAPTCHA で塞がっている・2 バッチ連続）、`PN VZ15` の樽比率・村別比率・マロラクティック・デゴルジュマン日・アルコール度数・生産本数（**すべて蔵が公表していない**）、`Special Cuvée` のロットの年（**日付づける情報が一切無い**）、`SJB` との資本関係（**3 経路すべて空振り**）、`La Côte aux Enfants 2013` の内容（蔵に頁が無い）。**<br>🔴 **本ドシエの性格：Philipponnat が「per-vintage 資料も法人同定も登録簿照合もすべて開通し、塞がっているのは米国側だけ」型だったのに対し、本件は「**法人同定と登録簿は完全に開通したが、蔵が数値の公表をやめている**」型である。fiche technique を全廃した publishing regression が、そのまま数値層の薄さになっている。**<br>🔴 **そして本ドシエ最大の価値は 4 点にある —— ①**メニューの年欄に入っている値がヴィンテージではない**という、これまでのどのバッチにも無かった型を、蔵の**欄名**（`Base wine:`）という設計レベルの証拠で決着させたこと ②同一の生産者の中に **gap と unreachable が同居する**ことを示し、「埋めよ」の機械的実行に具体的な警告を残したこと ③dosage 汚染の**一般化を自分で反証し**、より検出しやすい仮説（FR/EN が割れる欄）に差し替えたこと ④**登録簿が蔵より多くを語る**という Philipponnat の逆型を同定したこと。** |

---

## Open Questions

1. 🔴🔴 **`PN VZ15` そのもののラベル確認。**
   ✅ **本書が 5 倍拡大で実読したのは**隣接版 `PN VZ 16`** のラベルである（`/vin/pn-vz15/` の関連商品サムネイル）。
   そこには **4 桁の年号が無く**、右下に `BRUT`、下段に `PRODUCE OF FRANCE` `ÉLABORÉ PAR BOLLINGER · AŸ · FRANCE` が刷られていた。**
   ⚠️ 🔴 **`PN VZ15` のボトル画像は蔵のサイトに存在しない。CDX にも fiche が無い。**
   **確認すべき点：① VZ15 の実ラベルにも 4 桁の年号が無いか ② `BRUT` の表示 ③ 裏ラベル（輸入者・度数・ロット）。**
   → 🔴 **卓上での現物確認が最短経路である。TTB COLA が通れば米国輸入ラベルからも取れる（下記 3）。**
   🔴 **本書の判定（`2015` はベース年）は蔵の**本文**と**fiche の欄名**という 2 つの文字証拠で成立しており、
   ラベルは補強にすぎない。したがってこれは判定を覆す論点ではなく、**確度を上げる論点**である。**

2. 🔴🔴 **canonical に `PN VZ15` を追加するかどうか、そして**どう追加するか**。**
   🔍 **canonical は `bollinger-pn-vz19`（`vintage: "NV (Base: 2019)"`）と `bollinger-pn-ayc18`（`"NV (Base: 2018)"`）を持つ。
   **表現形式は既に確立している。** `bollinger-pn-vz15` / `vintage: "NV (Base: 2015)"` が自然な形である。**
   ⚠️ 🔴 **ただし本書は canonical を書き換えないので、**判断も設計も行わない**。報告のみ。**
   🔴 **同時に注意：蔵は PN を **7 版**持ち、canonical は 2 版しか持たない。
   OBP に無い 4 版（VZ16 / TX17 / TX20 / AYC21）も同じ形で欠けている。
   埋めるなら**シリーズ単位**で埋めるのが整合的だが、それは Research Layer の範囲外である。**
   🔒 **`REGISTER.md` には一切書いていない。**

3. ⚠️ 🔴 **TTB COLA の再試行（2 バッチ連続で不通）。**
   🔴 **Batch 18（Philipponnat）と本バッチで**連続して** Imperva の CAPTCHA が返った。
   本バッチの support ID は `5964387807082193161`。🔒 **回避していない。**
   🔴 **`D-2026-08-07-04` の「INTERMITTENT」は維持するが、**直近 2 回の実測は 2/2 で不通**である。
   IP／セッション依存の可能性が高いままだが、「たまに通る」の頻度は下方修正すべきかもしれない。**
   🔴 **取れれば ①`PN VZ15` の米国ラベルに `2015` が刷られているか（＝本書の中心的判定の最終確認）
   ②輸入者 ③アルコール度数 が一挙に確認できる。**
   ⚠️ 🔴 **その際は `publicViewAttachment.do` の取り違え（Hazard 1）に注意すること。本書は添付を 1 件も取っていないため、
   この汚染には**曝露していない**。**

4. 🔴🔴 **`SJB / Société Jacques Bollinger` と `Champagne Bollinger` の関係。**
   🔴 **ブリーフは「corporate parent structure (SJB / Société Jacques Bollinger)」を前提としたが、
   **本書はそれを裏づける一次資料を 1 件も取得できなかった**。**
   🏛 **取れたこと：`SOCIETE JACQUES BOLLINGER (SJB, GROUPE BOLLINGER)` SIREN `335780821` / NAF `70.10Z`（持株会社）/
   Paris 75008 / 1957 年設立 / 会長は `BIZOT` / `LANGLOIS & HUBERT BROCHARD`・`BOLLINGER DIFFUSION`・`C.P.E.F.`・
   `FONCIERE SJB`・`CHARTE SAS` の `Président de SAS`。後 2 者は `51160 AY-CHAMPAGNE`（2024-10-28 設立）。**
   🔴 **取れなかったこと：`CHAMPAGNE BOLLINGER`（`334594777`）の `dirigeants` に SJB は**現れない**。
   同社は SA であり取締役は全員自然人。**フランスの公開登録簿は株主を公開しない。**
   蔵の FR 21 頁に `SJB` `Lanson` `actionnaire` `filiale` はいずれも **0 件**。**
   → 🔴 **本書は所有関係を**主張しない**。🏢 レイヤーは空のままである。**
   **確認すべき点：① `bollinger25_rapport_durabilite.pdf` に法人構造の記載があるか（未読・下記 5）
   ② `sjb.fr` 等のグループ公式サイトの存在 ③ BODACC の年次計算書に親会社が記載されるか。**
   🔴 **Cheval Blanc 型（蔵が沈黙）であることは確かだが、Philipponnat と違い**親会社側の自己記述が取れていない**ため、
   本件は「沈黙」ではなく「**未確認**」である。この区別を次バッチは崩さないこと。**

5. ⚠️ 🔴 **`bollinger25_rapport_durabilite.pdf`（4.6 MB）の精読。**
   🔴 **これは**現行サイトが配信する唯一の PDF** であり、生産者著作である。本書では取得し PDF であることを検証したが、
   **本文を精読していない**（本バッチの時間配分をラベル実読と登録簿照合に振ったため）。**
   🔴 **ここに入っている可能性が高いもの：①bio 転換の自己説明（サイト本文に 0 件なのが不自然）
   ②法人構造・グループ（Open Questions 4）③7 vignoble の面積内訳 ④B Corp のスコア ⑤SET の現在値。**
   → **次バッチの**最も費用対効果の高い**作業対象である。**

6. ⚠️ 🔴 **`Special Cuvée` の dosage 変遷の中間点。**
   🔴 **判明している 3 点：📄 2014 年頃 `8 à 9 g/l` → ⚠️ EN/JA（現在）`7 à 8` → ✅ FR（現在）`6 à 7`。**
   ⚠️ 🔴 **2021 年版の FR/EN fiche が Archive にあるが、**両方とも 1 MiB ちょうどで切り詰められており読めない**。
   別の snapshot timestamp を試せば取れる可能性がある。**
   🔴 **これが取れれば「蔵が実際に減らしたのか、EN の更新漏れなのか」が確定する。
   §Canonical Conflict ② の仮説（EN 由来の欄が外れる）の検証にも直接効く。**

7. ⚠️ 🔴 **`CDX-45` の裁定（Akio 待ち・Batch 17 から継続）。**
   🔴 **本件で**再発した**。しかも `robots.txt` が**存在しない**（＝機械可読の制限が 0）のに ToS が
   「répétée et systématique な抽出の禁止」を明記するという、`CDX-45` の最も純粋な形である。**
   🔴 **本書は保守側に倒し、sitemap 153 頁のうち **21 頁**しか取得しなかった。
   その代償として、否定的計数（`biologique` 0 件など）の範囲が全サイトではなく 21 頁に限られている。**
   🔴 **裁定が出るまで、次バッチも同じ制約を負う。**Akio の判断が研究の網羅性に直接効いている**唯一の未決事項である。**

8. ⚠️ **`bollinger-cote-aux-enfants-2013` の検証（OBP 外）。**
   🔍 🔴 **canonical はこのレコードを持つが、蔵の現行サイトに **2013 年版の頁が無い**（2012・2014・2015・2016 のみ）。
   CDX にも fiche が見つからない。`Extra Brut — 4 g/L`・`4ha`・`10+ years sur lie`・`October 10 harvest` はすべて未検証である。**
   ⚠️ 🔴 **かつ蔵は同名で**スティルの Coteaux Champenois** も出しており、
   canonical に `La Côte aux Enfants`（シャンパーニュでない方）を追加すると重複を作る。**
   🔒 **本書ではブリーフ規則 8 に従い着手していない。次回の作業対象として残す。**
