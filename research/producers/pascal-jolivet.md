# Pascal Jolivet

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `producer` が `Jolivet` を含むレコードは 0 件である。全フィールドを JSON 文字列化した全文走査でも `jolivet` は 0 件。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層**（`pascaljolivet.com`。真正性は §Sources で登記照合済み）
> `📄` **同一造り手ドメインの旧版を Internet Archive から復元したもの**（`✅` とは混ぜない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI の AOC Sancerre・AOC Pouilly-Fumé cahier des charges ／ Agence Bio opendata ／ HVE 公式 annuaire ／ TTB COLA）
> `🏢` **機関発行者**（BIVC / Vins du Centre-Loire ほか）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行**（`obp-beverage-2026-08:ec6c0d0642` ＝ `source_line_no` 744 ／ `obp-beverage-2026-08:0f6b3e16aa` ＝ 745）
> 🔍 **加えて別テナントに 1 行**（`intake/store/t-btg/` のグラス売り `2024 Pascal Jolivet — Sancerre` $25）。**本ドシエは 3 行を担当する。**
>
> ---
>
> ### 🔴 Step 0 —— Internet Archive 事前プローブ（`D-2026-08-08-09`）
>
> 🔴 **本件はまず「ドメインが 2 つある」という事実から始まる。現行は `pascaljolivet.com`（ハイフン無し）であり、旧 `pascal-jolivet.com`（ハイフン有り）は現在そこへ 301 する。**
>
> | ドメイン | 📄 CDX 実測 URL 数 | 期間 | PDF 数 | 2022 / 2024 を跨ぐか |
> |---|---|---|---|---|
> | 🔴 **`pascal-jolivet.com`（旧）** | 🔴 **1 255** | 🔴 **1999 – 2023** | 🔴 **55**（＋`force-download` 8） | 🔴 ❌ **跨がない。2016 年で実体が尽き、2021–2023 のキャプチャは cPanel の既定ページ・`4xx.shtml`・`server_misconfigured.png` ばかりである** |
> | 🔴 **`pascaljolivet.com`（現行）** | 🔴 **2 845** | 🔴 **2016 – 2026** | 🔴 **86** | 🔴 ✅ **跨ぐ。年別 URL 数は 2022 = 248・2023 = 226・2024 = 722・2025 = 585・2026 = 29** |
>
> 🔴 **本ドシエの 2 本のワイン頁は、両ヴィンテージを挟んで現に捕捉されている:**
> 📄 **`/boutique/vin/sancerre-blanc-signature-aop-sancerre/` = `20220118`・`/en/boutique/vin/…` = `20230203`・`/en/boutique/wine/…` = `20240413`・`/produits/vins/signature/…` = `20250804`**
> 📄 **`/boutique/vin/pouilly-fume-indigene/` = `20220926`・`/en/boutique/vin/pouilly-fume-indigenous/` = `20230203`・`/en/boutique/wine/…` = `20240413`・`/produits/vins/pure-expression/…` = `20250804`**
>
> 🔴 **ヴィンテージ別テクニカルシートは、旧ドメインにも現行ドメインにも**一度も存在しない**。存在するのは**ヴィンテージ非依存の汎用 fiche technique** だけである（旧: `wp-content/uploads/2013/09/` 系 15 本、現行: `wp-content/uploads/2025/04/jpgdsgn-…-ft2025-…` 系 9 本）。**
> → 🔴 **`D-2026-08-08-09` の予測子に照らすと、本件は「一次発信が**豊富に**存在し回収可能」だが、その一次発信は**ヴィンテージ粒度を持たない**。したがって本ドシエの天井は「造り手・法人・法令・キュヴェは厚く書けるが、2022 と 2024 の分析値は 1 つも書けない」ところにある。**
> ⚠️ **帰属はドメイン文字列ではなくキュヴェ名と住所で確認した** —— 📄 の両ドメインとも `Sancerre` / `Pouilly Fumé` / `Indigène` / `Attitude` / `Métis` / `Chemin de Chavignol` / `18300 Sancerre` を刷り、🏛 `MAISON PASCAL JOLIVET`（SIREN 322994831）の登記住所と一致する。
>
> ---
>
> ### 🔴🔴 ① 本ドシエの中心的な発見 —— **ラベルの瓶詰め表記は「誰が瓶詰めしたか」を決めるが、「ブドウが自社畑か買いブドウか」を決めない**
>
> 🔴 **ラベル実物 4 枚を実体取得して読んだ。Sancerre のベース（Signature）も、区画物（`Le Grand Chemarin`）も、**例外なく** `Maison Pascal Jolivet, Chemin de Chavignol` と刷る。`Mis en bouteille à la propriété` は 1 枚も無い。**
> 🔴 **`Le Grand Chemarin` は 1993 年に取得した最初の自社畑 6 ha に**含まれる**区画である（✅ 造り手自身が `Le Chêne Marchand, le Grand Chemarin et la plante des Prés` と明記）。**すなわち自社畑 100% の区画物ですら `à la propriété` を刷っていない。**
> → 🔴🔴 **本件では、ブリーフィングが想定した「`mis en bouteille à la propriété` vs `mis en bouteille par …` が domaine/négoce を決める」という判別法が**成立しない**。この造り手はレンジ全体を négoce 法人 `MAISON PASCAL JOLIVET`（SAS・NAF `11.02B`）名義で瓶詰めしており、瓶詰め表記は**瓶詰め主体**を正しく示すが、**果実の出所**については何も述べていない。** → §Canonical Conflict ④
> 🏛 **登記と Agence Bio がこれを裏づける —— `MAISON PASCAL JOLIVET` の Agence Bio 登録活動は `Préparation` と `Exportation` のみで、`Production`（生産）は**含まれない**。`Production` を持つのは別法人 `SCEV PASCAL JOLIVET`（NAF `01.21Z`）である。**
>
> ### 🔴 ② 2 本それぞれの domaine / négoce 判定
>
> | OBP 行 | 🔴 判定 | 🔴 決着させた（できなかった）証拠 |
> |---|---|---|
> | 🔴 **`Sancerre` 2024（$125）** | 🔴 **混合。造り手自身が「およそ 80% 自社畑・20% 買いブドウ」と明記している** | ✅ **`Ces 120 hectares représentent désormais environ 80% de la production des vins "Signature", les autres 20% étant achetés auprès de partenaires vignerons fidèles à la maison depuis les années 80.`**<br>🔴 **すなわち「自社畑のワイン」とも「買いブドウのワイン」とも言えない。造り手が比率で答えている**<br>⚠️ **ただしこの 80/20 は `Signature` レンジ**全体**についての記述であり、2024 年産のこのボトル 1 本についての記述ではない** |
> | 🔴 **`Indigène` Pouilly-Fumé 2022（$310）** | 🔴 **自社畑である蓋然性が高い。ただし造り手は「自社畑である」と 1 語も書いていない** | ✅ **キュヴェ頁の terroir は `sable à silex, vieilles vignes. Tracy sur Loire. Coteaux ouest, en face de la Loire.` ＝ 単一コミューンの区画選抜**<br>✅ **沿革頁は `Les premières vignes de Pouilly Fumé furent achetées en 1995, 6.5 hectares à Tracy sur Loire.` ＝ 自社の Pouilly-Fumé 畑はまさに Tracy-sur-Loire にある**<br>🔴 **2 つの ✅ 記述が同一コミューンを指すという**符合**であって、造り手による明示的な帰属ではない。**断定しない** → §Open Questions 2 |
>
> 🔴 **決着させられなかった経路を明示する —— 🏛 TTB COLA は本 run で `publicSearchColasBasic.do` と `viewColaDetails.do?action=publicFormDisplay` の**両アクションとも** challenge を返した（`CDX-46` に従い各 1 回で停止）。**したがってラベル裏の法定瓶詰め表記文字列は取得できていない。*not retrieved* であって *not registered* ではない。** → §Sources
>
> ### 🔴 ③ 法人構造 —— **négoce が本体で、栽培会社は別法人。Champy とは向きが逆である**
>
> 🏛 **同一家族が Sancerre に 9 法人を持つ。中核は 2 つ:**
> 🔴 🏛 **`MAISON PASCAL JOLIVET`（SAS・SIREN `322994831`・NAF `11.02B` 醸造・`date_creation 1981-10-01`・資本 400 775 €・Président = Pascal Jolivet）＝ ラベル・サイト・mentions légales の発行主体**
> 🔴 🏛 **`SCEV PASCAL JOLIVET`（SIREN `380251025`・NAF `01.21Z` ブドウ栽培・`date_creation 1991-01-01`・CHAMPTIN 18300 CREZANCY-EN-SANCERRE）＝ ブドウ生産主体**
> 🔴 **Champy（Batch 23）では négoce SAS が domaine 法人の**唯一の gérant** だったが、本件は違う —— 両者を繋ぐのは第 3 の法人 🏛 `JOLIVET DIFFUSION`（SAS・SIREN `342027737`・NAF `46.17B`）で、これが `SCEV PASCAL JOLIVET` の **`Associé indéfiniment responsable`（無限責任社員）** として登記されている。**支配は「gérant」ではなく「無限責任社員」という形で通っている。** → §Identity
>
> ### 🔴 ④ 有機認証は 2 本のヴィンテージを**別々に**扱わねばならない
>
> 🏛 **Agence Bio（SIRET 照会・陽性対照つき）:**
> 🔴 🏛 **`SCEV PASCAL JOLIVET`（栽培）: `numeroBio 128736` / `datePremierEngagement 2018-06-28` / 活動 `Production` / `dateArret` **なし** / `mixite: "Non"` → **2022 と 2024 の両収穫を覆う**
> 🔴 🏛 **`MAISON PASCAL JOLIVET`（醸造・瓶詰め）: `numeroBio 24888` / `datePremierEngagement 2023-01-24` / 活動 `Préparation` ＋ `Exportation` / `dateArret` **なし** / 🔴 **`mixite: "Oui"`** → 🔴 **2024 収穫は覆うが、**2022 収穫（2022 年 9 月）は覆わない**（認証日が収穫の 4 か月後）**
> 🔴 **したがって「Pascal Jolivet はオーガニック」と一言で言うことはできない。**2022 年の Indigène は、ブドウは認証済み栽培者から来ているが、瓶詰め主体はその時点で有機認証を持っていなかった**。** → §Farming・§Staff Notes ⚠️ ①
> ⚠️ 🔴 **さらに `mixite: "Oui"` は「この négoce は有機と非有機の両方を扱う」という宣言である。法人が認証を持つことは、目の前のボトルが有機であることを意味しない。**
> 🔴 **他の 4 認証（HVE / Terra Vitis / Demeter / Biodyvin）はすべて**陽性対照つきで不在を証明した**（母集団 25 330 行 / 412 軒 / 993 軒 / 198 軒）。加えて 🏢 BIVC 自身の認証フラグが `ab:0 biodynamie:0 hve:0 terravitis:0` であり、**職業間組織のデータが独立に 4 つの null すべてに同意している**。** → §Farming
>
> ### 🔴🔴 ⑤ 機関発行者が、造り手自身と食い違う沿革を公開している
>
> 🏢 **Pouilly の生産者組合（`pouilly-fume.com`）は `L'aventure viticole avait commencé pour son père à Sancerre en 1987 par l'achat de 7 ha de vigne, puis en 1993, à Pouilly, par une association entre Pascal Jolivet et Patrice Moreux` と書く。✅ 造り手自身は「1990 年時点で畑ゼロ／1993 年に Bué で 6 ha／1995 年に Tracy で 6.5 ha を購入」と書く。**年も面積も取得形態も食い違う。**
> 🔴🔴 **ところが組合側には 🏛 登記による独立の裏づけがある —— `MOREUX PATRICE`（1956-08）は実在し、**`SCEV PASCAL JOLIVET` の無限責任社員として現に登記されている**。造り手サイトはこの人物にも 1993 年の提携にも 1 語も触れていない。**組合側のほうが法人構造をよく説明している。**
> 🔴🔴 **さらに組合は `On renonce au négoce.`（ネゴスをやめる）と書くが、✅ 造り手は現在形で `les autres 20% étant achetés auprès de partenaires vignerons` と書く。**本バッチの軸そのものについて、2 つの層が逆を向いている。どちらも解決していない。** → §Farming・§Open Questions 12
>
> ---
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① 🏛 TTB COLA は 2 アクションとも challenge。ラベル裏の法定表記・度数・輸入者名を取得できていない。** → §Sources
> ⚠️ **② ヴィンテージ別データ（度数・収量・収穫日・分析値・テイスティングノート）は ✅ にも 📄 にも 1 つも存在しない。造り手のシートは設計上ヴィンテージ非依存である。近接ヴィンテージで代用していない。**
> ⚠️ **③ ✅ 造り手サイトの英・独・伊版は**機械翻訳**であり誤訳を含む（`négociant éleveur` → `stockbreeder`（畜産業者）、`Blanc Fumé` → `Smoked White`、`Le Chêne Marchand` → `The Merchant Oak`）。**本ドシエは仏語原文を典拠とし、英語版は引用しない。** → §Canonical Conflict ⑤(a)
> ⚠️ **④ 造り手自身のサイト内に**数値の矛盾が 3 件**ある（総面積 120 ha / 145 ha、Indigène の熟成 9 か月 / 12 か月、Blanc Fumé の土壌比率の割り当て）。いずれも**両論を保存**し、どちらかに丸めていない。** → §Open Questions
> ⚠️ **⑤ ドメーヌの Sancerre / Pouilly-Fumé 別の内訳面積は取れていない。✅ が出すのは「Sancerre と Pouilly sur Loire を合わせて 120 ha」「Touraine に 60 ha」だけである。**

---

## Identity

| | |
|---|---|
| **OBP 印字** | 🔍 **`Pascal Jolivet`**（`producer_heading` / `producer_or_brand`、2 行とも）<br>🔍 **行 744: `product_name` = 空文字列 ／ `classification_text: "Sancerre"` ／ `vintage_text: "2024"` ／ `original_raw_line: "2024\t\tSancerre\t\t\t\t\t\t\t\t125"`**<br>🔍 **行 745: `product_name: "Indigène"` ／ `classification_text: "Pouilly-Fumé"` ／ `vintage_text: "2022"` ／ `original_raw_line: "2022\t\t'Indigène,' Pouilly-Fumé\t\t\t\t\t\t310"`** |
| **公式表記** | ✅ **`Maison Pascal Jolivet`**（ラベル実物・サイト見出し `LA MAISON PASCAL JOLIVET`）<br>⚠️ **📄 2013 年のテクニカルシートは自らを `Domaine Pascal Jolivet` と署名していた。**現行は `Maison`**。呼称が変わっている** |
| 🔴 **ラベル実物の文字列**（実体取得・`file` で PNG 検証済み・md5 記録済み） | 🔴 **Sancerre ベース（`signature-sancerre-blanc-nv.png`）: `Pascal Jolivet`（署名体）／ **`SANCERRE`** ／〔水彩画〕／ **`Maison Pascal Jolivet, Chemin de Chavignol`**。**キュヴェ行は空。`Signature` の語はラベルに 1 度も現れない**<br>🔴 **`Indigène`（`pureexpression-indigene.png`）: 金色ラベルに `Pascal Jolivet`（署名体）＋ **`indigène`**（小文字）のみ。**アペラシオン名 `Pouilly-Fumé` も `Maison` 行も表ラベルに無い**<br>🔴 **区画物（`parcellaires-chemarin-nv.png`）: 署名 ／ **`LE GRAND CHEMARIN`**（大字）／〔地籍図に区画形状〕／ **`SANCERRE`** ／ **`Maison Pascal Jolivet, Chemin de Chavignol`**<br>🔴 **→ ラベル書式には**キュヴェ行が設計上存在する**。ベース Sancerre だけがそれを空にしている** |
| 🔴 **法人①（🏛 公的登録）— 醸造・瓶詰め・発行主体** | 🔴 🏛 **`MAISON PASCAL JOLIVET` ／ SAS ／ SIREN `322994831` ／ SIRET(siège) `32299483100020` ／ `nature_juridique 5710`**<br>🏛 **NAF `11.02B`（他のブドウ酒の製造）／ `ROUTE DE CHAVIGNOL LES FRANCHES 18300 SANCERRE` ／ `date_creation 1981-10-01` ／ `date_debut_activite 2008-01-01` ／ `etat_administratif: A` ／ `nombre_etablissements: 2` ／ `tranche_effectif_salarie: 12` ／ `est_bio: true`（`liste_id_bio [24888]`）**<br>🏛 **mentions légales が刷る `capital 400 775,00 €` ／ `RCS de Bourges 322 994 831` ／ `TVA FR95322994831`**<br>🏛 **Président de SAS = `JOLIVET PASCAL`（1957-10）／ CAC titulaire = `FIDAUDIT`（334301488）／ CAC suppléant = `MAGNIEZ JEAN-LOUIS`** |
| 🔴 **法人②（🏛 公的登録）— ブドウ栽培主体** | 🔴 🏛 **`SCEV PASCAL JOLIVET` ／ SIREN `380251025` ／ SIRET(siège) `38025102500025` ／ `nature_juridique 6599`**<br>🏛 **NAF `01.21Z`（ブドウ栽培）／ `CHAMPTIN 18300 CREZANCY-EN-SANCERRE` ／ `date_creation 1991-01-01` ／ `date_debut_activite 2012-12-01` ／ `etat_administratif: A` ／ `nombre_etablissements: 3` ／ `est_bio: true`（`liste_id_bio [128736]`）**<br>🔴 **Gérant = `JOLIVET PASCAL JEAN-PAUL`（1957-10）・`JOLIVET CLÉMENT BENOIT`（1988-06）**<br>🔴 **`Associé indéfiniment responsable` = `JOLIVET JEAN PIERRE`（1959-01）・`RABEREAU (MONTAGU) LAURENCE`（1963-01）・`MOREUX PATRICE`（1956-08）・`OUDIN PHILIPPE`（1961-08）・🔴 **法人 `JOLIVET DIFFUSION`（SIREN 342027737）** |
| 🔴 **同族の他法人（🏛 登録・すべて 18300）** | 🏛 **`JOLIVET DIFFUSION (JD)` ／ 342027737 ／ SAS ／ NAF `46.17B`（飲料仲立業）／ `RTE DE CHAVIGNOL LES FRANCHES` ／ 1987-06-01 ／ Président = Pascal**<br>🏛 **`SARL LES FRANCHES` ／ 348922105 ／ NAF `11.02B` ／ `LES FRANCHES` ／ 1988-11-18 ／ Gérant = Pascal**<br>🏛 **`LE FAIT DE ROY` ／ 818526667 ／ NAF `01.61Z`（栽培支援活動）／ `ROUTE DE CHAVIGNOL` ／ 2016-02-08 ／ Gérant = Pascal ／ `tranche_effectif 11`**<br>🏛 **`GFA LE PRIEURE JOLIVET` ／ 809770571 ／ NAF `68.20B`（農地保有）／ 2015-02-10 ／ Gérant = Pascal、他 Clément・Laure(Malochet)・Marion**<br>🏛 **`JOLIVET IMMOBILIER` ／ 841247927 ／ `nature_juridique 6540` ／ NAF `68.20B` ／ 2018-04-27 ／ Gérant = Pascal、他 Clément・Laure・Marion・`VALENTIN LOUIS JOLIVET`（1997-09）**<br>🔴 **`LAURE JOLIVET` / `SCEV LAURE JOLIVET` ／ 331925818 ／ NAF `01.21Z` ／ `LD CHAMPTIN 18300 CREZANCY-EN-SANCERRE` ／ 1984-12-31 ／ Gérant = Laure(1985-01)・Marion(1986-09) ／ `est_bio: true`（`liste_id_bio [128735]`）／ `JOLIVET DIFFUSION` が `Autre` 資格で参加**<br>⚠️ **`PASCAL JOLIVET HOLDING` ／ 440873685 ／ NAF `74.1J` ／ 2002-02-01 ／ 🔴 `etat_administratif: C`（廃止）** |
| **ドメイン** | ✅ **`pascaljolivet.com`**（現行・RDAP `registration 2016-06-01`）<br>📄 **`pascal-jolivet.com`**（旧・RDAP `registration 1998-10-09` ＝ 🔴 **28 年前**。現在は現行ドメインへ 301）<br>⚠️ **メールは `info@pascal-jolivet.com`（**旧ドメイン**）を現役で使用。mentions légales・ラベル・fiche technique いずれもこの綴りである** |
| **canonical id** | 🔴 **0 件**（§Canonical Conflict） |
| **store 層 shell** | 🔍 **4 shell（`shells.json` の index 435 / 488 / 864 / 896）。🔴 **4 者とも `canonical: {"producer_id": "producer:pascal-jolivet"}` を持つが、その id は canonical に存在しない** → §Canonical Conflict ① |

