# David Léclapart

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `leclapart` を含むレコードは 2 件**（`leclapart-aphrodisiaque-2012` ／ `leclapart-lartiste-2015`。全フィールドを JSON 文字列化しアクセント除去・大小無視で照合）。**担当 OBP 2 行はこの 2 件に 1 対 1 で対応し、ヴィンテージ 2012・2015 は canonical に実在する。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層** —— 🔴 **本生産者にはこの層が存在しない**（後述・独自ドメイン 0、公式サイト 0）
> `📄` **Internet Archive から復元したもの**（本書では 🏢 機関ディレクトリの旧版が該当。造り手自身の旧版ではない）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI・INAO の AOC Champagne cahier des charges ／ Agence Bio opendata ／ Ecocert 証明書ポータル ／ HVE annuaire ／ TTB COLA）
> `🏢` **機関・団体発行者**（Association des Champagnes Biologiques ／ Biodyvin＝SIVCBD ／ Demeter France ／ Union des Maisons de Champagne）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: **2026-08-08**（`date` 実測 `Sat Aug 8 19:24:47 EDT 2026`）
>
> **担当 OBP 行: 2 行**
>
> | row_id | section | 印字 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:522bf31b63` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLENDS` | `'L'Aphrodisiaque,' Premier Cru Brut Nature` | 2012 | $900 | 🔴 `exact` / 1.0 |
> | `obp-beverage-2026-08:9d11a6b5c2` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE BLANCS` | `'L'Artiste,' Premier Cru Extra Brut` | 2015 | $550 | `alias` / 0.9 |
>
> ---
>
> 🔴 **【手順 0】Internet Archive CDX プローブ**
>
> | 対象 | 📄 CDX 実測 URL 数 | 日付幅 | PDF | キュヴェ頁 | OBP の 2012／2015 を挟むか | 現況（body 実読） |
> |---|---|---|---|---|---|---|
> | 🔴 **造り手独自ドメイン候補 12 本**（`leclapart.com` `leclapart.fr` `david-leclapart.com` `david-leclapart.fr` `champagne-leclapart.fr` `champagne-leclapart.com` `champagneleclapart.com` `leclapart-champagne.fr` `leclapart.free.fr` `david.leclapart.free.fr` `davidleclapart.free.fr` `champagne-leclapart.free.fr`） | 🔴 **全 12 本とも 0**（CDX 応答は `[]` ＝ 3 byte） | — | — | — | — | 🔴 **存在しない** |
> | 🏢 `champagnesbiologiques.fr`（ACB フィシュ） | **2 000**（cap 到達）／ うち `leclapart` を含む URL **4** | 2024-03-24 → 2026-04-15 | 0 | 生産者フィシュのみ | ❌ **挟まない**（2024 開始） | 200・実内容あり |
> | 🏢 `biodyvin.com`（SIVCBD） | **1 260**（status 200 のみ） | 2004-01-10 → 2026-04-19 | 121 | 会員フィシュ `321-champagne-david-leclapart.html`（2022-11-30）／`en/our-members/437-…`（2024-09-08） | ❌ **挟まない**（会員フィシュ初出は 2022） | 200・実内容あり |
> | 🏢 `demeter.fr` | **5 000**（cap 到達）／ うち `leclapart` を含む URL **1** | 1997-10-22 → 2026-07-23 | 72 | **`/operateurs/leclapart-david/` の snapshot 6 本、全て HTTP 200、2016-04-14 → 2020-12-04** | 🔴 **2015 収穫を事後から挟む（2016-04-14）。2012 は挟まない** | 200・実内容あり |
>
> 🔴 **§7b の TLD 教訓を適用した結果 —— 本件は「TLD を取り違えた」のではなく「そもそもドメインが無い」。**🏢 ACB フィシュ本文に刷られた連絡先メールは **`david.leclapart@free.fr`**（ISP の無料メール）であり、独自ドメインのメールが存在しない。**§7b が Burguet で使った発見経路（機関フィシュ本文のメールドメイン）を同じ手順で当てて、`free.fr` に着いた。**ドメイン推測 12 本は `CDX-125` のとおり **0/12** で、当てにならなかった。
> 🔴🔴 **したがって `D-2026-08-08-12` の第 1 項「声が発されたか」が **NO** である。** ToS でも robots でもなく、**造り手が一次発信を一度も行っていない。** 📄 層で回収できるのは **機関が代弁した記述だけ**であり、本書の `📄` は全て機関ディレクトリの旧版である。
>
> ---
>
> 🔴 **① 本ドシエ最大の発見 —— ビオディナミ認証の主体が 2021 年に入れ替わっている。canonical の「デメター認証」は 2015 年には正しく、今日は誤りである。**
> 🏢📄 **Demeter France の opérateurs ディレクトリに `LECLAPART David / Viticulteur / Production : Champagne, Coteaux Champenois rouge et blanc / 10 rue de la Mairie 51380 - TREPAIL` の頁が実在した。snapshot は 6 本、全て HTTP 200、**2016-04-14 → 2020-12-04**。**
> 🏢 **一方、2026-08-08 現在の Demeter France 会員検索は `leclapart` `cosmos` `trepail` `trépail` の 4 語すべてで 0 件。**陽性対照 `frick`（`SAS PIERRE FRICK`）・`champagne`（Champagne 会員 9 件）・`fleury`・`david` はいずれもヒットしており、検索は生きている（`CDX-111` 準拠）。**
> 🏢 **代わりに現在のビオディナミ認証は **Biodyvin（SIVCBD）** である。会員フィシュ（📄 2022-11-30）は `Date d'entrée au sein du SIVCBD/ 2021`、`Label Biodyvin/ Labellisé Biodyvin`、`Code Adhérent/ 214` と刷る。2025 年の現行会員表（224 adhérents）にも `David Léclapart 51380 Trépail Champagne` が在る。**
> 🔴 **加入年は会員名簿の実測で 2021 年に挟み撃ちできた**: 📄 2013-06-18 会員頁（陽性対照 Fleury/Leflaive/Lahaye/Godmé/Pontet 全て在り）**不在** ／ 📄 `liste adhérents 2018-2019.pdf`（`pypdf` 抽出・対照 Fleury/Lahaye/Leflaive 在り）**不在** ／ 📄 `Liste adhérents mai 2020.xlsx`（`sharedStrings.xml` 直読・対照在り）**不在** ／ 📄 `Liste adhérents Mars 2021.pdf` **不在** ／ 📄 **`Liste des adhérents Biodyvin - Octobre 2021.pdf` に `Champagne David Léclapart 51380 Trépail Champagne 2021` —— 「Entrée dans Biodyvin」欄が `2021`。**
> 🔴🔴 **結論（3 軸で書く・`CDX-76`/`-90`）: **2012 収穫と 2015 収穫の時点で Biodyvin 認証は存在しない。**2015 収穫については Demeter France の掲載が事後 4 か月の snapshot で確認できる。**2012 収穫については、どの層でもビオディナミ認証を確認できていない（demeter.fr の当該頁は 2016 より前の snapshot が無い）。**
> ⚠️ **`CDX-111` の適用**: Biodyvin の 📄 2018-05-10 と 📄 2021-05-17 の「会員一覧」頁は **陽性対照が 1 つも通らない**（Fleury も Leflaive も無い＝一覧が別ファイルに外出しされている）。**この 2 枚を「不在の証拠」に使ってはならない。**上の判定には使っていない。
>
> 🔴 **② 有機（AB）認証は 2012・2015 の両方に日付が届く。しかも「その収穫を造った法人」は現在の法人ではない（`CDX-129`）。**
> 🏛 **RNE/INSEE: `DAVID LECLAPART` SIREN **421445362**（entreprise individuelle・`nature_juridique 1000`・NAF `01.21Z`・10 RUE DE LA MAIRIE 51380 TREPAIL）は **1999-01-01 設立 → 2021-09-10 廃止**（`etat_administratif: C`）。**これが 2012 年産・2015 年産を造った法人である。**
> 🏛 **現行法人は `COSMOS`（商号 `CHAMPAGNE DAVID LECLAPART`）SIREN **892168311**、SAS、**2020-12-18 設立**、活動開始 **2021-09-10**（＝ EI 廃止と同日）、代表 `LECLAPART DAVID MARCEL BERNARD`（1965-09 生）、`Président de SAS`。**
> 🏛 **Agence Bio には 2 レコードが在り、旧 SIRET 側が期間を証明している**:
> - 🏛 `numeroBio 146508` / SIRET **42144536200013**（＝旧 EI の établissement）: 認証機関 **Ecocert France `FR-BIO-01`**、**`dateEngagement 1999-03-18`**、`etatCertification: ARRETEE`、`dateArret: 2022-03-28`、`activites: Production + Préparation`、`productions: Raisin de cuve (AB) / Vins mousseux issus de raisin frais (AB) / Vins de raisin frais (AB)`。
> - 🏛 `numeroBio 40211` / SIRET **89216831100017**（＝現 SAS）: 同じく Ecocert `FR-BIO-01`、`dateEngagement 1999-03-18`、`etatCertification: ENGAGEE`、`dateNotification 2022-03-28`、`activites: Production + Préparation`。
> 🔴 **すなわち有機の関与は **1999-03-18 から今日まで中断なく**、**2012 と 2015 を完全に内包する**。`dateSuspension` は両レコードとも `null`。
> 🔴 **`CDX-118` の適用**: `activites` に **`Préparation` が入っている** ——「果実の出所」だけでなく「醸造・瓶詰め工程」も有機認証の scope 内である。négociant 型の落とし穴には当たらない。
> 🔴 **新しい罠（本 run で実測）**: **Agence Bio の `datePremierEngagement` は、そのレコードを持つ法人の設立年より 21 年古い。**現 SAS（2020 設立）のレコードが `1999-03-18` を刷る。**これを「その法人が 1999 年に存在した」と読むと誤る。**逆に、**廃止済み法人の有機履歴は後継法人のレコード側にしか見えないことがある**（旧 SIREN の siège SIRET `42144536200021` で引くと 0 件、établissement SIRET `…0013` で引くと当たる）。
>
> 🔴 **③ `Premier Cru` は法令本文で確認できた（§7b のハイフン正規化を適用済み）。**
> 🏛 **AOC Champagne cahier des charges（arrêté du 30 novembre 2022・JORF 2022-12-10・BO du MASA 2022-12-15、26 頁、md5 `9d1de818f35d26df8681556b62844d16`）第 II 章 c 項に `Trépail` が premier cru コミューンとして列挙されている。**同じ列挙は 🏛 INAO extranet の 2019-06-19 版（28 頁）にも在る。
> 🔴 **§7b の罠は本 PDF でも実在した**: 抽出テキストは `Villers-aux-Nœuds` の隣に `Viller s-Marmery` を、`Etrech y` を吐く。**`\s*-\s*` 正規化と空白除去を先に掛けなければ列挙の照合は落ちる。**本書の判定は正規化後の実測である。
> ⚠️ **`CDX-119`**: 2012 収穫・2015 収穫を支配した版そのものは取得していない。取得した 2 版（2019・2022）はいずれも Trépail を含み、当該条項は `usages locaux, loyaux et constants`（地方の慣行）に依拠する規定である。**「2012／2015 当時も同じだった」は蓋然性が高いが本 run では証明していない。**
>
> 🔴 **④ しかし「Brut Nature / Extra Brut の刷り分け」は決着していない —— これが本ドシエ最大の未解決点である。**
> 🔴 **メニューは `L'Aphrodisiaque` に `Brut Nature`、`L'Artiste` に `Extra Brut` と刷る。canonical も同じ割り当て（`Brut Nature — 0 g/L` ／ `Extra Brut — 0–2 g/L`）を持つ。**
> ⚠️ **ところが、造り手のラベル表記を示す一次資料に本 run では 1 枚も到達していない。**造り手のサイトが無く（上表）、🏛 TTB COLA は challenge で落ち（後述）、ラベル画像は 1 枚も取得できていない。🏢 ACB・Biodyvin・Demeter のフィシュはいずれも **キュヴェ名も dosage 表記も刷っていない**（`L'Aphrodisiaque` のセパージュだけが例外）。
> ⚠️ **さらに canonical 自身が内部矛盾している**: 同じ 2 レコードが本文で「全キュヴェをドザージュなしで瓶詰めする／全キュヴェを非ドゼ」と書きながら、片方の `dosage` に `0–2 g/L` を入れている。**0 g/L と 0–2 g/L は別の主張である。** → `## Canonical Conflict` C-3
> 🔴 **したがって本書は「メニューの刷り分けが正しい」とも「誤り」とも言わない。**割れたかどうかを判定する資料に**到達していない**、が実測の結論である。
>
> 🔴 **⑤ セクション配置（BLENDS / BLANC DE BLANCS）は片方だけ裏が取れた。**
> 🏢 **ACB フィシュ本文（原語）: `The l'aphrodisiaque cuvée is made from 80% chardonnay and 20% pinot noir, a reflection of its terroir.` → `L'Aphrodisiaque` は混醸であり、`BLENDS` への配置は正しい。**canonical の `Chardonnay 80% / Pinot Noir 20%` とも一致する。
> ⚠️ **`L'Artiste` が 100% Chardonnay であることは、🏛 にも 🏢 にも本 run で見つからなかった。**canonical と三次情報だけである。**`BLANC DE BLANCS` 配置は蓋然性が高いが未検証。** → §Open Questions
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ ① **ToS により辞退した経路が 2 本ある** —— Instagram `@champagnedavidleclapart` と Facebook `Champagne David Léclapart`（いずれも 🏢 Biodyvin 会員フィシュが公式連絡先として掲げている）。**この 2 本が、造り手の署名層に最も近い唯一の候補だった。**辞退により **L'Artiste のセパージュ・両キュヴェのラベル表記（Brut Nature / Extra Brut）・2012 と 2015 の収穫記述**が失われた。→ §Sources に URL 数と損失を記載。
> ⚠️ ② **🏛 TTB COLA は 4 クエリすべて challenge**（後述）。ラベル画像 0 枚。`CDX-86` の 1 session 1 枚ルールは、取得対象が存在しなかったため発動していない。
> ⚠️ ③ **2012 収穫時のビオディナミ認証状態は不明**（demeter.fr の当該頁は 2016 より前の snapshot が無い）。
> ⚠️ ④ **区画名・22 区画の内訳・樹齢・収量・熟成月数の一次資料は、どの層にも存在しない。**

