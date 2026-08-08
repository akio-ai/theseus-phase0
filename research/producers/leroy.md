# Leroy

> **Research Layer / status: `research_in_progress` / published: false / canonical 未昇格**
> 🔍 **canonical（`migration/out/export/db_wine_canonical.json`、実測 928 要素）に `Leroy` を名に含む `producer` は 4 つある —— `Domaine Leroy`（7 件）・`Maison Leroy`（1 件）・`Domaine d'Auvenay`（5 件）・`Rémi Leroy`（2 件、無関係のシャンパーニュ）。**
> 🔍 **canonical の `producer` 異なり数は実測 383。**⚠️ **intake の evidence テンプレートが刷る「canonical 384 生産者」は誤り（`CDX-69`）。本書は 384 を引用しない。**
> 本書は昇格前の研究記録であり、**canonical・`REGISTER.md`・`intake/`・`migration/`・`research/out/`・`research/store/`・`docs/state/` を一切書き換えていない。**
>
> 🔴 **ファイル名について（先に断る）**
> 🔴 **本書のスラッグは `leroy` であって `domaine-leroy` ではない。理由は §Identity で全面的に扱うが、要点だけ先に言う —— 「Leroy」という 1 語は、法人としても、瓶詰め主体としても、**単一の生産者を指していない**。オーケストレーターの指示により、調査結果としてタイトルの妥当性を報告はするが、ファイル名の変更は本エージェントでは行わない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者が現に公開している造り手署名層** → 🔴 **本件では 0 件である（§Identity）**
> `📄` **同一ドメイン（`domaine-leroy.com`）の旧公式サイトを Internet Archive から復元したもの。**🔴 **本書の造り手一次情報はすべてこの層である。`✅` とは混ぜない**
> `🏛` **公的登録・法令・認証機関**（INSEE/RNE `recherche-entreprises.api.gouv.fr` ／ INAO の AOC Fixin cahier des charges ／ Agence Bio opendata ／ Ecocert 公開証明 ／ HVE 公式 annuaire ／ AFNIC・Verisign RDAP）
> `🏢` **機関発行者**（BIVB＝Bureau Interprofessionnel des Vins de Bourgogne）
> `⚠️` 出典が食い違う／沈黙している／真正性が確認できない ／ `🔍` THÉSEUS 内部から機械的に導出 ／ `❓` 未解決 ／ `🖋` Akio 専用
>
> 更新: 2026-08-08 ／ 担当 OBP 行: **1 行**（`obp-beverage-2026-08:f92114c5cf` ＝ inventory index 543 ＝ source line 936）
>
> ---
>
> 🔴 **① 中心的な問い —— 「Leroy の Fixin 2009 はどの法人が瓶詰めしたか」は、**閉じた**。**
> 🔴 📄 **決め手は造り手自身の所有畑リストである。旧公式サイト `domaine-leroy.com` は、Domaine Leroy の所有畑を**面積付きで網羅列挙**していた。2005 年版（グラン・クリュ 9・プルミエ・クリュ 8・村名 8）と 2014 年版（同 9・8・村名 9＋ジェネリック 5）の**両方**を実読した。**
> 🔴 **どちらのリストにも Fixin は無い。Brochon も無い。**村名の内訳は Auxey-Duresses / Pommard×2 / Nuits-Saint-Georges×3 / Vosne-Romanée / Chambolle-Musigny / Gevrey-Chambertin だけである。**
> 🔴 **2005 と 2014 は 2009 年ヴィンテージを**前後から挟んでいる**。したがって「2009 年当時だけ Fixin を持っていた」という逃げ道も塞がれている。→ **Fixin 2009 は Domaine Leroy の瓶ではありえない。****
> 🔴 🏛 **残る候補は Maison Leroy（登記名 `LEROY S A`、SIREN `515520385`、Auxey-Duresses、NAF `46.34Z` ＝飲料卸）である。**📄 **旧公式サイト自身が `Les vins du Domaine LEROY sont distribués par LEROY S.A.` と書き、LEROY S.A. を「1919 年以降のブルゴーニュの偉大なワインを収めた livre de cave を持つ者」と説明している。ネゴシアンとして村名アペラシオンを扱う主体はこちらしかない。**
> 🔍 **canonical も独立に同じ答えを持っている —— `leroy-fixin-2009` の `producer` は `"Maison Leroy"` である。**
> ⚠️ **ただし完全な確定ではない。**未取得なのは**現物のラベル**（`mise en bouteille` 表記）と TTB COLA である（後述 ③）。**「Domaine Leroy ではない」は閉じたが、「Maison Leroy である」は**極めて強い推定**であって、瓶に刷られた文字での確認は取れていない。** → §Open Questions 1
>
> 🔴 **② matcher は「正しい答えが canonical にあるのに unresolved を返した」。これは matcher 側の欠陥である。**
> 🔍 **OBP 行の evidence は `正規化トークン集合一致: 'Leroy' ≡ 'Domaine Leroy'` → `'Domaine Leroy' の canonical キュヴェ 7 件に一致無し: 'fixin'` の 2 行で、`producer_state: exact` / `confidence: 0.0` / `match_state: unresolved`。**
> 🔍 **しかし `Maison Leroy` も同じ正規化規則で `Leroy` にトークン集合一致する（`Domaine` を落とすなら `Maison` も落ちる）。すなわち候補は 1 つではなく 2 つあり、matcher はそれを検出せずに片方を選び、`exact` と刷った。**
> 🔍 **選ばれなかった側に、アペラシオンとヴィンテージの両方で一致するレコード `leroy-fixin-2009`（`Maison Leroy` / `name: "Fixin"` / `vintage: "2009"`）が実在する。**
> → §Canonical Conflict「工学的所見（記録のみ。調査しない）」①。**本書は matcher を調査しない。CDX 番号も開かない。**
>
> 🔴 **③ 認証はヴィンテージの罠そのものである。2009 年のボトルに「オーガニック」を付けてよいかは、**どちらの法人の瓶かで正反対になる**。**
> 🏛 **`SCE DU DOMAINE LEROY`（SIREN `778269365` / numeroBio `148563`）: Ecocert France・`FR-BIO-01`・`datePremierEngagement 1995-03-15`。**→ 2009 年は認証期間内。
> 🏛 **`LEROY S A`（SIREN `515520385` / numeroBio `164185`）: Ecocert France・`datePremierEngagement 2012-12-07`。**🔴 **2009 年より 3 年あと。→ Maison Leroy 名義の 2009 年産に有機認証は付かない。**
> 🔴 **①で Fixin 2009 が Domaine Leroy でないと確定した以上、**このボトルを「オーガニック」「ビオディナミ」と紹介してはならない**。** → §Staff Notes ⚠️ ①
>
> 🔴 **④ この生産者は「沈黙している」のではなく「**サイトを畳んだ**」。そして今 `Leroy` を名乗って立っているサイトは、真正性が確認できない。**
> 🏛 **RDAP: `domaine-leroy.com` 登録 `2000-03-06`（Gandi）／ `domaineleroy.com` 登録 `2000-03-07`（Gandi）。**📄 **前者は 2005〜2023 年に実在の WordPress サイトを載せていた（CDX 3,000 行・distinct digest 921）。最後の 200 は `2023-08-28`、`2025-03-19` には既に 404。現在は OVH の `Site not installed`。**
> ⚠️ 🔴 **一方 `domaine-leroy.fr`（RDAP 登録 `2025-05-02`）と `maison-leroy.com`（同 `2024-05-18`、GoDaddy）は現に HTTP 200 を返し、Leroy を名乗る英仏 2 言語サイトを表示する。しかし —— `lovable-uploads/` 画像パス、`<meta name="twitter:site" content="@lovable_dev">`、**2 社で同一の Google Analytics ID `G-0YVWCL4LGE`**、同一 favicon UUID、同一 IP `185.158.133.1`、そして **mentions légales も SIREN 表記も皆無**。JS バンドル 2 本を全文走査したが 9 桁の SIREN は 1 つも出てこない。**
> ⚠️ **`D-2026-08-05-09` のサイト真正性チェックは**通っていない**。本書はこの 2 サイトを `✅` として一切引用しない。**⚠️ **「Leroy が新サイトを出した」とも「第三者の偽装である」とも断定しない。判定不能である。** → §Open Questions 2
>
> 🔴 **⑤ ただし予測（「機関が代弁するか」）の側は、はっきり負けている。**
> 🏢 **BIVB 公式 sitemap（`<loc>` 実測 4,194 件）に `leroy` は 2 件しか無く、2 件とも `Fiona Leroy`（Dezize-lès-Maranges の無関係な生産者）である。`auvenay` は 0 件。陽性対照 `fixin` は 11 件ヒットする（AOC 頁＋ Berthaut・Clos Saint-Louis・Gelin ら Fixin の生産者）。**
> 🏛 **HVE 公式 annuaire 25,330 行（latin-1 で明示デコード、陽性対照＝アクセント付き行 7,450 件）に、コート・ドールの Leroy / Auvenay は 1 件も無い。**
> 🔴 **すなわち Leroy を代弁する機関発信は事実上存在しない。本書を成立させたのは機関ではなく、**造り手自身の旧サイトが Internet Archive に残っていたこと**である。**
>
> ⚠️ **調査上の制約（先に開示する）**
> ⚠️ **① TTB COLA は本 run で challenge に遭遇した。停止した。**ラベル現物の文字列は取れていない。** → §Sources
> ⚠️ **② `_parts.label = null` の判定に、造り手のラベル画像は使えていない。節内 164 行の対照と AOC の表示規則で決めた（§Important Cuvées）。**
> ⚠️ **③ 2009 年産そのものの技術数値（収穫日・アルコール度・生産本数）はどこからも取れていない。近接ヴィンテージの値を代入していない。**
> ⚠️ **④ INAO の AOC Fixin cahier des charges で取得できたのは `Version n° 2.2 du 20/09/2010`（全国異議申立手続版）である。2009 年収穫はこれより前の規定下にある。数値をそのまま 2009 年に当てていない（§Location）。**

---

## Identity

🔴 **本節が本ドシエの本体である。「Leroy」は 1 つの生産者名ではない。**

### 🏛 法人 —— 登記で 5 つに分かれる

🏛 `recherche-entreprises.api.gouv.fr` を実行して確定した（すべて 2026-08-08 取得、`date_mise_a_jour` は同日）。