### 🔴 🏛 9 法人の役割分担 —— **登記だけで読み取れる範囲**

| 法人 | 🏛 SIREN | NAF | 設立 | 読み取れること |
|---|---|---|---|---|
| 🔴 **`MAISON PASCAL JOLIVET`** | **322994831** | 🔴 **11.02B** | **1981-10-01** | 🔴 **醸造・瓶詰め・販売。ラベルと mentions légales の名義人。Agence Bio では `Préparation`＋`Exportation` のみ** |
| 🔴 **`SCEV PASCAL JOLIVET`** | **380251025** | 🔴 **01.21Z** | **1991-01-01** | 🔴 **ブドウ栽培。Agence Bio では `Production`。有機 2018-06-28** |
| **`JOLIVET DIFFUSION`** | **342027737** | **46.17B** | **1987-06-01** | 🔴 **飲料仲立。**SCEV の無限責任社員として両者を繋ぐ結節点** |
| **`SARL LES FRANCHES`** | **348922105** | **11.02B** | **1988-11-18** | ⚠️ **第 2 の醸造法人。役割を述べる一次資料に到達していない** |
| **`LE FAIT DE ROY`** | **818526667** | **01.61Z** | **2016-02-08** | ⚠️ **栽培支援（作業受託）。従業員区分 11。2016 年＝ Dauny 提携開始年と同年** |
| **`GFA LE PRIEURE JOLIVET`** | **809770571** | **68.20B** | **2015-02-10** | **農地保有。子世代 3 名が連名** |
| **`JOLIVET IMMOBILIER`** | **841247927** | **68.20B** | **2018-04-27** | **不動産保有。子世代 4 名（Valentin を含む）が連名** |
| 🔴 **`SCEV LAURE JOLIVET`** | **331925818** | 🔴 **01.21Z** | **1984-12-31** | 🔴 **同じ Champtin にある**別の**ブドウ栽培 SCEV。有機 2018-06-28（Pascal の SCEV と同日）。`JOLIVET DIFFUSION` が参加** |
| **`PASCAL JOLIVET HOLDING`** | **440873685** | **74.1J** | **2002-02-01** | 🔴 **廃止（`etat_administratif: C`）** |

⚠️ 🔴 **ここから先は言えない —— 登記は持分も議決権も公表しない。**「Maison が SCEV を支配している」とは書けない。書けるのは「`JOLIVET DIFFUSION` が SCEV の無限責任社員であり、その JOLIVET DIFFUSION の Président が Pascal Jolivet 本人である」という 2 段の事実だけである。**
⚠️ **`SARL LES FRANCHES`（11.02B・醸造）が現に何を醸造しているかは、どの層からも取れていない。** → §Open Questions 5

### ⚠️ 🔴 同名・近名の別事業者（`CDX-43`）—— **`Jolivet` は姓として全国に散り、しかも「Pouilly」で 2 度衝突する**

🏛 **企業登録の `Jolivet` は `total_results: 4 928`。`Pascal Jolivet` で `144`。`activite_principale=01.21Z`（ブドウ栽培）で `27`。**

| 🏛 SIREN | 名称 | 住所 | 判定 |
|---|---|---|---|
| 🔴 **322994831 / 380251025** | 🔴 **MAISON / SCEV PASCAL JOLIVET** | 🔴 **18300 SANCERRE / CREZANCY-EN-SANCERRE** | 🔴 **本ドシエの対象** |
| 🔴 **331925818** | 🔴 **SCEV LAURE JOLIVET** | 🔴 **LD CHAMPTIN 18300 CREZANCY-EN-SANCERRE** | 🔴 ⚠️ **同じ字（Champtin）にある別法人。有機認証も同日。**家族だが別事業者である** |
| 🔴 **412335812** | 🔴 **FLAVIEN JOLIVET** | 🔴 **58150 POUILLY-SUR-LOIRE** | 🔴 ❌ **Pouilly-Fumé の中心コミューンに実在した同姓栽培者。`etat_administratif: C`（廃止）。**「Pouilly の Jolivet」で検索すると本命より先に出うる** |
| 🔴 **397650516** | 🔴 **JACQUES JOLIVET** | 🔴 **71570 CHAINTRE** | 🔴 ❌ **ブルゴーニュ・マコネの Chaintré ＝ **AOC Pouilly-Fuissé** の中心コミューン。**「Jolivet ＋ Pouilly」で最も危険な誤結合**。canonical が持つ `Pouilly` 7 件はすべて Pouilly-Fuissé である（§Canonical Conflict）** |
| ❌ **798974135** | **EARL DOMAINE JOLIVET** | **07300 SAINT-JEAN-DE-MUZOLS** | ❌ **北ローヌ（Saint-Joseph）の別生産者。**`Domaine Jolivet` という紛らわしい商号** |
| ❌ **451540983** | **SC VIGNOBLES JOLIVET** | **33790 SOUSSAC** | ❌ **ボルドー** |
| ❌ **788817500** | **CHAMPAGNE BRION-JOLIVET** | **51700 DORMANS** | ❌ **シャンパーニュ** |
| ❌ **379145840 / 414457374 / 423203454** | **SCEA JOLIVET / DANIEL JOLIVET / EARL JOLIVET MAINGOT** | **49190 VAL-DU-LAYON** | ❌ **アンジュー（同じロワール川流域だが別産地）** |
| 🔴 **413039348** | 🔴 **`PASCAL JOLIVET`（`BAILLEUR DE BIENS RURAUX JOLIVET PASCAL`）** | 🔴 **`76 COUR DE VILLETROUVEE 49290 CHALONNES-SUR-LOIRE`** | 🔴🔴 ❌ **最も危険な同名 —— **氏名が完全一致する実在の農業者**。🏛 HVE 公式 annuaire にも `JOLIVET PASCAL ; VILLE TROUVEE ; 49290 CHALONNES-SUR-LOIRE ; Grandes cultures ; 13/10/2022` として載る。**2 つの独立した公的登録に同じ人物が現れる**。**「Pascal Jolivet は HVE 認証」と書けば、この穀物農家の認証を借りることになる** |
| ❌ **441087541 / 911589521 / …** | **PASCAL JOLIVET（複数）** | **30210 CABRIERES / 26300 CHATEAUNEUF-SUR-ISERE ほか** | ❌ **まったく同姓同名の非ワイン事業者が全国に多数。`?q=Pascal Jolivet` の 144 件の大半がこれ** |

🔴 **NAF による絞り込みの限界（`CDX-95` の逆向きの確認）:** 🏛 **`?q=Jolivet&activite_principale=11.02B` は 3 件しか返さず、そのうち 2 件（`MAISON PASCAL JOLIVET`・`SARL LES FRANCHES`）が本件である。一方 `01.21Z` の 27 件には `MAISON PASCAL JOLIVET` は**含まれない**。**本件では「NAF で絞る」と、絞る軸によって本体か栽培会社かのどちらかが必ず落ちる。**住所（`18300` ＋ `CHAVIGNOL` / `CHAMPTIN`）で照合した。**

---

## Overview

✅ 🔴 **Pascal Jolivet は、Sancerre（シェール県 18300）に本拠を置く**ネゴシアン起源の家**である。1926 年創業の négoce 会社を出自とし、1987 年に Pascal Jolivet が自らの名を冠したブランドを立ち上げ、**1990 年時点でまだ 1 本のブドウ樹も持っていなかった**。自社畑は 1993 年（Sancerre）と 1995 年（Pouilly-Fumé）から取得が始まる。**

✅ **造り手自身の要点（仏語原文）:**

- ✅ **`La famille Jolivet est entrée dans le monde du vin en 1926, date de la création de la Société de négoce Jolivet et fils`**
- ✅ **`Louis Jolivet et Lucien Jolivet s'étaient jusqu'alors succédés comme chefs de cave du Château de Tracy`**
- ✅ **`En 1987, Pascal alors négociant éleveur crée la marque "Pascal Jolivet".`**
- 🔴 ✅ **`Pascal Jolivet n'ayant toujours pas de vignes en 1990, décide de prendre le contre pied des méthodes d'œnologie moderne de l'époque.`**
- 🔴 ✅ **`Le maison ne cesse alors de s'agrandir et comprend aujourd'hui 120 hectares entre Sancerre et Pouilly sur Loire, 60 hectares en Touraine pour "Attitude".`**
- 🔴 ✅ **`Ces 120 hectares représentent désormais environ 80% de la production des vins "Signature", les autres 20% étant achetés auprès de partenaires vignerons fidèles à la maison depuis les années 80.`**
- ✅ **`Deux cépages, trois terroirs et une vinification exclusivement naturelle.`**

🔴 **本メゾンの核は「ネゴシアンとして始まり、後から畑を買い足していった」という**順序**である。これは自社畑から出発したドメーヌとは逆の来歴であり、卓上での説明の骨格をそのまま決める。**

⚠️ 🔴 **総面積について造り手自身が**同一頁の中で 2 つの数字**を出している —— 上の `120 hectares` と、Dauny 提携の段落の `la responsabilité de la gestion des 145 hectares du domaine`。**どちらかに丸めていない。** → §Open Questions 1

🔍 **THÉSEUS における状態は「canonical には不在、しかし matcher と store には**実体の無い id が書かれている**」である。canonical 928 件に `jolivet` の文字列は 1 度も現れないが、`mapping.json` と `shells.json` は `producer:pascal-jolivet` を参照している。** → §Canonical Conflict ①

---

## History

⚠️ **本節の骨格は ✅ 造り手の沿革頁（仏語原文）と 🏛 登記の設立日で構成した。第三者の歴史記述は採用していない（Wikipedia は開いていない）。**

- ✅ **1926 年 —— `Société de négoce Jolivet et fils` 創業。**✅ **それ以前、Louis Jolivet と Lucien Jolivet は **Château de Tracy** の chef de cave を代々務めていた。**🔴 **Château de Tracy は Tracy-sur-Loire にある Pouilly-Fumé の名門であり、後年ジョリヴェが Pouilly の畑を買う土地と同じコミューンである。**
- ✅ **Louis と Lucien の商いは `faisaient leur sélection, achetaient en gros, mettaient en bouteille et commercialisaient leurs vins` ＝ **選果・バルク購入・瓶詰め・販売**。🔴 **創業時から一貫して négoce である。**
- ✅ **Jacques Jolivet（Lucien の子）が飲料流通業へ拡張。息子 Pascal は 22 歳で **Champagne Pommery** の agent となり、✅ **`qu'il représente toujours aujourd'hui`**（現在も代理を務める）。**
- ✅ **1983 年 —— Jacques が小さな négoce 会社 `Les Grands Vins du Val de Loire` を取得し、25 歳の Pascal に経営を委ねる。**
- ✅ **1987 年 —— Pascal が `Pascal Jolivet` ブランドを創設。**⚠️ **原文は `Pascal alors négociant éleveur`。英語版はこれを `stockbreeder`（畜産業者）と誤訳している。**
- ✅ **1990 年 —— Sancerre に温度管理ステンレスタンクのセラーを建設（`inspirée des installations champenoises`）。**🔴 **この時点でまだ自社畑はゼロ。**✅ **醸造家 Jean Luc Soty を採用し、`vinification naturelle avec les levures 100% indigènes` という方針を立てる。**🔴 **`Indigène` というキュヴェ名の由来はここに遡る。**
- 🔴 ✅ **1993 年 —— Bué-en-Sancerre に最初の自社畑 6 ha を取得。区画は `Le Chêne Marchand, le Grand Chemarin et la plante des Prés`。**✅ **`La Maison Pascal Jolivet est né.`**
- 🔴 ✅ **1995 年 —— Pouilly-Fumé の最初の畑 **6.5 ha を Tracy sur Loire に**取得。**
- ✅ **1995・1996 年 —— `Wine Spectator` が Sancerre Blanc を 2 年連続で年間トップ 100 に選出。**⚠️ **これは第三者媒体の評価であり、造り手が自サイトに掲げているという事実だけが `✅` である。**
- ✅ **2001 年 —— 重力式の新セラーを建設（`depuis l'arrivée des raisins jusqu'à la mise en bouteille`）。**
- ✅ **2013 年 —— 歴代醸造家の退任を受け、イタリア人醸造家 **Valentina Buoso** を採用。✅ **`qui à la particularité d'avoir effectué des recherches sur les levures indigènes`**。初年度から担当。**
- 🔴 ✅ **2016 年 —— **Dauny 家**との提携を開始。✅ **`la famille Dauny, avant-gardiste de l'agriculture biologique à Sancerre en 1966`**。✅ **`confie à Benoit Dauny la responsabilité de la gestion des 145 hectares du domaine qui produiront désormais des raisins issus de l'agriculture biologique`**。🔴 **これが有機転換の起点である。**
- 🏛 **2018-06-28 —— `SCEV PASCAL JOLIVET` と `SCEV LAURE JOLIVET` が**同日に** Agence Bio 登録（`Bureau Veritas` / `FR-BIO-10`）。**
- 🔴 🏛 **2023-01-24 —— `MAISON PASCAL JOLIVET` が Agence Bio 登録（`Préparation`＋`Exportation`）。**🔴 **栽培側から 4 年半遅れている。**

🏛 **登記側の年表（造り手の語りと突き合わせる）:** **1981-10-01 `MAISON PASCAL JOLIVET`（＝ 造り手が語る 1983 年の会社取得・1987 年のブランド創設より**前**）／ 1984-12-31 `SCEV LAURE JOLIVET` ／ 1987-06-01 `JOLIVET DIFFUSION` ／ 1988-11-18 `SARL LES FRANCHES` ／ 1991-01-01 `SCEV PASCAL JOLIVET` ／ 2002-02-01 `PASCAL JOLIVET HOLDING`（後に廃止）／ 2015-02-10 `GFA LE PRIEURE JOLIVET` ／ 2016-02-08 `LE FAIT DE ROY` ／ 2018-04-27 `JOLIVET IMMOBILIER`**

⚠️ 🔴 **「創業年」を 1 つに決められない。✅ 造り手が押すのは **1926**（négoce 家業）と **1987**（ブランド）であり、🏛 登記上の `MAISON PASCAL JOLIVET` は **1981-10-01** である。🔴 **3 つの年が並立する。どれか 1 つを「創業年」として断定しない。** → §Staff Notes ⚠️ ③

---

## Location

🔴 **本ドシエは AOC を 2 つ跨ぐ。両者はロワール川の**対岸**にあり、県も違い、cahier des charges も別である。混ぜないために表を分ける。**

### 🏛 2 つの CDC —— **取得と検分の記録（`D-2026-08-08-03` / `CDX-92`）**

| AOC | 採用ファイル | md5 | 頁 | homologation | 🔴 本文で AOC 名を確認したか |
|---|---|---|---|---|---|
| 🔴 **Sancerre** | **`cdc_sancerre.pdf`**（BO-AGRI `c5b06e73-…`）／ 75 032 B | **`2086e4ac2331bbbcbe461eb200baf1f1`** | **11**（フッタ 1→11、リセット無し） | 🔴 **`décret n° 2011-1021 du 25 août 2011, JORF du 27 août 2011`** | 🔴 **確認済み。Chapitre I の見出しで判定。**⚠️ **本文中に `Pouilly-sur-Loire` が 1 回・`Menetou` が 2 回出るが、いずれも「近接地域」リストの中である（名前頻度で判定していたら誤る）** |
| 🔴 **Pouilly-Fumé（2022 収穫用）** | **`cdc_pouilly_fume_2022.pdf`**（`c8e782e2-…`）／ 436 637 B | **`50086d4835ccda1550c348e873840f31`** | **11** | 🔴 **`arrêté du 2 septembre 2022, JORF du 13 septembre 2022`** | 🔴 **確認済み** |
| 🔴 **Pouilly-Fumé（2024 収穫用）** | **`cdc_pouilly_fume_2023.pdf`**（`e65a8b82-…`）／ 443 972 B | **`3f9c56417551687ccfc64be97f6bb98c`** | **12** | 🔴 **`arrêté du 14 juin 2023, JORF du 20 juin 2023`** | 🔴 **確認済み** |
| ⚠️ **Pouilly-Fumé（現行・両収穫より後）** | **`cdc_pouilly_fume_2024.pdf`**（`78d2537d-…`）／ 285 481 B | **`71ff6a51e9d90ce51d5521a52e53fdd2`** | **11** | ⚠️ **`arrêté du 13 décembre 2024, JORF du 18 décembre 2024`** | 🔴 **確認済み。**2024 年 9 月の収穫より後に公布されている。このボトルの規定として引用してはならない** |

🔴🔴 **`D-2026-08-08-03` の要求が本件で 2 度効いた:**
🔴 **(a) **Pouilly-Fumé の CDC は 2 AOC のバンドルである。** 表題は `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « POUILLY-FUMÉ » OU « BLANC FUMÉ DE POUILLY » ET DE L'APPELLATION D'ORIGINE CONTRÔLÉE « POUILLY-SUR-LOIRE »`。🔴 **文書内の名前出現数は `Pouilly-sur-Loire` 17 回 > `Pouilly-Fumé` 14 回 > `Blanc Fumé` 10 回 ＝ **目的の AOC は最頻ではない**。フッタは 1→11 でリセットしないので、バンドルであることはフッタからも判らない。**判定できたのは Chapitre I の見出しだけ**である。**
🔴 **(b) **decoy を 4 本掴んだ。** 最も危険だったのは `decoy_saumur.pdf`（`Cahier des charges de l'appellation d'origine contrôlée « SAUMUR », homologué par arrêté du 12 janvier 2024`、22 頁、md5 `fb5a4ddc696e66a902e8baaf1d10d422`）—— **同じロワール地方の AOC で、しかも 2024 年という尤もらしい日付を持つ**。`file`・頁数・日付のいずれでも弾けない。他に `decoy_bordeaux_superieur.pdf`（49 頁）と、**そもそもワイン文書ですらない**農業保険の `cahier des charges` 2 本（130 頁・159 頁）。 → §Canonical Conflict ⑤(b)

### 🏛 AOC Sancerre —— このボトル（2024）に効く規定