---

## Identity

- **Canonical Name（canonical 実測）**: `David Léclapart`
- **🏛 登記上の名称**
  - 2012／2015 を造った法人: **`DAVID LECLAPART`**（SIREN `421445362`・EI・1999-01-01 → 2021-09-10）
  - 現行法人: **`COSMOS`**、商号 **`CHAMPAGNE DAVID LECLAPART`**（SIREN `892168311`・SAS・2020-12-18 設立）
- **🏛 SIRET**: 旧 `42144536200013`（établissement）／`42144536200021`（siège・2005-01-01 開設、2021-09-10 閉鎖）／現 `89216831100017`
- **🏛 Agence Bio numéro**: `146508`（旧）／ `40211`（現）
- **🏢 Biodyvin 会員番号**: `214`
- **Aliases**: `Champagne David Léclapart`（🏢 Biodyvin・ACB 表記）／ `COSMOS LECLAPART David`（🏛 Ecocert 表記）／ `Leclapart`（アクセント無し・🏛 登記形）
- ⚠️ **同姓の別法人（`CDX-43` の適用・すべて除外した）**
  - 🏛 `BERNARD LECLAPART`（SIREN `780442315`・Trépail・NAF `01.1G`・**1996-09-17 廃止**）→ 父。三次情報の「1996 年に父が死去」と廃止日が整合する。
  - 🏛 `LUCETTE LECLAPART (LAPOULLE)`（SIREN `412821449`・8 rue Saint Vincent Trépail・1996-09-18 開始 → 1997-12-31 廃止）→ 父の廃止翌日に開始しており、承継の中継法人と読める。**ただし続柄を述べる一次資料には到達していない。**
  - 🏛 HVE annuaire に **`SCEV FROMENTIN LECLAPART`（1 RUE PAUL DOUMER・51150 **BOUZY**・Viticulture・認証 2024-07-09）** —— **Trépail ではなく Bouzy の別法人**。本書の対象ではない。
