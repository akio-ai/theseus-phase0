# Domaine Zind-Humbrecht

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical にこの生産者のレコードは 2 件存在する（実測）。** 928 レコードの export 全体を機械走査し、
> `producer` 欄が `Domaine Zind-Humbrecht` であるものは **2 件**（Riesling GC Rangen 2021 / Pinot Gris GC Rangen 2020）。
> **OBP は 1 行。**
> 🔒 **canonical も `REGISTER.md` も intake も migration も docs/state も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認**（`www.zindhumbrecht.fr` 本体・同ドメイン配信の公式 fiche PDF・同ドメイン配信の認証書 PDF）
> `📄` **生産者著作だが現行サイトから消えている資料** —— Internet Archive CDX（4 ドメイン・計 6,461 行を列挙）
> `🏛` **公的登録簿／規制一次資料** —— `recherche-entreprises.api.gouv.fr`（INSEE・RNE）／**INAO cahiers des charges 3 本（md5 記録済み）**／
>    Agence Bio opendata／Ecocert 自社レジストリ／**Biodyvin（SIVCBD）加盟者名簿**／Demeter France 加盟者登録簿（993 件）／
>    AFNIC・Verisign RDAP／**Institute of Masters of Wine 会員登録**
> `🏢` **親会社／グループの公表資料** —— 🔴 **本件では親会社が存在しない**（§Identity）
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 一次資料: **`https://www.zindhumbrecht.fr/fr/`**
>
> ⚠️ **`robots.txt` は存在する（HTTP 200・4,132 B・PrestaShop 自動生成）。`Disallow` は **多数**あるが、いずれも
> カート・アカウント・**検索**・内部ディレクトリである。本書が取得したページはすべて `Disallow` 対象外である。**
> 🔒 **`Disallow: /*fr/recherche` と `Disallow: /*controller=search` を尊重し、**サイト内検索は一度も叩いていない**。
> そのコストは「`1995` をサイト検索で直接照会できなかった」ことだが、**代替経路（全カタログ列挙・カテゴリ ID 空間走査・
> ファセット列挙）で同じ問いに答えられた**（§Important Cuvées）。**
> ⚠️ **`https://www.zindhumbrecht.fr/sitemap.xml` は **HTTP 404**（85,912 B の PrestaShop 404 ページ）。
> `/1-sitemap.xml` `/sitemap_index.xml` `/fr/sitemap` `/fr/plan-du-site` も全て 404。**総頁数は sitemap では測定できない。**
> 代わりに **カタログ・カテゴリ `/fr/3-nos-vins-d-alsace-en-bio-dynamie` を 20 頁ぶんページングし、商品 730 件を全件列挙**した。
> 本書の否定的計数はすべてこの「**列挙した 730 商品／取得した 40 頁**」の範囲であると明示する。**
> ⚠️ **`CDX-45`（ToS が robots.txt より厳しい）は本件では**再発していない**。CGV §11 は**商標・ラベル図案の複製禁止**条項であって、
> Bollinger / Leclerc Briant のような**データベース抽出禁止条項ではない**。逐語で「**Toute reproduction totale ou partielle,
> modification ou utilisation de ces marques …**」——対象は `marques / illustrations / images / logos / éléments figuratifs` である。
> 🔒 本書は法的解釈を行わない。条項をデータとして記録するにとどめ、**ラベル画像の再配布は行っていない**。**
>
> 🔒🔴 **`CDX-46` は本件で**陽性**。TTB COLA は `publicSearchColasBasic.do` と `viewColaDetails.do?action=publicFormDisplay` の
> **両アクションとも HTTP 200 を返しながら、本文が CAPTCHA チャレンジ**であった（「What code is in the image?」／
> support ID `5964387807086337755` と `5964387807093026506`）。**その時点でこの経路を停止した。CAPTCHA の解決・回避は一切試みていない。**
> 🔴 **したがって本件の COLA は「**取得できなかった**」であって「**登録が無い**」ではない。**
> ⚠️ 参考：同バッチの別エージェントは `ttbonline.gov` が `curl (56) connection reset` / HTTP 000 だったと報告しているが、
> **本セッションでは HTTP 200 ＋ CAPTCHA という別の挙動だった**。どちらの方向にも一般化しない。
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— evidence の「canonical キュヴェ 2 件」は**真である**。Dom Pérignon の逆型ではない。**
> 🔍 **928 レコード全文走査：`zind` を含むレコードは **2 件**、`humbrecht` を含むレコードも **2 件**、両者は同一の 2 件。
> **偽陽性 0**。`jebsal` `turckheim` `windsbuhl` は canonical 全体で **0 件**。**
> 🔍 **⚠️ 衝突の別報告（`CDX` 規約どおりヒットとは分けて記す）：全文走査で `grains nobles` は別生産者
> `domaines-schlumberger-…-selection-de-grains-nobles-2017` に 1 件、`vendanges tardives` は
> `cristal-rose-2013-magnum` の `terroir` 散文（「2013 : fraîcheur et minéralité exceptionnelles, vendanges tardives」＝
> **アルザスの法定表示ではなく「遅摘み」の一般語**）に 1 件。**いずれも本件のヒットではない。****
> → 🔴🔴 **これは**本物の canonical 欠落**である。Laurent-Perrier 型の重複生成リスクは無い。
> ただし本書は canonical に一切書き込まない（§Canonical Conflict に記録するのみ）。**
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— `Clos Jebsal` は **グラン・クリュではない**。生産者自身が両者を書き分けている。**
> 🏛 **INAO『ALSACE GRAND CRU』cahier des charges（104 頁・md5 `1d8d07f0c29fdbd1c6c87899f39c4818`・本文で AOC 名を実読）に
> 列挙される **51 の grand cru 名を全件抽出**したが、**`JEBSAL` は 0 件**。
> **陽性対照**：同 51 件は `BRAND` `GOLDERT` `HENGST` `RANGEN` `SOMMERBERG` `WINECK-SCHLOSSBERG` を含む ——
> **これは蔵が「grands Crus」と呼ぶ 6 か所と完全に一致する**。到達成功。**
> ✅ **蔵の `/fr/page/1-domaine-zind-humbrecht` 逐語も同じ線を引く ——「**répartis dans les **grands Crus** du Rangen à Thann (5.5ha),
> Goldert à Gueberschwihr (0.9ha), Hengst à Wintzenheim (1.4ha), Brand à Turckheim (3ha), Sommerberg (0.3ha) et
> Wineck-Schlossberg (1ha) **ainsi que dans les terroirs** du Rotenberg (1.8ha) et Clos Häuserer (1.2ha) …, Herrenweg (11.5ha),
> **Clos Jebsal (1.3ha)** et Heimbourg (4ha) …, et Clos Windsbuhl (5.15ha)**」——
> **`grands Crus` と `terroirs` が別の語で列挙されている。****
> ✅ **蔵の Clos Jebsal 頁も逐語で「**Le Jebsal est un **lieu cadastré** de 1.3ha situé sur la commune de Turckheim**」。
> **`Clos` は蔵が付した名であり、地籍名は `Jebsal` である。****
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— `Clos Jebsal, Sélection de Grains Nobles` は**キュヴェ名 1 個ではない**。
> **畑名 ＋ 法定表示**であり、parser がそれを 1 個の `label` に融合した。`CDX-73` の直接の延長である。**
> 🏛 **INAO『ALSACE』cahier des charges（25 頁・md5 `6eafb0dc634129bf3cad4f398d19b3ba`／27 頁・md5
> `ff005d81fc3affc730fcaa1c1456de50`・両方とも本文で AOC 名を実読）第 I 章 II-5° 逐語 ——
> 「**Le nom de l'appellation d'origine contrôlée suivi ou non d'une dénomination géographique complémentaire ou du nom d'un
> lieu dit peut être complété par les mentions «vendanges tardives» ou «sélection de grains nobles»**」。
> **`sélection de grains nobles` は AOC 名に付加する **mention（法定表示）** であって、キュヴェ名ではない。****
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— **認証は 1995 年ボトルに届かない**。3 経路がそろって 1995 年より後を指す（`CDX-76`）。**
> ✅ **蔵の年表（`/fr/page/4-l-evolution-du-domaine`）逐語：「**1997 – Premiers essais de culture de la vigne en bio-dynamie.**」
> 「**1998 – Première année de conversion en culture biodynamique pour l'ensemble du Domaine (certification ECOCERT) et
> adhésion à BIODYVIN**」「**2002 – Premier contrôle/certification Biodyvin réalisé par ECOCERT**」**
> 🏛 **Agence Bio opendata（`?siret=35339713600022`）：`numeroBio 148545` ／ 認証機関 **`Ecocert France` `FR-BIO-01`** ／
> **`dateEngagement: 1999-01-01`** ／ `dateNotification: 2004-01-27` ／ `activites: [Production, Préparation]` ／ ⚠️ `mixite: "Non"`。**
> 🏛 **Biodyvin 加盟者名簿：**`Domaine Zind-Humbrecht` / Alsace / **`adhérent depuis 1998`**（実測）。**
> 🔴🔴 **→ どの数字を取っても **1995 年より後**。OBP 行の 1995 年産に「ビオ」「ビオディナミ」を当てることは
> **ソムリエの口に虚偽を置く**ことになる。（→ §Staff Notes Must-Not-Say）**
> ✅ **蔵自身がさらに強い線を引いている ——「**Ce n'est qu'à partir de **2007** que la mention figure sur les bouteilles de vin
> du domaine**」。**表示自体が 2007 年以降である。****
>
> 🔴🔴 **本ドシエ最大の収穫 ⑤ —— 蔵は**極めて深く遡及公表する**。ただし**公表の底は 1996 年**であり、**1995 年は無い**。**
> ✅ **カタログ全 20 頁をページングして **商品 730 件を全件列挙**。スラッグに現れる年は **1996〜2024 の 29 通り**、
> **`1995` は 0 件**。蔵の「Laissez-vous guider」ファセットの `Millésime` も **1996〜2024 の 29 値・1995 なし**（独立に実測）。**
> ✅ **1996 年だけで 29 商品、1997 年 30、1998 年 32、1999 年 29 —— **90 年代後半は薄いどころか厚い**。
> それでも 1995 は 1 件も無い。**
> ✅ **しかも 1996・1997 には **`Pinot Gris Clos Jebsal 199X - Sélection de Grains Nobles`** という
> **OBP 行と同一パターンの商品頁が実在し、完全な技術データを持つ**（§Important Cuvées）。
> → **「蔵が古い年を公表しない」のではない。「1995 で切れている」のである。****

