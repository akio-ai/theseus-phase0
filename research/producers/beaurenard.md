# Domaine de Beaurenard

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer == "Domaine de Beaurenard"` のレコードは 0 件である。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`beaurenard.fr`。真正性は §Sources で登記・RDAP 照合済み）
> `📄` **同一ドメインの旧版を Internet Archive から復元したもの**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Châteauneuf-du-Pape・Rasteau cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ TTB COLA ／ AFNIC RDAP）
> `🏢` **機関発行者**（Inter Rhône ＝ ヴァレ・デュ・ローヌの職業間組織 ／ Fédération des Syndicats de Producteurs de Châteauneuf-du-Pape ／ Demeter France ／ Biodyvin＝SIVCBD）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**（`obp-beverage-2026-08:69987e0486` ＝ inventory `source_line_no` 750 ／ `obp-beverage-2026-08:fa20e75e4f` ＝ inventory `source_line_no` 1103）
>
> ---
>
> 🔴🔴 **① 本バッチの主問い —— `Le Boisrenard` は赤と白の両方が実在する。メニューは正しい。2 行は同名の別ワインである。**
> ✅ **造り手の `/vins/` は `Le Boisrenard` を **`Rouge / AOC Châteauneuf-du-Pape`** と **`Blanc / AOC Châteauneuf-du-Pape`** の 2 本として並べる。**
> 🔴 ✅ **しかも OBP の 2 ヴィンテージがそれぞれ実在する —— 赤の Boisrenard は `2022 / 2021 / 2020 / 2019 / 2018` を、白の Boisrenard は `2024 / 2023 / 2022 / 2021 / 2020 / 2019 / 2018` を、造り手自身がヴィンテージ切替タブとして公開している。**
> 🔴 ✅ **該当 2 ヴィンテージのテクニカルシート（造り手署名の PDF）を実体取得した: `Domaine de Beaurenard - Le Boisrenard Rouge 2021`（3 頁・md5 `f3cd0efeec9a75b157e7c3cfca261548`）／ `Domaine de Beaurenard - Le Boisrenard Blanc 2022`（2 頁・md5 `d0250333573284245adb43a28e4050a6`）。**
> 🔴 🏢 **独立の第 2 経路で裏が取れている —— Demeter France の認証事業者レコード `SCEA PAUL COULON` の製品リストが、**`Vin blanc Châteauneuf-du-Pape "Boisrenard" 2015 à 2025`** と **`Vin rouge châteauneuf-du-pape "le boisrenard" 2012 à 2023`** を**別品目として**掲げる。造り手サイトに依存しない層で、両色・両ヴィンテージが覆われている。**
> 🔴 📄 **第 3 経路（Internet Archive の CDX 索引）でも 2006 年から両色が並存する: `/pages/2_3boisrenardrouge.htm` と `/pages/2_4boisrenardblanc.htm`、`/images/lesvins/Boisrenard-Rouge.jpg` と `Boisrenard-Blanc.jpg`、`FICHE_CHATEAUNEUF-DU-PAPE_BOISRENARD_ROUGE_2020.pdf` と `..._BLANC_2020.pdf`。**20 年前から 2 色である。**
> → 🔴 **結論: **mis-sectioning ではない。清潔な positive case である。**intake が白行だけに付けた `source_quality_flags: ["section_colour_conflict"]` は **false positive** である。** → §Canonical Conflict ②
>
> 🔴🔴 **② その代わり、卓上の危険が別の場所に移った —— 2 本のラベルは書式が同一で、色でしか見分けられない。**
> 🔴 **造り手の fiche PDF から抽出したボトル画像 2 枚を実体で読んだ（md5 赤 `0aa08cb1279e5c9957fbdaa473e9fc27` / 白 `778d5abc2aaaf06802290d6e32645589`、別バイト）。ラベルの文字列は**赤白で完全に同一**である: `VIEILLES VIGNES` ／ 教皇紋章 ／ `DOMAINE DE BEAURENARD` ／ `Châteauneuf du Pape` ／ 赤字の `Le Boisrenard` ／ `FAMILLE COULON VIGNERONS`。**
> 🔴 **違うのはラベルの外側だけ —— **キャップシール（赤 vs 金）**と、**首の楕円シールに刷られた年（2021 / 2022）**、および瓶の色。**ラベルだけを見ても色は決まらない。** → §Staff Notes ⚠️ ①
>
> 🔴 **③ 認証はこのボトルに届く。しかも「1980 年代から有機」は誤りである。**
> 🏛 **Agence Bio（SIRET 引き・`CDX-85`）: `numeroBio 112712` / `DOMAINE DE BEAURENARD` / `datePremierEngagement 2007-05-04` / `etatCertification: ENGAGEE` / Ecocert France。**`dateArret` も `dateSuspension` も `null`（`CDX-76` の形は本件に無い）。2021 年収穫・2022 年収穫はどちらも窓の内側にある。**
> 🔴 ✅ **造り手も同じ年を書く: `ils commencent les certifications Ecocert et Demeter dès 2007`。**🏢 **Demeter France も `Depuis 2007, l'ensemble du vignoble est en culture biologique (certifié par Ecocert) et même cultivé en biodynamie (certifié par Demeter)` と書く。3 層一致。**
> ⚠️ 🔴 **「1980 年代から有機認証」は本 run のどの層にも無い。造り手が書くのは「1980 年代半ばから**実践**し、20 年以上観察したのち 2007 年に**認証**を開始した」である。実践年と認証年を混ぜないこと。** → §Staff Notes ⚠️ ③
>
> 🔴 **④ ビオディナミは Agence Bio に載らない。3 系統を別々に叩いて、2 つが当たり 1 つは空欄だった。**
> 🏢 **Demeter France: 認証事業者レコードが **2 件**（`SCEA PAUL COULON` ＝ ドメーヌ本体、`SAS FAMILLE COULON` ＝ 別法人）。両方とも `Vins, bières et spiritueux`。**
> 🏢 **Biodyvin（SIVCBD、2025 年 224 adhérents）: 会員表に `Domaine de Beaurenard / 84231 / Châteauneuf du Pape / Rhône` が現に載る（`Code Adhérent 255`）。**🔴 ⚠️ **ただし個別 fiche の `Date d'entrée au sein du SIVCBD` 欄と `Label Biodyvin` 欄は**どちらも空**である。陽性対照（`Domaine d'Ouréa` ＝ `2021` / `En conversion`）では両欄が埋まっているので、これは「取得できなかった」ではなく「登録簿がその値を持っていない」である。**加入年を言わないこと。**
> 🏛 **HVE 公式 annuaire（実測 25 330 行 = ヘッダ 1 ＋ データ 25 329）: `BEAURENARD` は **0 行**。陽性対照は通っている（Châteauneuf-du-Pape コミューン 12 行・Rasteau コミューン 16 行・Vaucluse 686 行・アクセント対照 `CHÂTEAU` 923 行）。**HVE を持たないのは、有機＋ビオディナミの経路を選んでいるからだと読むのが自然だが、造り手はそう述べていない。断定しない。**
>
> 🔴🔴 **⑤ INAO で `CDX-92` の直撃を食らった —— 取得した PDF は **5 AOC の束**だった。**
> 🔴 **`document_administratif-dc972687-…` は `file` で `PDF 1.6・58 頁`。本文を頁ごとに検分すると、**Châteauneuf-du-Pape（1–11 頁）・Gros Plant du Pays nantais（12–）・Muscadet（24–）・Saint-Bris（36–）・Tavel（47–）**の 5 本が 1 ファイルに綴じられている。**
> 🔴 **しかも「引用符付き固有名の出現回数」で判定すると**間違える**: `Tavel` 15 回・`Muscadet` 14 回・`Saint-Bris` 9 回に対し `Châteauneuf-du-Pape` は **5 回**。**頻度は完全に誤誘導する。**正しい識別は各頁冒頭の `Cahier des charges de l'appellation d'origine contrôlée « … »` 行を読むことだけだった。**
> 🔴 **フッタも `1/11`〜`11/11` のあと `1/12`〜`12/12` と**リセットする**。頁番号も識別子にならない。**
>
> 🔴 **⑥ ブリーフィングの法令前提を 2 つ、本文で否定した。**
> 🔴 🏛 **`« mise en bouteille dans la région de production »` は **2011 年版 CDC の本文に 1 語も存在しない**（`mise en bouteille` 0 回・`région de production` 0 回）。Châteauneuf-du-Pape の産地内瓶詰め義務を CDC の規定として語ってはならない。**
> 🔴 🏛 **`no irrigation` も誤り —— CDC は `L'irrigation peut être autorisée conformément aux dispositions de l'article D. 645-5`（灌漑は**条件付きで許可されうる**）と書く。禁じているのは `submersion volontaire` と灌漑設備による施肥だけである。灌漑区画は最大負荷が `6000` → `4500 kg/ha` に下がる。**
> 🔴 🏛 **一方 `tri qualitatif de la vendange est obligatoire` は**本当に法令要件**である（手摘みも `Les raisins sont récoltés manuellement. Le recours à la machine à vendanger est interdit.`）。**造り手の美点として語らないこと。** → §Staff Notes ⚠️ ⑤
> 🔴 🏛 **品種は **18 と 13 の両方が正しい** —— CDC 第 V 章は 18 の品種名を列挙し、CDC 自身が第 X 章で `dix-huit cépages` と書く。色違いを 1 品種に畳むと 13（clairette B+rose、grenache B+G+N、piquepoul B+G+N）。✅ 造り手と 🏢 Fédération は 13 で数える。**どちらかを「誤り」と言わないこと。** → §Staff Notes ⚠️ ④
>
> 🔴 **⑦ Internet Archive 事前プローブ（Phase 23 Step 0）—— 本ドシエの天井を決めた数字**
> 📄 **`beaurenard.fr`（`matchType=domain`、collapse=urlkey、上限なし）＝ **実測 2 208 URL**。最古 `20000920070242 http://www.beaurenard.fr:80/`、最新 2026 年。年別: 2000:2 / 2001:8 / 2002:1 / 2003:1 / 2005:593 / 2006:573 / 2007:22 / 2008:68 / 2009:3 / 2010:58 / 2011:18 / 2012:8 / 2013:72 / 2014:7 / 2015:16 / 2016:126 / 2017:8 / 2018:23 / 2019:8 / 2020:12 / **2021:60 / 2022:18 / 2023:16** / 2024:237 / 2025:181 / 2026:69。**
> 🔴 **`.pdf` を含む URL は **215 本**。うちヴィンテージ別テクニカルシートが 2004 年から 2020 年まで連続して存在する（`/pages/pdf/<year>/…`）。**`D-2026-08-08-09` の言う「一度発した声」が、この造り手には 20 年分ある。**
> 🔴 **`Boisrenard` を含むアーカイブ URL は **37 本**。うち **赤白の対**が繰り返し現れる（2004・2005・2013・2020 の fiche PDF、2006 の htm 頁、`Boisrenard-Rouge.jpg` / `Boisrenard-Blanc.jpg`）。**
> ⚠️ **キャプチャは 2021（60）・2022（18）・2023（16）を**straddle している**が、🔴 **その期間の Boisrenard 個別 fiche は archive に無い**（`pages/pdf/2021/` に在るのは `FICHE_CHATEAUNEUF-DU-PAPE_BLANC_2021` ほか 3 本、`pages/pdf/2022/` は press book のみ）。**幸い、対象 2 ヴィンテージの fiche は**現行サイトで生きている**ので archive に依存しなかった。**
> ⚠️ **別ドメイン: `beaurenard.com` = 591 URL（2001 年〜、現在は同一運営かどうか未確認）／ `domainedebeaurenard.fr` = 29 URL で **中身は OVH のパーキング頁**（`/__ovh/…`）。**後者を旧公式サイトと誤認しないこと。**
> 🔴 **ブリーフィングが警告した「ドメイン名形状のプローブが別の生産者を返す」罠は**発生しなかった**。帰属は 3 点で確認した —— キュヴェ名（`Boisrenard`）・住所（`Avenue Pierre de Luxembourg, 84230`）・法人名（`SCEA PAUL COULON`、RDAP の registrant と一致）。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で **2 アクションとも** challenge に遭遇した（`CDX-46` / `D-2026-08-08-02` に従い各 1 回で停止）。**not retrieved であって not registered ではない。**ブランド文字列 3 種（`BEAURENARD` / `DOMAINE DE BEAURENARD` / `PAUL COULON`）の分離検索は**一度も実行できていない**。** → §Sources
> ⚠️ **② 🏢 Inter Rhône の AOC 別 bio / HVE 比率（Batch 22 の未解決課題）は本 run でも解いていない。**推測で割り当てていない。**ただし 🏢 Fédération 側が AOC 単位の値（`35% des surfaces de l'AOC sont conduites en agriculture biologique ou biodynamie`）を出しているので、この 1 点は別経路で埋まった。** → §Open Questions 5
> ⚠️ **③ 面積の数字が造り手の中で食い違う。✅ `notre-manifeste` は `33,5 hectares`（CdP）＋ `25`（Rasteau）＋ `10`（CdR、2011 年から）、🏢 Demeter France と 🏢 Fédération はどちらも `32` ＋ `25` ＋ `6` と書く。**どちらも採らず両論を保存した。** → §Open Questions 1
> ⚠️ **④ 世代数も食い違う。✅ `nos-racines` は Paul Coulon を `6e génération`・父 Léon を `5ème génération` と書き、✅ `notre-manifeste` と 🏢 Demeter France は `8 générations` と書く。**「何代目」を口にしないのが安全。** → §Staff Notes ⚠️ ⑥
> ⚠️ **⑤ 2021 赤・2022 白の分析値（度数・pH・総酸・生産本数）は造り手の fiche に**印字されていない**。fiche は `CÉPAGES` / `DÉGUSTATION` / `ACCORDS` / `PRESSE` の 4 欄で、分析値欄が存在しない。**第三者評（Decanter の `4,000 bottles made`）で代用していない。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Beaurenard`**（`producer_heading` / `producer_or_brand`、2 行とも）<br>🔍 **白行（750）: `product_name: "Le Boisrenard"` ／ `classification_text: "Châteauneuf-du-Pape"` ／ `vintage_text: "2022"` ／ `ignored_trailing_numeric: "340"`**<br>🔍 **赤行（1103）: `product_name: "Le Boisrenard"` ／ 同 classification ／ `vintage_text: "2021"` ／ `"320"`**<br>🔴 **引用符の種類が 2 行で違う（白 `“…”` ダブル、赤 `‘…’` シングル）。どちらも `_parts.label` に正しく落ちている** |
| **公式表記** | ✅ **`Domaine de Beaurenard`**（`beaurenard.fr`）／ ✅ **連絡先頁の署名は `Domaine de Beaurenard – Famille Coulon`** |
| 🔴 **ラベル実物の文字列**（fiche PDF から画像抽出・md5 検証済み） | 🔴 **赤白**同一**: `VIEILLES VIGNES` ／ 教皇紋章（三重冠＋鍵） ／ `DOMAINE DE BEAURENARD` ／ `Châteauneuf du Pape`（金の飾り字） ／ **赤字の `Le Boisrenard`** ／ `FAMILLE COULON VIGNERONS`**<br>🔴 **瓶は AOC 共通の紋章エンボス瓶（`Châteauneuf du Pape` ＋ 鍵 ＋ `Contrôle`）**<br>🔴 **色の識別点は**ラベルの外**にある: キャップシール（赤 = 赤ワイン／金 = 白ワイン、どちらも `BEAURENARD` の刻印）＋ 首の楕円シールの年（`2021` / `2022`）** |
| 🔴 **法人（🏛 公的登録）** | 🔴 🏛 **`SCEA PAUL COULON ET FILS`（sigle `BEAURENARD`）／ SIREN `329152631` ／ SIRET `32915263100019` ／ `nature_juridique 6597`（SCEA）／ TVA `FR39329152631`**<br>🏛 **siège = `DOMAINE DE BEAURENARD AVENUE PIERRE DE LUXEMBOURG 84230 CHATEAUNEUF-DU-PAPE`（commune INSEE `84037`、`44.05365, 4.83472`）**<br>🏛 **`activite_principale: 01.21Z`（`naf25 01.21Y`）／ `date_creation 1983-09-01` ／ `date_debut_activite 2008-01-01` ／ `etat_administratif: A` ／ `nombre_etablissements: 1` ／ `tranche_effectif_salarie: 11`（2023 年基準）／ `liste_idcc: ["7024"]`**<br>🔴 **`est_bio: true` ／ `liste_id_bio: [112712]`**（Agence Bio 番号が登記側にも刻まれている）<br>⚠️ **`finances` は `null`** |
| 🔴 **役員（🏛 登録）** | 🏛 **`ANTONIN COULON`（1993-01）— Gérant et associé indéfiniment responsable**<br>🏛 **`DANIEL COULON`（1960-12）／ `FREDERIC COULON`（1965-02）／ `PAUL COULON`（1935-04）／ `REGINE COULON (SARAZIN-ROYER)`（1940-05）— いずれも Associé indéfiniment responsable**<br>🏛 **法人社員 2 社: `FREDERIC COULON ET FILS`（SIREN 449514710）／ `DANIEL COULON ET FILS`（449668961）**<br>🏛 **`FREDERIC MENON & ASSOCIES`（818494874）— Commissaire aux comptes titulaire** |
| 🔴 **同一家族の別法人（🏛 登録）** | 🔴 🏛 **`GFA DU DOMAINE DE BEAURENARD` ／ SIREN `347547648` ／ NAF `68.20B`（農地保有）／ `nature_juridique 6534`（GFA）／ 同一住所 ／ `date_creation 1988-06-29` ／ Gérant = Frédéric、社員に Antonin・Daniel・Jules(1993-03)・**Justin(2009-05)**・Léon(1944-04)・Sylvie(1969-02)・Victor(1989-10)**<br>🔴 🏛 **`FAMILLE COULON` SAS ／ SIREN `831204318` ／ NAF `11.02B`（ワイン製造）／ `10 AVENUE PIERRE DE LUXEMBOURG` ／ `date_creation 2017-07-26` ／ Président = Antonin Coulon ／ TVA `FR16831204318` ／ `est_bio: true`・`liste_id_bio: [119852]`**<br>⚠️ 🏛 **`PAUL COULON`（個人事業、SIREN `783222433`、NAF `01.21Z`、`DOMAINE DE BEAURENARD RTE AVIGNON`、`date_creation 1900-01-01`）—— 歴史的な個人登録が今も `A`（活動中）で残っている。`est_bio: false`** |
| **ドメイン** | ✅ **`beaurenard.fr`**（🏛 RDAP: registration `1999-04-19`、registrant `SCEA PAUL COULON` / `10, avenue de Pierre de Luxembourg / Châteauneuf-du-Pape / 84230`、status `active`）<br>⚠️ **`beaurenard.com` は archive に 591 URL（2001 年〜）。本 run では現況を確認していない**<br>❌ **`domainedebeaurenard.fr` は archive 上 OVH のパーキング頁。旧公式サイトではない** |
| **canonical id** | 🔴 **0 件**（§Canonical Conflict） |
| **store 層 shell** | 🔍 **`rs:pro:770a7f2af62e7c6a`（producer）／ `rs:pro:83b6b35dba37bdac`（product）／ `rs:rel:164ea662ab24f9e8`（release=750）／ `rs:rel:e3b7ca6935327e35`（release=1103）の 4 shell。全て `canonical: {}`、`identity_basis: source_exact`、`verification_status: unverified`、`first_seen 2026-07-29T15:58:08+00:00`**<br>🔴 ⚠️ **product shell が 1 つしか無い —— **赤白 2 本が同じ product に畳まれている**。release 段でしか分岐していない** → §Canonical Conflict ③ |

### 🔴 🏛 4 法人の役割分担 —— **登記だけで読み取れる範囲**

| 法人 | 🏛 SIREN | NAF | 設立 | 読み取れること |
|---|---|---|---|---|
| 🔴 **`SCEA PAUL COULON ET FILS`（BEAURENARD）** | **329152631** | **01.21Z** | **1983-09-01** | 🔴 **営農主体。Agence Bio `112712` と Demeter `SCEA PAUL COULON` の名義人。`Le Boisrenard` 赤白はここの製品** |
| **`GFA DU DOMAINE DE BEAURENARD`** | **347547648** | **68.20B** | **1988-06-29** | **農地保有主体。社員 8 名すべて Coulon。1944 年生まれから 2009 年生まれまで 4 世代が連名** |
| 🔴 **`FAMILLE COULON` SAS** | **831204318** | 🔴 **11.02B（ワイン製造）** | **2017-07-26** | 🔴 **Antonin Coulon が単独 Président。Demeter に**別レコード**を持ち、製品も別（`BiotifulFOX` / `Le Petit Renard` / `Lubie` / `Rollier` / `Rouget` / AOP Ventoux / `"famille coulon"` 銘の CdP・CdR・Rasteau）** |
| ⚠️ **`PAUL COULON`（個人事業）** | **783222433** | **01.21Z** | **1900-01-01** | ⚠️ **休眠に見えるが `etat_administratif: A`。Agence Bio は `nbTotal: 0`** |

🔴 **ここが本件で最も実務的に危険な点である —— `FAMILLE COULON` SAS は Demeter 上で **`Vin rouge châteauneuf-du-pape "famille coulon" 2019 - 2020`** という**別の Châteauneuf-du-Pape** を持っている。**「Coulon の Châteauneuf」は 2 種類ある。** → §Staff Notes ⚠️ ⑦
⚠️ 🔴 **ただし登記は「どちらの法人がどのボトルを瓶詰めしたか」を 1 語も書いていない。上表が確立するのは法人の存在・NAF・設立日・役員だけである。**

### ⚠️ 同名・近名（`CDX-43`）—— **`Beaurenard` は清潔、`Coulon` は汚染されている**

🏛 **企業登録の `Beaurenard` は `total_results: 36`。ワインに関係するのは Châteauneuf-du-Pape の 2 件（`SCEA PAUL COULON ET FILS` と `GFA DU DOMAINE DE BEAURENARD`）だけである。**

| 🏛 SIREN | 名称 | 所在 | NAF | 判定 |
|---|---|---|---|---|
| 🔴 **329152631** | 🔴 **SCEA PAUL COULON ET FILS (BEAURENARD)** | **84230 CHATEAUNEUF-DU-PAPE** | **01.21Z** | 🔴 **本ドシエの対象** |
| **347547648** | **GFA DU DOMAINE DE BEAURENARD** | **84230 CHATEAUNEUF-DU-PAPE** | **68.20B** | **同一家族の土地保有主体** |
| ❌ **103715546** | **BEAURENARD** | **71520 MATOUR** | **66.30Z（資産運用）** | ❌ **無関係。2026-04-10 設立** |
| ❌ **943096487** | **FLEXOL BEAURENARD** | **45000 ORLEANS** | **35.11Z（発電）** | ❌ **無関係** |
| ❌ **339894396** | **PRINCE DE BEAURENARD** | **92230 GENNEVILLIERS** | **51.3T** | ❌ **無関係・`etat_administratif: C`（廃止）** |

🔴 **一方 `Coulon` は危険である。**🏛 **Agence Bio `?nom=coulon` は **28 件**を返し、その筆頭は `COULON Marie-Thérèse & Michel`、2 番目が **`SAS CHAMPAGNE ROGER COULON`**（シャンパーニュの別生産者）である。`Domaine de Beaurenard` は 28 件のどこにも `Beaurenard` の名では現れず、`FAMILLE COULON SAS`（119852）だけが名前検索に引っかかる。**
🔴 **すなわち本件では「生産者名で引く」と当たり、「家名で引く」と外す。`CDX-85` が言う `?nom=` の false negative は**本件では発生しなかった**（`?nom=beaurenard` → `nbTotal: 1` で正解）が、**`?nom=coulon` は正解を返さない**。名前検索の可否は**どの名前を使うか**に依存する。** → §Canonical Conflict ⑤(a)

---

## Overview

✅ 🔴 **Domaine de Beaurenard は AOC Châteauneuf-du-Pape の中心コミューン（ヴォクリューズ県 84230）にある Coulon 家のドメーヌである。名は畑の lieu-dit に由来する。**

✅ **`A l'origine un lieu-dit nommé Bois Reynard (devenu au fil du temps Beaurenard) situé dans la partie nord-ouest de l'appellation Châteauneuf-du-Pape, sur les calcaires blancs face au Rhône.`**
🔴 **すなわち `Beaurenard` は**元は `Bois Reynard`**であり、キュヴェ名 `Le Boisrenard` はその古形をそのまま立てたものである。**ドメーヌ名とキュヴェ名が同語源である。**⚠️ **造り手はこの対応を明示的には書いていない（`Bois Reynard → Beaurenard` の変遷だけを書く）。断定はしないが、綴りの一致は記録する。** → §Open Questions 3

✅ **造り手が要点として書くもの（原文・短句のみ）:**

- ✅ **`Le Domaine de Beaurenard, propriété de la famille Coulon depuis 8 générations, cultive 33,5 hectares au cœur de l'appellation Châteauneuf-du-Pape.`**
- ✅ **`Une singularité affirmée par la diversité de ses sols (44 unités de terroir différentes), la culture de ses 13 cépages complantés et son agriculture biodynamique.`**
- ✅ **`Depuis 1980 la famille Coulon cultive également un vignoble de 25 hectares en coteaux ... sur l'appellation Rasteau. En 2011 s'ajoute également 10 hectares en appellation Côtes-du-Rhône.`**
- 🔴 ✅ **`Au cœur de la cofermentation` ／ `C'est l'élément clef de la conception du monde Beaurenard appliquée au chai` ／ `En initiant ce métissage, on est déjà aux prémices de l'assemblage`**
- ✅ **`Les 13 cépages s'illustrent en haute densité de plantation` ／ `comme Cabrières où cépages rouges et blancs ont été greffés en fente sur place en 1920`**

