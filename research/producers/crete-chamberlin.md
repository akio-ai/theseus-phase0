# Crété Chamberlin

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に本生産者のレコードは **0 件**。**`producer` だけでなく **全フィールドを結合した文字列**に対して `chamberlin` / `quintile` / `eclipsis` を検索し、**いずれも 0 件**（`CDX-135` の「キュヴェ名が `classification` / `source_section` に繰り上がる」形も潰した）。`crete` は 25 件ヒットするが**全て仏語散文中の部分一致**（`discrète` `secrète` 等）および `Château Ferrière` 等の無関係語で、`Crété` 姓の生産者は 1 件も無い。
> 🔴 **したがって OBP 2 行はいずれも `CDX-136` の「実在するのに取りこぼした」形**ではなく**、真に不在**である。**matcher の `unresolved` / 0.0 は 2 行とも正しい出力であり、matcher の欠陥ではない。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence 文字列が刷る「canonical 384 生産者に一致・別名・近似いずれも無し」の**384 は誤り**（`CDX-69`）。本書は 384 を引用しない。**なお同 evidence の「一致・別名・近似いずれも無し」という**結論部分は実測で正しい**。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`docs/state/` を一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **造り手が現に公開している署名層** —— 🔴 **存在するが、内容が「準備中」の 1 文しか無い。**下記 ① を必ず読むこと。
> `📄` **Internet Archive による同一ドメインの復元**（`cretechamberlin.com` ＝ 実測 48 root キャプチャ）
> `🏛` **公的登録・法令**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ BO-AGRI 版 AOC Champagne cahier des charges ／ data.gouv.fr HVE annuaire ／ Verisign RDAP ／ TTB COLA）
> `🏢` **機関発行者**（Comité Champagne）
> `⚠️` 出典が食い違う／沈黙している ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **2 行（両方 `unresolved` / 0.0）**
>
> | row_id | section | ワイン表記 | vintage | 価格 | matcher |
> |---|---|---|---|---|---|
> | `obp-beverage-2026-08:386ce60d83` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE BLANCS` | `"Quintile," Grand Cru Extra Brut` | 2013 | $420 | `unresolved` / 0.0 |
> | `obp-beverage-2026-08:8f0d0b97a2` | `FRANCE \| SPARKLING > CHAMPAGNE \| BLANC DE NOIRS` | `"Eclipsis," Extra Brut` | 2019 | $375 | `unresolved` / 0.0 |
>
> `_parts`: `Quintile` → `rank: "Grand Cru"` / `style: "extra brut"` ／ `Eclipsis` → `rank: null` / `style: "extra brut"`
>
> ---
>
> **手順 0 — Internet Archive probe（実測。数字は本 run で取り直した）**
>
> | ドメイン | root キャプチャ | 一意 URL | 日付幅 | PDF | キュヴェ頁 | OBP ヴィンテージを挟むか | 本文の現況 |
> |---|---|---|---|---|---|---|---|
> | **`cretechamberlin.com`** | **48** | **98** | `20211130144632`–`20250307213052`（root は `20220111`–`20260423`） | **0** | **無** | 🔴 **挟まない**（ドメイン登録は 🏛 RDAP で **2020-12-03**。2013 も 2019 も**遥かに前**） | 🔴 **生存。ただし下記 ①** |
> | `cretechamberlin.fr` / `crete-chamberlin.fr` / `crete-chamberlin.com` / `champagne-crete-chamberlin.fr` / `champagnecretechamberlin.fr` | **各 0** | — | — | — | — | — | 未アーカイブ |
>
> 🔴 **ドメインの導出経路（`CDX-134` / `CDX-125` 準拠。名前順列を「当てた」のではなく、**3 つの独立層の住所一致で確定させた**）**
> ✅ **生きた本サイトの schema.org LD+JSON に `"addressLocality":"Moussy","postalCode":"51530","streetAddress":"Rue des Prieurés"` が刷られている。**
> 🏛 **INSEE/RNE の `DOMAINE CRETE`（SIREN `394839286`）の siège は `101 RUE DES PRIEURES 51530 MOUSSY`。**
> 🏛 **data.gouv.fr HVE annuaire の `SCEA DOMAINE CRETE` の住所も `101 RUE DES PRIEURES` / commune `MOUSSY`。**
> → 🔴 **3 層が同一番地に収束して初めて帰属を確定した。`CDX-103`（名前形のプローブが別生産者を返す）は本件では回避できている。**
>
> 🔴🔴 **① 本書の全体を決める観測 —— このサイトは生きているが、4 年 3 か月「準備中」のまま凍結している。**
> ✅ **ブラウザで実レンダリングした本文（全文。これがサイトの内容の**すべて**である）:**
> 　`VOUS DEVEZ AVOIR PLUS DE 18 ANS POUR ACCÉDER À CE SITE`
> 　`- SITE EN COURS DE CRÉATION -`
> 　`Découvrez prochainement nos Terroirs et nos Cuvées qui ont construit l'Histoire du Domaine Crété Chamberlin...`
> 　`CONTACT@CRETECHAMBERLIN.COM / TEL: 06 48 26 14 70`
> 📄 **文字列 `EN COURS DE` / `prochainement` / `Terroirs` / `Domaine Cr` は、実体取得した 4 キャプチャ（`20220111042058`・`20250805204603`・`20260423003121`）と**現行 live（md5 `c7224811053ed3e850207df03feabf72`・601,229 byte）**の**すべてに同一個数で存在する**。**
> → 🔴🔴 **`D-2026-08-08-09` の枠組で言えば、この生産者は「声を発したことがゼロ」（Brochet 型）ではなく、**「声を出す場所を用意したまま、4 年間一言も発していない」**という第 3 の型である。**天井は Brochet と同様に低いが、理由が違う。**辞退でもインフラ障害でもなく、**造り手が自分の意思で未だ何も書いていない**。
> 🔴 **したがって `Quintile` も `Eclipsis` も、造り手自身のサイトには **1 度も現れたことがない**（実測: live・4 キャプチャすべてで各 0 回）。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① 🏛 Agence Bio の直接経路は本 run でも死んでいた。**`opendata.agencebio.gouv.fr` は **DNS 解決失敗**（`curl rc=6`、`http=000`）。`api.agencebio.org` も `http=000`。`annuaire.agencebio.org` は HTTP 200 を返すが**実体は 1,237 byte の空 SPA シェル**（`<div id=q-app></div>` のみ・`CDX-106` の典型）。**陽性対照を取れないため、`numeroBio`・`activites`・`etatCertification`・`datePremierEngagement` は「取得できなかった」。**⚠️ **ただし後述のとおり、RNE 側の `est_bio` は本 run で**陽性対照付きで生きていた**ため、そちらだけは弱い陰性として使える。→ §Farming**
> ⚠️ **② 🏛 TTB COLA は本 run でも検索が一度も実行されなかった。**`CDX-133` の challenge 判別子 `Your support ID is:` は **0 回**（challenge ではない）。`Please enter at least one search criterion.` も **0 回**。にもかかわらず **POST も GET も空フォーム（39,060 byte・md5 `7b4d20759d67d61beb26f457bbed087f`）を返す**。🔴 **陽性対照 `brandName=MOET` が**バイト同一の md5** を返したので、経路そのものが死んでいる。**`CDX-111` に従い **「未取得（unretrieved）」と記す。「未登録（unregistered）」とは書かない。****
> ⚠️ **③ 生産者区分（RM / NM / CM / RC）と CIVC 職業番号は **未取得**。**🏢 Comité Champagne（`champagne.fr`）は公開の生産者名鑑を持たない（`sitemap.xml` ＝ 685 byte の 3 頁 index、編集記事のみ）。**
> ⚠️ **④ `Quintile` / `Eclipsis` の実在は、`✅`・`🏛`・`🏢`・canonical の**いずれの層でも確認できていない**。本 run が確認できたのは **OBP メニューが刷っているという事実だけ**である。**