- ⚠️ **綴りの揺れ**: 🏛 登記・Ecocert・Agence Bio はすべて **アクセント無しの `LECLAPART`**、🏢 ACB・Biodyvin・メニュー・canonical は **`Léclapart`**。matcher で正規化する場合は両形を等価にする必要がある。

## Overview

David Léclapart は、モンターニュ・ド・ランス東端のプルミエ・クリュ村 **Trépail** に約 3 ha を持つ小規模栽培家である（🏢 ACB フィシュ: `he works 3 hectares in Trépail, 1er cru`）。🏛 有機認証は **1999-03-18 の engagement 以来、中断なく継続**しており、認証機関は一貫して **Ecocert France（`FR-BIO-01`）**、scope は **栽培（Production）と醸造・調製（Préparation）の両方**である。ビオディナミについては認証主体が入れ替わっており、📄 **Demeter France の opérateurs 掲載（2016-04-14 → 2020-12-04）から、🏢 Biodyvin 加入（2021 年）へ移っている。**年産は 🏢 ACB フィシュの自己申告で **12 000 本**。🏢 フィシュは `This company no longer takes new customers` / `Visits for business purposes only` と明記する。

⚠️ **注意**: 上記のうち「約 3 ha」「12 000 本」「90% Chardonnay」は 🏢 機関フィシュが載せる**造り手の自己申告値**であり、区画登記や収穫申告で裏づけたものではない。

## History

- 🏛 **1996-09-17**: `BERNARD LECLAPART`（父）の事業が廃止される。
- 🏛 **1996-09-18 → 1997-12-31**: `LUCETTE LECLAPART (LAPOULLE)` の事業が Trépail 村内（8 rue Saint Vincent）で立ち上がり、1 年余で廃止。
- 🏛 **1999-01-01**: `DAVID LECLAPART`（EI）設立。
- 🏛 **1999-03-18**: Ecocert への有機 engagement（`datePremierEngagement`）。
- 🏢 **1998（ACB 申告）**: `Organic Certification commitment date : 1998`。⚠️ **🏛 の 1999-03-18 と 1 年ずれる。**
- 🏢 **2000（ACB 現行）／2001（ACB 2024 年版）**: `First certified organic harvest`。⚠️ **同一フィシュが 2024-08-09 の 📄 では `2001`、2026-08-08 の現行では `2000` と刷る（差分を実測）。**
- 🏛 **2005-01-01**: 旧法人の siège établissement（`…0021`）開設。
- 🏢📄 **2016-04-14 〜 2020-12-04**: Demeter France の opérateurs ディレクトリに `LECLAPART David / Viticulteur` として掲載。
- 🏛 **2020-12-18**: `COSMOS`（SAS）設立。
- 🏢 **2021**: Biodyvin 加入（`Date d'entrée au sein du SIVCBD/ 2021`）。📄 2021-03 の会員表に不在、📄 2021-10 の会員表に在り。
- 🏛 **2021-09-10**: 旧 EI 廃止、SAS が活動開始（同日）。
- 🏛 **2022-03-28**: Agence Bio の旧レコードが `ARRETEE`、新レコードが `dateNotification` を刻む（＝法人承継の反映）。
- ⚠️ **`Beaujeu の農業生物学校での研修` `1996 年に父が死去し母に請われて継いだ` などの伝記的事実は、🏢 ACB フィシュの本文（`he trained at the Beaujeu School of Agrobiology and returned to the domaine`）に一部あるが、**年号は書かれていない**。三次情報が刷る年号は本書に採らない。**

## Location