🔴 **本ドメーヌの核は 2 つある —— ① **complantation（混植）**、② その必然としての **cofermentation（混醸）**。**「区画ごとに品種を分けて造り、あとで混ぜる」のではなく、「畑の段階で混ざっているものを、そのまま一緒に発酵させる」。`Le Boisrenard` はまさにその極点である（赤 = 13 品種の古樹混植、白 = 白 6 品種の古樹混植）。**

⚠️ 🔴 **面積は層によって食い違う。**✅ **造り手（manifeste）: CdP `33,5 ha` ／ Rasteau `25 ha` ／ CdR `10 ha`（2011 年〜）。**🏢 **Demeter France / Fédération: CdP `32 ha` ／ Rasteau `25 ha` ／ CdR `6 ha`。**🔴 **Rasteau の 25 ha だけが 3 層で一致する。CdP と CdR は一致しない。**どちらか一方を採らず、両方を残す。** → §Open Questions 1

🔍 **THÉSEUS における状態は「完全な不在」である。canonical 928 件に `beaurenard` / `coulon` / `boisrenard` のいずれも 1 度も現れない（全フィールド JSON 文字列化・大小無視で 0 件）。matcher の 112 producer id にも無い。**
🔍 **canonical が持つ Châteauneuf-du-Pape は **12 レコード / 7 生産者**（Beaucastel・Vieux Télégraphe・Pégaü・Mordorée・Brun-Avril ＋ 部分一致の Saxum・Sine Qua Non）。**🏢 **AOC は `3150 ha` / `300 déclarants` の規模である。**

---

## History

⚠️ 🔴 **本節は造り手の 2 頁（`nos-racines` / `notre-terre`）と 🏛 登記のみで組んだ。第三者の歴史記述は採用していない（Wikipedia は使用していない）。**

- ✅ **1929 年 —— `Léon Coulon`（Paul の父、✅ サイトの言う `5ème génération`）の署名入りボトルが家族のリザーヴに現存する。**✅ **`on retrouve dans la réserve familiale des bouteilles de 1929 signées « Léon Coulon »`**
- ✅ **1920 年 —— 区画 `Cabrières` で赤白の品種が現地で `greffés en fente`（割接ぎ）された。**🔴 **これが現在の「古樹混植」の物理的な起点である。**
- 🔴 ✅ **1923 年／1936 年 —— AOC の成立。**✅ **Paul Coulon は `le secrétaire du Baron Leroy, le père de l'appellation` を務めた。**🏛 **CDC も `En 1923, les producteurs créent, avec le Baron LE ROY de BOISEAUMARIE, le premier syndicat` と書き、初回承認を `décret du 15 mai 1936` とする。**造り手の自己申告と法令側の記述が符合する。**
- ✅ **`Paul & Régine` の代 —— `officialisent l'entité « Domaine de Beaurenard »`。**⚠️ **年は書かれていない。**🏛 **登記上の `SCEA PAUL COULON ET FILS` は `1983-09-01` 設立。**
- ✅ **1980 年 —— 長男 Daniel が加わる。同年、**Rasteau の畑が家に入る**。**✅ **`Daniel l'aîné est arrivé en 1980` ／ `Les terres de Rasteau ... ont rejoint le giron familial en 1980`**
- ✅ **1988 年ごろ —— Frédéric が加わる（`Frédéric huit ans plus tard le rejoint`）。**🏛 **同年 `GFA DU DOMAINE DE BEAURENARD` が `1988-06-29` に設立されている。**⚠️ **造り手は GFA について 1 語も書いていない。両者の関係は推測しない。**
- ✅ **1980 年代半ば —— `Régine Coulon, sensible à une médecine naturelle, était favorable à une approche holistique`。夫 Paul と息子 Daniel・Frédéric が畑でこの方針に従う。**🔴 **これは**実践**の開始であって認証ではない。**
- 🔴 ✅ 🏛 🏢 **2007 年 —— Ecocert（有機）と Demeter（ビオディナミ）の**認証**を開始。**✅ **`Pratiquant, expérimentant, observant pendant plus de 20 ans, ils commencent les certifications Ecocert et Demeter dès 2007`**🏛 **Agence Bio の `datePremierEngagement` は `2007-05-04`。日付レベルで一致する。**
- ✅ **2010 年 —— Rasteau が Cru に昇格。**✅ **`ils ont vu leurs efforts récompensés en 2010 lorsque Rasteau s'est officiellement érigé au rang de Cru`**⚠️ 🏛 **なお現行の AOC Rasteau CDC（`homologué par arrêté du 11 janvier 2024`）は `initialement reconnue par le décret du 5 janvier 1944 pour les vins doux naturels` と書く。1944 は VDN の承認年、2010 は辛口赤の Cru 昇格年で、**別の事象**である。混ぜない。**
- ✅ **2011 年 —— Côtes-du-Rhône の 10 ha が加わる（manifeste）。**⚠️ **Demeter / Fédération は 6 ha と書く。**
- 🏛 **2017-07-26 —— `FAMILLE COULON` SAS 設立（NAF `11.02B`、Président = Antonin Coulon）。**⚠️ **造り手サイトはこの法人について 1 語も書いていない。**🏢 **Demeter には別レコードとして載る。** → §Open Questions 4
- ✅ **現在 —— `Ils sont depuis rejoint par Antonin, qui reprend le domaine.`**🏛 **登記でも Antonin（1993-01）が SCEA の唯一の Gérant である。**⚠️ **`mentions légales` の発行責任者は `Victor Coulon et Antonin Coulon` の 2 名。**

⚠️ 🔴 **`founded_year` に相当する年を造り手は 1 つも明示していない。**🏛 **登記上の最古は SCEA の `1983-09-01`（ただし個人事業 `PAUL COULON` は `1900-01-01`）。**✅ **サイトが押すのは「8 世代」または「6 代目の Paul」であって年ではない。**🔴 **「◯◯年創業」と書かないこと。** → §Staff Notes ⚠️ ⑥

---

## Location

### 🔴 🏛 AOC Châteauneuf-du-Pape の cahier des charges —— **`CDX-92` の 5 AOC 束を摘出した**

🔴 **`D-2026-08-08-03` + `CDX-92` の 2 段チェック（`file` → **本文の AOC 名** → md5）を実施した。結果は下表。**

| ファイル | `file` の判定 | 🔴 **本文で読んだ AOC 名** | md5 | 採否 |
|---|---|---|---|---|
| 🔴 **`document_administratif-dc972687-14a5-4be7-96fd-a01742f70956`** | **PDF 1.6・58 頁・342 080 B** | 🔴🔴 **5 AOC の束: 頁 1 `CHÂTEAUNEUF-DU-PAPE` ／ 頁 12 `GROS PLANT DU PAYS NANTAIS` ／ 頁 24 `MUSCADET` ／ 頁 36 `SAINT-BRIS` ／ 頁 47 `TAVEL`** | **`5a97faf35534f9e9cde69bd2a0a0c024`** | 🔴 **頁 1–11 のみ採用**（`cdc_chateauneuf_2011.txt` として分離） |
| 🏛 **`document_administratif-52033230-7297-41a8-bd62-698e9aa58bab`** | **PDF 1.5・20 頁・427 864 B** | 🏛 **`RASTEAU`（`homologué par arrêté du 11 janvier 2024`・`Publié au BO du MASA le 25 janvier 2024`）** | **`f3646d5f243f0c0d2ab68fa550bd1df1`** | ⚠️ **参考採用**（本件 2 行は CdP。Rasteau は同ドメーヌの別 AOC） |

🔴 **束の危険を数字で記録する —— 引用符付き固有名の出現回数は `Tavel` 15 / `Muscadet` 14 / `Saint-Bris` 9 / **`Châteauneuf-du-Pape` 5**。**頻度で AOC を判定すると Tavel だと結論する**。頁フッタも `1/11`〜`11/11` のあと `1/12` から振り直される。**識別できたのは各セクション冒頭の `Cahier des charges de l'appellation d'origine contrôlée « … »` 行だけだった。** → §Canonical Conflict ⑤(b)
🔴 **在効性: 🏛 INAO の公式製品レコード（`Châteauneuf-du-Pape blanc` / `rouge`）も governing decree を `décret n° 2011-1567 du 16 novembre 2011` とする。**2021 年産・2022 年産に効く版はこの 2011 年版である。**

### 🏛 採用版（2011-11-16 homologué）の、この 2 本に効く規定