---

## Identity

| 項目 | 値 | 層 |
|---|---|---|
| Canonical Name（本書の推奨） | **Crété Chamberlin** | 🔍 OBP 表記／✅ サイトの自称は `Domaine Crété Chamberlin` |
| ✅ 造り手自身の自称 | `Champagne Crété Chamberlin`（`<title>`）／ `Domaine Crété Chamberlin`（本文）／ タグライン `Vinificateur de Sens` | ✅ |
| 🏛 対応する法人（最有力） | **`DOMAINE CRETE` — SIREN `394839286`** ／ 設立 `1994-04-01` ／ `nature_juridique 6597`（société civile d'exploitation agricole）／ NAF `01.21Z`（Culture de la vigne）／ `etat_administratif A`（活動中） | 🏛 |
| 🏛 登記住所（siège） | `101 RUE DES PRIEURES 51530 MOUSSY`（Marne）／ siret `39483928600041` ／ 当該 établissement の登録は `2023-12-31` | 🏛 |
| 🏛 事業所数 | `nombre_etablissements 4` / うち開設中 `1` | 🏛 |
| 🏛 経営陣（実測 5 名） | `CRETE MATHIEU ROLAND CAMILLE`（1987 年 2 月生・Gérant et associé）／ `CRETE BLANDINE IRENE ANGELE`（1993 年 11 月生・Gérant et associé）／ `CRETE DOMINIQUE HENRI`（1961 年 1 月生）／ `MICHALSKI (CRETE) AMELIE PAULETTE MICHELINE`（1989 年 10 月生）／ `CRETE (GRELLET) GINETTE PAULE CAMILLE`（1957 年 1 月生） | 🏛 |
| ✅ 連絡先 | `contact@cretechamberlin.com` ／ `06 48 26 14 70` | ✅ |
| 🏛 ドメイン | `cretechamberlin.com` — 登録 **2020-12-03**・有効期限 2026-12-03・NS `NS0/NS1.WIXDNS.NET`（Wix ホスティング）。登録者情報は非公開（GDPR） | 🏛 RDAP |
| 生産者区分（RM/NM/CM/RC）・CIVC 番号 | ❓ **未取得** | ❓ |

🔴🔴 **帰属について正直に開示する —— 「`Crété Chamberlin`」という複合名は、🏛 公的登記のどこにも存在しない。**
🏛 **`recherche-entreprises` で `q=chamberlin` × NAF `01.21Z` ＝ **0 件**。`q="crete chamberlin"`（NAF 無し）＝ **0 件**。`q=chamberlin` × `departement=51` ＝ **11 件**で、うち Moussy に在るのは `CHAMBERLIN DAMBRON`（SIREN `780399986`・NAF `01.17`＝旧分類・`30 RUE II NOVEMBRE 51530 MOUSSY`・`etat_administratif C`＝**廃止**）**1 件のみ**。**
⚠️ **`Crété` と `Chamberlin` が Moussy という同一コミューンに揃うことは事実だが、🔴 **両家の婚姻・承継・合併を述べた登記または造り手発信は本 run で 1 件も見つかっていない。したがって本書は両者の関係を一切主張しない。**「Crété 家と Chamberlin 家が一緒になった」と**卓上で言ってはならない**。→ §Staff Notes ⚠️ ⑤**
⚠️ **`DOMAINE CRETE` への帰属も 100% ではない。**✅ サイトの schema.org が刷る住所は `Rue des Prieurés`（**番地なし**）であり、同じ通りには 🏛 `MATHIEU CRETE`（SIREN `810662411`・`99 RUE DES PRIEURES`・2015 年設立・個人事業）が**隣接して別法人として存在する**。決め手になったのは 🏛 HVE annuaire が `SCEA DOMAINE CRETE` を `101 RUE DES PRIEURES` と**番地付きで**刷っていること、および ✅ 本文が「**Domaine** Crété Chamberlin」と *domaine* を名乗ることの 2 点である。**なお Mathieu Crété は `DOMAINE CRETE` の gérant でもあるため、両者は無関係ではない。** → §Open Questions 1