- 🏛 **住所**: `10 RUE DE LA MAIRIE, 51380 TRÉPAIL`（RNE・Agence Bio・Ecocert・🏢 ACB・🏢 Biodyvin の 5 経路すべてで一致）
- 🏛 **INSEE code commune**: `51580`（🏛 RNE と 🏛 Agence Bio が一致）
- 🏛 **AOC**: Champagne。**Trépail は cahier des charges 第 II 章 c 項の `premier cru` コミューン列挙に含まれる**（2022 版・2019 版の 2 版で確認）。
- 🏢 **Trépail の作付（Union des Maisons de Champagne 実測）**: `159 exploitants` ／ `Surface exploitée : 279,70 ha` ／ `254,10 ha de Chardonnay` ／ `25,60 ha de Pinots-Noirs`。**＝ Chardonnay が約 91%。**🔴 **canonical の `obp_note` が引く UMC 数値はこの実測と完全に一致した。**
- 🏢 **UMC は同頁で、Trépail の畑の一部が `Krug` `Moët & Chandon` `Mumm & Cie` の所有に属すると記す。**
- ⚠️ **🏢 ACB フィシュに載る座標 `49.0449670 - 3.9405680` は Trépail ではない**（🏛 RNE の Trépail は `49.107179635, 4.1795755734`、Agence Bio は `49.107165, 4.179621`）。**フィシュの座標欄は信用しない。**
- ❓ **22 区画という区画数、および区画名・面積内訳は、🏛 にも 🏢 にも存在しない。**canonical のみが持つ。

## Farming

**本ドシエで最も確度が高い節である。3 軸（scope × 有効日付範囲 × 法人）で書く。**

| 認証 | 機関 | 対象法人 | 有効期間（実測） | scope | 2012 収穫 | 2015 収穫 |
|---|---|---|---|---|---|---|
| 🏛 **有機（AB / EU）** | **Ecocert France `FR-BIO-01`** | 旧 EI `42144536200013` → 現 SAS `89216831100017` | **1999-03-18 engagement → 現在も `ENGAGEE`**（旧レコードは 2022-03-28 に `ARRETEE`＝承継） | `Production` ＋ `Préparation`。産品は `Raisin de cuve` `Vins mousseux issus de raisin frais` `Vins de raisin frais` がすべて `AB` | ✅ **届く** | ✅ **届く** |
| 🏢 **Demeter（ビオディナミ）** | Demeter France | `LECLAPART David` | 📄 **掲載確認 2016-04-14 → 2020-12-04**。現行ディレクトリには **不在**（4 語で検索・陽性対照通過） | ディレクトリ掲載は `Viticulteur`、`Production : Champagne, Coteaux Champenois rouge et blanc` | ❓ **不明**（2016 より前の snapshot が無い） | ✅ **事後 4 か月の snapshot で掲載を確認** |
| 🏢 **Biodyvin（SIVCBD）** | Biodyvin | `Champagne David Léclapart`（会員番号 214） | **2021 年加入**（会員フィシュの `Date d'entrée` 欄・📄 2021-03 不在／📄 2021-10 在り） | `Labellisé Biodyvin` | ❌ **届かない** | ❌ **届かない** |
| 🏛 **HVE** | — | — | **annuaire（2025-06-01 版）に不在** | — | — | — |

- 🏛 **HVE の実測**: `annuaire-des-exploitations-hve-juin-2025.csv`（3 240 226 byte、`latin-1` で decode、**`csv.reader(delimiter=';')` で 25 330 行**）。`Trépail` の行は **33 件**あるが Léclapart は無い。**陽性対照 `SAS T.P.A.`（`www.lOUIsjadot.com`・BEAUNE）は 1 行返る**（§7b が指定した生きた対照）。
- ⚠️ **`CDX-123`**: HVE も Biodyvin も Demeter も **任意登録**である。**不在は「取得できなかった」ではなく「その名簿に載っていない」までしか意味しない。**特に有機認証を持つ生産者が HVE を重ねて取る動機は薄く、HVE 不在に signal は無い。
- 🏢 **造り手の農法観（ACB フィシュ本文・原語）**: `Biodynamics alone fills him with joy in this quest… This agricultural philosophy enables him to realize and respect four principles: purity, energy, pleasure and ecology.` ／ `Through biodynamic viticulture, he helps the vines to be reborn and grow by solar and terrestrial forces`。
- 🔴 **📄 機関フィシュの差分（§7b の手法）**: ACB フィシュを 📄 2024-08-09 と現行（2026-08-08）で diff した結果、**`First certified organic harvest` が `2001` → `2000` に書き換わっている**（電話番号も `06 52 92 71 70` → `06 95 94 78 33` に変更、Presentation 本文は全面差し替え）。**同一機関の同一フィシュが、同じ生産者の認証開始年を 2 年のうちに変えている。**
- ⚠️ **したがって「初の有機認証収穫年」は 3 つの値が並立する**: 🏛 Agence Bio の engagement `1999-03-18` ／ 🏢 ACB 現行 `2000` ／ 🏢 ACB 2024 年版 `2001`。**本書はどれも断定しない。**

## Winemaking

⚠️ **本節は 70% バーの「後回し可」側であり、実際に一次資料がほぼ無い。**

- 🏛 **Agence Bio の `activites` に `Préparation` が入る** ＝ **醸造・調製工程まで有機認証の scope 内**。これは一次的に確かな唯一の醸造側事実である。
- 🏛 **Ecocert ポータルの活動区分**: `Agriculteur (production végétale), Fabricant & Transformateur`。認証は `Certification Agriculture biologique Europe (EU) 2018/848` の **1 件のみ**（＝ Ecocert 側にビオディナミ認証は登録されていない）。
- 🏢 **Demeter France の掲載産品**: `Champagne, Coteaux Champenois rouge et blanc` —— **スティルの Coteaux Champenois を赤・白ともに造る**ことが機関側で確認できる。🏢 ACB も `which he vinifies in Champagne and in coteau champenois in certain years` と書く。
- ❓ **古樽発酵・自生酵母・MLF・無清澄無濾過・シュール・リー月数・亜硫酸量** は、canonical と三次情報にしか存在しない。🏛 にも 🏢 にも 1 語も無い。**本書では未検証として扱う。**
- ⚠️ **canonical の「シュール・リー約 36 ヶ月」は canonical 自身が `(figure published by the importer)` と注記している** ——**輸入元由来＝三次**である。

## Style

- ⚠️ **第三者評価・テイスティング記述は、公式ソースのみという規則の下では採れない。**canonical の `tasting` / `points`（93 / 96）の出所は本 run で追跡していない。
- 🏢 **造り手側の様式観として引けるのは ACB フィシュの 1 文だけ**: `He avoids any oenological technology that might amputate, injure or disguise the soul of his wine. Only the alchemy of terroir, climate, grape variety and man's work stimulates his winemaking spirit.`
- 🏢 **地勢的文脈**: UMC の実測どおり Trépail は Chardonnay が約 91% を占める。**ピノ・ノワールの山（モンターニュ・ド・ランス）の中の Chardonnay 村**という位置づけは 🏢 UMC の数値で裏が取れる。