---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **`Zind-Humbrecht`**（1 行のみ。`source_line_no 461`・`layout: producer_heading`・`flags: []`） |
| 🔍 **OBP 生行（逐語）** | 🔍 **`1995\t\t'Clos Jebsal, Sélection de Grains Nobles,' Pinot Gris\t\t800`**<br>🔍 `section_path: ["FRANCE | WHITE", "ALSACE"]`／`classification_text: "Pinot Gris"`／`vintage_text: "1995"`／`ignored_trailing_numeric: "800"`<br>🔍 shell `rs:pro:c10616d3f08da8d0`・annotation `ra:da40f9ac6f22787c`・`identity_basis: source_exact`（repo 内 `research/store/t-01/shells.json` で実測） |
| 🔍 **OBP `ALSACE` セクションの規模** | 🔍 🔴 **`inventory.json` 768 行のうち `ALSACE` を含むのは **この 1 行だけ**。**アルザスはメニュー上この 1 本で代表されている。** |
| **Canonical Name** | 🔍 **`Domaine Zind-Humbrecht`**（2 レコードとも。表記ゆれ 0） |
| ✅ **蔵の自己表記（ハイフンが揺れる）** | ✅ 🔴 **サイト本文・ページ見出し・フッターは **`Domaine Zind Humbrecht`（ハイフンなし）** が優勢。<br>一方 URL・ページ ID・Agence Bio `denominationcourante` は **`DOMAINE ZIND-HUMBRECHT`（ハイフンあり）**。<br>🏛 **登記名は `EARL DOMAINE ZIND - HUMBRECHT`（スペース＋ハイフン）**。<br>🔴 **canonical の `Domaine Zind-Humbrecht` は 🏛 Agence Bio / Ecocert 証明書 / RDAP と一致する。**修正不要**。** |
| 🔴 **法人名（SIRET 粒度）** | 🏛 **`EARL DOMAINE ZIND - HUMBRECHT`**<br>🏛 **SIREN `353397136` ／ **SIRET siège `35339713600022`**（`etat A`）／ NAF **`01.21Z`（Culture de la vigne）** ／<br>nature juridique **`6598`（EARL）** ／ `date_creation` **`1989-07-01`** ／ TVA **`FR44353397136`** ／ `liste_id_bio: [148545]`・`est_bio: true`<br>🏛 **本社所在 `ROUTE DE COLMAR 68230 TURCKHEIM`（`codeCommune 68338`・`48.083862, 7.295606`）・事業所 `date_creation 1992-01-01`**<br>🏛 **旧事業所 `34 RUE MAL JOFFRE 68124 WINTZENHEIM`（`35339713600014`）は **1992-01-01 閉鎖**（`etat F`）**<br>🏛 **`dirigeants`：**`HUMBRECHT, OLIVIER`（1963 年 3 月生・**`Gérant`**）1 名のみ**<br>🔴 **→ 蔵の散文「1992 年に Herrenweg へ新しい蔵を建てた」と登記の事業所移動（Wintzenheim 閉鎖 → Turckheim 開設、いずれも 1992-01-01）が**一致する**** |
| 🔴🔴 **サイト真正性ゲート（`D-2026-08-05-09`）—— **同一文書内で 2 つの RCS 番号が刷られている**** | ✅ 🔴 **CGV 冒頭 逐語：「**la EARL DOMAINE ZIND HUMBRECHT, au capital de 942 782.83 euros, immatriculée au **RCS de COLMAR sous le n° 435 580 477**, dont le siège social est 4, Route de Colmar à 68230 - TURCKHEIM**」<br>🏛 🔴🔴 **`435 580 477` を登記で引くと **`M CHAPOUTIER`（SIREN 435580477・Tain-l'Hermitage 26600・NAF 11.02B・TVA FR26435580477）** が返る。<br>**別生産者の SIREN である。****<br>✅ 🔴 **ところが**同じ CGV 頁の末尾ブロック**は逐語で「**DOMAINE ZIND HUMBRECHT, Exploitation agricole à responsabilité limitée au capital de 942 782.83 € **RCS de Colmar n° 353 397 136** TVA intracommunautaire n°**FR44353397136** 4 route de Colmar – 68230 TURCKHEIM**」<br>🏛 **→ 末尾ブロックは SIREN・TVA・住所の 3 つが登記と**完全一致**する。**ゲートは末尾ブロックで通過する**。**<br>🔴 **冒頭の `435 580 477` は雛形からの取り違えとして記録する。**生産者側の欠陥であり、THÉSEUS 側の欠陥ではない。**本書はこれ以上調査しない（ブリーフ 8）。** |
| 🏛 **RDAP による裏づけ** | 🏛 **`zindhumbrecht.fr`：`registration 2013-03-28` / `active` / registrar **Infomaniak Network SA** / **registrant `Zind Humbrecht`, `2 Rte de Colmar, Turckheim 68230, FR`**<br>🏛 **`zind-humbrecht.fr`：`registration 2004-04-14` / `active` / **registrant `EARL DOMAINE ZIND - HUMBRECHT`, `RTE DE COLMAR, Turckheim 68230`**（**登記名と逐字一致**）<br>⚠️ **同レコードの registrant email は `info@zind-**humbercht**.fr`（綴り誤り）。到達性は未検証**<br>🔴 **→ ドメイン所有者＝登記法人。真正性は RDAP 側でも独立に成立する** |
| 🔴🔴 **同名・関連の別法人（`CDX-43` チェック）—— **本件は強く発動する**** | 🏛 **NAF `01.21Z` で `humbrecht` を検索：**14 件**。うち **13 件が稼働中の別法人**：<br>🏛 `JEAN HUMBRECHT` `433444197` Gueberschwihr ／ `GILBERT HUMBRECHT` `428022214` Osenbach ／ `ANNE HUMBRECHT (DEYBACH)` `424487346` Riquewihr ／ `EARL HUMBRECHT TRAPP` `384427423` Gueberschwihr ／ `CHRISTINE GROSS (HUMBRECHT)` `378156798` Gueberschwihr ／ `SCEA MARCEL HUMBRECHT` `348798026` Gueberschwihr ／ `EARL GEORGES ET CLAUDE HUMBRECHT` `353457955` Gueberschwihr ／ **`EARL DOMAINE PAUL HUMBRECHT` `318023652` Pfaffenheim** ／ `EARL HUMBRECHT JEAN-BERNARD ET FILS` `812750180` Gueberschwihr ／ `LOUIS HUMBRECHT` `942992694` Riquewihr ／ `BERNARD HUMBRECHT` `303554281` Gueberschwihr（**`etat C`＝閉鎖**）ほか<br>🏛 **NAF `01.21Z` で `zind` を検索：**3 件**。本件のほか `SCEA KLINGER-ZIND` `423552694` Wintzenheim ／ `MARGUERITE KLINGER-ZIND (HAUSER)` `435049028` Wintzenheim<br>🔴🔴 **→ 分離は SIREN `353397136` ＋ コミューン `TURCKHEIM` で成立する。<br>**`Humbrecht` という姓だけでは絶対に生産者キーにならない。** Gueberschwihr だけで **7 軒**の別 Humbrecht がいる。**<br>🔴🔴 **実害の実例：**Demeter France 加盟者登録簿 993 件に `Humbrecht` は 2 件ヒットするが、それは
> `domaine-paul-humbrecht`（＝Pfaffenheim の `318023652`）と `domaine-humbrecht-1619` であって、**Zind-Humbrecht ではない**。<br>⚠️ 🔴 **`Domaine Humbrecht 1619` は特に危険 —— Zind-Humbrecht は自らを「**vignerons de père en fils depuis 1620**」と書く。
> **1619 と 1620、どちらも Gueberschwihr 起源の Humbrecht 家である。混同しやすい。**** |
| 🔴 **`Zind` は法人ではなく**姓であり、かつワイン名**** | 🏛 **登記に「Zind」単独の関連法人は**存在しない**（`01.21Z` の 3 件はいずれも Klinger-Zind か本件）<br>✅ **`Zind` は **Geneviève Zind**（Léonard Humbrecht の妻・Emile と Alice Zind の娘）の姓であり、蔵名の後半である**<br>✅ 🔴 **同時に `Zind` は**製品名**でもある —— `Zind 2023`（商品 874）は **Chardonnay / Auxerrois**、Clos Windsbuhl 産。<br>蔵の逐語：「**Le Chardonnay, uniquement réservé à l'AOP Crémant d'Alsace**」<br>→ 🔴 **Chardonnay は AOC Alsace の静止白に使えないため、この銘柄は **AOC Alsace ではない**。蔵はこれを別ブランド名で出している。<br>⚠️ **その法的呼称（Vin de France 等）を明記した一次資料は取得範囲に無い（→ §Open Questions）** |
| 🔴 **関連法人（土地保有会社）** | 🏛 **`GFA DU RANGEN` SIREN `390665974`・SIRET `39066597400015`・**`2 ROUTE DE COLMAR 68230 TURCKHEIM`**・NAF `68.20B`（不動産）・`date_creation 1993-02-01`・**稼働中**・TVA `FR90390665974`<br>🏛 **`dirigeants`：**`ZIND (HUMBRECHT), GENEVIEVE`（1939 年 11 月生）／`HUMBRECHT, JOSEPH AUGUSTE LEONARD`（1935 年 12 月生）／`HUMBRECHT, OLIVIER`（1963 年生・`Gérant et associé indéfiniment responsable`）**<br>🔴🔴 **→ この 1 レコードが蔵の家系を登記で裏づける：**Léonard Humbrecht × Geneviève Zind**。<br>**蔵名 `Zind-Humbrecht` は夫婦の姓の合成である**（Leclerc Briant と同型）。<br>⚠️ **GFA の対象は名称上 Rangen だが、保有区画の実測明細は登記からは取れない**<br>🔴 **これは「親会社」ではない。**本件に親会社は存在しない**（🏢 該当なし）** |
| 🏛 **Olivier Humbrecht の資格（生産者以外の機関が公表）** | 🏛 **Institute of Masters of Wine 会員登録：**`Olivier Humbrecht MW` / **`Became an MW 1989`** / `Based in France` / `Nationality French` /<br>`Current employer: Domaine Zind-Humbrecht` / `Work phone: +33 (0)389270205`（**蔵の公表電話番号と一致**）<br>逐語：「**Diplome d'ingenieur en Agriculture 1987. Diplome National d'Oenologie 1987. MW 1989. … Since March 1989 responsible for the Domaine Zind Humbrecht wines and vineyard in Turckheim, Alsace, France.**」<br>🏛 **同機関の 2012-03-27 記事：「**Olivier … qualified as a Master of Wine in 1989 … initiating biodynamic practices in **1997** (certified in **2002**)**」<br>**陽性対照**：同検索は `Jancis Robinson — Master of Wine` を正しく返す。到達成功<br>⚠️ 🔴 **「フランス人初の MW」という通説は **IMW も蔵も本書の取得範囲では述べていない**。本書は主張しない**<br>⚠️ 🔴 **蔵の自サイト（取得 40 頁）に `Master of Wine` は **0 件**。この肩書は**蔵の自称ではなく機関側の記録**である** |
| ⚠️ **住所の番地が 3 通り** | ✅ **蔵 contact 頁：`4 Rte de Colmar 68230 TURCKHEIM`** ／ ✅ **CGV 末尾：`4 route de Colmar`** ／ 🏛 **Ecocert 証明書：`HUMBRECHT Olivier BP 22 - 4 Route de Colmar 68230 Turckheim`**<br>🏛 **INSEE：`ROUTE DE COLMAR`（番地なし）** ／ 🏛 **RDAP `zindhumbrecht.fr`：`2 Rte de Colmar`** ／ 🏛 **`GFA DU RANGEN`：`2 ROUTE DE COLMAR`**<br>🔴 **→ `2` と `4` は**同一敷地の 2 法人**（GFA が `2`、EARL が `4`）と読むのが整合的。⚠️ ただし断定する一次資料は取得していない<br>⚠️ **Agence Bio は `RTE DE COLMAR`（番地なし）＋ **Hunawihr の 3 か所**（`ZI BIRGELSGAERTEN` / `48 RTE DE RIBEAUVILLE` / `36 RUE DU NORD`）を `Lieux d'activité` として持つ ——**Clos Windsbuhl の村である**** |
| 🔍 **canonical id** | 🔍 **2 件のみ。`domaine-zind-humbrecht-riesling-grand-cru-rangen-de-thann-clos-saint-urbain-2021` ／<br>`domaine-zind-humbrecht-pinot-gris-grand-cru-rangen-de-thann-clos-saint-urbain-2020`<br>いずれも `producer:domaine-zind-humbrecht` に紐づく（`resolved_bottles.json` で実測）。**OBP 行に対応するレコードは無い** |
| ⚠️ **ドメイン** | ✅ **本体 `www.zindhumbrecht.fr`（`zindhumbrecht.fr` と `zind-humbrecht.fr` はいずれも 30x で本体へ）**<br>⚠️ 🔴 **`zindhumbrecht.com` は **別物**。HTTP 200 だが本文は 114 B の `window.location.href="/lander"` のみ（**パーキング頁**）。<br>🏛 RDAP：`registration 2010-10-18` / registrar **Netistrar Limited**（Infomaniak ではない）/ registrant 非開示<br>📄 **Internet Archive では 2011〜2019 に **英語版ミラー**として実在した（`/clos-jebsal-of-turckheim/` 等・WordPress Avada テーマ）。<br>**現在は蔵の資産として稼働していない**<br>⚠️ **`www.zind-humbrecht.com` は DNS 解決不能（`curl (6)`）** |
| ⚠️ **サイトの技術的性格** | ⚠️ **PrestaShop。`sitemap.xml` 404。商品は `/fr/nos-vins-d-alsace-en-bio-dynamie/{id}-{slug}.html`。<br>**ID を変えれば slug は何でも 302 で正規 URL に飛ぶ**ため、ID 空間の走査で欠番を機械的に確定できる（§Important Cuvées で使用）<br>✅ **各商品に **`/{lang}/pdf/{slug}-{id}.pdf`** の公式 fiche が対応する。fiche は蔵の自ドメイン配信で `www.zindhumbrecht.fr` を刷る** |