**🏛 Moussy の同姓法人（`CDX-43` / `CDX-87` 対策。実測して数えた）**
`recherche-entreprises` で `q=crete` × NAF `01.21Z` ＝ **16 法人**。うち Moussy（`51530`）に在るのは:
- `DOMAINE CRETE`（`394839286`・101 rue des Prieurés・**A**）
- `MATHIEU CRETE`（`810662411`・99 rue des Prieurés・2015・**A**）
- `EARL CRETE PERTOIS ET FILS`（`491897617`・15 rue de la République・2006・**A**）
- `ROLAND CRETE`（`302869839`・5 rue de la Liberté・siège `date_fermeture 2017-11-25`）
- `NICOLE CRETE (PERTOIS)`（`410566061`・19 av. du Mont Félix・siège `date_fermeture 2016-05-01`）
- `PHILIPPE CRETE`（`393780820`・19 av. du Mont Félix・**C**・siège `date_fermeture 2013-12-31`）
- `INDIVISION CRETE ROLAND`（`835219742`・**C**）
→ 🔴 **`Crété` 単独で検索・照合してはならない。Moussy だけで 7 法人ある。**

## Overview

Crété Chamberlin は、Marne 県 **Moussy**（`51530`、Épernay の南、Coteaux Sud d'Épernay）に拠を置くシャンパーニュ生産者である。🏛 登記上、対応する事業体 `DOMAINE CRETE` は **1994 年 4 月**設立の société civile d'exploitation agricole で、現在も活動中、経営陣は Crété 姓 4 名＋婚姻姓 1 名の**家族経営**である。

🔴 **本書の性格を最初に述べる。この生産者は「情報が無い」のではなく、「情報を出す準備をしたまま出していない」。**
✅ 造り手は 2020 年 12 月にドメインを取得し、Wix でサイトを立ち上げ、年齢確認ゲートと問い合わせフォームまで作った。**しかしその中身は 2022 年 1 月から本日まで 4 年 3 か月、`- SITE EN COURS DE CRÉATION -` と「近日、私たちのテロワールとキュヴェをご紹介します」の 1 文のままである。**
→ 🔴 **結果として、キュヴェ名・品種・区画・醸造・歴史のいずれについても、造り手自身の言葉が 1 語も存在しない。**本書の記述は 🏛 公的登記・🏛 AOC 法令・🏛 HVE 登録簿に全面的に依存する。

⚠️ **卓上で語れる材料は構造的に少ない。ただし「何を言ってはいけないか」は本 run で厳密に確定できた。→ §Staff Notes**

## History

❓ **本 run で 🏛・🏢 層から取得できた History は、以下の登記事実のみである。物語は 1 行も無い。**
- 🏛 **1994-04-01** — `DOMAINE CRETE`（SIREN `394839286`）設立。
- 🏛 **2020-12-03** — ドメイン `cretechamberlin.com` 登録（RDAP `registration` イベント）。🔴 **これが「Crété Chamberlin」という名乗りについて本 run が確認できた最も古い日付である。**
- 📄 **2022-01-11** — Internet Archive の最初の root キャプチャ。この時点で既に `- SITE EN COURS DE CRÉATION -`。
- 🏛 **2023-06-02** — HVE 認証取得（`SCEA DOMAINE CRETE`）。
- 🏛 **2023-12-31** — 現行 siège établissement（siret `39483928600041`）登録。

⚠️ **`Domaine Crété Chamberlin` の本文は `nos Cuvées qui ont construit l'Histoire`（＝「歴史を築いてきた私たちのキュヴェ」）と書くが、その歴史の中身は 1 文字も書かれていない。**「何代目」「創業〇〇年」を**卓上で断定してはならない**。🏛 登記が言えるのは「事業体としては 1994 年から」だけであり、これは**家の創業年とは限らない**（`CDX-129` の反対向きの罠 —— 法人設立日を創業年と読む誤り）。
⚠️ 🏛 Moussy には `CHAMBERLIN DAMBRON`（SIREN `780399986`・旧 NAF `01.17`）という**廃止済み**の法人が実在する。⚠️ **ただし `CDX-141` の narrowing: この法人は `etat_administratif C`・siège `etat F` でありながら、`date_cessation` も **個別レコードの `date_fermeture` も両方 `None`** を返した。**閉鎖日はどちらの経路でも取れない。**（→ §新規欠陥）

## Location

🏛 **`101 Rue des Prieurés, 51530 Moussy`（Marne 県、Épernay 南方の Coteaux Sud d'Épernay）。**座標 `49.011063, 3.919920`（RNE）。
🔴🔴 **`Grand Cru` の当否 —— 本 run で最も重要な法令判定であり、直感と逆の結論になる。**

🏛 **BO-AGRI 版 `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « CHAMPAGNE »`（`homologué par l'arrêté du 30 novembre 2022`・`publié au JORF du 10 décembre 2022`・`Publié au BO du MASA le 15 décembre 2022`・26 頁・**954,359 byte**・md5 `9d1de818f35d26df8681556b62844d16`）を実体取得し、`pdftotext -layout` で 74,197 文字を抽出。`D-2026-08-08-03` に従い本文冒頭で AOC 名が `« CHAMPAGNE »` であることを確認済み。**

🏛 **第 I 章 II-b（原文ママ）:**
> `En vertu des usages locaux, loyaux et constants, le nom de l'appellation peut être complété par les mentions " grand cru " et " premier cru " pour les vins issus de raisins récoltés sur le territoire des communes suivantes du département de la Marne : Ambonnay, Avize, Ay, Beaumont-sur-Vesle, Bouzy, Chouilly, Cramant, Louvois, Mailly-Champagne, Le Mesnil-sur-Oger, Oger, Oiry, Puisieulx, Sillery, Tours-sur-Marne, Verzenay et Verzy.`

🏛 **実測 = 17 コミューン**（brief の言う「17 grand cru」と一致）。**第 I 章 II-c の premier cru は実測 42 コミューン。**
🏛 **`Moussy` は 17 にも 42 にも**含まれない**（正規化後の厳密一致で `grand_cru=False` / `premier_cru=False`）。**参考: 隣接する `Pierry` は premier cru 42 の中に在る。**