## Important Cuvées

| キュヴェ | OBP 行 | canonical id | 🏛/🏢 で裏づいたこと | 未検証 |
|---|---|---|---|---|
| **L'Aphrodisiaque 2012** | `obp-beverage-2026-08:522bf31b63`（`BLENDS`・`Premier Cru Brut Nature`・$900） | `leclapart-aphrodisiaque-2012` | 🏢 **セパージュ `80% chardonnay / 20% pinot noir` を ACB フィシュ本文が明記**（＝ `BLENDS` 配置は正しい）。🏛 Trépail の `premier cru` 資格は CDC 本文で確認 | ⚠️ **ラベルの `Brut Nature` 表記そのもの。**⚠️ 2012 が初ヴィンテージであること。⚠️ 「不作で全収穫をまとめた」という成立経緯。⚠️ 「父へのオマージュ」。**いずれも canonical と三次のみ** |
| **L'Artiste 2015** | `obp-beverage-2026-08:9d11a6b5c2`（`BLANC DE BLANCS`・`Premier Cru Extra Brut`・$550） | `leclapart-lartiste-2015` | 🏛 Trépail の `premier cru` 資格。🏛 有機認証が 2015 収穫に届くこと。🏢📄 2015 収穫時点で Demeter France 掲載 | ⚠️ **キュヴェ名 `L'Artiste` の存在自体を示す 🏛/🏢 資料に到達していない。**⚠️ 100% Chardonnay。⚠️ ラベルの `Extra Brut` 表記 |

🔴 **matcher の `exact` / `confidence 1.0`（1 行目）についての実測所見**
- ✅ **正しい部分**: 生産者名の一致は正しい。canonical に 2012 が実在するのも正しい。セクション `BLENDS` も 🏢 で裏づいた。
- ⚠️ **`exact` が保証していない部分**: 「メニューの `Brut Nature` が造り手のラベル表記と一致する」ことは、matcher は一度も検証していない（canonical 側の `name` は `L'Aphrodisiaque Premier Cru` であり **dosage 語を含まない**）。**`exact` は「トークン集合が一致した」以上を主張していないのに、`1.0` という数値がそれ以上に読める。**`CDX-26`/`CDX-87`/`CDX-61` と同型の危険は本件でも残っている。
- 🔍 **なお 2 行目が `alias` / 0.9 になっているのは、canonical の `name` に `Blanc de Blancs Extra Brut` が入っているためであり、情報量としてはむしろ 2 行目のほうが多い。**「confidence が低い行のほうが検証材料が多い」という逆転が起きている。

## Staff Notes

**芯 3 点**

1. **「トレパイユは、ピノの山の中にある白ぶどうの村です。」** —— 🏢 UMC の公式数値で、村の作付 279.70 ha のうち 254.10 ha が Chardonnay（約 91%）。モンターニュ・ド・ランスと聞いてピノを想像するお客様に、最初に置ける一言。**数字まで言えるのはここだけ。**
2. **「有機は 1999 年から途切れずに続いています。エコセール認証で、畑だけでなく醸造工程まで認証の範囲に入っています。」** —— 🏛 Agence Bio の実測（engagement 1999-03-18、`Production` ＋ `Préparation`、中断なし）。**2012 年産も 2015 年産も、この期間の中にある。**
3. **「ビオディナミの認証団体は 2021 年に変わりました。今のこの造り手はビオディヴァンです。」** —— 🏢 Biodyvin 会員番号 214、`Date d'entrée 2021`。**2015 年産のボトルを説明するときは「当時はデメターの一覧に載っていた」という言い方になる。**現在形で「デメター認証です」と言うと、今日の事実としては誤りになる。

⚠️ **言ってはいけないこと**

1. ⚠️ **「デメター認証です」と現在形で言わない。** 🏢 Demeter France の現行会員検索は 4 つの表記すべてで 0 件（陽性対照は通過）。現在のビオディナミ認証は Biodyvin である。
2. ⚠️ **「ビオディナミ認証を 1998 年から持っています」と言わない。** 認証の日付が実測で確認できるのは **有機（1999-03-18〜）** であって、ビオディナミの認証掲載は **2016 年以降**しか確認できていない。
3. ⚠️ **「ブリュット・ナチュールです／エクストラ・ブリュットです」とラベル表記を断定しない。** メニューと canonical はそう刷るが、**造り手のラベル表記を示す資料に本 run では到達していない。**「ドザージュを加えないスタイルと言われています」までにとどめる。
4. ⚠️ **「ラルティストはシャルドネ 100% です」と断定しない。** 🏛/🏢 で裏が取れていない（ラフロディジアックの 80/20 だけが裏づけ済み）。
5. ⚠️ **「年産 12 000 本」「3 ha」「22 区画」を公式数値として言わない。** 前 2 つは 🏢 機関フィシュ上の**自己申告**、22 区画は canonical のみ。「およそ」を付ける。
6. ⚠️ **「1996 年にお父様が亡くなって継いだ」と物語らない。** 🏛 登記は父 `BERNARD LECLAPART` の廃止が 1996-09-17 であることしか示さない。**死亡の事実を示す一次資料には到達していない。**
7. ⚠️ **「公式サイトに書いてあります」と言わない。** この造り手に公式サイトは存在しない（候補ドメイン 12 本すべて Archive に 0 件、連絡先は ISP メール）。
8. ⚠️ **ブジーの `SCEV FROMENTIN LECLAPART` と混同しない。** 同姓の別法人が Champagne 内に実在する。
9. ⚠️ **「アメリカでラベル登録されていない」と言わない。** 🏛 TTB COLA は本 session で **challenge により未取得**であって、**未登録の確認ではない。**

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は記入しない。 -->

## Canonical Conflict