| # | 🏛 SIREN | 登記名 | 法形態 / NAF | 所在 | 状態 |
|---|---|---|---|---|---|
| ① | 🔴 **778269365** | 🔴 **SCE DU DOMAINE LEROY** | **6599（SCE）／ `01.21Z` ブドウ栽培** | **15 RUE DE LA FONTAINE 21700 VOSNE-ROMANÉE** | **A（活動中）** |
| ② | 🔴 **515520385** | 🔴 **LEROY S A** | **5599（SA・取締役会）／ `46.34Z` 飲料卸** | **AUXEY-DURESSES 21190** | **A** |
| ③ | **427469135** | **SCI DOMAINE LEROY** | **6540（SCI）／ `68.20A` 不動産賃貸** | **15 RUE DE LA FONTAINE 21700 VOSNE-ROMANÉE** | **A** |
| ④ | **778252445** | **SCE DU DOMAINE D'AUVENAY** | **6597／ `01.21Z`** | **SAINT-ROMAIN 21190** | **A** |
| ⑤ | **819782574** | **DOMAINE D'AUVENAY**（SAS） | **5710／ `46.34Z`** | **AUVENAY SAINT ROMAIN 21190 MEURSAULT** | **A** |
| ⑥ | **840794895** | **FONDS DE DOTATION MARCEL ET LALOU BIZE LEROY - DIT FREDDY** | **9300／ `94.99Z`** | **DOMAINE D'AUVENAY 21190 SAINT-ROMAIN** | **A・`est_ess: true`** |

🔴 **①と②の対比が、本件のすべてである:**

| | ① SCE DU DOMAINE LEROY | ② LEROY S A |
|---|---|---|
| 🏛 **NAF** | 🔴 **`01.21Z`（ブドウ栽培）** | 🔴 **`46.34Z`（飲料卸）** |
| 🏛 **INSEE `date_creation`** | **1947-12-31** | **1955-01-01** |
| 🏛 **`nombre_etablissements`** | 🔴 **1（開設 1）** | 🔴 **7（開設 5）** |
| 🏛 **`tranche_effectif_salarie`** | **03（2023 年基準）** | **11（2023 年基準）** |
| 🏛 **`categorie_entreprise`** | **—** | **ETI** |
| 🏛 **`finances`** | **非公表** | **2024: `ca 22 079 235` / `resultat_net 3 392 259`** |
| 🏛 **Agence Bio `numeroBio`** | **148563** | **164185** |
| 🏛 **`datePremierEngagement`** | 🔴 **1995-03-15** | 🔴 **2012-12-07** |
| 🏛 **Ecocert 公開証明の「活動」欄** | 🔴 **`Agriculteur (production végétale), Fabricant & Transformateur`** | 🔴 **`Fabricant & Transformateur, Grossiste spécialisé`**（`Agriculteur` が無い） |
| 🏛 **Agence Bio `productions`** | **`01.21.12 Raisin de cuve` ＋ `11.02 Vins de raisin`** | 🔴 **`11.02 Vins de raisin` のみ**（ブドウが無い） |
| 🏛 **`annuaireActivites`** | **Viticulture** | 🔴 **Commerce de gros - Boissons distillées** |

🔴 **認証機関（Ecocert）と有機登録（Agence Bio）は、①を「農業者」、②を「専門卸」として別々に分類している。①は自分のブドウしか持たず、②はブドウを持たない。これは商業的な自称ではなく、**第三者認証の分類**である。**

### 🏛 役員の連鎖 —— 「同一人物が全部を代表している」が「同一法人ではない」

🏛 **`BIZE (LEROY) MARCELLE MARIE-ELISE`（生年月 `1932-03`）が、次のすべてに現れる:**

| 法人 | 🏛 `qualite` |
|---|---|
| **② LEROY S A** | **`Président du conseil d'administration`** |
| **① SCE DU DOMAINE LEROY** | **`Personne ayant le pouvoir d'engager à titre habituel la société`** |
| **③ SCI DOMAINE LEROY** | **同上** |
| **⑤ DOMAINE D'AUVENAY（SAS）** | **`Président de SAS`** |
| **④ SCE DU DOMAINE D'AUVENAY** | **`Personne ayant le pouvoir d'engager…`** |
| 🔴 **DOMAINE DE LA ROMANÉE-CONTI（SIREN `778269407`）** | 🔴 **`Associé indéfiniment responsable`** |

🏛 **`DESPREZ GILLES DOMINIQUE`（`1971`）は ①③の `Gérant`、②の `Administrateur`、④の `Associé indéfiniment responsable`。**
🏛 **`FENAL-BIZE (BIZE) PERRINE ELISABETH SIMONE`（`1963-02`）は ④の `Associé indéfiniment responsable`、かつ 🔴 **DRC の `Gérant et associé indéfiniment responsable`**。**

🔴 🏛 **② の `dirigeants` に `TAKASHIMAYA (FRANCE) S A`（SIREN `777348780`、`Administrateur`）が法人役員として載っている。**
🏛 **`TAKASHIMAYA FRANCE SA`: NAF `46.90Z`、`date_creation 1973-01-01`、siège `3 RUE DE CASTELLANE 75008 PARIS`、ETI、`finances 2024: ca 12 582 497`。**
📄 **造り手自身の説明と一致する:** 📄 `Takashimaya, propriétaire de grands magasins de luxe au Japon, distributeur des vins de la Maison Leroy depuis 1972 au Japon, entre dans le capital de la Maison Leroy en 1988 à hauteur de 1/3. Il facilite ainsi l'acquisition des vignes du Domaine Leroy.`
🔴 **すなわち「高島屋が 1988 年に 1/3 出資した」という造り手の自称は、38 年後の公的登記に**法人役員として現に残っている**。2 層が独立に一致した数少ない事例である。**

⚠️ 🔴 **ここから先は言えない —— フランスの登記は株主・議決権比率を公表しない。**
⚠️ **上表が確立するのは代表権・無限責任社員としての地位だけである。「1/3」は 📄 造り手の自称であって 🏛 登記事実ではない。Bollinger・Rieussec の先例に従い、持分は推定しない。**
⚠️ 🔴 **DRC についても同じである。🏛 登記は Bize (Leroy) Marcelle が DRC の `associé indéfiniment responsable` であることを示すが、**「半分」という比率は示さない**。比率は 📄 造り手の自称（`Jacques CHAMBON […] lui vend en 1942 ses parts, soit la moitié du Domaine de la Romanée-Conti dont la famille Leroy est toujours propriétaire`）である。**

### 🔴 ドメイン —— 「畳んだサイト」と「真正性不明のサイト」

| ドメイン | 🏛 RDAP 登録日 | 現況 | 判定 |
|---|---|---|---|
| 🔴 **`domaine-leroy.com`** | 🏛 **2000-03-06（Gandi SAS）** | **OVH `Site not installed`（HTTP 404）** | 📄 **旧公式サイトの本体。2005〜2023 年に実在** |
| **`domaineleroy.com`** | 🏛 **2000-03-07（Gandi SAS）** | **`www.domaine-leroy.com` へ転送 → 404** | 📄 **同一保有者と見られる。2001〜2010 年代に稼働** |
| ⚠️ 🔴 **`domaine-leroy.fr`** | 🏛 🔴 **2025-05-02** | **HTTP 200・Lovable 製 SPA** | ⚠️ **真正性未確認。`✅` としない** |
| ⚠️ 🔴 **`maison-leroy.com`** | 🏛 🔴 **2024-05-18（GoDaddy）** | **HTTP 200・Lovable 製 SPA** | ⚠️ **同上** |
| **`maison-leroy.fr`** | 🏛 **2020-06-03** | **接続不可（`http=000`）** | ⚠️ **稼働していない** |
| ❌ **`leroy.fr`** | 🏛 **2007-07-30・registrant `ANO00-FRNIC`（匿名）** | — | ❌ **本件との結び付きを示す証拠なし** |

🔴 **旧サイトが本物である根拠（`D-2026-08-05-09`）:** 📄 **アーカイブされた 2014 年版フッターの連絡先が `LEROY S.A. Rue du pont Boillot, 21 190 …, France T : +33 (3) 80 21 21 10 — F : +33 (3) 80 21 63 81` であり、この `Rue du Pont Boillot` は 🏛 Agence Bio が ② LEROY S A の `Lieux d'activité` として登録する住所（`Rue du Pont Boillot, 21190 AUXEY DURESSES`）と一致する。**
⚠️ **ただし旧サイトのフッターは市名を `21 190 Meursault` と刷っており、🏛 登録の `21190 AUXEY-DURESSES` と食い違う。郵便番号 21190 は両コミューンを含む。どちらかに丸めない。**

🔴 **新サイト 2 本を `✅` にしない根拠:** ⚠️ **① 26 年保有の Gandi ドメイン 2 本が空のまま放置され、別レジストラの新規ドメインでサイトが立っている。② 法人が別（Domaine Leroy と Maison Leroy）なのに GA 計測 ID・favicon・IP・`<meta name="description">` 文言が完全に同一。③ フランス法が求める mentions légales が無く、JS バンドル 502,952 B / 407,803 B を全文走査しても SIREN が 1 つも無い。④ `@lovable_dev` の twitter カードが除去されずに残っている。**
⚠️ **これらは「第三者製」を強く示唆するが、「Leroy 自身が外注した可能性」を排除するものではない（実際、両サイトの内容には Domaine Leroy の区画面積など旧公式サイト由来と思われる正確な数値が含まれる）。**判定不能として扱う。** → §Open Questions 2

### ⚠️ 🔴 同名・近名の別事業者（`CDX-43`）—— **`Leroy` はフランスで最も多い姓の 1 つである**

🏛 **企業登録を `leroy` で NAF `01.21Z`（ブドウ栽培）に絞って引くと `total_results: 10000`（API 上限に張り付く）。`domaine leroy` で 82、`maison leroy` で 195。**

| 🏛 SIREN | 名称 | 所在 | 判定 |
|---|---|---|---|
| 🔴 **924905227** | 🔴 **DOMAINE FIONA LEROY** | **71150 PARIS-L'HOPITAL** | 🔴 **無関係のブルゴーニュ生産者。**🏢 **BIVB の生産者ディレクトリに載っているのは**この Leroy だけ**である** |
| ❌ **388670762 / SCEA LEROY-DOMAINE DU BOURNEAU** | **LEROY-DOMAINE DU BOURNEAU** | **49700 CIZAY-LA-MADELEINE（アンジュー）** | ❌ **ロワールの別生産者。HVE 認証 `16/03/2024`** |
| ❌ **—** | **SAS CHAMPAGNE DUVAL LEROY** | **51130 VERTUS** | ❌ **シャンパーニュ。HVE `16/01/2024`** |
| ❌ **—** | **SARL VIGNOBLE CORBON LEROY** | **51700 VERNEUIL** | ❌ **シャンパーニュ。HVE `04/01/2024`** |
| ❌ **—** | **SAS CHÂTEAU LEROY BEAUVAL** | **33450 SAINT-SULPICE-ET-CAMEYRAC** | ❌ **ボルドー。HVE `12/12/2024`** |
| ❌ **—** | **EI LEROY AGNÈS / EI LEROY CATHERINE / EI LEROY HUGO** | **51260・51120 MARNE** | ❌ **マルヌ県のブドウ栽培者。HVE 各 2023–2024** |
| ⚠️ **992693697 ほか** | **MAISON LEROY**（21460 EPOISSES）／ **MAISON LEROY**（45190 BEAUGENCY）ほか | — | ⚠️ **`Maison Leroy` という商号自体が他県に複数実在する** |