| 項目 | 🏛 CDC 原文 |
|---|---|
| **初回承認** | **`initialement reconnue par le décret du 14 novembre 1936`** |
| **色・タイプ** | **`réservée aux vins tranquilles blancs, rouges et rosés`** |
| 🔴 **補足地理呼称** | 🔴 **`peut être complété par la dénomination géographique complémentaire « Val de Loire »`**（＝ **「特に定めなし」ではない。Val de Loire の付記が認められている**） |
| 🔴 **コミューン（14・全列挙）** | 🔴 **`Bannay, Bué, Crézancy-en-Sancerre, Menetou-Râtel, Ménétréol-sous-Sancerre, Montigny, Saint-Satur, Sainte-Gemme-en-Sancerrois, Sancerre, Sury-en-Vaux, Thauvenay, Veaugues, Verdigny, Vinon`**（シェール県） |
| **区画界定** | **`comité national … 1er, 2 et 3 juin 1983 et des 29 et 30 août 1990`** |
| 🔴 **品種** | 🔴 **`Les vins blancs sont issus du seul cépage sauvignon B.`**（赤・ロゼは `pinot noir N` のみ） |
| **植栽密度** | **`densité minimale à la plantation de 6100 pieds à l'hectare`／畝間 ≤1,30 m／株間 0,80–1,25 m** |
| **剪定** | **Guyot simple（最大 10 yeux francs）／ Guyot double（最大 12）／ cordon de Royat（最大 14）** |
| **仕立て** | 🔴 **`Le palissage est obligatoire.`** |
| **最大負荷** | **白 `10500 kg/ha`／赤・ロゼ `9500 kg/ha`** |
| **灌漑** | 🔴 **`L'irrigation est interdite.`** |
| 🔴 **収穫** | 🔴 **`Les vins proviennent de raisins récoltés à bonne maturité.` ——** これだけである。**手摘みの要件は無く、機械収穫の禁止も無い**（`manuelle` / `machine` / `mécani` の語は全文に 1 度も現れない） |
| **最低糖度／最低自然アルコール** | **白 `170 g/l` ／ `10,5 %`** |
| **収量** | **白 `65 hl/ha`／`rendement butoir 75 hl/ha`** |
| **禁止** | **`L'utilisation de morceaux de bois est interdite`／`L'utilisation des pressoirs continus est interdite`／補糖後の総アルコール `≤13 %`／`Le matériel de vinification est exempt de fer apparent`** |
| **流通開始** | **白・ロゼは `à partir du 1er décembre de l'année de récolte`** |
| 🔴 **表示（XII 章）** | 🔴 **`peut préciser le nom d'une unité géographique plus petite, sous réserve : - qu'il s'agisse d'un lieu-dit cadastré ; - que celui-ci figure sur la déclaration de récolte.`** |
| 🔴 **瓶詰め場所** | 🔴 ****規定なし**。CDC はアペラシオン域内での瓶詰めを要求していない** |

### 🏛 AOC Pouilly-Fumé —— このボトル（2022）に効く規定

| 項目 | 🏛 CDC 原文（2022 年版） |
|---|---|
| 🔴 **名称と同義語** | 🔴 **`« Pouilly-Fumé » ou « Blanc Fumé de Pouilly »`** ——**`ou` で結ばれた完全な代替名**であり、付記表示ではない |
| **初回承認** | **`initialement reconnues par le décret du 31 juillet 1937`** |
| **色・タイプ** | **`réservée aux vins tranquilles blancs`** |
| 🔴 **コミューン（7・全列挙）** | 🔴 **`Garchy, Mesves-sur-Loire, Pouilly-sur-Loire, Saint-Andelain, Saint-Laurent-l'Abbaye, Saint-Martin-sur-Nohain, Tracy-sur-Loire`**（ニエーヴル県）<br>🔴 **`Indigène` の畑がある `Tracy-sur-Loire` はこの 7 つの 1 つである** |
| **区画界定** | **`comité national … 28 et 29 mai 1986`** |
| 🔴 **品種** | 🔴 **`sauvignon B.`**（対して **`Pouilly-sur-Loire` は `chasselas B`** ＝ 同一文書内の別 AOC。混同禁止） |
| **植栽密度** | **`6000 pieds à l'hectare`／畝間 ≤1,30 m／株間 0,80–1,20 m** |
| **剪定** | 🔴 **sauvignon B は Guyot simple（最大 10 yeux francs）または cordon de Royat（最大 14）のみ。**Sancerre と違い Guyot double は最終形として認められない** |
| **最大負荷** | **`10500 kg/ha`** |
| 🔴 **除草・被覆** | 🔴 **`L'enherbement permanent du contour des parcelles … est obligatoire.`／`Le désherbage chimique de la parcelle est interdit sur un minimum de 25% de l'interrang.`／véraison から翌年 2 月 1 日まで化学除草禁止** |
| 🔴 **収穫** | 🔴 **Sancerre と同文。`récoltés à bonne maturité` のみ。**手摘み要件なし・機械収穫の禁止なし** |
| **最低糖度／最低自然アルコール** | **`170 g/l` ／ `10,50 %`** |
| **収量** | **`65 hl/ha`／`rendement butoir 75 hl/ha`** |
| **分析値上限** | **残糖 `≤4 g/l`／揮発酸 `≤14,5 meq/l`／🔴 **総 SO2 `≤150 mg/l`** |
| **禁止** | **`L'utilisation de morceaux de bois est interdite`／`pressoirs continus`／`pressoirs horizontaux à plateaux munis de chaînes et de cercles`／`bennes à vendange autovidantes munies de pompe à palettes centrifuge`／補糖後 `≤13 %`** |
| 🔴 **熟成義務** | 🔴 ⚠️ **2022 年版には**無い**。`Les vins font l'objet d'un élevage sur lies fines au moins jusqu'au 1er janvier de l'année qui suit celle de la récolte.` は **2023 年版で新設**された（＝ 2024 収穫には効くが、**2022 収穫には効かない**） |
| 🔴 **流通開始** | 🔴 **2022 年版は `article D. 645-17` 参照のみ。**`à partir du 15 janvier` の固定日は 2023 年版で新設**（2024 収穫にのみ効く） |
| 🔴 **表示（XII 章）** | 🔴 **Sancerre と同文（`lieu-dit cadastré` ＋ `déclaration de récolte` の 2 条件）** |
| 🔴 **瓶詰め場所** | 🔴 ****規定なし**** |

🔴🔴 **ここが本ドシエで最も実務的に重要な法令上の差である —— 「Pouilly-Fumé は澱の上で熟成させる決まり」は **2024 年産には正しく、2022 年産には誤り**である。目の前の `Indigène` は 2022 年産なので、**法令上の熟成義務は無かった**。**造り手が 9 か月澱上熟成させているのは、この年については法令ではなく自らの選択である。** → §Staff Notes 芯②

🔴 **もう 1 つ実務的に効く差 —— 両 AOC とも**手摘みは法令要件ではない**。造り手の fiche technique が刷る `Vendange manuelle` は、Côte-Rôtie のような「全員に課された下限」ではなく、**この造り手の選択**である。安心して差別化として語ってよい。**（Jamet の事例と逆であることに注意。）

⚠️ 🔴 **2 つの AOC は互いの「近接地域」に相互に入っている** —— Sancerre の近接地域に `Pouilly-sur-Loire` と `Tracy-sur-Loire` が、Pouilly-Fumé の近接地域に `Sancerre`・`Bué`・`Crézancy-en-Sancerre`・`Verdigny`・`Saint-Satur`・`Sainte-Gemme-en-Sancerrois` が入る。
🔴🔴 **これは検索上の罠であると同時に、本件では**実務上決定的**である —— 🔴 **Maison Pascal Jolivet の醸造所（`Chemin de Chavignol, 18300 Sancerre`）は AOC Pouilly-Fumé の「近接地域」に含まれる。したがって Tracy-sur-Loire のブドウを Sancerre で醸造・熟成し、Pouilly-Fumé として瓶詰めすることが CDC 上まったく適法である。**「Sancerre の蔵で造られた Pouilly-Fumé」は違反ではない。**
⚠️ **ただし 2022 年版 CDC では `élevage`（熟成）が aire の要件に含まれていなかった（`La récolte des raisins, la vinification et l'élaboration`）。`élevage` が明記されたのは 2023 年版からである。**

### 🏢 BIVC が公表する 2 つの AOC の規模（`campagne 2024-2025`・**moyenne quinquennale**）

🏢 **出典 = Bureau Interprofessionnel des Vins du Centre-Loire の公式データシート 2 本（PDF 実体取得・`pdftotext -layout` で抽出）。**⚠️ **BIVC の所在は `9 route de Chavignol, F-18300 Sancerre` ＝ Maison Pascal Jolivet と同じ通りである。**

| 項目 | 🏢 **AOC Sancerre** | 🏢 **AOC Pouilly-Fumé / Pouilly-sur-Loire** |
|---|---|---|
| **作付面積** | **`3 053 ha`** | **`1 424 ha`**（Pouilly-Fumé `1 400` ＋ Pouilly-sur-Loire `24`） |
| 🔴 **生産者数** | 🔴 **`300 vignerons`** | 🔴 **`131 vignerons`** |
| **生産量** | **`163 504 hl`**（年 2 180 万本） | **`76 219 hl`**（年 980 万本） |
| **品種構成** | **Sauvignon blanc 80% / Pinot noir 20%** | **Sauvignon blanc 98% / Chasselas 2%** |
| **色構成** | **白 84% / 赤 10% / ロゼ 6%** | **白 100%** |
| **AOC 認定** | **1936（白）／ 1959（赤・ロゼ）** | **1937** |
| **コミューン** | **14 ＋ 3 hameaux（`Amigny, Chavignol, Maimbray`）** | **7** |
| **輸出比率** | 🔴 **71%**（142 か国。米 51.4% / 英 10.9% / 加 6.1%） | **46%**（126 か国。英 21.6% / 白 18.3% / 米 13.9%） |
| 🔴 **環境認証の被覆** | 🔴 **面積の 55% が何らかの取組。**HVE 29% / bio・biodynamie・転換中 33% / Terra Vitis 3%** | 🔴 **56%。HVE 40% / bio 等 24% / Terra Vitis 6%** |

🔴 **Sancerre の 3 つの土壌型（🏢 BIVC 公式の記述と比率）:**
- 🏢 **`Les terres blanches` — 40% — `sols argilo-calcaires issus de marnes kimméridgiennes. Ils sont situés sur les collines les plus à l'ouest du Sancerrois.`**
- 🏢 **`Les caillottes` — 45% — `sols crayeux, jaunes et tendres ou blancs et compacts, issus de calcaires oxfordiens.`**
- 🏢 **`Les terres argilo-silicieuses (silex)` — 15% — `composés de silex, d'argiles et de conglomérats siliceux, ces sols bordent la Loire et forment les collines situées à l'est du Sancerrois.`**

🔴 **Pouilly の 4 つの土壌型（🏢 BIVC 公式）:**
- 🏢 **`Calcaires de Villiers` — `dépôts sédimentaires calcaires qui bordent la partie est du vignoble (localement appelés « caillottes »)`**
- 🏢 **`Marnes à petites huîtres` — `sols argilo-calcaires qui couvrent la plus grande partie du vignoble (localement appelés « terres blanches »)`**
- 🏢 **`Calcaires du Barrois` — `cailloux de calcaire généralement plus gros que ceux des calcaires de Villiers… sur la bordure ouest de l'aire AOC`**
- 🔴 🏢 **`Argile à silex` — `occupent les points hauts de la butte de Saint-Andelain, de Saint Laurent et les coteaux de Tracy.`**

🔴🔴 **最後の 1 行が `Indigène` に直接効く** —— ✅ 造り手は Indigène の畑を `sable à silex … Tracy sur Loire. Coteaux ouest` と書き、🏢 BIVC は `Argile à silex` が `les coteaux de Tracy` を占めると書く。**造り手の記述と機関の土壌図が同じ場所を指している。**
⚠️ **ただし造り手は `sable à silex`（シレックス混じりの**砂**）、BIVC は `Argile à silex`（シレックス混じりの**粘土**）と書いており、母材の呼び方が違う。**同一視しない。**
⚠️ 🔴 **`caillottes` と `terres blanches` の語が 2 つの AOC で**入れ替わって**使われている点に注意 —— Sancerre では `terres blanches` = キンメリジャン泥灰土、`caillottes` = オックスフォーディアン石灰岩。Pouilly では `caillottes` が `Calcaires de Villiers` の**現地呼称**、`terres blanches` が `Marnes à petites huîtres` の現地呼称である。🔴 **Jolivet は両 AOC に `Les Caillottes`（Sancerre）と `Terres Blanches`（Pouilly-Fumé）という**別々のキュヴェ**を持つので、この取り違えは現実に起こりうる。** → §Staff Notes ⚠️ ⑤

---

## Farming

### 🔴 🏛 Agence Bio —— **2 つの法人に 2 つの異なる認証日。ヴィンテージごとに答えが変わる**

🏛 **`https://opendata.agencebio.org/api/gouv/operateurs/?siret=<SIRET>` を 7 SIRET で引いた（`CDX-85` に従い名前ではなく SIRET で照会）。**

| SIRET | 法人 | `nbTotal` | numeroBio | `datePremierEngagement` | 活動 | `dateArret` | `mixite` |
|---|---|---|---|---|---|---|---|
| 🔴 **38025102500025** | 🔴 **SCEV PASCAL JOLIVET** | **1** | **128736** | 🔴 **2018-06-28** | 🔴 **`Production`** | 🔴 **なし** | **`Non`** |
| 🔴 **32299483100020** | 🔴 **MAISON PASCAL JOLIVET** | **1** | **24888** | 🔴 **2023-01-24** | 🔴 **`Préparation` / `Exportation`** | 🔴 **なし** | 🔴 **`Oui`** |
| **33192581800014** | **SCEV LAURE JOLIVET** | **1** | **128735** | **2018-06-28** | **`Production`** | **なし** | **`Non`** |
| **34892210500013** | **SARL LES FRANCHES** | 🔴 **0** | — | — | — | — | — |
| **34202773700028** | **JOLIVET DIFFUSION** | 🔴 **0** | — | — | — | — | — |
| **81852666700014** | **LE FAIT DE ROY** | 🔴 **0** | — | — | — | — | — |
| **80977057100010** | **GFA LE PRIEURE JOLIVET** | 🔴 **0** | — | — | — | — | — |

🔴 **陽性対照: 同 API を `?siret=47120450300018` で引いて `nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC` を得た。**経路は生きている。上の 4 件の `0` は本物の不在である。**
🏛 **企業登録側とも整合する —— `est_bio` は `MAISON`・`SCEV PASCAL`・`SCEV LAURE` の 3 者のみ `true`、他は `false`。`liste_id_bio` も一致する（24888 / 128736 / 128735）。**

🔴 **認証の詳細（原文フィールド）:**
🏛 **`SCEV PASCAL JOLIVET`: `certificats: [{numeroControleEu: "FR-BIO-10", organisme: "Bureau Veritas Certification France", etatCertification: "ENGAGEE", dateSuspension: null, dateArret: null, dateEngagement: "2018-06-28"}]` ／ `productions: [{code: "01.21.12", nom: "Raisin de cuve", etatProductions: [{etatProduction: "AB", anneeReferenceControle: 2025}]}]`**
🏛 **`MAISON PASCAL JOLIVET`: 同 `FR-BIO-10` / `Bureau Veritas` / `ENGAGEE` / `dateEngagement: "2023-01-24"` ／ `productions: [{code: "11.02", nom: "Vins de raisin", etatProductions: [{etatProduction: "AB", anneeReferenceControle: 2026}]}]` ／ `categories: [{nom: "Grossistes"}]`**

🔴🔴 **したがって `CDX-76` 型の「窓」を明示する:**

| | 🔴 **2022 年収穫（Indigène）** | 🔴 **2024 年収穫（Sancerre）** |
|---|---|---|
| **栽培（SCEV・2018-06-28〜）** | 🔴 ✅ **覆う** | 🔴 ✅ **覆う** |
| **醸造・瓶詰め（Maison・2023-01-24〜）** | 🔴 ❌ **覆わない**（収穫は 2022 年 9 月頃＝認証の約 4 か月前） | 🔴 ✅ **覆う** |

🔴 **`ARRETEE` / `dateArret` は 3 法人とも **null**。すなわち Batch 22・23 が遭遇した「開始日と停止日の両方があって、どちらの主張も偽になる」型ではない。ここは**開始日だけ**の素直な形である。ただし**開始日が 2 つある**ので、結論はヴィンテージ依存になる。**
⚠️ 🔴 **`mixite: "Oui"`（Maison 側）は「この事業者は有機と非有機を併せて扱う」という宣言である。**法人が認証を持つことは、目の前のボトルが有機であることを意味しない。** → §Staff Notes ⚠️ ①

### ✅ 造り手自身の栽培・思想の言明

✅ **`Dans sa logique de rechercher et de l'authentique, Pascal démarre en 2016 un partenariat avec la famille Dauny, avant-gardiste de l'agriculture biologique à Sancerre en 1966.`**
✅ **`Pascal mise cette fois sur 50 ans d'expérience et confie à Benoit Dauny la responsabilité de la gestion des 145 hectares du domaine qui produiront désormais des raisins issus de l'agriculture biologique.`**
⚠️ 🔴 **`Pascal crée une "bio vinification"` —— この `bio vinification` は文脈上「自然な醸造」の意味の造語であり、**有機認証（agriculture biologique）とは別物**である。同じ `bio` の語が同一頁で 2 つの意味に使われている。** → §Staff Notes ⚠️ ①
✅ **`après un débourbage très léger, la fermentation des jus est conduite avec les levures indigènes, l'élevage "sur lies" joue un rôle fondamental sur la concentration et la complexité de nos vins. Le procédé est extrêmement naturel et les très longues fermentations permettent de nourrir, de stabiliser durablement les vins en utilisant des doses de souffre très réduites.`**

🔴 **✅ 造り手が栽培について書いているのは実質これだけである。耕起・被覆作物・処理内容・樹齢（`vieilles vignes` の語のみ）の具体は 1 つも公開されていない。**

### 🏛 法令側の下限との切り分け

🔴 **Jamet の事例と逆に、本件では**造り手の実践の多くが法令要件ではない**。区別を明示する:**

| 実践 | 🔴 法令要件か |
|---|---|
| 🔴 **手摘み（`Vendange manuelle`）** | 🔴 **要件では**ない**。両 CDC とも収穫方法を規定していない → **造り手の選択として語ってよい** |
| 🔴 **全房プレス（`pressurage en grappe entière`）** | 🔴 **要件では**ない** → **語ってよい** |
| 🔴 **野生酵母（`levures indigènes`）** | 🔴 **要件では**ない** → **語ってよい** |
| 🔴 **無清澄・無濾過（`ni coller ni filtrer`）** | 🔴 **要件では**ない** → **語ってよい** |
| ⚠️ **澱上熟成（`élevage sur lies fines`）** | ⚠️ **Pouilly-Fumé では **2023 年版 CDC 以降**は要件（2024 収穫〜）。**2022 収穫では要件ではない**。Sancerre では要件ではない |
| ❌ **木片不使用** | ❌ **両 CDC が全生産者に課す禁止事項。美点として語らない** |
| ❌ **連続式圧搾機不使用** | ❌ **同上** |
| ❌ **垣根仕立て（palissage）** | ❌ **Sancerre では `obligatoire`。美点として語らない** |

### 🔴 🏛🏢 他の 4 認証 —— **すべて陽性対照つきで不在を証明した。しかも 5 つ目の独立な裏づけが取れた**