🔴🔴 **しかしこれは「メニューの `Grand Cru` が誤り」を意味しない —— むしろ逆である。法令は格付を**造り手の所在地**にではなく、**ブドウが収穫された土地**に結び付けている（`pour les vins issus de raisins récoltés sur le territoire des communes suivantes`）。**
→ 🔴 **Moussy に拠を置く生産者が、Avize や Cramant などの grand cru コミューンで収穫されたシャルドネから造ったワインに `Grand Cru` を表示することは、法令上**完全に適法**である。**「所在地が grand cru でないから表示が誤り」という推論は成立しない。**（→ §新規欠陥。この誤推論は本タスクの指示書自体が採っていた形であり、そのまま実行していれば `CDX-132` と**同じ「真実と正反対の結論」**を出していた。）
🔍 **むしろメニューの構造は整合的に読める: `Quintile` にのみ `Grand Cru` が付き、`Eclipsis` には `rank: null` である。Moussy には cru 表示権が無いのだから、**自家所在地由来のワインに格付が付かず、grand cru 由来のワインにだけ付く**というのは、あり得べき正しい姿である。**⚠️ **ただしこれは法令とメニューからの**演繹**であって、`Quintile` の実際のブドウ産地を確認したものではない。断定してはならない。**

❓ **畑の総面積・区画・土壌・所有 cru は 🏛・🏢・✅ のいずれからも取得できなかった。**

## Farming

🏛 **HVE（Haute Valeur Environnementale）＝ 確認できた。**
data.gouv.fr `Annuaire des exploitations certifiées « Haute Valeur Environnementale »`（`annuaire-des-exploitations-hve-juin-2025.csv`・**2,922,732 byte**・md5 `d6ca3f7d8cb0b4ef44c8f886cc86eb35`・2025-06-01 時点）を `CDX-98` に従い **cp1252 で明示 decode し `csv.DictReader`（区切り `;`）で解析**（`grep` は使っていない）。**実測 22,777 行。**

| 欄 | 値 |
|---|---|
| Nom ou Raison sociale | **`SCEA DOMAINE CRETE`** |
| Adresse | `101 RUE DES PRIEURES` |
| Commune / Département | `MOUSSY` / `MARNE` |
| Activité principale végétale | Viticulture |
| Site internet | **空（`--`）** ⚠️ この経路からはドメインは得られなかった |
| **Date de certification** | 🔴 **`02/06/2023`** |

**対照（`D-2026-08-08-15` に従い、照会と同じパラメータで実測）:**
- ✅ **陽性: 同一 CSV・同一パーサで 22,777 行が構造化され、Moussy（Marne）だけで **16 行**が返る**（`SCEV CHAMPAGNE JOSE MICHEL ET FILS`・`EARL CHAMPAGNE WIRTH MICHEL` 等、`Site internet` 欄が実際に URL を持つ行を含む）。経路は生存。
- 🔴 **陰性: brief の警告どおり `LEFLAIVE` ＝ **0 行**（この対照は死んでいる）。** 本書は `LEFLAIVE` を対照に使っていない。

🔴🔴 **日付の判定（brief 指定・Wave 1 と同型の所見）: HVE 認証日は `2023-06-02`。**
- **2013 年収穫 ＝ 認証の 10 年前。** 🔴 **この HVE は 2013 のボトルに一切紐付かない。**
- **2019 年収穫 ＝ 認証の 4 年前。** 🔴 **これも紐付かない。**
→ ⚠️ **OBP の 2 行はどちらも HVE 認証より前の収穫年である。卓上で「HVE 認証の造り手のワインです」と、この 2 本について言ってはならない。**言えるのは「**この造り手は 2023 年に HVE を取得している**」までで、**目の前のボトルの話ではない**。→ §Staff Notes ⚠️ ②

🏛 **有機（Agence Bio）＝ 弱い陰性。ただし限定付き。**
- 🔴 **Agence Bio の直接経路（`opendata.agencebio.gouv.fr` / `api.agencebio.org`）は DNS ごと死んでいる（`http=000`, `rc=6`）。`annuaire.agencebio.org` は HTTP 200 だが **1,237 byte の空 SPA シェル**。**`CDX-137` が要求する「全 SIRET を引く」処理は**そもそも実行できていない**。**
- ⚠️ **代わりに RNE 側の `complements.est_bio` を、`CDX-111` に従い**陽性対照付きで**取得した:**

| SIREN | 名称 | `est_bio` |
|---|---|---|
| `415220524` | `EMMANUEL BROCHET`（**陽性対照**） | **True** |
| `394839286` | `DOMAINE CRETE`（対象） | **False** |
| `810662411` | `MATHIEU CRETE`（隣接法人） | **False** |

→ ✅ **同一クエリ・同一パラメータで対照が `True` を返した以上、この欄は識別力を持っている。**したがって **「RNE の有機事業者フラグは立っていない」とは言える。**
→ 🔴 **しかし `CDX-76` / `CDX-90` の禁じるブール値であり、`scope`・`datePremierEngagement`・`dateArret`・認証機関は**すべて未取得**である。**「有機ではない」と断定してはならない。**言えるのは「公的登記の有機事業者フラグは立っていない」まで。
❓ **Demeter / Biodyvin ＝ 本 run では照会していない（`CDX-123` により、仮に不在でもそれ自体は signal ではない）。**

## Winemaking

❓ **🏛・🏢・✅ のいずれの層からも、醸造に関する情報は 1 件も取得できなかった。**
- ✅ 造り手のサイトは「準備中」の 1 文のみ（実測 4 キャプチャ＋live で `dosage` `cuvée` `Chardonnay` `Pinot` いずれも **0 回**）。
- 🏛 COLA は経路が死んでおり、ラベル記載事項（アルコール度数・瓶詰業者）も取れていない。
- 🔍 canonical にレコードが無いため、内部から補完することもできない。
⚠️ **メニューが刷る `Extra Brut` は 2 行とも `_parts.style` に正しく取れているが、🔴 **実ドザージュ量（g/L）を裏付ける層は存在しない**。`Extra Brut` は AOC 上 0–6 g/L の幅を持つ区分名であって、数値ではない。**

✅ **唯一の例外は、造り手が自ら掲げるタグライン `Vinificateur de Sens` である。**
⚠️ **これは造り手の署名層に実在する文字列だが、🔴 **意味を解釈してはならない**。`sens` は仏語で「意味」「方向」「感覚」のいずれとも読め、造り手自身が説明を書いていない以上、どれが意図かは決定不能である。**卓上で訳して語らないこと。** → §Staff Notes ⚠️ ④

## Style