**C-1 — `leclapart-lartiste-2015` が現在形で主張する「デメター認証」**

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `C-1` |
| **なぜ衝突に見えるか** | canonical `leclapart-lartiste-2015.winemaking` は `ビオディナミ農法（デメター認証）`、`winemaking_en` は `Biodynamic farming (Demeter certified).`、`tags` に `Biodynamic` を持つ。一方、同一生産者のもう 1 レコード `leclapart-aphrodisiaque-2012` は `1998年に有機への転換を表明し、2000年の収穫から認証を得ている（AB／エコセール認証）` と書き、**デメターに一切触れない**。同じ造り手の 2 レコードが別の認証体系を主張している。 |
| **evidence** | 🏢 Demeter France 現行会員検索: `leclapart` `cosmos` `trepail` `trépail` すべて 0 件／陽性対照 `frick`・`champagne`（9 件）・`fleury`・`david` は返る。🏢📄 demeter.fr `/operateurs/leclapart-david/` は snapshot 6 本・全 200・**2016-04-14 → 2020-12-04 で途切れる**。🏢 Biodyvin 会員フィシュ `Date d'entrée au sein du SIVCBD/ 2021`・`Code Adhérent/ 214`・2025 年 224 名の現行表に在籍。📄 Biodyvin 会員表 2013／2018-2019／2020-05／2021-03 に不在（各回とも陽性対照通過）、2021-10 に在り。 |
| **OBP への影響** | `9d11a6b5c2`（L'Artiste 2015・$550）の説明文が **現在形で誤る**。2015 年産に限れば「当時デメターに掲載」は支持されるが、**造り手の現況を語る文としては誤り**。1 行目（2012）は逆に、当時のビオディナミ認証が未確認のまま `Biodynamic` タグを持つ。 |
| **推奨解決策（実行しない）** | ①ビオディナミ認証をレコード単位のブール値ではなく **「機関 × 期間」** で保持する。②`leclapart-lartiste-2015` の `Demeter certified` を **`Demeter France opérateurs 掲載（2016-04〜2020-12 で確認）`** に置換。③`Biodyvin（2021〜）` を生産者レベルに別途保持。 |
| **confidence** | **high**（Demeter の現行不在・Biodyvin の加入年ともに陽性対照付きの実測。ただし「2012 年当時のビオディナミ認証」は未確認のまま残る） |

**C-2 — 有機認証の開始年が 3 値ある**

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `C-2` |
| **なぜ衝突に見えるか** | canonical は `1998年に有機への転換を表明し、2000年の収穫から認証を得ている`。🏛 Agence Bio は `dateEngagement / datePremierEngagement = 1999-03-18`。🏢 ACB フィシュは `commitment 1998` ＋ `first certified organic harvest 2000`（現行）だが、📄 2024-08-09 版の同フィシュは **`2001`** と刷る。 |
| **evidence** | 🏛 `opendata.agencebio.org` の 2 レコード（`numeroBio 40211` / `146508`）がともに `1999-03-18`。📄 ACB フィシュの diff（2024-08-09 → 2026-08-08）で `2001` → `2000` の書き換えを実測。 |
| **OBP への影響** | 直接の実害は小さいが、**両 OBP 行の説明文が「2000 年収穫から」を断定している**。1 年ずれた値が接客で使われる。 |
| **推奨解決策（実行しない）** | `1999-03-18（Agence Bio engagement）` を 🏛 の値として保持し、`2000` は 🏢 自己申告として別フィールドに落とす。**単一値に潰さない。** |
| **confidence** | **high** |

**C-3 — 「全キュヴェ非ドゼ」と `Extra Brut — 0–2 g/L` の同居**

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `C-3` |
| **なぜ衝突に見えるか** | `leclapart-aphrodisiaque-2012` は本文で `全キュヴェをドザージュなしで仕上げる`、`leclapart-lartiste-2015` も `every cuvée bottled without dosage` 相当の記述を持つ一方、後者の `dosage` フィールドは **`Extra Brut — 0–2 g/L`**。`0 g/L` と `0–2 g/L` は両立しない。OBP メニューも同じ割り当て（Brut Nature / Extra Brut）で刷られている。 |
| **evidence** | canonical 2 レコードの実測（`dosage` フィールドと `description`/`winemaking` 本文）。🏛/🏢/📄 のいずれにも **造り手のラベル表記を示す資料が無い**（造り手サイト不在、COLA challenge、機関フィシュは dosage 無記載）。 |
| **OBP への影響** | メニューの `Brut Nature` / `Extra Brut` の刷り分けが正しいかを**判定できない**。ソムリエが客に断定した場合、誤りのリスクが残る。 |
| **推奨解決策（実行しない）** | ラベル実物（TTB COLA の label 画像、または輸入元の背ラベル）が取れるまで `dosage` を **`未確認`** に落とす。少なくとも 2 レコード間で矛盾する値を並存させない。 |
| **confidence** | **medium**（矛盾の存在は確実。どちらが正しいかは未確認） |

**C-4 — `appellation_id` が両レコードとも `null`**

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `C-4` |
| **なぜ衝突に見えるか** | 🔍 canonical の他の Champagne レコード（例 `gosset-excellence-brut`）は `appellation_id: "appellation:champagne"` を持つが、Léclapart の 2 件は **ともに `null`**。 |
| **evidence** | canonical 実測。 |
| **OBP への影響** | アペラシオン単位の集計・絞り込みから 2 本が落ちる。 |
| **推奨解決策（実行しない）** | `appellation:champagne` を付与（🏛 CDC で Trépail が AOC Champagne 内の premier cru コミューンであることは確認済み）。 |
| **confidence** | **high** |

## Sources

**取得日は全て 2026-08-08（JST/EDT 実測 `Sat Aug 8 19:24:47 EDT 2026`）。キャッシュは `research/producers/_sources/david-leclapart/` に byte 無改変で保存。**

### 🏛 公的登記（INSEE / RNE）
- `https://recherche-entreprises.api.gouv.fr/search?q=leclapart&code_postal=51380&per_page=25` → **4 法人**（`rne_leclapart_51380.json`）
- 個別: `rne_421445362.json` / `rne_892168311.json` / `rne_780442315.json` / `rne_412821449.json`
- **陽性対照**: `q=leclapart&code_postal=51380` が 4 件返ること自体が対照（0 件ではない）。**陰性対照**: 🔴 §7b のとおり **`code_commune` 指定での照会は避けた**（推測すると 0 件を返す）。NAF `01.21Z` ＋ 名称で引いている。

### 🏛 Agence Bio（opendata）
- `https://opendata.agencebio.org/api/gouv/operateurs/?numeroBio=40211` → 1 件（`ab_40211.json`・1 861 B）
- `https://opendata.agencebio.org/api/gouv/operateurs/?siret=42144536200013` → 1 件（`ab_siret_42144536200013.json`・1 842 B）
- `…?siret=42144536200021` → **0 件**（24 B・`{"nbTotal":0,"items":[]}`）→ **同一法人でも établissement を変えると落ちる**ことの実測
- **陰性対照**: `…?numeroBio=99999999` → `[]`（2 B）
- ⚠️ `opendata.agencebio.org/robots.txt` は content-signal 方式の宣言のみで、API パスの `Disallow` は無い。

### 🏛 Ecocert 証明書ポータル
- `https://certificat.ecocert.com/entreprise/E83AAA85-BD30-4E92-8865-6AFD7BCFF526` → HTTP 200・36 769 B（`ecocert_cosmos.html`）。`COSMOS LECLAPART David` / `Agriculteur (production végétale), Fabricant & Transformateur` / 認証 **1 件**（EU 2018/848）
- `robots.txt` に `Disallow` 無し（Sitemap のみ）