---

## Overview

✅ **フランス・アルザス。本拠は **Turckheim**（Haut-Rhin 68230）の Route de Colmar、Herrenweg の畑の中。**

✅ **蔵の自己規定は 3 点に還元される —— ①**テロワールの表現**、②**ビオディナミ**、③**家族**。**

✅ **`/fr/page/1-domaine-zind-humbrecht` 逐語：「**Vignerons de père en fils depuis **1620**, la famille Humbrecht cultive la vigne
dans les grands terroirs alsaciens. Le Domaine ZIND HUMBRECHT fut créé en **1959** et aujourd'hui, prenant la suite de
**Léonard et Geneviève Humbrecht** en **1989**, **Olivier et Margaret Humbrecht** codirigent le Domaine depuis le début des
années 2000. Ils sont rejoints en **2019** par leur fils **Pierre-Emile**.**」**

✅ 🔴 **規模と生産（蔵の数値・逐語）：「**le domaine exploite **42 ha** de vigne**」「**l'équipe des **22 vignerons****」
「**Les rendements/ha moyens du domaine se situent entre **30 et 40 hl/ha** selon les millésimes. La production annuelle varie
entre **150.000 et 200.000 bouteilles** de vin (hors millésime de gel/grêle)**」**
⚠️ 🔴 **⚠️ 同じサイト内で `42 ha`（Le domaine 頁）と `40ha`（Les familles 頁「le vignoble couvre aujourd'hui une surface de 40ha
depuis le milieu des années 90」）が併存する。🏛 Biodyvin 証明書は 2024 年で **40,997 ha ＋ 転換 2,386 ha ＝ 43,38 ha** を計上する。
**3 つの数字は近いが一致しない**。本書は「**約 40〜43 ha**」とし、単一の数字を断定しない（`CDX-30` 型）。**

### ✅ 区画の内訳（蔵の逐語・ha つき。合計 35.65 ha）

| 種別 | 畑 | 村 | ha |
|---|---|---|---|
| 🏛 **Alsace Grand Cru** | **Rangen（Clos Saint Urbain）** | Thann | **5.5** |
| 🏛 **Alsace Grand Cru** | **Brand** | Turckheim | **3.0** |
| 🏛 **Alsace Grand Cru** | **Hengst** | Wintzenheim | **1.4** |
| 🏛 **Alsace Grand Cru** | **Wineck-Schlossberg** | Katzenthal | **1.0** |
| 🏛 **Alsace Grand Cru** | **Goldert** | Gueberschwihr | **0.9** |
| 🏛 **Alsace Grand Cru** | **Sommerberg** | Niedermorschwihr | **0.3** |
| ✅ **lieu-dit / clos（GC ではない）** | **Herrenweg** | Turckheim | **11.5** |
| ✅ **lieu-dit / clos** | **Clos Windsbuhl** | Hunawihr | **5.15** |
| ✅ **lieu-dit / clos** | **Heimbourg** | Turckheim | **4.0** |
| ✅ **lieu-dit / clos** | **Rotenberg** | Wintzenheim | **1.8** |
| ✅ 🔴 **lieu-dit / clos** | 🔴 **Clos Jebsal**（**本件**） | **Turckheim** | 🔴 **1.3** |
| ✅ **lieu-dit / clos** | **Clos Häuserer** | Wintzenheim | **1.2** |

🔴 **観察：**6 つの Grand Cru の合計は 12.1 ha、`terroirs` 側は 24.95 ha。**蔵の面積の約 3 分の 2 は Grand Cru ではない。**
`Clos Jebsal` はその中でも **最小級（1.3 ha）** である。**

---

## History

### ✅ 2 つの家の合併（`/fr/page/3-les-familles-zind-humbrecht` 逐語）

✅ **「**Le Domaine Zind Humbrecht fut créé en **1959** par la **fusion des exploitations viticoles des familles Humbrecht,
viticulteurs à Gueberschwihr et Zind, viticulteurs à Wintzenheim**. Avant cette date, les familles Zind et Humbrecht
produisaient et commercialisaient leurs vins en nom propre.**」**

✅ **「**Le mariage de **Léonard Humbrecht** avec **Geneviève Zind** (fille de Alice et Emile Zind) permis de réunir les deux
petites exploitations en 1959, date à laquelle une nouvelle cave fut construite à **Wintzenheim**.**」**

✅ **家系（蔵が 12 代を実名で列挙する）：`Sontag Humbrecht 1620–1682` → … → `Joseph Zénon Humbrecht 1906–2001` →
`Léonard Humbrecht 1935 × Geneviève Zind` → `Olivier Humbrecht 1963 × Margaret Black` → `Pierre Emile Humbrecht 1993`。**
✅ **`Emile Zind (1910-1983)` は Wintzenheim で **Hengst** と **Rotenberg**、隣村 Turckheim の **Herrenweg** を耕し、
**1947 年から自家瓶詰め（propriétaire-viticulteur manipulant）** を始めた、と蔵は書く。**
✅ **`Zénon Humbrecht (1906-2001)` は Gueberschwihr で **Goldert** を耕したが、**瓶詰めはせずアルザスのネゴスに全量売っていた**。**

### ✅ 畑の取得年（蔵の 2 頁が一致する）

| 年 | 畑 | 出典 |
|---|---|---|
| **1973** | Clos Häuserer（Wintzenheim） | ✅ Les familles |
| **1977** | **Clos Saint Urbain / Rangen de Thann** | ✅ Les familles ＋ ✅ 年表 |
| **1978** | Brand（Turckheim）／Hengst 追加／Heimbourg | ✅ 両頁 |
| 🔴 **1983** | 🔴 **Clos Jebsal 取得・植栽**（Heimbourg も） | ✅ 両頁 ＋ ✅ Clos Jebsal 頁 |
| **1987** | Clos Windsbuhl（Hunawihr） | ✅ 両頁 |
| **2010** | Sommerberg の区画 | ✅ 年表 |

### ✅ 🔴 蔵の技術年表（`/fr/page/4-l-evolution-du-domaine` 逐語・OBP 行に効く行を太字）

| 年 | 出来事 |
|---|---|
| **1959** | Wintzenheim で Domaine Zind Humbrecht 創設・新しいカーヴ |
| **1970** | 前濾過の放棄。瓶詰めまで澱の上で熟成 |
| **1975** | アルザス初の rogneuse（2001 に rognage 自体を放棄） |
| **1981** | 伝統的な木製 foudre への温度管理導入（**アルザス初**） |
| **1986** | 新しい vendangeoir。**全収穫を全房圧搾**（Bucher Grand Cru をスイスから輸入） |
| **1989** | 2 台目 Bucher。圧搾時間延長。仕立ての抜本変更 |
| **1992** | **Herrenweg に新しい chai。重力利用。清澄（collage）を全面放棄** |
| **1993** | **補糖（chaptalisation）を完全放棄** |
| 🔴 **1995** | 🔴 **`Mises en bouteille plus tardives des vins.`（瓶詰めをより遅らせる）—— **年表が 1995 について記す唯一の行**** |
| **1997** | **ビオディナミ栽培の最初の試験** |
| **1998** | 3 台目 Bucher・圧搾 12 時間超。**全ドメーヌのビオディナミ転換 1 年目（ECOCERT 認証）＋ BIODYVIN 加盟** |
| **1999** | 馬による耕起の復活 |
| **2000** | 転換 3 年目。全ドメーヌ ECOCERT 認証 |
| **2001** | rognage 放棄・新しい仕立て |
| 🔴 **2002** | 🔴 **`Indice de sucrosité`（1〜5、1 が最も辛口）を導入。**2001 年産のラベルから**表示開始** |
| **2002** | **ECOCERT による初の Biodyvin 検査／認証。Olivier は 2002 年から SIVCBD（Biodyvin）会長** |
| **2005** | 蔵の馬 NIKITA による耕起開始 |
| **2010** | Sommerberg の区画取得 |

🔴🔴 **この年表が OBP 行に与える 3 つの帰結：**
🔴 **① **1995 年産の時点で、ビオディナミも有機認証も存在しない**（最初の試験が 1997）。**
🔴 **② **1995 年産のラベルには `Indice de sucrosité` が刷られていない**（2001 年産から）。
→ **1995 のボトルからは、蔵の甘辛度コードを読み取ることができない。****
🔴 **③ 1993 年に補糖を全面放棄しているので、**1995 年産は既に補糖なし**である。
🏛 **なお SGN については補糖は**そもそも法的に禁止**である（下記 §Important Cuvées）。**

### ⚠️ 認証年をめぐる出典の食い違い（`CDX-30` 型・記録のみ）

| 出典 | 有機／ビオディナミ開始年 |
|---|---|
| ✅ 蔵『Les familles』 | 「**Le vignoble fut certifié bio Ecocert à partir de 1998**」＋「**le domaine rejoignit … Biodyvin la même année**」 |
| ✅ 蔵『L'évolution』 | 「**1997 – Premiers essais**」「**1998 – Première année de conversion … (certification ECOCERT) et adhésion à BIODYVIN**」 |
| ✅ 蔵『La bio-dynamie』 | 「**Le domaine fut converti à la culture bio-dynamique **entre 1997 et 1998**, suite à des expérimentations réalisées sur notre compost. … nous avons acheté **en 1996** un fumier issu d'une ferme en bio-dynamie**」 |
| ✅ 蔵『Le domaine』 | 「**la mise en place de la bio-dynamie en **1997****」 |
| 🏛 **Agence Bio** | **`dateEngagement: 1999-01-01`** |
| 🏛 **Biodyvin 名簿** | **`adhérent depuis 1998`** |
| 🏛 **IMW（2012 記事）** | 「**initiating biodynamic practices in 1997 (certified in 2002)**」 |

🔴 **→ 幅は **1996（堆肥購入）〜2002（Biodyvin 認証）**。**どの端を取っても 1995 より後**である。
本書はこの幅をそのまま提示し、単一の年を断定しない。**

---

## Location