| 項目 | 🏛 CDC の規定（原文） |
|---|---|
| **初回承認** | **`initialement reconnue par le décret du 15 mai 1936`** |
| 🔴 **色・タイプ** | 🔴 **`réservée aux vins tranquilles blancs et rouges`**（**赤白の両方が同一 AOC 内にある**。本件 2 行の前提） |
| **地理的呼称** | **`II. - Dénominations géographiques et mentions complémentaires — Pas de disposition particulière.`**（＝**法定の下位呼称は存在しない**） |
| **コミューン（5 つ・全列挙）** | **`Bédarrides, Châteauneuf-du-Pape, Courthézon, Orange, Sorgues`**（ヴォクリューズ県） |
| **区画界定** | **`jugement du tribunal d'Avignon en date du 28 mars 1930`** ＋ INAO の逐次修正 |
| 🔴 **品種（18 の列挙）** | 🔴 **`bourboulenc B, brun argenté N (localement dénommé « vaccarèse »), cinsaut N, clairette B, clairette rose Rs, counoise N, grenache blanc B, grenache gris G, grenache N, mourvèdre N, muscardin N, picardan B, piquepoul blanc B, piquepoul gris G, piquepoul noir N, roussanne B, syrah N, terret noir N`**<br>🔴 **同一の CDC が第 X 章で `dix-huit cépages, souvent complantés au sein d'une même parcelle` と書く。色違いを畳めば 13。**両方正しい** |
| 🔴 **赤白の区別が無い** | 🔴 **`Les vins rouges et blancs sont issus des cépages suivants:` —— **赤用・白用の品種リストが分かれていない**。18 品種は赤白共通である |
| **植栽密度** | **`plantations dites « au carré »`: 1 株最大 4 m²・行間/株間とも ≤2 m ／ `plantations en ligne`: 最低 `3000 pieds à l'hectare`・行間 ≤2,50 m・株間 ≤1,50 m** |
| **剪定** | **40 年未満 = 最大 `12 yeux francs par pied`／41 年目以降 = 最大 `15 yeux francs`。grenache N・mourvèdre N・piquepoul noir N・terret noir N は **gobelet 必須**（coursons ≤2 yeux）。syrah N のみ Guyot simple 可** |
| **最大負荷** | **`6000 kilogrammes par hectare`（灌漑区画は `4500 kg/ha`）** |
| 🔴 **灌漑** | 🔴 **`L'irrigation peut être autorisée conformément aux dispositions de l'article D. 645-5`。禁止されているのは `submersion volontaire` と、灌漑設備を使った施肥だけ** |
| **その他栽培規定** | **`toute modification substantielle de la morphologie du relief ... est interdite` ／ `L'apport de terre exogène ... est interdit` ／ 🔴 `Le paillage plastique est interdit`** |
| 🔴 **収穫** | 🔴 **`Les raisins sont récoltés manuellement. Le recours à la machine à vendanger est interdit.`**<br>🔴 **`Le tri qualitatif de la vendange est obligatoire. Il est réalisé soit à la vigne, soit au chai.`** |
| **最低果汁糖度** | **grenache N `216 g/L` ／ その他黒品種 `207 g/L` ／ 白品種 `196 g/L`** |
| **最低自然アルコール** | **`12,5 %`**（Côte-Rôtie の `10,5 %` と比べて著しく高い） |
| **収量** | **`35 hectolitres par hectare`（rendement も butoir も 35）。`36 hl/ha`（`râpé` 併産なら `42`）を超えると**全収穫が AOC を失う** |
| 🔴 **`râpé`** | 🔴 **選果で外した房・粒は「廃棄」か「`râpé` の原料」。`râpé` は地理的表示を一切名乗れず、**申告量の 2% 以上**でなければならない** |
| **MLF・分析値** | **赤: 瓶詰め時 malic `< 0,4 g/L`・揮発酸 ≤`18,37 meq/L`・修正色度 ≥`4` ／ 残糖 ≤`3 g/L`（自然アルコール <14%）または ≤`4 g/L`（≥14%）** |
| 🔴 **禁止・上限** | 🔴 **`L'utilisation de morceaux de bois est interdite` ／ `Les vins rouges ne font l'objet d'aucun enrichissement`（**赤は補糖不可**）／ 40°C 超の熱処理禁止（flash pasteurisation を除く）／ **白は補糖後 `14,5 %` を上限** |
| **容器** | **`Les contenants pour les volumes inférieurs à 3 litres sont en verre.`** |
| 🔴 **表示（XII 章）** | 🔴 **義務は AOC 名の記載のみ。任意で `le nom d'une unité géographique plus petite` を刷れるが、条件は **`qu'il s'agisse d'un lieu-dit cadastré`** かつ **`que celui-ci figure sur la déclaration de récolte`** の 2 つ** |
| 🔴🔴 **存在しない規定** | 🔴🔴 **`mise en bouteille` / `région de production` / `conditionnement dans` は **本文に 1 度も出現しない**。**産地内瓶詰め義務は 2011 年版 CDC には無い** |

### 🔴 これが `Le Boisrenard` の法的性質を決める

🔴 **`Le Boisrenard` は CDC 第 XII 章 2° が許す `lieu-dit cadastré` **ではない**（造り手はこれを lieu-dit として申告しているとは 1 語も書いておらず、同レンジには `Beaurenard le lieu-dit` という**別の**キュヴェが存在する）。**
🔴 **すなわち `Le Boisrenard` は AOC 法の外側にある**商標的キュヴェ名**であり、`Beaurenard le lieu-dit`（同 AOC・別ボトル）とは法的性質が違う。ラベルの同じ位置に刷られていても別物である。** → §Staff Notes ⚠️ ②
🔴 **CDC 第 II 章が `Pas de disposition particulière` と明言する以上、**Châteauneuf-du-Pape に法定の下位呼称・格付けは存在しない**。`Le Boisrenard` を「上級」「特級」と説明してはならない。**

### 🏢 AOC の規模（Fédération des Syndicats de Producteurs de Châteauneuf-du-Pape）

| 項目 | 🏢 Fédération（公式・`chateauneuf.com`） |
|---|---|
| **承認** | **`1ère AOC viticole de France en 1936`** |
| **栽培面積** | **`3150 hectares`** |
| **コミューン** | **`Châteauneuf-du-Pape, Bédarrides, Courthézon, Orange et Sorgues`** |
| **生産者数** | **`300 déclarants de récolte`** |
| **生産量** | **`90 000 hectolitres`／年（`environ 12 millions de cols`）** |
| 🔴 **赤白比** | 🔴 **`93% sur les vins rouges et 7% sur les vins blancs`** |
| **品種・テロワール** | **`13 cépages, 5 terroirs distincts`** |
| **輸出比率** | **`66% des volumes en 2021`** |
| 🔴 **有機・ビオディナミ比率** | 🔴 **`35% des surfaces de l'AOC sont conduites en agriculture biologique ou biodynamie`** |

🔴 **白は AOC 全体の 7% しかない。**OBP が白の `Le Boisrenard` を置いていること自体が、この AOC では希少側の選択である。**
⚠️ **🏛 CDC 第 X 章は 2010 年時点として `3200 hectares environ, cultivés par 320 exploitations` / `100000 hectolitres` / `95 % de vins rouges` と書く。🏢 Fédération の現行値（3150 / 300 / 90 000 / 93%）と**微妙に違う**。年次が違うだけと読むのが自然だが、断定しない。混ぜて引用しない。**
⚠️ 🏢 **Inter Rhône の AOC 頁（`vins-rhone.com`）は Châteauneuf-du-Pape について **面積・生産量の数値を出していない**（気候・土壌・18 品種の列挙・1936 年のみ）。Côte-Rôtie 頁が `342 HA` / `9 411 HL` を出すのと**同じサイトで挙動が違う**。「Inter Rhône は AOC 単位の数字を出す」と一般化しないこと。**

---

## Farming

### 🔴 🏛 Agence Bio —— **登録が在り、`ARRETEE` は無く、両ヴィンテージに届く**

🏛 **`https://opendata.agencebio.org/api/gouv/operateurs/?siret=<SIRET>` を 4 つの SIRET で引いた（`CDX-85` に従い SIRET 引き）:**

| SIRET | 法人 | 結果 |
|---|---|---|
| 🔴 **32915263100019** | 🔴 **SCEA PAUL COULON ET FILS** | 🔴 **`nbTotal: 1` / `numeroBio 112712` / `DOMAINE DE BEAURENARD`** |
| 🔴 **83120431800016** | **FAMILLE COULON SAS** | 🔴 **`nbTotal: 1` / `numeroBio 119852` / `datePremierEngagement 2017-08-09`** |
| **34754764800019** | **GFA DU DOMAINE DE BEAURENARD** | **`nbTotal: 0`**（土地保有主体。当然） |
| **78322243300014** | **PAUL COULON（個人）** | **`nbTotal: 0`** |

🔴 **`numeroBio 112712` の中身（`CDX-76` の照合を明示的に行った）:**

| フィールド | 値 |
|---|---|
| **`raisonSociale`** | **`SCEA PAUL COULON`** |
| **`denominationcourante`** | **`DOMAINE DE BEAURENARD`** |
| 🔴 **`datePremierEngagement`** | 🔴 **`2007-05-04`** |
| 🔴 **`etatCertification`** | 🔴 **`ENGAGEE`** |
| 🔴 **`dateSuspension` / `dateArret`** | 🔴 **どちらも `null`** |
| **`organisme`** | **`Ecocert France`**（証明書 URL 付き） |
| **`dateNotification`** | **`2007-05-13T22:00:00.000Z`** |
| **`activites`** | **`Production` ＋ `Préparation`** |
| **`productions`** | **`Raisin de cuve` = `AB`（2026 参照年）／ `Vins de raisin` = `AB` ／ `Boissons alcoolisées distillées` = `AB` ／ `Culture inconnue` に `AB` と `C2` が併存** |
| **`siteWebs`** | **`http://www.beaurenard.fr/`（`Site Officiel`）** |
| **`codeNAF`** | **`01.21Z`**（登記と一致） |

🔴 **`CDX-76` / `CDX-90` の判定: `ARRETEE` も `dateSuspension` も**存在しない**。engagement `2007-05-04` から現在まで連続している。**2021 年収穫（vendange 2021-09-07〜10-08）も 2022 年収穫（2022-08-26〜10-06）も、どちらも完全に窓の内側にある。**Batch 22 の La Conseillante 型（engagement と arrêt に挟まれて「有機でもあり有機でもない」）にはならない。**
⚠️ 🔴 **ただし `Culture inconnue` に `C2`（転換 2 年目）が **2026 参照年**で立っている。新しく取得した区画が転換中である可能性を示すが、Agence Bio はどの区画かを書かない。**「全区画が有機」と断定しない**（造り手と Fédération は `la totalité du vignoble` と書くが、これは造り手側の主張である）。** → §Open Questions 2
🏛 **登記側も一致する —— `SCEA PAUL COULON ET FILS` の `complements.est_bio: true`、`siege.liste_id_bio: [112712]`。**

### 🔴 🏢 Demeter France —— **認証事業者レコードが 2 件。製品リストが赤白の Boisrenard を別立てする**

🏢 **`demeter.fr` の `adherents-sitemap.xml` は **993 URL**。うち Beaurenard 系は 2 本（`/adherents/domaine-de-beaurenard/` = `SAS FAMILLE COULON`、`/adherents/domaine-de-beaurenard-2/` = `SCEA PAUL COULON`）。**URL のスラッグが両方 `domaine-de-beaurenard` 系で、法人名だけが違う。スラッグで判別しないこと。**

🔴 **`SCEA PAUL COULON`（＝ドメーヌ本体）の製品リスト（原文・全 15 品目）:**

| 品目 | ヴィンテージ範囲 |
|---|---|
| 🔴 **`Vin blanc Châteauneuf-du-Pape "Boisrenard"`** | 🔴 **`2015 à 2025`**（**2022 を含む**） |
| **`Vin blanc Châteauneuf-du-Pape Domaine de Beaurenard`** | **`2016 à 2025`** |
| 🔴 **`Vin rouge châteauneuf-du-pape "le boisrenard"`** | 🔴 **`2012 à 2023`**（**2021 を含む**） |
| **`Vin rouge châteauneuf-du-pape domaine de beaurenard`** | **`2011 à 2023`** |
| **`Vin rouge châteauneuf-du-pape "gran partita"`** | **`2012 - 2015 - 2016 - 2017 - 2019 - 2020 - 2023 - 2024`** |
| **`Vin rouge châteauneuf-du-pape "lieu-dit beaurenard"`** | **`2021 - 2023`** |
| **`Vin rouge châteauneuf-du-pape "pied de baud"`** | **`2022 - 2023`** |
| **`Vin rouge châteauneuf-du-pape "les calcaires"`** | **`2022 - 2024`** |
| **`Vin rouge Châteauneuf-du-Pape "Dan & Fred"`** | **`2019 - 2020 - 2023`** |
| **`Vin rouge rasteau`** | **`2016 à 2023`** |
| **`Vin rouge rasteau "les argiles bleues"`** | **`2015 à 2023`** |
| **`Vin rouge rasteau "les argiles roses"`** | **`2023`** |
| **`Vin rouge rasteau "dan & fred"`** | **`2021 - 2022 - 2023`** |
| **`Vin Doux Naturel rouge Rasteau`** | **`2014 - 2015 - 2016` ／ `2019 - 2020 - 2022 - 2023`** |
| **`Vin rouge côtes du rhône`** | **`2017 à 2025`** |

🔴 **これが本ドシエで最も強い独立証拠である —— **認証機関が、赤と白の Boisrenard を別々の認証品目として登録している**。造り手サイトを一切使わなくても、2 色の実在と対象ヴィンテージの被覆が閉じる。**
⚠️ **Demeter France の頁には**認証開始日も証明書番号も無い**。ヴィンテージ範囲が事実上の代理指標である。**「Demeter 認証は◯年から」と Demeter 側の資料で言えない**（造り手と Agence Bio の 2007 に依拠すること）。**
🔴 **`SAS FAMILLE COULON` の製品は**別物**（`BiotifulFOX` / `Le Petit Renard` / `Lubie` / `Rollier` / `Rouget` / `A` / AOP Ventoux ロゼ / `"famille coulon"` 銘の CdP・CdR・Rasteau）。**Boisrenard は 1 品目も無い。** → §Staff Notes ⚠️ ⑦

🔴 **本 run の重要な運用所見: Batch 23 の Georges Laval では canonical が「Demeter 認証」を**どの層の裏づけも無しに**主張していた。本件は逆で、**canonical が Beaurenard を 1 文字も持たない**（§Canonical Conflict ①）ので、継承すべき主張自体が存在しなかった。ゼロから 3 層（造り手・Agence Bio・Demeter）で組み立てている。**

### 🔴 🏢 Biodyvin（SIVCBD）—— **会員表には在る。加入年と label 欄は空である**

🏢 **`biodyvin.com` の会員表（`224 adhérents en 2025`）に該当行がある:**
🏢 **`Domaine de | Beaurenard | 84231 | Châteauneuf du Pape | Rhône`**
🏢 **個別 fiche（`/fr/nos-adherents/502-domaine-de-beaurenard.html`）: `Région/ Vallée du Rhône` ／ `Code Adhérent/ 255`。**
🔴 ⚠️ **`Vignerons/`・`Appelation/`・`Date d'entrée au sein du SIVCBD/`・`Label Biodyvin/` の 4 欄がすべて**空**である。**
🔴 **陽性対照: 同じテンプレートの `Domaine d'Ouréa`（332）は `Adrien ROUSTAN` / `Vacqueyras - Gigondas - Côtes du Rhône` / `2021` / `En conversion` を全部埋めている。**すなわち経路は生きており、Beaurenard の空欄は登録簿側の欠落である。**
🔴 **したがって言えるのは「Biodyvin の会員表に載っている」までで、**加入年も label 状態も言えない**。**
🏢 **Biodyvin 自身の定義: `Créé en 1995, le SIVCBD regroupe aujourd'hui 225 domaines` ／ `Ces domaines obtiendront le label Biodyvin après une période de 3 années de conversion.`**⚠️ **「会員である」と「label を持つ」は Biodyvin の設計上**別**である。Beaurenard についてはどちらか判別できない。** → §Open Questions 2

### 🔴 🏛 HVE —— **登録が無い。陽性対照つきで確認した**

🏛 **出典 = `data.gouv.fr` の公式データセット `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`、リソース `annuaire-des-exploitations-hve-juin-2025.csv`（`2025-06-01` 時点、latin-1、md5 `19eb9c2c48978f71f08eee0b1898e5ae`、3 240 226 B）。**

🔴 **行数の読み方を明示する（本 run の実測）:**
- 🔴 **`csv.reader`（`delimiter=';'`、`decode('latin-1')`）: **25 330 行**（ヘッダ 1 ＋ データ 25 329）**
- 🔴 **`raw.splitlines()`: **25 446 行** —— **116 行多い**。引用フィールドの内側に裸の LF があるため。**
- 🔴 **本ドシエは `csv.reader` の 25 329 データ行を採用した。**

| 走査 | 結果 |
|---|---|
| 🔴 **`BEAURENARD` を含む行** | 🔴 **0 行** |
| ⚠️ **`COULON` を含む行** | ⚠️ **25 行。すべて無関係**（`RUE COULON` / `COULONGES` / `COULON`（Deux-Sèvres のコミューン）/ `Bernard COULON`（Martigues）/ `COULONDRES` / `AUCOULON` など）。🔴 **Châteauneuf-du-Pape の Coulon は 1 行も無い** |
| 🔴 **陽性対照: commune が `CHÂTEAUNEUF-DU-PAPE` の行** | 🔴 **12 行**（`SCEA MOULIN TACUSSEL` / `SCI CHÂTEAU DE NALYS` / `SAS VIGNOBLES MOUSSET BARROT` / `EARL VIGNOBLES FABRE` / `SARL CHÂTEAU FORTIA` / `EARL MICHEL MARET ET FILLES` / `EARL DOMAINE PIERRE USSEGLIO` / `SARL GIACONDA FAMILLE BRECHET` / `EARL BOUTIN GILBERT` / `SCEA DOMAINE COMTE DE LAUZE` / `EARL LE SERRE DES MOURRES...` / `SCEA DOMAINE LA CRAU DES PAPES`） |
| 🔴 **陽性対照: commune が `RASTEAU`** | 🔴 **16 行** |
| **陽性対照: `VAUCLUSE`** | **686 行** |
| **デコード対照: `CHÂTEAU` を含む行** | **923 行**（アクセントが正しく復号されている） |

🔴 **したがって「Beaurenard は HVE を持たない」は**証明された不在**である。経路は 4 系統の陽性対照で生きている。**
⚠️ **なお `Site internet` 欄は Châteauneuf-du-Pape の 12 行中 1 行（`SARL CHÂTEAU FORTIA`）しか URL を持たず、残りは空欄か `--` である。Batch 22 の所見（登録簿の空欄を不在の証拠にできない）が本 run でも再現している。**