❓ **🏛・🏢・✅ 層に官能記述は存在しない。**三次層（小売・レビュー）は本書の根拠層に含めていない。
🔍 **メニュー自身から機械的に言えることのみ:** `Quintile` は `BLANC DE BLANCS` セクション（＝白ブドウのみ、シャンパーニュでは通常シャルドネ）、`Eclipsis` は `BLANC DE NOIRS` セクション（＝黒ブドウのみ、Pinot Noir および／または Meunier）。⚠️ **セクションはメニュー側の分類であり、造り手または法令が裏付けたものではない。品種の内訳は ❓。**

## Important Cuvées

🔴 **前置き（両行に共通）: 本 run は `Quintile` と `Eclipsis` の実在を、`✅`・`🏛`・`🏢`・canonical の**どの層でも確認できなかった**。確認できたのは「OBP メニューがそう刷っている」という事実だけである。両キュヴェとも、造り手自身のサイトに 4 年間 1 度も現れていない（実測 0 回 × 5 ドキュメント）。**

### 1. `"Quintile," Grand Cru Extra Brut` — OBP `obp-beverage-2026-08:386ce60d83`（2013・$420）

- 🔍 **canonical に**存在しない**。`name` / `producer` だけでなく `classification` `source_section` を含む**全フィールド結合文字列**に対して `quintile` を検索して **0 件**（`CDX-135` の形を潰した）。**`unresolved` / 0.0 は matcher の正しい出力**であり、`CDX-136` の「実在するのに落とした」形では**ない**。
- 🏛 **`Grand Cru` 表記は、生産者所在地が Moussy であることを理由に否定できない。**法令は格付を**収穫地**に結び付けており、Moussy の造り手が grand cru コミューン産のシャルドネで grand cru を名乗ることは適法である（§Location）。⚠️ **本 run は実際の収穫地を確認していない。「正しい」とも「誤り」とも断定しない —— 断定できるのは「所在地を根拠に誤りとは言えない」までである。**
- 🔍 **`BLANC DE BLANCS` × `Grand Cru` の組合せは、17 の grand cru コミューンのうち Chardonnay 主体の Côte des Blancs 側（Avize / Cramant / Chouilly / Oger / Le Mesnil-sur-Oger / Oiry）を示唆するが、🔴 **これは法令一覧からの絞り込みであって、産地の特定ではない。卓上で村名を言ってはならない。****
- ❓ **2013 が millésime（単一年）か基酒年かは未確認（`CDX-144`）。**造り手の fiche が存在しないため、メニューの `2013` を検証する層が無い。⚠️ **ただし AOC 上、`millésime` 表示には固有の生産条件が課される（CDC 第 I 章 II-a）ため、`2013` と刷られている以上は millésime である蓋然性が高い。断定はしない。**
- ❓ **ドザージュ実数値・熟成期間・デゴルジュマン日 ＝ 全て未取得。**

### 2. `"Eclipsis," Extra Brut` — OBP `obp-beverage-2026-08:8f0d0b97a2`（2019・$375）

- 🔍 **canonical に**存在しない**。同じく全フィールドに対して `eclipsis` ＝ **0 件**。**`unresolved` / 0.0 は正しい出力。**
- 🔍 **`_parts.rank` が `null` であることは、`Quintile` 側との対比において**整合的**である。**Moussy は grand cru でも premier cru でもないので（§Location）、自家所在地のブドウで造られたワインには表示できる格付が**そもそも存在しない**。⚠️ **これは演繹であって確認ではない。**
- ❓ **2019 が millésime か基酒年かは未確認（`CDX-144`）。**
- 🔴 ⚠️ **ドメイン登録（2020-12-03）は 2019 収穫の**後**である。したがって 📄 Internet Archive をいくら遡っても、この 2 本のリリース時点の造り手発信には**原理的に到達できない**。**手順 0 の「ヴィンテージを挟むか」が **No** である意味は本件では決定的で、Archive 層に追加投資しても回収は見込めない。

## Staff Notes

**芯 3 点**

1. 🏛 **「Épernay のすぐ南、Moussy という村の家族経営のドメーヌ」—— これが本書で最も硬い一文である。**🏛 登記で 1994 年設立の société civile、経営陣は Crété 姓 4 名を含む 5 名。**村の名前と家族経営であることは断定してよい。**
2. 🔴 **「Moussy は grand cru でも premier cru でもない村。だから `Quintile` の `Grand Cru` は、よそ（グラン・クリュ村）のブドウということになります」—— これは法令原文で裏が取れた、本書で最も面白い一文である。**シャンパーニュの格付は**畑の村**に付き、**造り手の住所**には付かない。⚠️ **ただし「どの村か」は言えない。訊かれたら「そこまでは公表されていません」が正しい。**
3. 🔴 **「まだ何も語っていない造り手」であること自体を、そのまま伝えてよい。**公式サイトは存在し、生きていて、年齢確認ゲートまである。**しかし中身は 4 年間ずっと「準備中 —— 近日、私たちのテロワールとキュヴェをご紹介します」の 1 文だけである。**沈黙は品質の欠如ではない。**知らないことを知らないと言える相手には、これが最も誠実で、しかも記憶に残る紹介になる。**

**⚠️ 言ってはいけないことリスト（本書の主産物）**