| | |
|---|---|
| **Country** | ✅ 🏛 **France** |
| **Region** | ✅ 🏛 **Alsace**（Haut-Rhin 68） |
| **Village（本拠）** | ✅ 🏛 **Turckheim `68230`**（🏛 INSEE `codeCommune 68338`・`48.083862 / 7.295606`） |
| 🔴 **本件の畑：Clos Jebsal** | ✅ 🔴 **Turckheim の地籍 lieu-dit。**1.3 ha**。**Grand Cru Brand の真下**** |

### ✅ 🔴 Clos Jebsal —— 蔵の頁の逐語（本ドシエの中心資料）

✅ **「**Le Jebsal est un **lieu cadastré de 1.3ha** situé sur la commune de **Turckheim**. Longtemps divisé en multiples
petites parcelles appartenant à plusieurs vignerons, on ne retrouve de référence au Jebsal de Turckheim que sur
**un acte de vente de vin datant du 16ème siècle**.**」**
✅ **「**Situé sur un escarpement très raide, il a été malheureusement **abandonné en friches jusqu'en 1982**, date à laquelle
**Léonard Humbrecht** avait enfin réussi à **réunir toutes ces petites parcelles pour reconstituer le lieu-dit dans son
intégralité**.**」**
✅ 🔴 **「**Le cru fut **planté en 1983 entièrement en Pinot Gris** et **1987 fut le premier millésime commercialisé**.
**Le nom Jebsal désigne le lieu où l'on retrouve du Gypse**, constituant important de la géologie de ce cru.**」**
✅ **「**Le Clos Jebsal se situe sur une faille géologique de **marnes grises calcaires du Keuper (Trias/Secondaire), riche en
argiles et gypse**. **Juste en-dessous du Grand Cru Brand**, ce Clos de petite taille (1.3ha), oriente sa **pente très forte (50%)**
et ses nombreuses **terrasses vers le sud**. Le Clos Jebsal profite d'un **méso-climat très chaud et incroyablement précoce**,
tout en étant parfaitement protégé des vents du Nord par la montagne du Brand.**」**
✅ 🔴🔴 **「**il a été possible de constater au fil des années que ce terroir a une **réelle aptitude à développer la pourriture
noble**. **Chaque récolte depuis 1989 a été soit une Vendange Tardive, soit une Sélection de Grains Nobles.**
Le caractère moelleux/liquoreux des vins du Jebsal est une composante de ce terroir.**」**
✅ **「**Selon le climat en fin de saison, il possible que l'expression Sélection de Grains Nobles soit privilégiée, **surtout en
année de forte acidité**, alors que d'autres millésimes, plus rares comme **2012, 2004, 1992**, nous privilégions une vendange
intégrale en Vendange Tardive.**」**
✅ **「**Dans les années où le botrytis atteint une extrême concentration et les Grains Nobles dépassent le **seuil des 30°
potentiels**, ces vins portent la dénomination «**Trie Spéciale**», car ils se distinguent … par un **alcool acquis très faible
(souvent inférieur à 6%)** et une **grande quantité de sucres résiduels (plus de 300g/l)**.**」**
✅ 🔴 **「**Les vins du Jebsal sont **discrets dans la jeunesse**, souvent marqués par des **arômes de fumé et de pierre**.
L'expression fruitée, liée à la pourriture noble se développe au courant du vieillissement en bouteille.
**Un vieillissement minimum de 10 ans est souvent nécessaire** pour permettre à ce cru de s'exprimer pleinement.**」**

🔴🔴 **→ 「1989 年以降、毎年の収穫が VT か SGN のどちらかだった」という蔵自身の言明は、
**1995 年産に SGN が存在したことと矛盾しない**。むしろ整合する。**
🔴 **ただしこれは「1995 は SGN だった」ことの証明ではない。**蔵は 1995 について何も書いていない**（§Important Cuvées）。**

### 🏛 Agence Bio が返す活動地

🏛 **`RTE DE COLMAR 68230 TURCKHEIM`（`Siège social` ＋ `Lieux de vente`）に加え、**Hunawihr `68150` の 3 か所**
（`ZI BIRGELSGAERTEN` / `48 RTE DE RIBEAUVILLE` / `36 RUE DU NORD`）を `Lieux d'activité` として持つ。**
⚠️ 🔴 **登録簿は**畑のコミューヌを網羅列挙しない**。Thann / Wintzenheim / Gueberschwihr / Katzenthal / Niedermorschwihr は
現れない。**42 ha の所在を登録簿で照合することはできなかった。**

---

## Farming

### ✅ 蔵が自分で書いていること

✅ **「**L'expression du terroir, à travers les cépages caractéristiques de l'Alsace, est renforcée par la culture de la vigne
selon les **principes de la biodynamie**, ainsi qu'une vinification respectueuse du travail accompli dans le vignoble.**」**
✅ **「**Le respect de la vie du sol passe par la volonté de toute l'équipe des **22 vignerons** … à accomplir la plupart des
travaux **manuellement** … et à **réduire le poids des outils – voire l'utilisation de la traction animale** – ainsi que du
**compost produit sur le domaine**.**」**
✅ **蔵は `/fr/page/2-biodynamie` に **約 4,000 語の長文論考**（土壌・粘土・菌根・ミネラリティ）を掲げる。
逐語の要点：「**Les préparats **p500 (bouse de corne)** et **p501 (silice de corne)** vont agir respectivement sur le
développement racinaire profond et sur le métabolisme d'assimilation de la lumière**」「**nous utilisons la fameuse
préparation **MT (Maria Thun)****」「**grâce à l'expertise de **Claude Bourguignon** (microbiologiste des sols)**」**

### 🏛 公的登録簿による照合（**すべて陽性対照つき**）

| 登録簿 | 結果 | 陽性対照 |
|---|---|---|
| 🏛 **Agence Bio opendata** | ✅ **`id 50460` / `raisonSociale: EARL DOMAINE ZIND - HUMBRECHT` / `denominationcourante: DOMAINE ZIND-HUMBRECHT` / `numeroBio 148545` / 認証機関 **`Ecocert France` `FR-BIO-01`** / **`dateEngagement: 1999-01-01`** / `dateNotification: 2004-01-27` / `activites: [Production, Préparation]` / `Raisin de cuve` は `AB` `CS` `EAC` `C3` / ⚠️ **`mixite: "Non"`**（＝混合経営でない）/ `siteWebs[0] = https://www.zindhumbrecht.fr/fr/` を **`Site Officiel`** として持つ** | 🏛 **`?nom=trimbach` → 3 件を SIRET つきで返す（`MAISON F. E. TRIMBACH SA` ほか）。到達成功** |
| 🏛 **Ecocert 自社レジストリ** | ✅ **`certificat.ecocert.com/entreprise/6157ED1E-…` に `DOMAINE ZIND-HUMBRECHT` / `HUMBRECHT Olivier, BP 22 - 4 Route de Colmar 68230 TURCKHEIM` / 「**Certification Agriculture biologique Europe (EU) 2018/848**」/ 活動 `Agriculteur (production végétale), Fabricant & Transformateur`** | ✅ **URL は Agence Bio API が返した `certificats[0].url` そのもの。**自己申告経由ではなく第三者経由で到達している**** |
| 🏛 ✅ **Ecocert 証明書 実物**（蔵が自ドメインで配信・md5 `f1be2d20f226f8d4f4aa6e10d7bb1d0d`） | ✅ **`FR-BIO-01.250-0046209.2025.006` / `EARL DOMAINE ZIND-HUMBRECHT` / 規則 **(UE) 2018/848 第 35 条 1 項** / カテゴリに **`(f) Vin`** を含む / 発行 **2025-11-18**** | — |
| 🏛 **Biodyvin（SIVCBD）加盟者名簿** | ✅ 🔴 **`Domaine Zind-Humbrecht` / `Vignerons: Olivier, Pierre-Emile et Margaret HUMBRECHT` / `Alsace` / **`adhérent depuis 1998`**。名簿全 199 件のうちアルザスは 19 件** | 🏛 **同名簿はアルザス 19 件を返し、最古の加盟年 1995 から最新 2020 まで分布する。到達成功** |
| 🏛 ✅ **Biodyvin 証明書 実物**（蔵が自ドメインで配信・md5 `9d6367ca20c9d2543ac69c4ba4033e64`） | ✅ 🔴 **`ATTESTATION 2024` / 検査実施 **2024-10-23** / `EARL Domaine Zind-Humbrecht, 4 Rte de Colmar, 68230 Turckheim` / **`N° Adhérent Biodyvin : 10`** / **`40,997 ha en Bio-Dynamie`** ＋ 転換 3 年目 `1,160 ha` ＋ 転換 1 年目 `1,226 ha` / **「il l'autorise à utiliser pour sa **Récolte 2024** la marque BIODYVIN : **38,611 hectare(s)**」** / `ATTESTATION N° 2024/10` / 発行 2025-05-30 / 検査機関は **ECOCERT France SAS**** | — |
| 🏛 **Demeter France 加盟者登録簿** | 🔴 **`adherents-sitemap.xml` の **993 件を全件列挙**。**`zind` は 0 件**。`humbrecht` は 2 件あるが **`domaine-paul-humbrecht`** と **`domaine-humbrecht-1619`** ——**いずれも別法人**（§Identity `CDX-43`）<br>→ **Zind-Humbrecht は Demeter 会員ではない**** | 🏛 **同名簿はアルザスから `e-a-r-l-marcel-deiss` と `s-c-e-a-domaine-ostertag` を返す。到達成功** |
| ⚠️ **HVE** | ⚠️ **本書では照会していない（時間配分）。不在の証拠ではない** | — |

### 🔴🔴 `CDX-76` の当てはめ —— **認証は 1995 年ボトルに届かない**

🔴 **① **Biodyvin 証明書は「収穫年」を明示的に切っている** ——「**pour sa Récolte 2024**」。
**認証は収穫単位で与えられる**。最も古い Biodyvin 加盟は 1998 年、最初の Biodyvin 検査は 2002 年。**
🔴 **② 有機（Ecocert / FR-BIO-01）の `dateEngagement` は **1999-01-01**。**
🔴 **③ 蔵自身が「**Ce n'est qu'à partir de 2007 que la mention figure sur les bouteilles**」と書く。**
🔴🔴 **→ **1995 年産のボトルは、有機でもビオディナミでもない**。当時そもそも転換が始まっていない。
canonical の 2 レコードが持つタグ `Biodynamie` は 2020／2021 年産については正しいが、
**OBP の 1995 年産には決して適用してはならない。**（→ §Staff Notes Must-Not-Say）**
⚠️ **ただし「1995 年当時、化学的に無配慮だった」とも言えない。蔵は 1993 年に補糖を、1992 年に清澄を放棄している。
**「認証がない」と「粗放である」は別のことである。**本書は前者だけを主張する。**

---

## Winemaking

### ✅ 蔵が全キュヴェについて公表する技術欄（**本蔵の最大の資産**）

✅ 🔴 **商品頁と対応する fiche PDF は、次の欄を持つ ——
**`Mise en bouteille` / `Alcool acquis` / `Sucre résiduel` / `Acidité totale`（H2SO4 と酒石酸の両表記）/ `pH` /
`Rendement` / `Âge moyen des vignes` / `Cépage` / `Terroir` / **`Indice de sucrosité`** / `Millésime` / `Sol` / `Format` /
`Optimum de dégustation`**。**
✅ 🔴 **さらに `Description` と **日付つきの `Notes de dégustation`**（例：`06/2003 :` `10/2004 :`）——
**醸造家自身が、瓶詰め前後の複数時点で書いた試飲メモ**が同じ fiche に載る。これは業界でも稀な開示水準である。**
⚠️ 🔴 **一方 fiche は **appellation（AOC 名）を一切印字しない**。欄そのものが存在しない。
→ 🔴 **OBP 行の `_parts.appellation` が空であることは、**メニューの手抜きではなく、生産者自身の提示形式の反映**でもある。
蔵は「Terroir」と「Cépage」で製品を識別しており、AOC 名を前に出さない。**（→ §Canonical Conflict ③）

