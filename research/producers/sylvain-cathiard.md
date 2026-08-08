# Sylvain Cathiard

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 0 件である。** `migration/out/export/db_wine_canonical.json` の
> **928 レコード**全体を機械走査し、①`producer` 欄が `Sylvain Cathiard` であるものは **0 件**、
> ②レコード全文への部分一致で文字列 `cathiard` を持つものも **0 件**であることを実測した。
> **この生産者は canonical に一切存在しない。** Abreu / Soter / Colgin / Dunn と同型で、**通算 8 例目**である。
> OBP は 2 行。**したがって本件の 2 行は「照合に失敗した」のではなく「照合すべき相手が無かった」。**
> 🔒 **canonical も `REGISTER.md` も intake も migration も docs/state も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— 🔴 **本件では 0 件である。§Identity・§Sources に不在の証明を置く**
> `📄` **生産者著作だが現行サイトから消えている資料** —— 🔴 **本件では 0 件**（Internet Archive 全履歴を列挙した結果、
>    唯一かつて登録されていた候補ドメインの保存分は**すべてドメイン・パーキングの雛形**であった）
> `🏛` **公的登録簿／規制一次資料** —— **`recherche-entreprises.api.gouv.fr`（INSEE・RNE）／
>    INAO cahier des charges 2 本（AOC Nuits-Saint-Georges・AOC Bourgogne）／**DGFiP 地籍（etalab cadastre）の
>    小字（lieux-dits）ポリゴン**／IGN RGE ALTI 標高／geo.api.gouv.fr／Agence Bio opendata／RDAP（AFNIC・Verisign）**
> `🏢` **親会社／グループの公表資料** —— 🔴 **本件では親会社が存在しない**（§Identity）
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 🔴 **一次資料となる生産者ドメインは存在しない。本書の事実はすべて 🏛 公的登録簿・規制文書に依る。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— OBP 2 行の 2 つの名前は、**どちらも DGFiP 地籍に実在する小字**である。
> しかも**同じ 1 つのコミューヌの中**にある。**
>
> 🏛 **`AUX THOREY`** と 🏛 **`LES DAMES HUGUETTES`** は、いずれも **INSEE コミューヌ `21464`
> （Nuits-Saint-Georges）**の地籍小字として、DGFiP／etalab の `cadastre-21464-lieux_dits.json.gz`（実取得）に
> **ポリゴン付きで**収録されている（`created 2006-06-02` / `updated 2014-02-24`）。同ファイルは同コミューヌに
> **200 個のポリゴン／158 個の異名**を持つ。
>
> 🔴 **したがってメニュー 2 行は「1 つは畑名、1 つは蔵の造語」ではない。**両方とも地籍小字名**である。**
> 🔴 **そして両方とも Nuits-Saint-Georges コミューヌにある。**銘柄名が `Nuits-Saint-Georges` と
> `Bourgogne Hautes Côtes de Nuits` に割れているのは、**村が違うからではなく、同じ村の中で標高が違うから**である。**
>
> 🏛 **IGN RGE ALTI で 4 点の標高を実測した（`data.geopf.fr/altimetrie`）：**
>
> | 🏛 小字（地籍・コミューヌ 21464） | 重心座標 | 🏛 IGN 標高 |
> |---|---|---|
> | 🏛 **`LES DAMES HUGUETTES`（北のポリゴン）** | 4.93066 / 47.13643 | 🔴 **391.3 m** |
> | 🏛 **`LES DAMES HUGUETTES`（南のポリゴン）** | 4.93175 / 47.12649 | 🔴 **313.6 m** |
> | 🏛 `AUX THOREY` | 4.94152 / 47.14803 | **265.2 m** |
> | 🏛 `LES SAINTS-GEORGES`（村の頂点の 1er Cru・対照） | 4.93727 / 47.12169 | **250.3 m** |
>
> 🔴 **→ `Les Dames Huguettes` は `Les Saints-Georges` の**ほぼ真西・63〜141 m 上**にある。
> 経度も 4.9317 / 4.9307 と、コート側（4.9373 / 4.9415）より**西**である。
> **「オート（＝高い）・コート」という名前が、実測標高でそのまま裏づけられた。**
> これは伝聞ではなく、**地籍ポリゴンと国土地理院標高から機械的に出した数値**である。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— 2 つの印字は、どちらも INAO の規約と**逐語で整合する**。ただし整合の**根拠条文が違う**。**
>
> 🏛 **行 2（`Aux Thorey`）—— AOC Nuits-Saint-Georges の cahier des charges（`file` で PDF 確認 →
> **本文冒頭で AOC 名を実読** → md5 `cafa9af8c3d87a3e99477c67b437e0ca`・16 頁・
> `homologué par l'arrêté du 24 décembre 2024 publié au JORF du 03 janvier 2025`）の
> **LISTE DES CLIMATS を全件列挙した結果、`Aux Thorey` は 41 climats のうち第 9 番目に実在する。****
> 🔴 **綴りは **`Aux Thorey`（単数・末尾 s なし）**。ブリーフが疑った `Aux Thoreys` という綴りは**条文に存在しない**。
> メニューの印字は法定綴りと**完全一致**である。**
>
> 🏛 **行 1（`Les Dames Huguette`）—— `Bourgogne Hautes Côtes de Nuits` は独立 AOC ではない。
> **AOC `Bourgogne` の「dénomination géographique complémentaire（補完的地理的呼称）」**である
> （AOC Bourgogne cahier des charges・`arrêté du 11 décembre 2023`・JORF 2023-12-22・md5
> `5bc01de8a435f9204766d3cdee95d640`・35 頁・本文で AOC 名実読）。同条文 §II 2° が列挙する 14 の補完呼称の
> 1 つとして `« Hautes Côtes de Nuits »` が**逐語で**入っている。**
> 🏛 🔴 **そして小字の印字は同 cahier §XII 2° d) が明示的に許している —— 逐語：
> 「**L'étiquetage des vins bénéficiant de l'appellation d'origine contrôlée peut préciser le nom d'une unité
> géographique plus petite, sous réserve : - qu'il s'agisse du nom d'un **lieu-dit cadastré**; - que celui-ci figure
> sur la **déclaration de récolte**.**」**
> 🔴 **→ 条件は 2 つ。①**地籍に登録された小字であること** ②**収穫申告書に載っていること**。
> ①は本書が 🏛 地籍で**実証した**。②は非公開書類なので**確認できない**（⚠️）。
> **したがって「この印字は規約上ありうる」までは言える。「規約に適合している」と断定はしない。****
> 🏛 **同一の条文が AOC Nuits-Saint-Georges 側 §XII 2° b) にも**一字一句同じ文言で**存在する。2 つの AOC が
> 同じ規則を共有している。**
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— 綴りが違う。地籍は**複数形**、メニューは**単数形**。**
> 🏛 **地籍の登録名は `LES DAMES HUGUETTES`（**末尾 s あり**）。**
> 🔍 **OBP の印字は `'Les Dames Huguette,'`（**末尾 s なし**）、`_parts.label` も `Les Dames Huguette`。**
> 🔴 **1 文字の差だが、`Aux Thorey` の側では法定綴りと完全一致していることを考えると、**この行だけ落ちている**。
> 本書は「メニューの誤植」とも「蔵がそう刷っている」とも**断定しない** —— 蔵のラベル現物を取得できていないからである。
> **canonical に昇格させる際は `Les Dames Huguettes`（地籍綴り）を正とし、`Les Dames Huguette` を別名として保持すべき**、
> というのが本書の提案である（→ §Canonical Conflict ②）。**
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— `CDX-43` は本件で**強く発動する**。しかも**登録簿そのものが罠を張っている**。**
> 🏛 **NAF `01.21Z`（Culture de la vigne）で `cathiard` を検索すると **7 件**返る。うち **Côte-d'Or は 1 件だけ**で、
> 残り 6 件は**すべてジロンド県（ボルドー）**である。**
> 🔴🔴 **決定的な罠 —— Agence Bio opendata に `?nom=cathiard` を投げると、返るのは **1 件だけ**、しかもそれは
> **`D.CATHIARD` / `CATHIARD Daniel` / MARTILLAC（33650）** ——**ボルドーの Cathiard 家**である。
> 一方 ヴォーヌ＝ロマネの蔵の SIRET（`49749771900029`）を直接投げると **`nbTotal: 0`**。**
> 🔴 **→ 「Cathiard は有機認証を持っている」と名前検索だけで結論すると、**スミス・オー・ラフィットの認証を
> ヴォーヌ＝ロマネの蔵に付け替える**ことになる。これは `CDX-43` の最も危険な形である。**
> 🏛 **陽性対照：同 API に `?nom=leflaive` を投げると 4 件を SIRET つきで正しく返す。到達失敗ではない。**
>
> 🔴🔴 **本ドシエ最大の収穫 ⑤ —— 蔵は**ウェブに一切発信していない**。これは推測ではなく、3 経路で証明した。**
> 🔴 **`✅` レイヤーの資料は本書に **1 件も無い**。詳細は §Identity・§Sources。要約すると：**
> **①RDAP（正しい権威に対して）—— `.fr` は AFNIC（`rdap.nic.fr`）、`.com` / `.net` は Verisign
> （`rdap.verisign.com`）。蔵に紐づきうる **18 ドメイン**を照会し、**登録されているのは `cathiard.fr` と
> `cathiard.com` の 2 つだけ**。しかもその 2 つは**蔵のものではない**（下記）。残り **16 は未登録**。**
> **②Internet Archive CDX 全履歴 —— かつて存在した唯一の候補 `sylvain-cathiard.com` の保存は
> **生涯で 11 行のみ**（2013-07-02 〜 2014-12-25）。実体を取得したところ**全部が
> `united-domains.de` のドイツ語パーキング雛形（「Hier entsteht …」＝「ここに（サイトが）できます」）**であり、
> `robots.txt` も `favicon.ico` も**ホームページと同じ digest** を返していた（＝全パス同一のプレースホルダ）。
> **蔵のサイトは一度も存在したことがない。****
> **③appellation body —— BIVB（`www.bourgogne-wines.com`）の `sitemap.xml` を実取得し、
> **4,194 URL を全件列挙**した。`cathiard` は **0 件**。陽性対照として `nuits-saint-georges` は **42 件**ヒットする。
> **業界団体の公開サイトにもこの蔵の頁は無い。****
> 🔴 **したがって本書は 70% の bar を **超えない**。それは調査の不足ではなく、**この生産者が公表していない**という
> 測定結果である。§Confidence に `reached_70: NO` と書く。**

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Sylvain Cathiard`。表記ゆれ 0。`section_path` は 2 行とも `["FRANCE \| RED", "BURGUNDY"]`、`layout: producer_heading`、`flags: []`。intake 側の連番は `source_line_no` 1001 / 1002 で**メニュー上で隣り合っている** |
| 🔴 **Canonical Name** | 🔍 🔴 **存在しない。**928 レコード中 `producer == "Sylvain Cathiard"` は **0 件**、レコード全文への `cathiard` 部分一致も **0 件**。canonical の異なる `producer` 値は実測 **383** 個であり、そのどれでもない |
| 🔍 **衝突（hits と分けて報告）** | 🔍 **部分一致の偽陽性は `cathiard` については **0 件**（＝衝突なし）。ただし関連語で 1 件の衝突を検出した —— `huguette` を 928 レコードに当てると **1 件**ヒットするが、それは `jean-velut-temoignage-2015` の散文中の「Jean Velut and his wife **Huguette**」であり、**シャンパーニュ生産者の配偶者の実名**である。本件の小字とは**無関係**。`thorey` / `hautes cotes de nuits` はいずれも **0 件** |
| 🔴 **法人名（SIRET 粒度）** | 🏛 🔴 **`DOMAINE SYLVAIN CATHIARD ET FILS`**<br>🏛 **SIREN `497497719` ／ **SIRET（siège）`49749771900029`** ／ 住所 **`24 RUE DE LA GOILLOTTE 21700 VOSNE-ROMANEE`**（`codeCommune 21714`・座標 `47.158473 / 4.954350`）／ NAF **`01.21Z`（Culture de la vigne）** ／ nature juridique **`5710`（SAS）** ／ `date_creation` **`2007-01-01`**（siège 事業所は `2013-08-01`）／ TVA **`FR50497497719`** ／ `etat_administratif: A`（稼働中）／ 事業所 2 件（うち稼働 1 件）／ 従業員規模コード `03` ／ convention collective `7024`<br>🏛 **`finances` 2025：`ca: 0`（非開示）／`resultat_net: 3 150 187 €`**<br>🏛 **`complements.est_bio: false`** |
| 🔴🔴 **署名は `Sylvain` か `Sébastien` か —— 登記が答える** | 🏛 🔴 **法人 `497497719` の `dirigeants` は **1 名のみ** —— **`CATHIARD, SEBASTIEN JULIEN`（1984 年 3 月生・`Président de SAS`）**。**`Sylvain Cathiard` はこの法人の役員ではない**（`date_mise_a_jour_rne: 2024-07-01`）<br>🔴 **→ ブリーフの問いへの答え：**登記上、現在この蔵を代表しているのは Sébastien Cathiard である**。ただし **法人名は `DOMAINE SYLVAIN CATHIARD ET FILS` のまま**であり、**改称されていない**<br>🔴🔴 **→ canonical の生産者文字列への含意：**`Sylvain Cathiard` を canonical キーにすることは、登記名（`DOMAINE SYLVAIN CATHIARD ET FILS`）の中核部分と一致するので**支持される**。「Sébastien に改称された」は**登記が支持しない**<br>⚠️ 🔴 **本書は「Sébastien が当主である」「Sylvain が引退した」とは**言わない**。登記が言っているのは「Sébastien が SAS の président である」ことだけである。父子関係も承継の経緯も、**登記からは読み取れない**（`GFA` の共同記載から**同一家系であること**までは言える —— 下段）。第三者記事は §Sources の不採用リストに隔離した** |
| 🔴🔴 **同名の別法人（`CDX-43` チェック・全件）** | 🏛 **`?q=cathiard` で登記全体を検索すると **110 件**。NAF `01.21Z` に絞ると **7 件**。その 7 件は地理的に**2 つの塊**に完全に分かれる：**<br>🏛 🔴 **【A】コート・ドール（本件）—— 1 件のみ**<br>　🏛 **`DOMAINE SYLVAIN CATHIARD ET FILS` `497497719`・**VOSNE-ROMANÉE 21700**・`01.21Z`・稼働 ← **本件・唯一の瓶詰主体****<br>🏛 🔴 **【B】ジロンド（ボルドー）—— 6 件**<br>　🏛 **`D.CATHIARD` `389831579`・**MARTILLAC 33650**・`01.21Z`・1992-12-18・SAS**（🏛 Agence Bio が `CATHIARD Daniel` として保持）<br>　🏛 `SCEA CANTELYS` `488420142`・MARTILLAC 33650・2006-06-30<br>　🏛 `CHATEAU BARDE HAUT` `389905548`・SAINT-CHRISTOPHE-DES-BARDES 33330<br>　🏛 `EARL E.L.V.` `490144706`・SAINT-CHRISTOPHE-DES-BARDES 33330<br>　🏛 `CHATEAU HAUT BERGEY` `329197735`・LÉOGNAN 33850<br>　🏛 `CLOS L EGLISE` `411066996`・POMEROL 33500<br>　🏛 **`SYLVIANE GARCIN (CATHIARD)` `382198844`・LÉOGNAN 33850**（NAF `47.25Z`・酒類小売）<br>🔴🔴 **→ 分離は SIREN 以前に**県で成立する**。Côte-d'Or（21）と Gironde（33）は 600 km 離れている。**`Cathiard` という姓だけでは、ブルゴーニュとボルドーの**完全に無関係な 2 つの家**を区別できない**<br>🔴 **`cathiard.fr` / `cathiard.com` を「Cathiard の公式サイト」と扱ってはならない**（下段） |
| 🔴 **同一家系の関連法人（コート・ドール・非 `01.21Z`）** | 🏛 **`SYLVAIN CATHIARD` `340405091`・**`68.20B`（不動産賃貸）**・`11 RUE SAINT-BERNARD 21700 NUITS-SAINT-GEORGES`・1981-12-31 設立・稼働・dirigeant `CATHIARD, SYLVAIN`<br>🔴 **これは**ぶどう栽培法人ではない**。名前が完全に `Sylvain Cathiard` なので最も紛れやすいが、**瓶詰主体ではない****<br>🏛 🔴 **`GFA FAMILLE CATHIARD` `405387101`・`68.20B`・同 `11 RUE SAINT-BERNARD` NSG・1996-04-05・稼働・**associés: `CATHIARD, SYLVAIN`（**1953 年生**・`Gérant et associé indéfiniment responsable`）＋ `CATHIARD, SEBASTIEN JULIEN`（1984 年生・`Associé indéfiniment responsable`）**<br>🔴 **→ この 1 件だけが、**Sylvain（1953）と Sébastien（1984）が同一の家族団体に属することを登記上で示す**。GFA ＝ **Groupement Foncier Agricole**（農地保有組合）であり、**畑を保有し栽培法人に貸す**という形態である。⚠️ **ただし「GFA が畑を持ち domaine に貸している」ことを示す一次証拠は取得していない**（賃貸借契約は非公開）。本書は GFA の**法形式が何であるか**までしか言わない**<br>🏛 `SEBASTIEN CATHIARD` `914049010`・`68.20B`・**`24 RUE DE LA GOILLOTTE` VOSNE-ROMANÉE（蔵と同一住所）**・2021-04-15<br>🏛 ⚠️ **`HOLDING CATHIARD` `980177109`・`64.20Z`（持株会社）・`15 RUE JEAN-BAPTISTE BOUHEY 21700 **VILLERS-LA-FAYE**`・2023-07-01・`Président de SAS` = `CATHIARD, SEBASTIEN JULIEN`**<br>🏛 ⚠️ **`SCNA CATHIARD` `952242931`・`55.20Z`（宿泊業）・同 Villers-la-Faye 住所・2023-04-17・`Gérant` = `CATHIARD, SEBASTIEN JULIEN`**<br>⚠️ 🔴 **Villers-la-Faye は 🏛 AOC Bourgogne cahier の附属表で `VILLERS LA FAYE — BOURGOGNE Hautes Côtes de Nuits — juin 1989` と**オート・コート・ド・ニュイの区画承認を持つコミューヌ**である。しかし上記 2 法人の NAF は**持株会社と宿泊業**であって**栽培ではない**。🔴 **したがって「オート・コート・ド・ニュイのぶどうは Villers-la-Faye 産である」と推論してはならない。**むしろ本書が 🏛 地籍で実証したのは、`Les Dames Huguettes` が **Nuits-Saint-Georges コミューヌ（21464）にある**ことである** |
| 🔴🔴 **ドメイン —— 蔵は 1 つも持っていない** | 🔴 **RDAP を**正しい権威に対して**照会した（`.fr` → AFNIC `rdap.nic.fr` ／ `.com` `.net` → Verisign `rdap.verisign.com`）。⚠️ 🔴 **`.com` を AFNIC に投げると無条件で 404 が返るため、それは不在の証拠にならない。権威を分けたのはこのためである。陽性対照として `rdap.verisign.com/net/v1/domain/google.net` は **200** を返す**<br>🏛 **未登録（RDAP 404・正しい権威で確認）—— `sylvain-cathiard.fr` `sylvain-cathiard.com` `sylvaincathiard.fr` `sylvaincathiard.com` `domainesylvaincathiard.fr` `domainesylvaincathiard.com` `domaine-sylvain-cathiard.fr` `domaine-sylvain-cathiard.com` `domaine-cathiard.fr` `domaine-cathiard.com` `sebastien-cathiard.fr` `sebastien-cathiard.com` `sebastiencathiard.com` `cathiard-vosne.fr` `cathiard-vosne.com` `sylvain-cathiard.net`（**計 16 ドメイン・全部未登録**。照会総数は登録済 2 件を含め **18**）<br>🔴🔴 **登録されている 2 つは、どちらも蔵のものではない：**<br>　🏛 🔴 **`cathiard.fr` —— RDAP registrant は **`Vinovest` / `Anthony Zhang` / `anthony@vinovest.co` / `350 Chemin du Pre neuf, LA MURE 38350`**、registrar `KEY-SYSTEMS GmbH`、registration **2024-05-19**。HTTP 200 だが本体は `window.location.href="/lander"` の**パーキング・ランダー**のみ。**米国のワイン投資会社が押さえているドメインであって、蔵とは無関係である**<br>　🏛 🔴 **`cathiard.com` —— registrar `HOSTINGER operations, UAB`、registration **2018-11-22**。本体は逐語 `<title>Parked Domain name on Hostinger DNS system</title>` かつ `<meta name="robots" content="noindex, nofollow, noarchive, nosnippet">`。**パーキング頁**<br>🏛 **陽性対照：`rdap.nic.fr/domain/leclercbriant.fr` は `registration`/`expiration`/`last changed` を含む完全な RDAP を返す。`rdap.verisign.com/com/v1/domain/cathiard.com` も 200 を返す。**RDAP 経路は両権威とも生きている** |
| 🔴 **旧サイトの不在（Internet Archive・全履歴）** | 📄 🔴 **`sylvain-cathiard.com*` の CDX を**全件**（`limit=5000`・collapse なし）取得。返ったのは**生涯で 11 行のみ**、期間は **2013-07-02 〜 2014-12-25**、distinct digest は **2 つだけ**<br>🔴 **11 行の内訳：ホームページ 3・`robots.txt` 7・`favicon.ico` 1。🔴 **2014 年の 3 行（ホームページ・robots.txt・favicon）は digest が `7CMLVK67ANM7UU2YMT7HNUFHYXJG5M3K` で**完全に同一**** ——つまり**どのパスを叩いても同じ HTML が返る catch-all** であった<br>📄 🔴 **実体を 2 世代とも取得した。両方とも `united-domains.de` の画像を参照するドイツ語パーキング雛形で、`<meta name="description" content="Hier entsteht ">`（＝「ここに（サイトが）できます」）とだけ書いてある。**ワインの語も蔵の名も 1 つも無い**<br>🔴 **→ `📄` レイヤーは本件では**空である**。「消えたサイト」ではなく「**最初から無かった**」。しかもこのドメインは現在**未登録**（Verisign RDAP 404）である<br>⚠️ **`cathiard.fr` / `domaine-sylvain-cathiard.fr` の CDX は Internet Archive 側が **HTTP 503** を返し取得できなかった（⚠️ 未取得。到達不能は不在の証拠ではない）。ただし `cathiard.fr` は 2024 年登録の Vinovest 保有ドメインなので、蔵の旧サイトである可能性は登記上ゼロに近い** |
| 🔴 **業界団体の公開サイトにも無い** | 🏛 🔴 **BIVB（Bureau Interprofessionnel des Vins de Bourgogne）の `www.bourgogne-wines.com/sitemap.xml` を実取得（1,387,087 B）。**`<loc>` は 4,194 件**。この 4,194 URL 全体に対し `cathiard` は **0 件**<br>🏛 **陽性対照：同じ 4,194 URL に `nuits-saint-georges` は **42 件**ヒットする。到達成功・列挙成功<br>⚠️ **`robots.txt` を先に読み、`Disallow` 行を尊重した。BIVB は `/gallery_files/site_1/`〜`/site_6/`、`/gallery_files/site/321/402/5417/`、`/gallery_files/site/321/402/5492/`、`/espace-prive/`、`/service/` 等を禁じている。**本書はこれらを一切取得していない**。今回取得した `sitemap.xml` はいずれの `Disallow` にも該当しない<br>🔴 **⚠️ ただし本書は「BIVB がこの蔵を掲載していない」とは言わない。言えるのは「**BIVB 自身の sitemap が列挙する 4,194 URL の範囲で 0 件**」である。sitemap に載らない動的な生産者検索がある可能性は排除できていない** |
| ⚠️ **住所の第 3 者表記との差** | 🏛 **登記は **`24 RUE DE LA GOILLOTTE`**。⚠️ **第三者（小売・検索結果スニペット）には `20 Rue de la Goillotte` と書くものがある**が、本書はそれらの頁を**取得していない**（§Sources 不採用リスト）。**登記を正とする**<br>🏛 **同じ `RUE DE LA GOILLOTTE` には 🏛 `DOMAINE D'EUGENIE`（14 番地）・🏛 `SAS SIMON MAZZINI`（4 番地）・🏛 `SCEA DOMAINE INVICTHUS`（1 番地）・🏛 `MICHELLE BEAUFOUR (NOBLET)`（1 番地）が同居する（`near_point` 半径 300 m・NAF `01.21Z` で **34 件**）。**ヴォーヌ＝ロマネの蔵密集地である** |
| ⚠️ **サイトの技術的性格** | 🔴 **評価対象が存在しない。**蔵のサイトが無いため、`robots.txt`・`sitemap.xml`・ToS のいずれも**存在しない**。したがって 🔴 **`CDX-45`（ToS が robots.txt より厳しい問題）は本件では**発生しない**。取得を諦めた頁も 0 である**<br>🔴 **同時に、本書の否定的計数に「取得 N 頁の範囲で」と書ける**生産者側の分母が 1 つも無い**。分母が取れるのは 🏛 側（canonical 928 / BIVB sitemap 4,194 / 地籍 21464 の 200 ポリゴン / CDX 11 行 / 登記 110 件）だけである** |