| 認証 | 母集団（実測） | Jolivet | 🔴 陽性対照（＝ 経路が生きている証明） |
|---|---|---|---|
| 🔴 🏛 **HVE 公式 annuaire** | 🔴 **`csv.reader`（latin-1・`;`）で **25 330 行**（ヘッダ 1 ＋ データ 25 329）**<br>⚠️ **素朴な `splitlines()` は 25 446 を返す。差 116 は引用符内の裸 LF の数と一致** | 🔴 **不在。CP 18300 の 51 行に Jolivet は 0 件** | 🔴 **CHÂTEAU（アクセント付）923 行 vs CHATEAU 763 行 ＝ latin-1 デコード成功**<br>🔴 **SANCERRE 9・CREZANCY-EN-SANCERRE 6・POUILLY-SUR-LOIRE 9・SAINT-ANDELAIN 9・TRACY-SUR-LOIRE 4 行。**対象コミューンは現に埋まっている** |
| 🔴 🏢 **Terra Vitis** | 🔴 **`terravitis.com/nos-vins/` の Leaflet ペイロードを全列挙 ＝ **412 domaines**（うち Loire 98）** | 🔴 **0 件** | 🔴 **`Domaine La Croix Saint Laurent`（18300 BUÉ）・`Domaine Philippe Raimbault`（18300 SURY-EN-VAUX）・`Domaine des Fines Caillottes`（58150 POUILLY-SUR-LOIRE）が現に載る** |
| 🔴 🏢 **Demeter France** | 🔴 **`demeter.fr/adherents-sitemap.xml` を全列挙 ＝ **993 adhérent URL**** | 🔴 **0 件**（`joliv` / `champtin` / `crezancy` / `chavignol` / `sancerre` / `pouilly` すべて 0） | 🔴 **`sas-domaine-fouassier`（`180 Avenue De Verdun / 18300 SANCERRE`）と `e-i-planchon-matthias` が現に載る。**slug は法人名基準（`sas-` / `scev-` / `earl-`）なので `SCEV PASCAL JOLIVET` があれば必ず掛かる** |
| 🔴 🏢 **Biodyvin** | 🔴 **`liste-des-membres` 224 行 ＋ `nos-adhérents` 198 カードを全列挙（Loire 46）** | 🔴 **0 件** | 🔴 **Sancerre 6 軒（`Vacheron` 2004・`Alphonse Mellot` 2006・`Fouassier` 2009・`Claude Riffault` 2018・`François Crochet` 2020・`Matthias Planchon` 2021）＋ Pouilly 2 軒（`Jonathan Didier Pabiot` 2019・`Domaine du Bouchot` 2021）。**8 軒とも `Adhérent depuis` が埋まっている** |

⚠️ 🔴 **Batch 23 が観測した「Biodyvin が label / entry-date を空欄のまま会員を載せる」現象は**本 run でも再現した** —— 198 カード中 20 件が不完全（13 件が `Adhérent depuis` を欠く）。**ただし本件では moot である** —— Jolivet はそもそも 2 頁のどちらにも行が無い。⚠️ **また `liste-des-membres` 表は 4 列（`Nom / Code Postal / Ville / Région`）しか持たず、**label 欄も入会年欄もそもそも存在しない**。頁によってスキーマが違うので、「空欄」を判定する前にどちらの頁を見ているかを確認する必要がある。**

⚠️ 🔴 **HVE の不在には 1 つ留保がある** —— データセット自身の説明が **`qui ont accepté de figurer sur cet annuaire`**（この名簿に載ることに同意した経営体のみ）と述べている。**すなわち HVE annuaire は opt-out 可能であり、厳密には「未掲載」を証明するのであって「未認証」を証明しない。** → 🔴 **ただし下記 🏢 BIVC の独立データがこれを補強する。**

### 🔴🔴 🏢 BIVC による**第 5 の独立裏づけ** —— 4 つの null が機関側データと一致した

🏢 **`vins-centre-loire.com` の生産者ディレクトリ（426 マーカーを全列挙）は、各生産者に 4 つの認証フラグを持つ。Pascal Jolivet のレコードは:**
🔴 🏢 **`ab:0  biodynamie:0  hve:0  terravitis:0`**

🔴 **これが「空欄」ではなく「埋まったゼロ」であることを、母集団で確認した —— 同じ 426 件のうち `hve:1` が **129 件**、`ab:1` が **60 件**、`terravitis:1` が **17 件**、`biodynamie:1` が **16 件**ある。**しかもその内訳が上表と一致する**（`Domaine Chavet`・`Château de Menetou-Salon` が `terravitis:1`／`Alexandre Bain`・`Domaine du Bouchot`・`Jonathan Didier Pabiot` が `biodynamie:1`）。**
→ 🔴🔴 **すなわち職業間組織自身のデータが、独立に 4 つの不在すべてに同意している。`CDX-86` / Biodyvin 型の「空欄を不在と誤読する」罠の**逆**であり、このフィールドは現に生きている。**

⚠️ 🔴 **ただし 1 点、機関側で説明のつかない不一致がある** —— 🏢 **BIVC のフラグは `ab:0` だが、🏢 Pouilly の生産者組合は同じ生産者について `27 ha en bio` と書いている**。🏛 Agence Bio は SCEV に有機登録を認めている（2018-06-28）。**3 者が食い違っている。** → 下記「🏢 機関発行者どうしの矛盾」

🔴 **母集団による較正 —— 🏢 BIVC の公式統計によれば AOC Sancerre で HVE は作付面積の **29%**、Terra Vitis は **3%** にすぎない。**Jolivet が HVE と Terra Vitis に無いことは統計的にまったく異常ではない。**「無いこと」を欠点として語らないこと。**

### 🔴🔴 🏢 機関発行者どうしの矛盾 —— **記録し、解決しない**

🔴 **🏢 Pouilly の生産者組合（`Syndicat Viticole de l'Aire AOC de Pouilly`、`pouilly-fume.com/vignobles/jolivet-pascal/`）が、造り手自身の沿革と**3 点で食い違う**記述を公開している。原文:**

🏢 **`Clément Jolivet, arrive sur le domaine en 2016. L'aventure viticole avait commencé pour son père à Sancerre en 1987 par l'achat de 7 ha de vigne, puis en 1993, à Pouilly, par une association entre Pascal Jolivet et Patrice Moreux. Clément gère aujourd'hui la production-vinification : 27 ha en bio. Le domaine est présent dans 90 pays. On renonce au négoce. Une stratégie : on produit maison pour confirmer la qualité.`**

| 論点 | ✅ 造り手（`pascaljolivet.com`） | 🏢 Pouilly 生産者組合 |
|---|---|---|
| 🔴 **Sancerre の最初の畑** | ✅ **1993 年・6 ha・Bué**（`n'ayant toujours pas de vignes en 1990`） | 🔴 **1987 年・7 ha** |
| 🔴 **Pouilly の最初の畑** | ✅ **1995 年・6.5 ha・Tracy sur Loire（購入）** | 🔴 **1993 年・`une association entre Pascal Jolivet et Patrice Moreux`（提携）** |
| 🔴 **négoce の現況** | ✅ **`les autres 20% étant achetés auprès de partenaires vignerons`**（＝ 現に買っている） | 🔴 **`On renonce au négoce.`**（＝ ネゴスをやめる） |
| ⚠️ **面積** | ✅ **120 ha（Sancerre＋Pouilly）／ 145 ha（domaine）** | ⚠️ **`27 ha en bio`**（Clément が管理する範囲。Pouilly 分のみを指す可能性が高いが、明示されていない） |

🔴🔴 **ただし組合側の記述には、🏛 登記による**強力な独立裏づけが 1 つ**ある —— `Patrice Moreux` は実在し、しかも 🏛 **`SCEV PASCAL JOLIVET` の `Associé indéfiniment responsable`（無限責任社員）として現に登記されている**（`MOREUX PATRICE`、1956-08）。**
→ 🔴 **すなわち「1993 年に Pouilly で Patrice Moreux と組んだ」という組合の記述は、**登記上の社員構成と符合する**。造り手サイトはこの人物にも提携にも 1 語も触れていない。**組合側のほうが法人構造をよく説明している。**
⚠️ 🔴 **とはいえ年（1987 / 1993 vs 1993 / 1995）と négoce の現況については、**どちらが正しいかを決める資料に到達していない**。両論を保存する。組合の頁は日付を持たない著者記述である。** → §Open Questions 12
🔴 **`27 ha en bio` を「認証」として昇格させてはならない** —— 🏢 BIVC の `ab:0` と矛盾し、🏛 Agence Bio の登録は法人単位で面積を持たない。**これは組合が公開した主張であり、認証記録ではない。** → §Staff Notes ⚠️ ①

### 🔴 🏢 3 つのディレクトリでの掲載状況 —— **「どういう名簿か」を先に判定した**

| ディレクトリ | 🔴 名簿の種類（判定と根拠） | Jolivet |
|---|---|---|
| 🔴 🏢 **BIVC `vins-centre-loire.com`**（426 マーカー） | 🔴 **(iii) 寄りの混成。**H1 は `Caves et bonnes adresses`、ナビは `Oenotourisme` 配下、ホテル 50・レストラン 14 を同一データに混ぜる。**ただし meta description は `Carte et liste des producteurs des vins du Centre-Loire` で、397 domaines は 9 AOC 約 875 生産者に対し広い被覆**。**登録事業者名簿ではない** | 🔴 **掲載あり**（marker id 319・`domaine pascal jolivet`・`Route de Chavignol, 18300 Sancerre`・appellation `Sancerre` ＋ `Pouilly Fumé & Pouilly sur Loire`） |
| 🔴 🏢 **Union Viticole Sancerroise `sancerreaop.fr`**（202 vignerons） | 🔴 **(ii) 組合（村ごとの syndicat の連合）。**`regroupe les syndicats des différents villages`**。opt-in 観光名簿ではない。⚠️ **ただし 202 件 vs 300 生産者で網羅的ではない** | 🔴 **掲載あり**（`?vignerons=domaine-pascal-jolivet`・2023-03-22 公開）。⚠️ **ただし個別頁は**スタブ**で `<title>`・`og:description`・住所・アペラシオンがすべて空。**presence は確定、detail は取れない** |
| 🔴 🏢 **Syndicat Viticole de l'Aire AOC de Pouilly `pouilly-fume.com`**（86 FR エントリ） | 🔴 **(ii) 組合名簿。**⚠️ **86 件 vs 131 生産者で網羅的ではない** | 🔴 **掲載あり。**本 run で最も内容の濃い機関ソース**（上記の矛盾 3 点はここから）。連絡先 `Pascal Jolivet / Clément Jolivet` は 🏛 SCEV の gérant 2 名と一致する** |
| ⚠️ ❌ **`vins-sancerre.com`** | 🔴 ❌ **これは Sancerre の組合では**ない** —— `Rencontrez les Vignerons de la Cave de Sancerre` / `71 Adhérents vignerons` / 証言は `coopérateurs`。**協同組合の会員名簿**である | ❌ **不掲載。**しかしこの不在は情報量ゼロ**（Jolivet は独立系であり協同組合員ではありえない）。**Batch 23 の Comité Champagne と同じ罠であり、種類を先に判定して回避した** |

⚠️ **`pouilly-fume.fr` は DNS 解決しない（HTTP 000）。実在するのは `pouilly-fume.com` である。**

---

## Winemaking

🔴 **本節は造り手の fiche technique（PDF 実体取得）とキュヴェ頁の記載のみ。第三者の記述は採用していない。**

| ワイン | ✅ 醸し・プレス | ✅ 熟成 |
|---|---|---|
| 🔴 **`Pouilly-Fumé « Indigène »`** | 🔴 **`Vendange manuelle, pressurage en grappe entière. Débourbage léger au froid. Vinification 100% naturelle en cuve inox thermorégulée`** | 🔴 **`élevage pendant 9 mois sur lies fines qui nous permet de ni coller ni filtrer le vin avant sa mise en bouteille`**<br>⚠️ **同じ頁の導入文は `12 months` と書く（下記）** |
| 🔴 **`Sancerre Blanc « Signature »`** | 🔴 **`Chaque raisin est trié à la réception de la vendange, nous travaillons par gravité … Nous faisons une presse légère et gardons uniquement les jus de goutte et cœur de presse. Chaque origine de raisin est vinifiée séparément en cuve inox thermorégulée.`** | ⚠️ **熟成期間の記載なし** |
| **`Blanc Fumé « Signature »`（AOC Pouilly-Fumé）** | **上と同文＋`Les mouts sont débourbés au froid, sans utilisation d'enzymes.`** | ⚠️ **記載なし** |

🔴🔴 **`Indigène` の熟成期間 —— 造り手が同一頁で 2 つの数字を出しており、📄 でその由来が判った:**

| 層 | 記述 |
|---|---|
| ✅ **キュヴェ頁の導入文（現行）** | ⚠️ **`Aged on fine lees (thermo-regulated stainless steel tank) for 12 months, bottled without filtration or refrigeration.`** |
| 🔴 ✅ **同じ頁の `Vinification` 欄（現行）** | 🔴 **`élevage pendant 9 mois sur lies fines`** |
| 🔴 ✅ **現行 fiche technique PDF（`ft_pf_indigene.pdf`、md5 `33f1b860b06bc6447c05ae5749b5cf2c`）** | 🔴 **`élevage pendant 9 mois sur lies fines`** |
| 🔴 📄 **2013 年版 fiche technique（Internet Archive、md5 `e1dc33c6013620bb952c43c45ec66498`）** | 🔴 **`les vins sont élevés sur lies pendant 12 mois puis mis en bouteille sans filtration ni passage au froid`** |

→ 🔴 **すなわち導入文の `12 months` は **2013 年当時の記述が更新されずに残った化石**であり、現行の値は **9 か月** である蓋然性が非常に高い。**📄 が無ければこの矛盾は解けなかった。**
⚠️ **ただし造り手自身がどちらかを撤回してはいない。**卓上では期間を数字で言わないのが安全である。** → §Staff Notes ⚠️ ④

🔴 **`Indigène` という名の由来は造り手自身が説明している:** ✅ **`« Indigenous » bears the name of the yeasts naturally present in the grapes.`**（＝ ブドウに自然に存在する酵母の名を冠している）
📄 **2013 年版はキュヴェの位置づけをこう書いていた:** 📄 **`Indigène est propre à un lieu, à un cépage, à un terroir. Il exprime l'authenticité et la pureté des grands vins.`**

⚠️ 🔴 **発酵温度・酵母添加の有無の詳細・SO2 の実数値・瓶詰め日・アルコール度数は、✅ にも 📄 にも 1 つも無い。**🏛 **CDC が定めるのは上限だけ（Pouilly-Fumé の総 SO2 ≤150 mg/l、残糖 ≤4 g/l、補糖後 ≤13%）であり、これは Jolivet の実務値ではない。** → §Open Questions 4

---

## Style

🔴 **本節は造り手が自ら公開している言葉のみ。評点・評論媒体は一切採用していない。**

✅ **メゾンの自己規定:**
- ✅ **`Equilibre, fraîcheur et précision : le style Pascal Jolivet`**
- ✅ **`Quand le terroir, le savoir faire et la patience révèlent et subliment les complexités du Sauvignon Blanc et Pinot Noir.`**
- ✅ **`Deux cépages, trois terroirs et une vinification exclusivement naturelle.`**
- ✅ **`Pascal développe un vrai style pour ses vins, très identifiable par sa pureté et son élégance.`**
- ⚠️ **トップ頁が掲げる `"Le Talent et le goût ne suffisent pas, seul le style compte" P. Cardin` は**第三者（ピエール・カルダン）の言葉**である。造り手が選んで掲げているという事実だけが `✅`。**

🔴 **本ドシエの 2 本についての、造り手自身の官能記述:**

| ワイン | ✅ 造り手の言葉（原文） |
|---|---|
| 🔴 **`Pouilly-Fumé « Indigène »`** | 🔴 **`Ample, minéral, généreux et affuté.`**（fiche technique）<br>✅ **`This wine is powerful, full-bodied, mineral, fine and elegant. It is discernible thanks to its "flint" nose typical of the Pouilly flint terroir. Very great wine.`**（⚠️ 英語版のみ。機械翻訳経由）<br>✅ **`Température de service : 12°C.` ／ `Temps de garde : 20 ans.`**<br>✅ **合わせ: `Langouste grillée, carpaccio de saint jacques aux agrumes, poularde de Bresse aux morilles.`** |
| 🔴 **`Sancerre Blanc « Signature »`** | 🔴 **`Style unique & typique de la maison. Vin féminin, tout en élégance avec un équilibre parfait. Sec, fruit naturel et minéral.`**<br>✅ **`Ce flacon est l'icône de la Maison.`**<br>✅ **`Température de service : 10 °C.` ／ `Temps de garde : 10 ans.`**<br>✅ **合わせ: `Vin d'apéritif, coquillages, poissons crus et cuits.`** |

🔴 **造り手はこの 2 本を明示的に対比させている —— Sancerre Signature が `Vin féminin`、Blanc Fumé Signature が `Vin masculin, complexe et riche`。**⚠️ **この対比は Signature 同士のものであり、Indigène には適用されていない。**

🔴 ⚠️ **2022 年・2024 年のヴィンテージ別テイスティングノートは、造り手のどの層にも存在しない。**
🔍 **キュヴェ頁の `Notation des millésimes` 欄が挙げるのは `Indigène` = 2020 / 2018 / 2017 / 2014 / 2013、`Sancerre Signature` = 2020 / 2019 / 2018 / 2016 / 2015 のみ。**2022 も 2024 も無い**。**
⚠️ **これは「2022 / 2024 が存在しない」ことを意味**しない** —— この欄は受賞・評点の記録欄であり、生産の記録欄ではない。**近接ヴィンテージのノートで代用していない。**

---

## Important Cuvées

### ✅ 造り手のレンジ —— **8 レンジ・26 アイテム**（`product-sitemap1.xml` 実測 104 loc ÷ 4 言語）

| レンジ | ✅ ワイン | ✅ アペラシオン |
|---|---|---|
| 🔴 **Signature** | 🔴 **`Sancerre Blanc « Signature »`** ／ `Sancerre Rosé` ／ `Sancerre Rouge` ／ 🔴 **`Blanc Fumé – Sauvignon Blanc`** | 🔴 **AOC Sancerre ／ 🔴 AOC Pouilly-Fumé（`Blanc Fumé` の同義語表記）** |
| **Sancerre** | `Les Caillottes` ／ `Les Bouffants` | AOC Sancerre |
| 🔴 **Les Parcellaires** | 🔴 **`Le Chêne Marchand` ／ `Le Grand Chemarin` ／ `Clos du Roy` ／ `Le Roc` ／ `La Côte` ／ `La Bondenotte`（赤）** | **AOC Sancerre** |
| **Pouilly-Fumé** | **`Terres Blanches`** | **AOC Pouilly-Fumé** |
| 🔴 **Pure Expression** | 🔴 **`Pouilly-Fumé « Indigène »` ／ `Sancerre Blanc « Sauvage »` ／ `Sancerre Rouge « Autochtone »`** | 🔴 **AOC Pouilly-Fumé ／ AOC Sancerre** |
| **Édition** | `Édition n°3 Blanc` ／ `Édition n°3 Rouge` | ⚠️ **`vignobles proches de Cosne sur Loire`** |
| **Attitude** | `Sauvignon Blanc` ／ `Rosé` ／ `Pinot Noir` | **IGP Val de Loire** |
| **Métis** | `Métis Sauvignon Blanc – Klein Constantia` | ⚠️ **南アフリカとの共同企画** |
| ⚠️ **Nature**（頁のみ・商品未掲載） | ⚠️ **`Pouilly-Fumé Nature` ／ `Sancerre Nature Rouge`** | ⚠️ **📄 2022 年に `/boutique/vin/pouilly-fume-nature/` が捕捉されている。現行は頁のみで購入導線が無い** |