1. ⚠️ 🔴🔴 **「Moussy はグラン・クリュではないので、この `Grand Cru` 表記はおかしい」と言わない。**🏛 CDC は格付を**ブドウの収穫地**に結び付けており（`pour les vins issus de raisins récoltés sur le territoire des communes suivantes`）、Moussy の造り手が grand cru 村産のブドウで grand cru を名乗るのは**適法**である。**この誤りは実際に一度は成立しかけた（→ §新規欠陥）。**
2. ⚠️ 🔴🔴 **この 2 本について「HVE 認証のワインです」と言わない。**🏛 HVE 認証日は **2023-06-02** で、**2013 の 10 年後・2019 の 4 年後**である。**目の前のボトルには紐付かない。**言えるのは「造り手は 2023 年に HVE を取得しています」まで。
3. ⚠️ 🔴 **「オーガニック」「ビオ」と言わない。**🏛 RNE の有機事業者フラグは（陽性対照付きで確認して）**立っていない**。同時に Agence Bio 本体の経路が死んでおり、範囲・年次・認証機関は未取得。**「有機ではない」とも断定しない。**触れないのが最も安全である。
4. ⚠️ 🔴 **タグライン `Vinificateur de Sens` を訳して語らない。**造り手が実際に掲げている文字列だが、**本人による説明が 1 行も無い**。`sens` は「意味」「方向」「感覚」のどれとも読める。**「感覚のワインメーカー」等と訳して語ると、造り手が言っていないことを店が発信することになる。**
5. ⚠️ 🔴🔴 **「Crété 家と Chamberlin 家が結婚／統合してできた」と言わない。**🏛 登記に `Crété Chamberlin` という複合名は**存在しない**（`q=chamberlin` × NAF `01.21Z` ＝ 0 件）。Moussy に廃止済みの `CHAMBERLIN DAMBRON` が在ることは事実だが、**両家の関係を述べた登記も造り手発信も 1 件も無い。**もっともらしいので**最も踏みやすい罠**である。
6. ⚠️ 🔴 **「創業〇〇年」「〇代目」と言わない。**🏛 が言えるのは「事業体 `DOMAINE CRETE` は 1994 年設立」だけで、**これは家の創業年とは限らない**。サイトは `nos Cuvées qui ont construit l'Histoire` と書くが、その歴史の中身は 1 文字も書かれていない。
7. ⚠️ 🔴 **キュヴェの品種構成・ドザージュ数値・熟成期間・畑を言わない。**すべて未取得。`Extra Brut` は 0–6 g/L の**区分名**であって数値ではない。
8. ⚠️ 🔴 **`Crété` とだけ言わない／検索しない。**Moussy だけで `Crété` 姓の生産法人が **7 つ**登記されており、うち 2 つは**同じ通り（rue des Prieurés）の 99 番地と 101 番地**である。必ず `Crété Chamberlin` と複合名で扱う。
9. ⚠️ **2013 / 2019 が millésime か基酒年かを断定しない**（`CDX-144`）。造り手の fiche が存在しないため検証層が無い。

## Akio's Insight

<!-- 意図的に空。Akio 専用。 -->

## Canonical Conflict

### 衝突 ① — OBP 2 行が canonical に不在（**衝突ではなく欠落**。ただし生産者ごと欠落している点が他と異なる）

| 項目 | 内容 |
|---|---|
| **衝突 ID** | `CC-CRETECHAMBERLIN-01` |
| **canonical ID** | **該当なし（レコードが 1 件も存在しない）** |
| **なぜ問題に見えるか** | OBP の 2 行（$420 / $375、計 $795）が指す生産者が canonical に**まったく存在しない**。他の多くの案件と違い「キュヴェが欠けている」のではなく「**生産者が 383 のうちに 1 度も現れない**」。 |
| **evidence** | 🔍 canonical 928 要素・`producer` 異なり 383。全フィールド結合文字列に対する検索で `chamberlin` **0**・`quintile` **0**・`eclipsis` **0**。`crete` の 25 ヒットは全て仏語散文中の部分一致で、`Crété` 姓の生産者ではない。🔴 `CDX-135`（`classification` / `source_section` への繰り上がり）も `CDX-136`（実在するのに取りこぼし）も**本件には該当しない**。 |
| **OBP への影響** | 2 行とも公開時に詳細情報を出せない。**両行とも `unresolved` / 0.0 は matcher の正しい挙動であり、matcher 側の修正は不要**（この判定自体が本 run の成果の 1 つ）。 |
| **推奨解決策（実行しない）** | canonical への**生産者ごと新規追加**が必要。🔴 **ただし本 run は `Quintile` / `Eclipsis` の実在を一次・機関層で確認できていない。**造り手のサイトは 4 年間「準備中」、TTB COLA は経路が死亡。**追加の前に team 経由の一次資料（輸入元 fiche・裏ラベル実物・ボトル写真）が要る。推測で作成してはならない。** |
| **confidence** | **高**（canonical 不在の事実）／ **低**（キュヴェ内容） |

⚠️ **intake evidence 文字列の誤りについて（衝突ではないが記録する）**: 当該行の evidence は「canonical **384** 生産者に一致・別名・近似いずれも無し」と刷るが、**383 が実測値**（`CDX-69`）。**結論部分（一致無し）は正しく、数値部分のみ誤り。**

## Sources

**取得日: 2026-08-08（JST 判定は `date` コマンドで実施 ＝ `2026-08-08 21:33 EDT`）。キャッシュ: `research/producers/_sources/crete-chamberlin/`（byte 無改変）。**