### ✅ 醸造の原則（蔵の逐語）

✅ **「**En vinification, l'obtention de raisins équilibrés, mûrs et concentrés permet d'**éviter l'utilisation de toute technique
visant à modifier l'harmonie initiale de chaque terroir**. Les fermentations sont **lentes** et les vins séjournent
**au moins 6 mois sur lies totales**. Les **mises en bouteilles sont réalisées 12 à 24 mois après les vendanges**.**」**
✅ **「**Léonard Humbrecht était **le premier vigneron en France à installer le contrôle de température dans des foudres
traditionnels en 1981**, à **presser toute la récolte en raisins entiers en 1986**, à **prolonger les fermentations sur une année**
… fin des années 80**」**
✅ **「**vinification sur lies en **foudre de chêne** avec **levures indigènes** jusqu'à la mise et **sans préfiltration**（1970 年〜）**」**
✅ **1992 年以降：「**de nombreuses pratiques de cave purent être définitivement abandonnées : **chaptalisation, collages**,…
au profit de l'utilisation de la **gravité**, de l'**allongement des durées de pressurage**, des **élevages sur lies totales
supérieurs à 8 mois** et surtout de l'**allongement des fermentations jusqu'à une année entière, voire plus**.**」**

### ✅ 🔴 `Indice de sucrosité` —— 蔵独自の甘辛度指標

✅ **「**2002 – Introduction des **indices d'expression de la sucrosité des vins**. **Échelle de 1 à 5 (1 étant le plus sec)**
présente sur les étiquettes de vin **à partir du millésime 2001**.**」**
✅ 🔴 **実測：辛口製品（`Zind 2023`）の fiche は `Indice de sucrosité : 1`、
`Pinot Gris Clos Jebsal 1996`（通常版）は `5`、**SGN 各年は数字ではなく `SGN` の語**が入る。**
🔴 **→ **1995 年産にはこのコードが存在しない**（2001 年産から）。**接客でボトルを裏返しても甘辛度コードは読めない。**

### ⚠️ 蔵が公表していないもの（取得 40 頁 ＋ fiche 5 件の範囲）

⚠️ **MLF の有無 **0 件** ／ SO2 の総量・添加時期 **0 件** ／ foudre の樹齢・容量・産地 **0 件**
（「foudre de chêne」の語はあるが数値なし）／ 生産本数のキュヴェ別内訳 **0 件**（蔵全体の 15〜20 万本のみ）／
**キュヴェごとの ha 配分は terroir 単位までしか出ない** ／ **輸入業者ごとの割当 0 件**。**

---

## Style

🔴 **蔵のスタイルを 1 語で言えば **「甘辛を隠さない」**。同じ畑・同じ品種で、辛口から SGN まで**別商品として並列に出す**。
`Clos Jebsal` は例外で、**常に甘口側にしか出ない**（1989 年以降 VT か SGN）。**

### ✅ Clos Jebsal のスタイル（蔵の言葉）

✅ **「**Les vins du Clos Jebsal sont **puissants, longs et riches**, toujours marqués par une **surmaturation liée à la présence
de pourriture noble**.**」**
✅ **「**Malgré une précocité remarquable … ce terroir a une réelle capacité à produire des vins ayant une **typicité de sol froids**.
Les marnes grises du Keuper assurent une **régularité en eau**, empêchant tout **stress hydrique** et conférant aux vins du Jebsal
une **belle acidité**.**」**
✅ 🔴 **「**Les vins du Jebsal sont **discrets dans la jeunesse**, souvent marqués par des arômes de **fumé et de pierre**.
… **Un vieillissement minimum de 10 ans est souvent nécessaire**.**」**
→ 🔴 **31 年目の 1995 は、蔵の言う「最低 10 年」を大きく超えている。**「若さゆえの寡黙」ではもはやない**段階である。**

### ✅ 近傍年の実測値（**1995 の代替として使ってはならない** —— §Staff Notes）

| 年 | 製品 | Mise en bouteille | Alcool acquis | Sucre résiduel | Acidité totale | pH | Rendement |
|---|---|---|---|---|---|---|---|
| ✅ **1996** | **Clos Jebsal SGN** | **En 1997** | **10 °** | **180 g/l** | **7.6 g/l H2SO4（11.6 g/l 酒石酸）** | **3.6** | **7 hl/ha** |
| ✅ **1996** | Clos Jebsal（通常・`Indice 5`） | En 1997 | 12.5 ° | 49.0 g/l | 5.7 g/l H2SO4 | 3.5 | 39 hl/ha |
| ✅ **1997** | **Clos Jebsal SGN** | **Septembre 1998** | **14.1 °** | **180 g/l** | **4.7 g/l H2SO4（7.2 g/l 酒石酸）** | **3.9** | **7 hl/ha** |
| ✅ **2003** | Clos Jebsal SGN | Septembre 2004 | 10.5 ° | 232 g/l | ⚠️ 記載なし | ⚠️ なし | 5 hl/ha |
| ✅ **2016** | Clos Jebsal SGN | August 2017 | 13.1 ° | 128.5 g/l | 4.8 g/l H2SO4 | 3.50 | 28 hl/ha |

🔴 **観察：SGN の収量は **5〜7 hl/ha**（法定上限 80 の 1 割以下）。残糖は **128〜232 g/l** と年により倍近く動き、
アルコールも **10〜14.1°** と動く。**「SGN だから何 g/l」とは言えない。**
🔴🔴 **したがって **1995 の数値を近傍年から推定することは、この蔵に関しては特に不当**である。
1996 と 1997 は隣り合う年なのに **acidité が 7.6 と 4.7、alcool が 10 と 14.1** —— まったく別の酒である。**

---

## Important Cuvées

### 🔍 OBP 行 1／1 —— `obp-beverage-2026-08:13736f1907`

| 項目 | 値 |
|---|---|
| 🔍 **印字** | `Zind-Humbrecht` ／ `'Clos Jebsal, Sélection de Grains Nobles,' Pinot Gris` ／ **1995** ／ $800 |
| 🔍 **`_parts`** | `label = "Clos Jebsal, Sélection de Grains Nobles"` ／ **`appellation = ""`（空）** ／ `appellation_display = "Pinot Gris"` ／ `varietal = "pinot gris"` |
| 🔍 **matcher 状態** | `producer_state: exact` → `producer:domaine-zind-humbrecht` ／ `match_state: unresolved` ／ `cuvee_state: unresolved` ／ `vintage_state: unresolved` ／ `confidence 0.0` |

#### ① 🔍 evidence の検証 —— **両方とも真である**

🔍 **evidence ①「正規化トークン集合一致: 'Zind-Humbrecht' ≡ 'Domaine Zind-Humbrecht'」→ **正しい**。
canonical の `producer` 欄は 2 件とも `Domaine Zind-Humbrecht`、OBP の印字は `Zind-Humbrecht`。
🏛 **さらに登記・Agence Bio・Ecocert・Biodyvin・RDAP の 5 経路がすべて同一法人 `SIREN 353397136` を指す。
**producer 解決は安全である。****
🔍 **evidence ②「'Domaine Zind-Humbrecht' の canonical キュヴェ 2 件に一致無し」→ **「2 件」も「一致無し」も正しい**。
canonical のキュヴェは `Riesling GC Rangen Clos Saint Urbain` と `Pinot Gris GC Rangen Clos Saint Urbain` の 2 つだけで、
**Clos Jebsal は存在しない**（canonical 全文で `jebsal` は 0 件）。**
🔴 **→ Dom Pérignon の逆型（canonical が 2 と言い実は 15 だった）**ではない**。これは**本物の欠落**である。
Laurent-Perrier 型の重複生成リスクも無い。**

#### ② 🏛🔴 このボトルが法的に名乗る appellation —— **Grand Cru ではない**

🏛 **INAO『ALSACE GRAND CRU』cahier des charges（104 頁・`file` で PDF 確認・**本文冒頭で
「CAHIER DES CHARGES DES APPELLATIONS D'ORIGINE CONTRÔLÉES « ALSACE GRAND CRU »」を実読**・
md5 `1d8d07f0c29fdbd1c6c87899f39c4818`）に列挙される 51 名称を全件抽出。**`JEBSAL` は 0 件**。**
🏛 **『ALSACE』cahier des charges 第 I 章 II-3° 逐語：「**Le nom de l'appellation d'origine contrôlée **peut être suivi du nom
d'un lieu-dit**, pour les vins répondant aux conditions de production fixées pour l'indication d'un lieu-dit dans le présent
cahier des charges.**」**
🏛 **同 II-5° 逐語：「**Le nom de l'appellation d'origine contrôlée **suivi ou non** d'une dénomination géographique complémentaire
**ou du nom d'un lieu dit** peut être complété par les **mentions «vendanges tardives» ou «sélection de grains nobles»** …
Ces mentions sont **complétées obligatoirement** par l'une des dénominations en usage suivante : Gewurztraminer, Muscat,
Muscat Ottonel, **Pinot gris**, Riesling.**」**
🏛 **同 XII-2°-d 逐語：「**Les vins susceptibles de bénéficier des mentions «vendanges tardives» et «sélection de grains nobles»
sont présentés **obligatoirement** : - **avec l'indication du millésime**, - et avec l'une des dénominations en usage suivante :
… **Pinot gris**, …**」**

🔴🔴 **→ 現行法では、このボトルの完全な法的呼称は
**AOC「Alsace」＋ lieu-dit 名 ＋ dénomination en usage「Pinot gris」＋ mention「Sélection de grains nobles」＋ 年号**である。
**Grand Cru ではない。**（→ ブリーフ問 1 の (a) が答え）**

⚠️ 🔴🔴 **ただし **1995 年産にはこの構造がまだ無かった**。
🏛 **現行『Alsace』cahier des charges は「**homologué par le **décret n° 2011-1373 du 25 octobre 2011****」であり、
**AOC Alsace に lieu-dit を法定表示として付す枠組み自体が 2011 年に導入された**（その後 2014 政令、2016 / 2019 / 2021 /
2023 / 2025 の各 arrêté で改正）。
→ 🔴 **1995 年のボトルにおける `Clos Jebsal` は、**法定の地理的表示ではなく、蔵が付けた畑名（銘柄名）**であったと考えるのが
規制文書と整合的である。**appellation 欄が空であることは、1995 年時点では**むしろ正確**なのである。**
🔒 **本書はこれ以上の法解釈を行わない。1995 年当時に施行されていた条文そのものは取得していない（→ §Open Questions 2）。**

#### ③ 🏛🔴 `Sélection de Grains Nobles` の法定定義（Pinot gris）

🏛 **『Alsace』cahier des charges VII-2°-b の表（**現行版 2025・md5 `ff005d81fc3affc730fcaa1c1456de50`**）：**

| 品種 | mention「vendanges tardives」 | mention「sélection de grains nobles」 |
|---|---|---|
| **gewurztraminer Rs ／ 🔴 `pinot gris G`** | **270 g/l 果汁**・TAV naturel **16 %** | 🔴 **306 g/l 果汁**・TAV naturel **18,2 %** |
| muscat（3 種）／ riesling B | 244 g/l・14,5 % | 276 g/l・16,4 % |