### 🔴🔴 **`Indigène` はどのアペラシオンに付くか —— 完全に決着した**

🔴 **ブリーフィングが警告した「`Indigène` が複数アペラシオンに跨って使われている」という懸念を、両ドメインの CDX 全 4 100 行を走査して検証した。**

🔴 **結果: `indigène` / `indigene` / `indigenous` / `einheimische` を含む URL は **両ドメイン・1999〜2026 年を通じて、例外なく `pouilly-fume-indigene` 系のみ**である。`sancerre-indigene` は **1 本も存在しない**。**
📄 **最古は `20141018233834 http://www.pascal-jolivet.com/nos-vins/indigene-pouilly-fume/`、およびテクニカルシート `wp-content/uploads/2013/09/Pouilly-fumé-Indigène-fr.pdf`。**
🔴 **Pure Expression レンジの Sancerre 側の姉妹品は、別の名を持つ —— 白が **`Sauvage`**、赤が **`Autochtone`**。同じ「野生酵母」の思想を、アペラシオンごとに**違う語**で表現している。**

→ 🔴 **したがって「Sancerre の Indigène の事実を Pouilly-Fumé の Indigène に転記してしまう」という事故は、**そもそも起こりえない**（Sancerre の Indigène は存在しないため）。**
⚠️ **ただし逆向きの事故は起こりうる —— `Autochtone`（Sancerre **赤**）を `Indigène` の同一物と誤認すること。両者は**色もアペラシオンも違う**。** → §Staff Notes ⚠️ ⑤

### 🔴 OBP 行 1 —— `obp-beverage-2026-08:ec6c0d0642`（`source_line_no` 744）

```
document: beverage_menu_bottles.doc / menu: WINE / section_path: ["FRANCE | WHITE", "LOIRE"]
section_start_page: 17 / layout: producer_heading
producer_heading: "Pascal Jolivet" / producer_or_brand: "Pascal Jolivet"
product_name: ""            ← 空文字列
classification_text: "Sancerre"
vintage_text: "2024" / ignored_trailing_numeric: "125"
original_raw_line: "2024\t\tSancerre\t\t\t\t\t\t\t\t125"
flags: []
```

🔴 **候補は、造り手が現に造る **AOC Sancerre の白 8 本**（Signature / Les Caillottes / Les Bouffants / Sauvage / Le Chêne Marchand / Le Grand Chemarin / Clos du Roy / Le Roc / La Côte）である。印字だけでは 1 本に絞れない。**

🔴 **ただし `Signature` である蓋然性が非常に高い。根拠を 3 つ、いずれも実測で挙げる:**

1. 🔴 **ラベル実物がそれを説明する。`Signature` のラベルは `SANCERRE` **しか**刷らない —— キュヴェ行が空である。一方、区画物は同じ位置に `LE GRAND CHEMARIN` を大字で刷る。**メニューが `Sancerre` だけを刷ったのは、ラベルに他に刷るものが無かったからである蓋然性が高い。**
2. 🔍 **メニュー節内の陽性対照が強い。`FRANCE | WHITE > LOIRE` 節 12 行のうち **11 行が `product_name` に現にキュヴェを持つ**（`Clau de Nell` / `Les Vieux Clos`×2 / `Clos de la Coulée de Serrant`×3 / **`Les Caillottes`** / **`Les Monts Damnes`** / `La Grande Cote` / `Mont Damnes`）。🔴 **とりわけ François Cotat 行が `Les Caillottes` という**まさに Jolivet も使うキュヴェ名**を運んでいる。この転記経路は Sancerre の lieu-dit キュヴェを運べる。**空なのは、運ぶものが無かったからである。**
3. 🔍 **別テナントの陽性対照。`intake/store/t-btg/` に **同一生産者・同一ヴィンテージのグラス売り** `2024 Pascal Jolivet — Sancerre` $25 が存在する。区画物をグラスで注ぐ蓋然性は低く、ベースのキュヴェであることを示唆する。**
⚠️ **価格 `$125` もベースを示唆するが、価格は証拠として弱い。断定に使っていない。**

### 🔴 OBP 行 2 —— `obp-beverage-2026-08:0f6b3e16aa`（`source_line_no` 745）

```
product_name: "Indigène"
classification_text: "Pouilly-Fumé"
vintage_text: "2022" / ignored_trailing_numeric: "310"
original_raw_line: "2022\t\t'Indigène,' Pouilly-Fumé\t\t\t\t\t\t310"
```

🔴 **これは一意に決まる。造り手のレンジに `Pouilly-Fumé « Indigène »` が現に存在し、`Indigène` の名は Pouilly-Fumé 以外に一度も使われていない（上記 CDX 全走査）。**
🔴 **`_parts.label = "Indigène"` は**ラベル実物と完全に一致する** —— 表ラベルが刷るワイン単位の文字列は `indigène` の 1 語だけである。**
⚠️ 🔴 **ただし 2022 年産が現に瓶詰めされたかは、造り手の層からは確認できていない。**現在注文できるのは 2023 年産**であり、`Notation des millésimes` 欄は 2020 年までしか挙げていない。**2022 の存在を否定する証拠も無い**（この欄は受賞記録であって生産記録ではない）。TTB COLA が取れていれば決着していた。** → §Open Questions 3

### 🔴 `_parts.label` の分類 —— **2 行とも正しい。ただし行 744 は「ワイン単位で `absent`」である**

🔴 **行 745（`"Indigène"`）: **正しい**。ラベルが刷る唯一のワイン単位文字列と一字一致する。`CDX-87` が問題にした「生産者スコープ／ワインスコープの取り違え」は起きていない。**

🔴 **行 744（`null`）: **ワイン単位で `absent`。ただし生産者単位では `absent` ではない。****
🔴 **Jamet（Batch 22）とまったく同じ形が再現した —— ラベル書式には**キュヴェ行が設計上存在する**（区画物 6 本が現に刷る）。ベースの Signature だけがその行を空にしている。**
🔴 **したがって「造り手のラベル・テンプレートにキュヴェ行が無い」という `absent` の定義は本件でも**偽**である。成立するのは**ボトル単位の** `absent` だけである。** → §Canonical Conflict ③
🔴 **`unprinted` は完全には排除できていない（8 本の Sancerre 白のどれかである以上、区画物であれば `unprinted` になる）。`section_carried` ではない（識別情報は `producer_heading` にある）。`unknown` でもない（ラベル 4 枚を実際に読んだ）。**
🔴 **物理ラベルなら 1 秒で決まる —— 署名の直下を見て、`SANCERRE` だけならベース、`LE GRAND CHEMARIN` 等の大字があれば区画物である。** → §Open Questions 6

---

## Staff Notes

### 🔴 芯 3 点（これだけ言えば、嘘をつかずに卓上で話せる）

🔴 **① 「Sancerre のネゴシアンの家。1926 年からの négoce で、Pascal は 1990 年時点でまだ畑を 1 枚も持っていなかった。畑は 1993 年の Bué から買い足していって、いま Sancerre と Pouilly を合わせて 120 ha ある」で固定する。**
✅ **`La famille Jolivet est entrée dans le monde du vin en 1926`／`Pascal Jolivet n'ayant toujours pas de vignes en 1990`／`En 1993 … un vignoble magnifique de 6 hectares … Le Chêne Marchand, le Grand Chemarin et la plante des Prés`／`Les premières vignes de Pouilly Fumé furent achetées en 1995, 6.5 hectares à Tracy sur Loire`**
🔴 **これは弱点ではなく、この家の**正体**である。ネゴシアン起源であることを隠して「ドメーヌ」と紹介すると、ラベルの `Maison Pascal Jolivet` と矛盾する。**

🔴 **② このワインの造りで言えるのは「手摘み・全房プレス・野生酵母・ステンレス・無清澄無濾過」である。**しかもこれは法令要件ではなく、この家の選択である。**
🔴 **`Indigène`: `Vendange manuelle, pressurage en grappe entière … Vinification 100% naturelle en cuve inox thermorégulée … ni coller ni filtrer`。畑は `Tracy sur Loire`、`sable à silex`、`vieilles vignes`、`coteaux ouest, en face de la Loire`。**
🏛 **🔴 重要 —— AOC Sancerre・AOC Pouilly-Fumé の cahier des charges は**どちらも収穫方法を規定していない**（`récoltés à bonne maturité` のみ）。手摘みは全員の義務ではない。**安心して「この家の選択」として語ってよい。**
🔴 **`Indigène` の名の由来も造り手自身が言っている:** ✅ **「ブドウに自然に付いている酵母の名」。**

🔴 **③ Sancerre と Pouilly-Fumé は**川の対岸の別 AOC**である。県も土壌も違う。**
🏛 **Sancerre = シェール県（18）・14 コミューン・`sauvignon B` のみ・`6100 pieds/ha`・`65 hl/ha`。Jolivet の Signature は `Bué, Verdigny, Saint Satur, Sainte Gemme` の assemblage。**
🏛 **Pouilly-Fumé = ニエーヴル県（58）・7 コミューン・`sauvignon B`・`6000 pieds/ha`・`65 hl/ha`。Jolivet の Indigène は `Tracy-sur-Loire` 単一。**
🔴 **同じサヴィニヨン・ブランだが、法令上も地理上も別物である。「Sancerre の隣」以上の言い方をしない。**

### ⚠️ 言ってはいけないこと（must-not-say）

⚠️ 🔴 **① 「Pascal Jolivet はオーガニックです」と言わない。同時に「有機ではない」とも言わない。**
🏛 **栽培会社 `SCEV PASCAL JOLIVET` は 2018-06-28 から有機登録（`Production`）—— 2022 も 2024 も覆う。**
🔴 🏛 **しかし瓶詰め主体 `MAISON PASCAL JOLIVET` の有機登録（`Préparation`）は **2023-01-24** であり、**2022 年 9 月の収穫には届かない**。**
🔴 🏛 **さらに Maison 側は `mixite: "Oui"` ＝ **有機と非有機を併せて扱う事業者**である。**
🔴 **したがって 2022 年の Indigène について「オーガニック」と言ってはならない。2024 年の Sancerre についても、ボトルに認証表示があるかを見ずに言わない。**
⚠️ **造り手が使う `bio vinification` は「自然な醸造」の意味の造語であって、有機認証のことではない。この語に引きずられないこと。**
🔴 **他の 4 認証は**無い**（陽性対照つきで証明済み）—— 🏛 HVE（25 330 行）・🏢 Terra Vitis（412 軒）・🏢 Demeter（993 軒）・🏢 Biodyvin（198 軒）いずれにも Jolivet は無く、🏢 BIVC 自身のフラグも `ab:0 biodynamie:0 hve:0 terravitis:0` である。**「ビオディナミ」「Demeter」「HVE」とは絶対に言わない。**
🔴🔴 **とりわけ「HVE」は危険 —— 🏛 HVE annuaire に `JOLIVET PASCAL ; 49290 CHALONNES-SUR-LOIRE ; Grandes cultures ; 13/10/2022` という**氏名完全一致の別人**（アンジューの穀物農家）が載っている。名前だけで照合すると他人の認証を付けてしまう。**
⚠️ 🔴 **🏢 Pouilly の生産者組合は `27 ha en bio` と書いているが、これは組合が公開した**主張**であって認証記録ではなく、🏢 BIVC の `ab:0` と矛盾する。**この数字を卓上で言わない。**

⚠️ 🔴 **② 「自社畑のワインです」と言わない。**
🔴 ✅ **Sancerre Signature について造り手自身が `environ 80% de la production … les autres 20% étant achetés auprès de partenaires vignerons` と書いている。**約 2 割は買いブドウである。**
🔴 **`Indigène` は `Tracy sur Loire` の区画選抜であり、造り手の自社 Pouilly 畑（1995 年取得の 6.5 ha）も同じ Tracy-sur-Loire にある。**符合しているが、造り手は「自社畑である」とは一度も書いていない。**
🔴 **ラベルは全レンジ一律に `Maison Pascal Jolivet, Chemin de Chavignol` と刷り、`Mis en bouteille à la propriété` はどこにも無い。**ラベルから自社畑を主張することはできない。**

⚠️ 🔴 **③ 「1926 年創業」とも「1987 年創業」とも断定しない。**
✅ **造り手が押す年は **1926**（négoce 家業の創業）と **1987**（`Pascal Jolivet` ブランドの創設）の 2 つ。**
🏛 **登記上の `MAISON PASCAL JOLIVET` の `date_creation` は **1981-10-01** で、どちらとも一致しない。**
🔴 **3 つの年が並立している。言うなら「1926 年からの négoce 家系で、Pascal が自分の名のブランドを立てたのが 1987 年」と**両方を並べる**。**

⚠️ 🔴 **④ `Indigène` の熟成期間を数字で言わない。**
🔴 **造り手が同一頁で `12 months`（導入文）と `9 mois`（`Vinification` 欄・現行 fiche technique）の 2 つを出している。**
📄 **`12 months` は 2013 年当時のテクニカルシートの記述で、更新されずに残った化石である蓋然性が高い。**
🔴 **「澱の上で熟成させ、清澄も濾過もしていない」までは安全に言える。**月数は言わない。**

⚠️ 🔴 **⑤ Sancerre と Pouilly-Fumé、および `Indigène` と `Autochtone` / `Sauvage` を混同しない。**
🔴 **`Indigène` は **Pouilly-Fumé にしか付かない**（両ドメイン・1999〜2026 年の全 URL を走査して確認）。Sancerre の `Indigène` は存在しない。**
🔴 **Pure Expression レンジの Sancerre 側は、白が `Sauvage`、赤が `Autochtone` である。`Autochtone` は**赤**であり、`Indigène` の Sancerre 版ではない。**
⚠️ **`Blanc Fumé` は Jolivet の造語ではなく、🏛 **AOC Pouilly-Fumé の法定同義語**（`« Pouilly-Fumé » ou « Blanc Fumé de Pouilly »`）である。「ジョリヴェ独自の名前」と言わない。**
⚠️ 🔴 **`Pouilly-Fumé`（ニエーヴル・sauvignon）と `Pouilly-sur-Loire`（同じ CDC 内の**別 AOC**・**chasselas**）と `Pouilly-Fuissé`（ブルゴーニュ・**chardonnay**）は 3 つとも別物である。**
🔴 **`Les Caillottes` と `Terres Blanches` を土壌の説明に使うときは AOC を先に言う** —— 🏢 BIVC の公式記述では、Sancerre の `caillottes` は**オックスフォーディアン石灰岩**、`terres blanches` は**キンメリジャン泥灰土**。ところが Pouilly では `caillottes` が `Calcaires de Villiers` の、`terres blanches` が `Marnes à petites huîtres` の**現地呼称**である。🔴 **Jolivet は `Les Caillottes`（Sancerre）と `Terres Blanches`（Pouilly-Fumé）という同名の別キュヴェを両 AOC に持つので、取り違えが現実に起こる。**
⚠️ **同じ節のメニューに `François Cotat` の `Les Caillottes`（Sancerre）も載っている。**キュヴェ名だけで生産者を呼ばない。**

⚠️ 🔴 **⑥ 「手摘みだからこだわり」は言ってよいが、「木片を使わない」「連続式圧搾機を使わない」「垣根仕立て」は言わない。**
🏛 **後者 3 つは cahier des charges が全生産者に課す下限である（Sancerre は `Le palissage est obligatoire.`、両 AOC が `L'utilisation de morceaux de bois est interdite` と `pressoirs continus … interdite`）。**
🔴 **逆に**手摘み・全房プレス・野生酵母・無清澄無濾過は法令要件ではない**ので、差別化として語ってよい。この向きを取り違えないこと。**

⚠️ 🔴 **⑦ 2022 年の Indigène について「澱の上で熟成させる決まりだから」と言わない。**
🏛 **`élevage sur lies fines` の義務は **2023 年 6 月 14 日の arrêté で新設**された規定であり、**2022 年収穫には適用されない**。**
🔴 **2022 年産について澱上熟成を語るなら、それは**法令ではなくこの造り手の選択**である。**

⚠️ **⑧ ドメーヌの面積を 1 つの数字で言わない。**🔴 **造り手自身が同一頁で `120 hectares`（Sancerre＋Pouilly）と `145 hectares`（Dauny が管理する「ドメーヌ」）の 2 つを出している。**⚠️ **Sancerre と Pouilly-Fumé の内訳も公表されていない。**

⚠️ 🔴 **⑨ 「Jolivet」だけで生産者が決まると思わない。**
🏛 **`Jolivet` の企業登録は `total_results: 4 928`、ブドウ栽培（`01.21Z`）だけで 27 件。**
🔴 🏛 **同じ Champtin（Crézancy-en-Sancerre）に `SCEV LAURE JOLIVET`（331925818）という**別法人**がある。**
🔴 🏛 **`FLAVIEN JOLIVET`（412335812）は **Pouilly-sur-Loire** のブドウ栽培者（廃止済）。**
🔴 🏛 **`JACQUES JOLIVET`（397650516）は **71570 Chaintré ＝ Pouilly-Fuissé** の栽培者。「Jolivet ＋ Pouilly」で最も危険な誤結合である。**
🔴 🏛 **`EARL DOMAINE JOLIVET`（798974135・北ローヌ）は商号に `Domaine Jolivet` を含む別事業者。**
🔴 **卓上では必ず `Maison Pascal Jolivet`（Sancerre、Chemin de Chavignol）とフルネームで言う。**

⚠️ 🔴 **⑩ 「THÉSEUS の DB に載っています」と言わない。**
🔍 **canonical 928 件に `jolivet` という文字列は**1 度も現れない**。canonical が持つ Sancerre は `Domaine Bailly-Reverdy` と `Edmond et Anne Vatan` の 2 生産者のみで、**Pouilly-Fumé は 1 件も無い**（`pouilly` の 7 件はすべてブルゴーニュの Pouilly-Fuissé）。**

⚠️ **⑪ 造り手サイトの英語版の言い回しを引用しない。**🔴 **英・独・伊版は機械翻訳であり、`négociant éleveur` を `stockbreeder`（畜産業者）、`Blanc Fumé` を `Smoked White`、`Le Chêne Marchand` を `The Merchant Oak` と誤訳している。**仏語原文だけを典拠にすること。**

⚠️ **⑫ 「Cheverny と Chambord に囲まれたドメーヌ」と言わない。**🔴 **これは全頁共通のフッタ文（`Notre domaine est entouré des Châteaux de Cheverny et de Chambord.`）だが、Cheverny も Chambord も**ロワール=エ=シェール県**にあり、Sancerre からは 150 km 以上離れている。**この文は `Édition`（Cosne-sur-Loire 近郊）の販促文脈のものであり、Sancerre の本拠地の説明ではない。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔒 **本節は escalation のみ。`REGISTER.md` は書き換えていない。番号の採否は CTO の判断である。**

### 🔍 canonical の実測（`migration/out/export/db_wine_canonical.json`、**928 要素**、`producer` 異なり **383**）