🔍 **canonical 側の近名:** 🔴 **`Rémi Leroy`（`remi-leroy-reserve-blanc-de-noirs-nv` / `remi-leroy-blanc-de-noirs-2020`、2 件）はオーブ県コート・デ・バールのシャンパーニュ生産者であり、本件と無関係。**
🔍 **ただし matcher の正規化では `Rémi Leroy` → `{remi, leroy}` となり `{leroy}` と集合一致しないため、本件では衝突していない。**⚠️ **「Leroy」とだけ書かれた別の行が将来来た場合、この 3 者（Domaine / Maison / Rémi）が同時に候補になる。**

### 🔍 THÉSEUS 内部の対応

| | |
|---|---|
| **OBP 印字** | 🔍 **`producer_heading: "Leroy"` ／ `producer_or_brand: "Leroy"` ／ `product_name: ""`（空文字列）／ `classification_text: "Fixin"` ／ `vintage_text: "2009"` ／ `ignored_trailing_numeric: "1600"` ／ `layout: "producer_heading"` ／ `flags: []`** |
| **原文行** | 🔍 **`"2009\t\tFixin\t\t\t\t\t\t\t\t\t1600"`**（inventory index 543・`beverage_menu_bottles.doc` p.12） |
| **canonical id** | 🔍 🔴 **`leroy-fixin-2009`（`producer: "Maison Leroy"`）が実在する。しかし matcher はこれを見ていない** |
| **`Domaine Leroy` の canonical** | 🔍 **7 件、すべてグラン・クリュ、すべて `vintage: "—"`**（`leroy-musigny` / `leroy-chambertin` / `leroy-richebourg` / `leroy-rsv` / `leroy-bonnes-mares` / `leroy-mazis-chambertin` / `leroy-latricieres`） |
| **`Domaine d'Auvenay` の canonical** | 🔍 **5 件、すべてグラン・クリュ、すべて `vintage: "—"`**（`auvenay-batard` / `auvenay-chevalier` / `auvenay-criots-batard` / `auvenay-mazis` / `auvenay-bonnes-mares`） |
| **store 層 shell** | 🔍 🔴 **0 件。**`research/store/t-01/shells.json`（1,047 件 = producer 120 / product 442 / release 485）が参照する source line は実測 620 種で、**936 は含まれない**（近傍の 925・926・929・933・941 は存在する） |
| **matcher 側** | 🔍 **`research/out/t-01/mapping.json` の当該行は `{"source_line_no": 936, "original_raw_line": "...", "resolved_to": "review_item"}` のみ。`canonical` キー自体を持たない** |

🔴 **すなわち THÉSEUS 内での本件の形は、Batch 21 の Rieussec 型（absent everywhere）でも William Fèvre 型（matcher にだけ id）でもない。**canonical には正解が在るのに、matcher が別の生産者を見て、store 層には行が届かなかった** という第 3 の形である。**

---

## Overview

📄 **Leroy は、ブルゴーニュの Auxey-Duresses に 1868 年に興ったネゴシアン（Maison Leroy ／ 登記名 `LEROY S A`）と、1988 年の買収によって成立した自社畑のドメーヌ（Domaine Leroy ／ 登記名 `SCE DU DOMAINE LEROY`、本拠 Vosne-Romanée）という、**別法人の 2 つの事業**を核とする一族の集合体である。これに Lalou Bize-Leroy 個人のドメーヌである Domaine d'Auvenay（Saint-Romain / Meursault）が加わり、さらに一族は 1942 年以来 Domaine de la Romanée-Conti の共同所有者でもある。**

🏛 **法人としては 6 つに分かれ、NAF コードは栽培（`01.21Z`）と卸（`46.34Z`）にきれいに割れる。有機認証もそれぞれ別に取得されており、開始日は 17 年離れている（Domaine 1995 / Maison 2012）。**

📄 **造り手が自ら要点として書いていたもの（旧公式サイト）:**

- 📄 **`Le Domaine LEROY est propriétaire de : 9 grands crus […] de 8 premiers crus […] et d'appellations village`**（2005 年版）
- 📄 **`Les vignes du Domaine LEROY sont cultivées en Bio-dynamie depuis 1989.`**（2005 年版）
- 📄 **`Dès septembre 1988, elles sont toutes cultivées et soignées en biodynamie.`**（2014 年版）⚠️ **1989 と 1988 で食い違う**
- 📄 **`CONTRÔLE ET CERTIFICATION ECOCERT`**
- 📄 **`Les vins du Domaine LEROY sont distribués par LEROY S.A. gardien des grands millésimes qui propose dans son livre de cave une sélection des plus grands vins de Bourgogne depuis les 1919.`**
- 📄 **`Ainsi Leroy devient-il propriétaire de 21 hectares 99 ares 66 centiares.`**（1988–89 の買収後）

🔴 **THÉSEUS における状態:** 🔍 **canonical は Leroy 一族を 3 つの `producer` に分けて 13 件持つ（Domaine Leroy 7・Domaine d'Auvenay 5・Maison Leroy 1）。うち **ヴィンテージを持つのは `leroy-fixin-2009` の 1 件だけ** である。残り 12 件は `vintage: "—"` の「銘柄カード」であり、実在の在庫行に対応していない。**

---

## History

⚠️ **本節の一次資料は 📄 旧公式サイトの `La Maison Leroy — L'histoire de la Maison` および `Le Domaine Leroy — Les acquisitions du Domaine` のみである。第三者の歴史記述は採用していない。**

- 📄 **1851 年 —— `François LEROY est vigneron, propriétaire de vignes à Auxey-Duresses — où il demeure — à Meursault, à Pommard, au Chambertin, au Musigny, au Clos Vougeot et au Richebourg. Il vend ses vins par l'intermédiaire du Comptoir des Propriétaires de la Côte-d'Or, 18-20 rue des Tonneliers à Beaune, en témoigne un document/tarif daté "Beaune 15 décembre 1851", où sont cotés ses Richebourg et ses Musigny.`**
- 🔴 📄 **1868 年 —— `Désireux sans doute de s'agrandir, il fonde en 1868 la Maison Leroy.`**
  ⚠️ 🔴 **🏛 登記の `LEROY S A` の `date_creation` は `1955-01-01` であり、1868 ではない。SIREN `515520385` の番号帯および siège の `date_debut_activite: 2008-01-01` からも、現行法人は後年の登記である。**「1868 年創業」は造り手の自称する事業の連続性であって、現行法人の設立年ではない。混同しない。**
- 📄 **（19 世紀末〜20 世紀初）—— 息子 `Joseph LEROY` と妻 `Louise CURTELEY` が事業を拡大。蒸留・リキュールも手掛け、`Bruxelles en 1897`・`Dijon en 1898`・`La Rochelle en 1911` の博覧会でメダル・グランプリを得る。**
- 📄 **1919 年 —— `Henri LEROY entre dans l'affaire familiale`。Gensac-la-Pallue にオー・ド・ヴィー部門、Segonzac に蒸留所を設立。**
- 🔴 📄 **1942 年 —— `Jacques CHAMBON […] lui vend en 1942 ses parts, soit la moitié du Domaine de la Romanée-Conti dont la famille Leroy est toujours propriétaire.`**
  🏛 **登記側の裏取り: `DOMAINE DE LA ROMANEE CONTI`（SIREN `778269407`、NAF `01.21Z`）の `dirigeants` に `BIZE (LEROY) MARCELLE MARIE ELISE` が `Associé indéfiniment responsable` として、`FENAL (BIZE) PERRINE` が `Gérant et associé indéfiniment responsable` として現に載る。**⚠️ **比率は登記に出ない。**
- 📄 **1955 年 —— `Lalou BIZE-LEROY, sa fille cadette, entre à son tour dans l'affaire`。**🏛 **② LEROY S A の INSEE `date_creation` も `1955-01-01`。**⚠️ **一致は示唆的だが、同一の出来事だと断定しない。**
- 📄 **1966 年 —— `Dès 1966 […] elle organise chez elle, au Domaine d'Auvenay […] des dégustations de prestige`。**
- 📄 **1971 年 —— Lalou Bize-Leroy が `Président-Directeur Général` に。**
- 📄 **1972 年 —— `Takashimaya […] distributeur des vins de la Maison Leroy depuis 1972 au Japon`。**
- 📄 **1974 年〜1992-01-15 —— `elle devient avec Aubert DE VILLAINE cogérante` du DRC。`La maison Leroy a distribué les vins de la Romanée-Conti jusqu'au 15 janvier 1992 dans le monde entier, sauf aux États-Unis et au Royaume-Uni.`**
- 📄 **1980 年 —— Henri Leroy 没。**
- 🔴 📄 **1988 年 —— `Takashimaya […] entre dans le capital de la Maison Leroy en 1988 à hauteur de 1/3. Il facilite ainsi l'acquisition des vignes du Domaine Leroy.` ／ `Lalou BIZE-LEROY, pour Leroy, achète en 1988 le Domaine Charles Noellat puis le Domaine Philippe Rémy, ainsi que quelques autres très belles vignes (Corton Renardes, Corton Charlemagne, Chambolle-Musigny Charmes, Musigny). Ainsi Leroy devient-il propriétaire de 21 hectares 99 ares 66 centiares.`**
- 🔴 📄 **1988 年 9 月／1989 年 —— ビオディナミへ全面転換。**⚠️ **2014 年版は `Dès septembre 1988`、2005 年版は `depuis 1989`。造り手の内部で 2 通りある（`CDX-30` 型）。どちらか 1 つに丸めない。**
- 🔴 🏛 **1995-03-15 —— Agence Bio `datePremierEngagement`。①（Domaine Leroy）と④（Domaine d'Auvenay）が**同日**。認証機関は Ecocert France（`FR-BIO-01`）。**
- 🔴 🏛 **2012-12-07 —— ② LEROY S A（Maison Leroy）の `datePremierEngagement`。①より 17 年遅い。**
- 🏛 **2016-04-14 —— ⑤ `DOMAINE D'AUVENAY`（SAS、`46.34Z`）設立。**
- 🏛 **2016-11-23 —— ⑥ `FONDS DE DOTATION MARCEL ET LALOU BIZE LEROY - DIT FREDDY` 設立。**
- 🔴 📄 **2023 年ごろ —— 公式サイト `domaine-leroy.com` 停止。**最後に HTTP 200 が記録されたのは `2023-08-28`、`2025-03-19` には 404。**
- ⚠️ 🔴 **2024–2025 年 —— `maison-leroy.com`（2024-05-18 登録）・`domaine-leroy.fr`（2025-05-02 登録）に Leroy を名乗るサイトが出現。真正性は確認できていない。**