⚠️ **2012 年版（md5 `6eafb0dc634129bf3cad4f398d19b3ba`）では VT 257 / SGN 306 で、**TAV 欄が無い**。
→ **SGN の 306 g/l は 2012 年版と 2025 年版で同一**、VT の閾値は 257 → 270 に引き上げられている。**

🏛 **付随する義務（すべて逐語確認）：**
- 🏛 **手摘み必須** —「**Les vins susceptibles de bénéficier des mentions «vendanges tardives» et «sélection de grains nobles» sont issus de raisins **récoltés manuellement**.**」
- 🏛 **補糖の全面禁止** —「**Les vins susceptibles de bénéficier des mentions … **ne font l'objet d'aucun enrichissement**.**」
- 🏛 **生産意図の事前申告** —「**l'opérateur doit déposer … une **déclaration d'intention de production 8 jours au moins avant la récolte** … Cette déclaration précise … la **référence cadastrale** ; la superficie ; l'encépagement.**」
- 🏛 **熟成義務** —「**font l'objet d'un élevage **au moins jusqu'au 1er juin de la 2ème année qui suit celle de la récolte**.**」
- 🏛 **市販開始も同日以降**。🏛 **年号表示と品種表示が義務**。
- 🏛 **瓶は「Vin du Rhin」型に限定**（décret n° 55.673 / arrêté 13 mai 1959 / décret 19 mars 1963）。
- 🏛 **制度の由来** —「**Les mentions «vendanges tardives» et «sélection de grains nobles» ont été utilisées dans leur version germanique, **depuis plus de 2 siècles** en Alsace. Au début des années 1970 … Ils ont demandé la codification de leurs usages qui est devenue **effective le 1er mars 1984**.**」
  → 🔴 **1984 年の法定化は 1995 年産に**先行している**。したがって **1995 年産の `Sélection de Grains Nobles` は法定表示として有効**である。**

#### ④ 🔴🔴 したがって —— **これは 1 個のキュヴェ名ではない**（`CDX-73` の延長）

🔴 **`Clos Jebsal, Sélection de Grains Nobles` は、**
- 🔴 **`Clos Jebsal` ＝ **畑（Turckheim の地籍 lieu-dit、蔵が `Clos` を冠したもの）**
- 🔴 **`Sélection de Grains Nobles` ＝ **法定 mention（品種・年号・手摘み・306 g/l・無補糖・事前申告・18 か月熟成を伴う）**

🔴 **メニューの `,`（カンマ）は 2 つの異なる階層の境界であり、parser はそれを 1 個の `label` に融合した。**
🔴 **同時に `Pinot Gris` は `_parts.appellation_display` に落ちているが、実際には **appellation ではなく
dénomination en usage（＝法定表示の必須の随伴）** である。
→ 🔴 **`_parts` の 3 欄が 3 つとも役割を取り違えている**：
`label` に畑＋mention が融合、`appellation` が空、`appellation_display` に dénomination en usage。**
🔴 **`_parts.label` の 4 意味（`CDX-62`/`CDX-73`）でいえば、本行は **どれでもない第 5 の型** ——
「**overloaded**（1 欄に複数階層が詰め込まれている）」である。（→ §Canonical Conflict ②）**

#### ⑤ 🔴🔴 1995 年産の生産者資料 —— **存在しない。証明する。**

**蔵は**極めて深く遡及公表する**。だが**公表の底は 1996 年**である。5 経路で確認した：**

| # | 経路 | 実測 | 陽性対照 |
|---|---|---|---|
| 1 | ✅ **カタログ全件列挙** | **`/fr/3-nos-vins-d-alsace-en-bio-dynamie` を 20 頁ページングし、商品 730 件を一意に列挙。スラッグの年は 1996〜2024 の 29 通り、**`1995` は 0 件**** | **1996 だけで 29 件、1997 は 30 件、1998 は 32 件、1999 は 29 件を返す。到達成功** |
| 2 | ✅ **ナビゲーション** | **`Nos vins` のドロップダウンは `Millésime 2024` から **`Millésime 1996`** までを列挙して終わる。**1995 の項目が無い**** | 同メニューは 1996〜2024 を漏れなく持つ |
| 3 | ✅ **ファセット（蔵がカタログから機械生成）** | **「Laissez-vous guider」の `Millésime` ファセットは **29 値**、**1996〜2024 の連続**。**`1995` は無い**** | 同ファセットは `Terroir` に `Clos Jebsal` を、`Cépage` に `Pinot Gris` を正しく返す |
| 4 | ✅ **カテゴリ ID 空間の走査** | **年カテゴリの ID は …`30`=1999, `31`=1998, **`32` は 404（欠番）**, `33`=1997, `34`=1996。<br>**`/fr/32-*` は 404、`/fr/24-*` は `coffret-offres` へ 302**。**1995 のカテゴリは存在しない**** | 同走査で `37` は `coffrets-fetes-des-meres-des-peres` へ正しく 302 |
| 5 | ✅ **商品 ID 空間の走査（830–900、71 連続 ID）** | **1996 年群は `830`〜`856` に連続（`843`=Clos Jebsal 1996、**`854`=Clos Jebsal 1996 SGN**、`855`/`856`=1996 VT 2 本）、その次は **`857`〜`860` が 1999 年**、以降は 2023 年群。<br>**1996 と 1999 の間に 1995 の孤立商品は 1 件も無い**** | 走査は 71 ID 中 68 件で正規 URL への 302 を返した。経路は機能している |
| 6 | 📄 **Internet Archive CDX（全ドメイン・全履歴）** | **`zindhumbrecht.fr*` **6,141 行**（2014-04-08〜）／`zindhumbrecht.com*` **313 行**（2004-11-19〜）／`zind-humbrecht.com*` 3 行／`zind-humbrecht.fr*` 4 行 —— **計 6,461 行。URL 文字列に `1995` を含むものは 0 件**<br>アーカイブ済み fiche PDF 514 本の年別内訳は **1996 が 1 本、2000 以降が大半、1995 は 0 本**** | 同 CDX は `/en/pdf/eau-de-vie-de-vin-**1996**-10.pdf` を返す。**1996 は取れている**。到達成功 |

🔴🔴 **決定的な対照 —— 隣の年には**まさに同じ形の商品が実在する**：**
✅ **`/fr/nos-vins-d-alsace-en-bio-dynamie/854-pinot-gris-clos-jebsal-1996-selection-de-grains-nobles.html`（HTTP 200）**
✅ **`/fr/nos-vins-d-alsace-en-bio-dynamie/827-pinot-gris-clos-jebsal-1997-selection-de-grains-nobles.html`（HTTP 200）**
→ 🔴 **`Pinot Gris Clos Jebsal 199X - Sélection de Grains Nobles` は蔵の正式な商品名パターンであり、
**OBP の印字と一致する**。1996 と 1997 には完全な技術データと蔵の解説がある。**1995 だけが無い。****

🔴🔴 **→ ブリーフ問 3 の答え：**この蔵は遡及公表する。強く、深く、1996 年まで。だが 1995 年には届かない。**
**1995 年産 Clos Jebsal SGN について、生産者著作の資料は本セッションの全経路で 0 件である。**
🔒 **したがって本ドシエは、この 1 本について次を**書かない**：残糖・アルコール・酸度・pH・収量・瓶詰め時期・試飲メモ・
ラベル記載・当時の輸入業者。**近傍年（1996/1997）の数値で代用しない**（§Style の表は「近傍年」と明示してある）。
**批評家のノートで生産者の言葉を代替しない**（本書は批評家出典を一切使用していない）。**

#### ⑥ 🔍 canonical に対する判定

🔴 **`match_state: unresolved` は **正しい**。canonical にこのキュヴェは存在しない。
`confidence 0.0` も **正しい**。**この行は「誤って解決された危険な行」ではなく、「正しく未解決な行」である。**
🔴 **producer 側の `exact` も、5 つの公的経路で裏づけられた **本物の exact** である。**

---

## Staff Notes

### ✅ 3 秒で言えること

✅ **「アルザス、Turckheim の **ジンド・フンブレヒト**。**1959 年に 2 つの家（Humbrecht と Zind）が結婚で 1 つになってできた蔵**です。」**
✅ **「**クロ・ジェブサル**は蔵の畑で **1.3 ha しかありません**。**グラン・クリュ・ブランのすぐ真下**の、南向きの **50% の急斜面の段々畑**。」**
✅ **「`Jebsal` という名前は **石膏（Gypse）が出る場所**という意味だと蔵は書いています。土は **キーパー期の灰色泥灰土と石膏**。」**
✅ **「**貴腐が毎年必ず出る畑**で、**1989 年以降、収穫はすべて遅摘みか貴腐選果**。辛口は造られません。」**
✅ **「**Sélection de Grains Nobles** は蔵が付けた名前ではなく、**アルザスの法律用語**です。ピノ・グリの場合、
**果汁 1 L あたり糖分 306 g 以上**、**手摘み**、**補糖禁止**、**収穫の 8 日前までに当局へ申告**、**収穫翌々年の 6 月まで熟成**。」**
✅ **「1995 年産。**31 年経っています**。蔵は「ジェブサルは**最低 10 年の熟成が必要**」と書いていますから、
ようやく本領を発揮している段階です。」**

### ✅ 一歩踏み込むとき

✅ **「畑は 1982 年に **Léonard Humbrecht** が、**荒れ地になっていた小区画を全部買い集めて 1 枚に復元**しました。
**1983 年に全部ピノ・グリで植え直し、1987 年が最初の商業ヴィンテージ**です。
つまり **1995 年産は、植えてまだ 12 年の若木**から生まれています。」**
✅ **「現当主は **Olivier Humbrecht**。**1989 年に Master of Wine** を取得し、同じ年に蔵を継ぎました
（Institute of Masters of Wine の会員登録で確認）。**1995 年産は、彼が蔵を継いで 6 年目**の酒です。」**
✅ **「蔵は **1993 年に補糖を、1992 年に清澄を完全にやめて**います。**1995 年の年表に蔵が記しているのは
『瓶詰めをより遅らせた』の一行だけ**です。」**
✅ **「甘さの数値は分かりません。蔵が **甘辛度指数をラベルに刷り始めたのは 2001 年産から**なので、
**1995 年のボトルにはその表示がありません**。」**

### ⚠️ Must-Not-Say（**この 1 本について、言ってはならないこと**）

🔴 **① 「ビオディナミです」「有機です」と言ってはならない。**
> 蔵のビオディナミ最初の試験は **1997 年**、全面転換 1 年目が **1998 年**、Biodyvin 加盟が **1998 年**、
> Ecocert の `dateEngagement` が **1999-01-01**、Biodyvin の初回認証が **2002 年**。
> **すべて 1995 年より後**。蔵自身も「**表示がボトルに載るのは 2007 年産から**」と書いている。
> canonical の 2 レコードが持つタグ `Biodynamie` は **2020／2021 年産のもの**であって、この 1 本のものではない。
> 🔴 **言ってよいのは「**今日この蔵はビオディナミの名門ですが、この 1995 年はその転換の**前**の酒です**」。**

🔴 **② 「グラン・クリュです」と言ってはならない。**
> 🏛 INAO の 51 の Alsace Grand Cru に **`Jebsal` は無い**。蔵自身も `grands Crus`（Rangen / Brand / Hengst /
> Goldert / Sommerberg / Wineck-Schlossberg）と `terroirs`（Clos Jebsal ほか）を**書き分けている**。
> 🔴 **`Clos` が付いているからグラン・クリュ、ではない。** Clos Windsbuhl も Clos Häuserer も同じく GC ではない。