🔴 **`CDX-78`（`D-2026-08-08-10` の訂正版）を本 run でも再現した:**
- 🔴 **`LC_ALL=C grep -c "" hve.csv` → **exit 1・出力なし**。**行数を数えるだけの陽性対照が無音で落ちる**（`file` は `Non-ISO extended-ASCII text, with CRLF, LF line terminators`）**
- 🔴 **`LC_ALL=C grep -ic "beaurenard" hve.csv` → **exit 1・出力なし**（0 件ではなく「無音」）**
- 🔴 **`LC_ALL=C grep -aic "chateauneuf" hve.csv` → `50`（exit 0）。`-a` を付ければ動く**
- 🔴 **本ドシエは登記簿を grep していない。Python の明示 `latin-1` デコード ＋ `csv.reader` のみで読んだ。**

### ✅ 造り手自身の栽培の言明

✅ **`Les sols sont travaillés sous le rang, à la pioche, au cheval, à l'inter-cep`**（畝下は鍬・馬・インターセップ）
✅ **`entre les rangs chaque parcelle a son propre couvert végétal pendant plus de 6 mois`**（畝間は区画ごとに別の被覆作物、6 か月超）
✅ **`Au printemps ces plantes sont roulées, se transformant progressivement en un beau paillage`**（春にローラーで倒してマルチにする）
✅ **`Des apports de matières organiques, des vaporisations d'infusions de plantes, d'huiles essentielles ou d'oligo-éléments sont régulièrement pratiqués.`**
✅ **`Une taille douce, respectueuse des flux de sève`**（taille douce）／ ✅ **`Initiée dès 2019`**（2021 年 fiche の記載）
✅ **`Les vignes sont greffés directement à la parcelle`**（現地接ぎ木）／ ✅ **`Le tout en « pieds mélés », où tous les cépages, rouges et blancs se retrouvent`**
✅ **2022 年 fiche の列挙: `infusions de plantes, haute densité de plantation, sens de plantation, absence de rognage, couverts végétaux`**（**摘心をしない**）
✅ **2021 年 fiche: `nos pratiques de taille douce, de taille tardive ainsi que l'application de Valériane nous permirent de contenir les dégâts`**（4 月 7–8 日の霜に対しヴァレリアン＝ビオディナミ調剤 507 を使用）
✅ **`sélections massales`**（マサル・セレクション、2025 年 fiche）／ ✅ **`compost maison`**
✅ **`Nos vieux gobelets ... Avec des pieds hauts, présentant des grappes moins grosses et plus aérés`**（2021 年 fiche）

🔴 **これは Côte-Rôtie の Jamet（栽培の記述が `sustainable viticulture` の 1 文）とは正反対である。この造り手は**畑の実務を具体的に大量に公開している**。**

### 🏛 法令側の下限（Beaurenard だけの美点ではない部分）

🏛 **AOC Châteauneuf-du-Pape の CDC は全生産者に次を課している:**
- 🏛 **`Les raisins sont récoltés manuellement. Le recours à la machine à vendanger est interdit.`**（**手摘みは法令要件**）
- 🏛 **`Le tri qualitatif de la vendange est obligatoire.`**（**選果も法令要件**。しかも `râpé` の申告制度まで付いている）
- 🏛 **`Le paillage plastique est interdit.`**（プラスチックマルチ禁止）
- 🏛 **`L'utilisation de morceaux de bois est interdite.`**（木片禁止）
- 🏛 **`Les vins rouges ne font l'objet d'aucun enrichissement.`**（赤は補糖不可）
- 🏛 **grenache N・mourvèdre N・piquepoul noir N・terret noir N は **gobelet 仕立てが法令で指定されている**

🔴 **すなわち「手摘み」「選果」「ゴブレ仕立て」「補糖しない」は正しいが、**Châteauneuf-du-Pape の全生産者に共通の下限**である。差別化として語らないこと。**
🔴 **Beaurenard 固有なのは **complantation ＋ cofermentation ＋ ビオディナミ ＋ 摘心をしない ＋ 馬耕** のほうである。** → §Staff Notes ⚠️ ⑤

---

## Winemaking

🔴 **本節は造り手のキュヴェ頁と fiche PDF の記載のみ。第三者の記述は採用していない。**

### 🔴 対象 2 本

| | 🔴 **`Le Boisrenard` 赤 2021** | 🔴 **`Le Boisrenard` 白 2022** |
|---|---|---|
| ✅ **由来** | ✅ **`une sélection de vieilles vignes où les 13 cépages s'entremêlent. Un vin profond.`** | ✅ **`issu d'une sélection de vieilles vignes où les 6 cépages blancs sont plantés ensemble. Un vin distingué.`** |
| ✅ **セパージュ欄（fiche 原文）** | ✅ **`Assemblage des 13 cépages de l'appellation, Bourboulenc, Picpoul, Picardan`** | ✅ **`Assemblage des 6 cépages blancs, Dominante Clairette et Roussanne`** |
| ✅ **畑** | ✅ **`Sélection de parcelles, majoritairement de vieilles vignes complantées avec les 13 cépages de l'appellation.`** | ⚠️ **fiche の `À LA VIGNE` 欄は**赤と同一文**（`les 13 cépages`）。前段の `PRÉSENTATION` は `6 cépages blancs` と書く。**造り手内部の不整合**（下記） |
| ✅ **醸造** | ✅ **`Vendange manuelle, tri de la vendange dans les vignes, cofermentation, cuvaison longue permettant une extraction délicate.`** | ✅ **`Vendange manuelle, tri de la vendange dans les vignes, pressurage doux et long, cofermentation en foudres de chêne.`** |
| 🔴 ✅ **熟成** | 🔴 **`Élevage de 12 mois en cuves tronconiques, foudres et fûts.`** | 🔴 **`Élevage de 6 mois dans les foudres de chênes.`** |
| ✅ **収穫期間** | ✅ **`du 7 septembre au 8 octobre, sur 26 jours de récoltes`** | ✅ **`du 26 août jusqu'au 6 octobre`** |
| ✅ **ヴィンテージの要点** | ✅ **`durant la nuit du 7 au 8 avril, un terrible épisode de gel printanier` ／ `jusqu'à atteindre -4.5°C sur nos vignes de Rasteau` ／ `La perte de récolte sera marquante` ／ `près de 300mm de pluies et d'orages` marquèrent la vendange** | ✅ **`dans la lignée des beaux millésimes solaires qu'étaient 2017 et 2019` ／ `moins de 50mm entre mars et mai` ／ `trois épisodes orageux chargés de grêles (5 et 24 Juin, puis 14 août)` ／ `des dégâts modérés sur les faces Ouest de certaines de nos parcelles` ／ `un mistral salvateur qui se leva dès le lendemain`** |
| ✅ **料理の合わせ（造り手）** | ✅ **`Pigeon à la truffe du Ventoux.`** | ✅ **`Saint-Pierre rôti à la baie rose et au thym.`** |
| ✅ **造り手の官能記述** | ✅ **`Issus de vieilles vignes complantées, au rendement plus modéré, Boisrenard est caractérisé par une trame tannique soyeuse et un fruit généreux et dense. Un vin profond.`** | ✅ **`bouquet intense aux notes de noisettes, d'amandes grillées et de brioches. En bouche la fraîcheur et la tension dessinent un vin racé à la finale saline.`** |

⚠️ 🔴 **造り手内部の不整合を 1 つ記録する —— 白 2022 の fiche は `PRÉSENTATION` で `les 6 cépages blancs sont plantés ensemble` と書きながら、`À LA VIGNE` 欄で `complantées avec les 13 cépages de l'appellation` と書く。赤のテンプレートが白の頁に残ったものと読むのが自然だが、断定しない。**卓上では `PRÉSENTATION` 側（白 = 6 品種）を採る**（`CÉPAGES` 欄も `Assemblage des 6 cépages blancs` で一致するため）。** → §Open Questions 6

### ✅ ドメーヌ全体の醸造方針

🔴 **全キュヴェを通じて共通するのは 2 語 —— `cofermentation` と `vendange manuelle triée`。**

| ワイン | ✅ 醸造 | ✅ 熟成 |
|---|---|---|
| **`Châteauneuf-du-Pape` 赤（Domaine）** | ✅ **`Vendange manuelle triée, cofermentation`** | ✅ **（頁記載を参照）** |
| **`Châteauneuf-du-Pape` 白（Domaine）** | ✅ **`Ses 6 cépages s'unissent avec justesse pour offrir un vin fin, frais et salin.`** | ⚠️ **記載を確認していない** |
| 🔴 **`Beaurenard le lieu-dit`** | 🔴 **`Vendange manuelle triée, cofermentation, vinification en cuve tronconique bois.`**／土壌 `Calcaires crétacés du Barrémien` | 🔴 **`Elevage en foudre 12 mois.`** |
| **`Gran Partita`** | **`Vendange manuelle triée, cofermentation, cuvaison longue`**／土壌 `Safres, argiles et galets roulets` | **`Élevage de 24 mois en foudres, vieillissement en bouteille.`** |
| **`Rasteau`（Domaine）** | **`Vendange manuelle, tri de la vendange dans les vignes, cofermentation, cuvaison de 18 à 26 jours`** | **`Élevé pendant 12 mois en cuves et foudre de chêne.`** |
| **`Rasteau Les Argiles Bleues`** | ⚠️ **（頁記載を参照）** | ⚠️ |
| **`Rasteau Vin Doux Naturel`** | **`plus de 260g de sucre naturel par litre avant le mutage qui s'est effectué "sur grain"`** | **`2 ans en fûts de chêne.`** |
| **`Côtes-du-Rhône`** | **（biodynamie・`porte d'entrée`）** | ⚠️ |

⚠️ 🔴 **発酵温度・酵母・SO2・ピジャージュ／ルモンタージュ・瓶詰め日は造り手が 1 つも公開していない。**🏛 **CDC が定めるのは上限・下限（赤の MLF 後 malic <0,4 g/L、木片禁止、赤の補糖禁止、白の総アルコール上限 14,5%）だけで、Beaurenard の実務ではない。** → §Open Questions 7
⚠️ 🔴 **度数・生産本数も造り手の fiche に印字されていない。**Decanter が白 2022 について `4,000 bottles made` / `11% Bourboulenc` と書いているが、これは**第三者の記述**である。造り手の数字として引用しないこと。**

---

## Style

🔴 **本節は造り手が自ら公開している言葉を基本とする。評点媒体は「造り手が自サイトに掲げている引用」としてのみ扱い、事実の根拠には使わない。**

✅ **造り手が自分の言葉で述べる位置づけ:**
- ✅ **ドメーヌ全体: `des vins fins, équilibrés, complexes, à la puissance contenue`**
- ✅ **`Le Boisrenard` 赤: `une trame tannique soyeuse et un fruit généreux et dense. Un vin profond.`**
- ✅ **`Le Boisrenard` 白: `la fraîcheur et la tension dessinent un vin racé à la finale saline` ／ `Un vin distingué.`**
- ✅ **Châteauneuf-du-Pape 白（Domaine）: `un vin fin, frais et salin`**
- 🔴 ✅ **`Châteauneuf-du-Pape` の位置づけ（`/vins/` の見出し文）: `Symbole du Domaine de Beaurenard en rouge comme en blanc, ce grand assemblage reflète la complémentarité des treize cépages historiques sur nos terroirs d'éclats calcaires, de galets roulés, de safres et d'argiles.`**
- 🔴 ✅ **`Le Boisrenard` の位置づけ: `Assemblage iconique de vieilles vignes où les 13 cépages s'entremêlent.`**

🔴 **造り手が立てているレンジの構造は 4 段である（`/vins/` の見出し）:**
1. ✅ **`Châteauneuf-du-Pape` —— `Symbole du Domaine ... en rouge comme en blanc`（赤・白）**
2. 🔴 ✅ **`Le Boisrenard` —— `Assemblage iconique de vieilles vignes`（赤・白）**
3. ✅ **`Les Parcellaires` —— `Expressions uniques de lieux-dits singuliers.`（`Gran Partita` / `Beaurenard le lieu-dit` / `Pied de Baud`、いずれも赤）**
4. ✅ **`Rasteau` —— `Terroirs grandioses aux personnalités affirmées.` ／ `Côtes-du-Rhône` —— `Porte d'entrée gourmande`**

🔴 **すなわち `Le Boisrenard` は「区画もの」ではなく **「古樹もの」** である。区画ものは `Les Parcellaires` という別の段に置かれている。**「Boisrenard = 単一畑」と説明してはならない。** → §Staff Notes ⚠️ ②

⚠️ **造り手が自サイトに掲げる第三者評（内容そのものは造り手の主張ではない。卓上で「造り手が言っている」と紹介しない）:**
⚠️ **赤 2021: Wine Enthusiast 96 ／ La Revue du Vin de France 96（Roberto Petronio）／ Bettane et Desseauve 2025 94 ／ Robert Parker 94（Joe Czerwinski）／ Jeb Dunnuck 94 ／ James Suckling 94 ／ Decanter 93（Matt Walls）／ Jancis Robinson 17+（Alistair Cooper）／ Wine Spectator 92（Kristen Bieler）**
⚠️ **白 2022: Decanter 96/100（Matt Walls）／ Wine Spectator 95/100（Kristen Bieler、`Best of the Best` March 2025 号選出）／ Bettane et Desseauve 95/100 ／ Jeb Dunnuck 94/100 ／ James Suckling 93/100**
🔴 **これらは**造り手が自分の頁に掲げているという事実だけが `✅`**である。点数を「THÉSEUS の評価」として使わない。**

---

## Important Cuvées

### ✅ 造り手の現行レンジ —— **`/vins/` が掲げる 14 本（うち Châteauneuf-du-Pape 7 本）**

| # | ✅ ワイン | ✅ 色 | ✅ AOC | ✅ 造り手が出すヴィンテージ | 🔴 本件との関係 |
|---|---|---|---|---|---|
| 1 | **`Domaine de Beaurenard`** | **Rouge** | **Châteauneuf-du-Pape** | **2023 / 2022 / 2021 / 2020 / 2019 / 2018** | ⚠️ **`Le Boisrenard` ではない。混同注意** |
| 2 | **`Domaine de Beaurenard`** | **Blanc** | **Châteauneuf-du-Pape** | **2025 / 2024 / 2023 / 2022 / 2021 / 2020 / 2019** | ⚠️ **同上** |
| 3 | 🔴 **`Le Boisrenard`** | 🔴 **Rouge** | 🔴 **Châteauneuf-du-Pape** | 🔴 **2022 / **2021** / 2020 / 2019 / 2018** | 🔴 **OBP 行 `fa20e75e4f`（2021・$320）** |
| 4 | 🔴 **`Le Boisrenard`** | 🔴 **Blanc** | 🔴 **Châteauneuf-du-Pape** | 🔴 **2024 / 2023 / **2022** / 2021 / 2020 / 2019 / 2018** | 🔴 **OBP 行 `69987e0486`（2022・$340）** |
| 5 | **`Gran Partita`** | **Rouge** | **Châteauneuf-du-Pape** | **2017 / 2016 / 2015** | ⚠️ **`Les Parcellaires`** |
| 6 | **`Beaurenard le lieu-dit`** | **Rouge** | **Châteauneuf-du-Pape** | **2023 / 2021** | 🔴 **CDC XII 章の `lieu-dit cadastré` に当たりうる唯一のキュヴェ。`Le Boisrenard` と混同しない** |
| 7 | **`Pied de Baud`** | **Rouge** | **Châteauneuf-du-Pape** | **2019**（⚠️ 頁が HTTP 500 を返した） | ⚠️ |
| 8 | **`Domaine de Beaurenard`** | **Rouge** | **Rasteau** | **2022 / 2021 / 2020 / 2019 / 2018** | |
| 9 | **`Les Argiles Bleues`** | **Rouge** | **Rasteau** | **2023 / 2022 / 2021 / 2020 / 2019 / 2018 / 2016** | |
| 10 | **`Les Argiles Roses`** | **Rouge** | **Rasteau** | **2023**（⚠️ 頁が HTTP 500） | |
| 11–12 | **`Vin Doux Naturel`** | **Rouge** | **Rasteau VDN** | **2020 / 2019 / 2016 / 2015** | |
| 13 | **`Domaine de Beaurenard`** | **Rouge** | **Côtes du Rhône** | **2025 / 2024 / 2023 / 2022 / 2021 / 2020 / 2019 / 2017** | |
| 14 | **（`Les Calcaires` / `Dan & Fred`）** | — | **Châteauneuf-du-Pape / Rasteau** | 🏢 **Demeter には在るが `/vins/` には無い** | ⚠️ **登録簿にあり公開頁に無いキュヴェが 2 本ある** |

⚠️ **`/vins/` の 14 リンクのうち 2 本（`Pied de Baud` 2019、`Les Argiles Roses` 2023）は本 run で **HTTP 500（WordPress critical error）** を返した。**取得できなかったのであって存在しないのではない。**
🔴 **🏢 Demeter の製品リストには `"les calcaires" 2022 - 2024` と `"Dan & Fred"`（CdP 赤・Rasteau 赤）が在るが、造り手の `/vins/` には**無い**。**「公開頁が全レンジ」と仮定しないこと。**

### 🔴 OBP 2 行 —— **同名・別色・別ヴィンテージ**