⚠️ **Lalou Bize-Leroy の生年は 🏛 登記が `1932-03` と示すのみ（日は非公表）。**

---

## Location

### Country / Region

🏛 **フランス、ブルゴーニュ（コート・ドール県 21）。**

### 🏛 Village —— 法人ごとに違う村にある

| 主体 | 🏛 コミューン | 🏛 INSEE code | 🏛 出典 |
|---|---|---|---|
| **① Domaine Leroy（栽培・醸造）** | **VOSNE-ROMANÉE 21700・15 rue de la Fontaine** | **21714** | **Agence Bio `adressesOperateurs`（`lat 47.15586 / long 4.955818`、`Siège social` かつ `Lieux d'activité`）** |
| **② Maison Leroy（ネゴシアン）** | **AUXEY-DURESSES 21190**（siège）／ **Rue du Pont Boillot, AUXEY-DURESSES**（`Lieux d'activité`） | **21037** | **同上（`lat 46.986308 / 46.985589`）** |
| **④⑤ Domaine d'Auvenay** | **SAINT-ROMAIN 21190**（siège、`Imp Clou`）／ **MEURSAULT 21190**（`6 rue Santenots`・`4 rue de Mazeray`、`Lieux d'activité`） | **21569 / 21412** | **同上** |

🔴 **注意: Domaine Leroy の登録上の「活動場所」は Vosne-Romanée の 1 点のみである。**⚠️ **ただし Agence Bio の `adressesOperateurs` は**区画を列挙しない**。したがって「Vosne-Romanée にしか住所が無い」ことは「他村に畑が無い」ことの証明にはならない。所有畑の確定は 📄 造り手のリストによる（下記）。**

### 🔴 📄 Key Vineyards —— **造り手が自ら公開していた所有畑の全リスト（2014 年版・面積付き）**

📄 **`Le Domaine Leroy possède :`**

**9 Grands Crus**

| Cru | 📄 面積 |
|---|---|
| **Corton-Charlemagne**（白） | **43 a 15 ca** |
| **Corton-Renardes** | **50 a 14 ca** |
| **Richebourg** | **77 a 65 ca** |
| **Romanée-Saint-Vivant** | **99 a 29 ca** |
| **Clos de Vougeot** | **1 ha 90 a 69 ca** |
| **Musigny** | **27 a** |
| **Clos de la Roche** | **66 a 50 ca** |
| **Latricières-Chambertin** | **57 a 15 ca** |
| **Chambertin** | **50 a 03 ca** |

**8 Premiers Crus**

📄 **Volnay 1er Cru Santenots du Milieu 35 a 10 ca ／ Savigny-lès-Beaune 1er Cru Les Narbantons 81 a 2 ca ／ Nuits-Saint-Georges 1er Cru Aux Vignerondes 37 a 80 ca ／ Nuits-Saint-Georges 1er Cru Aux Boudots 1 ha 19 a 68 ca ／ Vosne-Romanée 1er Cru Aux Brûlées 27 a 13 ca ／ Vosne-Romanée 1er Cru Les Beaux Monts 2 ha 61 a 13 ca ／ Chambolle-Musigny 1er Cru Les Charmes 22 a 94 ca ／ Gevrey-Chambertin 1er Cru Les Combottes 46 a 3 ca**

**9 Villages**

📄 **Auxey-Duresses « Les Lavières » 23 a 45 ca ／ Pommard « Les Trois Follots » 6 a 82 ca ／ Pommard « Les Vignots » 1 ha 25 a 99 ca ／ Nuits-Saint-Georges « Aux Allots » 52 a 15 ca ／ Nuits-Saint-Georges « Aux Lavières » 69 a 16 ca ／ Nuits-Saint-Georges « Bas de Combe » 14 a 54 ca ／ Vosne-Romanée « Genaivrières » 1 ha 23 a 31 ca ／ Chambolle-Musigny « Les Fremières » 34 a 99 ca ／ Gevrey-Chambertin 10 a 95 ca**

**Quelques génériques**

📄 **Bourgogne Aligoté 2 ha 57 a 91 ca ／ Bourgogne Blanc 35 a 19 ca ／ Bourgogne Rouge 74 a 11 ca ／ Côteaux Bourguignons Blanc 26 a 27 ca ／ Côteaux Bourguignons Rouge 52 a 29 ca**

🔴 **2005 年版のリストは村名が 8 つ（Auxey-Duresses « Les Lavières » を欠く）で、それ以外は同一である。**
🔴🔴 **どちらの版にも Fixin は無い。Brochon も無い。2005 と 2014 は 2009 年を挟んでいる。→ Fixin 2009 は Domaine Leroy の瓶ではない。**

⚠️ **Domaine d'Auvenay の所有畑リストは、旧サイトのこの頁には無い。取得できていない。** → §Open Questions 4

### 🏛 AOC Fixin —— 法令上の実体

🏛 **INAO cahier des charges（`Version n° 2.2 du 20/09/2010`、実測 15 頁）本文で AOC 名を確認した:**

- 🏛 **`Seuls peuvent prétendre à l'appellation d'origine contrôlée « Fixin », initialement reconnue par le décret du 8 décembre 1936`**
- 🏛 **`L'appellation d'origine contrôlée « Fixin » est réservée aux vins tranquilles blancs ou rouges.`**
- 🔴 🏛 **`La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire des communes suivantes du département de la Côte-d'Or : Brochon et Fixin.`** —— **2 コミューンのみ**
- 🏛 **`Les vins rouges sont issus des cépages suivants : - cépage principal : pinot noir N ; - cépages accessoires : chardonnay B, pinot blanc B, pinot gris G.` ／ 副品種は`limitée à 15 %`、混植のみ**
- 🏛 **`Le nom de l'appellation d'origine contrôlée peut être complété d'un nom de climat d'origine ou de la mention « premier cru » ou de l'un et de l'autre`**
- 🏛 **`les vins ne sont mis en marché à destination du consommateur qu'après le 30 juin de l'année qui suit celle de la récolte`**
- 🏛 **アール・パルセレールは `séances du comité national compétent des 1er et 2 juin 1978` の承認による**

⚠️ 🔴 **収量については数値を書かない。**取得した PDF は全国異議申立手続版であり、`40 50 hectolitres par hectare`（赤）／`45 57`（白）のように**旧値と新値が並んで刷られている**。pdftotext は取消線を再現しないため、どちらが 2009 年当時の値かを本文だけでは判定できない。断定を避ける。** → §Open Questions 5

🏢 **BIVB（機関発行者）による AOC Fixin の数値（2022 年時点、5 年平均は 2017–2021）:**

- 🏢 **`Reds: 94.98 ha (including 17.48 ha Premier Cru)` ／ `Whites: 6.29 ha (including 0.80 ha Premier Cru)`**
- 🏢 **`Reds: 3,609 hl (including 570 hl Premier Cru)` ／ `Whites: 222 hl (including 27 hl Premier Cru)`**
- 🏢 **`This appellation includes 6 Premiers Crus Climats.` ／ `Producing communes: Fixin, Brochon.`**
- 🏢 **`Wines from within the area of this appellation may also be known as CÔTE DE NUITS-VILLAGES.`**
- 🏢 **`Fixin (pronounced "Fissin") is situated in the Côte de Nuits region between Dijon and Gevrey-Chambertin. In 1860 it merged with the neighbouring hamlet of Fixey.`**

⚠️ **これらは 2022 年基準であり、2009 年の面積・収量ではない。**

---

## Farming

🔴 **本節は「どの法人の話か」を明示しないと成立しない。混ぜると必ず嘘になる。**

### ① Domaine Leroy（`SCE DU DOMAINE LEROY`）

📄 **`Les vignes du Domaine LEROY sont cultivées en Bio-dynamie […] Cette façon de penser et de travailler proscrit tous traitements chimiques, l'emploi de tous désherbants, pesticides, fongicides, insecticides, et engrais de synthèse, elle réintroduit aussi la connaissance des rythmes cosmiques essentiels pour le travail du sol, sa régénération et pour tous les soins apportés à la vigne, tout au long du cycle de l'année.`**（2005 年版）

📄 **造り手が「règles d'or」として列挙していた具体策（2014 年版）:**

- 📄 **土壌: `Nombreux passages pour chaque vigne d'un concentré de compost biodynamique : le compost de bouse Maria Thun.` ／ `Griffages, buttage, décavaillonnage` を月の位置を考慮しながら反復。`avec des quads qui doivent être de plus en plus légers pour éviter le tassement du sol`**
- 📄 **調合剤: `Nombreux passages chaque année des préparations biodynamiques 500 et 501`。500 は根圏（`Elle favorise le développement des mycorhizes`）、501 は地上部（`elle facilite leur fonction chlorophyllienne par une bien meilleure photosynthèse`）**
- 🔴 📄 **`Sélection massale des plants qui doivent remplacer les ceps manquants chaque année. Il n'y a aucun arrachage ni replantation, chaque vigne étant « comme un village » où doivent vivre ensemble « les tout-jeunes, les jeunes, les adultes et les vieillards ».`**
- 📄 **剪定: `Taille Guyot du 15 janvier environ à début avril, seulement les jours où la lune passe devant les constellations du Sagittaire, du Bélier, du Lion` ほか。`Un badigeon biodynamique est appliqué au pinceau sur chaque plaie de taille de chaque cep.`**
- 🔴 📄 **`Aucun rognage depuis 1999 pour éviter tout stress à la vigne et préserver les apex (bourgeons terminaux).` ／ `Palissage des branches non rognées avec leurs apex.`**
- 📄 **`Passages de très nombreuses tisanes et décoctions de plantes choisies en fonction des besoins de chaque vigne`**

🔴 🏛 **認証（公的登録で裏が取れている部分）:**
🏛 **`SCE DU DOMAINE LEROY` / SIRET `77826936500012` / numeroBio `148563` / `codeNAF 01.21Z` / `certificats: [{numeroControleEu: "FR-BIO-01", organisme: "Ecocert France", etatCertification: "ENGAGEE", dateEngagement: "1995-03-15", dateSuspension: null, dateArret: null}]` / `datePremierEngagement: 1995-03-15` / `productions: [01.21.12 Raisin de cuve (AB), 11.02 Vins de raisin (AB)]` / `activites: [Production, Préparation]` / `mixite: "Non"`**
🏛 **Ecocert 公開証明頁: `DOMAINE LEROY / 15 rue de la Fontaine / 21700 VOSNE ROMANEE / Activités : Agriculteur (production végétale), Fabricant & Transformateur / Certification Agriculture biologique Europe (EU) 2018/848`**