---

## Overview

🏛 **フランス、ブルゴーニュ地方コート・ド・ニュイ。本拠は **Vosne-Romanée**（コート・ドール県 21700・
INSEE `21714`）の `24 rue de la Goillotte`。法人は **`DOMAINE SYLVAIN CATHIARD ET FILS`**（SAS・
SIREN `497497719`・2007 年 1 月 1 日設立・NAF `01.21Z` ぶどう栽培・稼働中）。**

🔴 **本書がこの蔵について言えることは、ほぼこれで尽きている。理由は §Identity の通り —— **蔵は何も公表していない**。**
🔴 **蔵のサイトが無く、蔵の fiche PDF が無く、蔵のラベル画像が無く、業界団体の頁も無い。
Leclerc Briant のドシエが 19 キュヴェの `Vendange` / `Tirage` / `Dégorgement` / `Dosage` を全件実測できたのは、
**蔵がそれを刷って公開していたから**である。本件にはその素材が 1 バイトも存在しない。**

🔴 **そのかわり本書が持っているのは、Leclerc Briant のドシエが持っていなかったものである ——
**畑そのものの、国家による測量値**。**AOC 規約の逐語条文・地籍ポリゴン・IGN 標高**は、蔵の広報より強い証拠である。
本書の価値はそこに集中している。**