| 走査 | 結果 |
|---|---|
| 🔴 **`producer` に `Jolivet` を含むレコード** | 🔴 **0 件** |
| 🔴 **全レコードを JSON 文字列化して `jolivet`（大小無視）に当てる** | 🔴 **0 件。hit も collision も無い** |
| 🔍 **`sancerre` を含むレコード** | 🔍 **18 件。うち Sancerre の生産者は 2 者 —— `Domaine Bailly-Reverdy`（3 件）と `Edmond et Anne Vatan`（`Sancerre Clos la Neore` 7 ヴィンテージ）。残りは Quincy・Bordeaux 等での部分一致** |
| 🔴 **`pouilly` を含むレコード** | 🔴 **7 件。**すべてブルゴーニュの Pouilly-Fuissé**（`Domaine Daniel et Julien Barraud` 2・`Château des Quarts` 2・`Domaine Olivier Merlin` 1 ほか）。**AOC Pouilly-Fumé は canonical に 1 件も存在しない** |
| 🔍 **`mapping.json`（768 行）で `producer:pascal-jolivet` を参照する行** | 🔍 **2 行（index 352 / 353）** |
| 🔍 **`shells.json`（1047 shell）** | 🔍 **4 shell（index 435 / 488 / 864 / 896）。🔴 **4 者とも `canonical: {"producer_id": "producer:pascal-jolivet"}`** |
| 🔍 **`inventory.json`（768 行）** | 🔍 **2 行（`source_line_no` 744 / 745）** |
| 🔍 **`intake/store/t-btg/`（別テナント）** | 🔍 **`lines.json` 1 行＋`products.json` 1 件。🔴 **同じく `producer_id: "producer:pascal-jolivet"`** |

---

### 🔴🔴 ① **dangling canonical reference —— `exact` が、存在しない canonical 生産者に対して刻印されている**

🔴 **これは Jamet（Batch 22）の `absent everywhere`（`canonical: {}`）とは**別の、より悪い形**である。**

🔴 **形の記述:**
> **matcher は `producer_state: "exact"` を刻印し、`proposed_canonical_producer_id: "producer:pascal-jolivet"` を `mapping.json` の 2 行と `shells.json` の 4 shell、さらに別テナント `t-btg` の line / product に**実際に書き込んでいる**。ところが canonical（928 件）には `jolivet` の文字列が 1 度も存在しない。**すなわち書き込まれた id は、解決先を持たない dangling reference である。**
> **さらに evidence 文字列が誤導的である —— `"canonical の 'Pascal Jolivet' はキュヴェ 0 件"` は「canonical に Pascal Jolivet という生産者が居て、その配下のキュヴェが 0 件」と読める。実際には**生産者そのものが 0 件**である。「キュヴェ 0 件」と「生産者 0 件」がこの文字列では区別できない。**
> **`t-btg` 側はさらに踏み込んで `"Pascal Jolivet に canonical キュヴェが 1 件も無い"` ＋ `confidence: 0.9` ＋ `reason: "producer_from_wine_prefix"` を書いている。**存在しない生産者に対する 0.9 の確信度**である。**

🔴 **本件の具体:** 🔍 **`mapping.json[352].canonical = {"producer": "producer:pascal-jolivet"}`／`shells.json[488].canonical = {"producer_id": "producer:pascal-jolivet"}`／`intake/store/t-btg/lines.json` の `match.producer = {status: "exact", entity_id: "producer:pascal-jolivet", confidence: 0.9}`。canonical 側の受け皿は 0 件。**
🔴 **`CDX-87` は「曖昧な生産者一致に `exact` が刻印される」形だった。本件はその一段先 —— **一致先が存在しないのに `exact` が刻印される**。`CDX-87` の系として扱うか別番号を開くかは CTO の判断である。**
⚠️ **`unnumbered — CTO's call`。本ドシエは `mapping.json`・`shells.json`・`intake/` を一切書き換えていない。**

---

### 🔴 ② **`_collision_risk: LOW` は実測で誤りである**

🔴 **intake は 2 行とも `_collision_risk: LOW` を付与している。実測はこれを支持しない。**

🔴 **形の記述（Jamet で観測されたものと同型）:**
> **`_collision_risk` の算定が canonical 内部の衝突可能性だけを見ており、現実世界の同名生産者を見ていない。canonical に `Jolivet` が 0 件なので「衝突しない ＝ LOW」となるが、canonical が空であることは名前が一意であることを意味しない。**

🔴 **本件の具体は Jamet より悪い —— 衝突が「Pouilly」という語の上で 2 重に起きる:**
🏛 **`Jolivet` の企業登録は 4 928 件、`01.21Z` で 27 件。**
🔴 🏛 **(a) `FLAVIEN JOLIVET`（412335812）は **58150 POUILLY-SUR-LOIRE**（＝ AOC Pouilly-Fumé の中心コミューン）のブドウ栽培者である。**
🔴 🏛 **(b) `JACQUES JOLIVET`（397650516）は **71570 CHAINTRÉ**（＝ AOC Pouilly-Fuissé の中心コミューン）のブドウ栽培者である。**
🔴 **そして canonical が現に持つ `pouilly` レコード 7 件は**すべて Pouilly-Fuissé**である。すなわち「Jolivet ＋ Pouilly」で照合すると、canonical 側にあるのは**ブルゴーニュの別 AOC**、登記側にあるのは**同姓の別人**という、二重に誤りやすい配置になっている。**
🔴 **(c) さらに同一字（`LD CHAMPTIN 18300 CREZANCY-EN-SANCERRE`）に `SCEV LAURE JOLIVET`（331925818）という別法人が存在し、**同日に同じ認証機関で有機登録している**。住所と認証日の両方が一致するので、この 2 者は機械的には分離できない。分離できるのは SIREN だけである。**
⚠️ **`unnumbered — CTO's call`。本ドシエは `_collision_risk` を書き換えていない。**

---

### 🔴 ③ **`_parts.label` 4 分類のスコープ問題が再現した（Jamet の `bottling_scoped` と同型）**

🔴 **形の記述:** Batch 22 の Jamet ドシエが提起した仮称 `bottling_scoped` が、まったく別の地方・別の生産者で**再現**した。
> **`absent` の判定基準は「造り手のラベル・テンプレートにキュヴェ行が設計上存在しない」という**生産者単位**の性質である。ところが Pascal Jolivet のラベルはキュヴェ行を持つ（区画物 6 本が `LE GRAND CHEMARIN` 等を大字で刷る）。ベースの Signature だけがその行を空にしている。したがって `absent` か `unprinted` かは**ボトル単位**でしか決まらない。**

🔴 **本件が Jamet に加える新しい情報 —— これは 1 例の特殊事情ではなく、**「ベース＋区画物」という構成を持つ生産者に一般的に生じる**。Jamet（Côte-Rôtie）と Jolivet（Sancerre）は地方も規模も業態も違うが、同じ形になった。**
🔴 **本件はさらに 2 点を付け加える:**
> 🔴 **(a) **アペラシオン名すらラベルに無い場合がある。** `Indigène` の表ラベルは `Pascal Jolivet` の署名と `indigène` の 2 要素のみで、**`Pouilly-Fumé` の文字が無い**。`_parts.appellation_display` は正しく `Pouilly-Fumé` を持つが、その根拠はラベルではなくメニューの印字である。ラベルを見て検証する運用は、この 1 本については成立しない。**
> 🔴 **(b) **商業レンジ名はラベル文字列ではない。** `Signature` は造り手のサイトと fiche technique の見出しに現れるが、**ラベルには 1 度も刷られていない**。`_parts.label` に `Signature` を補完してはならない。レンジ名とキュヴェ名を同じ欄に入れると、ラベル照合が永久に失敗する。**

⚠️ **`unnumbered — CTO's call`。**

---

### 🔴🔴 ④ **瓶詰め表記は「瓶詰め主体」を決めるが「果実の出所」を決めない —— 未採番の形**

🔴 **形の記述:**
> **`mis en bouteille à la propriété` / `mis en bouteille par …` の別を「自社畑か買いブドウか」の判別に使う運用は、**négociant 起源で後から自社畑を取得した生産者では成立しない**。この類型では、自社畑 100% の区画物であっても négoce 法人名義で瓶詰めされるため、ラベルは一律に négoce 表記になる。ラベルが答えるのは「どの法人が瓶に詰めたか」であって「そのブドウを誰が育てたか」ではない。**

🔴 **本件の具体（実測）:** 🔴 **`Le Grand Chemarin` は 1993 年に取得した最初の自社畑 6 ha に含まれる区画である（✅ 造り手が明記）。にもかかわらずそのラベルは `Maison Pascal Jolivet, Chemin de Chavignol` と刷り、`à la propriété` を刷らない。ベース Signature も同じ。**レンジ全体で瓶詰め表記が同一であり、判別力がゼロである。**
🏛 **登記と Agence Bio がこの構造を独立に裏づける —— 瓶詰め主体 `MAISON PASCAL JOLIVET` は NAF `11.02B`（醸造）で Agence Bio の活動は `Préparation`＋`Exportation` のみ。栽培は別法人 `SCEV PASCAL JOLIVET`（NAF `01.21Z`・活動 `Production`）。**法人が分かれている以上、瓶詰め名義は常に前者になる。**
🔴 **運用上の含意: **domaine / négoce の判定は、ラベルではなく (i) 造り手自身の比率記述と (ii) Agence Bio の `activites` 欄（`Production` を持つか）で行うべきである。**後者は本件で決定的に効いた。**
⚠️ **`unnumbered — CTO's call`。**

---

### 🔴 ⑤ 工学的所見（記録のみ。調査しない）

🔴 **(a) 造り手サイトの多言語版が機械翻訳であり、事実を破壊する。**
🔴 **`pascaljolivet.com` は WordPress 7.0.3 ＋ WooCommerce 11.0.0 で、FR / EN / DE / IT の 4 言語を持つ。英語版は `négociant éleveur`（ネゴシアン兼熟成家）を **`stockbreeder`（畜産業者）** と訳し、`Blanc Fumé` を **`Smoked White`**、`Le Chêne Marchand` を **`The Merchant Oak`**、`Pouilly Fumé` を独語で **`Pouilly raucht`**（「プイィが煙を出す」）と訳している。**
🔴 **これは体裁の問題ではない —— `négociant éleveur` が `stockbreeder` になると、**この生産者の業態そのものが読み取れなくなる**。しかも URL スラッグにまで翻訳が及んでおり（`/de/produkte/weine/reiner-ausdruck/pouilly-raucht-einheimische/`）、CDX 走査でキュヴェ名を検索する際に取りこぼす。**
🔴 **運用上の含意: **多言語サイトでは必ず原語版を典拠とし、機械翻訳版は URL 列挙の補助にのみ使う。**⚠️ **CODEX 候補として記録する。調査はしていない。**

🔴 **(b) BO-AGRI の decoy が 4 本、うち 2 本は**ワイン文書ですらなかった**。**
🔴 **`decoy_saumur.pdf`（22 頁・md5 `fb5a4ddc696e66a902e8baaf1d10d422`）は **同じロワール地方の実在 AOC**（Saumur）の cahier des charges で、しかも `homologué par arrêté du 12 janvier 2024` という**尤もらしい 2024 年の日付**を持つ。`file`・頁数・日付・地方のいずれでも弾けない。**
🔴 **さらに 2 本（130 頁・159 頁）は農業保険の `Cahier des charges applicable aux entreprises d'assurance …` で、**AOC 内容がゼロ**である。「cahier des charges」という語だけで一致していた。**
🔴 **加えて本命の Pouilly-Fumé CDC 自体が **2 AOC のバンドル**であり、目的の AOC 名（14 回）が同居 AOC 名（`Pouilly-sur-Loire` 17 回）より**少ない**。フッタは 1→11 でリセットしない。**Batch 23 が「フッタのリセット」をバンドルの徴候として観測したが、本件のバンドルはフッタがリセットしない。**徴候として当てにできない。**
🔴 **本件で唯一機能した判別子は **Chapitre I の見出し行**だけだった。**

🔴 **(c) 現行 CDC の homologation 日が、ヴィンテージを statute として支配していない。**
🔴 **Pouilly-Fumé の現行版は `arrêté du 13 décembre 2024` ＝ **2024 年 9 月の収穫より後**である。2024 収穫を支配するのは `arrêté du 14 juin 2023` 版、2022 収穫を支配するのは `arrêté du 2 septembre 2022` 版であり、**3 版が必要**だった。**
🔴 **しかも 2023 年版は各頁に**停止条件**を刷る: `Cette version du cahier des charges est applicable à compter de la date d'approbation de la demande de modification … par la Commission européenne.` すなわちその版の適用開始日すら、別途 BO に公示される EU 承認日に依存する。**
🔴 **対照的に Sancerre は `décret n° 2011-1021 du 25 août 2011` の 1 版のみで、改正が無く両収穫を覆う。**同じ日に同じ地方の 2 AOC を引いて、版管理の複雑さが正反対だった。**
🔴 **運用上の含意: **ヴィンテージ単位の法令主張には「現行版」ではなく「版スタック」が要る。**⚠️ **CODEX 候補として記録する。**

🔴 **(d) 造り手の一次資料の内部矛盾が、📄 で年代決定できる。**
🔴 **`Indigène` の熟成期間は現行頁で `12 months`（導入文）と `9 mois`（構造化欄・現行 PDF）が併存する。📄 の 2013 年版 PDF が `12 mois` と書いていることで、**導入文が古い版の残存である**ことが判った。**
🔴 **すなわち 📄 は「消えた情報の復元」だけでなく「**現存する矛盾のどちらが古いかの判定**」にも使える。Batch 22 の Leroy では前者の用途だったが、これは別の用途である。**⚠️ **CODEX 候補として記録する。**

🔴 **(e) 生産者ドメインが「ハイフンの有無」で 2 つに分裂しており、古いほうが実体を失っている。**
🔴 **`pascal-jolivet.com`（RDAP 登録 **1998-10-09**）と `pascaljolivet.com`（RDAP 登録 **2016-06-01**）。旧ドメインの CDX 1 255 行は 1999–2016 に実体があり、2021–2023 のキャプチャは **cPanel の既定ページと `server_misconfigured.png`** である。**
🔴 **ところが**メールアドレスは今も旧ドメイン**（`info@pascal-jolivet.com`）であり、ラベル・fiche technique・mentions légales すべてがこれを刷る。**
🔴 **運用上の含意: **CDX プローブは「現行ドメイン」だけでは半分しか見えない。** 本件では旧ドメイン側にしか無い 2013–2015 年の fiche technique 15 本があり、そこに (d) の決め手があった。**ドメインの世代交代を先に確定してから CDX を引くこと。**⚠️ **CODEX 候補として記録する。**

🔴 **(f) 「地方名＋vins」のドメインが、組合ではなく協同組合であることがある。**
🔴 **`vins-sancerre.com` は名前から Sancerre の生産者組合に見えるが、実体は **Cave de Sancerre 協同組合**（`Rencontrez les Vignerons de la Cave de Sancerre` / `71 Adhérents vignerons` / 証言は `coopérateurs`）である。実際の ODG は `sancerreaop.fr`（`Union Viticole Sancerroise`）である。**
🔴 **Batch 23 の Comité Champagne 事例は「opt-in の観光名簿だった」という形だったが、本件は**そもそも別組織だった**という形である。独立系生産者は協同組合に属さないので、この名簿の不在は情報量が厳密にゼロである。**
🔴 **本 run では 4 つのディレクトリすべてについて種類を先に判定した（(i) 登録事業者 / (ii) 組合員 / (iii) opt-in 観光）。結果は BIVC = (iii) 寄りの混成、`sancerreaop.fr` = (ii)、`pouilly-fume.com` = (ii)、`vins-sancerre.com` = 別組織。🔴 **4 つのうち (i) は 1 つも無かった。**すなわち中央ロワールには「登録 AOC 事業者の公開名簿」が存在しない。**⚠️ **CODEX 候補として記録する。**

🔴 **(g) 認証の「不在」は、母集団の被覆率を知らないと誤読される。**
🔴 **Jolivet は HVE にも Terra Vitis にも無い。しかし 🏢 BIVC の公式統計では AOC Sancerre で HVE は面積の **29%**、Terra Vitis は **3%** にすぎない。**すなわちこの 2 つの不在は、母集団の側から見れば多数派の状態である。**
🔴 **さらに 🏛 HVE annuaire 自身が `qui ont accepté de figurer sur cet annuaire`（掲載に同意した者のみ）と述べており、**opt-out 可能**である。「未掲載」は「未認証」ではない。**
🔴 **本件でその留保を埋めたのは 🏢 BIVC の `hve:0` フラグ（母集団で `hve:1` が 129 件あり、欄が生きていることが確認できる）だった。**単一の公的登録簿の空白は、第 2 の独立ソースで裏を取るまで「不在」と書けない。**⚠️ **CODEX 候補として記録する。**

---

## Sources

### 🔴 ⚠️ サイト真正性の事前チェック（`D-2026-08-05-09` / `CDX-93`）

| ドメイン | 判定 | 根拠 |
|---|---|---|
| ✅ **`pascaljolivet.com`** | ✅ **採用（造り手署名層）** | 🔴 **`/mentions-legales/` が `Le site pascaljolivet.com est édité par la société Pascal Jolivet SAS sis à LES FRANCHES 18300 SANCERRE, au capital de 400 775,00 €, enregistrée au n° RCS de Bourges, sous le n°322 994 831.` ／ `N° de TVA : FR95322994831` ／ `Elle est dirigée par M. Pascal Jolivet, en qualité de président.` を刷る**<br>🔴 🏛 **企業登録の `MAISON PASCAL JOLIVET` と **SIREN が完全一致**（322994831）、住所も `LES FRANCHES … 18300 SANCERRE` で一致、Président = `JOLIVET PASCAL` で一致。**SIREN・住所・役員名の 3 系統一致で真正性が閉じた**（`CDX-93` が要求する 2 系統を上回る）**<br>🏛 **Hébergeur として `OVH … RCS Lille Métropole 424 761 419 00045` を刷る（実在する OVH の登記番号）**<br>⚠️ **RDAP 登録 2016-06-01（10 年前）。`WordPress 7.0.3` / `WooCommerce 11.0.0`** |
| ⚠️ **アナリティクス ID** | ⚠️ **`UA-39034143-18`** | ⚠️ **`-18` というプロパティ番号は、制作会社（`bikloz.com`、mentions légales が `Création du site : Agence Bikloz` と明記）が複数顧客を 1 アカウントに収容している形と整合する。**すなわち cross-entity reuse はあるが、それは代理店の運用であって別法人の偽装ではない**<br>🔴 **加えて `UA-` は 2023 年に廃止された旧 Universal Analytics の形式である。**放置されたタグが残っていること自体が、長く運用されてきた実在サイトの徴候であり、新規に捏造されたサイトの徴候ではない** |
| 📄 **`pascal-jolivet.com`** | 📄 **同一造り手の旧ドメイン（Archive 層として採用）** | 🔴 **RDAP 登録 `1998-10-09`。現在 `pascaljolivet.com` へ 301。**<br>🔴 **帰属はドメイン文字列ではなくキュヴェ名（`Indigène` / `Attitude` / `Métis` / `Sancerre` / `Pouilly Fumé`）と住所（`Route de Chavignol – 18300 SANCERRE`）で確認した** |
| ❌ **`jolivet.com`** | ❌ **却下（無関係）** | **HTTP 200 だが 114 B の空応答。ワインと無関係** |
| 🔴 ❌ **小売・評論・アグリゲータ** | 🔴 **事実源として全面却下** | 🔴 **検索結果に現れたが開いていない。本ドシエに 1 語も入っていない**<br>🔴 **Wikipedia は使用していない** |

### ✅ 造り手が現に公開しているもの（すべて 2026-08-08 取得）