🔴 **したがって Domaine Leroy については「1995 年から有機認証（Ecocert）を継続保持」と言ってよい。**⚠️ **「1988/89 年から認証」とは言えない。ビオディナミの実践開始（造り手の自称）と、有機の第三者認証（1995-03-15）は 6〜7 年ずれている。**
⚠️ **Demeter / Biodyvin などビオディナミ認証の有無は本 run で確認できていない。「ビオディナミ認証」とは言わない（造り手が自称するのは実践であって認証ではない）。** → §Open Questions 3

### ② Maison Leroy（`LEROY S A`）

🔴 🏛 **`numeroBio 164185` / `codeNAF 46.34Z` / `certificats: [{organisme: "Ecocert France", etatCertification: "ENGAGEE", dateEngagement: "2012-12-07"}]` / `datePremierEngagement: 2012-12-07` / `productions: [11.02 Vins de raisin (AB)]` のみ（`Raisin de cuve` が無い）/ `activites: [Préparation, Distribution]` / `mixite: "Oui"`**
🏛 **Ecocert: `LEROY / Rue du Pont Boillot / 21190 AUXEY DURESSES / Activités : Fabricant & Transformateur, Grossiste spécialisé`**

🔴 **ネゴシアンであるから「自社の農法」は原理的に存在しない。買った葡萄・ワインの供給元の農法は公開されていない。**
🔴🔴 **`mixite: "Oui"`（有機と非有機を併せ扱う）である。すなわち Maison Leroy のワインは**すべてが有機というわけではない**。**
🔴🔴 **そして認証開始は 2012-12-07 である。→ **2009 年産の Maison Leroy のボトルに有機認証は付かない。**** → §Staff Notes ⚠️ ①

### ④ Domaine d'Auvenay

🏛 **`numeroBio 148757` / `codeNAF 01.21Z` / Ecocert France `FR-BIO-01` / `dateEngagement: 1995-03-15`（Domaine Leroy と同日）／ `annuaireActivites: [Culture céréalière, Viticulture]` / `mixite: "Non"`**
🔴 🏛 **`productions` にブドウ（`01.21.12 Raisin de cuve`）だけでなく `Blé tendre`・`Seigle`・`Triticale`・`Petit épeautre`・`Grand épeautre`・`Sarrasin`・`Tournesol`・`Trèfle`・`Jachère` が並ぶ。**穀物と輪作・被覆を伴う混合農場である。**

### HVE

🔴 🏛 **HVE 公式 annuaire（`data.gouv.fr` の 2025-06-01 版、実測 25,330 行）を latin-1 で明示デコードして全走査した。**陽性対照＝アクセント含有行 7,450 件が正しく読めている。**
🔴 **コート・ドールの Leroy / Auvenay は 1 件も無い。**⚠️ **同 annuaire は**掲載同意を出した事業者のみ**を収録するため、不掲載は「未認証」の証明ではない。**
⚠️ 🔴 **なお HVE 制度自体が 2011–2012 年の創設であり、**2009 年のボトルに HVE は原理的に無関係**である。**

---

## Winemaking

⚠️ **本節は Domaine Leroy のものだけが取れている。Maison Leroy（＝本件の OBP 行の主体）の醸造・熟成の記述は取得できていない。**代用しない。**

📄 **Domaine Leroy、`À la cuverie`:**

- 🔴 📄 **`Tri sévère des raisins amenés aux deux tables de tri dans des petits camions réfrigérés.`**
- 🔴 📄 **`Pesés en bout des tables de tri, ils sont mis en cuves de chêne avec grand soin, sans aucun égrappage ni foulage pour éviter toute oxydation et préserver les levures précieuses contenues dans la pruine de leurs baies.`** —— **全房・除梗なし・破砕なし・野生酵母**
- 📄 **`Remontages, pigeages aux pieds puis remontages.`** —— **足による pigeage**
- 📄 **`Cuvaisons lentes aussi longues que possible.`**

📄 **`En cave`:**

- 📄 **`Après tirage et pressurage, les vins sont descendus en cave 1 où ils restent jusqu'à la fin de leur fermentation malolactique. Après soutirage à la sapine, ils sont descendus dans la cave 2 plus fraiche, ils y resteront jusqu'à leur mise en bouteille.`**
- 📄 **哲学: `Tout est mis en œuvre pour tirer des raisins la quintessence et produire des vins toujours meilleurs et plus fidèles à leur origine, Leroy Propriétaire devant poursuivre l'œuvre de qualité entreprise par la Maison Leroy.`**

⚠️ 🔴 **新樽比率・樽メーカー・熟成月数・SO2 量・無清澄無濾過の可否について、造り手の一次記述は取得できていない。**
⚠️ **無清澄無濾過（`sans collage ni filtration`）は 📄 旧サイトが**Robert Parker の引用として**載せているだけで、造り手自身の記述ではない。第三者評言であり、事実の根拠にしない。**

---

## Style

⚠️ 🔴 **本件のボトル（Fixin 2009 / Maison Leroy）についてのスタイル記述は、造り手からも機関からも 1 行も取れていない。以下はアペラシオンの一般的性格（🏢 BIVB）であって、この造り手・このヴィンテージの記述ではない。**

🏢 **BIVB による AOC Fixin（赤）:**

- 🏢 **`The reds are what are known as "winter wines" because they need to spend some time in bottle.`**
- 🏢 **`High-colored, they are a brilliant deep purple or what the Burgundians call "deep mid-red".`**
- 🏢 **`The bouquet comprises flower scents (violet, peony), fruits (blackcurrant, Morello cherry, quince), animal scents, musk and pepper. Cherry-pit is also quite common.`**
- 🏢 **`Often tannic and a little hard in their youth, with age the Fixin acquire a heightened and rounded attack and solid structure. Their fullness is remarkable and their texture delicate.`**
- 🏢 **`Serving temperature: 13 to 15°C.`**
- 🏢 **`its tannic structure makes it a worthy partner for good cuts of meat such as braised pork, beef rib steak with parsley, or poultry stews […] As far as cheese is concerned, it suits the delicacy of a Chaource, the lusciousness of a Comté, or the strong flavours of an Époisses.`**

🔍 **canonical `leroy-fixin-2009` は独自のテイスティング記述（`ダークチェリー、プラム、スパイス、なめし革、アース、ミネラル`）と `points: 91`、`drinking_window: "Now–2032"` を持つが、**これらの出典は canonical 内に記録されていない**。本書は canonical の記述を根拠として扱わない。** → §Open Questions 6

---

## Important Cuvées

### 🔴 OBP 行に直接結び付くもの

| | |
|---|---|
| **メニュー印字** | 🔍 **`Leroy` ／ `Fixin` ／ `2009` ／ `1600`（`FRANCE | RED > BURGUNDY`）** |
| 🔴 **瓶詰め主体（本書の結論）** | 🔴 **Maison Leroy（`LEROY S A`、SIREN `515520385`、Auxey-Duresses、NAF `46.34Z` ネゴシアン）**。**Domaine Leroy ではない**（📄 所有畑リスト 2 版で確定） |
| **アペラシオン** | 🏛 **AOC Fixin（村名）。コート・ド・ニュイ北端。生産コミューンは Fixin と Brochon の 2 つのみ** |
| **品種** | 🏛 **赤は pinot noir N が主品種（副品種は混植 15 % まで）** |
| 🔍 **canonical 対応** | 🔍 **`leroy-fixin-2009`（`producer: "Maison Leroy"` / `name: "Fixin"` / `vintage: "2009"` / `classification: "Fixin Village"` / `grapes: ["Pinot Noir 100%"]` / `aging: "18 months barrel"`）** ⚠️ **`aging` の出典は canonical に記録が無い。造り手起源ではない** |

### 🔴 `_parts.label = null` の判定 —— **`absent`**

🔴 **判定手順（`✅ label-template control` の適用）:**

1. 🔍 **節内対照。**`FRANCE | RED > BURGUNDY` 節は **164 行**あり、うち `_parts.label` が非 null なのは **81 行**である。非 null 側は例外なく **`'Les Charmes,' Chambolle-Musigny Premier Cru`** のように、**引用符付きの climat 名が先頭に刷られている行**である（Hudelot-Noëllat / Sigaut / Arlaud / Rousseau / Bruno Clair / Cécile Tremblay / Chanterêves / Clos de Tart / Comtes Lafon / Comte Liger-Belair / De Montille / Denis Mortet / Dujac / Faiveley …）。
2. 🔍 **null 側 83 行は、`Chambertin Grand Cru` `Bonnes-Mares Grand Cru` `Gevrey-Chambertin` `Chambolle-Musigny` のように、**アペラシオン（＋格）だけが刷られている行**である。Rousseau・DRC・Clos de Tart・Denis Bachelet などもここに入る。
3. 🔴 **すなわち本メニューの転記経路はキュヴェ名を運べる（81 行で現に運んでいる）。運ばなかったのは、運ぶものが無かったからである。**
4. 🏛 **法令側の裏付け。**AOC Fixin の cahier des charges 第 XII 章は、ラベルに義務付けるのを**アペラシオン名＋`Appellation d'origine contrôlée` の表示**とし、climat 名は「補うことができる」任意表示と定める（`lorsque l'appellation est complétée par le nom du climat d'origine, il devra être placé après celui de l'appellation…`）。**climat を持たない村名 Fixin には、刷るべきキュヴェ行が法的にも存在しない。**
5. 🔴 **結論 = `absent`。**`unprinted`（在るのに刷られなかった）でも `section_carried`（`source_section` に逃げている）でもない。**

⚠️ **限界の明示: ラベル現物の画像は取得できていない（TTB COLA は challenge、造り手サイトは閉鎖済み、真正性不明の新サイトは使わない）。上記は**節内 164 行の対照と AOC の表示規則**で決めた判定であり、ラベル画像による直接確認ではない。** → §Open Questions 1

### 📄 Domaine Leroy 側の主要キュヴェ（参考・OBP 行には結び付かない）

📄 **グラン・クリュ 9 種のうち、canonical が持つのは 7 件（Musigny / Chambertin / Richebourg / Romanée-Saint-Vivant / Bonnes-Mares / Mazis-Chambertin / Latricières-Chambertin）である。**
🔴 ⚠️ **ここに**造り手のリストと食い違う 2 件**がある。**📄 **造り手の 9 GC は Corton-Charlemagne / Corton-Renardes / Richebourg / Romanée-Saint-Vivant / Clos de Vougeot / Musigny / Clos de la Roche / Latricières-Chambertin / Chambertin であり、**Bonnes-Mares も Mazis-Chambertin も含まれない**。**
🔍 **canonical の `leroy-bonnes-mares` と `leroy-mazis-chambertin` は、造り手が公開していた所有畑リストに対応物を持たない。**⚠️ **本書はこれを canonical 側の誤りとは断定しない（2014 年以降の取得、あるいは Domaine d'Auvenay 側との取り違えの可能性がある。実際 canonical には `auvenay-mazis` と `auvenay-bonnes-mares` が別に存在する）。** → §Canonical Conflict ②

---

## Staff Notes