🔍 **OBP に載る 2 本（いずれも 2023 年産）：**

| 🔍 OBP 行 | 印字ワイン名 | 印字呼称 | 🏛 呼称の法的地位 | 価格 |
|---|---|---|---|---|
| `b25f1b1aa9` | 🔍 `'Les Dames Huguette,'` | `Bourgogne Hautes Côtes de Nuits` | 🏛 **AOC `Bourgogne` ＋ 補完的地理的呼称 `Hautes Côtes de Nuits`**（＝**地方名クラス**） | 🔍 **$330** |
| `2c7f432a5a` | 🔍 `'Aux Thorey,'` | `Nuits-Saint-Georges Premier Cru` | 🏛 **AOC `Nuits-Saint-Georges` ＋ mention `premier cru` ＋ climat `Aux Thorey`**（＝**村名 1er Cru クラス**） | 🔍 **$1,300** |

🔍 **価格差は 3.94 倍。🏛 規約上のクラス差（地方名 vs 村名 1er Cru）と整合する。**
🔴 **そして本書が実証した通り、2 つの畑は**同じ Nuits-Saint-Georges コミューヌの中**にあり、
**違うのは標高（313/391 m vs 265 m）と斜面上の位置だけ**である。これが接客の核心になる（→ §Staff Notes）。**

---

## History

🔴 **本節は意図的に短い。蔵が沿革を公表しておらず、公的登録簿は沿革を記録しないからである。
第三者の記述（創業世代・承継年・父子関係）は複数の小売／専門誌が書いているが、
**いずれも生産者著作でも登録簿でもない**ため、本書は**採用しない**（§Sources 不採用リスト）。**

### 🏛 登記から確実に言える年表（これがすべて）

| 年月日 | 🏛 出来事（登記事実） | 経路 |
|---|---|---|
| **1981-12-31** | 🏛 **`SYLVAIN CATHIARD`（SIREN `340405091`・NAF `68.20B` 不動産）が Nuits-Saint-Georges `11 rue Saint-Bernard` に設立**。⚠️ **栽培法人ではない** | 🏛 INSEE/RNE |
| **1996-04-05** | 🏛 **`GFA FAMILLE CATHIARD`（`405387101`・農地保有組合）設立**。gérant は **`CATHIARD, SYLVAIN`（1953 年生）** | 🏛 INSEE/RNE |
| 🔴 **2007-01-01** | 🏛 🔴 **`DOMAINE SYLVAIN CATHIARD ET FILS`（`497497719`・SAS・NAF `01.21Z`）**設立。**現在の瓶詰主体はここから始まる** | 🏛 INSEE/RNE |
| **2013-08-01** | 🏛 **siège 事業所 `49749771900029` を `24 rue de la Goillotte` Vosne-Romanée に開設** | 🏛 INSEE |
| ⚠️ **時期不明** | 🏛 **`GFA FAMILLE CATHIARD` に `CATHIARD, SEBASTIEN JULIEN`（1984 年生）が `associé indéfiniment responsable` として加入**。⚠️ **加入年は登記の応答に含まれない** | 🏛 RNE |
| **2021-04-15** | 🏛 `SEBASTIEN CATHIARD`（`914049010`・`68.20B`）を蔵と同一住所に設立 | 🏛 INSEE/RNE |
| **2023-04-17** | 🏛 `SCNA CATHIARD`（`952242931`・`55.20Z` 宿泊業）を **Villers-la-Faye** に設立 | 🏛 INSEE/RNE |
| **2023-07-01** | 🏛 `HOLDING CATHIARD`（`980177109`・`64.20Z` 持株会社）を同 Villers-la-Faye に設立 | 🏛 INSEE/RNE |
| 🔴 **2024-07-01 時点** | 🏛 🔴 **RNE 最終更新。`497497719` の役員は **`CATHIARD, SEBASTIEN JULIEN`（`Président de SAS`）1 名のみ**。`Sylvain Cathiard` は役員ではない** | 🏛 RNE `date_mise_a_jour_rne` |
| **2025 会計年度** | 🏛 `ca: 0`（非開示）／`resultat_net: **3 150 187 €**` | 🏛 INSEE `finances` |

🔴 **観察 ① —— 法人名は `…ET FILS`（＝「と息子」）である。🏛 `GFA FAMILLE CATHIARD` に
**Sylvain（1953）と Sébastien（1984）が同時に associé として載る**。この 2 点から、**父子ないし近親の 2 世代が
同一の家族団体を構成している**ことは登記上支持される。⚠️ **ただし「父子である」と登記が明言しているわけではない。
本書は「同一家族団体の 2 世代（生年差 31 年）」までを事実とし、続柄は断定しない。**

🔴 **観察 ② —— 2023 年に持株会社と宿泊業を Villers-la-Faye に**同時に**立てている（4 月と 7 月）。
これは事業構造の再編を示唆するが、⚠️ **その目的は登記から読めない**。本書は事実の記録に留める。**

⚠️ **未取得：創業年（法人 `497497719` の 2007 年より前の実質的な蔵の歴史）／承継の経緯／
`Sylvain Cathiard` 個人の役割の変遷。いずれも **蔵が公表しておらず、登記も記録しない**。**

---

## Location

| | |
|---|---|
| **Country** | 🏛 **France** |
| **Region** | 🏛 **Bourgogne — Côte de Nuits**（département Côte-d'Or `21`・région `27`） |
| **Village（本拠）** | 🏛 **Vosne-Romanée**（`21700`・INSEE commune `21714`・座標 `47.158473 / 4.954350`・`24 rue de la Goillotte`） |
| 🔴 **ぶどうの所在（OBP 2 行）** | 🏛 🔴 **どちらも Vosne-Romanée ではない。**両方とも **Nuits-Saint-Georges コミューヌ（INSEE `21464`）**である（DGFiP 地籍で実証） |
| ⚠️ **保有面積** | ⚠️ 🔴 **不明。**蔵が公表しておらず、🏛 登記は面積を記録しない。🏛 Agence Bio（面積を持つことがある）にも登録が無い（`nbTotal: 0`）。**推定値を書かない** |
| ⚠️ **区画ごとの ha・樹齢・植栽年** | ⚠️ **全て不明。取得経路 0** |

### 🏛 OBP 2 行の畑 —— 地籍と標高で確定した位置

🏛 **経路（逐語）：`https://cadastre.data.gouv.fr/data/etalab-cadastre/latest/geojson/communes/21/21464/cadastre-21464-lieux_dits.json.gz`
を実取得（76,015 B）。**Polygon 200 個・異名 158 個**を全件列挙し、正規表現で照合した。**

| 🏛 地籍登録名 | 🏛 commune | 🏛 ポリゴン数 | 🏛 重心（lon/lat） | 🏛 IGN 標高 | 🏛 地籍 created / updated |
|---|---|---|---|---|---|
| 🔴 **`AUX THOREY`** | **`21464` Nuits-Saint-Georges** | **1** | 4.94152 / 47.14803 | **265.2 m** | 2006-06-02 / 2014-02-24 |
| 🔴 **`LES DAMES HUGUETTES`** | **`21464` Nuits-Saint-Georges** | 🔴 **2**（分離した 2 区画） | 4.93066 / 47.13643<br>4.93175 / 47.12649 | 🔴 **391.3 m**<br>🔴 **313.6 m** | 2006-06-02 / 2014-02-24 |

🏛 **同一ファイルから取った対照点（同じコミューヌの著名 climat）：**

| 対照 | 重心（lon/lat） | 🏛 IGN 標高 |
|---|---|---|
| `LES SAINTS-GEORGES` | 4.93727 / 47.12169 | **250.3 m** |
| `LES VAUCRAINS` | 4.93470 / 47.12395 | ⚠️ 未計測 |
| `AUX ARGILLATS` | 4.94172 / 47.14656 | ⚠️ 未計測 |
| `LES DAMODES` | 4.94487 / 47.15523 ほか | ⚠️ 未計測 |

🔴🔴 **これが読み取れること：**

🔴 **① `Aux Thorey` は Nuits-Saint-Georges コミューヌの**北端部**にある（lat 47.148）。
同ファイルで隣接するのは `AUX ARGILLATS`（47.14656）・`LES ARGILLATS`（47.14839）・`AUX MURGERS`・`AUX BOUDOTS`
といった、**Vosne-Romanée 側に接する北側の climat 群**である。
🔴 **→ 「Vosne-Romanée の蔵が造る Nuits-Saint-Georges」として、`Aux Thorey` は**地理的に最も自然な選択**である
（蔵の所在 lat 47.1585 から南へ約 1.2 km）。これは推測ではなく座標の差である。**

🔴 **② `Les Dames Huguettes` は**南寄り・かつ西（＝上）**にある。南のポリゴン（lat 47.126）は
`LES SAINTS-GEORGES`（lat 47.122）と**ほぼ同じ緯度**でありながら、経度は 4.9317 対 4.9373 で**西に約 420 m**、
標高は **313.6 m 対 250.3 m で 63 m 上**。北のポリゴン（lat 47.136）は **391.3 m** で、**141 m 上**である。
🔴 **→ `Hautes Côtes de Nuits`（＝「ニュイの高い方の丘」）という呼称が、**同じ村の中の高低差として実測できた**。
オート・コートを「別の村の格下ワイン」と説明するのは、少なくともこの 2 本については**地理的に誤り**である。**