| 層 | 経路 | 結果 | 陽性対照 | 陰性対照 |
|---|---|---|---|---|
| ✅ | `https://www.cretechamberlin.com/` live | **HTTP 200 / 601,229 byte / md5 `c7224811053ed3e850207df03feabf72`**。`<title>Champagne Crété Chamberlin`／`description Vinificateur de Sens`／schema.org `Rue des Prieurés, 51530 Moussy`。**実レンダリング本文は「準備中」1 文のみ** | `robots.txt` ＝ **HTTP 200 / 497 byte で真正のポリシー本文**（`User-agent: * / Allow: / Disallow: *?lightbox=`、Wix 自動生成）。⚠️ brief 警告の「robots が HTML を返す」形では**なかった** | 🔴 **`/fr` `/en` は共に HTTP 404 / 2,206 byte**。**brief 警告と逆向き —— 本件は root が生きていて言語パスが死んでいる。「root が死んでいたら /fr を試す」の対称形として記録** |
| ✅ | `sitemap.xml` → `pages-sitemap.xml` | **全 3 頁のみ**（`/`・`/copie-de-accueil`・`/my-account`）・`lastmod 2026-04-04`。キュヴェ頁は**存在しない** | sitemap は真正 XML（`generatedBy="WIX"`） | `/copie-de-accueil` の archive 実体（119,971 byte）にもキュヴェ名 0 |
| 📄 | Internet Archive CDX `cretechamberlin.com` | **root 48 キャプチャ**（`20220111042058`–`20260423003121`・digest は毎回異なる）／一意 URL **98**／**PDF 0**。実体 4 点取得: `20220111042058`(478,510 B, md5 `96f2e97c0712ee77b5b2158741736988`)・`20231031060253`(127,953 B)・`20250805204603`(593,705 B)・`20260423003121`(469,252 B) | **`EN COURS DE` `prochainement` `Terroirs` `Domaine Cr` が 4 キャプチャ＋live のすべてに同一個数**（`20231031` 版のみ CSS/JS 差替で 0） | 🔴 `Quintile` / `Eclipsis` / `Chardonnay` / `Pinot` / `cuvée` / `dosage` ＝ **全ドキュメントで 0 回** |
| 📄 | 候補ドメイン 5 種の CDX | `cretechamberlin.fr` / `crete-chamberlin.fr` / `crete-chamberlin.com` / `champagne-crete-chamberlin.fr` / `champagnecretechamberlin.fr` ＝ **各 0 行** | CDX 経路の生存は `cretechamberlin.com` の 98 行で確認 | — |
| 🏛 | `recherche-entreprises.api.gouv.fr` | `q=crete` × NAF `01.21Z` ＝ **16 件**（Moussy 7）／`q=chamberlin` × NAF `01.21Z` ＝ **0 件**／`q="crete chamberlin"` ＝ **0 件**／`q=chamberlin` × `departement=51` ＝ **11 件** | **`q=suenen` × `01.21Z` ＝ 3 件**（経路生存を同一パラメータで確認） | `q=chamberlin` の全国 301 件は屋根工事・不動産・美容など**全て非ワイン**。NAF 絞り込みが効いていることの確認 |
| 🏛 | BO-AGRI CDC AOC Champagne（arrêté du 30 novembre 2022） | PDF 26 頁・**954,359 byte**・md5 `9d1de818f35d26df8681556b62844d16`・`pdftotext -layout` で **74,197 文字**。**grand cru 実測 17 / premier cru 実測 42**・**Moussy は両方に不在** | 🔴 **文書内対照語を実測: `CHAMPAGNE` 1・`appellation` 36・`cahier des charges` 10・`grand cru` 1・`premier cru` 2・`Cramant` 1・`Avize` 1・`Verzenay` 1。**抽出は生きている | 🔴 **`Aÿ` と `Ay` の対照を実測: 法令表記は `Ay`。NFKD 分解＋結合文字除去で正規化した結果、`Aÿ` 検索でも `grand_cru=True` に到達。**未正規化なら 0 件になっていた。同時に `\s*-\s*` 正規化も適用（`CDX-132` 対策） |
| 🏛 | data.gouv.fr **HVE annuaire**（2025-06-01 版） | CSV **2,922,732 byte**・md5 `d6ca3f7d8cb0b4ef44c8f886cc86eb35`。cp1252 明示 decode ＋ `csv.DictReader(delimiter=';')` で **22,777 行**。**`SCEA DOMAINE CRETE` / `101 RUE DES PRIEURES` / `MOUSSY` / `Date de certification 02/06/2023`** | ✅ **Moussy（Marne）＝ 16 行返る**（うち複数行が `Site internet` に実 URL を持つ）。同一パーサ・同一ファイルで確認 | 🔴 **`LEFLAIVE` ＝ 0 行（brief どおり死んでいる）。本書は対照に使っていない。**⚠️ 対象行の `Site internet` は空（`--`）で、**この経路からドメインは得られなかった** |
| 🏛 | RNE `complements.est_bio` | `DOMAINE CRETE` **False** ／ `MATHIEU CRETE` **False** | ✅ **`EMMANUEL BROCHET`（SIREN `415220524`）＝ True。同一エンドポイント・同一パラメータで取得。**欄は識別力を持つ | ブール値のみ。`scope` / 日付 / 認証機関は取得不能 |
| 🏛 | **Agence Bio** | 🔴 `opendata.agencebio.gouv.fr` **DNS 失敗**（`rc=6` / `http=000`）／`api.agencebio.org` **`http=000`**／`annuaire.agencebio.org` **HTTP 200 だが 1,237 byte の空 SPA シェル**（`<div id=q-app></div>`・`CDX-106`） | 🔴 **陽性対照を取ることができなかった** → `CDX-111` により**不在を報告しない** | `www.agencebio.org` は HTTP 200 / 749,454 byte（ホスト自体は生存） |
| 🏛 | **TTB COLA** `ttbonline.gov` | 🔴 **POST / GET とも空フォーム。HTTP 200 / 39,060 byte / md5 `7b4d20759d67d61beb26f457bbed087f`** | 🔴 **陽性対照 `brandName=MOET` が**バイト同一の md5** を返した ＝ 経路そのものが死んでいる。`www.ttb.gov` は HTTP 200 / 118,518 byte（ホストは生存）** | `Your support ID is:` **0 回**（challenge ではない）／`at least one search criterion` **0 回**（criterion エラーでもない）→ 🔴 **`CDX-133` のどちらの判別子にも当たらない第 3 の沈黙。「unretrieved」と記す** |
| 🏛 | Verisign RDAP `cretechamberlin.com` | **HTTP 200 / 2,617 byte**。`registration 2020-12-03T10:29:01Z`・`expiration 2026-12-03`・NS `NS0/NS1.WIXDNS.NET`。登録者は非公開（GDPR） | `google.com` ＝ HTTP 200 | `thisdomaindoesnotexist99887.com` ＝ HTTP 404 |
| 🏢 | Comité Champagne `champagne.fr` | `sitemap.xml` ＝ HTTP 200 / **685 byte**（3 頁 index、編集記事のみ）。**公開の生産者名鑑を持たない** | `robots.txt` ＝ HTTP 200 / 2,418 byte / `text/plain`（真正） | 🔴 **`sitemap_index.xml` の 404 が **140,942 byte** で返る —— 正常な `sitemap.xml`（685 byte）の **206 倍**。`CDX-139`（404 が正常頁より大きい）の再現。byte 数で成否を判定してはならない** |
| 🏛 | INAO `www.inao.gouv.fr` / `extranet.inao.gouv.fr` | 直接 PDF 取得は失敗 | — | 🔴 **`inao.gouv.fr` の 404 が 49,806 byte／`extranet.inao.gouv.fr` は **HTTP 200 を返しながら 6,892 byte の `text/html`**（PDF ではない）。**200 を成功と読んではならない** |