### 🏛 AOC Champagne cahier des charges
- `https://info.agriculture.gouv.fr/boagri/document_administratif-3b36a01e-8edd-4742-ade7-fbd3251816c4/telechargement` → HTTP 200・**954 359 B**・26 頁・**md5 `9d1de818f35d26df8681556b62844d16`**（`cdc_champagne_20221215.pdf`）。**本文冒頭で AOC 名 `« CHAMPAGNE »` を実読して別 AOC でないことを確認**（`D-2026-08-08-03`）
- `https://extranet.inao.gouv.fr/fichier/PNOCDCAOC-Champagne-20190619.pdf` → HTTP 200・568 833 B・28 頁（`cdc_champagne_20190619.pdf`）
- 🔴 **§7b の適用**: 抽出テキストに `Viller s-Marmery` `Etrech y` のような空白注入が実在。`\s*-\s*` 正規化後に `Trépail` を照合した。
- ⚠️ **`CDX-119`**: 2012／2015 を支配した版は未取得。

### 🏛 HVE annuaire
- `https://www.data.gouv.fr/api/1/datasets/annuaire-des-exploitations-certifiees-haute-valeur-environnementale/` → 資源一覧（`hve_ds.json`・11 500 B）
- `https://static.data.gouv.fr/resources/…/annuaire-des-exploitations-hve-juin-2025.csv` → **3 240 226 B**（`hve_juin2025.csv`）。**`latin-1` で明示 decode ＋ `csv.reader(delimiter=';')` で 25 330 行**（`CDX-98`・`CDX-78`: grep は使っていない）
- **陽性対照**: `SAS T.P.A.`（`www.lOUIsjadot.com`・BEAUNE）1 行 —— §7b が指定した生きた対照。⚠️ `LEFLAIVE` は使っていない。
- 結果: `Trépail` 33 行に Léclapart 無し。`LECLAPART` を含むのは `SCEV FROMENTIN LECLAPART`（BOUZY）1 行のみ。

### 🏛 TTB COLA —— 🔴 **本 session も challenge。「未取得」であって「未登録」ではない。**
- **陽性対照** `https://www.ttb.gov/` → HTTP 200・**118 518 B**・md5 `a249a98fc1f91a29506ff5dbce337672`（`ttb_control.html`）
- 4 クエリ（`publicSearchColasBasicProcess.do`・**日付で絞っていない**・`D-2026-08-08-02` 準拠）:

| brandName | HTTP | byte | md5 | support ID |
|---|---|---|---|---|
| `LECLAPART` | 200 | 40 444 | `7d53052f3696761f3f64d922fccc1345` | `5964387807086097705` |
| `DAVID LECLAPART` | 200 | 47 160 | `75dd40772e1b9e348ff1bf29284c621f` | `5964387807089174443` |
| `L ARTISTE` | 200 | 46 888 | `79f24d347f2dd07ce964c4de0fb9a90d` | `5964387807083699848` |
| `APHRODISIAQUE` | 200 | 51 644 | `8fb47d13e500c879e2cd90bd579ebcb1` | `5964387807089174475` |

- 🔴🔴 **§7b の md5 テストへの重要な訂正（本 run で実測）**: **「全クエリの md5 と byte 数が違えば検索が走っている」は成立しない。**4 クエリはすべて md5 も byte 数も相異なるが、**body は全て CAPTCHA challenge** であり、差分の実体は **リクエストごとに変わる `support ID` 文字列**である。**md5 の相異は検索実行の証拠にならない。body 中の `Please enable JavaScript` / `support ID` を実読するしかない。**
- **label 画像 0 枚**（取得対象に到達していないため。`CDX-86` の 1 session 1 枚ルールは未発動）

### 🏢 Association des Champagnes Biologiques（ACB）
- `https://champagnesbiologiques.fr/en/champagne-david-leclapart-gb/` → HTTP 200・**193 832 B**・md5 `25803dab68a4d0ff209524d698f0501f`（`champagnesbio_leclapart_en.html`）
- 📄 `http://web.archive.org/web/20240809215709id_/https://champagnesbiologiques.fr/en/champagne-david-leclapart-gb/` → 176 948 B（`acb_2024.html`）。**CDX の `original` を逐語で使用**（§7b）
- **diff 実測**: `First certified organic harvest` `2001` → `2000`、電話 `06 52 92 71 70` → `06 95 94 78 33`、Presentation 本文が全面差し替え
- `robots.txt`: `User-agent: * / Disallow:`（全面許可）

### 🏢 Biodyvin（SIVCBD）
- `https://www.biodyvin.com/fr/liste-des-membres-biodyvin.html` → HTTP 200・114 521 B（`biodyvin_membres.html`）。`224 adhérents en 2025`。**`David Léclapart / 51380 / Trépail / Champagne` を実測**
- 📄 会員フィシュ `http://web.archive.org/web/20221130132536id_/http://www.biodyvin.com/fr/nos-adherents/321-champagne-david-leclapart.html` → 16 755 B（`biodyvin_leclapart_2022.html`）。`Date d'entrée au sein du SIVCBD/ 2021`、`Code Adhérent/ 214`、`Vignerons/ David et Carole LECLAPART`
- 📄 会員表の時系列（**各回とも陽性対照 `Fleury` `Lahaye` `Leflaive` を確認**）:
  - `20130618054218` `/fr/nos-adherents.html`（75 161 B）→ **不在**（対照 5/5 通過）
  - `liste adhérents 2018-2019_2.pdf`（129 011 B・`pypdf`）→ **不在**（対照通過）
  - `Liste adhérents mai 2020_6.xlsx`（22 681 B・`zipfile` ＋ `sharedStrings.xml` 直読）→ **不在**（対照通過）
  - `Liste adhérents Mars 2021_1.pdf`（100 974 B）→ **不在**（対照通過）
  - `Liste des adhérents Biodyvin - Octobre 2021_1.pdf`（135 867 B）→ 🔴 **在り**（`Champagne David Léclapart 51380 Trépail Champagne 2021`）
- 🔴 **陽性対照が落ちた 2 枚（使用禁止として明記）**: `20180510083331` と `20210517030754` の `/fr/liste-des-membres-biodyvin.html`（10 582 B / 12 764 B）は **会員名が 1 件も含まれず、Fleury も Leflaive も返らない**。**`CDX-111` によりこの 2 枚を不在の証拠に使っていない。**
- ⚠️ `robots.txt` は Sitemap 行のみ（`Disallow` 無し）