🔍 **【store 層 / `research/out/t-01/inventory.json`】**
```
source_line_no 750:
  document: beverage_menu_bottles.doc / menu: WINE
  section_path: ["FRANCE | WHITE", "RHÔNE"] / section_start_page: 18 / layout: producer_heading
  producer_heading: "Beaurenard" / producer_or_brand: "Beaurenard"
  product_name: "Le Boisrenard"
  classification_text: "Châteauneuf-du-Pape" / vintage_text: "2022"
  original_raw_line: "2022\t\t“Le Boisrenard,” Châteauneuf-du-Pape\t\t\t\t340"
  ignored_trailing_numeric: "340" / flags: []

source_line_no 1103:
  section_path: ["FRANCE | RED", "RHÔNE"] / section_start_page: 18 / layout: producer_heading
  producer_heading: "Beaurenard" / producer_or_brand: "Beaurenard"
  product_name: "Le Boisrenard"
  classification_text: "Châteauneuf-du-Pape" / vintage_text: "2021"
  original_raw_line: "2021\t\t‘Le Boisrenard,’ Châteauneuf-du-Pape\t\t\t\t320"
  ignored_trailing_numeric: "320" / flags: []
```
🔍 **【`mapping.json`】2 行とも `resolved_to: "research_shell"` / `shell_id: "rs:pro:83b6b35dba37bdac"`（**同一 product shell**）/ `canonical: {}`。**
🔍 **【`shells.json`】producer `rs:pro:770a7f2af62e7c6a` → product `rs:pro:83b6b35dba37bdac` → release `rs:rel:164ea662ab24f9e8`（750）/ `rs:rel:e3b7ca6935327e35`（1103）。4 shell すべて `canonical: {}`。**

| # | 行 | 価格 | 🔍 canonical | 🔴 実際に何のワインか |
|---|---|---|---|---|
| **1** | **`2022 “Le Boisrenard,” Châteauneuf-du-Pape`**（line 750・WHITE） | **$340** | 🔴 **不在（absent everywhere）** | 🔴 **`Domaine de Beaurenard — Le Boisrenard Blanc 2022`、AOC Châteauneuf-du-Pape。白 6 品種の古樹混植、房ごと優しく長時間圧搾、**大樽で cofermentation**、大樽 6 か月。収穫 2022-08-26〜10-06。**造り手の fiche が現に存在する（md5 `d0250333573284245adb43a28e4050a6`）** |
| **2** | **`2021 ‘Le Boisrenard,’ Châteauneuf-du-Pape`**（line 1103・RED） | **$320** | 🔴 **不在（absent everywhere）** | 🔴 **`Domaine de Beaurenard — Le Boisrenard Rouge 2021`、AOC Châteauneuf-du-Pape。13 品種の古樹混植、cofermentation、長期醸し、**円錐タンク＋大樽＋樽で 12 か月**。収穫 2021-09-07〜10-08（26 日間）。4 月 7–8 日の霜の年。**fiche 実在（md5 `f3cd0efeec9a75b157e7c3cfca261548`）** |

🔴 **2 行はどちらも**曖昧さゼロで同定できる**。Jamet 型（印字だけでは 3 本に絞れない）とは正反対の形である。**

### 🔴 `_parts.label = "Le Boisrenard"` の分類 —— **`printed`。ラベル実物で確認済み**

🔴 **ラベル画像 2 枚（fiche PDF から抽出、md5 検証済み・互いに別バイト）を実際に読んだ。**
🔴 **赤白いずれのラベルにも、`Châteauneuf du Pape` の直下に**赤字の `Le Boisrenard`** が現に刷られている。すなわち `_parts.label` は**ラベル実物の文字列と 1 文字も違わない**。**
🔴 **`absent` でも `unprinted` でも `section_carried` でも `unknown` でもない。4 分類の枠組みが素直に当てはまる、本バッチで最も清潔なケースである。**
🔍 **メニュー節側の陽性対照も両節で取れている:**
- 🔍 **`FRANCE | RED > RHÔNE` = 18 行中 7 行が `_parts.label` を持つ（`Le Boisrenard` / `Le Gréal` / `Chaillot`×2 / `Reynard`×2 / `Croix de Chabot`、5 生産者）。**
- ⚠️ **`FRANCE | WHITE > RHÔNE` = **7 行中 1 行だけ**が `_parts.label` を持ち、それが**本件の白行そのもの**である（残る 6 行はすべて Jean Louis Chave の Hermitage で、キュヴェ名が無い）。**白節の陽性対照は n=1 で弱い**。ただし赤節（n=7）と合わせれば、同一メニューの転記経路がキュヴェを運べることは確立している。**
🔴 **引用符の種類が節で違う（白 `“…”` / 赤 `‘…’`）が、どちらも正しく label に落ちている。パーサは両方の引用符を扱えている。**

---

## Staff Notes

### 🔴 芯 3 点（これだけ言えば、嘘をつかずに卓上で話せる）

🔴 **① 「Châteauneuf-du-Pape の Coulon 家。畑で 13 品種が混ざって植わっていて、それをそのまま一緒に発酵させる。それがこの家のやり方」で固定する。**
✅ **`la culture de ses 13 cépages complantés` ／ `Le tout en « pieds mélés », où tous les cépages, rouges et blancs se retrouvent`**
✅ **`Au cœur de la cofermentation` ／ `elle fait chanter ensemble la chorale des fruits venus de chaque lieu` ／ `En initiant ce métissage, on est déjà aux prémices de l'assemblage`**
🏛 **法令側とも噛み合う: CDC 第 X 章が `dix-huit cépages, souvent complantés au sein d'une même parcelle` と書いており、混植はこの AOC の本来の姿である。**
🔴 **`Le Boisrenard` はその極点 —— **古樹だけを選んだ混植区画**である（赤 = 13 品種、白 = 白 6 品種）。**

🔴 **② 「今日の 2 本は同じ名前だが別のワインです。赤は 2021、白は 2022」を最初に言う。**
✅ **造り手自身が `Le Boisrenard` を `Rouge / AOC Châteauneuf-du-Pape` と `Blanc / AOC Châteauneuf-du-Pape` の 2 本として並べている。**
🏢 **Demeter France も `Vin rouge châteauneuf-du-pape "le boisrenard" 2012 à 2023` と `Vin blanc Châteauneuf-du-Pape "Boisrenard" 2015 à 2025` を別品目として登録している。**
🔴 **造りは別物である —— 赤: `cuvaison longue` ＋ `12 mois en cuves tronconiques, foudres et fûts`／白: `pressurage doux et long` ＋ `cofermentation en foudres de chêne` ＋ `6 mois dans les foudres`。**
🔴 **ラベルは同一書式なので、**キャップシールの色（赤／金）と首の年シール**で見分ける。**

🔴 **③ 「2007 年から有機（Ecocert）とビオディナミ（Demeter）の両方を認証で取っている。実践はその 20 年以上前から」で言い切れる。**
🏛 **Agence Bio `numeroBio 112712` / `datePremierEngagement 2007-05-04` / `ENGAGEE` / 中断なし。2021 年産・2022 年産のどちらにも届く。**
🏢 **Demeter France に認証事業者レコードがあり、`Depuis 2007, l'ensemble du vignoble est en culture biologique (certifié par Ecocert) et même cultivé en biodynamie (certifié par Demeter)`。**
✅ **造り手: `Pratiquant, expérimentant, observant pendant plus de 20 ans, ils commencent les certifications Ecocert et Demeter dès 2007`。起点は `Régine Coulon` の「1980 年代半ばの holistique な発想」である。**
🔴 **畑の具体で言えるのは: 馬とインターセップで畝下を耕す／区画ごとの被覆作物を 6 か月超／春にローラーで倒してマルチにする／植物のインフュージョンと精油／自家コンポスト／taille douce／摘心をしない。**

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ 🔴 **① 「赤（または白）の Boisrenard しかない」と言わない。同時に「メニューの記載が間違っている」とも言わない。**
🔴 ✅ **両色とも実在し、印字された 2021（赤）と 2022（白）はどちらも造り手が現に出しているヴィンテージである。**
🔴 🏢 **Demeter の認証品目リストで赤白が別々に登録されている（赤 `2012 à 2023`、白 `2015 à 2025`）。**
🔴 📄 **Internet Archive では 2004 年から赤白の対が存在する。**新しい実験ではない。**
🔴 **逆に、ラベルの文字列だけでは色を判別できない。**キャップの色（赤／金）で確認してから注ぐ。**

⚠️ 🔴 **② `Le Boisrenard` を「畑の名前」「単一区画」「上級キュヴェ」「特級」と説明しない。**
✅ **造り手のレンジは 4 段で、`Le Boisrenard` は `Les Parcellaires`（＝区画もの）とは**別の段**にある。`Les Parcellaires` は `Gran Partita` / `Beaurenard le lieu-dit` / `Pied de Baud` の 3 本である。**
🔴 **`Le Boisrenard` は「古樹の選抜」であって区画名ではない（`Assemblage iconique de vieilles vignes`）。**
🏛 **CDC 第 II 章は `Dénominations géographiques et mentions complémentaires — Pas de disposition particulière.` と明言する。**Châteauneuf-du-Pape に法定の下位呼称・格付けは存在しない。**
🏛 **CDC 第 XII 章が任意表示を許すのは `lieu-dit cadastré` だけであり、その枠に入りうるのは同レンジの `Beaurenard le lieu-dit` のほうである。**
⚠️ **ドメーヌ名 `Beaurenard` の語源が `Bois Reynard` という lieu-dit であることは造り手が書いているが、**キュヴェ名 `Le Boisrenard` がその lieu-dit の申告名だとは造り手も CDC も書いていない**。「畑の名前です」と言わない。**

⚠️ 🔴 **③ 「1980 年代からオーガニック」と言わない。**
🏛 **Agence Bio の `datePremierEngagement` は `2007-05-04` である。それ以前の登録は存在しない。**
✅ **造り手が 1980 年代について書くのは「Régine の holistique な発想」と「実践・観察」であって認証ではない。**
🔴 **正しい言い方は「1980 年代半ばから実践し、2007 年に有機とビオディナミの認証を取った」である。**

⚠️ 🔴 **④ 「13 品種すべてを使っています」と、13 という数字を Beaurenard 固有の話として言わない。**
🏛 **CDC 第 V 章は **18 の品種名**を列挙し、CDC 自身が `dix-huit cépages` と書く。色違い（clairette B/rose、grenache B/G/N、piquepoul B/G/N）を畳んで 13 である。**どちらの数字も正しい。**
🏢 **`13 cépages` は 🏢 Fédération も AOC 全体の説明として使う数字であり、**Beaurenard だけの特徴ではない**。**
🔴 **Beaurenard 固有なのは「13 品種を**同一区画に混植し、混醸する**」ほうである。**
🔴 **白は 13 ではなく **6**（`les 6 cépages blancs`、`Dominante Clairette et Roussanne`）。赤白で数字が違う。**
⚠️ **なお白 2022 の fiche 内部に `13 cépages` と書かれた欄（`À LA VIGNE`）が残っているが、同じ fiche の `PRÉSENTATION` と `CÉPAGES` は 6 と書く。**白で 13 と言わない。**

⚠️ 🔴 **⑤ 「手摘みだから丁寧」「選果しているのがこだわり」と言わない。**
🏛 **CDC が全生産者に課している: `Les raisins sont récoltés manuellement. Le recours à la machine à vendanger est interdit.` ／ `Le tri qualitatif de la vendange est obligatoire.`**
🏛 **`Le paillage plastique est interdit` も `L'utilisation de morceaux de bois est interdite` も `Les vins rouges ne font l'objet d'aucun enrichissement` も、AOC の下限である。**
🏛 **grenache のゴブレ仕立てすら CDC が指定している（`taillées en taille courte à coursons`）。**
🔴 **差別化として言えるのは cofermentation・complantation・ビオディナミ・馬耕・摘心なし・自家コンポスト・マサルセレクションのほうである。**

⚠️ 🔴 **⑥ 「◯代目」「◯◯年創業」と言わない。**
⚠️ **✅ `nos-racines` は Paul Coulon を `6e génération`、父 Léon を `5ème génération` と書く。**
⚠️ **✅ `notre-manifeste` と 🏢 Demeter France は `8 générations` と書く。**同じ造り手の 2 頁が食い違っている。**
🏛 **登記上の最古は SCEA の `1983-09-01`。個人事業 `PAUL COULON` の `date_creation` は `1900-01-01` だが、これは INSEE の慣用値であって創業年ではない。**
🔴 **言えるのは「Coulon 家が代々続けている」「1929 年の Léon Coulon 署名のボトルが家に残っている」までである。**

⚠️ 🔴 **⑦ 「Coulon の Châteauneuf」と言わない。フルネームで `Domaine de Beaurenard` と言う。**
🏛 **同一住所に `FAMILLE COULON` SAS（SIREN 831204318、NAF `11.02B`、Président = Antonin Coulon）という**別法人**がある。**
🔴 🏢 **その法人は Demeter に**別レコード**を持ち、**`Vin rouge châteauneuf-du-pape "famille coulon" 2019 - 2020`** という**別の Châteauneuf-du-Pape** を登録している（ほかに `BiotifulFOX` / `Le Petit Renard` / `Lubie` / `Rollier` / `Rouget` / AOP Ventoux）。**
🏛 **Agence Bio `?nom=coulon` は 28 件を返し、その 2 番目が **`SAS CHAMPAGNE ROGER COULON`**（シャンパーニュの無関係な生産者）である。**
🔴 **`Beaurenard` という語のほうが一意である（🏛 企業登録 36 件中、ワイン関係は Châteauneuf-du-Pape の 2 法人だけ）。**

⚠️ 🔴 **⑧ 「HVE も持っています」と言わない。**
🏛 **HVE 公式 annuaire 25 329 行に `BEAURENARD` は 0 行。陽性対照は 4 系統で通っている（CdP 12 行・Rasteau 16 行・Vaucluse 686 行・アクセント対照 923 行）。**
🔴 **これは「持っていない」の証明であって、「劣る」意味ではない。有機＋ビオディナミの経路を通っている。**⚠️ **ただし「HVE より上だから取らない」とは造り手も述べていない。理由を代弁しない。**

⚠️ 🔴 **⑨ Biodyvin の「加入年」を言わない。**
🏢 **Biodyvin の会員表に `Domaine de Beaurenard`（`Code Adhérent 255`）は現に載る。**
🔴 **しかし個別 fiche の `Date d'entrée au sein du SIVCBD` 欄も `Label Biodyvin` 欄も**空**である。陽性対照（Domaine d'Ouréa = `2021` / `En conversion`）では埋まっているので、これは登録簿側の欠落である。**
🔴 **Biodyvin は「会員」と「label 取得（3 年の転換後）」を別に扱う。Beaurenard がどちらの状態かは**判別できない**。**

⚠️ 🔴 **⑩ 面積の数字を 1 つに決めて言わない。**
✅ **造り手（manifeste）: CdP `33,5 ha` ／ Rasteau `25 ha` ／ CdR `10 ha`。**
🏢 **Demeter France と 🏢 Fédération: CdP `32 ha` ／ Rasteau `25 ha` ／ CdR `6 ha`。**
🔴 **3 層で一致するのは **Rasteau の 25 ha** だけである。**
🏢 **`3150 hectares` は **AOC 全体**の面積であって Beaurenard の面積ではない。**

⚠️ 🔴 **⑪ 度数・生産本数・点数を「造り手の数字」として言わない。**
🔴 **造り手の fiche には**分析値欄が存在しない**（`CÉPAGES` / `DÉGUSTATION` / `ACCORDS` / `PRESSE` の 4 欄のみ）。度数も本数も印字されていない。**
⚠️ **白 2022 の `4,000 bottles made` と `11% Bourboulenc` は **Decanter（Matt Walls）の記述**である。造り手の公表値ではない。**
⚠️ **`2% new oak`（赤 2021）は **Jeb Dunnuck の記述**である。造り手の fiche は新樽比率を書いていない。**

⚠️ 🔴 **⑫ 「Châteauneuf-du-Pape は産地内で瓶詰めしなければならない」と言わない。**
🔴 🏛 **2011 年版 CDC の本文に `mise en bouteille` も `région de production` も **1 度も出現しない**。産地内瓶詰め義務は本 CDC に存在しない。**
🔴 🏛 **同様に「灌漑禁止」も誤り —— `L'irrigation peut être autorisée conformément aux dispositions de l'article D. 645-5`。禁止は `submersion volontaire` と灌漑設備による施肥だけである。**
🔴 **CDC が実際に厳しいのは別のところ: 収量 `35 hl/ha`（rendement も butoir も同値）、最低自然アルコール `12,5 %`、赤の補糖全面禁止、選果の義務化と `râpé`（2% 以上）の申告制度、外来土壌とプラマルチの禁止。**

⚠️ 🔴 **⑬ 「THÉSEUS の DB に載っています」と言わない。**
🔍 **canonical 928 件に `beaurenard` / `coulon` / `boisrenard` という文字列は**1 度も現れない**（全フィールド JSON 文字列化・大小無視）。matcher の 112 producer id にも無い。**
🔍 **DB が持つ Châteauneuf-du-Pape は 12 レコード / 7 生産者（Beaucastel・Vieux Télégraphe・Pégaü・Mordorée・Brun-Avril ＋ 部分一致 2 件）だけである。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

| 走査 | 結果 |
|---|---|
| 🔴 **`producer` に `Beaurenard` を含むレコード** | 🔴 **0 件** |
| 🔴 **全レコードを JSON 文字列化して `beaurenard`（大小無視）に当てる** | 🔴 **0 件** |
| 🔴 **同 `coulon`** | 🔴 **0 件** |
| 🔴 **同 `boisrenard`** | 🔴 **0 件** |
| 🔍 **`Châteauneuf` / `chateauneuf` を含むレコード（アクセント無視）** | 🔍 **12 件 / 7 生産者**（Beaucastel 2・Brun-Avril 3・Vieux Télégraphe 2・Pégaü 2・Mordorée 1 ＋ 散文中の部分一致 Saxum 1・Sine Qua Non 1） |
| 🔍 **`mapping.json` の非空 `canonical` を持つ 434 行が参照する `producer:` id** | 🔍 **112 種。Beaurenard は含まれない** |
| 🔍 **`shells.json`（1047 shell）で Beaurenard 系の shell** | 🔍 **4 件（producer 1・product 1・release 2）。全て `canonical: {}`** |
| 🔍 **`inventory.json`（768 行）** | 🔍 **2 行（`source_line_no` 750 / 1103）** |
| 🔍 **OBP intake（704 行）で `_parts.label` に `Boisrenard` を含む行** | 🔍 **2 行（本件のみ）** |