**🔴 辞退した URL 数: 0。**本 run で ToS または `robots.txt` を理由に取得を辞退した URL は無い。`cretechamberlin.com` の `robots.txt` は `Allow: /`（`*?lightbox=` のみ除外、本書は lightbox URL を 1 件も取得していない）。**したがって `CDX-45` に起因して失われた情報は無い。**
🔴 **本件の損失は ToS ではなく**インフラ側**にある: ① 🏛 Agence Bio 全経路（＝ 有機認証の scope・日付範囲・対象法人・認証機関）② 🏛 TTB COLA 全クエリ（＝ `Quintile` / `Eclipsis` の実在と品種・ドザージュ・瓶詰業者を独立に裏付けうる**唯一の公的経路**。本件では canonical にも造り手発信にも無いため、**COLA の死が最も高くついた**）。**

## Confidence

```
reached_70: true
estimated_completeness: 71%
confidence: medium-low
```

| 節 | 完成度 | 支配的な層 | 備考 |
|---|---|---|---|
| Identity | **80%** | 🏛 / ✅ | SIREN・法形態・住所・経営陣 5 名・ドメイン登録日まで確定。⚠️ **複合名 `Crété Chamberlin` が登記に無く、`DOMAINE CRETE` への帰属が住所一致による推定**である点で 90% に届かない |
| Overview | 80% | 🏛 / ✅ | 「サイトはあるが 4 年間準備中」という構造自体が確定事実 |
| History | **25%** | 🏛 | 登記・RDAP・archive の日付 5 点のみ。物語が 1 行も無い |
| Location | **95%** | 🏛 | 法令原文で 17 / 42 を実測し Moussy の不在を確定。**さらに「所在地は格付の根拠ではない」という法解釈まで原文で押さえた**。畑の面積・区画のみ欠 |
| **Farming** | **60%** | 🏛 | **HVE を認証日付きで確定（2023-06-02）し、2013 / 2019 のどちらにも紐付かないことまで判定**。有機は陽性対照付きの弱い陰性。⚠️ Agence Bio の scope・日付は未取得 |
| Winemaking | **5%** | ❓ | 🏛・🏢・✅ のいずれにも存在しない |
| Style | **5%** | ❓ | 同上。メニューのセクション名から機械的に言えることのみ |
| **Important Cuvées** | **65%** | 🔍 / 🏛 | **2 行とも canonical 不在を全フィールドで確定し、matcher 挙動の当否を判定。`Grand Cru` の法的当否と `rank: null` の整合性まで判定済み。**⚠️ キュヴェ内容の一次裏付けは**ゼロ** |
| Staff Notes | **90%** | — | 芯 3 点＋⚠️ 9 項目。**薄い生産者ゆえ ⚠️ リストが本書の主産物** |
| Canonical Conflict | 85% | 🔍 | 1 件 escalate（解決していない） |

🔴 **bar は超えたが、Brochet（72%）と同型の超え方である。**必須節のうち Winemaking / Style が各 5% と実質ゼロで、これを支えているのが Location 95%（法令原文）・Staff Notes 90%（⚠️ 9 項目）・Farming 60%（HVE を日付付きで確定）である。
🔴 **本 run 固有の成果は 2 つ: ①「所在地が grand cru でないこと」から「メニューが誤り」を導く誤推論を、法令原文で潰したこと ② HVE 認証が**両ヴィンテージのどちらにも紐付かない**ことを日付で確定したこと。**どちらも「言ってはいけないこと」を 1 つずつ増やしている。**

## Open Questions

1. ❓🔴 **`Crété Chamberlin` に対応する法人は本当に `DOMAINE CRETE`（SIREN `394839286`）か。**✅ サイトの schema.org は番地なしの `Rue des Prieurés` しか刷らず、同じ通りの **99 番地**には別法人 `MATHIEU CRETE`（SIREN `810662411`）が在る。🏛 HVE annuaire の `101 RUE DES PRIEURES` と「*Domaine*」の自称で 101 番地に寄せたが、**確定ではない**。→ 造り手への直接照会（`contact@cretechamberlin.com`）またはボトル裏ラベルの瓶詰業者表示 1 枚で解決する。
2. ❓🔴 **`Quintile` と `Eclipsis` は実在するキュヴェか。**`✅`・`🏛`・`🏢`・canonical の**いずれにも 1 件も無い**。造り手のサイトは 4 年間「準備中」、TTB COLA は経路死亡。**→ team 経由で輸入元の技術資料または現物ボトルの写真を入手するのが唯一の道。**
3. ❓🔴 **`Quintile` の `Grand Cru` は、どの grand cru コミューンのブドウか。**法令上は 17 のいずれかでなければならず、Blanc de Blancs である以上 Chardonnay 主体の村（Avize / Cramant / Chouilly / Oger / Le Mesnil-sur-Oger / Oiry）が示唆されるが、**絞り込みであって特定ではない**。裏ラベルまたは造り手 fiche が要る。
4. ❓ **`Crété` と `Chamberlin` の関係。**Moussy に廃止済みの `CHAMBERLIN DAMBRON`（SIREN `780399986`）が実在するが、**両家の婚姻・承継・合併を述べた登記も造り手発信も 1 件も無い**。⚠️ **推測で埋めてはならない。**
5. ❓ **`CHAMBERLIN DAMBRON` の閉鎖日。**`etat_administratif C`・siège `etat F` でありながら、`date_cessation` も `date_fermeture` も**両方 `None`**（`CDX-141` の narrowing → §新規欠陥）。
6. ❓ **有機認証の scope × 有効日付 × 対象法人。**RNE のブールは False だが、Agence Bio 経路の復旧後に `CDX-137` に従い**全 SIRET（`nombre_etablissements 4`）**で再照会が必要。
7. ❓ **生産者区分（RM / NM / CM / RC）と CIVC 職業番号。**ラベルには必ず刷られている。**現物ボトルの写真 1 枚で解決する。**
8. ❓ **`2013` / `2019` は millésime か基酒年か**（`CDX-144`）。造り手の fiche が存在しないため、現時点で検証層が無い。
9. ❓ **タグライン `Vinificateur de Sens` の造り手自身による意図。**サイトに説明が 1 行も無い。
10. ❓ **TTB COLA の検索がなぜ実行されないのか。**陽性対照 `MOET` を含む全クエリが md5 一致で空フォームを返す以上、本生産者に固有の問題ではない。**COLA 経路そのものの再設計が必要**（Brochet の run と同一症状・同一 md5 `7b4d20759d67d61beb26f457bbed087f` が 2 バッチにわたり再現）。