### 芯 3 点

🔴 **① 「Leroy」は 2 つある。この 1 本は**ネゴシアンの Leroy** である。**
「ルロワには法人が 2 つあります。畑を持つ Domaine Leroy（ヴォーヌ＝ロマネ）と、1868 年から続くネゴシアンの Maison Leroy（オークセイ＝デュレス）です。ドメーヌの所有畑は公開されていて、フィサンは入っていません。ですのでこの 1 本はメゾンの側、ラルー・ビーズ・ルロワが選び抜いて瓶詰めした 1 本です。」

🔴 **② 造り手の物語は「畑」ではなく「**選ぶ目と、寝かせる蔵**」で語る。**
ネゴシアン Maison Leroy が自ら掲げていたのは `gardien des grands millésimes` ——「偉大な年の番人」。📄 造り手は自社を `livre de cave` に 1919 年以降のブルゴーニュを収める者と説明していた。2009 年のフィサンが今出てくること自体が、この家の流儀です。

🔴 **③ フィサンはコート・ド・ニュイの北の端、ディジョンとジュヴレ＝シャンベルタンの間。**
🏢 BIVB は Fixin の赤を `"winter wines"`（瓶で時間を要する冬のワイン）と呼び、若いうちは硬く、熟成すると `heightened and rounded attack and solid structure` になると書きます。2009 年産は今ちょうどその段階です。提供温度 13〜15℃。

### ⚠️ 言ってはいけないこと（must-not-say）

🔴 **本ドシエは薄くないが、**間違えやすさは最上級**である。以下は 1 つでも言えば嘘になる。**

1. 🔴🔴 **「ビオディナミです」「オーガニックです」と言ってはいけない。**
   🏛 **Maison Leroy（`LEROY S A`）の有機認証（Ecocert）開始は `2012-12-07`。このボトルは 2009 年産で、**認証開始より 3 年前**である。さらに Agence Bio は同社を `mixite: "Oui"`（有機と非有機を併せ扱う）と登録している。**
   🔴 **1995 年から認証を持つのは Domaine Leroy（と Domaine d'Auvenay）であって、このボトルの主体ではない。**
2. 🔴🔴 **「ラルー・ビーズ・ルロワの畑のワインです」と言ってはいけない。**
   📄 **Domaine Leroy の所有畑リスト（2005 年版・2014 年版の両方）に Fixin は無い。これはネゴシアンとして買い付けたワインである。**
3. 🔴 **「ルロワの 21 ヘクタール／グラン・クリュ 9 つの…」という説明をこのボトルに付けてはいけない。**それは Domaine Leroy の話であり、法人が違う。**
4. 🔴 **「HVE 認証」と言ってはいけない。**🏛 HVE 公式 annuaire に該当が無く、そもそも HVE 制度は 2011–2012 年創設で 2009 年産には無関係である。**
5. 🔴 **「DRC のオーナーが造ったワイン」と言い切ってはいけない。**🏛 登記が示すのは Bize (Leroy) Marcelle が DRC の無限責任社員であることまでで、**持分比率は公表されていない**。「半分」は 📄 造り手の自称である。「ルロワ家は DRC の共同所有者でもあります」までにとどめる。**
6. 🔴 **「1868 年創業の会社です」を法人の話として言ってはいけない。**🏛 現行法人 `LEROY S A` の INSEE `date_creation` は `1955-01-01` である。「1868 年に始まった家業」と言う。**
7. 🔴 **「公式サイトに書いてあります」と言ってはいけない。**🔴 **公式サイト `domaine-leroy.com` は 2023 年に停止しており、現在 Leroy を名乗って稼働している 2 サイトは真正性が確認できていない。**
8. ⚠️ **新樽比率・熟成月数・アルコール度・生産本数・収穫日を数字で言ってはいけない。**このボトルについて、造り手・機関のいずれからも取れていない。canonical の `18 months barrel` も出典不明である。**
9. ⚠️ **「無清澄・無濾過」と断定してはいけない。**これは Domaine Leroy について第三者（評論家）が書いた言葉であり、造り手の一次記述ではなく、また Maison Leroy の話でもない。**
10. ⚠️ **「フィサンはプルミエ・クリュがありません」と言ってはいけない。**🏢 BIVB は `6 Premiers Crus Climats` と明記する。ただし**この 1 本は村名**であり、1er cru ではない。**
11. ⚠️ **「レミ・ルロワ」「デュヴァル＝ルロワ」と結び付けてはいけない。**いずれも無関係のシャンパーニュ生産者である。**

---

## Akio's Insight

<!-- 🖋 Akio 専用。THESEUS は書かない。 -->

---

## Canonical Conflict

🔴 **本節は衝突を「記録」する。解決しない。canonical・`REGISTER.md`・`mapping.json` を一切書き換えていない。**

### ① 🔴 生産者 1 名義に対する canonical 分割 —— **衝突ではなく「正しい分割」である**

| 項目 | 内容 |
|---|---|
| **衝突する id 群** | 🔍 **`leroy-fixin-2009`（`producer: "Maison Leroy"`）** ／ 🔍 **`leroy-musigny` `leroy-chambertin` `leroy-richebourg` `leroy-rsv` `leroy-bonnes-mares` `leroy-mazis-chambertin` `leroy-latricieres`（`producer: "Domaine Leroy"`、7 件）** ／ 🔍 **`auvenay-*`（`producer: "Domaine d'Auvenay"`、5 件）** |
| **なぜ重複に見えるか** | **id prefix が `leroy-` で共通し、OBP の印字が `Leroy` の 1 語だからである。matcher の正規化では 3 者のうち 2 者（Domaine / Maison）が同一トークン集合 `{leroy}` に落ちる** |
| **根拠** | 🏛 **INSEE/RNE は 2 者を別法人として登記する（`778269365` NAF `01.21Z` ／ `515520385` NAF `46.34Z`）。**🏛 **Agence Bio / Ecocert も別事業者として別 `numeroBio`・別認証開始日を与える（`148563` 1995-03-15 ／ `164185` 2012-12-07）。**📄 **造り手自身も `Les vins du Domaine LEROY sont distribués par LEROY S.A.` と書き分けている** |
| **OBP への影響** | 🔍 **1 行（`f92114c5cf`）。`match_state: unresolved` / `confidence: 0.0` のまま。store 層には shell が 1 つも作られていない** |
| **推奨解決（未実行）** | 🔴 **canonical の分割は**維持すべき**である。統合してはならない。必要なのは matcher 側で `Leroy` 単独文字列を**曖昧（2 候補）**と認識させることであり、canonical の変更ではない** |
| **確度** | 🔴 **High**（🏛 3 系統の公的登録 ＋ 📄 造り手自身の記述が一致） |

### ② ⚠️ `Domaine Leroy` の canonical 2 件が、造り手の公開所有畑リストに対応物を持たない

| 項目 | 内容 |
|---|---|
| **対象 id** | 🔍 **`leroy-bonnes-mares` ／ `leroy-mazis-chambertin`** |
| **なぜ問題に見えるか** | 📄 **造り手が公開していた所有畑リストは 2005 年版・2014 年版とも「9 grands crus」を固有名で列挙し、そこに Bonnes-Mares も Mazis-Chambertin も無い** |
| **根拠** | 📄 **`Corton-Charlemagne / Corton-Renardes / Richebourg / Romanée-Saint-Vivant / Clos de Vougeot / Musigny / Clos de la Roche / Latricières-Chambertin / Chambertin`（面積付き、2014 年版）** |
| **反対証拠（消さない）** | 🔍 **canonical には `auvenay-bonnes-mares` と `auvenay-mazis` が**別に**存在する。すなわち一族内の別ドメーヌには同名クリュがある。2014 年以降の取得の可能性も排除できない** |
| **OBP への影響** | 🔍 **無し**（該当する OBP 行が無い） |
| **推奨解決（未実行）** | ⚠️ **調査対象として記録するのみ。本書は canonical を変更しないし、誤りとも断定しない** |
| **確度** | ⚠️ **Medium** |

### ③ ⚠️ 一族の第 4 の実体が canonical に無い

🔍 **canonical に `producer == "Leroy"`（単独）のレコードは 0 件。また `DRC` は `Domaine de la Romanée-Conti` として別に 4 件あるが、Leroy 一族との関係は canonical 上どこにも表現されていない。**⚠️ **記録のみ。**

### 🔧 工学的所見（記録のみ。調査しない）

🔴 **以下は matcher / store 層の挙動に関する観察である。本書はこれらを**調査しない**。CDX 番号も開かない。形だけ記す。**

**① 曖昧なトークン集合一致に `exact` が刷られる**
🔍 **evidence 第 1 行は `正規化トークン集合一致: 'Leroy' ≡ 'Domaine Leroy'`、`producer_state: "exact"`。しかし同じ正規化規則の下で `'Leroy' ≡ 'Maison Leroy'` も同時に成立する（`Domaine` を除去語とするなら `Maison` も除去語である）。**
🔍 **候補が 2 つある状態で 1 つが選ばれ、`exact` と表示された。evidence にも「候補が複数あった」旨の記述が無い。**
🔍 **その結果、evidence 第 2 行 `'Domaine Leroy' の canonical キュヴェ 7 件に一致無し: 'fixin'` は**間違った 7 件を探した報告**になっている。正解 `leroy-fixin-2009`（appellation・vintage の両方が一致）は、探索範囲の外に置かれていた。**
🔍 **形の要約: 「生産者正規化が 1:多 になり得るのに、1:1 を前提として `exact` を宣言し、以後の cuvée 探索をその 1 者に閉じている」。**

**② `_collision_risk: "LOW"` が実態と逆**
🔍 **当該行の `_parts._collision_risk` は `LOW`。しかし本件は canonical 内に同名接頭辞の生産者が 3 者（Domaine Leroy / Maison Leroy / Rémi Leroy）、登記上は同姓の別生産者が数千件ある。**
🔍 **形の要約: 「`_collision_risk` が、canonical 内の同名候補数を参照していない」。**

**③ 未解決行が store 層に到達しない**
🔍 **`research/store/t-01/shells.json`（1,047 件）が参照する source line は実測 620 種。inventory は 768 行。**line 936 はどの階層（producer / product / release）にも shell を持たない**（近傍の 925・926・929・933・941 は存在する）。**
🔍 **形の要約: 「`match_state: unresolved` の行が store 層に shell を作られず、`research_pending` としても追跡されない」。**