---

### 🔴 ① **absent everywhere —— しかも canonical の Châteauneuf-du-Pape は 7 生産者しかない**

🔴 **Jamet（Batch 22）と同型の「名前としても 0 件」である。collision も 0。**

| 層 | Beaurenard の有無 |
|---|---|
| **canonical（928 件）** | 🔴 **無し（producer 0・文字列一致 0）** |
| **matcher（`mapping.json` の 112 producer id）** | 🔴 **無し** |
| **store shell（1047 shell）** | 🔍 **4 shell 有り。ただし `canonical: {}`** |
| **inventory 転記（768 行）** | 🔍 **2 行有り（750 / 1103）** |

🔴 **intake の evidence 文字列（`canonical 384 生産者に一致・別名・近似いずれも無し: 'Beaurenard'`）は、**この点では正しい**。**⚠️ **ただし分母が誤っている —— 実測 383（`CDX-69`）。**
🔴 **`D-2026-08-05-14`（Abreu 先例）に従い、これは conflict ではなく **gap** として記録する。番号は開かない。**
🔴 **gap の性質: canonical の Châteauneuf-du-Pape は 7 生産者・12 レコードである。🏢 Fédération によれば AOC は `3150 ha` / `300 déclarants` の規模を持つ。canonical はその 2.3% の生産者しか持っていない。しかも **白の Châteauneuf-du-Pape は canonical に 3 件しか無い**（Beaucastel Roussanne VV 2021・Vieux Télégraphe La Crau Blanc 2021・Brun-Avril CdP Blanc）。OBP が現に売っている白の Boisrenard はそこに無い。** → §Open Questions 8

---

### 🔴 ② **`source_quality_flags: ["section_colour_conflict"]` は false positive である —— 未採番の形**

🔴 **形の記述:**
> **intake は「同一生産者・同一キュヴェ名が WHITE 節と RED 節の両方に現れる」ことを検知して `section_colour_conflict` を立てる。ところが**同名で赤白の両方を出すキュヴェは実在する**。この検知は「メニューの節付けが誤っている」ことの証拠にならず、実際には「その生産者が同名で 2 色を出しているかどうか」を生産者層で確かめないと真偽が決まらない。しかもフラグは**片方の行にしか付かない**（本件では白行 `69987e0486` のみ、赤行 `fa20e75e4f` には付いていない）ため、対になっている事実自体がフラグから読み取れない。**

🔴 **本件の具体:** ✅ **造り手の `/vins/` が `Le Boisrenard` を Rouge と Blanc の 2 本として並べ、それぞれ 2022/2021/2020/2019/2018（赤）と 2024/2023/2022/2021/2020/2019/2018（白）のヴィンテージを持つ。**🏢 **Demeter France の認証品目リストも赤白を別品目として登録している。**📄 **Internet Archive では 2004 年から赤白の fiche が対で存在する。**
🔴 **すなわちフラグの示唆する「どちらかが誤配置」は**偽**であり、正しい結論は「メニューは正しい・2 行は別ワイン」である。**
🔴 **運用上の含意: `section_colour_conflict` は**調査開始の合図**としては有用だが、**それ自体を欠陥の証拠として扱ってはならない**。解消には生産者層の 1 lookup が要る。**
⚠️ **`unnumbered — CTO's call`。本ドシエは intake を書き換えていない。**

---

### 🔴 ③ **shell 階層が赤白を 1 つの product に畳んでいる —— 未採番の形**

🔴 **形の記述:**
> **`shells.json` の 3 段（producer / product / release）は、`identity_basis: source_exact` で「生産者名＋キュヴェ名」が一致すれば同一 product と判定する。**色が identity に入っていない**。したがって同名で赤白を出すキュヴェは、**別の商品であるにもかかわらず 1 つの product shell に畳まれ**、色の違いが release 段の `source_lines` の中にしか残らない。release 段は本来ヴィンテージの単位であって色の単位ではない。**

🔴 **本件の具体:** 🔍 **product `rs:pro:83b6b35dba37bdac` が 1 つだけ存在し、`source_lines` に 750（WHITE・2022・$340）と 1103（RED・2021・$320）の両方がぶら下がる。release は `rs:rel:164ea662ab24f9e8`（750）と `rs:rel:e3b7ca6935327e35`（1103）の 2 つに分かれるが、これは**ヴィンテージが違うから分かれただけ**である。**
🔴 **反例で危険性が示せる —— 造り手は赤の Boisrenard 2022 も白の Boisrenard 2021 も出している。もし OBP が `Le Boisrenard 2022` を赤白 2 本置いたら、**同一 product・同一ヴィンテージの release が 2 つ**になり、色で区別できない状態が release 段まで降りてくる。**
🔴 **さらに producer shell の id が `rs:pro:` 接頭辞で、product shell と**同じ接頭辞**を使っている（`rs:pro:770a7f2af62e7c6a` = producer、`rs:pro:83b6b35dba37bdac` = product）。接頭辞から段を読めない。**
⚠️ **`unnumbered — CTO's call`。**

---

### 🔴 ④ **`_collision_risk: LOW` は本件では実測で正しい（Jamet との対比）**

🔴 **Batch 22 の Jamet では `_collision_risk: LOW` が実測で誤りだった。本件は逆で、**測って正しい**ことを確認した。記録として残す。**

| 測定 | 結果 |
|---|---|
| **intake 704 行で `_parts.label` に `Boisrenard` を含む行** | **2 行（本件のみ）** |
| **intake で `renard` を含むレコード（全文）** | **2 行（同上）。`Reynard`（Allemand の Cornas）は綴りが違うため部分一致しない** |
| **intake の異なり `source_producer_raw`** | **189。`Beaurenard` に近い名は他に無い** |
| **canonical で `beau` / `bois` / `renard` の断片を持つ producer** | **3（`Amaury Beaufort` / `Château Ducru-Beaucaillou` / `Château de Beaucastel`）。いずれも衝突ではない** |
| 🏛 **企業登録の `Beaurenard`** | **36 件。ワイン関係は Châteauneuf-du-Pape の 2 法人のみ** |

🔴 **ただし**危険は名前の別の側にある** —— `Coulon` で引くと 🏛 Agence Bio が 28 件を返し、うち `SAS CHAMPAGNE ROGER COULON` は無関係な別生産者、`FAMILLE COULON SAS` は**同一家族の別法人で別の Châteauneuf-du-Pape を持つ**。**
🔴 **すなわち `_collision_risk` は「印字された文字列」については正しく LOW だが、**同定作業で使う文字列**（家名・法人名）については LOW ではない。リスクは印字文字列の性質であって同定作業の性質ではない、と読むべきである。**
⚠️ **`unnumbered — CTO's call`。**

---

### 🔴 ⑤ 工学的所見（記録のみ。調査しない）

🔴 **(a) 名前引きレジストリの false negative は「どの名前で引くか」に依存する（`CDX-85` の精緻化）。**
🏛 **本 run では `?nom=beaurenard` が `nbTotal: 1` で**正解を返した**。すなわち `CDX-85`（`?nom=` は false negative を出す）は本件では**再現しなかった**。**
🔴 **ところが同じ生産者を `?nom=coulon` で引くと 28 件返り、**正解（DOMAINE DE BEAURENARD）は 1 件も含まれない**。含まれるのは `FAMILLE COULON SAS`（別法人）と `SAS CHAMPAGNE ROGER COULON`（無関係）だけである。**
🔴 **したがって `CDX-85` の運用規範は「`?nom=` を使うな」ではなく「**`?nom=` の成否は使う名前に依存し、事前に判別できない。だから SIRET を使え**」に精緻化される。SIRET 引きは本 run で 4/4 とも決定的に効いた。**
⚠️ **CODEX 候補として記録する。調査はしていない。**

🔴 **(b) BO-AGRI の多 AOC 束は「出現頻度」で誤判定される（`CDX-92` の精緻化）。**
🔴 **`document_administratif-dc972687-…` は 58 頁・5 AOC の束だった。頁 1 が Châteauneuf-du-Pape、以降 Gros Plant du Pays nantais・Muscadet・Saint-Bris・Tavel。**
🔴 **危険の形を数字で示す —— 引用符付き固有名の出現回数は `Tavel` 15 / `Muscadet` 14 / `Saint-Bris` 9 に対し `Châteauneuf-du-Pape` は **5**。**目当ての AOC が最下位である**。「最頻の AOC 名がその文書の AOC」というヒューリスティクスは、束に対して**確実に間違える**。**
🔴 **頁フッタも `1/11`〜`11/11` のあと `1/12` から振り直される。`file` の総頁数（58）とも一致しない。**
🔴 **本 run で有効だった唯一の判別は「各頁冒頭の `Cahier des charges de l'appellation d'origine contrôlée « … »` 行を全頁走査する」だった。**`\f` 分割 → 頁ごとに冒頭行を正規表現で読む**、が最小の安全手順である。**
⚠️ **CODEX 候補として記録する。**

🔴 **(c) `CDX-78`（`D-2026-08-08-10` 版）を再現した。**
🔍 **HVE annuaire に対し `LC_ALL=C grep -c ""` は **exit 1・出力なし**（行数カウントという最も素朴な陽性対照が無音で落ちる）。`grep -ic "beaurenard"` も同じく無音。`-a` を付けると `grep -aic "chateauneuf"` → `50`（exit 0）。**
🔴 **追加の実測: 同ファイルで `csv.reader`（`latin-1` 明示デコード、`delimiter=';'`）は **25 330 行**、`raw.splitlines()` は **25 446 行** —— **116 行の差**。引用フィールド内の裸 LF が原因である。Batch 23 の別 agent の観測と**同じ差分値**が出た。**
🔴 **運用上の含意: 非 UTF-8 の公的登録に対しては ① grep を使わない ② `splitlines()` も使わない ③ 明示デコード ＋ 実 CSV パーサ ④ **採用した行数を必ず書く**。本ドシエは 25 329 データ行を採用した。**

🔴 **(d) 認証機関の「製品リスト」は色とヴィンテージの独立証拠になる（新しい経路）。**
🏢 **Demeter France の認証事業者頁は、事業者ごとに `色 + AOC + キュヴェ名 + ヴィンテージ範囲` の粒度で製品を列挙している（本件で 15 品目）。これは**造り手サイトに依存しない**層で「そのキュヴェがその色でその年に存在したか」を検証できる。**
🔴 **本 run ではこれが赤白問題の決め手の 1 つになった。有機／ビオディナミ認証を持つ生産者に限られるが、**Batch 23 以降の標準経路に加える価値がある**。**
⚠️ **弱点も記録する: Demeter 頁には**認証日も証明書番号も無い**。ヴィンテージ範囲が唯一の時間情報である。また URL スラッグが法人ごとに一意でない（`domaine-de-beaurenard` と `domaine-de-beaurenard-2` が別法人）。**
⚠️ **CODEX 候補として記録する。**

🔴 **(e) Biodyvin の「会員である」と「label を持つ」は別で、後者が空欄になりうる。**
🏢 **Beaurenard の fiche は `Date d'entrée au sein du SIVCBD` と `Label Biodyvin` の両欄が空。陽性対照（Ouréa = `2021` / `En conversion`）では埋まる。**
🔴 **Batch 22 の所見（登録簿の空欄を不在の証拠にできない）と同型だが、本件は**空欄が 2 つ並ぶ**ため「未取得」とも「非該当」とも読めない。**空欄の意味論が定義されていない登録簿**である。**
⚠️ **CODEX 候補として記録する。**

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09` / `CDX-93`）—— **5 系統で閉じた**

| 識別子 | 値 | 一致先 |
|---|---|---|
| ✅ **mentions légales の SIREN** | **`329152631`** | 🏛 **INSEE/RNE の `SCEA PAUL COULON ET FILS (BEAURENARD)` と完全一致** |
| ✅ **mentions légales の TVA** | **`FR39329152631`** | 🏛 **登記の `tva` と完全一致** |
| ✅ **mentions légales の住所** | **`DOMAINE DE BEAURENARD – AVENUE PIERRE DE LUXEMBOURG – 84230 CHATEAUNEUF-DU-PAPE`** | 🏛 **登記 siège `DOMAINE DE BEAURENARD AVENUE PIERRE DE LUXEMBOURG 84230 CHATEAUNEUF-DU-PAPE` と完全一致** |
| ✅ **mentions légales の発行責任者** | **`Victor Coulon et Antonin Coulon`** | 🏛 **登記の Antonin Coulon（SCEA Gérant）／ Victor Coulon（GFA 社員）と一致** |
| 🏛 **RDAP（AFNIC）** | **`beaurenard.fr` / registration `1999-04-19` / status `active` / registrant `SCEA PAUL COULON`, `10, avenue de Pierre de Luxembourg, Châteauneuf-du-Pape, 84230`** | 🏛 **登記の法人名・住所と一致。ドメイン齢 27 年** |
| 📄 **Internet Archive 最古キャプチャ** | **`20000920070242`** | **RDAP の登録日（1999-04-19）の 17 か月後。整合する** |
| 🏛 **Agence Bio** | **`siteWebs: [{url: "http://www.beaurenard.fr/", typeSiteWeb: "Site Officiel"}]`** | 🔴 **公的登録が当ドメインを公式サイトとして申告している** |

🔴 **GA / GTM / UA の解析 ID は `vins.html` 内に **1 つも見つからなかった**（`G-` / `UA-` / `GTM-` いずれもゼロ）。したがって `CDX-93` 型の「2 法人が同一 GA ID を共有」チェックは**実施不能**である。**その代わり上の 5 系統で閉じている。**
🔴 **favicon は `beaurenard.fr/wp-content/uploads/2024/07/beaurenard-favicon-2-*.png`（自ドメイン内・2024 年 7 月アップロード）。他法人との再利用は見られない。**
❌ **`domainedebeaurenard.fr` は Internet Archive 上 OVH のパーキング頁（`/__ovh/fr/img/ovh-logo.png` など）。**旧公式サイトではない。**
⚠️ **`beaurenard.com` は archive に 591 URL（最古 `20010308091107`）。現況は本 run で確認していない。「存在しない」とは書かない。**

### ✅ 造り手が現に公開しているもの（すべて 2026-08-08 取得）

- ✅ `https://beaurenard.fr/robots.txt` → 🔴 **`User-agent: * / Disallow:`（＝**全面許可**）＋ `Disallow: /wp-content/uploads/wpo/wpo-plugins-tables-list.json` の 1 本のみ。`Sitemap: https://beaurenard.fr/sitemap_index.xml`。**本 run の取得はすべて許可パスに限定した**
- ✅ `sitemap_index.xml` → 7 本（post / page / citation / galerie / category / categorie / author）
- ✅ `page-sitemap.xml` → **34 エントリ（重複除去で 17 頁）**、`post-sitemap.xml` → **12 エントリ（6 記事）**
- ✅ `/notre-manifeste/`（🔴 **`33,5 hectares` / `44 unités de terroir` / `13 cépages complantés` / `25 ha` Rasteau 1980 / `10 ha` CdR 2011 / `cofermentation` の思想**）
- ✅ `/notre-terre/`（🔴 **`Bois Reynard → Beaurenard` の語源 / `43 autres unités de terroirs` / 4 土壌分類 / `Cabrières` 1920 年の割接ぎ / 🔴 **`ils commencent les certifications Ecocert et Demeter dès 2007`** / 馬耕・被覆作物 6 か月超・ローラー・インフュージョン・精油**）
- ✅ `/nos-racines/`（**Paul = `6e génération`・Léon = `5ème génération`・1929 年の署名ボトル・Baron Leroy の秘書・Daniel 1980 / Frédéric +8 年・Rasteau Cru 2010・Antonin の継承**）
- ✅ `/certificats-labels-2/`（🔴 **4 ラベルを自称: `Agriculture Biologique` / `Demeter` / `Biodyvin`（見出しは `Biodivin` と誤植）/ `Renaissance des appellations`。**日付は 1 つも書かれていない**）
- ✅ `/contact/`（**`Domaine de Beaurenard – Famille Coulon / 10 Avenue Pierre de Luxembourg / 84230 Châteauneuf-du-Pape / +33(0)4 90 83 71 79 / contact@beaurenard.fr`**）
- ✅ `/mentions-legales/`（**`En vigueur au 30/06/2024`。SIREN / TVA / 住所 / 発行責任者。§真正性チェック参照**）
- ✅ `/vins/`（🔴 **4 段構成と 14 本のレンジ。`Le Boisrenard` が Rouge / Blanc の 2 本として並ぶ**）
- ✅ 🔴 **個別ワイン頁 14 本（`/vin?id=<vincod>`）。うち 12 本 HTTP 200、2 本 HTTP 500:**
  - 🔴 `UEUE2F` = **Boisrenard Rouge 2022**（ヴィンテージタブ 2022/2021/2020/2019/2018）
  - 🔴 **`1T7GQF` = Boisrenard Rouge 2021** ／ `1252MF` = 2020 ／ `2Z902F` = 2019 ／ `DU1R1F` = 2018
  - 🔴 `KA4E2F` = **Boisrenard Blanc 2024**（タブ 2024/2023/2022/2021/2020/2019/2018）
  - 🔴 **`12VQ3F` = Boisrenard Blanc 2022** ／ `V62A2F` = 2023 ／ `B149WF` = 2021 ／ `51EE1F` = 2020 ／ `ZG2QDF` = 2019 ／ `1NDQ1F` = 2018
  - `A9242F` = CdP Rouge Domaine ／ `48K02F` = CdP Blanc Domaine ／ `621CFF` = CdP Rouge（2023/2022/2017）／ `924G0F` = Beaurenard le lieu-dit ／ `TAZ2ZF` = Gran Partita ／ `1J8RRF` = Rasteau ／ `0N01WF` = Les Argiles Bleues ／ `B28Q6F`・`PMH1LF` = Rasteau VDN ／ `25L5HF` = Côtes-du-Rhône
  - ⚠️ **`1F265F`（Pied de Baud 2019）と `21KQWF`（Les Argiles Roses 2023）は HTTP 500（`WordPress > Erreur / Il y a eu une erreur critique sur ce site.`）。取得できなかったのであって不在ではない**