### 🏢 Demeter France
- 現行会員検索 `https://www.demeter.fr/?s=<q>`: `leclapart` **0 件** / `cosmos` **0 件** / `trepail` **0 件** / `trépail` **0 件**
- **陽性対照**: `frick` → `SAS PIERRE FRICK` ／ `champagne` → Champagne 会員 9 件（Schreiber・Rodez・Poissinet・Michel Parmantier・Lancelot Wanner・Gonde Rousseaux・Fleury・Couché・Charpentier）／ `fleury` → 4 件 ／ `david` → 4 件
- ⚠️ **WP REST（`/wp-json/wp/v2/search`・`/wp-json/wp/v2/produits`）は会員 post type を返さない**（`frick` でも 0 件）。**`CDX-114` 型の「認証機関の製品リスト」は demeter.fr には存在しない**（`produits` は `Vins, bières et spiritueux` 等のカテゴリ 5 件のみ）。**この経路で `L'Aphrodisiaque` / `L'Artiste` の 🏛 側裏づけを取ろうとしたが、リストそのものが存在しなかった。**
- 📄 `http://web.archive.org/web/20160414003750id_/http://www.demeter.fr/operateurs/leclapart-david/` → HTTP 200・21 728 B（`demeter_operateur_2016.html`）
- 📄 CDX `demeter.fr/operateurs/leclapart-david/` → **snapshot 6 本・全 200**: `20160414003750` `20190817110856` `20191013230640` `20191209185256` `20200920212447` `20201204120125`
- `robots.txt`: `Disallow: /wp-content/uploads/wpforms/` のみ

### 🏢 Union des Maisons de Champagne
- `https://maisons-champagne.com/fr/commune/trepail` → HTTP 200・23 849 B（`umc_trepail.html`）。`159 exploitants` / `279,70 ha` / `254,10 ha de Chardonnay` / `25,60 ha de Pinots-Noirs` / `Code Commune : 51580`
- `robots.txt`: `Disallow: /local/` のみ（本 URL は対象外）

### 📄 Internet Archive CDX
- `cdx_leclapart.com.json` ほか **候補ドメイン 12 本・全て 3 B（`[]`）**
- `cdx_champagnesbiologiques.json`（436 959 B・2 000 行 cap）／ `cdx_biodyvin.json`（284 880 B・1 260 行）／ `cdx_biodyvin_1216.json`（261 709 B・1 431 行）／ `cdx_demeter.json`（1 006 960 B・5 000 行 cap）／ `cdx_demeter_leclapart.json`（1 121 B・6 行）
- 🔴 **archive 本文の取得は `web.archive.org/web/<ts>id_/<original>` 形式で、CDX の `original` を逐語で使用**（§7b）。`args` を落とした形は使っていない。

### 🔴 ToS により辞退した URL（`D-2026-08-06-12` / `CDX-45`・現行運用＝辞退）

| 辞退した経路 | URL 数 | 失われた具体的な情報 |
|---|---|---|
| **Instagram `@champagnedavidleclapart`** | **1**（プロフィール。投稿数は未計測のため 1 と数える） | 🔴 **本生産者にとって唯一の「造り手の署名層」候補。**L'Artiste のセパージュ、両キュヴェのラベル表記（`Brut Nature` / `Extra Brut`）、2012・2015 の収穫記述、瓶詰め・デゴルジュマン日付。**§④ の未決着はこの辞退に直結する。** |
| **Facebook `Champagne David Léclapart`** | **1** | 同上（🏢 Biodyvin フィシュが公式連絡先として掲げている） |
| **合計** | **2** | —— |

⚠️ **なお ToS 由来ではないが、🏛 TTB COLA の challenge により追加で 4 クエリ分の結果とラベル画像すべてを失っている（上表）。**
⚠️ **小売・評論・ブログ（三次）は、事実の根拠として 1 件も使用していない。**⚠️ 節の記述は「canonical と三次にしか無い」という不在の記録であって、三次を根拠にしたものではない。

## Confidence

- **`reached_70`: true**
- **`estimated_completeness`: 78%**
- **`confidence`: medium-high**

| 節 | 完成度 | 根拠と欠落 |
|---|---|---|
| Identity | **95%** | 🏛 登記 4 法人・2 SIRET・2 Agence Bio 番号・Biodyvin 会員番号まで実測。同姓 3 法人を除外理由付きで列挙 |
| Overview | **85%** | 🏛/🏢 のみで構成。ha・本数は自己申告と明記 |
| History | **80%** | 🏛 登記日付で骨格が組めた。伝記的細部（就農経緯の年号）は欠落 |
| Location | **90%** | 🏛 CDC で premier cru を確認、🏢 UMC で村の作付実数。区画内訳が欠落 |
| **Farming** | **90%** | **3 軸表が完成。有機は 2012／2015 に届くと確定。ビオディナミは 2021 の切替を実測。2012 のビオディナミ状態のみ未確認** |
| Winemaking | **35%** | 🏛 は `Préparation` の 1 点のみ。醸造の実務値は全て未検証 |
| Style | **25%** | 公式ソース制約下で第三者評価を採れない |
| Important Cuvées | **60%** | L'Aphrodisiaque のセパージュのみ 🏢 で裏づけ。**dosage 表記と L'Artiste の構成が未検証** |
| Staff Notes | **90%** | 芯 3 点 ＋ ⚠️ 9 項目 |
| Canonical Conflict | **90%** | 4 件を 6 項目形式で escalate |

## Open Questions

1. ❓ **`L'Aphrodisiaque` と `L'Artiste` のラベル上の dosage 表記は実際に何か。**メニューと canonical は `Brut Nature` / `Extra Brut` と刷り分けるが、造り手側の表記を示す資料に到達していない。**解決経路: 🏛 TTB COLA の label 画像（次バッチで再試行）、または輸入元の背ラベル。**
2. ❓ **`L'Artiste` は本当に 100% Chardonnay か。**🏛/🏢 に記述が無い。`BLANC DE BLANCS` 配置の当否がこれに依存する。
3. ❓ **2012 収穫時点でビオディナミの認証（Demeter France 掲載）は有効だったか。**demeter.fr の当該頁は 2016-04-14 が最古の snapshot。**解決経路: 2010–2015 の demeter.fr 会員一覧の archive（本 run では CDX 照会が接続失敗で完了しなかった）。**
4. ❓ **有機の「初認証収穫年」は 1999 / 2000 / 2001 のどれか。**3 値が並立している（`C-2`）。
5. ❓ **なぜ 2021 年に Demeter から Biodyvin へ移ったのか。**時期が SAS `COSMOS` 設立（2020-12-18）・EI 廃止（2021-09-10）と重なる。**法人再編と認証機関の切替が同じ動きの一部である可能性があるが、本 run では相関しか観測していない。**
6. ❓ **`22 区画`・`3 ha` の区画別内訳。**🏛 にも 🏢 にも無い。
7. ❓ **`Vignerons/ David et Carole LECLAPART`（🏢 Biodyvin 2022）と `David et Martin Léclapart`（🏢 ACB 現行）の差は何か。**世代交代か配偶者表記かを示す資料に到達していない。**`CDX-130` と同型（一族の世代差で表記が割れる）の危険があるため、matcher 側でも留意が要る。**