🔴 **③ 「Clos Jebsal というキュヴェです」と言い切ってはならない。**
> `Clos Jebsal` は**畑**、`Sélection de Grains Nobles` は**法定表示**。2 つの別の階層である。
> 同じ 1996 年に、蔵は **通常版（残糖 49 g/l）と SGN（残糖 180 g/l）を別商品として出している**。
> **「クロ・ジェブサル」だけでは酒を特定できない。**

🔴 **④ 残糖・アルコール・酸度・収量を数字で言ってはならない。**
> **1995 年産について蔵は何も公表していない**（全経路 0 件、上表 6 経路で証明）。
> 🔴 **1996 や 1997 の数字を「だいたいこのくらい」と流用してはならない** ——
> 隣り合うこの 2 年ですら **酸度 7.6 対 4.7、アルコール 10.0 対 14.1** と別物である。

🔴 **⑤ 「Zind-Humbrecht 家」「Humbrecht 家の畑」と一般化しない。**
> 🏛 NAF `01.21Z` の稼働中 Humbrecht は**アルザスに 13 軒**（うち Gueberschwihr だけで 7 軒）。
> **`Domaine Paul Humbrecht`（Pfaffenheim）も `Domaine Humbrecht 1619` も別の蔵**で、
> **後者は Demeter 会員だが Zind-Humbrecht は Demeter 会員ではない**。
> 🔴 **「フンブレヒト」だけで話を進めると、別の蔵の話にすり替わる。**

⚠️ **⑥ 「Trie Spéciale です」と言ってはならない。**
> 蔵は `Trie Spéciale` を **潜在アルコール 30° 超・残糖 300 g/l 超の年にだけ**付す別呼称としている。
> **1995 が該当したという資料は無い**。メニューも `Trie Spéciale` を印字していない。

⚠️ **⑦ 「アルザスで唯一の」「フランス人初の MW」など最上級を付けない。**
> 🏛 IMW の会員登録は `Became an MW 1989` としか書かず、**「初」とは書いていない**。
> 蔵の自サイト（取得 40 頁）に `Master of Wine` は **0 件**。

⚠️ **⑧ 「$800 は熟成が長いから」と説明しない。**
> 価格の根拠は本書の範囲外。🔴 **ただし言えるのは「**SGN の収量は 5〜7 hl/ha**（法定上限 80 hl/ha の 1 割以下）で、
> **1.3 ha の畑から採れる量は極端に少ない**」という**蔵が公表している事実**だけである。

### ⚠️ ペアリングと供出

⚠️ 🔴 **本書は canonical の `food_pairings`（フォアグラ／鶏のフリカッセ 等）を**この 1 本に転用しない** ——
それは **辛口の Rangen Pinot Gris 2020** のためのデータであり、**残糖 100 g/l 超の SGN のものではない**。
✅ **蔵が SGN について書いていることだけを使う：「**vins de très longue conservation … remarquable concentration …
grande persistance aromatique**」（🏛 INAO）／「**arômes de fumé et de pierre**、瓶熟で果実が開く」（✅ 蔵）。**
⚠️ **供出温度・グラスについて蔵の指定は取得範囲に **0 件**。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

### ① 🔴🔴 canonical に **Clos Jebsal 系のレコードが 1 件も無い**（真の欠落）

🔍 **canonical 928 レコード全文で `jebsal` **0 件**。`Domaine Zind-Humbrecht` のレコードは **Rangen de Thann Clos Saint Urbain の 2 件だけ**。**
🔴 **OBP が実際に売っている 1 本（`Clos Jebsal SGN 1995`）に対応するレコードが存在しない。**
🔴 **これは Dom Pérignon 型（canonical が過少申告していた）**ではなく**、Laurent-Perrier 型（重複生成の危険）**でもない**。
**単純な欠落**である。**
🔒 **本書は canonical に書き込まない。ここに記録するのみ。**

### ② 🔴🔴 `_parts` の 3 欄が役割を取り違えている（`CDX-73` の延長・**新型**）

🔴 **`label = "Clos Jebsal, Sélection de Grains Nobles"` は **畑名 ＋ 法定 mention の融合**。**
🔴 **`appellation = ""` は空だが、**1995 年時点では実は正確**（AOC Alsace への lieu-dit 導入は 2011 年の décret 2011-1373）。**
🔴 **`appellation_display = "Pinot Gris"` は appellation ではなく **dénomination en usage**（法定 mention の必須の随伴）。**
🔴 **→ `_parts.label` の 4 意味（`absent` / `unprinted` / `section_carried` / `unknown`）の**どれでもない**。
本行は **`overloaded`**（1 欄に 2 階層以上が詰め込まれている）型である。
**`CDX-73` が「`label` はキュヴェ同一性以上のものを運ぶ」と述べた現象の、最も鋭い実例。**

### ③ ⚠️ 生産者自身が appellation を公表していない

✅ **蔵の商品頁と fiche PDF は `Terroir` と `Cépage` と `Indice de sucrosité` を刷るが、**AOC 名の欄が無い**（5 fiche 実測）。**
⚠️ **→ appellation を canonical に入れる場合、**生産者一次資料からは取れない**。INAO 文書からの導出になる。
その旨を provenance に残すべきである（本書は導出を §Important Cuvées ② に明示した）。**

### ④ ⚠️ canonical の 2 レコードのタグ `Biodynamie` はヴィンテージ依存である

🔍 **`domaine-zind-humbrecht-…-2020` / `…-2021` の `tags` に `Biodynamie` がある。
🏛 **2020／2021 年産については正しい**（Biodyvin 認証は 2002 年から継続、2024 年証明書で確認）。**
🔴 **しかし `tags` は `cuvee` レベルの facts として `resolved_bottles.json` に格納されている（`provenance.tags = "cuvee"`）。
**cuvee レベルの `Biodynamie` は、そのキュヴェの 1995 年産にも継承されてしまう**。
`CDX-76` が「認証はキュヴェ単位で与えられ生産者単位で保存される」と述べた問題の、**ヴィンテージ軸版**である。**

### ⑤ ⚠️ 生産者サイトの CGV に別生産者の SIREN が刷られている

🔴 **CGV 冒頭が `RCS de COLMAR n° 435 580 477` と書くが、🏛 登記ではこれは **M CHAPOUTIER**（Tain-l'Hermitage）である。
同じ頁の末尾は正しく `353 397 136` / `FR44353397136` と書く。**
🔴 **生産者側の欠陥。THÉSEUS 側の欠陥ではない。真正性ゲートは末尾ブロックで通過する。本書はこれ以上調査しない。**

### ⑥ ⚠️ 面積が 3 通り

⚠️ **蔵『Le domaine』`42 ha` ／ 蔵『Les familles』`40 ha` ／ 🏛 Biodyvin 2024 証明書 `40,997 + 2,386 = 43,38 ha`。
canonical に面積を入れる場合、**単一の数字を断定できない**。**

### ⚠️ 衝突の別報告（ヒットではない）

🔍 **全文部分一致で拾われた偽陽性 2 件：
`domaines-schlumberger-gewurztraminer-cuvee-anne-selection-de-grains-nobles-2017`（別生産者の SGN）／
`cristal-rose-2013-magnum`（`terroir` 散文中の「vendanges tardives」＝**一般語としての「遅摘み」**であり
アルザスの法定表示ではない）。**いずれも本件とは無関係**。**

---

## Sources

### ✅ 生産者一次資料（`https://www.zindhumbrecht.fr`・すべて 2026-08-08 取得）

| URL | HTTP | 備考 |
|---|---|---|
| `/robots.txt` | 200 | 4,132 B・PrestaShop 生成。`Disallow` は検索／カート／内部のみ |
| `/sitemap.xml` ・`/1-sitemap.xml`・`/sitemap_index.xml`・`/fr/sitemap`・`/fr/plan-du-site` | **404** | **総頁数は測定不能** |
| `/fr/` | 200 | 96,919 B |
| `/fr/page/1-domaine-zind-humbrecht` | 200 | 42 ha・区画別 ha・22 vignerons・30-40 hl/ha・15-20 万本 |
| `/fr/page/2-biodynamie` | 200 | 約 4,000 語の論考。**転換「entre 1997 et 1998」** |
| `/fr/page/3-les-familles-zind-humbrecht` | 200 | **1959 年の合併・12 代の家系・畑取得年** |
| `/fr/page/4-l-evolution-du-domaine` | 200 | **技術年表（1959–2010）。1995 の行を含む** |
| `/fr/terroirs` | 200 | 12 テロワールの概説 |
| **`/fr/terroirs/5-clos-jebsal-turckheim`** | 200 | 🔴 **本ドシエの中心資料** |
| `/fr/contact` ・`/fr/visites-domaine`・`/fr/trouver-nos-vins` | 200 | 住所・電話・販売店一覧 |
| `/fr/content/3-conditions-generales-de-vente-vente-a-distance`（FR/EN） | 200 | **2 つの RCS 番号** |
| `/fr/content/2-donnees-personnelles` | 200 | サイト制作 `Agence 86`（SIREN 508582376・Colmar） |
| `/fr/34-millesime-1996`・`/fr/33-millesime-1997` | 200 | **最古の 2 年のカタログ** |
| `/fr/32-millesime-1995` ほか `/fr/32-*` | **404** | 🔴 **1995 のカテゴリは存在しない** |
| `/fr/3-nos-vins-d-alsace-en-bio-dynamie?page=1..20` | 200 | **商品 730 件を全件列挙** |
| `/fr/nos-vins-d-alsace-en-bio-dynamie/854-…-1996-selection-de-grains-nobles.html` | 200 | ✅ **Clos Jebsal 1996 SGN** |
| `/fr/nos-vins-d-alsace-en-bio-dynamie/827-…-1997-selection-de-grains-nobles.html` | 200 | ✅ **Clos Jebsal 1997 SGN** |
| `/fr/nos-vins-d-alsace-en-bio-dynamie/843-…-1996.html` | 200 | ✅ Clos Jebsal 1996 通常版（`Indice 5`） |
| `/fr/nos-vins-d-alsace-en-bio-dynamie/874-zind-2023.html` | 200 | ✅ `Zind` ブランド（Chardonnay/Auxerrois） |
| 商品 ID 走査 `/fr/nos-vins-d-alsace-en-bio-dynamie/{830..900}-x.html` | 302×68 / 404×3 | 🔴 **1996 群と 1999 群の間に 1995 は無い** |
| `/fr/pdf/pinot-gris-clos-jebsal-2003-selection-de-grains-nobles-559.pdf` | 200 | md5 `f0350c87d7c10ae4500ba0f50e689bd8` |
| `/en/pdf/pinot-gris-clos-jebsal-selection-de-grains-nobles-2016-365.pdf` | 200 | md5 `6d04b8394a2f329f83c31e3abed957f0` |
| `/en/pdf/pinot-gris-clos-jebsal-2001-selection-de-grains-nobles-623.pdf` | 200 | 373,423 B |
| **`/img/cms/2026/Certificat Biodyvin 2024.pdf`** | 200 | 🏛✅ md5 `9d6367ca20c9d2543ac69c4ba4033e64`・**`Récolte 2024`・adhérent n° 10** |
| **`/img/cms/Ecocert Certificat EU 24-04-2026.pdf`** | 200 | 🏛✅ md5 `f1be2d20f226f8d4f4aa6e10d7bb1d0d`・(UE) 2018/848 |

### 🏛 公的登録簿・規制一次資料（2026-08-08 取得）