- ✅ `https://pascaljolivet.com/robots.txt` → 🔴 **`User-agent: *` に対する `Disallow` は `/wp-admin/` のみ（`Allow: /wp-admin/admin-ajax.php`）。SEO クローラ 4 種（`SemrushBot` / `SemrushBot-SA` / `MJ12bot` / `AhrefsBot`）を全面 Disallow。🔴 **本 run の取得はすべて許可パスである。`D-2026-08-06-12` に抵触する取得はゼロ。**`Sitemap: https://pascaljolivet.com/sitemaps.xml`**
- ✅ `sitemaps.xml` → **7 sitemap。実測: `product-sitemap1.xml` **104 loc**（26 商品 × 4 言語）／ `page-sitemap1.xml` **104 loc** ／ `product_cat-sitemap1.xml` **40 loc**（10 レンジ × 4 言語）**
- ✅ `/le-domaine/`（🔴 **沿革の全文。1926 / 1983 / 1987 / 1990 / 1993 / 1995 / 2001 / 2013 / 2016 の各年。`120 hectares` と `80% / 20%` と `145 hectares`**）
- ✅ `/produits/vins/pure-expression/pouilly-fume-indigene/`（🔴 **`Tracy sur Loire` / `sable à silex` / `9 mois` / 導入文の `12 months`**）
- ✅ `/produits/vins/signature/sancerre-blanc-signature-aop-sancerre/`（🔴 **`Bué, Verdigny, Saint...` / `50% calcaire, 30% argilo-calcaire, 20% silex` / `l'icône de la Maison`**）
- ✅ `/produits/vins/signature/blanc-fume/`（🔴 **`Tracy sur Loire et Boisgibault` / ⚠️ 土壌比率が本文と欄で食い違う / `Depuis 1985`**）
- ✅ `/vins/sancerre-pouilly-fume/pure-expression/`・`/vins/sancerre-pouilly-fume/nature/`・`/savoir-faire/`・`/mentions-legales/`・`/politique-de-confidentialite/`
- ✅ 🔴 **fiche technique PDF（実体取得・`file` で PDF 検証済み・`pdftotext -layout` で本文抽出）:**
  - 🔴 `en/download/38908/` → `ft_pf_indigene.pdf`（**386 320 B・1 頁・md5 `33f1b860b06bc6447c05ae5749b5cf2c`**）
  - 🔴 `wp-content/uploads/2025/04/jpgdsgn-pascaljolivet-ft2025-fr-signature-sb.pdf`（**214 534 B・1 頁・md5 `1a16d847a61b5015dfe47833ac84e319`**）
  - 🔴 `…-ft2025-fr-signature-bf.pdf`（**214 419 B・1 頁・md5 `dd14cb2ed7e355ebf28b875100d2b66a`**）
  - ⚠️ **3 本ともヴィンテージ表示を持たない汎用シートである**
- ✅ 🔴 **ラベル画像（実体取得・`file` で `PNG image data` を検証済み・**md5 を全件記録**）:**
  - 🔴 `wp-content/uploads/2021/01/signature-sancerre-blanc-nv.png`（2000×3500・3 563 351 B・md5 **`f062fd61c606ec41a82a62342c415d8f`**）→ **`Pascal Jolivet` 署名 / `SANCERRE` / `Maison Pascal Jolivet, Chemin de Chavignol`。キュヴェ行なし**
  - 🔴 `wp-content/uploads/2021/01/pureexpression-indigene.png`（2000×3500・4 093 892 B・md5 **`a39687a6090daa9d4eda14e9cd4b5696`**）→ **署名 ＋ `indigène` のみ。アペラシオン表記なし**
  - 🔴 `wp-content/uploads/2025/04/parcellaires-chemarin-nv.png`（2000×3500・4 119 674 B・md5 **`f8a0b6cdfe9346b6a0f6923a57be0e87`**）→ **署名 / `LE GRAND CHEMARIN` / 地籍図 / `SANCERRE` / `Maison Pascal Jolivet, Chemin de Chavignol`**
  - 🔴 `wp-content/uploads/2025/04/lescaillottes-nv.png`（2000×3500・4 014 768 B・md5 **`3e9da37c6183dcb7ab3b8c424d1b0de3`**）
  - 🔴 **4 枚とも md5 が相異なる。`CDX-86`（同一画像の使い回し）は本 run では発生していない。** ⚠️ **ただしこれは TTB の画像エンドポイントではなく造り手サイトの静的ファイルであり、`CDX-86` の検証にはならない**

### 📄 Internet Archive（同一造り手の 2 ドメイン。`✅` とは混ぜない）

- 📄 `cdx/search/cdx?url=pascal-jolivet.com&matchType=domain` → 🔴 **実測 1 255 行・1999–2023・PDF 55 本。最古 `20000303220151 http://www.pascal-jolivet.com:80/`**
- 📄 `cdx/search/cdx?url=pascaljolivet.com&matchType=domain` → 🔴 **実測 2 845 行・2016–2026・PDF 86 本**
- 🔴 📄 **`web.archive.org/web/20150919024239if_/…/Pouilly-fumé-Indigène-fr.pdf`（57 454 B・1 頁・md5 `e1dc33c6013620bb952c43c45ec66498`）→ **`élevés sur lies pendant 12 mois`** ／ 署名は **`Domaine Pascal Jolivet / Route de Chavignol – 18300 SANCERRE`**（現行は `Maison` ＋ `Chemin de Chavignol`）**
- ⚠️ 📄 `…/PouillyFume-INDIGENE.pdf`（2017 年版・470 577 B・md5 `eee110fab8ecad5b79e8eede5ed74773`）→ ⚠️ **画像のみの PDF でテキスト抽出が空。内容を読めていない**

### 🏛 公的登録・法令一次資料（すべて 2026-08-08 取得）

| 出典 | 取得内容 |
|---|---|
| 🏛 **`recherche-entreprises.api.gouv.fr/search?q=Jolivet&per_page=1`** | 🔴 **`total_results: 4 928`** |
| 🏛 **同 `?q=Pascal Jolivet&per_page=25`** | 🔴 **`total_results: 144`。全国の同姓同名を含む** |
| 🏛 **同 `?q=Jolivet Sancerre&per_page=25`** | 🔴 **8 件。本件の中核法人群を分離** |
| 🔴 🏛 **同 `?q=322994831` ほか SIREN 直指定 9 件** | 🔴 **`MAISON PASCAL JOLIVET` / `SCEV PASCAL JOLIVET` / `JOLIVET DIFFUSION` / `SARL LES FRANCHES` / `LE FAIT DE ROY` / `GFA LE PRIEURE JOLIVET` / `JOLIVET IMMOBILIER` / `SCEV LAURE JOLIVET` / `PASCAL JOLIVET HOLDING` の全項目・役員・SIRET・`est_bio`・`liste_id_bio`** |
| 🏛 **同 `?q=Jolivet&activite_principale=01.21Z`** | 🔴 **27 件。`FLAVIEN JOLIVET`（Pouilly-sur-Loire）・`JACQUES JOLIVET`（Chaintré/Pouilly-Fuissé）・`EARL DOMAINE JOLIVET`（北ローヌ）等を分離。🔴 `MAISON PASCAL JOLIVET` は**含まれない**（NAF 11.02B のため）** |
| 🏛 **同 `?q=Jolivet&activite_principale=11.02B`** | 🔴 **3 件のみ。`MAISON PASCAL JOLIVET`・`SARL LES FRANCHES`・無関係の協同組合 1 件。🔴 `SCEV PASCAL JOLIVET` は**含まれない**（NAF 01.21Z のため）** |
| 🔴 🏛 **`opendata.agencebio.org/api/gouv/operateurs/?siret=…` × 7** | 🔴 **§Farming の表のとおり。3 件ヒット・4 件 `nbTotal: 0`** |
| 🏛 **同 `?siret=47120450300018`（陽性対照）** | **`nbTotal: 1` / `SOCIETE DU CHATEAU RIEUSSEC`。経路が生きていることの確認** |
| 🔴 🏛 **BO-AGRI `document_administratif-c5b06e73-…/telechargement`** | 🔴 **AOC Sancerre CDC。75 032 B・11 頁・md5 `2086e4ac2331bbbcbe461eb200baf1f1`。**本文で AOC 名を確認済み**。`décret n° 2011-1021 du 25 août 2011`** |
| 🔴 🏛 **同 `-c8e782e2-…`** | 🔴 **AOC Pouilly-Fumé CDC（2022 年版）。436 637 B・11 頁・md5 `50086d4835ccda1550c348e873840f31`。**2022 年収穫を支配する版** |
| 🔴 🏛 **同 `-e65a8b82-…`** | 🔴 **同（2023 年版）。443 972 B・12 頁・md5 `3f9c56417551687ccfc64be97f6bb98c`。**2024 年収穫を支配する版** |
| ⚠️ 🏛 **同 `-78d2537d-…`** | ⚠️ **同（2024-12-13 版・現行）。285 481 B・11 頁・md5 `71ff6a51e9d90ce51d5521a52e53fdd2`。**両収穫より後。参考保存のみ** |
| 🔴 ❌ **同 `-b7e9d0a7-…`** | 🔴 ❌ **decoy: AOC **SAUMUR** CDC（22 頁・md5 `fb5a4ddc696e66a902e8baaf1d10d422`・`arrêté du 12 janvier 2024`）。**同じロワール・尤もらしい 2024 年日付。本文の見出しでのみ弾けた** |
| ❌ **同 `-1c12486f-…` / `-2b13f9a6-…` / `-4b9ef75e-…`** | ❌ **decoy 3 件（Bordeaux Supérieur CDC 49 頁／農業保険 cahier des charges 130 頁・159 頁）。後 2 者は**ワイン文書ですらない** |
| 🔴 🏛 **`static.data.gouv.fr/resources/annuaire-des-exploitations-certifiees-haute-valeur-environnementale/20250730-125900/annuaire-des-exploitations-hve-juin-2025.csv`** | 🔴 **3 240 226 B・sha256 `2124866e…6bea2`。🔴 **`grep` を一切使わず Python の `csv.reader`（`encoding='latin-1'`、`delimiter=';'`）で読んだ（`CDX-78` / `D-2026-08-08-10`）。**行数 **25 330**（ヘッダ 1 ＋ データ 25 329）。⚠️ **素朴な `splitlines()` は 25 446 を返す（差 116 ＝ 引用符内の裸 LF）。**本ドシエは `csv.reader` の 25 330 を採用する**<br>🔴 **NUL 0 個・`0xE9` 23 178 個・UTF-8 デコードは位置 43 で失敗 ＝ `grep` がバイナリ判定する条件が現に揃っている**<br>🔴 **Jolivet 系 4 行はすべて本件と無関係（Gironde / Maine-et-Loire ×2 / Manche）。**うち `JOLIVET PASCAL ; 49290 CHALONNES-SUR-LOIRE ; Grandes cultures ; 13/10/2022` は氏名完全一致の別人**<br>🔴 **陽性対照: `CHÂTEAU` 923 行 vs `CHATEAU` 763 行（デコード対照）／ CP 18300 = 51 行・SANCERRE 9・CREZANCY 6・POUILLY-SUR-LOIRE 9・SAINT-ANDELAIN 9・TRACY-SUR-LOIRE 4（コミューン対照）** |
| 🏛 **`www.data.gouv.fr/api/1/datasets/?q=haute+valeur+environnementale`** | **dataset `61a92b5148113b5780a01cfb`。リソースは csv と xlsx の 2 本のみ。`last_update 2025-07-30` ＝ 2025 年 6 月版が現行** |

### 🔴 TTB COLA —— **本 run で 2 アクションとも probe した。両方 challenge だったので停止した**

🔴 **`CDX-46` / `D-2026-08-08-02`（challenge は action-scoped）に従い、他の生産者・他の agent・他の batch から何も継承せず、本 session で自分で叩いた。**

| probe | エンドポイント | 結果 |
|---|---|---|
| 🔴 **陽性対照** | **`GET https://www.ttb.gov/`** | 🔴 **HTTP 200 / 118 518 B / `file` は `HTML document text, UTF-8`。md5 `b4bf37636a4f657c269a1725578f01df`。**ネットワーク経路も TTB 本体も生きている** |
| **A（basic search）** | **`GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do`** | 🔴 **HTTP 200 / 45 173 B / md5 `a932c83cc334b9e8ece2f03c8a33b24a`。本文は `window["bobcmn"]` の F5/BIG-IP TSPD インタースティシャル（`TSPD` ×3・`captcha` ×1）。検索フォームに到達していない** |
| 🔴 **B（publicFormDisplay ＝ 別アクション）** | **`GET https://ttbonline.gov/colasonline/viewColaDetails.do?action=publicFormDisplay&ttbid=…`** | 🔴 **HTTP 200 / 45 501 B / md5 `cf98b4b7fa27fbb85123c3c9eb87dc0b`。**同じく TSPD challenge**（`TSPD` ×3・`captcha` ×1）** |

🔒 🔴 **CAPTCHA に遭遇したため、両アクションとも**各 1 回で停止した**。解答も回避も試みていない。ブランド名検索（`JOLIVET` / `PASCAL JOLIVET` / `INDIGENE` を別々に叩く予定だった）は**一度も実行していない**。ラベル画像も 1 枚も取得していない（したがって `CDX-86` の md5 検証は本 run では実施できていない）。**
🔴 **したがって COLA については **not retrieved** と記録する。**not registered ではない。**
🔴 **測定された損失を明示する —— COLA が開いていれば、(i) 裏ラベルの法定瓶詰め表記文字列（`mis en bouteille par …` の正確な綴りと名義法人）、(ii) 2022 年産 Indigène と 2024 年産 Sancerre の**実在の確認**、(iii) 各ヴィンテージのアルコール度数、(iv) 輸入者名 が取れたはずである。**本ドシエの `Indigène` 2022 の存在確認（§Open Questions 3）と瓶詰め名義の確定は、この 1 経路の不在に直接起因している。**
⚠️ **本 session の観測 —— Batch 23 で「1 人の agent には全面開放、2 人には全面 challenge」という分岐が報告されているが、本 run は**2 アクションとも challenge**だった。両アクションのバイト数（45 173 / 45 501）と md5 は異なるが、どちらも同じ TSPD テンプレートである。**形として記録するのみ。調査していない。**

### 🏢 機関発行者（すべて 2026-08-08 取得・robots.txt を事前確認・取得を辞退した URL はゼロ）

| 出典 | 取得内容 |
|---|---|
| 🔴 🏢 **`vins-centre-loire.com/fr/domaines-hotels-et-restaurants/`** | 🔴 **1 140 851 B。**426 マーカーを全列挙**（domaines 397 / hôtels 50 / restaurants 14 / sites 10）。⚠️ **`/sitemap.xml` は 404 なので、サーバ描画された Google Maps マーカーを直接列挙した**<br>🔴 **Pascal Jolivet = marker id 319。`ab:0 biodynamie:0 hve:0 terravitis:0`。フラグは母集団で `hve:1` 129 件・`ab:1` 60 件・`terravitis:1` 17 件・`biodynamie:1` 16 件 ＝ **現に生きている欄** |
| 🔴 🏢 **同 `/fr/domaine-pascal-jolivet/`** | 🔴 **23 728 B。`Producteur de Sancerre et Pouilly Fumé, le domaine Pascal Jolivet s'attache à produire des vins élégants, tout en finesse. « Nous laissons faire au maximum la nature afin d'obtenir une réelle expression du terroir dans nos vins. »`**<br>**掲載キュヴェ: `Attitude blanc/rosé/rouge – Sancerre blanc/rosé/rouge – Pouilly Fumé – Caillottes – Terres Blanches – Chêne Marchand – Clos du Roy – La Côte – Grand Chemarin – Le Roc – Bondenotte – Sauvage blanc/rouge – Métis`**<br>⚠️ **ha 表記なし。`Hébergement: Non`・言語 `anglais, espagnol`・`L–V 8h30–12h30 / 13h00–17h30`** |
| 🔴 🏢 **BIVC 公式データシート 2 本（PDF）** | 🔴 **Sancerre 765 439 B ／ Pouilly 847 587 B。`pdftotext -layout` で抽出。`campagne 2024-2025`・**moyenne quinquennale**。§Location の統計表と 3＋4 土壌型の原文はここから** |
| 🔴 🏢 **`pouilly-fume.com/vignobles/jolivet-pascal/`** | 🔴 **40 308 B。`Syndicat Viticole de l'Aire AOC de Pouilly` 発行。**本 run で最も内容の濃い機関ソース**。§Farming の「機関発行者どうしの矛盾」の原文はここから**<br>🔴 **`vineyard-sitemap.xml`（81 476 B）で全列挙 ＝ FR 86 件（＋ EN 83 ミラー）。⚠️ **86 件 vs 131 生産者 ＝ 網羅的ではない** |
| 🏢 **`sancerreaop.fr/?vignerons=domaine-pascal-jolivet`** | **22 407 B・2023-03-22 公開。掲載を確認。**⚠️ **個別頁はスタブ（`<title>`・`og:description`・住所・アペラシオンがすべて空）。`wp-json/wp/v2/vignerons` は `rest_no_route`。**これ以上採掘できない**<br>**`wp-sitemap-posts-vignerons-1.xml` で全列挙 ＝ 202 件。⚠️ 202 vs 300 生産者 ＝ 網羅的ではない** |
| 🔴 🏢 **`terravitis.com/nos-vins/`** | 🔴 **537 108 B。`umsAllMapsInfo` の Leaflet ペイロードを全列挙 ＝ **412 domaines**（Loire 98 / Bordeaux 94 / Rhône-Méditerranée 130 / Beaujolais 37 / Champagne 21 / Bourgogne-Jura 18 / Alsace 4）。Jolivet 0 件** |
| 🔴 🏢 **`demeter.fr/adherents-sitemap.xml`** | 🔴 **130 694 B。**993 adhérent URL を全列挙**。Jolivet 0 件。陽性対照 `sas-domaine-fouassier`（`18300 SANCERRE`）を実体取得して確認** |
| 🔴 🏢 **`biodyvin.com/liste-des-membres-biodyvin.html`（114 521 B）／ `nos-adherents.html`（153 764 B）** | 🔴 **224 表行 ／ 198 カードを全列挙（Loire 46）。Jolivet 0 件。⚠️ **2 頁でスキーマが違う**（表は 4 列で label 欄も入会年欄も無い）。⚠️ **198 カード中 20 件が不完全 ＝ Batch 23 の空欄現象を再現。ただし Jolivet には行が無いので moot** |
| ⚠️ ❌ **`vins-sancerre.com`** | 🔴 ❌ **Sancerre の組合ではなく **Cave de Sancerre 協同組合**（`71 Adhérents vignerons`・証言は `coopérateurs`）。**種類を先に判定し、不在から何も導かなかった** |
| ⚠️ **`pouilly-fume.fr`** | ⚠️ **DNS 解決せず（HTTP 000）。実在するのは `.com`** |

### 🔴 意図的に取得しなかった URL

| URL | 理由 |
|---|---|
| 🔴 **`en.wikipedia.org` の Sancerre / Pouilly-Fumé / Pascal Jolivet 関連頁** | 🔴 **Wikipedia はプロジェクト全体で禁止。検索結果に現れたが開いていない** |
| 🔴 **小売・評論・アグリゲータ各社の Pascal Jolivet 頁** | 🔴 **`§2d` により事実源として使用しない。開いていない** |
| ⚠️ **`pascaljolivet.com/wp-admin/`（`admin-ajax.php` を除く）** | 🔴 **造り手自身の `robots.txt` が `Disallow` している。取得していない（`D-2026-08-06-12`）** |
| ⚠️ **`pascaljolivet.com` の `/en/` `/de/` `/it/` 版の全頁** | ⚠️ **`robots.txt` は許可しているが、**機械翻訳であり事実源にならない**ため方針として採らなかった（§Canonical Conflict ⑤(a)）。`/en/` は 3 頁のみ、レンジ構造の確認と英語見出しの対照に使い、引用はしていない** |

### 🔴 `CDX-45`（ToS が robots.txt より厳しい場合）—— **本件では発生しなかった。ただし「別の形」を 1 つ見つけた**

