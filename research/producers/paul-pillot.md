# Paul Pillot

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔴 **canonical にこの生産者のレコードは 1 件も存在しない。**
> **928 レコードの export 全体を機械走査し、`producer` 完全一致（`Paul Pillot`）0 件、
> レコード全文への部分一致でも文字列 `pillot` は 0 件であることを実測した。OBP は 3 行。
> すなわち 3 行すべてが canonical の「欠落（gap）」である。**
> 🔒 **gap は conflict ではない（`CDX-23`・Abreu 先例）。canonical も `REGISTER.md` も intake も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— 🔴 **本書では「生産者ドメイン `domainepaulpillot.com` から配信されていた 2005〜2015 年の HTML」のみが該当する。現行の公式資料は 1 件も存在しない**
> `🏛` **公的登録簿／規制一次資料** —— **INSEE-SIRENE（`recherche-entreprises.api.gouv.fr`）／Agence Bio opendata／INAO cahier des charges（Chassagne-Montrachet・Saint-Aubin・Bourgogne・Bourgogne aligoté）／Verisign RDAP・AFNIC RDAP／DNS**
> `📄` **生産者著作だが生産者ドメイン外で配信されている資料**（**本書では 0 件**）
> `⚠️` **出典間で食い違い／出典が沈黙している／第三者の主張であって未確認** —— 🔴 **村の syndicat（`chassagne-montrachet.fr`）は法定表示を持たないため Batch 8 の Niellon 先例に従い `⚠️` を上限とする。本件では内容が空でもある**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-06 ／ 🔴 **一次資料: 存在しない。**
> 🔴 **生産者は現在ウェブ上に一切の資料を公表していない。**
> **本書の実質は ①🏛 INSEE-SIRENE の法人登記 ②🏛 Agence Bio の「不在」（陽性対照つき）③🏛 INAO の cahier des charges
> ④✅ 2005〜2015 年に生産者ドメインが配信していた HTML の `<meta>` と `<noembed>` —— この 4 つだけである。**
>
> ---
>
> 🔴 **本ドシエ最大の収穫 ① —— 「何も公表していない」の形（shape）を、DNS まで降りて正確に特定した。**
> 🔴 **Batch 11 が列挙した 6 形のどれとも完全には一致しない。第 7 の形である。**
> 🏛 **ドメイン `domainepaulpillot.com` は 2005-05-18 登録・2027-05-18 満了・最終更新 2026-04-17（Verisign RDAP、レジストラ Gandi）。21 年間、継続的に更新され続けている。**
> 🏛 🔴 **しかし現在このドメインは HTTP で全パス `404` を返す。**返しているのは OVH の `Site not installed` ページである（実測 IP `213.186.33.19`、`/`・`/robots.txt`・`/francais.htm`・`/english.htm`・`/intro.swf` すべて `404`、本文 4959 バイトで同一）。**HTTPS は接続自体が成立しない。**
> 🏛 🔴 **決定的なのは MX と TXT である。`MX = 0 domainepaulpillot-com.mail.protection.outlook.com`、`TXT = "v=spf1 include:spf.protection.outlook.com -all"` および `"MS=ms22178102"`。**
> 🔴 **すなわちこのドメインは Microsoft 365 のメールドメインとして現役で運用されている。SPF は `-all`（ハードフェイル）で、`MS=` はテナント検証トークンである。**
> 🔴 **結論：「ドメインを手放した」のでも「更新を忘れた」のでもない。**
> 🔴 **生産者はドメインを保有し、料金を払い、業務メールに使い続けたうえで、ウェブサイトだけを 10 年以上再公開していない。**
> → §Sources・§Canonical Conflict ②
>
> 🔴 **本ドシエ最大の収穫 ② —— かつては公表していた。ただしそれは Flash サイトであり、内容部分は現存しない。**
> 🏛 **Internet Archive の CDX をドメイン全体で走査（`CDX_full.txt` 316 行）。**
> 🔴 **`200` を返す HTML の最後の捕獲は `2015-10-31`（`/`）と `2015-11-01`（`/francaisun.htm`）。2016 年以降 2025 年まで、捕獲はすべて `404` である。**
> ✅ 🔴 **2015 年の `english.htm` / `francais.htm` を実読した。中身は 900×550 の Flash オブジェクト 1 個だけで、HTML には本文が無い（`site.swf` / `siteen.swf` を埋め込むだけ）。**
> 🔴 **`siteen.swf` を Wayback から取得し文字列抽出したが、含まれていたのはナビゲーションの参照先だけである ——
> `tonton/lesvinsen.swf`（ワイン）／`tonton/actu.swf`（ニュース）／`tonton/contacten.swf`（連絡先）／`tonton/importateursen.swf`（輸入元）／`photo.swf`。**
> 🔴 **すなわち `siteen.swf` は外枠にすぎず、ワインの記述は別 SWF に入っていた。そしてその `tonton/*.swf` は Internet Archive に 1 件も捕獲されていない**（キャッシュの CDX はドメイン全体走査であり、`robots.txt` と `favicon.ico` まで含むのに `tonton/` は 0 件）。
> 🔴 **したがって Flash サイトの本文は、いかなる経路でも復元できない。**
> ⚠️ **本日、CDX を再走査して独立に再確認しようとしたが Internet Archive が `429 Too Many Requests` を返した（`CDX_RETRY_429_ratelimited.txt`）。この否定はキャッシュ済み `CDX_full.txt` に依拠しており、本日の再確認は取れていない。**
> → §History・§Sources
>
> 🔴 **本ドシエ最大の収穫 ③ —— 生産者が自ら名を挙げた畑の一覧が、2015 年の `<meta>` と `<noembed>` の中に残っていた。**
> ✅ 🔴 **生産者ドメインが配信していた HTML のキーワード欄（仏英とも同文）：**
> **`Roman[é]e, Grandes Ruchottes, Les cailleret, La Grandes Montagne, Les Champs gains, Mazures, Les Charmois, Chardonnay, Bourgogne Aligot[é], Clos Saint-Jean, Vieilles vignes`**
> 🔴 **OBP 3 行のうち 2 行（`Charmois` / `Clos Saint Jean`）が、生産者自身の 2015 年の記述にそのまま現れる。**
> 🔴 **かつ生産者自身は `Clos Saint-Jean` と**ハイフン付きで**書いている。メニューの `Clos Saint Jean` はハイフンを落とした形である。**
> ⚠️ 🔴 **ただしこれは `<meta name="keywords">` である。厳重な但し書きが要る：**
> ⚠️ **①同じ欄に `grand Cru` `Grand cru paul pillot` が入っているが、Paul Pillot は特級畑を持たない（後述）。SEO の詰め込みが実在する。**
> ⚠️ **②`achat vin chassagne Montrachet` `vente vin chassagne` といった検索語も同居する。これはラインナップ表ではない。**
> ⚠️ **③最新でも 2015 年の記述であり、OBP の 2023 年産から 8 年以上前である。現在の所有畑を証明しない。**
> → §Important Cuvées・§Staff Notes ①②
>
> 🔴 **本ドシエ最大の収穫 ④ —— 有機認証の「不在」を陽性対照つきで証明した。**
> 🏛 🔴 **Agence Bio opendata に `Domaine Paul Pillot` は登録されていない。**
> 🏛 **`?q=pillot` は 13 事業者を返すが、そのうち Paul Pillot は 0 件。`?q=paul pillot` は `nbTotal 0`。SIRET `49141733300011` による直接照会も `nbTotal 0`。**
> 🏛 🔴 **陽性対照：同じ `?q=pillot` が、シャサーニュ＝モンラッシェの**別の** Pillot を 3 軒返している ——
> `DOMAINE JEAN-MARC PILLOT`（初回関与 2021-09-03）／`FERNAND & LAURENT PILLOT`（2021-09-05）／`SCEA DOMAINE LAMY PILLOT`（2023-02-23）。**
> 🏛 🔴 **第二の陽性対照：シャサーニュ周辺で 23 事業者が返る（Philippe Colin・Thomas Morey・Jean-Noël Gagnard・Morey-Coffinet・Vincent Dancer ほか）。Paul Pillot はそこにも居ない。**
> 🏛 🔴 **第三の独立経路：INSEE-SIRENE の当該法人レコードが `est_bio: false`・`liste_id_bio: null` を返す**（Eric Rodez では `liste_id_bio [113621]` が入っていた欄である）。
> 🔴 **3 経路が一致する。「検索が届かなかった」のではなく「登録が無い」。**
> 🔴 **したがって 2023 年産 3 本について、有機認証も有機転換も主張できない。** → §Farming
>
> 🔴 **本ドシエ最大の欠落 —— 造り・畑・味について、生産者由来の記述が 1 文字も存在しない。**
> 🔴 **面積・区画・樹齢・栽培方法・醸造・樽・熟成・テイスティングノート・当主の経歴・沿革・創業年、そのいずれについても、
> 現存する生産者資料はゼロである。2015 年の HTML にも本文は無く（Flash に逃げていた）、その Flash の本文は復元不能である。**
> 🔴 **村の syndicat のページは存在するが、テンプレートだけで中身が空である（後述・陽性対照つきで実証した）。**
> → 🔴 **本書は 70% の bar に届かない。それは調査の失敗ではなく、資料が存在しないことを証明した結果である。**
> → §Confidence

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Paul Pillot`** |
| **Canonical Name** | 🏛 ⚠️ **`Domaine Paul Pillot`**（登記名。🔴 **ラベルの実物は本調査で 1 枚も取得できていない。ラベル上の名乗りは未確認である**） |
| 🔴 **法人名** | 🏛 🔴 **`DOMAINE PAUL PILLOT`（SIREN `491417333`／SIRET（本店）`49141733300011`／TVA `FR33491417333`）**<br>🏛 🔴 **法形態コード `6598`。INSEE の公式コード表（`id.insee.fr/codes/cj/niveauIII/6598`）の定義は **`Exploitation agricole à responsabilité limitée`（EARL）**。**<br>🔴 **Eric Rodez の `6597`（SCEV）とは別の形態である。混同しない**<br>🏛 **設立 `2006-08-01`／活動開始 `2008-01-01`／主要活動 `01.21Z`（ブドウ栽培）／状態 `A`（活動中）／事業所 1 件（本店のみ）／雇用者区分 `O`／従業員規模区分 `02`（2023 年）**<br>🏛 **`date_mise_a_jour_insee = 2025-12-06`、`date_mise_a_jour_rne = 2024-05-18`** |
| 🔴 **現・経営** | 🏛 🔴 **共同 `Gérant` 2 名（RNE、更新 2024-05-18）：**<br>🏛 **`PILLOT, Thierry` —— 生年月 `1979-06`、`Gérant`、personne physique**<br>🏛 **`MORTET (PILLOT), Chrystelle` —— 生年月 `1981-11`、`Gérant`、personne physique**<br>🔴 **登記上の姓の書式 `MORTET (PILLOT)` は、婚姻名と出生名の併記である。すなわち Chrystelle は Pillot 家の出であり、`Mortet` は婚姻による姓と読むのが自然だが、**登記はどちらが出生名かを明示していない**。本書はそこを断定しない** → Open Questions 3<br>⚠️ 🔴 **`Paul Pillot` 本人は登記上の役員に含まれていない。屋号に残る名であって、現在の経営者ではない** |
| ⚠️ **Paul Pillot 本人** | ⚠️ 🔴 **完全に不明である。**生没年・当主だった期間・畑の取得史のいずれについても、生産者資料・公的登録簿の双方が沈黙している。<br>🔴 **法人 `DOMAINE PAUL PILLOT` の設立は `2006-08-01` であって、これは**法人設立日**であり創業年ではない。創業年を示す一次資料は本調査では 1 件も得られなかった** → Open Questions 1 |
| **Aliases** | 🔍 **`Paul Pillot`**（OBP 印字）／🏛 **`DOMAINE PAUL PILLOT`**（INSEE-SIRENE 登記名）／✅ **`Domaine Paul Pillot`**（2015 年の生産者サイトの `<title>` と `<meta>`）<br>⚠️ **`domaine-paul-pillot`**（村の syndicat のスラッグ。→ §Sources） |
| 🔴 **所在** | 🏛 🔴 **`3 rue du Clos Saint Jean, 21190 Chassagne-Montrachet, France`**<br>🏛 **INSEE-SIRENE の分解値：`numero_voie 3`／`type_voie RUE`／`libelle_voie DU CLOS SAINT JEAN`／`code_postal 21190`／`libelle_commune CHASSAGNE-MONTRACHET`／`departement 21`／`region 27`（Bourgogne-Franche-Comté）／`epci 200006682`**<br>🏛 **座標 `46.936567165, 4.7252005187`**<br>🔴 ⚠️ **偶然だが実務上まぎらわしい点：本拠の**通り名**が `rue du Clos Saint Jean` であり、OBP 行 3 の**畑名**と同じ文字列である。住所の一致をワインの畑の証拠として使ってはならない。両者は別物である** → §Staff Notes ⑤<br>⚠️ 🔴 **電話番号・メールアドレスは本調査では取得できていない。**syndicat の当該欄は空、生産者サイトは存在しない |
| ⚠️ **法定表示（mentions légales）** | ⚠️ 🔴 **存在しない。**生産者ウェブサイトそのものが存在しないため、仏法 2004-575 に基づく表示も存在しない。**Eric Rodez で真正性の主柱になった経路が、本件では最初から使えない** |
| 🔴 **canonical id** | 🔍 🔴 **無し（0 件）。**`producer` 完全一致 0・レコード全文の部分一致（`pillot`）も 0 |
| 🏛 **ドメイン** | 🏛 🔴 **`DOMAINEPAULPILLOT.COM` —— Verisign RDAP：登録 `2005-05-18`／満了 `2027-05-18`／最終更新 `2026-04-17`。レジストラ Gandi SAS（IANA ID 81）。NS は `NS-8-A/NS-241-C/NS-247-B.GANDI.NET`。`client transfer prohibited`／`delegationSigned: false`**<br>🔴 **21 年の継続登録。ウェブは死んでいるがドメインは生きている**<br>🏛 🔴 **DNS 実測：`A 213.186.33.19`（OVH）／`MX 0 domainepaulpillot-com.mail.protection.outlook.com`／`TXT "v=spf1 include:spf.protection.outlook.com -all"` ＋ `"MS=ms22178102"`**<br>🔴 **Microsoft 365 のメールドメインとして現役。ウェブだけが未公開である** |

---

## Overview

🔴 ⚠️ **本節は、通常のドシエが持つ内容をほとんど持てない。理由を先に書く。**

🔴 **この生産者には、現存する公式資料が 1 件も無い。**
**①生産者ウェブサイトが存在しない（ドメインは保有・メールは稼働・ウェブは 10 年以上 `404`）
②かつての Flash サイトの本文は Internet Archive にも残っていない
③村の syndicat のページは存在するが中身が空である
④Agence Bio に登録が無い
⑤第三者資料（インポーター・小売・評論家）は本プロジェクトの規則により事実の典拠に使えない。**

🔴 **したがって以下は、公的登録簿と INAO の条文だけで書ける範囲である。**

🏛 **フランス、ブルゴーニュ、コート・ドール県シャサーニュ＝モンラッシェ村（郵便番号 21190）。
`DOMAINE PAUL PILLOT`、EARL（`Exploitation agricole à responsabilité limitée`、法形態コード `6598`）、SIREN `491417333`。
現在の法人は 2006 年 8 月 1 日設立、2008 年 1 月 1 日活動開始。主要活動はブドウ栽培（NAF `01.21Z`）。
本店所在地 `3 rue du Clos Saint Jean`。事業所は本店 1 件のみ。共同 gérant は Thierry Pillot（1979 年生）と Chrystelle Mortet (Pillot)（1981 年生）。**

🏛 🔴 **雇用者である（`caractere_employeur: O`）。従業員規模区分は `02`（2023 年）。**
⚠️ **INSEE の区分 `02` は小規模の帯を意味するが、本書は帯の定義表を独立に取得していないため、具体的な人数には翻訳しない。**

✅ ⚠️ **2005〜2015 年に生産者ドメインが配信していた HTML は、自身をこう記述していた（`<meta name="description">`、仏英同文）：
「`Domaine Paul Pillot : Vin Chassagne Montrachet, Vin Blanc Chassagne Montrachet, Vin Blanc, Vin rouge, domaine Paul Pillot, Paul Pillot, ... viticulteur chassagne`」**
🔴 **ここから確実に言えるのは 2 点だけである：①シャサーニュ＝モンラッシェの `viticulteur`（自作農）を名乗っていた ②白と赤の両方を扱っていた（`Vin Blanc` と `Vin rouge` の併記）。**
⚠️ **これは説明文ではなく検索キーワードであり、これ以上を読み取ってはならない。**

🔍 **THÉSEUS における状態は「3 行に対して 0 レコード」。canonical はこの生産者をまったく知らない。**
🔍 🔴 **かつ canonical には `Pillot` を含む生産者が 1 軒も無い（全文一致 0 件）。すなわち canonical 内部での生産者スコープ衝突は、現時点では存在しない。**
⚠️ 🔴 **ただし将来の衝突リスクは実在し、しかも大きい。** → §Canonical Conflict ③

---

## History

⚠️ 🔴 **本節には、生産者由来の沿革が 1 行も無い。**
🔴 **創業年・世代・畑の取得史・継承の経緯・初ヴィンテージ・受賞歴 —— いずれについても、
現存する生産者資料および取得した公的登録簿は完全に沈黙している。**
🔴 **本書はこれを第三者資料で埋めない。埋められる材料（インポーター・評論家サイト）は存在するが、規則 1 により使わない。**
（**退けた第三者資料は §Sources に実名で列挙してある。そこに現れる「1900 年創業」「13 ヘクタール」「2004 年継承」といった数値は、本書では一切採用していない。**）

### 🏛 公的登録簿から確定する年（**本節で唯一、年が確定している系列**）

| 年月日 | 出来事 | 典拠 |
|---|---|---|
| **2005-05-18** | 🏛 **ドメイン `domainepaulpillot.com` を登録**（レジストラ Gandi） | 🏛 **Verisign RDAP** |
| **2005-11-08** | 🏛 **Internet Archive による最初の捕獲（`200`）。この時点でサイトは稼働している** | 🏛 **CDX** |
| 🔴 **2006-08-01** | 🔴 **現在の法人 `DOMAINE PAUL PILLOT`（EARL）の設立日**<br>⚠️ **これは法人設立日であって創業年ではない。同名の営農がそれ以前から存在した可能性を排除しない** | 🏛 **INSEE-SIRENE** |
| **2006-01-26** | 🏛 **`siteen.swf`（英語版サイト本体）が捕獲された唯一の日** | 🏛 **CDX** |
| **2008-01-01** | 🏛 **法人の活動開始日（`date_debut_activite`）** | 🏛 **INSEE-SIRENE** |
| 🔴 **2015-10-31 / 2015-11-01** | 🔴 **生産者サイトが `200` を返した最後の捕獲**（`/` と `/francaisun.htm`） | 🏛 **CDX** |
| 🔴 **2016 年以降** | 🔴 **捕獲はすべて `404`。2016・2017・2018・2019・2020・2021・2022・2025 の各年に捕獲があり、`200` は 1 件も無い**<br>🔴 **サイトは 2015 年末〜2016 年初のどこかで落ち、以後 10 年間再公開されていない** | 🏛 **CDX** |
| **2019-03-14** | ⚠️ 🏛 **`thierrypillot.com` が登録される**（Gandi、満了 2027-03-14）。**現在は Gandi の既定パーキング頁（「This domain name has been registered with Gandi.net」）を返し、内容は無い**<br>⚠️ 🔴 **登録者は RDAP 上で秘匿されている。本ドメインが当該生産者のものであるという証拠は無い。共同 gérant の氏名と一致し、レジストラが `domainepaulpillot.com` と同じ Gandi であることは示唆的だが、示唆にとどまる。本書はこれを生産者の資産として扱わない** | 🏛 **Verisign RDAP ＋ 実取得** |
| **2024-05-18** | 🏛 **RNE の役員情報の最終更新（現行の共同 gérant 2 名の体制）** | 🏛 **INSEE-SIRENE** |
| **2026-04-17** | 🔴 🏛 **ドメインの最終更新。満了は 2027-05-18 に延びている**<br>🔴 **ウェブが死んで 10 年経ってなお、ドメインは能動的に維持されている** | 🏛 **Verisign RDAP** |

⚠️ 🔴 **上の表に「ワイン」に関する事実は 1 つも無い。それが本節の実態である。**

---

## Location

| | |
|---|---|
| **Country** | 🏛 **France**（Bourgogne-Franche-Comté、Côte-d'Or、21190） |
| **Region** | **Bourgogne** ／ **Côte de Beaune** |
| 🔴 **Commune（本拠）** | 🏛 🔴 **`Chassagne-Montrachet`**（INSEE 市町村コード `21150`、郵便番号 `21190`。座標 `46.936567165, 4.7252005187`） |
| 🔴 **住所** | 🏛 🔴 **`3 rue du Clos Saint Jean`**。事業所は 1 件のみ（本店＝営農の拠点） |
| 🔴 **OBP 3 行が属する 3 つの AOC** | 🏛 🔴 **`Chassagne-Montrachet`（1er cru）／`Saint-Aubin`（1er cru）／`Bourgogne`。いずれも INAO の cahier des charges を取得・実読した** |
| 🏛 **AOC Chassagne-Montrachet** | 🏛 **「白または赤の**スティルワイン**に限る」（`III.-Couleur et types de produit`）。地理的名称 `Côte de Beaune` は赤のみ**<br>🏛 **生産地域はコート・ドール県 `Chassagne-Montrachet` 村と、ソーヌ＝エ＝ロワール県 `Remigny` 村の 2 村にまたがる**<br>🏛 **区画の画定は 1977 年 2 月 9・10 日および 1978 年 11 月 2・3 日の全国委員会決定による。`premier cru` は 1977 年 2 月 9・10 日の決定のみ**<br>🏛 **白の品種：`chardonnay B` と `pinot blanc B`**<br>🏛 **最低植栽密度 9,000 本/ha、畝間 1.25 m 以下、株間 0.50 m 以上**<br>🏛 **収量：村名の白 `57 hl/ha`。🔴 climat 名または `premier cru` を付す場合は白 `55 hl/ha`（赤 48）**<br>**版：`Version n° 2.2 du 15/09/2010`** |
| 🏛 **AOC Saint-Aubin** | 🏛 **「白または赤のスティルワイン」。🔴 生産地域はコート・ドール県 `Saint-Aubin` **村のみ**（Chassagne とは別の commune である）**<br>🏛 **白の品種：`chardonnay B` と `pinot blanc B`。植栽密度・収量の規定は Chassagne と同一（1er cru 白 `55 hl/ha`）**<br>🏛 **🔴 消費者向け出荷は「熟成期間の後、収穫年翌年の 3 月 31 日以降」。**2023 年産は 2024 年 4 月 1 日以降に販売可能となる** |
| 🏛 **AOC Bourgogne** | 🏛 🔴 **「白・赤・ロゼのスティルワイン」。すなわち `Bourgogne` の白は合法であり、OBP 行 1 が WHITE セクションにあることと矛盾しない** |
| 🏛 🔴 **AOC Bourgogne aligoté** | 🏛 🔴 **「**白のみ**」。そして `Bourgogne` とは**別個の AOC** である（別の cahier des charges を持つ）**<br>🔴 **これが行 1 の解釈に効く。** → §Important Cuvées 行 1 |
| ⚠️ 🔴 **この生産者の畑** | ⚠️ 🔴 **完全に不明である。**面積（ha）・区画数・区画名・樹齢・台木・向き・標高・土壌のいずれについても、生産者資料も公的登録簿も何も返さない。<br>🔴 **`liste_rge`・`liste_id_bio` はいずれも `null`、`est_patrimoine_vivant: false`。**<br>🔴 **INSEE は所有農地を公開しない。畑の同定は本調査の射程外である** → Open Questions 2 |
| ✅ ⚠️ **2015 年に生産者が名を挙げた畑（キーワード欄）** | ✅ ⚠️ 🔴 **`Romanée` / `Grandes Ruchottes` / `Les cailleret` / `La Grandes Montagne` / `Les Champs gains` / `Mazures` / `Les Charmois` / `Clos Saint-Jean` / `Bourgogne Aligoté` / `Vieilles vignes`**<br>⚠️ 🔴 **これは所有畑の一覧ではなく検索キーワードである。同じ欄に `grand Cru` が入っているが、後述のとおりこの生産者に特級畑の裏づけは無い。2015 年時点の記述でもある**<br>🔴 **INAO の条文と照合した結果は §Important Cuvées に置く** |

⚠️ 🏛 🔴 **Chassagne の 1er cru climat 一覧に `Mazures` は存在しない。`Saint-Aubin` の 1er cru 一覧にも存在しない。**
**（両 cahier des charges の全文に対し `mazur` を機械検索して 0 件。）**
→ **`Mazures` は村名格の lieu-dit か、別 AOC の地名か、あるいは綴りの揺れである可能性がある。本書は同定しない。**

❓ **公式に無い**: 作付面積、区画の同定と面積、樹齢、台木、向き、標高、土壌、年産本数、白と赤の比率。

---

## Farming

### 🔴 認証 —— **「無い」ことを 3 経路と 2 段の陽性対照で証明した**

🔴 **本節は本ドシエで最も強い節である。ただし証明したのは**不在**である。**

| 照合 | 結果 |
|---|---|
| 🏛 🔴 **Agence Bio opendata `?q=paul pillot`** | 🔴 **`{"nbTotal":0,"items":[]}`** |
| 🏛 🔴 **Agence Bio opendata（SIRET `49141733300011` による直接照会）** | 🔴 **`{"nbTotal":0,"items":[]}`** |
| 🏛 🔴 **Agence Bio opendata `?q=pillot`** | 🔴 **13 事業者。`DOMAINE PAUL PILLOT` は含まれない**<br>🔴 **陽性対照（第 1 段）：同じ応答が、シャサーニュ＝モンラッシェの**別の** Pillot を 3 軒返している ——<br>**`DOMAINE JEAN-MARC PILLOT`（numeroBio `32980`／SIRET `38301128500012`／`4 Route du Haut des Champs`／初回関与 `2021-09-03`）**<br>**`FERNAND & LAURENT PILLOT`（`33489`／`39023608100019`／`3 Chemin Puits Merdreaux`／`2021-09-05`）**<br>**`SCEA DOMAINE LAMY PILLOT`（`50337`／`41180861100015`／`31 rte de Santenay`／`2023-02-23`）**<br>🔴 **同じ村・同じ姓の 3 軒が返るのだから、クエリは届いている。Paul Pillot だけが登録されていない** |
| 🏛 🔴 **Agence Bio opendata（Chassagne 周辺の全事業者）** | 🔴 **23 事業者を返す。**`Domaine DANCER`（2008-12-08）・`SCEA DOMAINE JEAN NOEL GAGNARD`（2011-04-14）・`SCE MICHEL MOREY COFFINET`（2015-08-28）・`SAS MOREY-COFFINET`（2017-07-07）・`DOMAINE PHILIPPE COLIN`（2021-08-15）・`DOMAINE MOREY Thomas`（2021-03-04）・`MOREAU Benoit`（2021-06-01）ほか<br>🔴 **陽性対照（第 2 段）：村単位でも 23 軒返るのに、Paul Pillot は 0 件である** |
| 🏛 🔴 **INSEE-SIRENE（独立経路）** | 🔴 **当該法人レコードの `complements.est_bio` は **`false`**、`siege.liste_id_bio` は **`null`**。**<br>🔴 **この欄は Agence Bio との相互参照欄である（Eric Rodez では `liste_id_bio: [113621]` が入っていた）。空であることが、Agence Bio 側の不在と独立に整合する** |

### 🔴 したがって本書の立場（OBP 3 本・2023 年産への当てはめ）

🔴 **言えること：**
🔴 **「この生産者は、公的な有機の登録簿（Agence Bio）に登録がありません。有機認証も、有機転換の届出も確認できません。2023 年産についても同様です。」**
🔴 **この言明は、① `?q=paul pillot` ② SIRET 直接照会 ③ `?q=pillot`（同村同姓 3 軒が返る陽性対照つき）④村単位 23 軒の陽性対照 ⑤ INSEE の `est_bio: false` —— の 5 点で裏づけられている。**

⚠️ 🔴 **言ってはならないこと（3 つ）：**
⚠️ **①「有機ではありません」と断定すること。**登録簿の不在が証明するのは**認証の不在**であって、畑で何をしているかではない。**認証を取らずに有機的な栽培を行う生産者は実在する。**（memory の `practised vs certified` 原則。）
⚠️ **②「慣行農法です」「lutte raisonnée です」と言うこと。**栽培方法を示す一次資料が 1 件も無い以上、どちらの側にも寄せられない。
⚠️ **③ HVE・Terra Vitis・Demeter 等について何かを言うこと。**本調査はこれらの登録簿に到達していない。**到達していないことは不在の証拠ではない。** → Open Questions 5

### ⚠️ 栽培の実際

⚠️ 🔴 **完全に不明である。**
🔴 **除草剤・耕起・被覆作物・剪定・収量抑制・収穫方法（手摘みか機械か）・調剤の使用 —— そのいずれについても、
生産者由来の記述は 1 文字も存在しない。2015 年の HTML には本文が無く、Flash の本文は復元不能である。**

🏛 **唯一言えるのは、AOC の cahier des charges が全生産者に課す下限だけである：**
🏛 **最低植栽密度 9,000 本/ha、畝間 1.25 m 以下、株間 0.50 m 以上（Chassagne・Saint-Aubin とも同一）。**
🔴 ⚠️ **これはこの生産者の特徴ではない。AOC を名乗る全員が満たしている条件である。卓上でこれを「この造り手の畑は…」として語ってはならない。** → §Staff Notes ④

❓ **公式に無い**: 栽培方法の一切、認証（有機以外）、収量の実績、収穫方法、面積、区画。

---

## Winemaking

⚠️ 🔴 **本節には、生産者由来の記述が 1 文字も存在しない。**

🔴 **醸造・圧搾・発酵容器・樽（新樽比率・材・容量）・マロラクティック・澱との接触・熟成期間・清澄・濾過・SO₂・瓶詰時期 ——
そのすべてについて、現存する生産者資料はゼロである。**

🔴 **かつてこれを書いていたはずの場所は特定できている。**
🔴 **2005〜2015 年の英語版サイト `siteen.swf` は外枠にすぎず、その中で `tonton/lesvinsen.swf`（＝「ワイン」ページ）を読み込んでいた。
文字列抽出で確認したナビゲーションの参照先は `tonton/lesvinsen.swf` / `tonton/actu.swf` / `tonton/contacten.swf` / `tonton/importateursen.swf` / `photo.swf` の 5 本である。**
🔴 **そしてこの `tonton/*.swf` は Internet Archive に 1 件も捕獲されていない。**
🔴 **すなわち「造りの記述はかつて存在したが、失われた」。これは推測ではなく、失われた**場所**まで特定した所見である。**

🏛 **本節で唯一書けるのは、AOC が課す規定である（全生産者共通・この造り手の選択ではない）：**

| 項目 | Chassagne-Montrachet 1er Cru（白） | Saint-Aubin 1er Cru（白） | 典拠 |
|---|---|---|---|
| **品種** | 🏛 **`chardonnay B` ＋ `pinot blanc B`** | 🏛 **同左** | 🏛 **各 CdC `VI.-Encépagement`** |
| **収量（1er cru 白）** | 🏛 **`55 hl/ha`** | 🏛 **`55 hl/ha`** | 🏛 **各 CdC `VIII.-Rendements`** |
| **申告可能量** | 🏛 **認可収量に係数 `0,80` を乗じた値** | 🏛 **同左** | 🏛 **各 CdC** |
| ⚠️ **醸造・熟成の具体** | ⚠️ 🔴 **CdC は樽・マロ・熟成月数を指定しない。したがって条文からは何も言えない** | ⚠️ **同左** | — |
| 🔴 **出荷解禁** | ⚠️ **Chassagne の CdC からは本調査で確認していない** | 🏛 🔴 **収穫年翌年の 3 月 31 日以降**（2023 年産 → 2024-04-01 以降） | 🏛 **Saint-Aubin CdC** |

⚠️ 🔴 **上の表を「この造り手はシャルドネで造っている」と読み替えてはならない。**
🔴 **CdC は `pinot blanc B` も認めている。この生産者が実際にどちらを、どの比率で使っているかは不明である。**
🔴 **ブルゴーニュ白＝シャルドネという反射で断定しない。** → §Staff Notes ③

❓ **公式に無い**: 醸造の一切。

---

## Style

⚠️ 🔴 **本節は書けない。**

🔴 **生産者はテイスティングノートを公表していない。公表する場所（ウェブサイト）そのものが存在しない。**
🔴 **村の syndicat のページには「`Le savoir faire vinification et élevage.`（醸造と熟成の知識）」という**見出しだけ**があり、本文が空である（後述・陽性対照つき）。**
🔴 **2015 年の HTML には本文が無い。Flash の本文は復元不能である。**

🔴 **第三者の評（評論家・輸入元・小売）でこれを埋めることは `official sources only` に反する。本書は埋めない。**
（**burgundy-report.com・insideburgundy.com・skurnik.com 等が該当する記述を持つことは確認しているが、1 件も取得していない。** → §Sources）

🔴 **すなわち、この 3 本について「どういう味か」を生産者の言葉で語ることは、現時点では不可能である。**
🔴 **卓上で言えるのは「産地・格付・品種の法的枠・価格」までである。**

### ⚠️ 2023 年について

⚠️ 🔴 **生産者はヴィンテージ・レポートを公表していない（公表する場所が無い）。**
🔴 **2023 年のブルゴーニュ白の作柄について、生産者由来の言明は存在しない。本書は書かない。**
🔴 **3 本はいずれも 2023 年で、年による差はそもそも存在しない。3 本を分けるのは**畑と格付**だけである。** → §Staff Notes ⑥

---

## Important Cuvées

### 🔴 まず論点を決着させる —— OBP の畑名は INAO の法定名とどう違うか

🏛 🔴 **INAO の cahier des charges を実読し、3 行それぞれの法定形を確定した。**

| OBP の印字 | 🏛 **INAO の法定 climat 名** | 判定 |
|---|---|---|
| 🔴 **`Clos Saint Jean`**（ハイフン無し） | 🏛 🔴 **`Clos Saint-Jean`（ハイフン**有り**）**<br>🏛 **Chassagne-Montrachet の 1er cru climat 表に `NOM DE CLIMAT = Clos Saint-Jean`、`LIEUDIT = Clos Saint-Jean` ＋ `Les Rebichets (en partie)` ＋ `Les Murées (en partie)` ＋ `Chassagne du Clos Saint-Jean (en partie)`** | 🔴 **ハイフンの脱落。法定形は `Clos Saint-Jean`**<br>🔴 **Batch 8 の Michel Niellon が同一の文字列で同一の乖離を起こしている**<br>✅ 🔴 **かつ生産者自身も 2015 年の `<meta>` で `Clos Saint-Jean` とハイフン付きで書いていた。すなわちメニュー側の落ちである** |
| 🔴 **`Charmois`**（冠詞無し） | 🏛 🔴 **`Le Charmois`（冠詞**有り**）**<br>🏛 **Saint-Aubin の 1er cru climat 表に `NOM DE CLIMAT = Le Charmois`、`LIEUDIT = Le Charmois` ＋ `En Vollon à l'Est (pour partie)`。`Les Combes` の lieudit 側にも `Le Charmois` が現れる** | 🔴 **先頭冠詞の脱落。法定形は `Le Charmois`**<br>🔴 **de Montille（`Clos de Roi`/`Clos du Roi`）・Ramonet（`Le Montrachet`/`Montrachet`）・Armand Heitz（`Perrières`/`Les Perrières`）と同型の、反復する正規化シェイプである**<br>⚠️ **生産者自身は 2015 年に `Les Charmois`（複数形の冠詞）と書いており、**3 通り**（`Charmois` / `Les Charmois` / `Le Charmois`）が並立する** |
| **`Bourgogne`** | 🏛 **AOC `Bourgogne`（白・赤・ロゼ）。AOC `Bourgogne aligoté`（白のみ）は**別個の AOC**である** | 🔴 **文字列としては法定形。ただし**どのワインか**が未確定** → 下記 |

🏛 ⚠️ **なお Chassagne の CdC の表示規則（`XII.-Règles de présentation et étiquetage`）は、climat 名を「appellation の**後ろ**に、appellation より大きくない文字で」置くことを定めるが、**綴りそのものは規定していない**。**
🔴 **したがってハイフン／冠詞の正解は表示規則ではなく、climat 一覧そのもの（＝法定名）で決まる。上表はその一覧から取った。**

---

### 🔴 OBP 掲載分（🔍 THÉSEUS intake より。**全 3 行。3 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` すべて `unresolved`・`confidence 0.0`**）

**3 行に共通する事実**
🔍 **セクション `FRANCE | WHITE > BURGUNDY`／`source_producer_raw` `Paul Pillot`／`normalized_producer` `paul pillot`／
ヴィンテージ **2023**（3 行とも）／`_collision_risk` `LOW`／`source_quality_flags` 空／`reviewer_note` 空／
`proposed_canonical_*` はすべて `null`。**
🔍 **matcher の evidence は 3 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Paul Pillot'`」。**
→ 🔴 **これは正しい挙動である**（→ §Canonical Conflict ①）。

⚠️ 🔴 **3 行に共通して言えることは、生産者資料からは 1 つも無い。**
🔴 **言えるのは「3 本とも 2023 年」「3 本とも白」「価格が $150 / $320 / $545 と階段になっている」までである。**

#### 🔴 行 1 —— `obp-beverage-2026-08:d0b3d88650`（`Bourgogne` / VT **2023** / **$150**）

🔍 **`_parts`: `label = null`／`appellation = bourgogne`／`appellation_display = Bourgogne`／`printed_rest = "Bourgogne"`／`varietal = null`／`style = null`／`rank = null`／`parens = []`／`flags = []`**

| | 結果 |
|---|---|
| 🔴 **どのワインか** | 🔴 **同定できない。本書は 1 本に絞ることを拒否する。**<br>🔴 **`label = null` は「キュヴェ名が印字されていない」という事実であって、「フラッグシップである」ことを意味しない。**⚠️ 🔴 **Batch 12 が実測したとおり、matcher は `label = null` の 152 行に対しキュヴェを提案し、うち 147 行を `exact` と付し、その提案は常にフラッグシップだった。本書はその反射を踏まない** |
| 🔴 **候補集合（絞り込みの結果）** | 🏛 🔴 **① AOC `Bourgogne` の白**（`chardonnay` 主体）—— **印字された appellation を額面どおり取ればこれである**<br>🏛 ⚠️ **② AOC `Bourgogne aligoté`** —— ✅ **生産者は 2015 年のキーワード欄で `Bourgogne Aligoté` を明示的に挙げている**。⚠️ **しかし `Bourgogne aligoté` は `Bourgogne` とは**別の AOC** であり、メニューの印字 `Bourgogne` とは一致しない。**メニューが略記した可能性と、本当に AOC Bourgogne である可能性の両方が残る**<br>⚠️ **③ 名前つきの Bourgogne（lieu-dit 名を持つもの）** —— **可能性を排除する材料が無い** |
| 🔴 **絞り込みで言えること** | 🔴 **`appellation_display = Bourgogne` を額面どおり読むなら ② は除外される（別 AOC だから）。**<br>⚠️ 🔴 **ただしレストランのメニューが `Bourgogne Aligoté` を `Bourgogne` と略すことは実務上ありうる。**🔴 **本書はどちらとも決めない。$150 という価格は両方と両立する** |
| ⚠️ **2023 年産の存在** | ⚠️ 🔴 **生産者資料で確認できない**（資料が存在しない） |
| 🔴 **有機** | 🔴 **登録無し**（→ §Farming） |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）** |

#### 🔴 行 2 —— `obp-beverage-2026-08:f27eba029f`（`'Charmois,' Saint-Aubin Premier Cru` / VT **2023** / **$320**）

🔍 **`_parts`: `label = "Charmois"`／`appellation = saint aubin`／`appellation_display = Saint-Aubin`／`printed_rest = "Saint-Aubin Premier Cru"`／`rank = "Premier Cru"`**

| | 結果 |
|---|---|
| 🏛 🔴 **1er Cru か** | 🏛 🔴 **そうである。**`Le Charmois` は Saint-Aubin の cahier des charges の 1er cru climat 一覧に載っている |
| 🏛 🔴 **法定名** | 🏛 🔴 **`Le Charmois`。**OBP の `Charmois` は先頭冠詞を落とした形 |
| 🏛 🔴 **白は合法か** | 🏛 🔴 **合法である。**AOC `Saint-Aubin` は白・赤の両方を認め、白の品種は `chardonnay B` ＋ `pinot blanc B`。**1er cru climat 一覧は色別に分かれていない**ため、`Le Charmois` の白は法的に何の問題も無い |
| 🏛 **commune** | 🏛 🔴 **`Saint-Aubin` 村である。**本拠のある `Chassagne-Montrachet` 村とは**別の commune**。生産地域は Saint-Aubin 村のみ |
| ✅ **生産者が挙げているか** | ✅ 🔴 **2015 年のキーワード欄に `Les Charmois` がある。**⚠️ **キーワード欄であり、かつ 8 年前の記述である。2023 年の生産を証明しない** |
| ⚠️ **2023 年産の存在** | ⚠️ 🔴 **生産者資料で確認できない** |
| 🏛 **出荷解禁** | 🏛 **2024-04-01 以降（CdC）。整合する** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）。**🔍 **canonical に `charmois` は全文一致 0 件、`saint-aubin` は 1 件のみ（`Domaine Hubert Lamy / "La Princée"`）** |

#### 🔴 行 3 —— `obp-beverage-2026-08:6f553a5709`（`'Clos Saint Jean,' Chassagne-Montrachet Premier Cru` / VT **2023** / **$545**）

🔍 **`_parts`: `label = "Clos Saint Jean"`／`appellation = chassagne montrachet`／`appellation_display = Chassagne-Montrachet`／`printed_rest = "Chassagne-Montrachet Premier Cru"`／`rank = "Premier Cru"`**

| | 結果 |
|---|---|
| 🏛 🔴 **1er Cru か** | 🏛 🔴 **そうである。**`Clos Saint-Jean` は Chassagne-Montrachet の cahier des charges の 1er cru climat 一覧の**筆頭**に載る |
| 🏛 🔴 **法定名** | 🏛 🔴 **`Clos Saint-Jean`（ハイフン有り）。**OBP の `Clos Saint Jean` はハイフンを落とした形。✅ **生産者自身の 2015 年の記述もハイフン付き** |
| 🔴 **白は合法か —— ブリーフが懸念した点** | 🏛 🔴 **合法である。懸念は条文で解消した。**<br>🏛 **AOC `Chassagne-Montrachet` は「白または赤のスティルワイン」に開かれており、白の品種は `chardonnay B` ＋ `pinot blanc B`。**<br>🏛 🔴 **そして 1er cru の climat 一覧は**色別に分かれていない**。`Clos Saint-Jean` を白で名乗ることを妨げる規定は cahier des charges に存在しない。**<br>🔴 **したがって「OBP の WHITE セクションにある `Clos Saint-Jean` は誤りではないか」という懸念は、**法的には成り立たない**。floor に持ち出す必要は無い**<br>⚠️ 🔴 **ただし「合法である」は「この生産者が白を造っている」ことの証明ではない。**この生産者の当該畑の実際の作付は不明である |
| 🏛 **lieudit の構成** | 🏛 **climat `Clos Saint-Jean` に対応する lieudit は `Clos Saint-Jean`＋`Les Rebichets (en partie)`＋`Les Murées (en partie)`＋`Chassagne du Clos Saint-Jean (en partie)` の 4 つ**<br>⚠️ **この生産者の区画がそのどこにあるかは不明** |
| ✅ **生産者が挙げているか** | ✅ 🔴 **2015 年のキーワード欄に `Clos Saint-Jean` がある。**⚠️ **同上の但し書き** |
| ⚠️ 🔴 **住所との混同に注意** | 🏛 🔴 **本拠の住所が `3 rue du Clos Saint Jean` である。畑名と通り名が同一文字列。**🔴 **住所は畑の所有を意味しない** → §Staff Notes ⑤ |
| ⚠️ **2023 年産の存在** | ⚠️ 🔴 **生産者資料で確認できない** |
| 🔍 **canonical** | 🔴 **対応レコード無し（gap）。**🔍 **canonical の `clos saint` 全文一致 12 件はすべて別物**（Dujac / Ponsot の `Clos Saint-Denis`、Rousseau / Fourrier の `Clos Saint-Jacques`、Trimbach の `Clos Sainte Hune`、Zind-Humbrecht の `Clos Saint Urbain`、`Clos Sainte Magdeleine`、Denis Mortet の `Lavaux Saint-Jacques`）。**🔴 **`Clos Saint-Jean` そのものは canonical に 0 件** |

---

### ✅ ⚠️ 生産者が 2015 年に名を挙げていたワイン（**キーワード欄。ラインナップ表ではない**）

✅ **`domainepaulpillot.com` の `<meta name="keywords">` および `<noembed>`（仏英で同一文面）より：**

| 挙がっている語 | 🏛 INAO 上の身分 | 備考 |
|---|---|---|
| **`Clos Saint-Jean`** | 🏛 **Chassagne-Montrachet 1er cru climat** | 🔴 **OBP 行 3。生産者の綴りはハイフン付き** |
| **`Les Charmois`** | 🏛 **Saint-Aubin 1er cru climat（法定形 `Le Charmois`）** | 🔴 **OBP 行 2。生産者は複数形の冠詞で書いている** |
| **`Romanée`** | 🏛 **Chassagne 1er cru climat `La Romanée`** | ⚠️ **冠詞の脱落。**⚠️ **ヴォーヌ＝ロマネの `La Romanée` とは無関係の同名別畑である。混同厳禁** |
| **`Grandes Ruchottes`** | 🏛 **Chassagne 1er cru climat `Les Grandes Ruchottes`** | ⚠️ **冠詞の脱落** |
| **`Les cailleret`** | 🏛 **Chassagne 1er cru に `Cailleret` と `En Cailleret` の**2 つ**が別個に存在する** | ⚠️ 🔴 **生産者の書き方 `Les cailleret` はどちらとも一致しない。同定不能** |
| **`La Grandes Montagne`** | 🏛 **Chassagne 1er cru climat `La Grande Montagne`** | ⚠️ **生産者側の綴り誤り（`Grandes`）** |
| **`Les Champs gains`** | 🏛 **Chassagne 1er cru climat `Les Champs gain`（単数・小文字）** | ⚠️ **末尾 `s` の差** |
| **`Mazures`** | 🏛 🔴 **Chassagne・Saint-Aubin いずれの 1er cru 一覧にも**存在しない**（両 CdC 全文に `mazur` 0 件）** | ⚠️ 🔴 **同定不能** |
| **`Bourgogne Aligoté`** | 🏛 **AOC `Bourgogne aligoté`（白のみ・独立した AOC）** | 🔴 **OBP 行 1 の候補の 1 つ** |
| **`Vieilles vignes`** | — | ⚠️ **キュヴェ名か一般語かは判別できない** |
| ⚠️ 🔴 **`grand Cru` / `Grand cru paul pillot`** | 🏛 🔴 **上記のどの畑も 1er cru であって特級ではない。この生産者の特級畑を示す資料は 1 件も無い** | 🔴 **SEO の詰め込みと判断する。**🔴 **これがこのキーワード欄を「ラインナップ表」として扱ってはならない直接の証拠である** |

⚠️ 🔴 **上表の綴りの揺れは、生産者の側にも正規化の問題があったことを示す。**
🔴 **8 項目のうち INAO 形と完全一致するのは `Clos Saint-Jean` の 1 つだけである。**

---

## Staff Notes

⚠️ ① 🔴 **この生産者について「造り手はこう言っています」と言えることは、1 つも無い。**
🔴 **生産者ウェブサイトが存在せず（10 年以上 `404`）、村の syndicat のページは中身が空で、Flash 時代の本文は復元不能である。**
**造り・畑・味・沿革のいずれについても、卓上で「生産者によれば」と切り出してはならない。**

⚠️ ② 🔴 **「1900 年創業」「13 ヘクタール」「2004 年に Thierry と Chrystelle が継承」「6 つの 1er Cru」を言わない。**
🔴 **これらはいずれもインポーター・小売・評論家の記述であり、本書は 1 つも採用していない。**
🔴 **公的登録簿で裏づけが取れたのは「現在の共同 gérant が Thierry Pillot（1979 年生）と Chrystelle Mortet (Pillot)（1981 年生）である」ことだけである。**
🔴 **法人 `DOMAINE PAUL PILLOT`（EARL）の設立は `2006-08-01`。これは法人設立日であって創業年ではない。「創業◯年」と言わない。**

⚠️ ③ 🔴 **「シャルドネです」と断定しない。**
🏛 **Chassagne-Montrachet も Saint-Aubin も、白の品種として `chardonnay B` **と** `pinot blanc B` の両方を認めている。**
🔴 **この生産者が実際に何をどの比率で使っているかを示す資料は無い。**
**言うなら「ブルゴーニュの白で、法的にはシャルドネとピノ・ブランが認められています」まで。**

⚠️ ④ 🔴 **AOC の規定をこの造り手の特徴として語らない。**
🏛 **「植栽密度 9,000 本/ha」「1er cru 白は 55 hl/ha」は、その AOC を名乗る**全員**が満たす下限である。**
**「この造り手は密植で低収量です」と言い換えたら、それは嘘になる。**

⚠️ ⑤ 🔴 **住所の `rue du Clos Saint Jean` を、畑の `Clos Saint-Jean` の証拠にしない。**
🏛 **本拠の登記住所は `3 rue du Clos Saint Jean, 21190 Chassagne-Montrachet` であり、OBP 行 3 の畑名と同じ文字列である。**
🔴 **偶然の一致であって、所有の証明ではない。「畑の真ん中に蔵があります」といった説明をしない。**

⚠️ ⑥ 🔴 **3 本の違いは「年」ではない。3 本とも 2023 年である。**
🔴 **分けているのは畑と格付だけである ——**
**`Bourgogne`（地方名格・$150）／`Le Charmois` Saint-Aubin 1er Cru（$320）／`Clos Saint-Jean` Chassagne-Montrachet 1er Cru（$545）。**
🔴 **これが 3 本について卓上で言える、ほぼ唯一の構造である。**

⚠️ ⑦ 🔴 **$150 の `Bourgogne` が何かを断定しない。**
🔍 **メニューにキュヴェ名の印字が無い（`label = null`）。**
🔴 **AOC `Bourgogne` の白なのか、AOC `Bourgogne aligoté`（生産者が 2015 年に自ら挙げていた）なのかを決める材料が無い。**
**聞かれたら「メニューには `Bourgogne` としか出ていないので、確認します」と返す。推測で「ブルゴーニュ・ブランです」と答えない。**

⚠️ ⑧ 🔴 **有機について、言い方を固定する。**
🔴 **言ってよい：「公的な有機の登録簿には、この造り手の登録は確認できません。」**
🔴 **言わない：「オーガニックです」も「オーガニックではありません」も、「ビオディナミです」も、「リュット・レゾネです」も。**
🏛 **（Agence Bio に登録が無いことは 5 経路で確認済み。ただし登録簿の不在が証明するのは**認証**の不在であって、畑での実践ではない。）**
🔴 **同じ村の別の Pillot（Jean-Marc Pillot・Fernand & Laurent Pillot・Lamy Pillot）は有機登録がある。混同しない。**

⚠️ ⑨ 🔴 **`Romanée` を出さない。**
✅ **2015 年のキーワード欄に `Romanée` があるが、これは Chassagne の 1er cru `La Romanée` であって、
ヴォーヌ＝ロマネの `La Romanée`（特級）とは完全に別物である。**
🔴 **かつ、この生産者が 2023 年にそれを造っているかは不明である。今回の 3 本には含まれない。**

⚠️ ⑩ 🔴 **「グラン・クリュ」を口にしない。**
🔴 **2015 年のキーワード欄に `grand Cru` `Grand cru paul pillot` の語が入っているが、
そこに挙がっている畑はすべて 1er cru であり、この生産者の特級畑を示す資料は 1 件も無い。**
🔴 **あれは検索エンジン向けの詰め込みである。今回の 3 本も、村名格 1 本＋ 1er cru 2 本である。**

⚠️ ⑪ 🔴 **シャサーニュには Pillot が複数ある。生産者名を省略しない。**
🏛 **村の syndicat の会員一覧に Pillot 系が 4 軒ある —— `Domaine Paul Pillot` / `Domaine Jean-Marc & Antonin Pillot` / `Domaine Fernand & Laurent Pillot` / `Lamy-Pillot`。**
🔴 **卓上で「ピヨ」とだけ言うと、どの家か分からない。必ず `Paul Pillot` とフルネームで通す。**

⚠️ ⑫ 🔴 **畑名の綴りは、法定形を覚えておく。**
🏛 **`Clos Saint-Jean`（ハイフン有り）／`Le Charmois`（冠詞 `Le`）。**
🔴 **メニューはどちらも落としている（`Clos Saint Jean` / `Charmois`）。客が正式名で言ってきても同じワインである。**

⚠️ ⑬ 🔴 **「サン＝トーバンはシャサーニュの畑」と言わない。**
🏛 **`Saint-Aubin` は独立した AOC で、生産地域は Saint-Aubin 村のみである（本拠のある Chassagne-Montrachet 村とは別の commune）。**
🔴 **`Le Charmois` は Chassagne との境に接する 1er cru だが、あくまで Saint-Aubin の畑である。**

---

## Akio's Insight

---

## Canonical Conflict

### 🔴 ① 本件は gap である。conflict ではない。そして matcher の挙動は正しい。

🔍 🔴 **canonical（`migration/out/export/db_wine_canonical.json`、928 レコード）を機械走査した結果：**

| 走査 | 件数 |
|---|---|
| **`producer` 完全一致 `Paul Pillot`（case-insensitive, strip）** | 🔴 **0 件** |
| 🔴 **`producer` への部分一致 `pillot`（383 の distinct producer 全て）** | 🔴 **0 件** |
| 🔴 **レコード全文（JSON 全体）への部分一致 `pillot`（case-insensitive）** | 🔴 **0 件** |
| **参考：`chassagne` の部分一致** | **14 件**（Jean-Claude Ramonet 6、Bernard Moreau et Fils、Armand Heitz、Hubert Lamy、Maison Chanterêves、Pierre Girardin、DRC、Domaine d'Auvenay 2。**Pillot は 1 件も含まれない**） |
| **参考：`clos saint` の部分一致** | **12 件**（`Clos Saint-Denis` / `Clos Saint-Jacques` / `Clos Sainte Hune` / `Clos Saint Urbain` / `Clos Sainte Magdeleine` / `Lavaux Saint-Jacques`。🔴 **`Clos Saint-Jean` は 0 件**） |
| **参考：`charmois` の部分一致** | 🔴 **0 件** |
| **参考：`saint-aubin` の部分一致** | **1 件**（`Domaine Hubert Lamy / "La Princée"`） |

🔴 **`Paul Pillot` は canonical にまったく存在しない。3 行すべてが gap である。**
🔒 **gap は conflict ではない（`CDX-23`・Abreu 先例）。canonical にも `REGISTER.md` にも intake にも触れていない。**

🔴 **かつ、matcher はこれを正しく処理している。**
🔍 **evidence は 3 行とも「`canonical 384 生産者に一致・別名・近似いずれも無し: 'Paul Pillot'`」であり、
`proposed_canonical_producer = null`・`confidence 0.0`・4 状態すべて `unresolved`。**
🔴 **canonical に本当に無いものを「無い」と報告している。**
🔴 **Batch 15 が確立したとおり `unresolved` / `0.0` には少なくとも 4 つの原因があり、`evidence` 文字列だけが判別材料である。
本件の原因は「生産者そのものが canonical に不在」であり、Batch 12 型の過剰提案でも Batch 14 Promontory 型の過少提案でもない。**
🔴 **本 3 行は matcher の正常系（positive control）として記録に値する。**

🔴 **特筆すべきは行 1 である。`label = null` にもかかわらず、matcher はキュヴェを提案していない（`proposed_canonical_cuvee = null`）。**
🔴 **Batch 12 が実測した「`label = null` の 152 行にフラッグシップを提案し 147 行を `exact` と付す」挙動が、ここでは発火していない。**
⚠️ **ただしこれは matcher が賢いからではなく、生産者が canonical に不在で候補集合が空だったためと考えられる。
すなわち本行は Batch 12 型欠陥の反証にはならない。** → 下記 ④

### ⚠️ ② 🔴 **「何も公表していない」の第 7 の形 —— ドメインは生きている、ウェブだけが死んでいる**

🔴 **Batch 11 が列挙した 6 形（①サイトは生きているが更新停止 ②古いヴィンテージで凍結 ③ドメイン保有だが未公開 ④ドメイン未登録 ⑤登録簿が死んだ URL を持つ ⑥登録簿の `siteWebs` が空）は、いずれも本件を正確には記述しない。**

🔴 **本件の形を、証拠つきで定義する：**

| 層 | 実測 |
|---|---|
| **ドメイン登録** | 🏛 **生きている。**`DOMAINEPAULPILLOT.COM` 登録 2005-05-18 / 満了 2027-05-18 / 最終更新 **2026-04-17**（Gandi） |
| **DNS** | 🏛 **生きている。**`A 213.186.33.19`（OVH）／NS は Gandi 3 台 |
| 🔴 **メール** | 🔴 **生きている。**`MX 0 domainepaulpillot-com.mail.protection.outlook.com`（Microsoft 365）／`SPF v=spf1 include:spf.protection.outlook.com -all`（ハードフェイル）／`MS=ms22178102`（テナント検証トークン） |
| 🔴 **ウェブ** | 🔴 **死んでいる。**全パス `404`（OVH `Site not installed`、本文 4959 バイト）。HTTPS は接続不成立 |
| 🔴 **過去のウェブ** | 🔴 **2005-11-08 〜 2015-11-01 まで `200`。2016 年以降 2025 年まで捕獲はすべて `404`** |
| 🔴 **過去の中身** | 🔴 **Flash。**HTML は 900×550 の SWF を埋め込むだけの殻。**本文を持つ `tonton/*.swf` は Internet Archive に未捕獲＝復元不能** |

🔴 **第 7 の形：「ドメインを能動的に維持し、業務メールに使い続けながら、ウェブサイトだけを 10 年以上再公開していない生産者」。**
🔴 **さらにその下位形として「かつて公表していたが、それが Flash であり、本文が失われた」がある。**
🔴 **後者は取り込みパイプラインにとって特に厄介である —— `robots.txt` も `sitemap.xml` も無く、Wayback にも本文が無く、
`archive.org` の HTML を取っても Flash の殻しか返らない。「捕獲されている＝読める」は成り立たない。**

### ⚠️ ③ 🔴 **生産者スコープの衝突リスク（canonical 内には**まだ**無い。だからこそ記録する）**

🔍 🔴 **canonical に `Pillot` は 1 件も無い。したがって現時点で衝突は起きていない。**
🔴 **しかしシャサーニュ＝モンラッシェには Pillot 姓の生産者が少なくとも 4 軒ある：**

| 生産者 | 典拠 |
|---|---|
| 🔴 **`Domaine Paul Pillot`** | 🏛 **SIREN `491417333`／`3 rue du Clos Saint Jean`／EARL** |
| **`Domaine Jean-Marc & Antonin Pillot`** | 🏛 **Agence Bio `DOMAINE JEAN-MARC PILLOT`／SIRET `38301128500012`／`4 Route du Haut des Champs`**<br>⚠️ **syndicat のスラッグ `domaine-jean-marc-antonin-pillot`** |
| **`Domaine Fernand & Laurent Pillot`** | 🏛 **Agence Bio／SIRET `39023608100019`／`3 Chemin Puits Merdreaux`**<br>⚠️ **syndicat のスラッグ `domaine-fernand-laurent-pillot`** |
| **`Lamy-Pillot`** | 🏛 **Agence Bio `SCEA DOMAINE LAMY PILLOT`／SIRET `41180861100015`／`31 rte de Santenay`**<br>⚠️ **syndicat のスラッグ `lamy-pillot`** |

🔴 **4 軒は別 SIRET・別住所の独立した事業者であり、いずれも同じ村で 1er cru を名乗る。**
🔴 **かつ畑が重なる。**⚠️ **Batch 8 の `Michel Niellon` は syndicat 上で `Chassagne Montrachet 1er Cru « Le Clos Saint Jean »` を掲げており、
本件 OBP 行 3 と同一の畑である。`Clos Saint-Jean` は複数の生産者が持つ climat である。**
→ 🔴 **`Pillot` の姓一致、および climat 名の一致は、**必ず** producer scope 内で評価しなければならない。**
→ ⚠️ 🔴 **Batch 10 の教訓（`leflaive` の部分一致 16 件中 7 件のみが Domaine Leflaive）が、ここでは**姓**という形で再来する。
`pillot` の部分一致で生産者被覆率を数えると、4 軒が 1 軒に潰れるか、1 軒が 4 軒に膨らむ。**
→ 🔒 **matcher／集計の設計判断であり本書では決めない。**

### ⚠️ ④ 🔴 **`label = null` 行の非発火は Batch 12 欠陥の反証ではない（記録のみ）**

🔍 **行 1 は `label = null` だが `proposed_canonical_cuvee = null` である。**
🔴 **Batch 12 が実測した過剰提案が発火していないが、これは生産者が canonical に不在で候補集合が空だったためと解される。**
🔴 **すなわち「生産者が canonical に居る」場合の挙動は本件では検証できていない。Batch 12 の所見は依然として有効である。**
🔒 **本書は記述にとどめ、実装調査には入らない。**

### ⚠️ ⑤ **evidence 文字列の生産者件数と実測値が 1 件ずれる（観察のみ）**

🔍 **matcher の evidence は「`canonical 384 生産者`」と書く。**
🔍 **本書が同じ export（928 レコード）から数えた distinct な `producer` は **383** であり、空文字の `producer` を持つレコードは 0 件だった。**
⚠️ 🔴 **1 件のずれの原因は特定していない。**別スナップショット、別名テーブルの合算、正規化規則の差など複数の説明がありうる。
🔒 **本書は観察を記録するにとどめ、原因調査には入らない（規則 10）。**

### ⚠️ ⑥ 🔴 **正規化シェイプの再来 —— 先頭冠詞とハイフン**

🔍 🏛 🔴 **OBP `Charmois` ⇄ INAO `Le Charmois`（先頭冠詞の脱落）。**
🔴 **de Montille（`Clos de Roi`/`Clos du Roi`）・Ramonet（`Le Montrachet`/`Montrachet`）・Armand Heitz（`Perrières`/`Les Perrières`）に続く 4 例目である。**
🔍 🏛 🔴 **OBP `Clos Saint Jean` ⇄ INAO `Clos Saint-Jean`（ハイフンの脱落）。Batch 8 の Michel Niellon と同一文字列で同一の乖離。2 例目。**
🔴 **かつ本件では生産者自身の 2015 年の記述がハイフン付き `Clos Saint-Jean` であることまで確認できており、
「メニュー側の落ち」であることが**生産者由来の証拠**で言える。これは Niellon では取れなかった裏づけである。**
→ 🔒 **canonical の climat 名を INAO 準拠にするか印字準拠にするかはスキーマ判断であり本書では決めない。** → Open Questions 6

---

## Sources

### 🔴 サイト真正性の事前確認（**MANDATORY / `D-2026-08-05-09`**）

🔴 **本件の真正性確認は、通常と形が違う。「本物のサイトを見分ける」のではなく「サイトが存在しないことを確かめ、偽物が立っていないことを確かめる」作業である。**

| 検証項目 | 結果 |
|---|---|
| 🔴 **(0) そもそも生産者サイトが存在するか** | 🔴 **存在しない。**`domainepaulpillot.com` は `/`・`/robots.txt`・`/francais.htm`・`/english.htm`・`/intro.swf` のすべてに `404` を返す（実測、本文 4959 バイトで同一の OVH `Site not installed`）。HTTPS は接続不成立 |
| 🔴 **(a) 法定表示に実在の運営者名** | 🔴 **検証不能（サイトが無いため）。**Eric Rodez で主柱になった `mentions légales` 経路は、本件では最初から存在しない |
| 🔴 **(b) 非関連の免責表示が無い** | 🔴 **該当なし（サイトが無い）** |
| 🔴 **(c) 公的資料と一致する所在** | 🏛 🔴 **登記側は確定している。**INSEE-SIRENE：`DOMAINE PAUL PILLOT` / SIREN `491417333` / SIRET `49141733300011` / `3 RUE DU CLOS SAINT JEAN 21190 CHASSAGNE-MONTRACHET` / EARL(`6598`) / 設立 `2006-08-01` / 状態 `A` / NAF `01.21Z`<br>⚠️ 🔴 **ただし「この登記とこのドメインが同一主体である」ことを結ぶ書面は無い。**ドメインの RDAP は登録者を秘匿し、サイトが無いので法定表示も無い<br>🔴 **結ぶ材料として得たのは 2 点：①ドメインが Microsoft 365 の業務メールに使われている（＝実在の事業者が運用している）②2015 年の HTML の `<title>` と `<meta>` が `Domaine Paul Pillot` を名乗り、`viticulteur chassagne` を自称している。**⚠️ **状況証拠であり、法的な同一性の証明ではない** |
| 🔴 **(d) 商業・法務フッターの整合** | 🔴 **該当なし（サイトが無い）** |
| 🏛 🔴 **ドメイン登録の古さ** | 🏛 🔴 **合格。**`DOMAINEPAULPILLOT.COM` は **2005-05-18** 登録、2027-05-18 満了、**2026-04-17 更新**。21 年の継続登録であり、なりすまし用の新規取得ではない |
| 🔴 **偽サイト／なりすましの有無** | 🔴 **見つからなかった。**以下を DNS で機械的に probe し、いずれも **A レコード無し**：`paulpillot.com` / `paul-pillot.com` / `domaine-paul-pillot.com` / `domainepaulpillot.fr` / `paulpillot.fr` / `paul-pillot.fr` / `domainepaulpillot.net` / `domainepaulpillot.wine`（`LOOKALIKE_domain_probe_20260806.txt`）<br>🏛 **RDAP でも `.com` 側 4 件（`DOMAINEPILLOT.COM` / `PAULPILLOT.COM` / `PAUL-PILLOT.COM` / `DOMAINE-PAUL-PILLOT.COM`）はいずれも Verisign が `404` ＝未登録。`.fr` 側 3 件（`domainepaulpillot.fr` / `paulpillot.fr` / `paul-pillot.fr`）は AFNIC が `NOT_FOUND_DOMAIN_NAME_WITH_NAME`<br>🔴 **Internet Archive も `paulpillot.com` / `paul-pillot.com` / `domaine-paul-pillot.com` について捕獲 0 件（キャッシュの `CDX_*.txt` が 3 本とも 0 バイト）**<br>🔴 **すなわち Ramonet（`jean-claude-ramonet.fr` = ドメイン売却頁）や Pierre Girardin（`pierregirardin.com` = マルセイユの写真家）のような罠は、本件では立っていない** |
| ⚠️ 🔴 **`pillot.fr`** | 🏛 ⚠️ **登録されている（2002-05-28 登録、AFNIC、レジストラ SCALEWAY / BookMyName）。登録者は `Ano Nymous` として秘匿。**🔴 **当該生産者との関連を示す材料は無い。本書は使用していない** |
| ⚠️ 🔴 **`thierrypillot.com`** | 🏛 ⚠️ 🔴 **登録されている（2019-03-14 登録、満了 2027-03-14、Gandi）。**🔴 **取得した内容は Gandi の既定パーキング頁（「This domain name has been registered with Gandi.net」「thierrypillot.com is unavailable」）のみで、実質は空である**<br>🔴 **`robots.txt` を先に取得したところ `200` かつ本文が空＝制限なしであることを確認したうえで root のみ取得した（規則 6 遵守）**<br>⚠️ 🔴 **登録者は秘匿。共同 gérant の氏名と一致し、レジストラが `domainepaulpillot.com` と同じ Gandi であることは示唆的だが、**同一主体である証拠は無い**。本書はこれを生産者の資産として扱わない** |
| **年齢ゲート／bot 検出／CAPTCHA** | 🔴 **遭遇なし**（そもそも到達すべきサイトが無い）。**バイパスも一切行っていない** |
| 🔴 **`robots.txt` の遵守（規則 6）** | 🔴 **①生産者ドメインの `robots.txt` は `404`（＝存在しない）。制限すべき対象自体が無い。**<br>🔴 **② `chassagne-montrachet.fr` の `robots.txt` は `User-agent: * / Disallow: /wp-admin/ / Allow: /wp-admin/admin-ajax.php` のみ。本書が取得した `/producteurs/*` は Disallow 対象外である**<br>🔴 **③ `thierrypillot.com` の `robots.txt` は `200` かつ空＝制限なし。**<br>🔴 **AI エージェント宛の指示文（Batch 14 の Turley 型 injection）はいずれにも含まれていなかった** |

### 🔴 本調査で「著作者」を理由に退けた第三者資料（**本文には一切使用していない**）

🔴 **キャッシュの `REJECTED_third_party_sources.md` を引き継ぐ。いずれも本文を取得していない（fetch していない）。**

| URL | 種別 | 退けた理由 |
|---|---|---|
| `skurnik.com/producer/domaine-paul-pillot/` | 米国インポーター | 著作者が生産者でない（Batch 8 先例） |
| `caves-carriere.fr/en/1981-pillot-paul` | 仏小売 | 同上 |
| `wine-searcher.com/...` | 価格比較 | 同上 |
| `ny.vervewine.com/...` | 米小売 | 同上 |
| `lacaveduchateau.com/...` | 仏小売 | 同上 |
| `hartandcru.com/...` | 米小売 | 同上 |
| `souverainewine.com/domaine-pau-pillot` | 小売 | 同上 |
| `burgundy-report.com/.../paul-pillot-2017/` | 評論家 | 同上 |
| `insideburgundy.com/wine/2023-chassagne-montrachet-domaine-paul-pillot/` | 評論家 | 同上 |

⚠️ 🔴 **これらの要約が返した「13 ヘクタール」「1900 年 Jean-Baptiste Pillot 創業」「2004 年に Thierry と Chrystelle が継承」「6 つの 1er Cru」等の数値・沿革は、すべて上記の第三者由来であり、本ドシエは 1 つも採用していない。**
🔴 **そのうち「Thierry と Chrystelle が現・共同経営者である」ことのみ、🏛 INSEE-SIRENE / RNE で独立に裏づけが取れたため、登録簿を典拠として採用した。**
🔴 **`IMPORTER_*` として本文を保存した資料は 0 件である。`📄` レイヤーの資料も 0 件である。**

### ✅ 一次資料（**生産者ドメイン `domainepaulpillot.com` 由来。ただし 2005〜2015 年のアーカイブのみ**）

🔴 **真正性の連鎖：以下はすべて Internet Archive が `http://www.domainepaulpillot.com/` および `http://domainepaulpillot.com/` から捕獲したものであり、
そのドメインは 2005 年から現在まで同一登録（Verisign RDAP、Gandi）で継続している。**
🔴 **したがって「生産者ドメインから配信されていた」ことは確認できる。ゆえに `✅` を付す。**
⚠️ 🔴 **ただし「生産者が書いた」ことと「生産者ドメインから配信された」ことは同義ではない（Eric Rodez のデモコンテンツ先例）。本件では実際に SEO 詰め込み（`grand Cru`）が混入していることを確認しており、内容ごとに但し書きを付けている。**

| 資料 | 取得した情報 |
|---|---|
| ✅ 🔴 **`WAYBACK_2015_english.htm.html`（`/english.htm`）** | 🔴 **`<title>Domaine Paul Pillot</title>`。本文は無く、900×550 の Flash（`siteen.swf`）を埋め込むだけ**<br>🔴 **`<meta name="keywords">` と `<noembed>` に畑名の列挙（→ §Important Cuvées）** |
| ✅ 🔴 **`WAYBACK_2015_francais.htm.html`（`/francais.htm`）** | 🔴 **同一構造。埋め込む SWF が `site.swf`（仏語版）である点だけが異なる。`<meta>` の内容は英語版と完全に同一** |
| 🔴 **`WAYBACK_2015_englishun.htm.html` / `..._francaisun.htm.html`** | 🔴 **いずれも捕獲時点で `404 Not Found`（Apache の既定頁）。中身は無い** |
| ✅ ⚠️ **`WAYBACK_siteen.swf`（＋ `.raw` / `.strings.txt`）** | 🔴 **`http://www.domainepaulpillot.com:80/siteen.swf` から 2006-01-26 に捕獲されたもの。生産者ドメイン配信であることを CDX で確認した**<br>🔴 **文字列抽出の結果、含まれていたのはナビゲーションの参照先とフォームのラベルだけである ——<br>`tonton/lesvinsen.swf` / `tonton/actu.swf` / `tonton/contacten.swf` / `tonton/importateursen.swf` / `photo.swf`、および `Nom de l'envoyeur :` / `Adresse de l'envoyeur :` / `Sujet du message :` / `Attention aux champs obligatoires`（問い合わせフォーム）**<br>🔴 **ワイン名・畑名・造りの記述は 1 件も含まれない。**`chassagne` `charmois` `clos` `cru` `hectare` `aligot` 等で機械検索して該当 0 件<br>🔴 **すなわちこの SWF は外枠であり、本文は別 SWF にあった** |
| ⚠️ **`WAYBACK_intro.swf`（＋ `.strings.txt`）** | ⚠️ **言語選択のスプラッシュのみ。抽出できたのは `javascript:PleinEcran('english.htm')` / `javascript:PleinEcran('francais.htm')` / `englishun.htm` / `francaisun.htm` とローディングバーの変数名だけ。ワイン情報は 0 件** |
| 🔴 ⚠️ **`tonton/lesvinsen.swf` ほか本文 SWF** | 🔴 **取得できなかった。Internet Archive に捕獲が無い**（キャッシュの `CDX_full.txt` はドメイン全体走査で `robots.txt` と `favicon.ico` まで含むが、`tonton/` は 0 件）<br>⚠️ **本日の再走査は Internet Archive が `429 Too Many Requests` を返して成立しなかった（`CDX_RETRY_429_ratelimited.txt`）。この否定はキャッシュ済み CDX に依拠している** |

### 🏛 公的登録簿・一次資料

| 資料 | 取得した情報 |
|---|---|
| 🔴 🏛 **INSEE-SIRENE**<br>`recherche-entreprises.api.gouv.fr`<br>（`SIRENE_domaine_paul_pillot.json`） | 🔴 **`DOMAINE PAUL PILLOT` / SIREN `491417333` / SIRET `49141733300011` / TVA `FR33491417333` / 法形態 `6598`（EARL）/ 設立 `2006-08-01` / 活動開始 `2008-01-01` / NAF `01.21Z` / 状態 `A` / 事業所 1 / 住所 `3 RUE DU CLOS SAINT JEAN 21190 CHASSAGNE-MONTRACHET` / 座標 `46.936567165, 4.7252005187` / `caractere_employeur O` / `tranche_effectif_salarie 02`(2023) / IDCC `8262`・`7024`**<br>🔴 **役員（RNE、更新 2024-05-18）：`PILLOT Thierry`（1979-06、Gérant）／`MORTET (PILLOT) Chrystelle`（1981-11、Gérant）**<br>🔴 **`complements.est_bio = false` / `siege.liste_id_bio = null` / `liste_rge = null` / `est_patrimoine_vivant = false`** |
| 🏛 **INSEE 法形態コード表**<br>`id.insee.fr/codes/cj/niveauIII/6598`<br>（`INSEE_cj_6598.json`） | **`6598` = `Exploitation agricole à responsabilité limitée`（EARL）** |
| 🔴 🏛 **Agence Bio opendata**<br>`opendata.agencebio.org`<br>（4 ファイル） | 🔴 **`?q=paul pillot` → `nbTotal 0`**<br>🔴 **SIRET `49141733300011` 直接照会 → `nbTotal 0`**<br>🔴 **`?q=pillot` → 13 件、Paul Pillot を含まない。陽性対照として同村の `DOMAINE JEAN-MARC PILLOT`（2021-09-03）・`FERNAND & LAURENT PILLOT`（2021-09-05）・`SCEA DOMAINE LAMY PILLOT`（2023-02-23）を返す**<br>🔴 **Chassagne 周辺 → 23 件、Paul Pillot を含まない**<br>🔴 **これが本ドシエで最も価値の高い「不在の証明」である** |
| 🔴 🏛 **INAO cahier des charges `Chassagne-Montrachet`**<br>（PDF ＋ テキスト抽出） | 🔴 **`Version n° 2.2 du 15/09/2010`。白／赤のスティル。生産地域は Chassagne-Montrachet ＋ Remigny の 2 村。区画画定 1977/1978、1er cru は 1977 のみ**<br>🔴 **1er cru climat 一覧を実読。`Clos Saint-Jean`（ハイフン有り、一覧の筆頭）／`La Romanée`／`Les Grandes Ruchottes`／`La Grande Montagne`／`Cailleret`／`En Cailleret`／`Les Champs gain`／`La Boudriotte`／`Les Baudines`／`Les Embazées`／`En Virondot`／`La Roquemaure`／`Champs Jendreau`／`Les Chaumes`／`Les Fairendes`／`Les Petites Fairendes`／`Tonton Marcel` ほか**<br>🔴 **白の品種 `chardonnay B` ＋ `pinot blanc B` / 最低密度 9,000 本/ha / 1er cru 白 `55 hl/ha` / 係数 `0,80` / 表示規則（climat は appellation の後ろ・同大以下）**<br>🔴 **`mazur` の機械検索 0 件** |
| 🔴 🏛 **INAO cahier des charges `Saint-Aubin`** | 🔴 **白／赤のスティル。生産地域は Saint-Aubin 村のみ**<br>🔴 **1er cru climat 一覧に `Le Charmois`（冠詞 `Le` 有り）。lieudit は `Le Charmois` ＋ `En Vollon à l'Est (pour partie)`**<br>🔴 **白の品種 `chardonnay B` ＋ `pinot blanc B` / 最低密度 9,000 本/ha / 1er cru 白 `55 hl/ha`**<br>🔴 **出荷解禁：収穫年翌年の 3 月 31 日以降**<br>🔴 **`mazur` の機械検索 0 件** |
| 🏛 **INAO cahier des charges `Bourgogne`（2 版）** | 🏛 **AOC `Bourgogne` は「白・赤・ロゼのスティル」。`clairet` はロゼ、地理的名称 `La Chapelle Notre-Dame` は白・赤・ロゼ** |
| 🔴 🏛 **INAO cahier des charges `Bourgogne aligoté`** | 🔴 **「**白のみ**」。`Bourgogne` とは別個の AOC である** |
| 🏛 **Verisign RDAP**<br>`rdap.verisign.com/com/v1/domain/...` | 🔴 **`DOMAINEPAULPILLOT.COM`：登録 2005-05-18 / 満了 2027-05-18 / 最終更新 2026-04-17 / レジストラ Gandi SAS / NS Gandi 3 台 / `client transfer prohibited` / `delegationSigned false`**<br>🔴 **`THIERRYPILLOT.COM`：登録 2019-03-14 / 満了 2027-03-14 / NS Gandi**<br>🔴 **`DOMAINEPILLOT.COM` / `PAULPILLOT.COM` / `PAUL-PILLOT.COM` / `DOMAINE-PAUL-PILLOT.COM`：いずれも `404` ＝未登録** |
| 🏛 **AFNIC RDAP**<br>`rdap.nic.fr` | 🔴 **`domainepaulpillot.fr` / `paulpillot.fr` / `paul-pillot.fr`：いずれも `NOT_FOUND_DOMAIN_NAME_WITH_NAME`**<br>⚠️ **`pillot.fr`：登録あり（2002-05-28、SCALEWAY/BookMyName、登録者秘匿）。当該生産者との関連は無い** |
| 🔴 🏛 **DNS 実測**<br>（`LIVE_probe_20260806.txt`） | 🔴 **`domainepaulpillot.com`：`A 213.186.33.19` / `MX 0 domainepaulpillot-com.mail.protection.outlook.com` / `TXT "v=spf1 include:spf.protection.outlook.com -all"` ＋ `"MS=ms22178102"` / NS Gandi 3 台**<br>🔴 **HTTP 全パス `404`（OVH `Site not installed`、4959 バイト）。HTTPS 接続不成立** |
| 🏛 **Internet Archive CDX**<br>（`CDX_full.txt` 316 行） | 🔴 **`200` の HTML の最終捕獲 `2015-10-31` / `2015-11-01`。2016〜2025 年の捕獲はすべて `404`**<br>🔴 **捕獲された URL は 19 種のみ（`/`・`/english.htm`・`/englishun.htm`・`/francais.htm`・`/francaisun.htm`・`/intro.swf`・`/siteen.swf`・`/favicon.ico`・`/robots.txt` を www 有無で）。`tonton/` は 0 件**<br>🔴 **SWF の捕獲 13 件（`intro.swf` が 2006〜2015 に 12 件、`siteen.swf` が 2006-01-26 に 1 件）** |

### ⚠️ 村の syndicat（**`⚠️` 上限。Batch 8 Niellon 先例を踏襲。かつ本件では中身が空である**）

⚠️ 🔴 **`chassagne-montrachet.fr` は法定表示（mentions légales）を持たないため、Batch 8 は本サイトを `📄` に上げず `⚠️` で止めた。本書はその先例を踏襲する。**

| 資料 | 結果 |
|---|---|
| 🔴 ⚠️ **`/producteurs/domaine-paul-pillot/`（仏・英）** | 🔴 **ページは存在する。しかしテンプレートの見出しだけで、本文が完全に空である。**<br>🔴 **抽出できたのは `Domaine Paul Pillot` / `Découvrez son histoire.` / `L'histoire` / `Le travail de la vigne` / `Le savoir faire vinification et élevage.` / `Nous contacter.` / `Adresse :` / `Téléphone :` / `Mail :` —— **すべて見出しであり、値が 1 つも無い**<br>🔴 **HTML 生値でも `href="mailto:"` と `href="tel:"` が値なしで出力されている**<br>🔴 **英語版も同一（見出しが英訳されているだけ）** |
| 🔴 🏛 **陽性対照 `SYNDICAT_CONTROL_niellon.html`** | 🔴 **同一テンプレート・同一の抽出手順で、`Domaine Michel Niellon` は**完全な本文を返す** ——<br>沿革の散文（Michel NIELLON → 娘婿 Michel COUTOUX → 孫 Mathieu → 孫娘 Lucie）、`viticulture raisonnée`・`environ 8 hectares` の記述、醸造の散文、**白 6 品目の一覧**（`Chassagne Montrachet 1er Cru « La Maltroie »` / `« Le Champgains »` / `« Le Clos Saint Jean »` / `« Les Vergers »` / `« Les Chenevottes »` / `« Les Chaumées »`）＋ `Chevalier Montrachet Grand Cru` ＋ `Batard Montrachet Grand Cru`、住所 `Z.A LE Haut des Champs 21190 CHASSAGNE MONTRACHET`、電話 `0380247017`、メール `domainemichelniellon@orange.fr`<br>🔴 **すなわち抽出は正しく動いている。Paul Pillot の空欄は抽出の失敗ではなく、実際に空である** |
| 🔴 **Wayback 3 捕獲（2021-04-14 / 2023-02-08 / 2026-04-22）** | 🔴 **3 時点すべてで同じく空である。**🔴 **このページは一度も中身を持ったことがない（少なくとも 2021 年以降）** |
| ⚠️ **`/producteurs/` 一覧（29 スラッグ）** | ⚠️ **`domaine-paul-pillot` を含む 29 軒。Pillot 系は 4 軒（`domaine-paul-pillot` / `domaine-jean-marc-antonin-pillot` / `domaine-fernand-laurent-pillot` / `lamy-pillot`）** → §Canonical Conflict ③ |
| ⚠️ **`wp-json` の `producteurs` エンドポイント** | ⚠️ **`rest_no_route`（404）。構造化データは取得できない** |
| ✅ **`robots.txt`** | **`User-agent: * / Disallow: /wp-admin/ / Allow: /wp-admin/admin-ajax.php`。取得した `/producteurs/*` は Disallow 対象外。AI エージェント宛の指示文なし** |

🔴 **したがって syndicat から取れた事実は「この生産者が村の生産者一覧に載っている」ことだけである。**
🔒 **本書は syndicat 由来の記述を §Overview / §History / §Farming / §Winemaking / §Style のいずれにも使っていない（使える内容が存在しない）。**

### 取得できなかったもの / 読めなかったもの

- 🔴 ⚠️ **現行の生産者公式資料が存在しない。**ウェブサイト・PDF・プレスキット・SNS のいずれも、生産者ドメイン上に存在しない。
  🔴 **これが本ドシエ最大の欠落であり、Overview / History / Farming の実践 / Winemaking / Style の 5 節が書けない直接の原因である。**
- 🔴 ⚠️ **Flash 時代の本文（`tonton/lesvinsen.swf` ほか）が Internet Archive に捕獲されていない。**
  🔴 **失われた場所は特定できたが、内容は復元不能である。**⚠️ **本日の CDX 再走査は `429` で成立しなかった。**
- 🔴 ⚠️ **村の syndicat のページが空である。**（陽性対照で実証済み。2021 年以降ずっと空。）
- 🔴 ⚠️ **面積・区画・樹齢・栽培方法・醸造・熟成・テイスティングノート・沿革・創業年・当主の経歴が一切不明。**
- 🔴 ⚠️ **ラベルの実物を 1 枚も取得できていない。**ラベル上の名乗り・格付表示・生産者住所表示のいずれも未確認。
- ⚠️ **電話番号・メールアドレスが不明。**syndicat の欄は空、生産者サイトは存在しない。
- ⚠️ 🏛 **有機以外の認証（HVE・Terra Vitis・Demeter）の登録簿に到達していない。**
  🔴 **到達していないことは不在の証拠ではない。**
- ⚠️ 🏛 **`thierrypillot.com` の登録者が秘匿されており、当該生産者との関係を確認できていない。**
- ⚠️ 🔴 **キャッシュ内の `RDAP_domainepillot.com.json` と `RDAP_thierrypillot.com.json` は、`.com` のドメインを AFNIC（`.fr` レジストリ）に問い合わせた結果であり、その `NOT_FOUND` は無効である。**
  🔴 **本書は Verisign に問い直し、`thierrypillot.com` が**実際には登録されている**ことを確認した（`RDAP_RECHECK_verisign_20260806.txt`）。**
  🔴 **キャッシュ済みの否定的証拠であっても、正しいレジストリに当たっているかを検証しなければならない。**

### canonical / OBP（🔍 THÉSEUS DB。**読み取りのみ・無変更**）

🔍 **canonical: `/Users/akiomatsumoto/Theseus_Phase0/migration/out/export/db_wine_canonical.json`（928 レコード、distinct producer 383）を機械走査。
`producer == 'Paul Pillot'`（正規化後）は **0 件**。`producer` への部分一致 `pillot` も **0 件**。レコード全文への部分一致でも `pillot` は **0 件**。**
🔍 **参考：`chassagne` 部分一致 14 件／`clos saint` 12 件（`Clos Saint-Jean` は 0）／`saint-aubin` 1 件／`charmois` 0 件／`montrachet` 44 件。**
🔍 **OBP: `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（704 行）に 3 行。
`source_row_id` = `obp-beverage-2026-08:d0b3d88650`（Bourgogne / $150）/ `:f27eba029f`（Charmois / $320）/ `:6f553a5709`（Clos Saint Jean / $545）。
3 行とも `match_state` / `producer_state` / `cuvee_state` / `vintage_state` が `unresolved`・`confidence 0.0`・
`source_quality_flags = []`・`reviewer_note = ""`・`_collision_risk = LOW`・`proposed_canonical_*` はすべて `null`・
`evidence = ["canonical 384 生産者に一致・別名・近似いずれも無し: 'Paul Pillot'"]`。**
⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・ARIADNE のいずれも編集していない。**

---

## Confidence

```
reached_70: NO (~52%)
confidence: Low-Medium
```

🔴 **これは bar 未達だが、正しい結果である。**
🔴 **資料が「見つからなかった」のではなく、「存在しないことを証明した」。**
🔴 **不在は 5 系統で機械的に立証してある —— ①現行ウェブの `404`（全パス・HTTPS 不成立）②CDX 全走査（2016 年以降 `200` ゼロ）
③本文 SWF の未捕獲 ④syndicat の空欄（陽性対照つき）⑤ Agence Bio の不在（2 段の陽性対照つき）。**
🔴 **padding は 0 である。第三者資料は 9 件を実名で退け、1 件も本文に使っていない。**

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 **法人名・SIREN・SIRET・TVA・法形態（EARL / `6598` を INSEE のコード表で定義まで確認）・設立日・活動開始日・NAF・住所・座標・共同 gérant 2 名の氏名と生年月が INSEE-SIRENE / RNE で確定した**<br>🏛 **ドメインの登録・DNS・MX・SPF まで実測した**<br>⚠️ 🔴 **ただしラベル実物が未取得で、ラベル上の名乗りは未確認。`Paul Pillot` 本人が誰かも不明。法定表示（mentions légales）が存在しないため、登記とドメインを結ぶ書面が無い** |
| 🔴 **Overview** | 🔴 **Low** | 🔴 **生産者による自己規定が存在しない。**書けたのは登記事項の言い換えと、2015 年のキーワード欄から読める 2 点（`viticulteur` を名乗る／白と赤を扱う）だけである |
| 🔴 **History** | 🔴 **Low** | 🔴 **沿革が皆無。創業年・世代・継承・畑の取得史のいずれも不明。**<br>🏛 **書けたのは登記とドメインの日付だけで、そこに「ワイン」の事実は 1 つも無い。**🔴 **法人設立 2006 年を創業年と誤読させない注記を置くことが、本節の実質的な仕事だった** |
| **Location** | ⚠️ **Medium** | 🏛 **本拠の commune・住所・座標が確定。3 つの AOC の cahier des charges を実読し、色・生産地域・品種・密度・収量・出荷解禁を条文で押さえた**<br>🔴 ⚠️ **しかしこの生産者**自身**の畑については、面積・区画・樹齢・向き・標高・土壌のすべてが不明である。**⚠️ **2015 年のキーワード欄の畑名は所有の証明にならない** |
| 🔴 **Farming** | 🔴 **Medium-High（ただし証明したのは「不在」である）** | 🔴 **Agence Bio 不在を 5 経路・2 段の陽性対照（同村同姓 3 軒／村 23 軒）＋ INSEE の `est_bio: false` で立証した。**🔴 **Batch 15 の教訓（Agence Bio は false negative 経路を 3 つ持つ／positive control 必須）を正面から踏まえている**<br>🔴 ⚠️ **一方、栽培の実際については 1 文字も書けていない。「認証が無い」以上のことは何も言えない。**🔴 **practised vs certified の区別を Must-Not-Say に固定した** |
| 🔴 **Winemaking** | 🔴 **Low** | 🔴 **生産者由来の記述がゼロ。**🔴 **ただし「かつて書かれていた場所」（`tonton/lesvinsen.swf`）を特定し、それが復元不能であることまで示した点は、単なる空白より価値がある**<br>🏛 **書けたのは AOC の下限規定だけで、これはこの造り手の特徴ではない** |
| 🔴 **Style** | 🔴 **Low** | 🔴 **完全に書けない。**公式ノートが無く、公表する場所も無く、syndicat の該当見出しも空である。🔴 **第三者で埋めない判断の結果であり、意図的に空である** |
| 🔴 **Important Cuvées** | ⚠️ **Medium-High** | 🏛 🔴 **3 行すべてについて、appellation と格付を INAO の条文で確定した。`Clos Saint-Jean`（ハイフン）と `Le Charmois`（冠詞）の法定形を一覧から実読し、OBP との乖離を特定した**<br>🔴 **ブリーフが懸念した「白の `Clos Saint-Jean` は矛盾ではないか」を、CdC の条文（1er cru 一覧が色別に分かれていない）で解消した。floor 案件ではない**<br>🔴 **行 1 を 1 本に絞ることを明示的に拒否し、候補集合を提示した（Batch 12 の反射を回避）**<br>⚠️ 🔴 **ただし 2023 年の実在を生産者資料で確認できておらず、各キュヴェの中身（区画・造り・味）は完全に不明である** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **gap を 928 レコードの機械走査で確定（完全一致 0・producer 部分一致 0・全文部分一致 0）。**🔴 **matcher が正常系であることを evidence 文字列で確認し、原因を 4 分類から特定した**<br>🔴 **「何も公表していない」の第 7 の形を DNS まで降りて定義。**🔴 **Pillot 4 軒の将来的スコープ衝突、`label=null` 非発火の非反証性、生産者件数の 1 件ずれ、冠詞／ハイフンの反復シェイプを記録** |
| 🔴 **Staff Notes** | 🔴 **High** | ⚠️ **13 項目。🔴「造り手はこう言っています」「創業 1900 年」「13 ヘクタール」「シャルドネです」「密植・低収量です」「畑の中に蔵が」「年の違い」「ブルゴーニュ・ブランです」「オーガニックです／ではありません」「ロマネを持っています」「グラン・クリュ」「ピヨとだけ呼ぶ」「サン＝トーバンはシャサーニュの畑」の 13 の誤りを塞いだ**<br>🔴 **資料が無い生産者ほど卓上での作話リスクが高い。本節が本ドシエで最も実務価値が高い** |
| **総合** | 🔴 ⚠️ **Low-Medium（~52%）—— bar 未達。ただし「証明された未達」である。** | 🔴 **言えること：この事業者が法的に何者か（EARL・SIREN・住所・共同 gérant 2 名・設立日）、3 本がどの AOC のどの格付でどの climat か（INAO 条文で確定）、法定名とメニュー表記がどう食い違うか、有機認証が無いこと（陽性対照つき）、そしてなぜ資料が無いのか。**<br>🔴 **言えないこと：畑・面積・栽培・醸造・熟成・味・沿革・当主・ラベル、そして 2023 年のこの 3 本そのもの。**<br>🔴 **すなわち「このワインはどういうワインですか」に、生産者の言葉では一切答えられない。**<br>🔴 **$545 の 1er cru を売る卓で、造り手について語れることが登記事項しか無いというのは、実務上きわめて重い欠落である。**<br>🔴 **一方で「言わない」で回避できる項目に整理してあり、卓上で嘘をつく経路は 13 項目で塞いである。**<br>🔴 **小規模ブルゴーニュ・ドメーヌの sub-bar 群（Roulot ~60% / Niellon ~60% / Ramonet ~35% / PY Colin-Morey ~30%）に連なる 5 例目であり、`~52%` はその帯の中央にある。**<br>🔴 **これはリサーチの失敗ではない。ブルゴーニュの小規模ドメーヌが構造的に何も公表しないという、この帯全体に共通する事実の 5 回目の確認である。** |

---

## Open Questions

1. 🔴 **創業年と世代 —— そもそも `Paul Pillot` は誰か。**
   🔴 **法人 `DOMAINE PAUL PILLOT`（EARL）の設立は `2006-08-01` だが、これは法人設立日であって創業年ではない。**
   **`Paul Pillot` 本人の生没年、当主だった期間、Thierry / Chrystelle との続柄のいずれも、生産者資料・公的登録簿の双方が沈黙している。**
   → **造り手への直接照会案件。第三者媒体（「1900 年創業」等）では埋めない。**
2. 🔴 **畑 —— 面積・区画・格付ごとの内訳。**
   🔴 **本ドシエ最大の欠落の 1 つ。ha も区画名も樹齢も不明である。**
   ✅ ⚠️ **2015 年のキーワード欄には `Clos Saint-Jean` / `Les Charmois` / `Romanée` / `Grandes Ruchottes` / `Les cailleret` / `La Grandes Montagne` / `Les Champs gains` / `Mazures` / `Bourgogne Aligoté` が挙がるが、キーワード欄であり 8 年前である。**
   🔴 **特に `Mazures` は Chassagne・Saint-Aubin いずれの 1er cru 一覧にも無く、同定できていない。**
   → **造り手への照会（現行のラインナップ表と区画一覧の提供依頼）が最短の経路である。**
3. ⚠️ **`MORTET (PILLOT) Chrystelle` の姓の読み。**
   🏛 **登記の書式は婚姻名と出生名の併記だが、どちらが出生名かを登記は明示しない。**
   🔴 **Chrystelle が Pillot 家の出なのか、Thierry の配偶者なのかで、事業の性格の説明が変わる。**
   → **登記の一次資料（Kbis / RNE の全文）を取れば決着する可能性がある。本調査は API の要約しか見ていない。**
4. 🔴 **行 1（$150 の `Bourgogne`）は何か。**
   🔍 **`label = null`。AOC `Bourgogne` の白か、AOC `Bourgogne aligoté`（生産者が 2015 年に自ら挙げていた）か。**
   🏛 **両者は別個の AOC であり、印字を額面どおり取れば前者だが、メニューの略記の可能性が残る。**
   → 🔴 **現物のボトル／ラベル確認、または店への照会で即決する案件。本書は 1 本に絞ることを拒否した。**
5. ⚠️ 🏛 **有機以外の認証（HVE・Terra Vitis・Demeter）。**
   **本調査はこれらの登録簿に到達していない。**
   **⚠️ 到達していないことは不在の証拠ではない。日を改めた到達に価値がある。**
6. ⚠️ 🔴 **canonical 昇格時の climat 名の正書法。**
   🏛 **INAO の法定形は `Clos Saint-Jean`（ハイフン）と `Le Charmois`（冠詞）。OBP はどちらも落としている。**
   ✅ 🔴 **本件では生産者自身の 2015 年の記述がハイフン付き `Clos Saint-Jean` であることまで確認でき、「メニュー側の落ち」と言える。**
   **canonical を INAO 準拠にするか印字準拠にするかは、de Montille / Ramonet / Armand Heitz / Niellon と共通の判断である。**
   → 🔒 **スキーマ／方針の判断であり本書では決めない。**
7. ⚠️ 🔴 **`Pillot` の producer scope。**
   🏛 **シャサーニュに Pillot 姓の独立した生産者が少なくとも 4 軒ある（Paul / Jean-Marc & Antonin / Fernand & Laurent / Lamy-Pillot）。
   canonical にはまだ 1 軒も無いが、入り始めた時点で姓の部分一致は必ず壊れる。**
   🔴 **Batch 10 の `leflaive` 事案（部分一致 16 件中 7 件のみが該当）が、ここでは「姓」という形で再来する。**
   → 🔒 **matcher／集計の設計判断であり本書では決めない。**
8. ⚠️ 🔴 **`thierrypillot.com` は当該生産者のものか。**
   🏛 **2019-03-14 登録、Gandi（`domainepaulpillot.com` と同一レジストラ）、内容は Gandi の既定パーキング頁のみ、登録者は秘匿。**
   🔴 **共同 gérant の氏名と一致するが、証拠は無い。**
   → **もし当該生産者のものであれば、「新サイトを作る意図はあったが実現していない」という読みが立つ。造り手への照会で決着する。**
9. 🔴 **本文 SWF の別経路での復元。**
   🔴 **`tonton/lesvinsen.swf` は Internet Archive に無い。**
   ⚠️ **本日の CDX 再走査は `429` で成立しなかったため、日を改めた再確認に値する。**
   **他のウェブアーカイブ（`archive.today` 等）に当たる余地もあるが、本調査では未実施である。**