⚠️ 🔴 **本書が確認**できていない**こと（重要）：**
⚠️ **① この 2 つの `LES DAMES HUGUETTES` ポリゴンのうち、蔵がどちらを（あるいは両方を）持つのかは不明。**
⚠️ **② 当該地筆が **INAO の `Bourgogne Hautes Côtes de Nuits` 区画（aire parcellaire délimitée）に入っているか**は
確認できない。🏛 AOC Bourgogne cahier des charges の附属表は `NUITS-SAINT-GEORGES — BOURGOGNE Hautes Côtes de Nuits — juin 1988`
と**コミューヌ単位で**区画承認を記録しているので、**コミューヌとしては資格がある**。しかし同 cahier §IV 2° は逐語で
「**L'INAO dépose auprès des mairies des communes … les documents graphiques établissant les limites parcellaires**」
と書く —— **地筆レベルの境界図は市役所に紙で置かれ、オンラインに無い**。**本書はここで止まる。**
⚠️ **③ 同様に `Aux Thorey` の当該地筆が **premier cru の特別区画**（NSG cahier §IV 2° b・comité national 2024-06-25 承認）
に入っているかも、同じ理由で確認できない。**

🏛 **🔴 ただし AOC Nuits-Saint-Georges の**地理的範囲**は確認できた —— 同 cahier §IV 1° 逐語：
「**La récolte des raisins, la vinification, l'élaboration et l'élevage des vins ont lieu sur le territoire des communes
suivantes du département de la Côte-d'Or … : Nuits-Saint-Georges et Premeaux-Prissey.**」
→ **AOC NSG は 2 コミューヌのみ**。`Aux Thorey` が commune `21464` にあることは地籍で確定しているので、
**地理的範囲の条件は満たしている**。**

---

## Farming

🔴🔴 **本節の結論を先に書く —— **この蔵の農法について、言えることは何も無い**。そして
「有機である」と言うことは**積極的に危険**である。**

### 🏛 有機認証 —— 3 経路が一致して「登録なし」

| 🏛 経路 | 照会 | 結果 | 陽性対照 |
|---|---|---|---|
| 🏛 **Agence Bio opendata** | `?siret=49749771900029`（蔵の siège SIRET） | 🔴 **`{"nbTotal":0,"items":[]}`** | 🏛 **`?nom=leflaive` → `nbTotal: 4`（`DOMAINE LEFLAIVE` `77824531600014` ほか）。到達成功** |
| 🏛 **Agence Bio opendata** | `?nom=cathiard` | 🔴🔴 **`nbTotal: 1` —— しかし返るのは `D.CATHIARD` / `denominationcourante: CATHIARD Daniel` / SIRET `38983157900013` / **MARTILLAC（ジロンド）**。**ボルドーの Cathiard 家である** | 同上 |
| 🏛 **INSEE/RNE `complements`** | SIREN `497497719` | 🔴 **`est_bio: false`**・`liste_id_bio: null` | 🏛 同 API が `est_bio` を持つことは他生産者で確認済 |

🔴🔴 **→ `CDX-43` の最も危険な発火点はここである。**
**「Cathiard」で有機登録簿を引くと、ヴォーヌ＝ロマネの蔵ではなく**スミス・オー・ラフィットの Cathiard 家**が返る。**
**この 1 件を根拠に「Cathiard は有機認証」と書けば、600 km 離れた別の家の認証を付け替えることになる。**
🔴 **本書の判定：**ヴォーヌ＝ロマネの `DOMAINE SYLVAIN CATHIARD ET FILS` は、Agence Bio に登録が無い。**
**これは「有機ではない」という意味ではなく、「**フランスの有機登録簿に載っていない**」という意味である
（未申請・申請中・非認証のどれかは判別できない）。**

### ⚠️ ビオディナミ・HVE ほか

⚠️ 🔴 **Demeter・Biodyvin・HVE のいずれについても、本書は**照会していない**。
理由：🏛 INSEE の `est_bio: false` と Agence Bio の `nbTotal: 0` により**有機の土台が登録簿に無い**ことが確定しており、
かつ **蔵側に主張が 1 つも存在しない**（サイトが無いため主張の対象が無い）ため、
反証すべき命題が立たないからである。⚠️ **これは「会員でない」ことの証明ではない。未照会である。**（→ §Open Questions 4）

### 🏛 規約が定める栽培条件（＝この 2 本が**必ず**満たしていること）

🔴 **蔵が何も言わなくても、AOC の cahier des charges は**全生産者を拘束する**。これが本書で唯一
「この 2 本の農法について確実に言えること」である。**

| 🏛 項目 | 行 2 `Aux Thorey`（AOC Nuits-Saint-Georges 1er Cru 赤） | 行 1 `Les Dames Huguette`（AOC Bourgogne / Hautes Côtes de Nuits 赤） |
|---|---|---|
| 🏛 **主要品種** | **`pinot noir N`** | **`pinot noir N`** |
| 🏛 **副次品種** | `chardonnay B` `pinot blanc B` `pinot gris G`（**畑の中の混植のみ・各区画 15% 以下**） | `chardonnay B` `pinot blanc B` `pinot gris G`（＋ Yonne 県限定の `césar N`・Beaujolais 由来区画限定の `gamay N`） |
| 🏛 **植栽密度（最低）** | **9,000 本/ha**（畝間 ≤1.25 m・株間 ≥0.50 m） | ⚠️ **本書は AOC Bourgogne 側の密度条項を抽出していない**。ただし同 cahier §VIII 1° b) が **5,000 本/ha 未満の「vignes larges」** に収量係数 0.90 を課すと逐語で書くので、**Hautes Côtes には低密度の畑が制度上存在する** |
| 🏛 **基準収量 / 上限収量（赤）** | 🔴 **48 hl/ha ／ 56 hl/ha**（1er Cru） | 🔴 **60 hl/ha ／ 66 hl/ha**（Hautes Côtes de Nuits） |

🔴 **→ 収量規制だけで **1er Cru は 20% 厳しい**（48 対 60）。価格差 3.94 倍の一部はここに制度的な根拠がある。**
🔴 **⚠️ 逆に言えば、AOC Bourgogne 全体（60 hl/ha）と Hautes Côtes de Nuits（60 hl/ha）は**基準収量が同じ**である。
上限収量だけが 69 → 66 と厳しい。「Hautes Côtes は Bourgogne より収量が厳しい」は**上限についてのみ真**である。**

⚠️ **未取得：この蔵の実際の収量・栽培方法（除草・耕起・防除）・樹齢。経路 0。**

---

## Winemaking

🔴🔴 **本節は**ほぼ空である**。そしてそれが正直な結果である。**

⚠️ **未取得（すべて経路 0）：発酵容器／除梗率／低温浸漬の有無／酵母（天然・培養）／
新樽比率と樽の産地／熟成月数／SO₂ 量／清澄・濾過の有無／アルコール度数／生産本数。**
🔴 **これらはどれも、通常なら蔵の fiche PDF から取る。**本件には fiche が存在しない**（§Identity）。**

### 🏛 規約が定める醸造条件（＝この 2 本が**必ず**満たしていること）

🏛 **AOC Nuits-Saint-Georges cahier §IV 1° 逐語：「**La récolte des raisins, la vinification, **l'élaboration et
l'élevage des vins** ont lieu sur le territoire des communes suivantes … : **Nuits-Saint-Georges et Premeaux-Prissey**.**」**
🔴 **→ ただし同 §IV 3° は `aire de proximité immédiate`（醸造・熟成についての例外的近接区域）を別途定めている。
🔴 **蔵は Vosne-Romanée にある** —— ヴォーヌ＝ロマネで醸造しているのであれば、それは
**この「近接区域」条項による**はずである。⚠️ **本書は近接区域のコミューヌ全リストを抽出していないため、
Vosne-Romanée がそこに含まれることを**確認していない**。（→ §Open Questions 3）**

🏛 **両 AOC 共通の表示規則（実務上重要）—— 文字サイズが決まっている：**
🏛 **NSG §XII 2° a) 逐語：「**Le nom d'un climat pouvant être associé à la mention « premier cru » est porté
**immédiatement après** le nom de l'appellation d'origine contrôlée et imprimé en caractères dont les dimensions
**ne sont pas supérieures** … à celles des caractères composant le nom de l'appellation d'origine contrôlée.**」**
🏛 **NSG §XII 2° b) ／ Bourgogne §XII 2° d)（**同一文言**）逐語：「**L'étiquetage … peut préciser le nom d'une unité
géographique plus petite, sous réserve : - qu'il s'agisse du nom d'un **lieu-dit cadastré** ; - que celui-ci figure sur
la **déclaration de récolte**. Le nom du lieu-dit cadastré est imprimé en caractères dont les dimensions ne sont pas
supérieures … à **la moitié** de celles des caractères composant le nom de l'appellation d'origine contrôlée.**」**

🔴 **→ 実務上の含意：**ラベル上で `Les Dames Huguettes` は `Bourgogne` の**半分以下の文字**でなければならない。
一方 `Aux Thorey` は `Nuits-Saint-Georges` と**同じ大きさまで**許される。
**同じ「畑名」に見えて、ラベル上の格が違う。**これは規約が定めた**視覚的な階層**である。**

---

## Style

🔴🔴 **本書は**この 2 本の味について何も書かない**。**

🔴 **理由：蔵の公表資料が 0 件であり、テイスティングノートを持つのは小売と第三者媒体だけである。
ブリーフの規則（「importer marketing prose does NOT resolve facts」・Moncuit / `CDX-27` / Hubert Lamy の 3 件の
実測汚染）に従い、それらの URL は取得せず `_sources/sylvain-cathiard/IMPORTER_urls_not_ingested.txt` に隔離した。**
🔴 **他生産者のドシエで `Style` を埋めた根拠（蔵の `DEGUSTATION` 欄・fiche PDF）が、本件には存在しない。
ここを埋めれば、それは**創作である**。**

### 🏛 かわりに、規約から導ける「確実な骨格」

🏛 **両方とも **`Pinot Noir N` を主要品種とする赤**である（副次品種は畑の中の混植として 15% 以下に限られ、
別途仕込んだブレンドではない）。したがって：**
✅ **「ピノ・ノワールです」—— 🏛 規約が保証する。安全。**
✅ **「同じ蔵の、同じコミューヌの畑です」—— 🏛 地籍が保証する。安全。**
🔴 **「`Aux Thorey` の方が収量が 20% 厳しく（48 対 60 hl/ha）、標高は 50 m ほど低く、斜面のより下にあります」
—— 🏛 規約と IGN 標高が保証する。安全、かつ**この 2 本の差を説明する唯一の堅い言葉**である。**
🔴 **これ以上は言わない。**

---

## Important Cuvées

### 🔍 OBP 該当行（2 行）

🔍 **前提：`evidence` 文字列は 2 行とも**同一**である —— 逐語
「**canonical 384 生産者に一致・別名・近似いずれも無し: 'Sylvain Cathiard'**」。
⚠️ 🔴 **この文字列の分母 `384` は**誤り**である。実測は **383**（`CDX-69`）。
928 レコードの `producer` 欄の distinct 値を数えて確認した。**本書は 384 を引用しない。****

---

#### 行 1 — `obp-beverage-2026-08:b25f1b1aa9`

**1. メニューが印字しているもの**
🔍 `source_section: FRANCE | RED > BURGUNDY` ／ `source_producer_raw: "Sylvain Cathiard"` ／
`source_wine_raw: "'Les Dames Huguette,' Bourgogne Hautes Côtes de Nuits"` ／ `source_vintage_raw: "2023"` ／
`source_price_raw: 330`
🔍 `_parts`: `label: "Les Dames Huguette"` / `appellation: "bourgogne hautes cotes de nuits"` / `rank: null`
🔍 **intake 原文（逐語）：`2023\t\t'Les Dames Huguette,' Bourgogne Hautes Côtes de Nuits\t\t330`
（`source_line_no: 1001` / `document: beverage_menu_bottles.doc` / `section_start_page: "12"` /
`layout: producer_heading` / `flags: []` / `unparsed_segment: ""`）**