**④ 検証手法側の所見（Batch 22 の method correction の追認と拡張）**
🔍 **`file` は `inao_fixin_cdc.pdf` を `PDF document, version 1.4, 1 pages` と報告したが、`pdftotext` で展開すると**実際は 15 頁**であった。`D-2026-08-08-03` の「頁数も信用しない」は本件でも成立した。**
🔍 **さらに拡張が必要である。「文書全体の AOC 名の集合が単数であること」という判定は、そのままでは**偽陽性を出す**。本 PDF の `« … »` 引用名の集合は `{FIXIN, Fixin, Bourgogne, Hautes Côtes de Beaune, Hautes Côtes de Nuits, premier cru, monoplan, Appellation d'origine contrôlée}` であり、Bourgogne 系 3 名は**déclassement / repli / 経過措置条項に正当に現れる**。判定は「主題として宣言される AOC 名（`I.-Nom de l'appellation` の直下）が単数であること」に絞る必要がある。**
🔍 **また本 PDF は `Version n° 2.2 du 20/09/2010` の**全国異議申立手続版**であり、本文が旧値と新値を併記する（`40 50 hectolitres`）。pdftotext は取消線を再現しないため、**数値をこの版から引用してはならない**。「PDF が正しい AOC のものである」ことと「そこから数値を引用してよい」ことは別である。**

---

## Sources

### 🏛 実際に取得した URL（すべて 2026-08-08 取得）

**公的登録簿（INSEE / RNE）**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=leroy&code_naf=01.21Z&per_page=25` → **`total_results: 10000`（API 上限）**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=domaine+leroy&code_naf=01.21Z&per_page=25` → **82 件**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=maison+leroy&code_naf=01.21Z&per_page=25` → **195 件**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=auxey&…` 系: `q=leroy+auxey-duresses` → 🔴 **1 件（`LEROY S A` / `515520385` / `46.34Z`）**
- 🏛 `q=leroy+vosne-romanee` → **2 件（`778269365` / `427469135`）**
- 🏛 `q=auvenay&code_naf=01.21Z` → **4 件**
- 🏛 `https://recherche-entreprises.api.gouv.fr/search?q=<SIREN>&per_page=1` を **`515520385` / `778269365` / `427469135` / `819782574` / `778252445` / `840794895` / `777348780` / `778269407`** の 8 件に実行（役員・財務・TVA・`est_bio`・`nombre_etablissements` を実読）
- 🏛 🔴 **陰性確認**: `q=leroy&code_postal=21220`（＝ Fixin の郵便番号）→ **1 件のみ、`SAINT VINCENT DE SOLON AUX CHARMES`（Chambolle-Musigny の不動産会社）。Leroy 系の établissement は無い**
- 🏛 **陽性対照 A**: `q=leroy&code_postal=21700` → **4 件**（`SCE DU DOMAINE LEROY` / `SCI DOMAINE LEROY` / `DOMAINE DE LA ROMANEE CONTI` / `SOCIETE CIVILE DE LA ROMANEE SAINT-VIVANT DOMAINE MAREY-MONGE`）
- 🏛 **陽性対照 B**: `q=domaine&code_postal=21220&code_naf=01.21Z` → **172 件**（Ponsot・Tortochot・Bachelet ほか）。**21220 の栽培者は正しく引ける**
- ⚠️ **限界の明示: `nombre_etablissements` は「登記された事業所」であって「所有区画」ではない。21220 に établissement が無いことは、21220 に畑が無いことの証明にならない。Fixin 判定の根拠は 📄 造り手の所有畑リストであって、この陰性ではない**

**認証登録簿**
- 🏛 `https://opendata.agencebio.org/api/gouv/operateurs/?numeroBio=148563` → **`SCE DU DOMAINE LEROY`・`dateEngagement 1995-03-15`**
- 🏛 `…?numeroBio=164185` → **`LEROY S A`・`dateEngagement 2012-12-07`・`mixite: "Oui"`**
- 🏛 `…?numeroBio=148757` → **`SCE DU DOMAINE D AUVENAY`・`dateEngagement 1995-03-15`**
- 🔴 **`CDX-78` の第 2 経路（名前キー照会の偽陰性）を回避するため、`?nom=` ではなく `numeroBio`（RNE の `liste_id_bio` 由来）で引いた。SIRET も一致確認済み**
- 🏛 `https://certificat.ecocert.com/entreprise/5041E518-39F8-4D20-8125-9219C65CED7D` → **`DOMAINE LEROY`・`Agriculteur (production végétale), Fabricant & Transformateur`**
- 🏛 `https://certificat.ecocert.com/entreprise/ECB988E9-9648-423C-B8F3-8A02080EF333` → **`LEROY`・`Fabricant & Transformateur, Grossiste spécialisé`**
- 🏛 `https://certificat.ecocert.com/entreprise/9E464460-BBD1-4933-8131-D20EAA106301` → **`DOMAINE D'AUVENAY`**

**HVE 公式 annuaire（`CDX-78` 対策済み）**
- 🏛 `https://www.data.gouv.fr/api/1/datasets/annuaire-des-exploitations-certifiees-haute-valeur-environnementale/` → resource 一覧
- 🏛 🔴 `https://static.data.gouv.fr/resources/annuaire-des-exploitations-certifiees-haute-valeur-environnementale/20250730-125900/annuaire-des-exploitations-hve-juin-2025.csv`
  → **3,240,226 B・実測 25,330 行**
  🔴 **`grep` を使っていない。**UTF-8 デコードは `position 43` の `0xe9` で失敗し、**latin-1 で成功**。`csv.reader` で全走査した
  🔴 **陽性対照（アクセント含有行）7,450 件が正しく読めている**
  🔴 **`LEROY` / `AUVENAY` を含む行は 13 件、いずれもコート・ドール以外（Gard / Maine-et-Loire / Gironde / Marne / Allier）**

**INAO / 規制一次資料**
- 🏛 🔴 `https://extranet.inao.gouv.fr/fichier/PNOCDC-Fixin.pdf`
  → **436,011 B。`file` は `PDF document, version 1.4, 1 pages` と報告したが、`pdftotext -layout` で展開すると**実測 15 頁 / 46,098 文字****
  → **本文実読で AOC 名を確認: `CAHIER DES CHARGES DE L'APPELLATION D'ORIGINE CONTRÔLÉE « FIXIN »` ／ `Version n° 2.2 du 20/09/2010`**
  ⚠️ **全国異議申立手続版であり、旧値と新値を併記する。数値は引用していない**

**機関発行者（BIVB）**
- 🏢 `https://www.bourgogne-wines.com/robots.txt` → **`Disallow` 22 行を実読し尊重（該当 URL はいずれも Disallow 対象外）**
- 🏢 🔴 `https://www.bourgogne-wines.com/sitemap.xml` → **1,387,087 B・`<loc>` 実測 4,194 件。`leroy` 2 件（両方 `Fiona Leroy`）／ `auvenay` 0 件／陽性対照 `fixin` 11 件**
- 🏢 `https://www.bourgogne-wines.com/wine-and-terroir/bourgogne-and-its-appellations/fixin,2458,9253.html?&args=…` → **AOC Fixin の面積・収量・6 premiers crus・生産コミューン・供出温度を実読**

**RDAP（ドメイン真正性）**
- 🏛 `https://rdap.nic.fr/domain/domaine-leroy.fr` → **登録 `2025-05-02`**
- 🏛 `https://rdap.nic.fr/domain/maison-leroy.fr` → **登録 `2020-06-03`**
- 🏛 `https://rdap.nic.fr/domain/leroy.fr` → **登録 `2007-07-30`・registrant `ANO00-FRNIC`（匿名）**
- 🏛 `https://rdap.verisign.com/com/v1/domain/domaine-leroy.com` → **登録 `2000-03-06`・`Gandi SAS`**
- 🏛 `https://rdap.verisign.com/com/v1/domain/domaineleroy.com` → **登録 `2000-03-07`・`Gandi SAS`**
- 🏛 `https://rdap.verisign.com/com/v1/domain/maison-leroy.com` → **登録 `2024-05-18`・`GoDaddy.com, LLC`**
- 🏛 **陽性対照**: `rdap.nic.fr/domain/leflaive.fr` → **200**、`rdap.verisign.com/com/v1/domain/google.com` → **200**

**📄 Internet Archive（同一ドメインの旧公式サイト復元）**
- 📄 `http://web.archive.org/cdx/search/cdx?url=domaine-leroy.com*&…&limit=3000` → **3,000 行に到達（上限）・distinct digest 921**
- 📄 `…?url=domaine-leroy.com&…` → **171 行。最後の HTTP 200 は `20230828231857`、`20250319140551` 以降は 404**
- 📄 `…?url=domaineleroy.com*&…` → **614 行（2001-04-24 〜 2025-12-12）**
- 📄 `…?url=maison-leroy.com*&…` → 🔴 **わずか 4 行**（最古の HTML は `20240522072936`。ドメイン登録の 4 日後）
- 📄 `…?url=domaine-leroy.fr*&…` → **89 行、すべて 302 / robots.txt。実体サイトは存在しなかった**
- 📄 🔴 `http://web.archive.org/web/20050323142433id_/http://www.domaine-leroy.com/Default.htm` → **12,351 B。Domaine Leroy 所有畑リスト（2005 年版）**
- 📄 🔴 `…/20050412231521id_/http://www.domaine-leroy.com/GB_presentation.htm` → **14,091 B。同・英語版**
- 📄 🔴 `…/20140803172854id_/http://www.domaine-leroy.com/accueil/` → **54,248 B。沿革・農法・醸造・所有畑リスト（面積付き）・連絡先を実読**
- 📄 🔴 `…/20130416003454id_/http://www.domaine-leroy.com/homepage` → **37,256 B。同・英語版**
- 📄 `…/20050323090935id_/http://www.domaine-leroy.com/contact.htm` → **6,868 B**
- 📄 **陽性対照**: `…?url=leflaive.com*&limit=5` → **5 行**

**⚠️ 真正性未確認のため層を分けたもの（`✅` にしていない）**
- ⚠️ `https://domaine-leroy.fr/` → **HTTP 200・1,947 B の SPA シェル**
- ⚠️ `https://maison-leroy.com/` → **HTTP 200・2,785 B の SPA シェル**
- ⚠️ `https://domaine-leroy.fr/assets/index-B-iy5b4x.js` → **502,952 B**／`https://maison-leroy.com/assets/index-qnHbY9ih.js` → **407,803 B**
  ⚠️ **両バンドルを全文走査。9 桁 SIREN 0 件・mentions légales 0 件。GA ID は両者とも `G-0YVWCL4LGE`**
  ⚠️ 🔴 **参考情報として記録: `Fixin` は 2 バンドル中**1 回だけ**出現し、それは `maison-leroy.com` 側の `"2012 Fixin"` である。`domaine-leroy.fr` 側は 0 回。**これは §Overview ① の結論と同じ向きを指すが、真正性未確認のため**結論の根拠には使っていない****
- ⚠️ `http://domaine-leroy.com/` / `https://domaineleroy.com/` → **OVH `Site not installed`（404）**