- ✅ 🔴 **テクニカルシート PDF 2 本（`Télécharger la fiche PDF` のリンク先 = `vincod.com/<id>/get/print`。内容は造り手署名で、フッタに `Domaine de Beaurenard / 10 Av. Saint-Pierre de Luxembourg, 84230 Châteauneuf-du-Pape / www.beaurenard.fr`）:**
  - 🔴 **`fiche_1T7GQF.pdf` = `Domaine de Beaurenard - Le Boisrenard Rouge 2021`。`PDF 1.7`・3 頁・2 292 253 B・md5 `f3cd0efeec9a75b157e7c3cfca261548`**
  - 🔴 **`fiche_12VQ3F.pdf` = `Domaine de Beaurenard - Le Boisrenard Blanc 2022`。`PDF 1.7`・2 頁・1 164 016 B・md5 `d0250333573284245adb43a28e4050a6`**
- ✅ 🔴 **ラベル／ボトル画像（上記 fiche から `pdfimages` で抽出。`CDX-86` の作法に従い全枚 md5 を取り、replay が無いことを確認した）:**
  - 🔴 **赤 2021 のボトル画像 `img_1T7GQF/p-001.png`（536×1980）md5 `0aa08cb1279e5c9957fbdaa473e9fc27`**
  - 🔴 **白 2022 のボトル画像 `img_12VQ3F/p-001.png`（278×896）md5 `778d5abc2aaaf06802290d6e32645589`**
  - 🔴 **2 枚は**別バイト**である（同一セッション内の replay は起きていない）。共通素材（ヘッダ写真 `f3a86cac…`、ロゴ 2 点 `a252ae96…` / `33745df9…`）だけが両 PDF で一致しており、これは同一テンプレートによる正当な一致である**
  - ⚠️ **住所の表記ゆれを 1 つ記録する: fiche のフッタは `10 Av. Saint-Pierre de Luxembourg`、mentions légales と登記は `AVENUE PIERRE DE LUXEMBOURG`。`Saint-` の有無が違う。どちらかに丸めない**

### 📄 Internet Archive（同一ドメイン。`✅` とは混ぜない）

- 📄 **CDX（`url=beaurenard.fr&matchType=domain&collapse=urlkey`、上限なし）→ **実測 2 208 URL**。最古 `20000920070242 http://www.beaurenard.fr:80/ 200 text/html`。年別分布は §header ⑦。**
- 📄 **`.pdf` を含む URL **215 本**。`/pages/pdf/<year>/…` の形で 2004〜2020 のヴィンテージ別テクニカルシートが連続して存在する。**
- 📄 🔴 **`Boisrenard` を含む URL **37 本**。赤白の対が繰り返し現れる:**
  - 📄 **`/pages/pdf/chateauneuf_boisrenard_rouge_2004.pdf` ＋ `..._blanc_2004.pdf`**
  - 📄 **`/pages/pdf/2005/chateauneuf boisrenard rouge 2005.pdf` ＋ `... blanc 2005.pdf`**
  - 📄 **`/pages/2_3boisrenardrouge.htm` ＋ `/pages/2_4boisrenardblanc.htm`（2006）**
  - 📄 **`/images/lesvins/Boisrenard-Rouge.jpg` ＋ `Boisrenard-Blanc.jpg`（2006）**
  - 📄 **`/pages/pdf/2012/ChateauneufBoisrenardRouge2012.pdf` ／ `/pages/pdf/2013/ChateauneufBoisrenardBlanc2013.pdf`**
  - 📄 **`/pages/pdf/2020/FICHE_CHATEAUNEUF-DU-PAPE_BOISRENARD_ROUGE_2020.pdf` ＋ `..._BLANC_2020.pdf`**
  - 📄 **`/pageschinois/Doc/FT_Boisrenard_Blanc_chinois.pdf`（2024 キャプチャ・中国語版）**
- 📄 ⚠️ **対象 2 ヴィンテージ（赤 2021 / 白 2022）の Boisrenard fiche は archive に**無い**。`/pages/pdf/2021/` に在るのは `FICHE_CHATEAUNEUF-DU-PAPE_BLANC_2021` / `FICHE_COTES-DU-RHONE_2021` / `FICHE_RASTEAU_2021` / `2021-01_PRESS_BOOK`、`/pages/pdf/2022/` は `2022-01_PRESS_BOOK` のみ。**
- 🔴 **本 run では archive の**索引（CDX のファイル名一覧）**のみを用い、アーカイブされた頁本体は 1 本も取得していない。理由は下の「取得方針」に書く。**
- 📄 **別ドメイン: `beaurenard.com` = 591 URL（最古 `20010308091107`）／ `domainedebeaurenard.fr` = 29 URL（🔴 **中身は OVH のパーキング頁**）。**

### 🏛 公的登録・法令一次資料（すべて 2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Beaurenard&per_page=25`** | 🔴 **`total_results: 36`。ワイン関係は Châteauneuf-du-Pape の 2 法人のみ** |
| 🔴 🏛 **同 `?q=329152631`** | 🔴 **`SCEA PAUL COULON ET FILS (BEAURENARD)` の全項目。SIREN / SIRET `32915263100019` / `nature_juridique 6597` / NAF `01.21Z` / TVA `FR39329152631` / `date_creation 1983-09-01` / 座標 `44.05365, 4.83472` / `est_bio: true` / `liste_id_bio: [112712]` / 役員 5 名 ＋ 法人社員 2 社 ＋ CAC** |
| 🏛 **同 `?q=347547648` / `?q=831204318` / `?q=783222433`** | 🔴 **GFA・`FAMILLE COULON` SAS・個人事業 `PAUL COULON` の全項目** |
| 🏛 **同 `?q=Coulon Chateauneuf-du-Pape&per_page=25`** | **15 件。`VICTOR COULON`（2 件）・`SYLVIE COULON`・`PAUL COULON`・`FAMILLE COULON`・`FREDERIC COULON ET FILS`・`SC DANIEL COULON ET FILS`・`SCI COULON FORTIASSE`・`GEORGES COULON` ほか** |
| 🔴 🏛 **`opendata.agencebio.org/api/gouv/operateurs/?siret=32915263100019`** | 🔴 **`nbTotal: 1` / `numeroBio 112712` / `DOMAINE DE BEAURENARD` / `datePremierEngagement 2007-05-04` / `ENGAGEE` / Ecocert / `dateArret: null` / `dateSuspension: null`** |
| 🏛 **同 `?siret=83120431800016`** | **`nbTotal: 1` / `119852` / `FAMILLE COULON SAS` / `2017-08-09`** |
| 🏛 **同 `?siret=34754764800019` / `?siret=78322243300014`** | **どちらも `nbTotal: 0`** |
| 🏛 **同 `?siret=47120450300018`（陽性対照）** | **`nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC`。経路が生きていることの確認** |
| ⚠️ 🏛 **同 `?nom=beaurenard` / `?nom=coulon`** | 🔴 **前者は `nbTotal: 1` で**正解**。後者は 28 件で**正解を含まない**（`CDX-85` の精緻化）** |
| 🔴 🏛 **`static.data.gouv.fr/.../annuaire-des-exploitations-hve-juin-2025.csv`** | 🔴 **md5 `19eb9c2c48978f71f08eee0b1898e5ae`、3 240 226 B、`csv.reader` で 25 330 行（データ 25 329）。`BEAURENARD` **0 行**。陽性対照 4 系統（CdP 12 / Rasteau 16 / Vaucluse 686 / `CHÂTEAU` 923）** |
| 🔴 🏛 **`info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-dc972687-14a5-4be7-96fd-a01742f70956/telechargement`** | 🔴🔴 **`PDF 1.6`・58 頁・342 080 B・md5 `5a97faf35534f9e9cde69bd2a0a0c024`。**5 AOC の束**（CdP 1–11 / Gros Plant 12– / Muscadet 24– / Saint-Bris 36– / Tavel 47–）。頁 1–11 のみ採用** |
| 🏛 **同 `-52033230-7297-41a8-bd62-698e9aa58bab`** | **`PDF 1.5`・20 頁・427 864 B・md5 `f3646d5f243f0c0d2ab68fa550bd1df1`。AOC **RASTEAU**（`arrêté du 11 janvier 2024`）。本 2 行の規定としては不採用、同ドメーヌの別 AOC として参考保存** |
| 🏛 **`www.inao.gouv.fr/produit/chateauneuf-du-pape-blanc-8936`** | 🏛 **governing decree = `décret n° 2011-1567 du 16 novembre 2011`。**2021/2022 に効く版が 2011 年版であることの確認** |
| 🏛 **`rdap.nic.fr/domain/beaurenard.fr`** | 🏛 **registration `1999-04-19T22:00:00Z` / expiration `2027-02-22` / status `active` / registrant `SCEA PAUL COULON`（handle `SPC40-FRNIC`）** |

### 🏢 機関発行者

- 🏢 🔴 **Demeter France —— `https://www.demeter.fr/adherents-sitemap.xml`（993 adhérent URL）→ `/adherents/domaine-de-beaurenard-2/`（`SCEA PAUL COULON`、製品 15 品目、うち **`Vin blanc Châteauneuf-du-Pape "Boisrenard" 2015 à 2025`** と **`Vin rouge châteauneuf-du-pape "le boisrenard" 2012 à 2023`**）／ `/adherents/domaine-de-beaurenard/`（`SAS FAMILLE COULON`、製品 14 品目、Boisrenard **なし**）。両頁とも `32 hectares` CdP / `25` Rasteau / `6` CdR、`domaine familial depuis 8 générations`、`Depuis 2007 ... Ecocert ... Demeter`**
- 🏢 🔴 **Biodyvin（SIVCBD）—— `biodyvin.com/fr/liste-des-membres-biodyvin.html`（`224 adhérents en 2025`）に `Domaine de Beaurenard / 84231 / Châteauneuf du Pape / Rhône`。個別 fiche `/fr/nos-adherents/502-domaine-de-beaurenard.html` = `Code Adhérent 255`、🔴 **`Date d'entrée au sein du SIVCBD` と `Label Biodyvin` は空欄**。陽性対照 `/fr/nos-adherents/332-domaine-dourea.html` = `2021` / `En conversion`（両欄が埋まる）**
- 🏢 🔴 **Fédération des Syndicats de Producteurs de Châteauneuf-du-Pape —— `chateauneuf.com`。`wp-sitemap-posts-gd_place-1.xml` に **206 の生産者エントリ**（列挙して不在を証明できる形になっている）。うち `/domaines/domaine-beaurenard-vins-chateauneuf-du-pape/` に該当頁あり: `32 hectares` / `25` / `6`、`La totalité du vignoble est conduit en Agriculture Biologique et en Biodynamie certifiées`。AOC 側の数字 = `3150 hectares` / `300 déclarants` / `90 000 hl` / `93% rouge, 7% blanc` / `13 cépages, 5 terroirs` / `66% export（2021）` / 🔴 **`35% des surfaces de l'AOC sont conduites en agriculture biologique ou biodynamie`**`
- ⚠️ 🏢 **Inter Rhône —— `vins-rhone.com/en/cotes-du-rhone-cru-aoc-chateauneuf-du-pape`。18 品種の列挙・気候（`less than 650 mm per year` / `2,800 hours`）・土壌・`1936` は取れたが、🔴 **面積と生産量の数値を出していない**（Côte-Rôtie 頁とは挙動が違う）。**Batch 22 が積み残した `CHIFFRES CLES` の AOC 別 bio/HVE テーブルの列ずれ問題は、本 run でも解いていない。数値を 1 つも引用していない**

### 🔴 TTB COLA —— **2 アクションとも challenge。停止した**

🔴 **`D-2026-08-07-04` / `D-2026-08-08-02`（`CDX-46`：challenge は action-scoped）に従い、他の生産者・他の agent・他の batch から何も継承せず、本 session で自分で 2 アクションを 1 回ずつ叩いた。**

| probe | エンドポイント | 結果 |
|---|---|---|
| 🔴 **陽性対照** | **`GET https://www.ttb.gov/`** | 🔴 **HTTP 200 / 118 520 B / `HTML document text, UTF-8`。実体のある TTB トップページ。**ネットワーク経路も TTB 本体も生きている** |
| **A（basic search）** | **`GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 48 889 B / md5 `f688a014fbb5150b33d225c10f6acd4e`。本文冒頭が `window["bobcmn"]` の F5/BIG-IP TSPD インタースティシャル（`bobcmn|TSPD|captcha` の一致 4 箇所）。検索フォームに到達せず** |
| **B（`publicFormDisplay`）** | **`GET https://ttbonline.gov/colasonline/viewColaDetails.do?action=publicFormDisplay&ttbid=…`** | 🔴 **HTTP 200 / 47 121 B / md5 `eca6b811c48f337f27bdbd2c19334afa`。**同じ TSPD インタースティシャル**。すなわち本 session では両アクションとも challenge** |

🔒 🔴 **CAPTCHA に遭遇したため、両経路を**その時点で停止した**。解答も回避も試みていない。**
🔴 **したがって COLA については **not retrieved** と記録する。**not registered ではない。**
🔴 **`CDX-87` 型のブランド文字列トラップ対策として計画していた 3 本の分離検索（`BEAURENARD` / `DOMAINE DE BEAURENARD` / `PAUL COULON`）は**一度も実行できていない**。**
🔴 ⚠️ **本 session の観測を 2 点記録する: ① `CDX-46` の「action-scoped」は本 session では成り立たなかった（A も B も同じ challenge）。②　ただし A と B の md5 は**異なる**（`f688a014…` / `eca6b811…`）ので、`CDX-86` 型のバイト同一 replay は起きていない。**形として記録するのみ。調査していない。** → §Open Questions 9

### 🔴 取得方針と、意図的に取得しなかった URL

🔴 **`robots.txt`（`D-2026-08-06-12`）: `beaurenard.fr` の `robots.txt` は `User-agent: * / Disallow:` で**全面許可**である。唯一の `Disallow` は `/wp-content/uploads/wpo/wpo-plugins-tables-list.json` で、これは取得していない。**robots.txt による取得制限に該当した URL は 1 本もない。**

🔴 **`CDX-45` の形（ToS と robots.txt の食い違い）—— 本 run で該当した。ただし**形が違う**:**
> ✅ **`mentions-legales`（`En vigueur au 30/06/2024`）は次を書く: `Toute utilisation, reproduction, diffusion, commercialisation, modification de toute ou partie du Site, sans autorisation de l'Editeur est prohibée`。**
> 🔴 **これは **reproduction（複製・再頒布）の制限**であって、**retrieval / automated access / data-mining の禁止ではない**。`CDX-45` が定義する形（ToS が自動取得を禁じ robots.txt が許す）とは**別の形**である。逆形（robots.txt が ToS より厳しい）にも該当しない。**
> 🔴 **本 run の判断: **取得は robots.txt に従って実行した**（禁じられていないため）。**引用は証拠として必要最小限の短句に限定した**（各引用は 1〜2 文）。本ドシエは造り手の頁を再構成・再頒布していない。**
> ⚠️ **`CDX-45` は Akio 未裁定であるため、本ドシエは**裁定していない**。記録するのは「本件で遭遇したのは reproduction 制限であり、retrieval 制限ではなかった」という**形の区別**だけである。**

🔴 **派生した未裁定の問い（📄 Internet Archive 層を使ってよいか）—— 本 run の立場と、その測定されたコスト:**
> 🔴 **立場: 本 run は archive の **CDX 索引（タイムスタンプ・URL・ステータス・MIME）のみ**を用い、**アーカイブされた頁本体を 1 本も取得しなかった**。索引は Internet Archive が生成したメタデータであって造り手のコンテンツの複製ではない、と整理した。**
> 🔴 **測定されたコスト: **ゼロである。**本ドシエの主問い（赤白の実在）は ✅ 現行サイト ＋ 🏢 Demeter の 2 層で完全に閉じており、archive は 3 本目の裏づけに過ぎない。しかもファイル名（`..._BOISRENARD_ROUGE_2020.pdf` / `..._BLANC_2020.pdf`）が索引だけで両色を示すため、本体を開く必要が無かった。**
> ⚠️ **失われた可能性があるもの（`❓`）: 2004〜2020 の各ヴィンテージの分析値（度数・生産本数・収穫日）。これらは現行サイトに無く、archive の 215 本の PDF 本体にしか存在しない可能性がある。**本 2 行（2021 / 2022）には無関係**なので、本 run のコストは 0 のままである。将来 Beaurenard の古いヴィンテージが OBP に入ってきたら、この問いは実費を持つ。**
> 🔒 **Akio の裁定事項である。本ドシエは決定していない。**