**2. 🔴 `_parts.label` は null ではない —— しかし `rank: null` の分類が必要である**
🔴 **`label` は `Les Dames Huguette` が入っており、`CDX-62` / `CDX-73` の 4 分類は `label` については適用外である。**
🔴 **しかし `rank: null` は分類を要する。判定は **`absent`**（この呼称に格付けの階層が存在しない）。**
🏛 **証明：AOC `Bourgogne` の cahier des charges §II が定める補完的呼称は 14 個で、そのいずれにも
`premier cru` / `grand cru` の mention は付随しない（`premier cru` の語は AOC Bourgogne の cahier 本文に
mention として現れない）。**`Bourgogne Hautes Côtes de Nuits` に premier cru は制度上存在しない**。
→ **`rank: null` は情報の欠落ではなく、**格付けが存在しないことの正しい表現**である。****

**3. 🔴 `Les Dames Huguette` は何か —— 答え：**地籍に登録された小字（lieu-dit cadastré）**である**

🔴 **ブリーフの 3 択（蔵のキュヴェ名 / 小字 / 人名）に対する答え：**小字である**。**

| 段 | 🏛 証拠 |
|---|---|
| **① 地籍に実在する** | 🏛 **DGFiP/etalab `cadastre-21464-lieux_dits.json.gz`（実取得 76,015 B・Polygon 200 個）に **`LES DAMES HUGUETTES`** が **2 ポリゴン**で収録。`commune: "21464"`（Nuits-Saint-Georges）・`created: "2006-06-02"`・`updated: "2014-02-24"`** |
| **② 印字が規約上ありうる** | 🏛 **AOC Bourgogne cahier §XII 2° d)：小さい地理的単位の表示は「**地籍登録小字であること**」＋「**収穫申告書に記載されていること**」を条件に許される。①は実証済。②は非公開書類のため未確認（⚠️） |
| **③ コミューヌが呼称の資格を持つ** | 🏛 **同 cahier 附属表に逐語 `NUITS-SAINT-GEORGES — BOURGOGNE Hautes Côtes de Nuits — juin 1988`。**Nuits-Saint-Georges コミューヌは 1988 年 6 月に Hautes Côtes de Nuits の区画承認を受けている** |
| **④ 標高が呼称と整合する** | 🏛 **IGN RGE ALTI 実測 **313.6 m / 391.3 m**。同コミューヌの `LES SAINTS-GEORGES`（250.3 m）より **63〜141 m 上**、経度も西**。「オート・コート」の名と一致する |
| **⑤ 人名ではない** | 🔴 **`Dames Huguettes` は**複数形**であり、地籍が**土地の名前として**登録している。⚠️ **ただし語源が人名に由来する可能性は**否定していない**（フランスの小字には人名由来が多い）。本書は**語源を調査しておらず、推測もしない**。事実は「**現在の法的身分は土地の名前である**」** |

🔴 **→ したがって「これは蔵が付けたファンシーな名前です」も「これは誰かの名前です」も**言ってはならない**。
**畑の名前です**が正しい。**

**4. 🔴 綴りの不一致 —— 1 文字**
🏛 **地籍：`LES DAMES HUGUETTES`（複数形・末尾 s あり）**
🔍 **OBP：`Les Dames Huguette`（単数形・末尾 s なし）**
🔴 **同じメニューの隣の行（`Aux Thorey`）は法定綴りと完全一致しているため、**この行だけがずれている**。**
⚠️ **蔵のラベル現物を取得できていないため、「メニューの誤植」か「蔵がそう刷っている」かは**決定できない**。**
🔴 **canonical 昇格時の提案：`Les Dames Huguettes`（🏛 地籍綴り）を正規名とし、`Les Dames Huguette` を alias として持つ。**

**5. 🔴 matcher の判定 —— `unresolved` / `confidence 0.0` は**正しい**、しかし evidence は**誤っている****

🔍 `match_state: unresolved` / `confidence: 0.0` /
evidence 逐語「**canonical 384 生産者に一致・別名・近似いずれも無し: 'Sylvain Cathiard'**」

| 主張 | 判定 |
|---|---|
| **「一致・別名・近似いずれも無し」** | ✅ 🔴 **真であり、しかも**強い意味で真**である。**928 レコードの**全文**への `cathiard` 部分一致が **0 件**。近似どころか**文字列が 1 度も現れない**。matcher は正しく棄却した |
| 🔴 **「canonical 384 生産者」** | 🔴 **偽。実測は **383**（`CDX-69`）。928 レコードの `producer` distinct 値を数えて確認した。**分母が 1 ずれている**。判定結果には影響しないが、**evidence テンプレート自体の欠陥**である（Batch 20 から継続） |
| 🔴 **`confidence: 0.0` の意味** | 🔴 **`0.0` は「照合に失敗した」と読まれるが、実際は「**照合対象が canonical に存在しない**」である。この 2 つは運用上まったく違う —— 前者は matcher を直せば解決し、後者は **canonical にレコードを作る**しか解決しない。**evidence 文字列はこの区別を伝えていない**（→ §Canonical Conflict ①） |

**6. 今日、ソムリエが安全に言えること**
✅ **「ブルゴーニュ、ヴォーヌ＝ロマネの蔵です。ピノ・ノワールです」**（🏛 登記 ＋ 🏛 AOC 規約）
🔴 **「`Les Dames Huguettes` は畑の名前で、**ニュイ＝サン＝ジョルジュ村の、斜面のずっと上**にあります。
標高 310〜390 m。村の一級畑より 60〜140 m 高いところです」** —— 🔴 **本行で最も価値が高く、かつ最も堅い一言。
🏛 地籍ポリゴンと IGN 標高から出した数値であり、蔵の広報でも輸入元の文章でもない。**
⚠️ **「オート・コート（高い方の丘）という名前のとおりです」** —— ✅ **標高で裏づけ済み**
🔴 **味・造り・樹齢・収量の実績は**一切言わない**。経路が無い。**

---

#### 行 2 — `obp-beverage-2026-08:2c7f432a5a`

**1. メニューが印字しているもの**
🔍 `source_section: FRANCE | RED > BURGUNDY` ／ `source_producer_raw: "Sylvain Cathiard"` ／
`source_wine_raw: "'Aux Thorey,' Nuits-Saint-Georges Premier Cru"` ／ `source_vintage_raw: "2023"` ／
`source_price_raw: 1300`
🔍 `_parts`: `label: "Aux Thorey"` / `appellation: "nuits saint georges"` /
`printed_rest: "Nuits-Saint-Georges Premier Cru"` / `rank: "Premier Cru"`
🔍 **intake 原文（逐語）：`2023\t\t'Aux Thorey,' Nuits-Saint-Georges Premier Cru\t\t\t1300`（`source_line_no: 1002`）**

**2. 🔴🔴 `Aux Thorey` と `Premier Cru` の検証 —— 🏛 INAO で**完全に確認した****

🔴 **`D-2026-08-08-03` の 2 段チェックを規定どおり実施した：**

| 段 | 実施内容 | 結果 |
|---|---|---|
| **①`file` で型を確認** | 取得物に `file` を実行 | ✅ **`PDF document, version 1.7, 16 pages`**（HTML が返る誤ファイル名パターンではない） |
| 🔴 **②本文で AOC 名を実読** | PDF テキストを抽出し冒頭を読む | ✅ 🔴 **逐語「**Cahier des charges de l'appellation d'origine contrôlée « **NUITS-SAINT-GEORGES** » homologué par l'arrêté du **24 décembre 2024** publié au JORF du **03 janvier 2025**」／`Publié au BO du MASA du 27 février 2025`。**目的の AOC で間違いない**。Chambolle-Musigny 型の「別 AOC の PDF が配られる」事故は**本件では起きていない** |
| 🔴 **③md5 記録** | | 🔴 **`cafa9af8c3d87a3e99477c67b437e0ca`**（324,493 B・16 頁） |
| **取得元 URL** | | 🏛 `https://info.agriculture.gouv.fr/boagri/document_administratif-b1623bde-4ee9-46cb-806e-556ec29a84a4/telechargement` |

🏛 🔴 **`LISTE DES CLIMATS` を全件機械抽出した結果、**41 climats**。逐語で全件：**
🏛 **`Aux Argillas` / `Aux Boudots` / `Aux Bousselots` / `Aux Chaignots` / `Aux Champs Perdrix` / `Aux Cras` /
`Aux Murgers` / `Aux Perdrix` / 🔴 **`Aux Thorey`** / `Aux Vignerondes` / `Chaines Carteaux` / `Château Gris` /
`Clos Arlot` / `Clos de la Maréchale` / `Clos des Argillières` / `Clos des Corvées` / `Clos des Corvées Pagets` /
`Clos des Forêts Saint-Georges` / `Clos des Grandes Vignes` / `Clos des Porrets-Saint-Georges` / `Clos Saint-Marc` /
`En la Perrière Noblot` / `La Richemone` / `Les Argillières` / `Les Cailles` / `Les Chabœufs` / `Les Crots` /
`Les Damodes` / `Les Didiers` / `Les Hauts Pruliers` / `Les Perrières` / `Les Porrets-Saint-Georges` /
`Les Poulettes` / `Les Procès` / `Les Pruliers` / `Les Saints-Georges` / `Les Terres Blanches` / `Les Vallerots` /
`Les Vaucrains` / `Roncière` / `Rue de Chaux`**

🔴🔴 **ブリーフの問いへの答え：**
🔴 **① `Aux Thorey` は premier cru climat **である**。41 件中の第 9 番目。**
🔴 **② 綴りは **`Aux Thorey`（単数・末尾 s なし）**。**`Aux Thoreys` という綴りは条文に存在しない**。
OBP の印字は**法定綴りと完全一致**である。**
🏛 **③ 🔴 重要な但し書き —— 同 cahier §II は climat 名の使い方を **2 通り**定めている。逐語：**
🏛 **§II 2°：「**Le nom de l'AOC peut être complété par la mention « premier cru » **et suivi du nom d'un des climats**
énumérés ci-après …**」**
🏛 **§II 3°：「**Le nom de l'AOC **peut être suivi du nom d'un des climats** énumérés ci-après, pour les vins
répondant aux conditions de production fixées pour la mention « premier cru » …**」**
🔴 **→ つまり `Nuits-Saint-Georges Premier Cru Aux Thorey` と `Nuits-Saint-Georges Aux Thorey` は
**どちらも合法**であり、**どちらも premier cru の生産条件**で造られる。
🔴 **したがって「`Premier Cru` と書いていない Aux Thorey は格下」は**誤り**である。これは接客上の重要な誤解の種である
（→ §Staff Notes Must-Not-Say）。**

🏛 **④ 地籍でも確認 —— `AUX THOREY` は commune `21464` の小字として実在する（1 ポリゴン・重心 4.94152/47.14803・
IGN 標高 265.2 m）。**規約の climat 名と地籍の小字名が一字一句一致している**。**

**3. 🔴 `rank: "Premier Cru"` の妥当性**
✅ 🔴 **支持される。**🏛 41 climats のリストは「premier cru の生産条件に従う」ワインのためのものであり、
`Aux Thorey` はそこに入っている。`_parts.rank` の抽出は**正しい**。**
🔍 **なお `_parts.appellation` は `nuits saint georges`（正規化形）であり、AOC 名として正しい。
`printed_rest` に `Nuits-Saint-Georges Premier Cru` がそのまま保存されている。**intake 側の分解に瑕疵は無い**。**