🔴 **`pascaljolivet.com` に自動取得・データマイニングを禁じる条項は**存在しない**。確認した頁は `/mentions-legales/` と `/politique-de-confidentialite/` の 2 つで、CGV 頁は `404` である（`/cgv/`・`/conditions-generales-de-vente/` とも）。**
🔴 **`/politique-de-confidentialite/` は全文が GDPR / loi Informatique et Libertés の個人データ条項であり、`aspiration` / `extraction` / `fouille` / `automatis` / `robot` のいずれの語も含まない。**
🔴🔴 **ブリーフィングが要求した区別を明示する —— 本サイトが持つのは `Photographies : tous droits réservés` の 1 行だけであり、これは**写真の複製に関する著作権の主張**であって、**取得（retrieval）やデータマイニングの禁止ではない**。フランスの `mentions légales` に頻出するこの定型句を「ToS が自動取得を禁じている」と読んではならない。両者は形が違う。**
🔴 **本ドシエはこの区別に従い、(i) 頁テキストと fiche technique の**事実**は取得・引用し、(ii) ラベル画像とボトル写真は**取得して読んだが、ドシエに再掲していない**（読解結果を文字で記述している）。**
🔴 **逆向き（robots.txt のほうが ToS より厳しい）も確認した —— `robots.txt` は SEO クローラ 4 種を全面 Disallow するが、これは競合分析ツールの排除であり、`User-agent: *` に対しては `/wp-admin/` しか閉じていない。**逆向きの衝突も発生していない。**

🔴 **📄 Internet Archive 層の使用について、本 run の立場と測定コスト:**
🔴 **本件では ToS 衝突が存在しないため、`D-2026-08-08-09` から派生した未裁定の問い（「現行サイトの ToS が複製を禁じるとき 📄 を使ってよいか」）は**そもそも発火しなかった**。したがって本ドシエは 📄 を**全面的に使用した**（CDX インデックスに加え、アーカイブされた PDF 本体 2 本を取得して本文を読んだ）。**
🔴 **本 run の立場を述べる —— **Batch 23 の 2 agent が採った「CDX インデックスのみ・本文は取らない」という中間解は、本件に適用していたら (d) の発見を失っていた。** `Indigène` の `12 mois` / `9 mois` 矛盾は、**アーカイブされた PDF の本文を読んで初めて**年代決定できた。インデックス（URL・タイムスタンプ・ステータス・MIME）だけでは、2013 年に PDF が存在したことしか判らない。**
🔴 **すなわち中間解の measured cost は、本件では**造り手の一次資料の内部矛盾を解けなくなること**である。これは「不在の証明」ではなく「現存する矛盾の年代決定」という 📄 の第 2 の用途に対するコストであり、Batch 23 の議論では観測されていなかった側面である。**⚠️ **裁定は Akio のものである。本ドシエは決めていない。**

**キャッシュ先**: `research/producers/_sources/pascal-jolivet/`（gitignored）
（`cdx/cdx_pascal-jolivet_com.txt` `cdx/cdx_pascaljolivet_com.txt` ／ `insee/*.json`（16 本）／ `agencebio/*.json`（8 本）／ `inao/cdc_*.pdf` ＋ `.txt`（4 組）／ `inao/decoy_*.pdf` ＋ `.txt`（4 組）／ `site/*.html`（12 本）＋ `site/sitemaps.xml` ＋ `site/*-sitemap1.xml` ＋ `site/rdap_*.json` ／ `ft/*.pdf`（3 本）／ `labels/*.png` ＋ `labels/crop_*.png` `labels/low_*.png` `labels/lab_*.png` ／ `cola/probeA.html` `cola/probeB.html` `cola/ttb_home.html` ／ `archive/ia_2013_indigene_fr.pdf` `archive/ia_2017_indigene.pdf` ／ `bivc/`）

---

## Confidence

reached_70: YES
estimated_completeness: 86%
confidence: Medium-High

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🔴 **9 法人を SIREN 単位で確定し、**醸造（11.02B）と栽培（01.21Z）が別法人であること**、両者を `JOLIVET DIFFUSION` が無限責任社員として繋いでいることを登記で示した。**🔴 **mentions légales の SIREN・住所・役員名の 3 系統一致でサイト真正性を閉じた。**🔴 **`CDX-43` を 4 928 件 → 27 件 → 住所一致で分離し、**Pouilly で 2 重に衝突する**ことを実測した。**🔴 **ラベル 4 枚を実体取得して文字列を読み、md5 を記録した。**⚠️ **持分・議決権はフランスの登記が公表しない** |
| 🔴 **Overview** | 🔴 **High** | ✅ **ネゴシアン起源・畑取得の順序・80/20 の自社畑比率・2 品種 3 テロワールという自己規定を、すべて造り手の仏語原文で取れた。**⚠️ **総面積が 120 / 145 の 2 値で並立している** |
| 🔴 **History** | 🔴 **High** | ✅ **1926 / 1983 / 1987 / 1990 / 1993 / 1995 / 2001 / 2013 / 2016 の 9 時点を造り手原文で押さえた。**🏛 **登記の設立日 9 件と Agence Bio の認証日 3 件で補強した。**⚠️ **「創業年」が 3 つ並立し、1 つに決まらない。1926 年以前は空白** |
| 🔴 **Location** | 🔴 **High** | 🔴 **2 AOC の CDC を**4 版**取得し、`file` → 本文 AOC 名 → md5 の検分を全件実施。**decoy 4 本を摘出**（うち 1 本は同じロワールの Saumur、2 本はワイン文書ですらない）。**🔴 **Pouilly-Fumé が 2 AOC バンドルであり目的 AOC が最頻でないことを実測。**🔴 **決定的に —— **2022 収穫と 2024 収穫で適用版が違う**ことを特定し、`élevage sur lies` 義務が 2022 には無いことを確定した。**⚠️ **2023 年版の EU 承認公示日は未確認** |
| 🔴 **Farming** | 🔴 **High** | 🔴 **Agence Bio を 7 SIRET ＋陽性対照で引き、**栽培 2018-06-28 / 瓶詰め 2023-01-24 の 2 つの窓**を分離した。**2022 収穫が瓶詰め側の窓に入らない**ことを確定した。**🔴 **`mixite: "Oui"` を摘出した。**🔴 **他の 4 認証を**すべて陽性対照つきで不在証明**した（HVE 25 330 行を `csv.reader` で・Terra Vitis 412・Demeter 993・Biodyvin 198 を全列挙）。**🔴 **🏢 BIVC のフラグによる**第 5 の独立裏づけ**を得た。**🔴 **法令要件と造り手の選択を 8 項目で切り分け、**手摘みが法令要件でない**ことを CDC 全文検索で確認した。**⚠️ **造り手自身の栽培記述が薄く、耕起・被覆・処理内容は不明。組合の `27 ha en bio` は未解決** |
| ⚠️ **Winemaking** | ⚠️ **Medium** | ✅ **2 本の醸し・プレス・熟成を fiche technique の実体取得で押さえた。**🔴 **`12 mois` / `9 mois` の矛盾を 📄 で年代決定した。**⚠️ **発酵温度・SO2 実数値・瓶詰め日・度数は皆無。Signature の熟成期間は記載すら無い** |
| ⚠️ **Style** | ⚠️ **Low-Medium** | ✅ **2 本の官能記述・供出温度・熟成ポテンシャル・合わせを造り手原文で取れた。**🔴 **Signature 同士の `féminin` / `masculin` の対比も取れた。**🔴 **しかし 2022・2024 のヴィンテージ別ノートは存在しない。第三者評は使わないので個別ノートを書いていない** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴 **8 レンジ 26 アイテムの全レンジを sitemap 実測で確定した。**🔴 **`Indigène` が Pouilly-Fumé にしか付かないことを**両ドメイン 4 100 URL の全走査**で証明した（ブリーフィングの中心的懸念が解消した）。**🔴 **ラベル書式にキュヴェ行が在ることを区画物で確認し、`_parts.label` の 2 行とも正しいと判定した。**🔴 **メニュー節内 11/12 行の陽性対照を取った。**⚠️ **行 744 が 8 本の Sancerre 白のどれかは印字だけでは閉じない** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **928 件全走査で `jolivet` 0 件を確定し、**にもかかわらず mapping / shells / 別テナントに dangling id が書かれている**ことを摘出した（Jamet の `canonical: {}` より悪い形）。**🔴 **`_collision_risk: LOW` が Pouilly で 2 重に誤りであることを示した。**🔴 **`bottling_scoped` の再現を別地方で確認した。**🔴 **瓶詰め表記が果実の出所を決めないという新しい形を、自社畑区画のラベルで実証した。**🔴 **工学的所見 5 件を記録した** |
| 🔴 **Staff Notes** | 🔴 **High** | **芯 3 点＋ must-not-say 12 項目。認証をヴィンテージに結ばせない（2 法人 2 日付）、自社畑と断定させない（80/20）、創業年を捏造させない（3 値）、熟成月数を言わせない（2 値）、2 AOC と 3 つの Pouilly を混同させない、法令要件と選択を取り違えさせない（**この造り手では向きが逆**）、同姓の別生産者と混同させない、の 7 経路を塞いだ** |
| 🔴 **Sources / 機関層** | 🔴 **High** | 🔴 **4 つの認証機関と 4 つの機関ディレクトリを**すべて全列挙 ＋ 陽性対照**で処理した（25 330 / 412 / 993 / 198 / 426 / 202 / 86 / 71）。**🔴 **各名簿の**種類**を先に判定し、`vins-sancerre.com` が協同組合であることを見抜いて不在から誤った推論をしなかった。**🔴 **🏢 BIVC のフラグで 4 つの null に独立の裏づけを得た。**⚠️ **COLA は 2 アクションとも challenge で未取得** |
| **総合** | 🔴 **Medium-High — staff-usable。reached_70: YES（~86%）。** | **卓上で嘘をつく経路は塞いである。言えるのは「1926 年からの Sancerre のネゴシアンの家、Pascal は 1990 年に畑ゼロから始め 1993 年の Bué と 1995 年の Tracy-sur-Loire で自社畑を得た、いま Sancerre＋Pouilly で 120 ha、Signature は約 8 割が自社畑・2 割が買いブドウ、Indigène は Tracy-sur-Loire の silex 混じりの古樹の区画選抜、手摘み・全房プレス・野生酵母・ステンレス・無清澄無濾過」までで、ここはすべて造り手か法令か登記か機関発行者で裏づけがある。**<br>🔴 **本バッチの軸（négociant-vinificateur の判別）については、**期待された判別法（ラベルの瓶詰め表記）が成立しないことを自社畑区画のラベルで実証し、代わりに機能する判別法（Agence Bio の `activites` 欄が `Production` を持つか）を特定した**という点で、目的を十分に達している。**<br>🔴 **さらに副産物として、**造り手と生産者組合が業態そのものについて逆を向いている**ことを発見した（`20% achetés` vs `On renonce au négoce.`）。これは本バッチの軸に対する最も鋭い所見である。**<br>**欠けているのは ① 2022 / 2024 のヴィンテージ別データ全般、② COLA（裏ラベル法定表記・度数・2022 の実在確認）、③ Sancerre / Pouilly の内訳面積と 120/145/27 ha の関係、④ `SARL LES FRANCHES` の役割、⑤ 発酵の細部、⑥ 1987/1993/1995 の沿革不一致。**<br>🔴 **①〜⑥ はすべて「言わない」で回避でき、目の前のボトルの同定はラベル 1 行で決着する。**<br>⚠️ **90% に届かない主因は 2 つ —— この造り手が**ヴィンテージ粒度の情報を設計上公開していない**こと（fiche technique が汎用シート）と、**COLA が閉じていた**こと。前者は証明された不在であり、後者は not retrieved であって not registered ではない。** |

---

## Open Questions

1. 🔴 **ドメーヌの総面積は 120 ha か 145 ha か。また Sancerre と Pouilly-Fumé の内訳は。**
   ✅ **造り手は同一頁で `comprend aujourd'hui 120 hectares entre Sancerre et Pouilly sur Loire` と `la gestion des 145 hectares du domaine` の 2 つを書いている。**
   ⚠️ **145 ha が Touraine の 60 ha を一部含むのか、Dauny 管理下の受託分を含むのかは述べられていない。**🔴 **推測を書いていない。**
   ⚠️ **🏛 登記も Agence Bio も面積を持たない。**

2. 🔴 **`Indigène` のブドウは自社畑か。**
   ✅ **キュヴェ頁の terroir は `Tracy sur Loire`、沿革頁は自社の Pouilly 畑 6.5 ha が `à Tracy sur Loire` にあると書く。**同一コミューンである。**
   🔴 **しかし造り手は「Indigène が自社畑のブドウである」とは一度も書いていない。**🏛 **ラベルの `Maison Pascal Jolivet` 表記も判別力を持たない（§Canonical Conflict ④）。**
   🔴 **決着させうるのは (i) COLA の裏ラベル表記、(ii) 造り手への直接照会 の 2 経路である。**

3. 🔴 **`Pouilly-Fumé « Indigène »` の 2022 年産は現に瓶詰めされたか。**
   ✅ **現在注文できるのは 2023 年産。`Notation des millésimes` 欄が挙げるのは 2020 / 2018 / 2017 / 2014 / 2013 で、2022 が無い。**
   ⚠️ **ただしこの欄は**受賞・評点の記録欄**であって生産の記録欄ではない。2022 の不在を意味しない。**
   🔴 **🏛 TTB COLA が取れていれば 1 クエリで決着した。本 run では challenge により未取得。** → §Sources

4. ⚠️ **発酵の実務（温度・SO2 実数値・瓶詰め日・アルコール度数）はどうか。**
   ✅ **造り手が書くのは `débourbage léger au froid` / `cuve inox thermorégulée` / `doses de souffre très réduites` までである。**
   🏛 **CDC が定めるのは上限だけ（Pouilly-Fumé の総 SO2 ≤150 mg/l 等）であり、Jolivet の実務値ではない。**

5. ⚠️ **`SARL LES FRANCHES`（348922105・NAF 11.02B・1988 年設立）は何を醸造しているか。**
   🏛 **`MAISON PASCAL JOLIVET` と同じ NAF・同じ `LES FRANCHES` の住所・同じ Gérant（Pascal Jolivet）を持つ第 2 の醸造法人である。**
   🔴 **Agence Bio 登録は無い（`nbTotal: 0`）。**⚠️ **役割を述べる一次資料に到達していない。`Attitude`（IGP）や `Métis` の受け皿である可能性は形として考えられるが、**推測を書いていない**。**

6. 🔴 **【物理ラベル・タスク】行 744 のボトルは 8 本の Sancerre 白のどれか。**
   🔴 **`Signature` である蓋然性が高い（ラベル書式・メニュー節の陽性対照 11/12・別テナントのグラス売り）。**
   🔴 **署名の直下を見れば 1 秒で決まる —— `SANCERRE` だけならベース（Signature）、`LE GRAND CHEMARIN` 等の大字があれば区画物、`Les Caillottes` / `Les Bouffants` ならその名が刷られる。**
   ⚠️ **`$125` はベースを示唆するが、価格は証拠として弱い。**

7. 🔴 **【工学】dangling canonical reference をどう扱うか（§Canonical Conflict ①）。**
   🔍 **`producer:pascal-jolivet` が mapping 2 行・shells 4 件・別テナント t-btg 2 件に書き込まれているが、canonical に受け皿が無い。**
   🔴 **`t-btg` 側は `confidence: 0.9` を付けている。**存在しない生産者に対する 0.9 である。**
   🔴 **evidence 文字列「canonical の 'X' はキュヴェ 0 件」が「生産者 0 件」と区別できない点は、文言の設計問題である。CTO に上げる。**

8. ⚠️ **【工学】機械翻訳された多言語サイトを、どの層として扱うか。**
   🔴 **`/en/` `/de/` `/it/` は造り手のドメイン上にあるので形式的には `✅` だが、`négociant éleveur` → `stockbreeder` のように**事実を破壊する**。**
   🔴 **本 run は「原語版のみ `✅`、翻訳版は URL 列挙の補助」という運用を採ったが、これは規約化されていない。**

9. 🔴 **canonical に Sancerre / Pouilly-Fumé を何軒入れるか。**
   🔍 **canonical の Sancerre は `Domaine Bailly-Reverdy` と `Edmond et Anne Vatan` の 2 生産者のみ。**Pouilly-Fumé は 0 件**である。**
   🔍 **一方 OBP のメニューは `FRANCE | WHITE > LOIRE` 節だけで Sancerre 系 5 行を現に売っている（Cotat 2 名・Jolivet）。**
   ⚠️ **中央ロワールをどの粒度で埋めるかは方針判断である。**

10. ⚠️ **`Blanc Fumé « Signature »` の土壌比率はどちらが正しいか。**
    ✅ **頁の本文は `50% de silex, 30% d'argilo-calcaires & 20% de calcaires`、同じ頁の `Terroir` 欄と fiche technique PDF は `50% calcaire, 30% silex et 20% argilo-calcaire`。**
    🔴 **3 つの土壌に対する 3 つの比率の**割り当てが入れ替わっている**。Pouilly-Fumé が silex で知られることからすれば本文側が自然だが、🔴 **造り手が撤回していない以上、断定しない。**
    ⚠️ **本ドシエの 2 行には直接影響しないが、同じメゾンの Blanc Fumé が将来入ってきたときに効く。**

11. ⚠️ **✅ `Depuis 1985 l'assemblage des terroirs de la rive droite de la Loire est le même` の 1985 年は何を指すか。**
    🔴 **造り手のブランド創設は 1987 年、Pouilly の畑取得は 1995 年である。1985 年はどちらより前である。**
    ⚠️ **négoce として 1985 年から同じ assemblage を続けている、という読みは自然だが、造り手はそう明言していない。**

12. 🔴🔴 **【本バッチの軸に直結】造り手と Pouilly 生産者組合の沿革が食い違う。どちらが正しいか。**
    ✅ **造り手: `n'ayant toujours pas de vignes en 1990` ／ 1993 年に Bué で 6 ha ／ 1995 年に Tracy で 6.5 ha を**購入** ／ 現在も `20% étant achetés auprès de partenaires vignerons`。**
    🏢 **組合: `commencé … à Sancerre en 1987 par l'achat de 7 ha` ／ `en 1993, à Pouilly, par une association entre Pascal Jolivet et Patrice Moreux` ／ `27 ha en bio` ／ 🔴 **`On renonce au négoce.`****
    🔴 **組合側には 🏛 の裏づけが 1 つある —— `MOREUX PATRICE`（1956-08）は `SCEV PASCAL JOLIVET` の無限責任社員として現に登記されている。**造り手サイトはこの人物を一度も書かない。**
    🔴 **とりわけ `On renonce au négoce.` は本バッチの軸そのものである。**現在も 20% を買っているのか、ネゴスをやめたのか、2 つの一次層が逆を向いている。**
    ⚠️ **組合の頁は日付を持たない著者記述であり、造り手の頁も更新日を持たない。**時系列で解けない。**🔴 **推測を書いていない。**

13. ⚠️ **🏢 組合の `27 ha en bio` は何の面積か。**
    ⚠️ **Pouilly の組合の頁にあるので Pouilly 分（1995 年の 6.5 ha が育ったもの）を指す可能性が高いが、明示されていない。**
    🔴 **✅ 造り手の `120 ha` / `145 ha` とも、🏛 Agence Bio（面積を持たない）とも接続できない。**
    🔴 **🏢 BIVC の `ab:0` とも矛盾する。**認証として昇格させていない。**