| 出典 | URL / クエリ | 結果 |
|---|---|---|
| 🏛 **INAO『ALSACE』cdc（2012 PNO 版）** | `https://extranet.inao.gouv.fr/fichier/PNOCDCAlsace.pdf` | **PDF 25 頁・md5 `6eafb0dc634129bf3cad4f398d19b3ba`。`file` で PDF 確認 → 本文 3 行目で「CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « ALSACE » ou « VIN D'ALSACE »」を実読（`D-2026-08-08-03` 準拠）** |
| 🏛 **INAO『ALSACE』cdc（2025 PNO 版・最新）** | `https://extranet.inao.gouv.fr/fichier/pno-cdc-Alsace-cn250612.pdf` | **PDF 27 頁・md5 `ff005d81fc3affc730fcaa1c1456de50`。本文で AOC 名・「homologué par le décret n° 2011-1373 du 25 octobre 2011」ほか改正履歴を実読。SGN Pinot gris = 306 g/l ＋ TAV 18,2 %** |
| 🏛 **INAO『ALSACE GRAND CRU』cdc** | `https://extranet.inao.gouv.fr/fichier/pno-cdc-Alsacegrandcru-cn240911.pdf` | **PDF 104 頁・md5 `1d8d07f0c29fdbd1c6c87899f39c4818`。本文で「« ALSACE GRAND CRU »」を実読。51 名称を全件抽出 → `JEBSAL` 0 件、`BRAND`/`GOLDERT`/`HENGST`/`RANGEN`/`SOMMERBERG`/`WINECK-SCHLOSSBERG` 在** |
| 🏛 **INSEE / RNE** | `recherche-entreprises.api.gouv.fr/search?q=zind humbrecht` | 3 件（EARL・GFA DU RANGEN・無関係 1） |
| 🏛 **同（`CDX-43`）** | `?q=humbrecht&activite_principale=01.21Z` | **14 件**（13 稼働） |
| 🏛 **同（`CDX-43`）** | `?q=zind&activite_principale=01.21Z` | **3 件** |
| 🏛 **同（CGV の番号照合）** | `?q=435580477` | **`M CHAPOUTIER`** |
| 🏛 **Agence Bio opendata** | `opendata.agencebio.org/api/gouv/operateurs/?siret=35339713600022` | `numeroBio 148545`・`dateEngagement 1999-01-01` |
| 🏛 **同（陽性対照）** | `?nom=trimbach` | **3 件を SIRET つきで返す** |
| 🏛 **Ecocert 自社レジストリ** | `certificat.ecocert.com/entreprise/6157ED1E-A77F-4543-8DF4-2F2B7EFBE33D` | `DOMAINE ZIND-HUMBRECHT`（Agence Bio API が返した URL） |
| 🏛 **Biodyvin 加盟者名簿** | `biodyvin.com/fr/nos-adherents.html` | **199 件を表として全件パース。`Domaine Zind-Humbrecht / Alsace / 1998`。アルザス 19 件** |
| 🏛 **Demeter France 加盟者** | `demeter.fr/adherents-sitemap.xml` | **993 件。`zind` 0 件。`humbrecht` 2 件はいずれも別法人。陽性対照 `marcel-deiss` `domaine-ostertag` 在** |
| 🏛 **AFNIC RDAP** | `rdap.nic.fr/domain/zindhumbrecht.fr` ・`/zind-humbrecht.fr` | registrant が登記法人／登記住所と一致 |
| 🏛 **Verisign RDAP** | `rdap.verisign.com/com/v1/domain/zindhumbrecht.com` | 2010 年登録・Netistrar・現在パーキング |
| 🏛 **Institute of Masters of Wine** | `mastersofwine.org/olivier-humbrecht-mw` ・`/?s=Humbrecht` ・`/news/olivier-humbrecht-mw-receives-lifetime-achievement-award/` | `Became an MW 1989`。**陽性対照 `?s=Jancis` → `Jancis Robinson — Master of Wine`** |
| 📄 **Internet Archive CDX** | `web.archive.org/cdx/...url=<4 ドメイン>*` | **計 6,461 行。`1995` を含む URL 0 件** |

### 🔒 意図的に取得しなかった URL

| 対象 | 件数 | 理由 |
|---|---|---|
| 🔒 **販売店・輸入業者サイト** | **53 件**（`_sources/domaine-zind-humbrecht/IMPORTER_urls_not_ingested.txt` に隔離） | 🔴 **ブリーフ規則：輸入業者の宣伝文は事実を解決しない**（Moncuit / `CDX-27` / Hubert Lamy）。米国は `kobrandwineandspirits.com` だが**取得していない** |
| 🔒 **`/fr/recherche` ・`?controller=search`** | — | **`robots.txt` の `Disallow` を尊重**。代替経路（カタログ全件列挙）で同じ問いに答えた |
| 🔒 **TTB COLA** | 2 アクション | **CAPTCHA に遭遇したため経路を停止**（下記） |
| ⚠️ **INPI（商標）** | — | 時間配分により未照会。**不在の証拠ではない** |

### 🔒🔴 TTB COLA —— 実測ログ（**この run で自ら実行**）

| 対象 | 結果 |
|---|---|
| `https://www.ttb.gov/` | **HTTP 200**（対照） |
| `https://www.ttbonline.gov/` | **HTTP 301** |
| `https://www.ttbonline.gov/colasonline/publicSearchColasBasic.do` | 🔒 **HTTP 200・49,287 B だが本文は CAPTCHA（「This question is for testing whether you are a human visitor…」「What code is in the image?」・support ID `5964387807086337755`）** |
| `…/viewColaDetails.do?action=publicFormDisplay&ttbid=…` | 🔒 **HTTP 200・45,115 B・同じ CAPTCHA（support ID `5964387807093026506`）** |

🔒 **CAPTCHA の解決も回避も一切試みていない。両アクションとも同じチャレンジであったため、その時点で経路を停止した。**
🔴 **本書の COLA 記述は「**取得できなかった**」である。「**登録が無い**」ではない。**
⚠️ **なお 1995 年産は、仮に到達できてもラベル画像が得られる保証はない。COLA の承認とヴィンテージの乖離は
最大 11 年が実測されており（`D-2026-08-07-04`）、31 年前の輸入記録の網羅性は本書では検証していない。**

---

## Confidence

reached_70: YES
estimated_completeness: 86%
confidence: Medium-High

| レイヤー | 充足 | 根拠 |
|---|---|---|
| **Identity** | **95%** | 🏛 SIREN/SIRET/NAF/TVA/gérant、RDAP、Agence Bio、Ecocert、Biodyvin、IMW の 6 経路が一致。`CDX-43` を 17 法人の列挙で解決 |
| **Overview** | **90%** | ✅ 蔵の逐語。⚠️ 面積が 3 通りで断定不能 |
| **History** | **95%** | ✅ 蔵が 12 代の家系と 20 行の技術年表を公表。🏛 GFA DU RANGEN の役員で家系を登記側から裏づけ |
| **Location** | **95%** | ✅ Clos Jebsal 専用頁（地籍・面積・傾斜・地質・方位・歴史・貴腐）。🏛 GC 51 件との照合 |
| **Farming** | **90%** | 🏛 4 登録簿＋証明書 2 通、すべて陽性対照つき。🔴 1995 年への不到達を確定 |
| **Winemaking** | **75%** | ✅ 原則と年表は厚いが、⚠️ MLF・SO2・foudre 詳細は 0 件 |
| **Style** | **80%** | ✅ 蔵の Clos Jebsal 論。⚠️ 1995 の実測値は無い（あえて埋めない） |
| **Important Cuvées** | **85%** | 🔴 producer/畑/appellation/法定 mention はすべて一次資料で解決。**1995 の生産者資料は 6 経路で不在を証明**。⚠️ ラベル実物は未取得 |
| **Staff Notes** | **90%** | 8 項目の Must-Not-Say、すべて一次資料に紐づく |
| **Canonical Conflict** | **90%** | 6 件。うち `CDX-73` の**新型**（`overloaded`）を特定 |
| **Sources** | **95%** | 全 URL に HTTP・サイズ・md5・取得日 |

**判定の理由。** OBP 行が要求する 5 つの問い —— ①生産者は誰か ②Clos Jebsal は何か ③SGN は何か
④1995 の生産者データはあるか ⑤認証は届くか —— の**すべてに一次資料で答えている**。
④ だけが否定的な答えだが、それは**6 つの独立経路（カタログ全件列挙・ナビ・ファセット・カテゴリ ID・商品 ID・Archive CDX）
で陽性対照つきに証明された不在**であり、ブリーフの言う「**proved absence**」に該当する。
**減点は主に、1995 のラベル実物（COLA が CAPTCHA で不通）と、1995 年当時に施行されていた条文そのものを
取得していないこと**である。埋めるために近傍年で代用する誘惑が強い箇所だが、**代用していない**。

---

## Open Questions

1. ❓🔴 **1995 年産 Clos Jebsal は VT だったのか SGN だったのか、生産者側の記録は本当に存在しないのか。**
   OBP は SGN と印字する。蔵は「1989 年以降すべて VT か SGN」と書くが、**1995 について何も書かない**。
   → 未試行の経路：**蔵への直接照会**（`contact@zind-humbrecht.fr` / `visite@zind-humbrecht.fr`）、
   蔵が過去に配布した紙のヴィンテージ・レポート、CIVA（Conseil Interprofessionnel des Vins d'Alsace）の
   SGN 生産意図申告の年次集計。🔒 **本書は照会を行っていない。**

2. ❓🔴 **1995 年当時、`Clos Jebsal` はラベル上どう位置づけられていたのか。**
   現行 cdc は 2011 年の décret 2011-1373 に基づく。**1995 年に施行されていた条文（ordonnance 45-2675 の当時の版と、
   1984-03-01 に発効した VT/SGN の法定化文書）そのものは取得していない**。
   → 未試行：Légifrance の版管理された条文、EUR-Lex の当時の EC 規則。

3. ❓ **1995 年産のラベルには何が刷られているか。**
   `Indice de sucrosité` は無い（2001 年産から）。`bio`/`biodynamie` の表示も無い（2007 年産から）。
   では appellation はどう刷られていたか。🔒 **TTB COLA は CAPTCHA で不通。実物ラベルは未取得。**

4. ❓ **`Zind` 銘柄（Chardonnay/Auxerrois）の法的呼称は何か。**
   蔵は「Chardonnay は Crémant d'Alsace 専用」と書くので AOC Alsace ではないが、
   **Vin de France なのか IGP なのかを明記した一次資料は取得範囲に無い。**

5. ❓ **42 ha / 40 ha / 43,38 ha の差はどこから来るのか。** 借地・転換区画・果樹等の非ブドウ面積のいずれか。
   🏛 Biodyvin 証明書の内訳（`Bio-Dynamie 40,997` ＋ `転換 3 年目 1,160` ＋ `転換 1 年目 1,226`）が最も細かいが、
   蔵の 42 ha とも 40 ha とも一致しない。

6. ❓ **1995 年産の米国輸入業者は誰だったか。** 現行の米国販売店は Kobrand だが、
   🔒 **輸入業者 URL は隔離して取得していない**し、31 年前の輸入経路は本書では確定できない。

7. ❓ **`GFA DU RANGEN`（`390665974`）が実際に保有する区画。** 名称は Rangen を指すが、
   Clos Jebsal を含むかどうかは登記から読めない。→ DGFiP 地籍との突合が未実施。

8. ⚠️ **`CDX-45` は本件では不発だったが、CGV §11 の商標条項の射程は Akio 未決の論点に触れうる。**
   🔒 本書は法解釈を行わず、ラベル画像の再配布も行っていない。