**4. matcher の判定**
🔍 `match_state: unresolved` / `confidence: 0.0` / evidence は行 1 と**完全に同一の文字列**
🔴 **判定は行 1 と同じ —— **結論は正しく、分母は誤っている**。**
🔴 **⚠️ 追加の観察：**同一の evidence 文字列が 2 行に付いている**。行 1 と行 2 は `label` も `appellation` も `rank` も
違うのに、evidence は生産者名だけを述べて同一である。🔴 **これは「生産者が canonical に無い場合、matcher は
キュヴェ側を一切評価しない」ことを示す。設計として妥当ではあるが、**2 行が別のワインであるという情報が
evidence から完全に落ちている**。**（→ §Canonical Conflict ③）

**5. 今日、ソムリエが安全に言えること**
✅ **「ニュイ＝サン＝ジョルジュの一級畑、`Aux Thorey` です。ピノ・ノワール」**（🏛 INAO 41 climats に実在）
🔴 **「`Aux Thorey` は村の**北の端**、ヴォーヌ＝ロマネ寄りの畑です。造り手もヴォーヌ＝ロマネの蔵で、
畑まで 1 km ほどです」** —— 🏛 **地籍重心（47.148）と登記座標（47.1585）から出した距離。堅い。**
🔴 **「同じ蔵のもう 1 本（`Les Dames Huguettes`）も、実は**同じニュイ＝サン＝ジョルジュ村**の畑です。
違うのは標高で、あちらが 60〜140 m 上です」** —— 🔴 **2 本を並べて売るときの最強のカード。**
🏛 **「一級畑は収量が 48 hl/ha まで、村の下のクラスは 60 hl/ha まで、と法律で決まっています」**（🏛 両 cahier 実読）
🔴 **味・樹齢・樽・生産本数は**一切言わない**。経路が無い。**

---

### 🔍 canonical が持つ他のレコード

🔍 🔴 **0 件。この生産者は canonical に存在しない。参考として挙げるレコードも無い。**
🔍 **⚠️ なお canonical には Vosne-Romanée / Nuits-Saint-Georges に言及するレコードを持つ生産者が **15 者**存在する
（`Domaine Dujac` / `Domaine Faiveley` / `Domaine Georges Mugneret-Gibourg` / `Domaine Hudelot-Noëllat` /
`Domaine J.-F. Mugnier` / `Domaine Leroy` / `Domaine Méo-Camuzet` / `Domaine Petitot` / `Domaine de L'Arlot` /
`Domaine de la Romanée-Conti` / `Domaine du Comte Liger-Bélair` / `Henri Jayer` / `Maison Chanterêves` /
`Robert Chevillon` / `Vincent Paindavoine`）。**その中に `Aux Thorey` を持つものは 0 件**（`thorey` 全文一致 0）。
🔍 **`hautes cotes de nuits` を持つレコードも **0 件**。canonical は Hautes Côtes de Nuits を 1 本も持っていない。**

---

## Staff Notes

### ✅ 言ってよいこと（すべて 🏛 証拠経路つき）

| 言ってよい | 経路 |
|---|---|
| **「ヴォーヌ＝ロマネの蔵です」** | 🏛 **INSEE/RNE siège `24 rue de la Goillotte 21700 Vosne-Romanée`** |
| **「どちらもピノ・ノワールです」** | 🏛 **両 AOC cahier des charges §V（主要品種 `pinot noir N`）** |
| 🔴 **「実はこの 2 本、**同じニュイ＝サン＝ジョルジュ村の畑**です」** | 🏛 🔴 **DGFiP 地籍：`AUX THOREY` も `LES DAMES HUGUETTES` も commune `21464`。**最も驚きがあり、かつ最も堅い一言** |
| 🔴 **「違うのは高さです。`Les Dames Huguettes` が 310〜390 m、`Aux Thorey` が 265 m」** | 🏛 🔴 **IGN RGE ALTI 実測（地籍ポリゴン重心 4 点）** |
| 🔴 **「`Aux Thorey` はニュイの一級畑 41 のひとつです」** | 🏛 **AOC NSG cahier des charges（arrêté 2024-12-24）の LISTE DES CLIMATS を全件列挙して確認** |
| 🔴 **「`Aux Thorey` は村の北の端、ヴォーヌ＝ロマネ寄りです」** | 🏛 **地籍重心 lat 47.148 —— 同ファイル内で `Aux Argillats` `Aux Murgers` `Aux Boudots` と同じ北側の帯にある** |
| **「一級畑は法律で収量が 48 hl/ha まで、下のクラスは 60 hl/ha までです」** | 🏛 **両 cahier §VIII を実読（1er Cru 赤 48/56・Hautes Côtes de Nuits 赤 60/66）** |
| 🔴 **「`Bourgogne Hautes Côtes de Nuits` は独立した AOC ではなく、AOC ブルゴーニュに付く**地域名**です」** | 🏛 **AOC Bourgogne cahier §II 2° の 14 の `dénominations géographiques complémentaires` に逐語で含まれる** |
| 🔴 **「`Les Dames Huguettes` は蔵が付けた名前ではなく、**地籍にある畑の名前**です」** | 🏛 **DGFiP 地籍にポリゴン 2 個で登録（created 2006-06-02） ＋ 🏛 AOC Bourgogne cahier §XII 2° d) が「地籍登録小字なら表示できる」と定める** |
| **「今の代表者は Sébastien Cathiard さんです」** | 🏛 **RNE `dirigeants`：`CATHIARD, SEBASTIEN JULIEN`（1984 年生・`Président de SAS`）が唯一の役員（2024-07-01 時点）** |

### ⚠️ Must-Not-Say（言ってはならないこと）

| 🔴 言ってはならない | なぜ |
|---|---|
| 🔴🔴 **「この蔵は有機（ビオ）です／ビオディナミです」** | 🏛 🔴 **`Agence Bio` に SIRET `49749771900029` で照会 → **`nbTotal: 0`**。🏛 INSEE `complements.est_bio: **false**`。**蔵は有機登録簿に載っていない**。⚠️ 「有機ではない」ではなく「登録が無い」。どちらにせよ**言えない** |
| 🔴🔴 **「Cathiard はスミス・オー・ラフィットの一族です／ボルドーにもシャトーを持っています」** | 🔴 **`CDX-43` 直撃。🏛 NAF `01.21Z` の `cathiard` 7 件のうち **Côte-d'Or は 1 件のみ**、残り 6 件は**すべてジロンド県**。🏛 Agence Bio の `?nom=cathiard` は**ボルドーの `CATHIARD Daniel`（Martillac）しか返さない**。**600 km 離れた完全に別の家であり、両者を結ぶ証拠を本書は 1 つも持っていない** |
| 🔴 **「公式サイトはこちらです（`cathiard.fr` / `cathiard.com`）」** | 🏛 🔴 **`cathiard.fr` の RDAP registrant は **`Vinovest` / `Anthony Zhang`（米国のワイン投資会社）**、本体は `/lander` へのリダイレクトのみ。`cathiard.com` は **Hostinger のパーキング頁**（`<title>Parked Domain name on Hostinger DNS system</title>`）。**どちらも蔵のものではない** |
| 🔴 **「蔵のウェブサイトに書いてあります」** | 🔴 **サイトが存在しない。RDAP で 16 ドメイン照会・全部未登録（`cathiard.*` の 2 つを除く）。Internet Archive の全履歴 11 行はすべてドメイン・パーキング雛形。🏛 BIVB sitemap 4,194 URL に `cathiard` 0 件（陽性対照 `nuits-saint-georges` 42 件） |
| 🔴🔴 **「`Les Dames Huguette` は蔵のキュヴェ名です／誰かの名前にちなんでいます」** | 🏛 🔴 **地籍に **`LES DAMES HUGUETTES`** として登録された**土地の名前**である。⚠️ 語源については本書は**調査しておらず、推測もしない**。「畑の名前です」で止める |
| 🔴 **「`Aux Thoreys` と綴ります」** | 🏛 **INAO の LISTE DES CLIMATS は **`Aux Thorey`（単数）**。`Aux Thoreys` は条文に存在しない |
| 🔴 **「`Premier Cru` と書いていないニュイの `Aux Thorey` は格下です」** | 🏛 🔴 **AOC NSG cahier §II 3° 逐語：climat 名は `premier cru` の語**なしで**AOC 名の直後に置くこともでき、その場合も**premier cru の生産条件**に従う。**表記の有無は格の差ではない** |
| 🔴 **「オート・コートは別の村の、格下のワインです」** | 🏛 🔴 **本件では**誤り**。`LES DAMES HUGUETTES` は **`Aux Thorey` と同じコミューヌ `21464`** にある。違うのは**同じ村の中の標高**（313/391 m 対 265 m） |
| 🔴 **味・香り・樽・樹齢・収量の実績・生産本数** | 🔴 **経路が 1 つも無い。蔵は fiche を出しておらず、本書は輸入元・小売の文章を**意図的に取得していない**（`_sources/sylvain-cathiard/IMPORTER_urls_not_ingested.txt` に隔離）。**ここを埋めれば創作になる** |
| ⚠️ **「Sylvain さんが引退して息子の Sébastien さんが継ぎました」** | ⚠️ 🔴 **登記が言うのは「`497497719` の président は Sébastien 1 名」だけ。**父子関係も引退も登記は述べない**。🏛 `GFA FAMILLE CATHIARD` に Sylvain(1953) と Sébastien(1984) が同時に associé として載ることから「**同一家族団体の 2 世代**」までは言える。それ以上は言わない |
| ⚠️ **「畑は Villers-la-Faye にあります」** | ⚠️ 🔴 **`HOLDING CATHIARD` と `SCNA CATHIARD` は確かに Villers-la-Faye にあるが、NAF は**持株会社(`64.20Z`)と宿泊業(`55.20Z`)**であって栽培ではない。🏛 地籍が示すのは **`LES DAMES HUGUETTES` は Nuits-Saint-Georges にある**ことである |
| ⚠️ **「住所は 20 rue de la Goillotte です」** | 🏛 **登記は **24** 番地。`20` は第三者頁の記載であり、本書はその頁を取得していない |

### 🔴 接客の核心（3 点）

🔴 **① この 2 本は「格上と格下」ではなく「**同じ村の、下と上**」である。**
地籍と標高で証明できる。$330 と $1,300 の差を「品質のランク」ではなく「**斜面のどこに立っているか**」として
語れる店は多くない。**そしてその数字は蔵の広報ではなく、フランス政府の測量値である。**

🔴 **② この蔵は**何も語らない**。それを弱点にせず、正直に扱う。**
「造り手はほとんど情報を出さない蔵で、私どもが確認できたのは畑の位置と法律上の格付けまでです」——
これは謝罪ではなく、**この店が裏を取っている**ことの提示になる。**知らないことを知らないと言えるのが強さである。**

🔴 **③ `Aux Thorey` の位置を言う。**
ヴォーヌ＝ロマネの蔵が造るニュイ＝サン＝ジョルジュ、しかもその畑が**村の北端でヴォーヌ側に接している** ——
これは 🏛 地籍座標から出る事実で、しかも「なぜこの蔵がこの畑を持つのか」の自然な説明になる。

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔴 **前提：canonical にレコードが 0 件であるため、「値の食い違い」型の衝突は**構造上発生しない**。
本節が記録するのは**欠落と evidence の欠陥**である。**

### ① 🔴🔴 canonical にこの生産者が存在しない（8 例目）

🔍 **928 レコードを機械走査。`producer == "Sylvain Cathiard"` は **0 件**、レコード全文への `cathiard` 部分一致も **0 件**。
衝突（false friend）も **0 件**。**
🔴 **Abreu / Soter / Colgin / Dunn と同型で、**通算 8 例目**である。**
🔴 **`match_state: unresolved` / `confidence: 0.0` は**正しい判定**である。しかし evidence 文字列が伝えているのは
「照合に失敗した」であり、実際は「**照合対象が存在しない**」である。**
🔴 **この差は運用上決定的である —— 前者は matcher の改善で解決するが、後者は **canonical にレコードを新規作成する**
以外に解決手段が無い。**evidence 文字列にこの区別が無いことが、8 例も同じ形で積み上がっている原因である可能性がある。**
（🔒 **本書はこれを記録するだけで、調査しない。**）