**THÉSEUS 内部（読み取りのみ）**
- 🔍 `migration/out/export/db_wine_canonical.json`（**928 レコード / distinct producer 383**）—— **読み取りのみ。書き換えていない**
- 🔍 `research/out/t-01/mapping.json`（**159,617 B**）—— line 936 の項目を確認。**読み取りのみ**
- 🔍 `research/out/t-01/inventory.json`（**768 行**）—— index 543 の原文を確認
- 🔍 `research/store/t-01/shells.json`（**1,047 件 / 参照 source line 620 種**）—— line 936 の不在を確認
- 🔍 `/Users/akiomatsumoto/Desktop/obp_intake_20260804/obp_intake_normalized_20260804.json`（**704 行**）—— 節内 164 行の `_parts.label` 対照を実測

### 🔴 TTB COLA —— 本セッションで自ら実測した結果

| # | 経路 | 結果 |
|---|---|---|
| **陽性対照** | `GET https://www.ttb.gov/` | ✅ **HTTP 200 / 118,519 B / `<title>Home | TTB: Alcohol and Tobacco Tax and Trade Bureau</title>`** |
| 1 | `GET https://ttbonline.gov/colasonline/publicSearchColasBasic.do` | 🔴 **HTTP 200 だが実体は 44,499 B の bot 防御ページ。`window["bobcmn"]` / `TSPD_101` / `captcha` を含み、検索フォームは返らない** |

🔴 **判定: COLA は取得できなかった（challenge 到達）。**🔒 **これを「この生産者は TTB に登録が無い」と読んではならない。「経路が challenge を返した」だけである。CAPTCHA は解いていない。回避も試みていない。**
🔍 **`CDX-46` / `D-2026-08-08-07` の「session-scoped」に整合する: 同一セッション内で `www.ttb.gov` は開き `ttbonline.gov` は閉じた。他バッチ・他エージェントの状態は継承していない。**

### ⚠️ 意図的に取得しなかった URL（`CDX-45`）

🔴 **本 run では、ToS が複製を禁じるために取得を見送った URL は**無い**。**
🏢 **BIVB については `robots.txt` の `Disallow` 22 行を実読し、取得した 2 URL がいずれも対象外であることを確認した上で取得した。**
🏛 **INAO / data.gouv.fr / recherche-entreprises / Agence Bio / Ecocert / RDAP はいずれも公的またはオープンデータの公開エンドポイントである。**

### 📄 Internet Archive の使用方針（Akio 判断待ちの論点についての本書の立場）

🔴 **本書は Internet Archive を**全面的に使った**。理由を明示する:**
1. 🔴 **復元対象は `domaine-leroy.com` ——**造り手自身が 2000 年に取得し 2005〜2023 年に運用していたドメイン**である（🏛 RDAP と 📄 CDX で確認）。第三者サイトの復元ではない。**
2. 🔴 **当該旧サイトに ToS 頁は存在しなかった。**アーカイブされた全 HTML URL 139 件を列挙して確認した。フッターにあるのは連絡先と CNIL 準拠の個人情報条項（`Conformément à la loi sur la protection des informations nominatives…`）のみで、複製を禁じる条項は無い。**
3. 🔴 **したがって「制限的 ToS 下のアーカイブ」という論点は、本件には**そもそも発生していない**。**
⚠️ **Akio の裁定は依然として保留中である。本書はこの 1 件で先例を作ったつもりはなく、「ToS が無かったから取得した」だけである。**

---

## Confidence

🔴 **Confidence: Medium-High ／ 完成度の見積り = 78 %**

🔴 **本ドシエは、事前に「失敗が予測された」producer である（有名・高価・沈黙）。結果は**予測に反して bar を超えた**。何が効いたかを正確に述べる:**

| 効いたもの | 効き方 |
|---|---|
| 🔴 📄 **Internet Archive による**造り手自身の旧公式サイト**の復元** | 🔴 **これが単独で最大の寄与である。所有畑リスト（面積付き・2 版）・沿革・農法・醸造・DRC 経緯・高島屋出資のすべてがここから来た。**この 1 本が無ければ本書は間違いなく sub-bar だった** |
| 🏛 **INSEE/RNE** | 🔴 **法人の分離（`01.21Z` vs `46.34Z`）、役員連鎖、高島屋の法人役員としての実在、DRC の無限責任社員としての Bize (Leroy)。Batch 21 と同じく最も安定した層** |
| 🏛 **Agence Bio ＋ Ecocert** | 🔴 **認証開始日 2 つ（1995-03-15 / 2012-12-07）が、ヴィンテージ罠を**決定的に**解いた。`mixite` フラグも効いた** |
| 🏛 **HVE annuaire** | ⚠️ **陰性のみ。ただし `CDX-43`（同名別事業者 13 件）の材料としては有用だった** |
| 🏛 **INAO cahier des charges** | 🔴 **ラベル判定（第 XII 章）と生産コミューン 2 つ（Fixin / Brochon）で効いた。数値は使えなかった** |
| 🏢 **BIVB** | ⚠️ **アペラシオンの一般記述には効いた。**生産者としての Leroy には完全に沈黙している（sitemap 4,194 件中 0 件）** |
| ⚠️ **TTB COLA** | 🔴 **0 寄与。challenge で停止** |

🔴 **「機関が代弁するか」という Batch 21 の仮説について:**
🔴 **本件では**機関は代弁していない**。BIVB も HVE も Leroy を持たない。にもかかわらず bar を超えた。**
🔴 **したがって本件は仮説の**反例ではなく、境界事例**である。代弁したのは機関ではなく「**造り手自身の過去の声が、公的に検証可能な形（同一ドメイン＋ RDAP）で保存されていたこと**」である。**
🔴 **Sylvain Cathiard（Batch 21 の sub-bar 例）との差はここにある。Cathiard は `sylvain-cathiard.com` の CDX が全履歴 11 行・パーキング頁のみで、**保存されるべき声が最初から無かった**。Leroy は声を出していて、それを畳んだ。**畳んだ声は復元できるが、出さなかった声は復元できない**。**
→ 🔴 **仮説の精緻化として提案する（番号は開かない）: 予測子は「機関が代弁するか」ではなく「**検証可能な一次発信が、どの時点であれ存在したか**」ではないか。**

**未達の 22 % の内訳:**
- ❌ **ラベル現物の文字列（TTB challenge・造り手サイト閉鎖）** —— 最大の欠落
- ❌ **Maison Leroy 側の醸造・熟成・買付先の一次記述** —— 本件のボトルの主体なのに、造り手の記述が Domaine 側しか残っていない
- ❌ **2009 年ヴィンテージ固有の数値** —— 収穫日・アルコール度・生産本数すべて不明
- ❌ **Domaine d'Auvenay の所有畑リスト**
- ❌ **持分比率（高島屋 1/3・DRC 半分）の公的確認** —— フランスの登記は公表しない。原理的に到達不能

🔴 **70 % bar 判定: クリア。**Identity / Overview / Location / **Farming** / OBP 行に結び付く Important Cuvées / Staff Notes 芯 3 点 / ⚠️ must-not-say / Sources / Open Questions がすべて埋まっており、**かつ最も間違えやすい 2 点（どちらの Leroy か・有機と言ってよいか）が一次資料で決着している**。**

---

## Open Questions

1. 🔴 **Fixin 2009 の瓶に実際に何と刷られているか。**
   🔴 **「Domaine Leroy ではない」は 📄 所有畑リスト 2 版で閉じた。「Maison Leroy である」は極めて強い推定だが、瓶の `mise en bouteille` 表記による直接確認は取れていない。**
   **決着させる方法: ① TTB COLA（`ttbonline.gov` が開いた session で `LEROY` / `FIXIN` を検索し、`brand name` と `bottled by` 欄を読む）。② `LEROY S A` の Ecocert 証明書 PDF に品目リストがあれば AOC 名が載る可能性がある（本 run では未取得）。**
   ⚠️ **`CDX-46` に従い、次に試すエージェントは COLA の状態を本書から**継承してはならない**。自分で probe すること。**

2. ⚠️ 🔴 **`domaine-leroy.fr`（2025-05-02 登録）と `maison-leroy.com`（2024-05-18 登録）は Leroy 自身のものか。**
   ⚠️ **判定不能のまま残す。**否定側の証拠: mentions légales 皆無・SIREN 皆無・法人が違うのに GA ID/favicon/IP が同一・Lovable のメタが除去されず残存・26 年保有の Gandi ドメイン 2 本は空のまま。**肯定側の証拠: 内容に旧公式サイト由来と思われる正確な区画面積が含まれる。**
   **決着させる方法: ① mentions légales / CGV 頁の有無を SPA ルーティングごと確認する。② `LEROY S A` に直接照会する（本書の範囲外）。**

3. ⚠️ **Domaine Leroy はビオディナミの**認証**（Demeter / Biodyvin）を持つか。**
   📄 **造り手が書くのは実践（`cultivées en Bio-dynamie`）であって認証ではない。🏛 Agence Bio / Ecocert が示すのは**有機**認証（1995-03-15）だけである。Demeter / Biodyvin の公式ディレクトリは本 run で照会していない。**

4. ⚠️ **Domaine d'Auvenay の所有畑リスト。**
   🔍 **canonical は 5 件（Bâtard / Chevalier / Criots-Bâtard / Mazis / Bonnes-Mares）を持つが、造り手側の裏付けが無い。旧公式サイトは Domaine d'Auvenay の畑を列挙していない。**

5. ⚠️ **AOC Fixin の 2009 年当時の基準収量。**
   🏛 **取得できた cahier des charges は 2010 年の異議申立版で、旧値と新値（`40 50` / `45 57`）を併記する。取消線が判定できないため数値を書かなかった。**
   **決着させる方法: BO-AGRI で 2009 年以前に施行されていた版（`décret` ベース）を取得する。**

6. ⚠️ 🔍 **canonical `leroy-fixin-2009` の `aging: "18 months barrel"` / `points: 91` / `drinking_window` の出典。**
   🔍 **canonical にも matcher にも出典の記録が無い。造り手起源であるという証拠は得られていない。本書はこれらを事実として採用していない。**

7. ⚠️ **`leroy-bonnes-mares` / `leroy-mazis-chambertin` は Domaine Leroy の畑か。**
   📄 **2005・2014 の所有畑リストのどちらにも無い。canonical には同名クリュが `Domaine d'Auvenay` 側にも別に存在する。** → §Canonical Conflict ②

8. ⚠️ **`LEROY S A` の `date_creation 1955-01-01` と、Lalou Bize-Leroy が事業に入った 1955 年は同一の出来事か。**
   ⚠️ **一致は示唆的だが、INSEE の `date_creation` は登記上の値であり、家業の創始（1868）とも一致しない。断定しない。**

9. ⚠️ **旧公式サイトのフッター住所 `21 190 Meursault` と 🏛 登録の `21190 AUXEY-DURESSES` の食い違い。**
   ⚠️ **郵便番号 21190 は両コミューンを含む。どちらが「正」かは決めていない。**