| URL | 理由 |
|---|---|
| 🔴 **`en.wikipedia.org` / `fr.wikipedia.org` の Châteauneuf-du-Pape 関連頁** | 🔴 **Wikipedia はプロジェクト全体で禁止。検索結果に現れたが**開いていない** |
| 🔴 **`vitisphere.com`（Vindexer 企業ディレクトリ）** | 🔴 **商業ディレクトリ。事実源として使用しない。検索結果に現れたが開いていない** |
| 🔴 **`pappers.fr` / `annuaire-entreprises.data.gouv.fr`（法人情報の再配布サイト）** | 🔴 **一次は `recherche-entreprises.api.gouv.fr` で取れている。再配布層は開いていない** |
| 🔴 **`pagesjaunes.fr` / `provenceguide.com` / `poptourisme.fr`（電話帳・観光局）** | 🔴 **造り手署名層でも公的登録でもない。開いていない** |
| 🔴 **`lesprintempsdechateauneufdupape.fr` / `ugocom.fr`（イベント・制作会社）** | 🔴 **開いていない** |
| 🔴 **`vinup.com` / `en.chateauneuf.com`（後者はリダイレクト先が `chateauneuf.com` と同一機関）** | 🔴 **`vinup.com` は小売系。開いていない** |
| ⚠️ **`beaurenard.fr/wp-content/uploads/wpo/wpo-plugins-tables-list.json`** | 🔴 **造り手自身の `robots.txt` が明示的に `Disallow` している。取得していない** |
| ⚠️ **`beaurenard.fr/espace-pro/`** | ⚠️ **業者向け頁。本 run では取得していない（robots.txt は許可している）。内容は未確認** |
| ⚠️ **`extranet.inao.gouv.fr/fichier/CPAOV-2018-108-ChateauneufDuPape.pdf`** | ⚠️ **INAO の委員会資料。本 run では BO-AGRI の homologué 版で足りたため開いていない** |
| ⚠️ **`www2.inao.gouv.fr/.../AOC Châteaneuf-du-Pape_20111116.pdf`** | ⚠️ **同一内容の別配信（ファイル名に `Châteaneuf` の綴り誤りがある）。BO-AGRI 版を採用したため開いていない** |
| ⚠️ **`beaurenard.com`（現況）** | ⚠️ **archive に 591 URL あるが、現況を本 run で確認していない。「存在しない」とは書かない** |

**キャッシュ先**: `research/producers/_sources/beaurenard/`（gitignored、**約 14 MB / 102 ファイル**）
（`cdx/cdx_beaurenard_fr_full.txt` ほか 3 本 ＋ `cdx/rdap_beaurenard_fr.json` ／ `insee/*.json`（7 本）／ `agencebio/ab_*.json`（5 本）／ `hve/hve.csv` ＋ `hve/ds.json` ／ `inao/cdc_*.pdf` ＋ `.txt` ＋ `cdc_chateauneuf_2011.txt` ／ `interrhone/ir_cdp.html`・`fed2_*.html/xml` ／ `demeter/bd_*.html`・`dm_*.html`・`demeter_adherents_sitemap.xml` ／ `site/*.html`（21 本）＋ `site/*sitemap*.xml` ＋ `site/robots.txt` ／ `labels/fiche_*.pdf` ＋ `.txt` ＋ `labels/img_*/p-*.png` ／ `cola/probeA.html`・`cola/probeB.html`・`cola/ttb_home.html`）

---

## Confidence

reached_70: YES
estimated_completeness: 88%
confidence: High

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **営農主体を SIREN `329152631` / SIRET `32915263100019` で確定し、同居する 4 法人（営農 SCEA・土地保有 GFA・醸造 SAS・歴史的個人事業）を登記で分離した。**🔴 **サイト真正性を **5 系統**（mentions légales の SIREN / TVA / 住所 / 役員氏名 ＋ RDAP registrant）で閉じた。ドメイン齢 27 年。**🔴 **ラベル実物を fiche PDF から抽出して読み、赤白で書式が同一であることを確認した。**⚠️ **GA/GTM が存在しないため `CDX-93` の analytics 相互参照チェックは実施不能** |
| 🔴 **Overview** | 🔴 **High** | ✅ **場所・語源（`Bois Reynard`）・家族・complantation / cofermentation の思想・4 段のレンジ構造が造り手の現行文で取れた。**⚠️ **面積が造り手と機関発行者で食い違う（33,5/32、10/6）。両論を保存した** |
| ⚠️ **History** | ⚠️ **Medium** | ✅ **1920 年の割接ぎ・1929 年の署名ボトル・Baron Leroy・1980 年（Daniel＋Rasteau）・2007 年（認証）・2010 年（Rasteau Cru）が造り手で取れ、🏛 登記が 1983 / 1988 / 2017 を補った。**🔴 **2007 年は造り手・Agence Bio・Demeter の 3 層が一致する。**⚠️ **創業年が存在せず、世代数が造り手の 2 頁で矛盾する（6 vs 8）。Léon 以前は空白。`FAMILLE COULON` SAS 設立（2017）の理由も不明** |
| 🔴 **Location** | 🔴 **High** | 🔴 **AOC CDC を 2011-11-16 homologué 版で取得し、**58 頁 5 AOC の束から頁 1–11 を摘出**した（`CDX-92` の直撃を回避）。在効性を 🏛 INAO の製品レコードで確認した。**🔴 **品種 18/13 の二重性、収量 35 hl/ha、最低自然アルコール 12,5%、`râpé` 制度、赤の補糖禁止、表示規定を原文で押さえた。**🔴 **ブリーフィングの法令前提 2 件（産地内瓶詰め義務・灌漑禁止）を本文で否定した。**🏢 **AOC の規模も Fédération で取れた（3150 ha / 300 / 90 000 hl / 93:7 / 35% bio）** |
| 🔴 **Farming** | 🔴 **High** | 🔴 **Agence Bio を SIRET 4 本＋陽性対照で確定し、`2007-05-04` 起点・`ARRETEE` なしで**両ヴィンテージに届く**ことを示した。**🔴 **Demeter France に認証事業者レコード 2 件を確認し、製品リストで赤白 Boisrenard の被覆を確認した。**🔴 **Biodyvin の会員登録を確認し、加入年欄が空であることを陽性対照つきで示した。**🔴 **HVE 不在を 25 329 行＋4 系統の陽性対照で証明した。**🔴 **造り手自身の栽培記述が異例に厚い（馬耕・被覆・ローラー・インフュージョン・taille douce・摘心なし・マサルセレクション・自家コンポスト）。**⚠️ **`Culture inconnue` の `C2` が何の区画かは不明 ／ Renaissance des Appellations は照会していない** |
| 🔴 **Winemaking** | 🔴 **High** | 🔴 **対象 2 本の醸造・熟成・収穫期間・セパージュ欄を造り手の fiche 原文で取り、赤白の造りの違いを確定した。**🔴 **ドメーヌ全体の方針（cofermentation の徹底）も 7 キュヴェで確認した。**⚠️ **発酵温度・酵母・SO2・新樽比率・度数・生産本数は 1 つも公開されていない。第三者の数値で代用していない** |
| ⚠️ **Style** | ⚠️ **Medium** | ✅ **造り手自身の官能記述が赤白とも 1 文ずつ存在し（`trame tannique soyeuse` / `finale saline`）、レンジ 4 段の位置づけも自身の言葉で取れた。**⚠️ **それ以上の記述は無い。掲載されている評点 14 本はすべて第三者であり、事実として使えない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴🔴 **本ドシエの主問いを閉じた —— `Le Boisrenard` は赤白の 2 本であり、OBP の 2 ヴィンテージがそれぞれ実在する。3 層（✅ 造り手 / 🏢 Demeter / 📄 Archive 索引）で独立に確認した。**🔴 **`_parts.label = "Le Boisrenard"` をラベル実物で `printed` と確定した。**🔴 **全レンジ 14 本のヴィンテージ表を作り、`Les Parcellaires`（区画もの）と `Le Boisrenard`（古樹もの）が別の段であることを確定した。**⚠️ **2 頁が HTTP 500・Demeter に在って公開頁に無いキュヴェが 2 本ある** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 件全走査で「absent everywhere」を確定し（`beaurenard`/`coulon`/`boisrenard` すべて 0 件）、matcher 112 producer id にも無いことを確認した。**🔴 **`section_colour_conflict` が false positive であることを生産者層で証明した。**🔴 **shell 階層が赤白を 1 product に畳んでいることを摘出した。**🔴 **`_collision_risk: LOW` を実測で**支持**した（Jamet とは逆）。**🔴 **工学的所見 5 件（`CDX-85` の精緻化・`CDX-92` の頻度トラップ・`CDX-78` の再現＋116 行差・Demeter 製品リストという新経路・Biodyvin の空欄意味論）を記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say 13 項目。赤白を取り違えさせない、`Le Boisrenard` を区画名／格付けと誤解させない、認証年を 1980 年代に前倒しさせない、13 と 18 のどちらかを誤りにさせない、法令要件を美点として語らせない、世代数と面積を断定させない、`FAMILLE COULON` SAS の別 CdP と混同させない、存在しない産地内瓶詰め義務を語らせない、の 8 経路を塞いだ** |
| **総合** | 🔴 **High — staff-usable。reached_70: YES（~88%）。** | **主問いが 3 層で閉じ、卓上で嘘をつく経路も塞いである。言えるのは「Châteauneuf-du-Pape の Coulon 家、13 品種の混植と混醸、2007 年から Ecocert＋Demeter、`Le Boisrenard` は古樹選抜で赤白の 2 本、赤 2021 は霜の年で 12 か月の複合熟成、白 2022 は太陽の年で大樽 6 か月」まで。すべて造り手か法令か認証機関で裏づけがある。**<br>**欠けているのは ① 面積の確定値、② Biodyvin の加入年と label 状態、③ 度数・生産本数、④ 発酵の細部、⑤ COLA、⑥ Inter Rhône の AOC 別 bio/HVE テーブル。**<br>🔴 **①〜⑥ はすべて「言わない」で回避でき、目の前のボトルの同定はキャップの色 1 つで決着する。**<br>🔴 **`D-2026-08-08-09` の予測子どおりの結果である —— この造り手は 2000 年から 20 年以上ヴィンテージ別テクニカルシートを公開し続けており（archive に 215 本の PDF）、しかも**現行サイトが対象 2 ヴィンテージの fiche を生かしている**。声が発され、かつ回収可能だった。Jamet（78%）との 10pt 差は、ほぼこの一点に由来する。** |

---

## Open Questions

1. 🔴 **ドメーヌの栽培面積は正確に何 ha か。**
   ✅ **造り手（`notre-manifeste`）: Châteauneuf-du-Pape `33,5 ha` ／ Rasteau `25 ha` ／ Côtes-du-Rhône `10 ha`（2011 年から）。**
   🏢 **Demeter France と 🏢 Fédération（独立の 2 機関）はどちらも `32 ha` ／ `25 ha` ／ `6 ha`。**
   🔴 **3 層で一致するのは Rasteau の 25 ha だけである。**🏛 **登記も HVE も面積を持たない（HVE には登録が無い）。**
   ⚠️ **機関発行者側の数字が古い（造り手が申告した時点の値）可能性が高いが、断定しない。**両論を保存した。**

2. 🔴 **ビオディナミ認証の「いつから」「どの規格で」が確定しない。**
   ✅ **造り手と 🏢 Demeter France はどちらも `2007` と書く（Ecocert と Demeter を同時開始）。**
   🔴 **しかし 🏢 Demeter France の頁には**認証日も証明書番号も無い**。時間情報はヴィンテージ範囲（Boisrenard 赤 `2012 à 2023` / 白 `2015 à 2025`）だけである。**
   🔴 **🏢 Biodyvin は会員表に載せながら `Date d'entrée au sein du SIVCBD` と `Label Biodyvin` の両欄が**空**（陽性対照では埋まる）。**
   ⚠️ **さらに 🏛 Agence Bio の `productions` に `Culture inconnue` の `C2`（転換 2 年目、2026 参照年）が立っている。新規取得区画が転換中である可能性を示すが、区画も面積も書かれていない。**「全区画が有機」と機関側の資料では言えない。**
   ❓ **`Renaissance des Appellations`（造り手が自称する 4 つ目のラベル）は本 run で照会していない。**

3. ⚠️ **キュヴェ名 `Le Boisrenard` は、ドメーヌ名の語源である lieu-dit `Bois Reynard` と同一の場所を指すのか。**
   ✅ **造り手は `A l'origine un lieu-dit nommé Bois Reynard (devenu au fil du temps Beaurenard)` と書く。**
   🔴 **だが `Le Boisrenard` は `Les Parcellaires`（区画もの）ではなく別の段にあり、造り手は `Assemblage iconique de vieilles vignes` と説明する。同レンジには `Beaurenard le lieu-dit` という**別の**キュヴェが存在する。**
   ⚠️ **綴りの一致は明白だが、両者を結びつける一次資料に到達していない。**推測を書いていない。**

4. ⚠️ **`FAMILLE COULON` SAS（SIREN 831204318、NAF `11.02B`、2017 年設立、Président = Antonin Coulon）は何をする法人か。**
   🏛 **登記は日付と NAF と役員しか述べない。**🏢 **Demeter には別レコードがあり、製品は `BiotifulFOX` / `Le Petit Renard` / `Lubie` / `Rollier` / `Rouget` / AOP Ventoux ロゼ / `"famille coulon"` 銘の CdP・CdR・Rasteau。**
   🏛 **Agence Bio の `activites` は `Préparation` ＋ `Distribution`（ドメーヌ側は `Production` ＋ `Préparation`）。**すなわち栽培をしない主体である。**
   ✅ **造り手サイトはこの法人について 1 語も書いていない。**🔴 **「ネゴス部門」と書きたくなるが、そう述べる一次資料に到達していない。**

5. ⚠️ **【工学・Batch 22 からの持ち越し】Inter Rhône の AOC 別 bio / HVE 比率を、どう安全に読むか。**
   🏢 **`CHIFFRES CLES` PDF の AOC 別テーブルは抽出時に列がずれる（Batch 22 の未解決）。本 run でも解いていない。**
   🔴 **ただし本件については 🏢 Fédération が `35% des surfaces de l'AOC sont conduites en agriculture biologique ou biodynamie` を出しており、**AOC 単位の値は別経路で取れた**。**
   ⚠️ **すなわち「Inter Rhône の表を解く」は、AOC によっては**回避可能**である。各 AOC の syndicat / fédération を先に当たるほうが安いかもしれない。方針判断。**
   ⚠️ **なお 🏢 Inter Rhône の AOC 頁は Châteauneuf-du-Pape について面積・生産量を出さない（Côte-Rôtie 頁は出す）。同一サイト内で挙動が違う理由は未調査。**

6. ⚠️ **白 `Le Boisrenard` の畑は 6 品種か 13 品種か。**
   ✅ **同一 fiche の中で `PRÉSENTATION` は `les 6 cépages blancs sont plantés ensemble`、`CÉPAGES` は `Assemblage des 6 cépages blancs, Dominante Clairette et Roussanne`、しかし `À LA VIGNE` は `complantées avec les 13 cépages de l'appellation` と書く。**
   🔴 **赤のテンプレートが残ったものと読むのが自然（`À LA VIGNE` 欄が赤の fiche と一字一句同一）だが、断定しない。**
   ⚠️ **⚠️ Decanter は `Also contains 11% Bourboulenc and 1% each of various other white varieties` と書く。第三者であり採用していない。**

7. ⚠️ **発酵の実務（容器・温度・酵母・抽出・SO2・新樽比率）はどうか。**
   ✅ **造り手が書くのは `cofermentation` / `cuvaison longue` / `pressurage doux et long` / `cuves tronconiques, foudres et fûts` / `foudres de chêne` までである。**
   ⚠️ **`cuves tronconiques` の材質（`Beaurenard le lieu-dit` 頁では `cuve tronconique bois` と明示）が Boisrenard 赤でも木かどうかは書かれていない。**
   🏛 **CDC が定めるのは上限・下限だけで、Beaurenard の実務ではない。**

8. 🔴 **canonical に Châteauneuf-du-Pape を何軒入れるか。とくに白をどうするか。**
   🔍 **canonical の Châteauneuf-du-Pape は 12 レコード / 7 生産者、うち**白は 3 件だけ**である。**
   🏢 **AOC は `3150 ha` / `300 déclarants` の規模で、白は生産量の `7%`。**
   🔴 **OBP は白の Boisrenard を $340 で現に売っており、canonical にも matcher にも無い。**⚠️ **AOC の実勢（7%）を基準に埋めるのか、OBP の在庫を基準に埋めるのかは方針判断である。**

9. ⚠️ **【工学】COLA の challenge が両アクションに同時に出るのは、いつ起きるのか。**
   🔴 **`CDX-46` / `D-2026-08-08-02` は「challenge は action-scoped」と訂正したが、本 session では basic search（A）と `publicFormDisplay`（B）が**どちらも同じ TSPD インタースティシャル**を返した。**
   🔴 **ただし A と B の md5 は異なる（`f688a014…` / `eca6b811…`）ので、`CDX-86` 型の replay ではない。**
   ⚠️ **Batch 22 の Jamet run でも A が challenge だった。**A が落ちたとき B も落ちる確率**が実測で溜まりつつある。数えるかどうかは CTO 判断。**

10. ⚠️ **【工学】認証機関の製品リストを、生産者ドシエの標準経路に入れるか。**
    🏢 **Demeter France は事業者ごとに `色 + AOC + キュヴェ名 + ヴィンテージ範囲` を列挙しており、本 run では赤白問題の独立証拠として決定的に効いた。有機認証機関（Ecocert の証明書 URL も Agence Bio 経由で取れる）も同種の情報を持つ可能性がある。**
    ⚠️ **適用範囲は「有機／ビオディナミ認証を持つ生産者」に限られる。Jamet のような無認証の生産者には効かない。**
    ⚠️ **弱点: 認証日も証明書番号も無い ／ URL スラッグが法人ごとに一意でない（`domaine-de-beaurenard` と `-2` が別法人）。**