### ② 🔴 昇格時の綴りの決定（提案）

🏛 **地籍：`LES DAMES HUGUETTES`（複数形） vs 🔍 OBP：`Les Dames Huguette`（単数形）**
🔴 **提案：canonical の正規名は **`Les Dames Huguettes`**（🏛 地籍綴り）とし、`Les Dames Huguette` を alias に置く。**
⚠️ **ただし蔵のラベル現物を取得できていないため、**ラベルがどちらを刷っているかは未確認**である。
ブリーフの一般規則「ラベルが決める」を適用しようにも、**ラベルが手に入らない**。
🔴 **したがって本書の提案は「地籍を暫定の正とする」であって、「ラベルを確認するまで確定しない」。**（→ §Open Questions 2）
🔴 **`Aux Thorey` については迷いが無い —— 🏛 INAO 条文・🏛 地籍・🔍 OBP の**3 者が完全一致**する。**

### ③ ⚠️ evidence が 2 行で同一である

🔍 **`b25f1b1aa9` と `2c7f432a5a` の evidence は**一字一句同じ**（「canonical 384 生産者に一致・別名・近似いずれも無し:
'Sylvain Cathiard'」）。しかし 2 行は `label`・`appellation`・`rank`・価格（$330 / $1,300）がすべて違う**別のワイン**である。**
🔴 **生産者が canonical に無いとき、matcher はキュヴェ側を評価せず打ち切る設計とみられる。判定としては妥当だが、
**「2 行が別のワインである」という情報が evidence から完全に消える**。
Batch 19 / 20 で報告された「evidence が理由を述べない」型の**別の現れ方**である。**
（🔒 **記録のみ。調査しない。**）

### ④ ⚠️ `384` の分母（`CDX-69` の継続）

🔍 **evidence テンプレートは `canonical 384 生産者` と刷るが、実測は **383**。Batch 20 で報告済の欠陥が
**Batch 21 でも修正されずに出力されている**。**
（🔒 **記録のみ。調査しない。**）

### ⑤ 🔴 canonical が Hautes Côtes de Nuits を 1 本も持たない

🔍 **928 レコードに `hautes cotes de nuits` / `hautes-cotes-de-nuits` は **0 件**。
Vosne / Nuits-Saint-Georges に言及するレコードを持つ生産者は 15 者いるが、**Hautes Côtes は 1 本も無い**。**
🔴 **これは単独の欠落ではなく、**呼称クラスまるごとの欠落**である。行 1 を昇格させる際、
canonical 側に `Bourgogne` ＋ 補完的地理的呼称という**構造の前例が無い**ことになる。
🏛 **参考：AOC Bourgogne は補完的地理的呼称を **14 個**持つ（`Chitry` / `Côte Chalonnaise` / `Côtes d'Auxerre` /
`Côte d'Or` / `Côtes du Couchois` / `Côte Saint-Jacques` / `Coulanges-la-Vineuse` / `Epineuil` /
`Hautes Côtes de Beaune` / `Hautes Côtes de Nuits` / `La Chapelle Notre-Dame` / `Le Chapitre` /
`Montrecul`（`Montre-Cul` / `En Montre-Cul`）/ `Tonnerre`）。**
（🔒 **記録のみ。設計判断はしない。**）

### ⑥ 🔴 新規のエンジニアリング所見 —— TTB COLA が**接続リセット**を返す（`CDX-46` の新しい形）

🔴 **本セッションで `ttbonline.gov` に**5 経路**を投げ、**全部が接続リセット（curl `http=000`）**であった。
詳細は §Sources。🔴 **これは Batch 19 の「CAPTCHA / challenge 頁」とも Batch 20 の「HTTP 200」とも**異なる第 3 の状態**である ——
TLS ハンドシェイクは成功し、リクエストは送信完了し、**レスポンス読み取りで peer がリセットする**
（`Recv failure: Connection reset by peer`）。**
🔴 **`publicFormDisplay`（Batch 20 で 6/6 成功）も含めて**全経路が同一の失敗**をするため、
**action-scoped ではなくホスト単位**の挙動である。陽性対照 `https://www.ttb.gov/` は **HTTP 200**。**
🔒 **記録のみ。調査しない。**（→ §Sources に全 5 経路の結果）

---

## Sources

### 🏛 実際に取得した URL（すべて 2026-08-08 取得）

**公的登録簿（INSEE / RNE）**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=cathiard&activite_principale=01.21Z&per_page=25` → **7 件**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=cathiard&per_page=25` → **110 件**（先頭 25 件を実読）
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=497497719&per_page=1` → 蔵の完全レコード（役員・財務・TVA・`est_bio`）
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=<SIREN>&per_page=1` を `340405091` / `405387101` / `914049010` / `980177109` / `952242931` の 5 件について実行
- 🏛 `https://recherche-entreprises.api.gouv.fr/near_point?lat=47.158472818&long=4.9543495144&radius=0.3&activite_principale=01.21Z&per_page=25` → **34 件**（近隣の蔵）
- 🏛 陽性対照 `https://recherche-entreprises.api.gouv.fr/search?q=test&per_page=1` → HTTP 200

**INAO / 規制一次資料**
- 🏛 🔴 `https://info.agriculture.gouv.fr/boagri/document_administratif-b1623bde-4ee9-46cb-806e-556ec29a84a4/telechargement`
  → **AOC Nuits-Saint-Georges cahier des charges**・`file` = `PDF document, version 1.7, 16 pages`・
  **md5 `cafa9af8c3d87a3e99477c67b437e0ca`**・324,493 B・本文実読で AOC 名確認
  （`arrêté du 24 décembre 2024` / JORF `2025-01-03` / BO MASA `2025-02-27`）
- 🏛 🔴 `https://info.agriculture.gouv.fr/boagri/document_administratif-8ef8ee69-ebd9-41ce-b171-0c93f2b1b6f7/telechargement`
  → **AOC Bourgogne cahier des charges**・`file` = `PDF document, version 1.5, 35 pages`・
  **md5 `5bc01de8a435f9204766d3cdee95d640`**・1,251,345 B・本文実読で AOC 名確認
  （`arrêté du 11 décembre 2023` / JORF `2023-12-22` / BO MASA `2024-01-04`）
- 🏛 ⚠️ `https://info.agriculture.gouv.fr/gedei/site/bo-agri/document_administratif-38dbb6cb-149c-4591-9eec-5b5308af1ae4/telechargement`
  → **AOC Bourgogne の旧版**（`décret n° 2011-1615 du 22 novembre 2011`・md5 `8f95d9a45207bf194a906b9eab5de3c0`・37 頁）。
  **本書は 2023 年版を正として使い、旧版は版差の確認にのみ用いた**

**地籍・地理（DGFiP / etalab / IGN）**
- 🏛 🔴 `https://cadastre.data.gouv.fr/data/etalab-cadastre/latest/geojson/communes/21/21464/cadastre-21464-lieux_dits.json.gz`
  → **Nuits-Saint-Georges・76,015 B・Polygon 200 / 異名 158**。`AUX THOREY` `LES DAMES HUGUETTES` を実測
- 🏛 同 `.../21/21714/...`（Vosne-Romanée・75 件）／`.../21/21698/...`（Villers-la-Faye・82 件）／
  `.../21/21506/...`（Premeaux-Prissey・81 件）—— **いずれも `thorey` / `huguette` は 0 件**
- 🏛 `https://geo.api.gouv.fr/communes?nom=<...>&departement=21` → INSEE コード 4 件を確定
- 🏛 🔴 `https://data.geopf.fr/altimetrie/1.0/calcul/alti/rest/elevation.json?...&resource=ign_rge_alti_wld`
  → 4 点の標高（391.27 / 313.64 / 265.20 / 250.29 m）

**認証登録簿**
- 🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?siret=49749771900029` → **`{"nbTotal":0,"items":[]}`**
- 🏛 🔴 `https://opendata.agencebio.org/api/gouv/operateurs/?nom=cathiard` → **1 件（`D.CATHIARD` / Martillac / ボルドー）**
- 🏛 陽性対照 `https://opendata.agencebio.org/api/gouv/operateurs/?nom=leflaive` → **4 件**。到達成功

**RDAP（不在の証明・正しい権威に分けて照会）**
- 🏛 `https://rdap.nic.fr/domain/<...>` を `.fr` の **8** ドメインに実行 → `cathiard.fr` のみ **200**、他 7 は **404**
- 🏛 `https://rdap.verisign.com/com/v1/domain/<...>` を `.com` の **9** ドメインに実行 → `cathiard.com` のみ **200**、他 8 は **404**
- 🏛 `https://rdap.verisign.com/net/v1/domain/sylvain-cathiard.net` → **404**（陽性対照 `google.net` → **200**）
- 🏛 🔴 `cathiard.fr` の RDAP 全文（registrant `Vinovest` / `Anthony Zhang` / registrar `KEY-SYSTEMS GmbH` / 登録 2024-05-19）
- 🏛 🔴 `cathiard.com` の RDAP 全文（registrar `HOSTINGER operations, UAB` / 登録 2018-11-22）
- 🏛 陽性対照 `https://rdap.nic.fr/domain/leclercbriant.fr` → **200・完全な events 配列**
- ⚠️ `https://cathiard.fr/` → **HTTP 200**（`/lander` へのリダイレクトのみ）／`https://cathiard.com/` → **HTTP 200**（Hostinger パーキング頁）

**Internet Archive（不在の証明）**
- 📄 🔴 `http://web.archive.org/cdx/search/cdx?url=sylvain-cathiard.com*&fl=timestamp,original,statuscode,mimetype,digest&limit=5000`
  → **全履歴 11 行のみ**（2013-07-02 〜 2014-12-25・distinct digest 2 個）
- 📄 `http://web.archive.org/web/20130702161831id_/http://sylvain-cathiard.com/` → **2,973 B・united-domains.de パーキング雛形**
- 📄 `http://web.archive.org/web/20141218081534id_/http://sylvain-cathiard.com/` → **3,287 B・同上**
- 📄 `http://web.archive.org/web/20130813082243id_/http://sylvain-cathiard.com/robots.txt` → **HTML（`Hier entsteht `）が返る**
- ⚠️ `sylvaincathiard.com` / `sylvaincathiard.fr` → **CDX 0 行**
- ⚠️ `cathiard.fr` / `domaine-sylvain-cathiard.fr` → **Internet Archive が HTTP 503。未取得**（到達不能は不在の証拠ではない）

**業界団体（BIVB）**
- 🏛 `https://www.bourgogne-wines.com/robots.txt` → **`Disallow` 19 行を実読し尊重**
- 🏛 `https://www.vins-bourgogne.fr/robots.txt` → **同一内容**
- 🏛 🔴 `https://www.bourgogne-wines.com/sitemap.xml` → **1,387,087 B・`<loc>` 4,194 件。`cathiard` 0 件／陽性対照 `nuits-saint-georges` 42 件**

**THÉSEUS 内部（読み取りのみ）**
- 🔍 `migration/out/export/db_wine_canonical.json`（**928 レコード / distinct producer 383**）—— **読み取りのみ。書き換えていない**
- 🔍 `research/out/t-01/inventory.json`（768 行）—— OBP 2 行の原文を確認。**読み取りのみ**

### 🔴 TTB COLA —— 本セッションで自ら実測した全 5 経路（すべて失敗）

| # | 経路 | 結果 |
|---|---|---|
| 1 | `POST https://ttbonline.gov/colasonline/publicSearchColasBasicProcess.do`（`productNameLike=CATHIARD`・日付 2012-01-01〜2026-08-08 を **POST**） | 🔴 **`http=000` / size=0** |
| 2 | `GET .../publicSearchColasBasic.do` | 🔴 **`http=000`**。verbose 実行で **TLS ハンドシェイク成功 → リクエスト送信完了 → `Recv failure: Connection reset by peer`** |
| 3 | `GET .../viewColaDetails.do?action=**publicFormDisplay**&ttbid=25223001000176` | 🔴 **`http=000`**（Batch 20 で 6/6 成功した経路） |
| 4 | `GET .../viewColaDetails.do?action=publicDisplaySearchBasic&ttbid=25223001000176` | 🔴 **`http=000`** |
| 5 | `GET .../publicViewAttachment.do?filename=x&fileSequence=1` | 🔴 **`http=000`** |
| **陽性対照 A** | `GET https://www.ttb.gov/` | ✅ **HTTP 200** |
| **陽性対照 B** | `GET https://recherche-entreprises.api.gouv.fr/search?q=test&per_page=1` | ✅ **HTTP 200** |

🔴 **判定：**COLA は取得できなかった**。🔒 **これを「この生産者は TTB に登録が無い」と読んではならない。**
**「経路が到達不能であった」だけである。**
🔒 **CAPTCHA には**遭遇していない**（そもそもレスポンスが返っていない）。したがって回避も解決も試みていない。**
🔴 **`CDX-46` は本件で**第 3 の状態**を示した —— challenge でも 200 でもなく、**TCP リセット**。
しかも 5 経路すべてが同じ失敗をするので、**action-scoped ではない**。（→ §Canonical Conflict ⑥）

### 🔴 意図的に取得しなかった URL と理由

🔴 **全リストは `research/producers/_sources/sylvain-cathiard/IMPORTER_urls_not_ingested.txt` に隔離した（20 URL）。**

| 分類 | 件数 | 理由 |
|---|---|---|
| 🔴 **輸入元・小売（cellartracker / saratogawine / wine-searcher / thatcherswine / buzzwines / chevalierwines / bottleshop / cultwine / vintageandvine）** | **16** | 🔴 **ブリーフ規則：importer marketing prose は事実を確定しない。本プロジェクトは Moncuit・`CDX-27`・Hubert Lamy の**実測 3 件**で canonical 汚染を経験している。⚠️ **これらは本件で欠けている情報（味・造り・樹齢）を**まさに持っている**。だからこそ取得しない** |
| 🔴 **第三者ワイン専門媒体（burgundy-report.com）** | **1** | **登録簿でも生産者著作でも「publisher of record としての機関」でもない** |
| 🔴 **Wikipedia（fr）2 頁** | **2** | **標準フィードバック `official_sources_only` により全面禁止** |
| ⚠️ **BIVB の `robots.txt` `Disallow` 配下**（`/gallery_files/site_1/`〜`/site_6/`・`/gallery_files/site/321/402/5417/`・`/gallery_files/site/321/402/5492/`・`/espace-prive/`・`/service/` ほか） | — | ⚠️ **`D-2026-08-06-12`：`robots.txt` の `Disallow` は拘束的。尊重した**<br>🔴 **コスト：AOC の cahier des charges は `bourgogne-wines.com/gallery_files/site/321/19990/20248.pdf` にもミラーされているが（`Disallow` 対象外）、本書は**より上流の `info.agriculture.gouv.fr`（政府 BO-Agri）から直接取得**したため、この回避によるコストは **0** である** |

🔴 **`CDX-45`（ToS が robots.txt より厳しい問題）は本件では**発生しない** —— 蔵のサイトが存在しないため、
ToS も robots.txt も存在しない。**取得を諦めた蔵の頁は 0 頁である。**

---

## Confidence

reached_70: NO
estimated_completeness: 52%
confidence: Medium

| 節 | 充足 | 根拠と限界 |
|---|---|---|
| **Identity** | 🔴 **High（95%）** | 🏛 **SIREN / SIRET / NAF / 法形式 / 住所 / 座標 / TVA / 役員 / 財務まで登記で確定。`CDX-43` を **110 件の全件列挙**で解き、ボルドー Cathiard 家と**県レベルで分離**した。ドメイン不在も RDAP（正しい権威・18 ドメイン照会／16 未登録）＋ IA CDX 全履歴＋ BIVB sitemap 4,194 URL の 3 経路で証明。**本節はブリーフの要求を超えている** |
| **Overview** | ⚠️ **Medium-Low（45%）** | 🏛 **法人としての輪郭は確定。しかし蔵の自己規定・理念・規模が **一切不明**（公表が無い） |
| **History** | 🔴 **Low（25%）** | 🏛 **登記上の年表 9 点のみ。創業年・承継の経緯・世代数は**未取得**。⚠️ 第三者は書いているが採用しない |
| **Location** | 🔴 **High（85%）** | 🏛 🔴 **本書の最強部分。**地籍ポリゴン＋ IGN 標高で 2 つの畑の位置を**数値で確定**した。⚠️ 保有面積・区画の ha・INAO 地筆境界（市役所紙資料）は未取得 |
| **Farming** | ⚠️ **Medium-Low（40%）** | 🏛 **有機登録簿の**不在**を SIRET 照会＋陽性対照で確定し、`CDX-43` の罠（ボルドー Cathiard がヒットする）を明示した。規約由来の品種・密度・収量も確定。⚠️ **実際の栽培方法は 0**。Demeter / Biodyvin / HVE は**未照会** |
| **Winemaking** | 🔴 **Low（20%）** | 🔴 **規約由来の表示規則と地理的範囲のみ。**醸造の実態は 1 項目も取れていない**。⚠️ `aire de proximité immédiate` に Vosne-Romanée が含まれるかも未確認 |
| **Style** | 🔴 **Very Low（10%）** | 🔴 **意図的に空に近い。**味の記述を持つのは輸入元・小売だけであり、取得を拒否した**。埋めれば創作になる |
| **Important Cuvées** | 🔴 **High（90%）** | 🔴 **OBP 2 行とも解決。**両方の名前が地籍小字として実在**し、**両方の呼称が INAO 条文と逐語で整合**することを実証した。`Aux Thorey` は 41 climats に実在・綴りも一致。`Les Dames Huguettes` は綴りの差 1 文字を検出。⚠️ **蔵のラベル現物が無いため「蔵がどう刷っているか」は未確認** |
| **Staff Notes ＋ Must-Not-Say** | 🔴 **High（85%）** | 🔴 **言ってよいこと 11 項目すべてに 🏛 経路。Must-Not-Say 12 項目、うち `CDX-43` 由来が 2 件、ドメイン偽装が 1 件 |
| **Canonical Conflict** | ✅ **High（90%）** | 🔴 **canonical 不在（8 例目）・綴りの決定・evidence の 2 行同一・分母 384/383・呼称クラスまるごとの欠落・COLA の第 3 状態、計 6 件 |
| **Sources** | ✅ **High（95%）** | 🔴 **取得 URL を全件・md5 と陽性対照つきで列挙。不採用 20 URL を分類つきで隔離 |
| **Open Questions** | ✅ **High** | 下記 |

### 🔴 なぜ 70% に届かないか（正直な説明）

🔴 **本書は「調べ足りない」ドシエではない。**`✅` レイヤー（生産者著作・現行公開）の素材が
**この世に存在しないことを 3 経路で証明した**ドシエである。**

🔴 **bar が要求する 9 節のうち、**Location・Important Cuvées・Identity・Staff Notes・Sources・Open Questions・
Canonical Conflict の 7 節は充足している**。届かないのは **Overview・Farming（実態）・Winemaking・Style** ——
そしてこの 4 節は、他生産者のドシエではすべて **`✅` 蔵の fiche PDF / サイト本文**から埋めてきた。
🔴 **本件にはその素材が 1 バイトも無い。**したがって 70% への到達は、
**輸入元の文章を取り込むか、創作するかの二択でしか達成できない**。ブリーフはどちらも禁じている。**

🔴 **`reached_70: NO` は、この生産者が**公表しない**という測定結果の記録である。**
🔴 **一方、本書は他の多くのドシエが持たないものを持っている —— **国家の測量値による畑の確定**。
`Les Dames Huguettes` が `Aux Thorey` と同じコミューヌにあり、63〜141 m 上にあるという事実は、
**蔵が語らないからこそ、公的資料から掘り出す価値があった**。接客上、この 1 点だけで 2 本を語れる。**

---

## Open Questions

1. 🔴🔴 **蔵のラベル現物（最優先）。** 本書の未解決のほぼ全部がここに集約する ——
   ①`Les Dames Huguette(s)` の綴りを蔵がどちらで刷っているか ②ヴィンテージ 2023 の実際の表示
   ③アルコール度数 ④`mis en bouteille` の表記（domaine か négociant か）⑤生産者名の署名が
   `Sylvain Cathiard` か `Sébastien Cathiard` か。
   🔴 **取得経路の候補：TTB COLA（**本セッションでは 5 経路すべて接続リセットで到達不能**）／店頭の現物。**
   🔴 **`Aux Thorey` については 🏛 INAO 条文と一致しているので綴りの問題は無い。`Les Dames Huguette(s)` だけが未決。**

2. 🔴 **`LES DAMES HUGUETTES` の 2 つのポリゴンのうち、蔵はどちらを持つのか。**
   標高が **313.6 m と 391.3 m** で **78 m 違う**。同じ小字名でありながら、
   実質的にかなり異なる畑である可能性がある。🏛 地籍からは所有者が読めない
   （etalab の `lieux_dits` レイヤーは所有者情報を持たない）。
   ⚠️ **`parcelles` レイヤーを取れば地筆番号までは行けるが、所有者は非公開である。**

3. ⚠️ **AOC Nuits-Saint-Georges の `aire de proximité immédiate` に Vosne-Romanée は含まれるか。**
   🏛 **同 cahier §IV 3° がコミューヌを列挙しているが、本書は**その全リストを抽出していない**。
   蔵は Vosne-Romanée にあり AOC NSG は 2 コミューヌのみなので、**醸造・熟成が近接区域条項に依っているはず**である。
   🔴 **確認は容易（既取得の PDF `cafa9af8…` を読むだけ）だが、本セッションでは実施していない。**

4. ⚠️ **Demeter / Biodyvin / HVE の照会が未実施。**
   🏛 Agence Bio が `nbTotal: 0` かつ INSEE `est_bio: false` であるため有機の土台が登録簿に無いこと、
   および蔵側に主張が存在しないことから、反証すべき命題が立たず**照会を省いた**。
   ⚠️ **これは「非会員である」ことの証明ではない。** `CDX-76`（認証はキュヴェ単位で付与され生産者単位で保存される）
   の観点からも、将来の照会が望ましい。

5. ⚠️ **蔵が保有する畑の総面積と、`Aux Thorey` / `Les Dames Huguettes` の各面積。**
   経路 0。🏛 登記も Agence Bio も面積を持たない。
   ⚠️ **`déclaration de récolte` は非公開書類である。**

6. 🔴 **canonical への昇格設計。**
   ⑤の指摘どおり、canonical は **`Bourgogne` ＋ 補完的地理的呼称という構造の前例を 1 件も持たない**
   （`hautes cotes de nuits` 全文一致 0 件）。行 1 を昇格させるには、
   14 個の補完呼称をどう表現するかの設計判断が要る。
   🔒 **本書は設計判断をしない。Akio / orchestrator に委ねる。**

7. ⚠️ **`GFA FAMILLE CATHIARD`（`405387101`）と瓶詰法人（`497497719`）の関係。**
   🏛 GFA は農地保有組合であり、通例は畑を保有して栽培法人に賃貸する。
   ⚠️ **本書はその賃貸借を示す一次証拠を持たない**（契約は非公開）。
   🔴 **「GFA が畑を持ち domaine が借りている」と書いてはならない。登記が言うのは
   「同じ 2 人が両法人に関わっている」ことだけである。**

8. ⚠️ **2023 年の Villers-la-Faye 2 法人（`HOLDING CATHIARD` `980177109` / `SCNA CATHIARD` `952242931`）の目的。**
   持株会社と宿泊業を同年に同一住所で設立している。⚠️ **登記から目的は読めない。**
   🔴 **オート・コートのぶどうと結びつけて解釈してはならない**（NAF が栽培ではない）。
