# Domaine Denis Bachelet

> **Research Layer / status: `research_in_progress` / published: false / canonical 昇格判断は未実施**
> 🔍 **canonical にこの生産者のレコードは 2 件存在する。928 レコードの export 全体を機械走査し、
> `producer` 欄の完全一致（`Domaine Denis Bachelet`）で **2 件**、レコード全文（JSON 全体）への部分一致で文字列 `bachelet` を持つのは **7 件**
> であることを実測した。差の 5 件はすべて `Domaine Bachelet-Monnot`（別ドメーヌ）である。OBP は 2 行。**
> 🔒 **canonical も `REGISTER.md` も intake も matcher も `migration/` も `docs/state/` も一切書き換えていない。**
>
> **レイヤー記号（混ぜない）**
> `✅` **生産者自身の公式資料で確認** —— 🔴 **本ドシエでは 1 件も使えていない。理由は下記①。**
> `📄` **生産者著作だが現行サイトから消えている資料（Internet Archive 経由）** —— 🔴 **本ドシエでは 0 件。CDX に 1 件も存在しない。**
> `🏛` **公的登録簿／規制一次資料** —— **INAO 公示 AOC « Côte de Nuits-Villages » 明細書／同 « Gevrey-Chambertin » 明細書／
>    `recherche-entreprises.api.gouv.fr`（INSEE・RNE）／Agence Bio opendata／TTB Public COLA Registry／AFNIC RDAP・Verisign RDAP・
>    Identity Digital RDAP／Internet Archive CDX**
> `🏷` **輸入者・小売・評論の資料** —— 🚫 **本ドシエは 1 件も採用していない。キャッシュのみ（`IMPORTER_…`）。**
> `⚠️` **出典間で食い違い／出典が沈黙している／未確認**
> `🔍` THÉSEUS DB / OBP intake から機械的に導出
> `❓` 未解決 ／ `🖋` Akio's Insight。**Akio 専用。他者は書かない・書き換えない**
>
> 更新: 2026-08-08 ／ 🔴 **一次資料 URL: 存在しない（下記①の不在証明を参照）**
> 走査元: 🔴 **`robots.txt` → `sitemap_index.xml` の走査は**実行できなかった**。走査対象となるサイトが無いからである。
> 代わりに **候補ドメイン 22 本の DNS 総当たり ＋ RDAP 3 件 ＋ Internet Archive CDX 5 ホスト ＋ Agence Bio 2 経路 ＋
> INSEE/RNE 6 クエリ ＋ INAO 明細書 2 本（実 PDF・13 頁/14 頁）＋ TTB COLA 3 クエリ** を回した。**すべてに陽性対照を付けた。**
> 🔴 **`robots.txt` / ToS の所見：本生産者のサイトが存在しないため、`CDX-45`（ToS が robots.txt より厳しい）は
> **本件では成立しようがない**。Batch 19 でこれまで 2 度（Bollinger・Colgin）発動しているが、本件は 3 度目にはならない。**
> ⚠️ 🔴 **ただし `ttbonline.gov/robots.txt` は Imperva に阻まれて**取得できていない**（§Sources）。TTB の robots.txt の内容は不明のまま、
> 通常のブラウザ操作で公開検索画面と COLA 詳細頁のみを閲覧した。挑戦（CAPTCHA）は **1 度も回避していない**。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ① —— この生産者に公式サイトは存在しない。しかも「Domaine Bachelet」を名乗るドメインは
> 3 本とも**別人のもの**である。`CDX-43` が、これまでで最も鋭い形で発動した。**
>
> 🏛 🔴 **候補ドメイン 22 本を DNS で総当たりした結果、`denis-bachelet.{com,fr,net,wine}` `denisbachelet.{com,fr,net}`
> `domaine-denis-bachelet.{com,fr,net,wine}` `domainedenisbachelet.{com,fr}` `bacheletdenis.fr` `gevrey-bachelet.fr`
> `domainebachelet.net` は**すべて NXDOMAIN** である。**
> 🏛 🔴 **解決した 4 本は、いずれもこの生産者のものではない ——**
> | ドメイン | 実体 | 判定 |
> |---|---|---|
> | 🔴 **`domaine-bachelet.fr`** | 🏛 **AFNIC RDAP の `registrant` は **`Domaine Jean-Claude Bachelet et Fils` / `1, rue de la Fontaine, 21190 Saint-Aubin` / `mail@jcbachelet.com`**。登録 `2013-03-08`。`http://` は `www.domainebachelet.fr` へ 301** | 🔴 **別人（Saint-Aubin）** |
> | 🔴 **`domainebachelet.fr` / `.com`** | 🏛 **同一 registrant（Domaine Jean-Claude Bachelet et Fils）。`<title>` は **`Jean-Claude Bachelet \| Saint-Aubin • Bourgogne`**** | 🔴 **別人（Saint-Aubin）** |
> | 🔴 **`bachelet.wine`** | 🔴 **同じく `www.domainebachelet.fr` へ転送される** | 🔴 **別人（Saint-Aubin）** |
> | ⚠️ **`domaine-bachelet.com`** | 🏛 **Verisign RDAP：登録 `2025-05-02`、NS は `NS43/44.DOMAINCONTROL.COM`（GoDaddy）。本文は 114 バイトの `window.location.href="/lander"` のみ** | ⚠️ **パーキング／売却用ページ。サイト真正性ゲートの「domain-for-sale page」型** |
>
> 🔴🔴 **ここが決定的である —— 🏛 公的登録簿におけるこの生産者の**商号は文字どおり `DOMAINE BACHELET`** である（SIREN `424004547`）。
> つまり「登記商号で検索する」「ドメイン名で同定する」のどちらをやっても、**Saint-Aubin の別の Bachelet に着地する**。
> `domaine-roumier.fr` が別の Roumier のものであった Batch 17 の先例と**完全に同型**であり、しかも今回は
> 「登記商号そのものが罠になる」という一段深い形をとっている。**
> 🏛 🔴 **`domainebachelet.fr` の `<meta name="author">` は **`Domaine Bachelet`** と書かれている。名前だけで採用していれば確実に誤っていた。**
> → 🔴 **本書はこの 4 本をすべて `📄` にも `✅` にも昇格させていない。サイト真正性ゲート（`D-2026-08-05-09`）で**全部落とした**。**
>
> 🏛 🔴 **Internet Archive CDX を 5 ホスト（`denis-bachelet.com*` `denisbachelet.com*` `domaine-denis-bachelet.com*`
> `denis-bachelet.fr*` `domainedenisbachelet.com*`）に対して回したが、**返り値は 5 本とも 0 行**である。
> 陽性対照として `philipponnat.com*` を投げると 2001 年からのスナップショットを正しく返す。**
> → 🔴 **「消えたサイト」でもない。**この生産者は web に一度も出ていない。****
>
> 🏛 🔴 **Agence Bio opendata も同じ結論を裏づける —— `?siret=42400454700016` は `nbTotal: 0`。
> `?nom=bachelet` は 8 件を返すが、`21220`（Gevrey-Chambertin）の事業者は **1 件も含まれない**（陽性対照成立）。
> したがって `siteWebs` 経由の公式サイト発見ルートも塞がっている。**
> 🏛 **INSEE の事業所レコードの `liste_id_bio` も `null` である。**
> → 🔴 **有機認証は**取得していない**（＝「取得したが停止した」Bachelet-Monnot とは状態が違う）。**
>
> → 🔴🔴 **結論：本ドシエは `✅` レイヤーを **1 件も持たない**。Batch 8 の Roulot / Niellon、Batch 5–8 の Bachelet-Monnot と同型の
> **「不在を証明して止める」ドシエ**である。パディングはしていない。輸入者・評論資料で穴を埋めてもいない。**
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ② —— 行 1 の `match_state: exact` / `confidence: 1.0` は **誤りである**。
> 根拠にされている「名称トークン集合一致」が、AOC を定義している語を捨てて作られている。**
>
> 🔍 **行 1 の evidence 逐語：`名称トークン集合一致: 'cote de nuits' ≡ 'Côte de Nuits-Villages'`。**
> 🔴 **この `≡` は成り立たない。両者は**同じ種類の名前ですらない**。**
>
> 🏛 🔴 **INAO 公示 AOC « Côte de Nuits-Villages » 明細書（実 PDF・13 頁・411,669 B・`md5 1232f816222a36c1b9614422f86d7e83`）
> 第 IV 章 1° が逐語でこう定める ——**
> 🏛 **「**La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire des communes
> suivantes du département de la Côte-d'Or : **Brochon, Comblanchien, Corgoloin, Fixin et Premeaux-Prissey**.**」**
> → 🔴 **`Côte de Nuits-Villages` は **5 コミューンだけ**の AOC である。そして **`Gevrey-Chambertin` はその 5 つに入っていない**。**
> 🏛 🔴 **一方 `Côte de Nuits` という名称の AOC は**存在しない**。同明細書 第 I 章 II 項が認める代替名称は
> 「**L'appellation d'origine contrôlée « Côte de Nuits-Villages » peut être remplacée par l'appellation « Vins fins de la Côte de Nuits ».**」
> の 1 つだけであり、`Côte de Nuits` 単独は含まれない。`Côte de Nuits` は**地域名（sous-région）**であって呼称名ではない。**
> 🏛 **AOC 制定は `décret du 31 juillet 1937`。白・赤の両方が認められる（`vins tranquilles blancs ou rouges`）。**
>
> 🔴 **したがって matcher がやったのは「トークン集合の一致」ではなく、**AOC を AOC たらしめている語 `Villages` を落として
> 地域名と呼称名を同一視する**という操作である。Batch 18 で `$580` の村名ワインを Premier Cru に見せた
> `confidence 1.0` `exact` と、**同じ包含ショートカット**である。**
> 🔴🔴 **`confidence: 1.0` は「canonical と一致した」ですらなく、「一致するように文字列を削った」に近い。**
>
> ⚠️ 🔴 **ただし本書は「行 1 のレコードが間違っている」とも言わない。言えるのは以下である ——**
> - 🔍 **canonical `bachelet-cote-de-nuits-2006` は `name: "Côte de Nuits-Villages"` / `subregion: "Côte de Nuits"` /
>   `classification: "Côte de Nuits-Villages"` / `vintage: "2006"` を持ち、レコード自体は内部整合している。**
> - 🔴 **メニューの印字 `Côte de Nuits` は、canonical の **`name` ではなく `subregion`** と一致している。**
> - 🔴 **そして「Denis Bachelet が `Côte de Nuits-Villages` を実際に造っているか」「2006 年のそれが実在するか」を、
>   **生産者著作の資料でも公的資料でも確認できなかった**（蔵の資料が 1 件も存在しないため）。**
> - 🏛 🔴 **TTB COLA の 24 件のうち、`Fanciful Name` に `CÔTE DE NUITS` も `CÔTE DE NUITS-VILLAGES` も **0 件**である
>   （ただし 24 件中 19 件は `Fanciful Name` が空欄なので、これは弱い証拠にすぎない）。**
> → 🔴 **本書の判定：**`exact` は**誤り**である。正しい状態は `candidate` か `unresolved` であって `exact` ではない。**
> **レコードが正しい可能性は残るが、それを支える証拠は現時点で**ゼロ**であり、`confidence 1.0` を支えるものは何一つ無い。**
>
> ⚠️ 🔴 **補助的だが重要な事実：Gevrey-Chambertin は `Côte de Nuits-Villages` の **`aire de proximité immédiate`**
> （醸造・élaboration・élevage について例外的に認められる区域）の Côte-d'Or 県リストに**明記されている**。
> したがって「Gevrey に蔵を構えたまま Côte de Nuits-Villages を仕込む」ことは規定上まったく正規である
> （Bachelet-Monnot × Puligny と同じ構図）。**畑がどこかは別問題であり、本書は確認できていない。****
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ③ —— 行 2 は **gap ではなく unreachable** である。しかも matcher の evidence 文字列が**事実として誤っている**。**
>
> 🔍 **行 2 の evidence 逐語：`'Domaine Denis Bachelet' の canonical キュヴェ 2 件に一致無し: 'gevrey chambertin'`。**
> 🔴🔴 **ところが canonical には `bachelet-gevrey-1991` が実在し、その `name` は **`Gevrey-Chambertin Vieilles Vignes`**、
> `vintage` は **`1991`**、`subregion` は `Gevrey-Chambertin` である。メニューの印字（`Gevrey-Chambertin` / `1991`）と
> **appellation もヴィンテージも一致している**。**
> 🔴 **「一致無し」なのは、キュヴェ文字列の**内側**に `Vieilles Vignes` という 2 語が余分に入っているからだけである。**
>
> 🔴🔴 **ここで 2 行の扱いが**真っ向から矛盾している**ことに注意する ——**
> | 行 | 印字 | canonical `name` | トークン関係 | matcher の判定 |
> |---|---|---|---|---|
> | **行 1** | `Côte de Nuits` | `Côte de Nuits-Villages` | **印字 ⊂ canonical（1 語不足）** | 🔴 **`exact` / `1.0`** |
> | **行 2** | `Gevrey-Chambertin` | `Gevrey-Chambertin Vieilles Vignes` | **印字 ⊂ canonical（2 語不足）** | 🔴 **`unresolved` / `0.0`** |
> → 🔴 **同じ生産者の同じ形状の 2 行に、**正反対の判定**が付いている。片方は語を落として一致させ、もう片方は落とさなかった。
> どちらが正しいかという以前に、**一貫していない**。**
> 🔒 **matcher のコードは開いていない（ブリーフ規則 8）。挙動の記述にとどめる。** → §Canonical Conflict ②
>
> 🔴🔴 **そして gap / unreachable の判定は**load-bearing** である。**
> ⚠️ 🔴 **`bachelet-gevrey-1991` を「無い」とみなして `Gevrey-Chambertin 1991` を新規作成すると、**同じ生産者・同じ呼称・同じ年の
> レコードが 2 件になる**。Laurent-Perrier で確立し Hubert Lamy で再確認された重複生成そのものである。**
> 🔴 **本書の判定：**行 2 は unreachable である。新規レコードを作ってはならない。****
>
> ⚠️ 🔴 **ただし「`bachelet-gevrey-1991` に解決してよい」とも本書は言わない。理由は 1 つ、決定的である ——**
> 🏛 🔴 **TTB COLA が、この蔵の米国ラベルに **`Vieilles Vignes` を冠する銘柄と冠さない銘柄が別々に存在する**ことを示している。**
> | TTB ID | Fanciful Name | Brand Name | 承認日 |
> |---|---|---|---|
> | `23164001000028` | 🔴 **`VIEILLES VIGNES`** | `DOMAINE DENIS BACHELET` | 2023-06-15 |
> | `23181001000048` | 🔴 **`VIELLES VIGNES`**（🔴 `I` 欠落。COLA 側の綴り誤り） | `DOMAINE DENIS BACHELET` | 2023-07-07 |
> | `23151001000048` | **`LES CORBEAUX VIEILLES VIGNES`** | `DOMAINE DENIS BACHELET` | 2023-06-02 |
> | `23220001000042` | **`LES CORBEAUX`** | `DOMAINE DENIS BACHELET` | 2023-08-11 |
> | `23220001000040` | 🔴 **（空欄）** | `DOMAINE DENIS BACHELET` | 2023-08-11 |
> → 🔴 **`Vieilles Vignes` は独立した銘柄名として証明書に載る。すなわち **`Vieilles Vignes` は単なる修飾語ではなく、
> 別ラベルを構成する**。メニューの `Gevrey-Chambertin` が VV なのか非 VV なのかは、**現物ラベルを見ないと決まらない**。**
> 🏛 🔴 **なお `Vieilles Vignes` は INAO 明細書上の規制用語ではない —— « Gevrey-Chambertin » 明細書（14 頁）と
> « Côte de Nuits-Villages » 明細書（13 頁）の全文を機械検索した結果、`vieilles` の出現は **両方とも 0 件**である。
> 商業表示であって法定表示ではない。**
> → 🔴 **本書は行 2 を**解決しない**。「unreachable であり、既存レコードの候補は 1 件（`bachelet-gevrey-1991`）だが、
> VV / 非 VV の分岐は未決」というのが機械的に正確な状態である。** → Open Questions 1
>
> ---
>
> 🔴🔴 **本ドシエ最大の収穫 ④ —— 1991 年産に現代のデータを投影してはならない。canonical は**すでにそれをやっている**。**
>
> 🔍 🔴 **canonical `bachelet-gevrey-1991` と `bachelet-cote-de-nuits-2006` は、`aging` が**一字一句同じ**である ——
> 両方とも `"18 months barrel (30% new oak)"`。**別のワインの、15 年離れたヴィンテージが、同じ醸造数値を持っている。****
> 🔴 **これは Roumier 型（現代の記述を過去のヴィンテージに転写する）の教科書的な実例である。Hubert Lamy で再発火した型が、
> 今度は **canonical の中に最初から埋め込まれた形**で出てきた。**
> 🏛 🔴 **しかも本調査は、この 2 件の `aging` `winemaking` `grapes` `points` `tasting` `terroir` を裏づける一次資料を
> **1 件も発見していない**。生産者の資料が存在しないのだから、発見しようがない。**
> 🔴 **`terroir_en` の `"Jadda soils around the Combe de Gevrey"`（和文「ジャダ土壌」）に至っては、
> 本調査が参照した 2 本の INAO 明細書にも、いかなる公的資料にも**現れない語**である。** → §Canonical Conflict ④
> 🏛 🔴 **1991 年という年について公的登録簿が言えることは 1 つだけである ——
> `DOMAINE BACHELET`（SIREN `424004547`）の登記は **1999-05-01**、`DENIS BACHELET`（SIREN `349338939`）の登記は **1986-05-19**。
> **1991 年当時どちらの法人で造られたのかは、登記からは読み取れない。****
> ⚠️ 🔴 **「Denis Bachelet は 1983 年に継承した」という広く流布した年号を、本書は**採用しない**。
> 登録簿にある最も古い Denis Bachelet 関連の日付は **1986-05-19** であり、1983 年を裏づける一次資料を本調査は得ていない。**
>
> ---
>
> 🔴 **`CDX-43` の全数測定 —— 姓 `Bachelet` の NAF `01.21Z`（Culture de la vigne）法人は **21 件**。分離は SIRET 粒度でのみ成立する。**
> 🏛 🔴 **同じ Gevrey-Chambertin（INSEE `21295`）に、**別の Bachelet 栽培法人が実在する** ——
> `BERNARD BACHELET`（SIREN `305530636` / SIRET `30553063600011` / `54 ROUTE DE BEAUNE, 21220 GEVREY-CHAMBERTIN` / NAF `01.21Z` / 稼働中）。
> Denis Bachelet の siège から直線で約 300 m である。**姓＋村名でも分離しない。**
> 🏛 🔴 **`Bachelet-Ramonet`（Chassagne-Montrachet）は **2 法人**が同一住所 `11 rue du Parterre, 21190` に同居する ——
> `DOMAINE BACHELET-RAMONET`（SIREN `310370077`）と `DOMAINE BACHELET-RAMONET PERE ET FILS`（SIREN `429240302`）。
> 両方とも SAS、両方とも稼働中、両方とも代表は `BONNEFOY (BACHELET) Marie-Paule`。**
> 🏛 🔴 **`Denis Bachelet` という商号の法人は登録簿全体で **4 件**あるが、うち Gevrey のもの以外は
> 水産養殖（`03.11Z` / 50310 Saint-Marcouf）、農業（36110 Levroux）、警備（62221 Noyelles-sous-Lens）である。
> **NAF `01.21Z` に `DENIS BACHELET` という商号の法人は 1 件も存在しない**（Gevrey の栽培法人の商号は `DOMAINE BACHELET`）。**
>
> ---

## Identity

| | |
|---|---|
| **OBP 印字（producer heading）** | 🔍 **2 行とも `Denis Bachelet`。表記ゆれ 0。`source_quality_flags` は 2 行とも空配列** |
| **Canonical Name** | 🔍 **`Domaine Denis Bachelet`**（2 レコードとも。表記ゆれ 0） |
| ⚠️ 🔴 **生産者自身の表記** | ⚠️ 🔴 **確認できていない。**生産者著作の資料（サイト・fiche technique・ラベル画像）を **1 件も入手できなかった**（上記①） |
| ⚠️ 🔴 **ラベル上のブランド名** | ⚠️ 🔴 **実読していない。**🔒 **TTB COLA の `publicFormDisplay`（ラベル画像が付く唯一の経路）は 3 回とも Imperva の CAPTCHA が返り、回避は一切行っていない**<br>🏛 🔴 **ただし COLA の**申告値**としては読めた —— 24 件中 **23 件の `Brand Name` が `DOMAINE DENIS BACHELET`**、1 件（`13058001000398` / 2013 承認 / `Wine Vintage: 2002`）が **`DENIS BACHELET`**<br>⚠️ **`Brand Name` は輸入者が申告する欄であり、生産者の言葉ではない。🏛 レジスタ値として扱う** |
| 🔴 **法人名（SIRET 粒度）** | 🏛 🔴 **栽培・醸造の主体＝`DOMAINE BACHELET`**<br>🏛 **SIREN `424004547` ／ **SIRET `42400454700016`**（siège・`etat A`）／ NAF `01.21Z`（Culture de la vigne）／ nature juridique `5499` ／ `date_creation` `1999-05-01` ／ 事業所 1・開設 1 ／ tranche_effectif `02` ／ `liste_idcc: ["7024","8262"]`**<br>🏛 **所在 `RUE DE LA PETITE ISSUE, 21220 GEVREY-CHAMBERTIN`（commune INSEE `21295`）／ `47.227166, 4.984563`**<br>🔴🔴 **登記商号に `DENIS` の語は**入っていない**。canonical の `Domaine Denis Bachelet` とも OBP の `Denis Bachelet` とも一致しない** |
| 🔴 **同一人物の別法人** | 🏛 **`DENIS BACHELET` ／ SIREN `349338939` ／ SIRET `34933893900029` ／ NAF **`68.20B`**（不動産賃貸）／ `entrepreneur individuel` ／ `date_creation` **`1986-05-19`** ／ 同じ `RUE DE LA PETITE ISSUE, 21220`**<br>🔴 **すなわち Gevrey の「Denis Bachelet」は**栽培法人（1999 年）と個人事業（1986 年）の 2 本立て**である。畑の保有主体は登記からは判別できない** |
| ⚠️ 🔴 **`date_debut_activite` の罠** | ⚠️ 🔴 **2 法人とも事業所の `date_debut_activite` が **`2008-01-01`** である（`date_creation` は 1999-05-01 と 1986-05-19）。**<br>🔴 **Bachelet-Monnot でも同じ `2008-01-01` が観測されている。**これは事業の開始日ではなく INSEE 側の一括日付である疑いが強い。年号として引用しない** |
| 🔴 **経営者** | 🏛 **`BACHELET, DENIS`（**1963 年 9 月**生）／ qualité `Gérant`**<br>🏛 🔴 **`BACHELET, NICOLAS THIBAUT ROGER`（**1988 年 5 月**生）／ qualité `Gérant`**<br>🔴 **＝ gérant は **2 名**である。RNE 最終更新 `2024-05-18`。**⚠️ **2 人の続柄は登記に書かれていない。「親子」と本書は断定しない** |
| ⚠️ 🔴 **同名・近名の別法人（`CDX-43`）** | 🏛 🔴 **`BERNARD BACHELET` ／ SIREN `305530636` ／ SIRET `30553063600011` ／ **`54 ROUTE DE BEAUNE, 21220 GEVREY-CHAMBERTIN`** ／ NAF `01.21Z` ／ 稼働中。**同じ村の別の栽培者****<br>🏛 **`DOMAINE BACHELET-RAMONET`（SIREN `310370077`）と `DOMAINE BACHELET-RAMONET PERE ET FILS`（SIREN `429240302`）—— **Chassagne-Montrachet `11 rue du Parterre` に 2 法人が同居**、代表はいずれも `BONNEFOY (BACHELET) Marie-Paule`（1957-08 生）と `BONNEFOY Alain`（1961-07 生）**<br>🏛 **`SCEA DOMAINE JEAN CLAUDE BACHELET ET FILS`（SIREN `449564764` / Saint-Aubin `21190`）—— 🔴 **`domaine-bachelet.fr` `domainebachelet.fr/.com` `bachelet.wine` の 3〜4 本を保有する当事者****<br>🏛 **`DOMAINE BACHELET-MONNOT`（SIREN `481461374` / SIRET `48146137400011` / EARL / `15 GRANDE RUE, 71150 DEZIZE-LÈS-MARANGES` / commune INSEE `71174`）—— 🔴 **本ドシエの事前チェック対象。§Canonical Conflict ①で決着済み**<br>🏛 **NAF `01.21Z` の `Bachelet` 法人は全国で **21 件**（実測・全列挙は §Sources）** |
| 🔴 **ドメイン** | 🔴🔴 **保有していない。**候補 22 本の DNS 総当たりで、この生産者に帰属するドメインは **0 件**<br>🏛 **解決した 4 本はすべて別人／パーキング（冒頭①の表）**<br>🏛 **Internet Archive CDX も 5 ホストで 0 行（陽性対照 `philipponnat.com*` は正常に返る）** |
| 🔴 **`CDX-40` チェック** | 🔴 **canonical の producer 文字列 `Domaine Denis Bachelet` は、**登記商号（`DOMAINE BACHELET`）とも OBP 印字（`Denis Bachelet`）とも一致しない**。<br>🏛 🔴 **ただし**証拠経路が完全に無いわけではない** —— TTB COLA の 24 件中 23 件が `Brand Name` に逐語で `DOMAINE DENIS BACHELET` を持つ。<br>→ 🔴 **判定：`Louis Liger-Belair` 型の完全な source-string-orphan では**ない**。ただし証拠は **輸入者が申告した米国側レジスタ値 1 経路のみ**であり、<br>**生産者自身の資料（ラベル・レターヘッド・mentions légales）による裏づけは 0 件**である。**`CDX-40` は「陽性寄りのグレー」**とする** |
| 🔍 **canonical id** | 🔍 **2 件：`bachelet-cote-de-nuits-2006` ／ `bachelet-gevrey-1991`**<br>🔴 **OBP 2 行に対して canonical 2 件。過大でも過少でもない（Philipponnat の 2 行 vs 12 件とは対照的）** |
| 🔴 **有機・環境認証** | 🏛 🔴 **無し。**Agence Bio opendata に `siret=42400454700016` で `nbTotal: 0`、`nom=bachelet` の 8 件に `21220` は 0 件（陽性対照成立）。INSEE 事業所の `liste_id_bio` も `null`、`complements.est_bio` も `false`<br>🔴 **Bachelet-Monnot の `ARRETEE`（＝取ってから止めた）とは状態が違う。**こちらは最初から登録していない**<br>⚠️ **HVE / Terra Vitis / Demeter / Biodyvin については照会しておらず、「取得していない」とは言わない** |

---

## Overview

🏛 **フランス、ブルゴーニュ、Côte-d'Or 県、コート・ド・ニュイの Gevrey-Chambertin（INSEE `21295`）。
`Rue de la Petite Issue` に 2 つの法人（栽培法人 `DOMAINE BACHELET` と個人事業 `DENIS BACHELET`）が登記されている。
現在の gérant は `Denis Bachelet`（1963 年生）と `Nicolas Bachelet`（1988 年生）の 2 名である。**

🔴 ⚠️ **この造り手について「造り手自身が語った言葉」を、本調査は**一行も入手できていない**。**
**公式サイトが存在せず（不在証明済み・冒頭①）、生産者が書いた fiche technique も、
生産者名義の PDF も、生産者が配信したボトル画像も、1 件も発見できなかった。**
**したがって本ドシエには、テイスティングノートも、栽培哲学も、醸造工程も、畑の面積も、樹齢も、生産本数も無い。**
**あるのは、公的登録簿と INAO 明細書と TTB COLA が記録している事実だけである。**

⚠️ 🔴 **この生産者は、輸入者・評論・小売の資料が**極端に厚い**類型である（まさに自分では何も出さないため）。
本調査もそれらに多数遭遇したが、ブリーフ規則 3 に従い **1 件も採用していない**。
「4.3 ha」「1.8 ha を 18 歳で継承」「年産数百ケース」といった数字が世に流布しているが、
**本ドシエはそれを裏づける一次資料を持たない。フロアで復唱してはならない。** → §Staff Notes ⚠️**

🔍 **THÉSEUS における状態：OBP 2 行に対し canonical 2 件。
うち 1 件（行 1 / 2006）は `exact` `confidence 1.0` が付いているが **その根拠が誤っている**（収穫②）、
もう 1 件（行 2 / 1991）は `unresolved` だが **レコードは実在する**（収穫③）。**
🔴 **つまり本ドシエの価値はマッチングの成否ではなく、**2 行とも判定が間違っている**ことを示す点にある。**

---

## History

🔴 ⚠️ **本調査は、この造り手の沿革を**ほとんど取得できなかった**。**
**創業の経緯・世代交代・畑の取得履歴・作付けの変遷は、生産者資料が存在しないため一切不明である。**

🏛 **公的登録簿と規制資料から機械的に確定できるのは、以下の日付だけである。**

| 年月日 | 出来事（🏛 登記・規制上の記録） | 典拠 |
|---|---|---|
| **1936-09-11** | 🏛 **AOC « Gevrey-Chambertin » が décret により当初認定される** | 🏛 **INAO 明細書 第 I 章 I 項** |
| **1937-07-31** | 🏛 **AOC « Côte de Nuits-Villages » が décret により当初認定される** | 🏛 **INAO 明細書 第 I 章 I 項** |
| **1987-02-17/18** | 🏛 **Gevrey-Chambertin の premier cru 区画境界が国内委員会で承認される** | 🏛 **同 第 IV 章 2° b)** |
| **1988-06-01/02** | 🏛 **Côte de Nuits-Villages の区画境界が国内委員会で承認される** | 🏛 **同 第 IV 章 2°** |
| 🔴 **1986-05-19** | 🏛 🔴 **個人事業 `DENIS BACHELET`（SIREN `349338939` / NAF `68.20B`）の `date_creation`。**🔴 **本調査が得た、この人物に関する**最も古い公的日付**である** | 🏛 **INSEE / RNE** |
| 🔴 **1991** | 🔍 🔴 **OBP 行 2 のヴィンテージ。**⚠️ 🔴 **この年について、生産者資料も公的記録も**何一つ**得られていない。作柄・収穫日・収量・生産本数すべて不明** | 🔍 **OBP intake のみ** |
| 🔴 **1999-05-01** | 🏛 🔴 **栽培法人 `DOMAINE BACHELET`（SIREN `424004547` / NAF `01.21Z`）の `date_creation`** | 🏛 **INSEE / RNE** |
| 🔴 **2006** | 🔍 🔴 **OBP 行 1 のヴィンテージ。**⚠️ **同上。何一つ得られていない** | 🔍 **OBP intake のみ** |
| ⚠️ **2008-01-01** | ⚠️ 🔴 **両法人の事業所 `date_debut_activite`。**Bachelet-Monnot でも同じ日付が出る。**事業上の出来事として引用しない** | 🏛 **INSEE** |
| **2013-03-29** | 🏛 **米国 COLA `13058001000398` 承認。`Brand Name: DENIS BACHELET` / `Wine Vintage: 2002` / 輸入者 `THE WINE TRUST, WINE TRUST CELLARS, LLC`（NY-I-15465）**<br>🔴 **承認と表示ヴィンテージの差＝**11 年**。ブリーフが警告する「3〜7 年」より更に長い** | 🏛 **TTB COLA** |
| **2017-07-27** | 🏛 **`Brand Name` が `DOMAINE DENIS BACHELET` に変わった最初の COLA（`17205001000785` / NY-I-15547）** | 🏛 **TTB COLA** |
| **2023-06〜08** | 🏛 🔴 **同一輸入者（CA-I-23488）が 4 件を連続申請。うち `VIEILLES VIGNES` / `VIELLES VIGNES` / `LES CORBEAUX VIEILLES VIGNES` / `LES CORBEAUX` と Fanciful Name を刷り分けている** | 🏛 **TTB COLA** |
| **2024-05-18** | 🏛 **`DOMAINE BACHELET` の RNE 最終更新。gérant 2 名（Denis 1963 / Nicolas 1988）** | 🏛 **RNE** |

⚠️ 🔴 **本書が年号として**書かない**もの：**
**「1983 年に継承」（登録簿の最古値は 1986-05-19。1983 を裏づける一次資料を得ていない）、
畑の取得年、Charmes-Chambertin / Les Corbeaux の取得年、Les Évocelles の開始年、
Nicolas Bachelet が実務に入った年、樹齢の起点年。**

---

## Location

| | |
|---|---|
| **Country** | 🏛 **France** |
| **Region** | 🏛 **Bourgogne** |
| 🔴 **蔵の所在** | 🏛 **`Rue de la Petite Issue, 21220 Gevrey-Chambertin`（Côte-d'Or 県 / commune INSEE `21295`）／ `47.2272, 4.9846`** |
| 🔴 **属するコート** | 🏛 **Côte de Nuits**（🔴 **これは地域名であって AOC 名ではない。下記**） |
| ⚠️ **自社畑の面積・区画** | 🔴🔴 **公的資料にも生産者資料にも一切存在しない。**本ドシエは面積を一切主張しない。** → §Staff Notes ⚠️ ① |

### 🏛🔴 AOC « Côte de Nuits-Villages » —— 条文で確定した内容（行 1 の核心）

🏛 **取得元：`https://extranet.inao.gouv.fr/fichier/PNOCDCCoteDeNuits-Villages.pdf`（13 頁 / 411,669 B / `md5 1232f816222a36c1b9614422f86d7e83`）**
🔴 **⚠️ Batch 8/9 の罠を再現確認した —— 推測ファイル名（`CDC-CoteDeNuitsVillages.pdf`・`CDCCoteDeNuitsVillages.pdf`・
`3-CDC-CoteDeNuitsVillages.pdf`・`CDC-Cote-de-Nuits-Villages.pdf`）は **4 本とも HTTP 200 で 6.9 KB の HTML を返す**。
`file` コマンドで本体が PDF であることを毎回検証した。**

| 条項 | 内容（逐語または逐語要約） |
|---|---|
| 🔴 **第 I 章 I 項** | 🏛 **`initialement reconnue par le décret du 31 juillet 1937`** |
| 🔴🔴 **第 I 章 II 項** | 🏛 🔴 **「**L'appellation d'origine contrôlée « Côte de Nuits-Villages » peut être remplacée par l'appellation « **Vins fins de la Côte de Nuits** ».**」**<br>🔴 **代替名称はこの 1 つのみ。`Côte de Nuits` 単独は **AOC ではない**** |
| **第 I 章 III 項** | 🏛 **`vins tranquilles blancs ou rouges`（白・赤の両方）** |
| 🔴🔴 **第 IV 章 1°** | 🏛 🔴 **「**La récolte des raisins, la vinification, l'élaboration et l'élevage des vins sont assurés sur le territoire des communes suivantes du département de la Côte-d'Or : **Brochon, Comblanchien, Corgoloin, Fixin et Premeaux-Prissey**.**」**<br>🔴 **＝ **5 コミューンのみ**。`Gevrey-Chambertin` は含まれない** |
| 🔴 **第 IV 章 3°** | 🏛 🔴 **`aire de proximité immédiate`（醸造・élaboration・élevage について例外的に認められる区域）の Côte-d'Or 県リストに **`Gevrey-Chambertin` が明記されている**<br>→ 🔴 **Gevrey に蔵を構えたまま Côte de Nuits-Villages を仕込むことは規定上正規。Bachelet-Monnot × Puligny と同型** |
| **第 V 章** | 🏛 **白＝`chardonnay B` および `pinot blanc B`。赤＝主要品種 `pinot noir N`、補助品種 `chardonnay B` / `pinot blanc B` / `pinot gris G`（各区画で合計 15% まで、混植のみ）**<br>🔴 **＝ 仕様書上は「ピノ・ノワール 100%」とは限らない** |
| **第 VI 章 1° a)** | 🏛 **植栽密度は最低 **9,000 本/ha**、畝間 1.25 m 以下、株間 0.50 m 以上** |
| ⚠️ **第 VIII 章 1°** | ⚠️ 🔴 **抽出テキストが `40 50`（赤）／`45 57`（白）と二重に出る。**この版は 2010 年の国内異議申立手続版であり、取消線と太字が本文抽出では区別できない。**本書は基準収量を数字で断定しない**（butoir は赤 58 hl/ha・白 64 hl/ha）<br>🔴 **Bachelet-Monnot ドシエで Puligny について観測されたのと**同一の抽出欠陥**である** |

### 🏛 AOC « Gevrey-Chambertin » —— 条文で確定した内容（行 2 の核心）

🏛 **取得元：`https://extranet.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf`（14 頁 / 452,802 B）**
🔴 **⚠️ `PNOCDCGevrey-Chambertin.pdf`（ハイフンあり）は **HTTP 200 で HTML** を返す。ハイフン無しが正しい。同じ罠が同一セッションで 2 度出た。**

| 条項 | 内容 |
|---|---|
| **第 I 章 I 項** | 🏛 **`initialement reconnue par le décret du 11 septembre 1936`** |
| 🔴 **第 IV 章 1°** | 🏛 🔴 **「**… sur le territoire des communes suivantes du département de la Côte-d'Or : **Brochon et Gevrey-Chambertin**.**」**<br>🔴🔴 **＝ **`Brochon` は Gevrey-Chambertin AOC と Côte de Nuits-Villages AOC の**両方**の生産区域に属する**。同じ村の畑が、区画によってどちらを名乗るかが変わりうる |
| **第 IV 章 2° b)** | 🏛 **premier cru の climat 一覧表を持つ。`Les Corbeaux` は **実在する**（`COMMUNE: Gevrey-Chambertin / NOM DE CLIMAT: Les Corbeaux / LIEUDIT: Les Corbeaux`）** |
| ⚠️ **第 VIII 章 1°** | ⚠️ **村名は `40 50` hl/ha（同じ取消線問題）。**🔴 **climat 名または `premier cru` を付す場合は **48 hl/ha**（こちらは二重表示なし）** |
| 🔴 **第 XII 章 2°** | 🏛 🔴 **premier cru 区画の場合、climat 名は呼称の**後**に置き、文字の高さ・幅とも呼称を**超えてはならない**。<br>🔴 **premier cru 以外の区画の場合、climat 名は呼称の後で、かつ文字は呼称の**半分以下**でなければならない**<br>→ 🔴 **すなわちラベル上で「村名＋lieu-dit」（例：`Gevrey-Chambertin Les Évocelles`）は制度上ありうるが、地名は必ず小さく刷られる** |
| 🔴 **`vieilles`** | 🔴 **明細書全文に **0 件**。`Vieilles Vignes` は法定表示ではなく商業表示である**（Côte de Nuits-Villages 明細書でも 0 件） |
| 🔴 **`Évocelles`** | 🔴 **明細書に **0 件**。premier cru 一覧に無い＝村名（村名格）の lieu-dit であることと整合するが、**本書は Denis Bachelet がこれを造っているとは主張しない**（生産者資料なし） |

❓ **公的に無い**: この生産者の所有区画・地番、畑の面積、樹齢、台木、植栽密度、剪定方式、実収量。

---

## Farming

🔴🔴 **本節は空である。生産者著作の記述が 1 件も存在しないためである。**

🏛 **公的登録簿による照合（**陽性対照つき**）**

| 照合先 | 結果 |
|---|---|
| 🏛 🔴 **Agence Bio opendata**<br>`opendata.agencebio.org/api/gouv/operateurs/?siret=42400454700016` | 🔴 **`nbTotal: 0`。レコード無し**<br>🔴 **陽性対照①：`?nom=bachelet` は **8 件**を返す（`BACHELET Caroline` 21700 / `LES JARDINS TERRA NOVA` 21200 / `BACHELET JULIEN` 22300 / `BACHELET Nais` 63410 / `BACHELET VIVIEN` 71100 / `DOMAINE BACHELET-MONNOT` 71150 / `JEAN-CLAUDE BACHELET` 21190 / `DOMAINE JEAN-CLAUDE BACHELET ET FILS` 21190）。**郵便番号 `21220` は 1 件も無い**<br>🔴 **陽性対照②：`DOMAINE BACHELET-MONNOT`（`numeroBio 55726` / `ARRETEE`）が前ドシエの記載どおり返る。API は正常**<br>→ 🔴 **したがって「到達失敗」ではなく「登録が無い」である** |
| 🏛 **INSEE / RNE `complements.est_bio`** | 🔴 **`false`。事業所の `liste_id_bio` も `null`** |
| ⚠️ **HVE 認証事業者名簿** | ⚠️ 🔴 **本調査では照会していない。**「取得していない」とは言わない |
| ⚠️ **Demeter / Biodyvin / Terra Vitis** | ⚠️ 🔴 **照会していない。**生産者側に主張が無い（そもそも生産者の言葉が 0 件）ため、主張の無い認証を潰す作業は本件では優先しない。**「認証されていない」ことの証明はしていない** |

### 🔴 したがって本書の立場（OBP 2 本への当てはめ）

🔴 **1991 年産と 2006 年産について、農法を**どちらの方向にも主張してはならない**。**
🔴 **「オーガニックです」も駄目、「ビオディナミです」も駄目、「リュット・レゾネです」も駄目、
そして「当時は認証がありませんでした」も駄目である（HVE 等を照会していないため）。**
🔴 **言えるのは 1 つだけ ——「フランスの有機農業公的登録簿（Agence Bio）に、この造り手の登録はありません」。**

🏛 **appellation レベルの規定（**生産者固有ではない。混同禁止**）：植栽密度 9,000 本/ha 以上、
赤の補助品種は混植のみ・各区画 15% まで、灌漑は明細書の対象事項（本書は条文を全読していない）。**

❓ **公的に無い**: 被覆作物、施肥、耕起、防除方針、除草方法、収量制限の実績値、樹齢、台木、マサル/クローン。

---

## Winemaking

🔴🔴 **本調査は、この造り手の醸造について**一件も確定できなかった**。**

**公式サイトが存在せず、生産者が書いた fiche technique も発見できなかった。
発酵容器、除梗率、低温浸漬、樽のサイズ、新樽比率、élevage の月数、澱との接触、
清澄・濾過の有無、瓶詰め時期、アルコール度数、生産本数 —— そのいずれについても一次資料が存在しない。**

⚠️ 🔴 **輸入元・小売・評論のページには醸造の数字が詳細に書かれている。本ドシエはそれを一切採用しない。**
**理由は、それらのページが生産者による執筆であることを立証できなかったからである
（レターヘッド、署名、生産者名義の PDF、生産者サイトからのリンクのいずれも確認できない —— そもそも生産者サイトが無い）。**
🔴 **Batch 18 の Hubert Lamy が、輸入者が作成した裏ラベル由来の `1ER CRU` 欠陥を canonical に持ち込んだ実例である。
本ドシエは同じ経路を**開かない**。**

🔴🔴 **にもかかわらず、canonical にはすでに醸造の数字が書かれている ——**
**`bachelet-cote-de-nuits-2006` と `bachelet-gevrey-1991` の `aging` は**両方とも一字一句同じ** `"18 months barrel (30% new oak)"` である。**
🔴 **別のワインの、15 年離れたヴィンテージが、同じ数値を共有している。**
**この数字を裏づける一次資料を、本調査は発見していない。** → §Canonical Conflict ④

🏛 **言えるのは明細書の規定だけである ——**
🏛 **Gevrey-Chambertin では、climat 名を付す場合の基準収量が 48 hl/ha である。
Côte de Nuits-Villages の butoir は赤 58 hl/ha。両呼称とも赤の主要品種は `pinot noir N` であり、
補助品種（`chardonnay B` / `pinot blanc B` / `pinot gris G`）が混植で最大 15% まで認められる。**

### ⚠️🔴 1991 年産に現代の実践を投影しない（Roumier 型の回避）

🔴 **1991 年は 35 年前である。生産者は per-vintage の資料を公表しておらず（そもそも何も公表していない）、
2026 年時点の実践を 1991 年に転写する根拠は**一切無い**。**
🏛 🔴 **公的に確かなのは、1991 年当時 `DOMAINE BACHELET`（SIREN `424004547`）はまだ**存在していなかった**ことだけである
（`date_creation` は 1999-05-01）。存在していたのは個人事業 `DENIS BACHELET`（1986-05-19〜）である。**
🔴 **本書は「1991 年当時の造りはこうだった」と一言も書かない。**

---

## Style

🔴🔴 **この造り手自身のテイスティングノートは、本調査では 1 件も入手できていない。**
**造り手が自分のワインをどう説明しているかは、完全に不明である。**

⚠️ 🔴 **canonical には既に `tasting` / `tasting_en` / `terroir` / `terroir_en` / `description` / `obp_note` が
2 件とも詳細に書かれているが、これは造り手の言葉ではない。出典は canonical 内に記録されていない。**
🔴 **とくに `bachelet-gevrey-1991` の `terroir_en` にある **`"Jadda soils"`**（和文「ジャダ土壌」）は、
本調査が参照した 2 本の INAO 明細書にも、いかなる公的資料にも**現れない語**である。** → §Canonical Conflict ④

🔴 **本ドシエは BIVB のアペラシオン一般記述による代替も**行わない**。
BIVB の生産者ディレクトリ検索は HTTP 404 で到達できず（§Sources）、
アペラシオン記述だけを貼ることは「生産者について語った」ことにならないからである。パディングはしない。**

---

## Important Cuvées

### 🔴 OBP 掲載分（🔍 `obp_intake_normalized_20260804.json` より。**全 2 行**）

| # | `source_row_id` | OBP 印字 | VT | 価格 | 🔍 matcher | 🔴 本書の判定 |
|---|---|---|---|---|---|---|
| 1 | `obp-beverage-2026-08:fd41f75d44` | **`Denis Bachelet` / `Côte de Nuits`** | **2006** | **$380** | 🔴 **`exact` / `1.0`**（4 状態すべて `exact`） | 🔴🔴 **`exact` は誤り。根拠が不成立** |
| 2 | `obp-beverage-2026-08:5eb80a89ae` | **`Denis Bachelet` / `Gevrey-Chambertin`** | **1991** | **$720** | **`unresolved` / `0.0`**（producer のみ `exact`） | 🔴🔴 **gap ではなく unreachable。新規作成禁止** |

🔍 **2 行とも `source_section` は `FRANCE | RED > BURGUNDY`、`_collision_risk` は `LOW`、`source_quality_flags` は空配列。**
🔴 **2 行とも `_parts.label` が `null` であり、`_parts.appellation` に呼称名が入り、`printed_rest` は呼称名そのものである。**

### 🔴🔴 `_parts.label = null` の性格 —— Dunn 型か、それとも別物か

🔴 **本ブリーフは「Dunn では『そもそもキュヴェが存在しない。モデルに nullable なキュヴェが要る』が答えだった。
本件も同じか、違うかを検証せよ」と指示している。**本件は**部分的に同じだが、決定的に違う**。**

| 観点 | Dunn（Batch 19） | 🔴 Denis Bachelet |
|---|---|---|
| **キュヴェが存在しないことがありうるか** | ✅ **無い** | 🔴 **ありうる。**🏛 **ブルゴーニュの村名ワインは、AOC 名だけで完結した正当な商品名である（INAO 明細書は climat 名の付加を「できる」と書くのであって「せよ」とは書かない）** |
| **同じ生産者が名前つきの別ボトルを持つか** | — | 🔴🔴 **持つ。**🏛 **TTB COLA が `VIEILLES VIGNES` / `LES CORBEAUX` / `LES CORBEAUX VIEILLES VIGNES` を**独立した Fanciful Name** として記録している** |
| **したがって `label = null` の意味** | **「キュヴェが無い」** | 🔴🔴 **「キュヴェが無い」か「キュヴェが刷られなかった」か**が区別できない** |

→ 🔴 **本書の判定：`label = null` は Dunn 型（キュヴェ不在）**とは限らない**。
本件では「**修飾語が省略された可能性**」が現実に存在し、しかもそれが行 2 の解決可否を直接左右している。**
🔴 **モデルに nullable なキュヴェが要るという Dunn の結論は本件でも成り立つが、**それだけでは足りない**。
`label = null` に対して「不在」と「未印字」を分ける印（`label_absent` / `label_unprinted`）が無いと、
本件のような行は永久に unresolved のまま残るか、さもなくば重複を生む。** → §Canonical Conflict ③

---

### 🔍 OBP 該当行

#### 行 1 — `obp-beverage-2026-08:fd41f75d44`

🔍 **印字：`Denis Bachelet` / `Côte de Nuits` / `2006` / `$380` / 節 `FRANCE | RED > BURGUNDY`**
🔍 **matcher：`match_state: exact` / `producer_state: exact` / `cuvee_state: exact` / `vintage_state: exact` / `confidence: 1.0`**
🔍 **提案先：`Domaine Denis Bachelet` / `Côte de Nuits-Villages`（`cuvee:domaine-denis-bachelet-cote-de-nuits-villages`）**
🔍 **evidence 逐語：`名称トークン集合一致: 'cote de nuits' ≡ 'Côte de Nuits-Villages'` ／ `canonical に vintage 2006 実在（保有: 2006）`**

🔴🔴 **判定：`exact` は**誤りである**。ただし「レコードが誤り」とは言わない。「判定の根拠が誤り」である。**

**理由 ①（🏛 条文・決定的）**
🏛 🔴 **`Côte de Nuits` と `Côte de Nuits-Villages` は同じものではない。**
🔴 **前者は地域名であり、**AOC としては存在しない**（明細書が認める代替名称は `Vins fins de la Côte de Nuits` のみ）。**
🔴 **後者は `Brochon / Comblanchien / Corgoloin / Fixin / Premeaux-Prissey` の 5 コミューンに限定された AOC である。**
🔴 **`≡` を成立させているのは、**AOC を定義している語 `Villages` を落とす**という操作である。**

**理由 ②（🔍 内部矛盾・決定的）**
🔴 **同じメニューの行 2 は `Gevrey-Chambertin`（印字）⊂ `Gevrey-Chambertin Vieilles Vignes`（canonical）という
**まったく同じ形状**でありながら `unresolved` にされている。**
🔴 **同一生産者・同一走査で正反対の判定が出ている以上、行 1 の `exact` は**規則の適用結果ではない**。**

**理由 ③（⚠️ 証拠不在）**
⚠️ 🔴 **「Denis Bachelet が `Côte de Nuits-Villages` を造っているか」「2006 年産が実在するか」を裏づける
生産者著作の資料は **0 件**である。🏛 TTB COLA 24 件の `Fanciful Name` にも `CÔTE DE NUITS(-VILLAGES)` は 0 件
（ただし 19 件が空欄のため弱い証拠）。**
🔴 **`vintage_state: exact` の evidence は「canonical に 2006 が実在する」であって「**そのワインの 2006 年が実在する**」ではない。
canonical が自分自身を根拠にしている。**

🔴 **本書が推奨する状態：`cuvee_state` を `candidate`、`match_state` を `candidate`、`confidence` を 1.0 から引き下げる。**
🔒 **ただし本書は intake も matcher も一切書き換えていない。報告のみ。**

⚠️ 🔴 **代替仮説を消していない ——**
**① 印字 `Côte de Nuits` が `Côte de Nuits-Villages` の略記である（canonical の読み）**
**② 印字が `Bourgogne Hautes-Côtes de Nuits` の略記である**
**③ 印字が節見出し由来の地域名で、実際のワインは別のキュヴェである**
🔴 **①〜③は**現物ラベルを見れば 1 秒で決まる**。本書はラベルを実読できていない（COLA のラベル画像経路が塞がっている）。** → Open Questions 2

#### 行 2 — `obp-beverage-2026-08:5eb80a89ae`

🔍 **印字：`Denis Bachelet` / `Gevrey-Chambertin` / `1991` / `$720` / 節 `FRANCE | RED > BURGUNDY`**
🔍 **matcher：`match_state: unresolved` / `producer_state: exact` / `cuvee_state: unresolved` / `vintage_state: unresolved` / `confidence: 0.0`**
🔍 **evidence 逐語：`'Domaine Denis Bachelet' の canonical キュヴェ 2 件に一致無し: 'gevrey chambertin'`**

🔴🔴 **判定：これは **gap ではない**。**unreachable** である。そして evidence 文字列は事実として誤っている。**

🔍 🔴 **canonical `bachelet-gevrey-1991` が実在する：**
- **`producer`: `Domaine Denis Bachelet`（完全一致）**
- **`name`: `Gevrey-Chambertin Vieilles Vignes`**
- **`vintage`: `1991`（🔴 メニューと一致）**
- **`subregion`: `Gevrey-Chambertin`（🔴 メニューの印字と一致）**
- **`classification`: `Gevrey-Chambertin Village`**
🔴 **届かない理由は「レコードが無い」ことではなく、「キュヴェ文字列の内側に `Vieilles Vignes` の 2 語が余分にある」ことだけである。**

⚠️ 🔴 **`vintage_state: unresolved` も誤解を招く。**canonical は 1991 を**保持している**。
評価されなかったのは、キュヴェが決まらなかったからである（Philipponnat で観測された「cuvée が未確定だと vintage 階層を見ない」順序と同型）。**

🔴🔴 **重複生成の危険：**
🔴 **もしこれを gap と扱って `Gevrey-Chambertin 1991` を新規作成すると、
`producer × appellation × vintage` が完全に同じレコードが 2 件並ぶ。
Laurent-Perrier で確立し Hubert Lamy で再確認された重複生成そのものである。**🔴 **やってはならない。**

⚠️ 🔴 **しかし「`bachelet-gevrey-1991` に解決してよい」とも本書は言わない。**
🏛 🔴 **TTB COLA が、この蔵の米国ラベルに **`Vieilles Vignes` を冠するものと冠さないものが別々に存在する**ことを示している
（2023 年に同一輸入者が `VIEILLES VIGNES` と空欄の Fanciful Name を別々の証明書で申請している）。
すなわち「Gevrey-Chambertin（村名）」と「Gevrey-Chambertin Vieilles Vignes」は **別ラベルでありうる**。**
🏛 🔴 **`Vieilles Vignes` は INAO 明細書に 0 件の非法定表示であり、法的にも「同じワインの別表記」であることを保証しない。**
🔴 **メニューの `Gevrey-Chambertin 1991 / $720` が VV なのか非 VV なのかは、**現物ラベルでしか決まらない**。**

→ 🔴 **本書の結論：行 2 は **unresolved のまま残すのが正しい**。
ただし「候補が無い」のではなく「**候補は 1 件あるが、その 1 件と別物である可能性が消せない**」という状態である。
evidence 文字列を「一致無し」と書くのは事実に反する。** → §Canonical Conflict ②

⚠️ 🔴 **1991 という年について、本書は canonical の記述（フロスト、少量収穫、凝縮）を**一切採用しない**。
生産者資料も公的記録も得られていない。Roumier 型の後方転写を犯さないためである。**

---

## Staff Notes

### 芯 3 点（**これだけ覚えれば嘘をつかずに語れる**）

**① この造り手については、当店は「造り手自身の言葉」を一つも持っていない。だからワインの中身を語らない。**
「**ドニ・バシュレはジュヴレ＝シャンベルタン村に蔵を構える造り手です。
ただ、この造り手は自分では**ウェブサイトも技術資料も一切出していません**。
当店の調査でも、造り手自身が書いた文章は一行も見つかりませんでした。
ですので、栽培や醸造について当店から申し上げられることはありません。
分かっているのは、村と、法人と、この 2 本がリストに載っているという事実だけです。**」

**② 「コート・ド・ニュイ」は地域の名前であって、原産地呼称の名前ではない。**
「**フランスの原産地呼称の規則書（INAO の cahier des charges）には『コート・ド・ニュイ』という呼称はありません。
あるのは『**コート・ド・ニュイ＝ヴィラージュ**』で、これは **ブロション、コンブランシアン、コルゴロワン、フィサン、
プレモー＝プリセ の 5 村だけ**に限られた呼称です。ジュヴレ＝シャンベルタンは入っていません。**
**リストの『コート・ド・ニュイ 2006』が、この呼称のワインなのか別のものなのかは、当店ではまだ確認できていません。
お尋ねがあれば、ボトルをお持ちしてラベルをご一緒に確認します。**」

**③ 1991 年は 35 年前のボトルである。年の話をするなら「分からない」と言う。**
「**1991 年のジュヴレ＝シャンベルタンです。造り手はこの年について何も公表していませんし、
当店も一次資料を持っていません。ですので『この年はこうだった』という説明は差し控えます。
35 年を経たボトルとして、抜栓の状態を見ながらご案内させてください。**」

### 追加で使える一手（🏛 条文の話だけ。生産者の話ではない）

- **ジュヴレの呼称について**: 「**ジュヴレ＝シャンベルタンの原産地呼称は 1936 年 9 月 11 日のデクレで認められました。
  生産できるのは **ジュヴレ＝シャンベルタン村とブロション村の 2 つ**です。**」
- **ブロションの面白さ**: 「**ブロションだけは、ジュヴレ＝シャンベルタンとコート・ド・ニュイ＝ヴィラージュの
  **両方の生産区域に入っています**。同じ村の畑でも、区画によって名乗る呼称が変わりうる、珍しい村です。**」
- **蔵の場所と呼称の関係**: 「**コート・ド・ニュイ＝ヴィラージュの規則書には『近接区域』という規定があり、
  ジュヴレ＝シャンベルタンはそこに明記されています。だからジュヴレの蔵でこの呼称を仕込むことは、
  規定に沿った正規の形です。**」（Bachelet-Monnot × ピュリニーと同じ説明の型）

### ⚠️ 言ってはいけないこと（**一次資料に根拠が無い／出典が沈黙している**）

1. 🔴🔴 ⚠️ **面積を言わない。ヘクタール数を一切口にしない。**
   **「4.3 ヘクタール」「1.8 ヘクタール」といった数字が世に流布しているが、
   本ドシエはそれを裏づける一次資料を持っていない。公的資料にも生産者資料にも存在しない。**
2. 🔴🔴 ⚠️ **醸造の数字を言わない。**
   **樽のサイズ、新樽比率、熟成月数、除梗、低温浸漬、澱との接触、野生酵母、アルコール度数、生産本数 —— 一次資料はゼロである。**
   🔴 **canonical に書かれている `"18 months barrel (30% new oak)"` も、本調査では裏が取れていない。
   しかも**この文字列は 2006 年のコート・ド・ニュイと 1991 年のジュヴレに一字一句同じ**で入っている。フロアで復唱しない。**
3. 🔴🔴 ⚠️ **「1983 年に継承した」と言わない。**
   🏛 **公的登録簿にあるこの人物の最も古い日付は **1986-05-19** である。1983 年を裏づける一次資料を本調査は持たない。**
   言うなら「**現在はドニ・バシュレとニコラ・バシュレの 2 名が経営しています**」まで（🏛 RNE 2024-05-18）。
4. 🔴🔴 ⚠️ **「年産わずか数百ケース」と言わない。**生産本数の一次資料は 0 件である。
5. 🔴🔴 ⚠️ **1991 年の作柄を語らない。**
   **「霜害で少量だった」「だから凝縮した」といった説明は、本ドシエが確認していない。
   canonical にはそう書かれているが、出典が記録されていない。**
6. 🔴 ⚠️ **「ジャダ土壌」と言わない。**
   🔴 **canonical の `terroir` にある語だが、INAO の 2 本の明細書にも、いかなる公的資料にも現れない。由来不明である。**
7. 🔴🔴 ⚠️ **「コート・ド・ニュイ・ヴィラージュです」と断定しない。**
   🔴 **メニューの印字は `Côte de Nuits` であり、これは呼称名ではない。canonical は `Côte de Nuits-Villages` を提案しているが、
   その根拠は「Villages を落とした文字列一致」だけである。**確認できるまで断定しない。**
8. 🔴🔴 ⚠️ **1991 年のジュヴレを「ヴィエイユ・ヴィーニュです」と断定しない。**
   🔴 **canonical のレコード名は `Gevrey-Chambertin Vieilles Vignes` だが、メニューの印字は `Gevrey-Chambertin` である。**
   🏛 **この蔵は米国ラベルで `Vieilles Vignes` を冠するものと冠さないものを**別々に申請している**（TTB COLA 実測）。
   どちらかは現物ラベルを見るまで決まらない。**
9. 🔴 ⚠️ **「オーガニックです」「ビオです」「ビオディナミです」「リュット・レゾネです」と言わない。**
   🏛 **Agence Bio の公的登録簿にこの造り手の登録は**無い**（陽性対照つきで確認）。
   ただし「認証を取っていないから慣行栽培だ」とも言わない。**農法については何も分かっていない。**
10. 🔴 ⚠️ **公式サイトを案内しない。存在しない。**
    🔴🔴 **とくに `domaine-bachelet.fr` / `domainebachelet.fr` / `domainebachelet.com` / `bachelet.wine` を案内しては**絶対にいけない**。
    🏛 **これらは全部 **サン＝トーバンのドメーヌ・ジャン＝クロード・バシュレ** のものである（AFNIC RDAP で確認）。まったくの別人である。**
11. 🔴 ⚠️ **「バシュレ」という姓だけで話を進めない。**
    🏛 **NAF 01.21Z（ブドウ栽培）の「バシュレ」法人は全国に **21 件**ある。**
    🏛 🔴 **同じジュヴレ＝シャンベルタン村内にも別の栽培者 `BERNARD BACHELET`（54 route de Beaune）が実在する。**
    🏛 **シャサーニュには `Bachelet-Ramonet` が同一住所に 2 法人、サン＝トーバンには `Jean-Claude Bachelet`、
    ドゥジーズ＝レ＝マランジュには `Bachelet-Monnot` がいる。**必ずフルネームで言うこと。**
12. 🔴 ⚠️ **`Domaine Bachelet-Monnot` と混同しない。まったく別のドメーヌである。**
    🏛 **Denis Bachelet ＝ `Rue de la Petite Issue, 21220 Gevrey-Chambertin`（Côte-d'Or 県 / コート・ド・ニュイ / 赤）。
    SIREN `424004547`（栽培法人）と `349338939`（個人事業）。**
    🏛 **Bachelet-Monnot ＝ `15 Grande Rue, 71150 Dezize-lès-Maranges`（Saône-et-Loire 県 / コート・ド・ボーヌ南端 / 白）。
    SIREN `481461374`（EARL）。**
    **当店のリストでは、ドニ・バシュレは `FRANCE | RED > BURGUNDY`、バシュレ＝モノは `FRANCE | WHITE > BURGUNDY` に載っている。**
13. 🔴 ⚠️ **第三者点数を口にしない。**
    🔴 **canonical には `points: 93`（1991）／`points: 90`（2006）が入っているが、出典は canonical 内に記録されていない。
    公式ソース原則により、評論媒体の点数は本ドシエの根拠にならない。**
14. ⚠️ **「シャルドネは入っていません」「ピノ・ノワール 100% です」と断定しない。**
    🏛 **INAO 明細書は、赤について補助品種（`chardonnay B` / `pinot blanc B` / `pinot gris G`）の混植を各区画 15% まで認めている。
    この造り手が 100% ピノであると述べた一次資料は存在しない。**
15. ⚠️ **「レ・コルボー」「シャルム＝シャンベルタン」「レ・ゼヴォセル」を持っていると言わない。**
    🏛 **`Les Corbeaux` が Gevrey の 1er Cru クリマとして実在することは明細書で確認したが、
    **この造り手が所有していることの一次資料は無い**。🏛 TTB COLA に `LES CORBEAUX` の Fanciful Name はあるが、
    これは輸入者の申告であって生産者の言葉ではない。**

---

## Akio's Insight

🖋 **Akio 専用。他者は書かない・書き換えない。**

---

## Canonical Conflict

🔴 **5 件を報告する。いずれも実行していない。**

---

### 🔴 ① 事前チェック `CDX-43` の確認結果 —— **orchestrator の第 1 次判定を確認し、さらに 3 段深めた**

🔴 **ブリーフは「orchestrator が第 1 次パスを済ませたので、繰り返すのではなく確認または覆せ」と指示している。**
🔴 **本書の結論：**第 1 次判定は正しい。覆さない。ただし分離の根拠は当初より強く、かつ危険はもっと近い。****

| 観点 | `DOMAINE BACHELET-MONNOT` | `DOMAINE BACHELET`（Denis） | 判定 |
|---|---|---|---|
| 🏛 **SIREN / SIRET** | `481461374` / **`48146137400011`** | `424004547` / **`42400454700016`** | 🔴 **SIRET 粒度で完全分離** |
| 🏛 **法人形態** | **EARL**（INSEE `6598`） | **INSEE `5499`** | 🔴 **異なる** |
| 🏛 **住所 / commune INSEE** | `15 Grande Rue, 71150 Dezize-lès-Maranges` / **`71174`** | `Rue de la Petite Issue, 21220 Gevrey-Chambertin` / **`21295`** | 🔴 **県も commune コードも異なる** |
| 🏛 **設立** | 2005-01-31 | 1999-05-01 | 異なる |
| 🏛 **経営者** | Marc Bachelet（1980-03）／ Alexandre Bachelet（1982-11） | **Denis Bachelet（1963-09）／ Nicolas Bachelet（1988-05）** | 🔴 **4 名とも別人** |
| 🏛 **Agence Bio** | `numeroBio 55726` / `ARRETEE`（2025-02-25） | 🔴 **登録なし（`nbTotal: 0`）** | 🔴 **状態が異なる** |
| 🔍 **OBP 節 / 色** | `WHITE > BURGUNDY` / Blanc | `RED > BURGUNDY` / Rouge | 異なる |

🔴 **さらに 3 段深めた結果（ブリーフの指示「もっと先へ行け」への回答）：**
🏛 🔴 **① NAF `01.21Z` の `Bachelet` 法人は全国で **21 件**（全列挙は §Sources）。Cotat の 61 件より少ないが、
**分離が SIRET でしか成立しない**点は同じである。**
🏛 🔴 **② `Bachelet-Ramonet`（Chassagne-Montrachet）は **1 軒ではなく 2 法人**である ——
`DOMAINE BACHELET-RAMONET`（SIREN `310370077`・1977-01-01）と
`DOMAINE BACHELET-RAMONET PERE ET FILS`（SIREN `429240302`・1977-06-02）。
**同一住所 `11 rue du Parterre, 21190`、同一代表 2 名、両方とも SAS、両方とも稼働中。**
🔴 **この 2 件は canonical に 1 件も現れていない（`bachelet` 部分一致 7 件のうち 0 件）。将来の衝突源として記録する。****
🏛 🔴 **③ `Denis Bachelet` を商号に持つ法人は全国 4 件だが、**NAF `01.21Z` には 1 件も無い**。
Gevrey の栽培法人の商号は `DOMAINE BACHELET` である。**
🔴🔴 **④ そして最大の発見 —— `domaine-bachelet.fr` / `domainebachelet.fr` / `domainebachelet.com` / `bachelet.wine` は
**すべて Saint-Aubin の `Domaine Jean-Claude Bachelet et Fils` のもの**である（AFNIC RDAP の registrant で確認）。
**登記商号（`DOMAINE BACHELET`）で検索してもドメイン名で同定しても、別人に着地する。****

🔴 **→ 報告：`Domaine Denis Bachelet` と `Domaine Bachelet-Monnot` は canonical の重複ではない。
除外リストに永続保存すべき近似名衝突である（Bachelet-Monnot ドシエの既存記載を**追認**する）。
併せて `Bachelet-Ramonet ×2` / `Bernard Bachelet（Gevrey 同村）` / `Jean-Claude Bachelet（ドメイン保有者）` を
同じ除外リストに追加することを推奨する。**

---

### 🔴🔴 ② matcher が同一形状の 2 行に**正反対の判定**を出している（`confidence 1.0` が誤り）

🔍 **行 1 evidence：`名称トークン集合一致: 'cote de nuits' ≡ 'Côte de Nuits-Villages'` → `exact` / `1.0`**
🔍 **行 2 evidence：`'Domaine Denis Bachelet' の canonical キュヴェ 2 件に一致無し: 'gevrey chambertin'` → `unresolved` / `0.0`**

🔴 **形状は同じである。どちらも「印字 ⊂ canonical の `name`」であり、不足しているのは行 1 が 1 語（`Villages`）、行 2 が 2 語（`Vieilles Vignes`）。**
🔴 **にもかかわらず片方は `exact` / `1.0`、もう片方は `unresolved` / `0.0` になった。**

🔴🔴 **しかも行 2 の evidence 文字列は**事実として誤っている**。**
🔴 **「canonical キュヴェ 2 件に一致無し」と書いているが、canonical `bachelet-gevrey-1991` は
`subregion: "Gevrey-Chambertin"` と `vintage: "1991"` を持ち、メニューの印字と**呼称もヴィンテージも一致している**。
一致していないのは `name` 欄だけである。「一致無し」ではなく「`name` 欄でのみ不一致」が正確である。**

🏛 🔴 **そして行 1 の `≡` は成立しない —— INAO 明細書により `Côte de Nuits` は AOC ではなく、
`Côte de Nuits-Villages` は 5 コミューン限定の別物である。`Villages` は装飾語ではなく**呼称を定義する語**である。**

→ 🔴 **`CDX-新規`（提案）：呼称名の末尾修飾語（`-Villages` / `Premier Cru` / `Grand Cru` / `Supérieur` 等）を
一般語として除去する正規化は、**呼称の同一性を壊す**。除去してよい語と除去してはならない語を分ける必要がある。
本件では `Villages` を除去したために、地域名と AOC 名が `exact` で一致した。**
→ 🔴 **併せて：`confidence: 1.0` を返す経路に、evidence の主張が条文レベルで成立するかを検証する段が無い。
Batch 15（canonical の値が誤り）・Batch 18（村名を Premier Cru と表示）に続き、
本件は **`confidence 1.0` `exact` が 3 バッチ連続で誤っていた**ことになる。**
🔒 **matcher のコードは開いていない（ブリーフ規則 8）。挙動の記述にとどめる。**

---

### 🔴🔴 ③ `_parts.label = null` が「不在」と「未印字」を区別できない（gap / unreachable を判定できない原因）

🔍 **2 行とも `_parts`：`{"label": null, "appellation": "<呼称>", "appellation_display": "<呼称>", "printed_rest": "<呼称>", "varietal": null, "style": null, "rank": null, "parens": [], "flags": []}`。**

🔴 **Dunn（本バッチ）では `label = null` の答えが「キュヴェが存在しない。モデルに nullable なキュヴェが要る」だった。
🔴 **本件はそれと**半分だけ**同じである。**
🏛 🔴 **ブルゴーニュの村名ワインは AOC 名だけで完結しうるので「キュヴェ不在」は正当な状態である（Dunn と同じ）。**
🏛 🔴 **しかし同時に、この生産者は `Vieilles Vignes` / `Les Corbeaux` という名前つきのボトルを**別ラベルで**出している
（TTB COLA が Fanciful Name として個別に記録）。つまり「印字されなかっただけ」の可能性が現実に存在する。**

🔴 **その結果、行 2 は「gap（レコードが無い）」でも「resolved（既存に一致）」でもない第 3 の状態に落ちる ——
**候補は 1 件だけあるが、それと同一であることを保証できない**。**
🔴 **`label = null` のままでは、この状態を表現できない。gap と扱えば重複を生み、resolved と扱えば誤同定を生む。**

→ 🔴 **`CDX-新規`（提案）：`_parts.label` に `null` の理由を保持する印が要る
（例：`label_state: absent | unprinted | unknown`）。
`unknown` の行は自動解決の対象から外し、現物確認キューへ回すのが安全である。**
🔴 **ブリーフの警告どおり、この区別は load-bearing である —— 誤れば Laurent-Perrier / Hubert Lamy の重複が再発する。**

---

### 🔴🔴 ④ canonical の中身に、出典不明の醸造数値・第三者点数・由来不明の語が入っている

🔍 **対象：`bachelet-cote-de-nuits-2006` ／ `bachelet-gevrey-1991`**

| フィールド | 値 | 本調査での裏取り |
|---|---|---|
| 🔴🔴 **`aging`（両件）** | 🔴 **両方とも一字一句同じ `"18 months barrel (30% new oak)"`** | 🔴 **一次資料なし。**しかも別のワインの 15 年離れたヴィンテージが同じ数値を共有している。**Roumier 型の後方転写の疑いが濃厚** |
| **`winemaking` / `winemaking_en`** | 「バシュレの丁寧な醸造。18ヶ月樽熟成。」等 | ⚠️ **一次資料なし** |
| **`grapes`** | `["Pinot Noir 100%"]`（両件） | ⚠️ 🏛 **INAO 明細書は赤に補助品種の混植 15% までを認めている。生産者側の言明なし** |
| 🔴 **`points`** | **93**（1991）／ **90**（2006） | ⚠️ 🔴 **出典が canonical 内に記録されていない** |
| 🔴 **`terroir_en`（1991）** | 🔴 **`"Jadda soils around the Combe de Gevrey"`（和文「ジャダ土壌」）** | 🔴🔴 **INAO の 2 明細書にもいかなる公的資料にも現れない語。**由来不明** |
| **`terroir`（1991）** | 「旧樹（樹齢60〜80年）」 | ⚠️ **樹齢の一次資料は 0 件** |
| **`description`（1991）** | 「フロストに見舞われた少量収穫だが生き残った果実は非常に凝縮」 | ⚠️ 🔴 **1991 年の作柄について本調査は一次資料を得ていない** |
| **`description`（2006）** | 「コート・ド・ニュイ最良の小規模生産者の一人」「微量生産」 | ⚠️ 🔴 **評価的記述。一次資料なし** |
| 🔴 **`obp_note` / `obp_note_en`（両件）** | 🔴 **フロアが読み上げる前提の文面。1991 は「35年以上の熟成——乾燥した赤い果実、トリュフ、なめし革、絹のようなタンニン」** | 🔴 **§Staff Notes ⚠️ 2・5・6・13 と正面から矛盾する** |
| ⚠️ **`drinking_window`（1991）** | `Now–2030` | ⚠️ **一次資料なし** |
| ✅ **`classification`（1991）** | `Gevrey-Chambertin Village` | ✅ 🏛 **明細書上、village 級は正当な区分。表記としては妥当** |
| ⚠️ **`subregion`（2006）** | `Côte de Nuits` | ⚠️ 🔴 **地域名としては正しいが、`classification` の `Côte de Nuits-Villages` と粒度が異なる。**メニューの印字はこの `subregion` と一致している**（→ ②の誤一致の遠因）** |

→ 🔴 **Bachelet-Monnot の `CC-3` と**まったく同型**である。同じ形状が同姓の別ドメーヌで再現した。**
🔴 **本件で新しいのは、①**同一文字列の `aging` が 2 レコードに複製されている**こと、
②**公的資料に存在しない語（`Jadda`）が入っている**ことの 2 点である。**
🔒 **canonical は読み取りのみ。修正していない。**

---

### 🔴 ⑤ `CDX-40` —— canonical の producer 文字列 `Domaine Denis Bachelet` の証拠経路

| 経路 | 結果 |
|---|---|
| 🏛 **登記商号** | 🔴 **`DOMAINE BACHELET`（SIREN `424004547`）。**`DENIS` を含まない**。不一致** |
| 🏛 **個人事業の商号** | 🔴 **`DENIS BACHELET`（SIREN `349338939`、NAF `68.20B`）。**`DOMAINE` を含まない**。不一致** |
| 🔍 **OBP 印字** | 🔴 **`Denis Bachelet`。不一致（`Domaine` が無い）** |
| ✅ **生産者サイトの `<title>`** | 🔴🔴 **サイトが存在しないため**検証不能** |
| ✅ **mentions légales** | 🔴🔴 **同上** |
| ✅ **物理ラベル** | 🔴 **実読していない**（COLA のラベル画像経路が CAPTCHA で塞がっている） |
| 🏛 **TTB COLA `Brand Name`** | 🔴 **24 件中 **23 件**が逐語で `DOMAINE DENIS BACHELET`（残る 1 件は 2013 年の `DENIS BACHELET`）**<br>⚠️ **ただしこれは**輸入者が申告した値**であり、生産者の言葉ではない** |

→ 🔴 **判定：`Louis Liger-Belair` 型の完全な source-string-orphan では**ない**。
`Domaine Denis Bachelet` という文字列は、米国連邦レジスタに 23 件の実在する証拠を持つ。**
⚠️ 🔴 **しかし**生産者自身に由来する証拠は 1 件も無い**。証拠経路は「輸入者申告 → 連邦レジスタ」の 1 本だけである。
Batch 17 で 3/6 に起きた完全な orphan と、Philipponnat の完全一致（4 経路）の**中間**に位置する。**
🔴 **本書は `CDX-40` を「陽性寄りのグレー」として報告する。canonical の文字列を変えるべきとは言わない。**

---

## Confidence

```
reached_70: NO (~55%)
confidence: Low-Medium
```

🔴 **本ドシエは **`awaiting material from the team`** である。生産者著作の資料が存在しないことを証明して止めた。
パディングはしていない。輸入者・評論資料は 1 件も採用していない。**
🔴 **ブリーフの規定どおり、「不在を証明した sub-bar ドシエ」は正しい成果であり、生産者完了にカウントされる。**

| 節 | Confidence | 理由 |
|---|---|---|
| 🔴 **Identity** | 🔴 **High** | 🏛 🔴 **法人同定が **SIRET 粒度**で完結した（`42400454700016` ＋ 個人事業 `34933893900029`）。gérant 2 名の生年月まで取れた**<br>🔴🔴 **`CDX-43` が 4 度発動し、すべて特定して分離した —— ①登記商号が `DOMAINE BACHELET` で `DENIS` を含まない ②同じ Gevrey 村に別の栽培者 `BERNARD BACHELET` ③`Bachelet-Ramonet` が同一住所に 2 法人 ④**「Domaine Bachelet」を名乗るドメイン 3〜4 本がすべて Saint-Aubin の別人のもの****<br>⚠️ **減点：物理ラベルを実読できていない（COLA のラベル画像が塞がっている）。`CDX-40` はグレー** |
| 🔴 **Overview** | ⚠️ **Low** | 🔴 **生産者の自己規定が **0 件**。製品体系も不明。書けたのは「村・法人・経営者」だけである**<br>🔴 **ただし「空である」ことを不在証明つきで確定させた点は成果である** |
| ⚠️ **History** | ⚠️ **Low** | 🏛 **確定できたのは登記日（1986-05-19 / 1999-05-01）、RNE 更新（2024-05-18）、COLA 承認日（2013〜2023）、AOC 制定年（1936 / 1937）だけ**<br>🔴 **減点：継承年・畑の取得年・世代交代が**まったく取れない**。流布する「1983 年」を採用しなかったことが本節の実質的な成果である** |
| 🔴 **Location** | 🔴 **High** | 🏛 🔴 **本節が本ドシエで最も強い。**INAO 明細書 2 本を**実 PDF として**取得し（推測ファイル名の HTTP 200-HTML 罠を**同一セッションで 2 度**再現確認して回避）、`Côte de Nuits-Villages` の 5 コミューンと `Gevrey-Chambertin` の 2 コミューンを条文から実取得した**<br>🔴 **`Côte de Nuits` が AOC ではないこと、`Brochon` が両呼称に属すること、Gevrey が CdN-Villages の近接区域に入ることを条文レベルで確定した**<br>⚠️ **減点：この生産者の所有区画・面積は 0 件** |
| ⚠️ **Farming** | ⚠️ **Low-Medium** | 🏛 🔴 **Agence Bio が**陽性対照つきで開通し、登録が無いことを確定した**（Bachelet-Monnot の `ARRETEE` とは別の状態）**<br>🔴 **減点：生産者の記述が 0 件。HVE 等は未照会。したがって農法は**何も分からない**という結論しか書けない** |
| 🔴 **Winemaking** | 🔴 **Low** | 🔴 **一次資料 0 件。書けたのは明細書の一般規定だけである**<br>🔴 **ただし canonical の `aging` が 2 レコードで**同一文字列**であることを実測し、Roumier 型の後方転写を特定した点は成果である** |
| 🔴 **Style** | 🔴 **Low** | 🔴 **生産者のテイスティングノート 0 件。BIVB のアペラシオン記述による代替も**意図的に行わなかった**（パディング回避）** |
| 🔴 **Important Cuvées** | 🔴 **High** | 🔴🔴 **本ドシエ最大の成果。**①**行 1 の `exact` / `1.0` が誤りであることを、条文（5 コミューン限定・`Côte de Nuits` は AOC でない）と内部矛盾（行 2 との判定不一致）の 2 方向から確定した**<br>②**行 2 が gap ではなく unreachable であることを、canonical レコードの実在（`bachelet-gevrey-1991` / vintage 1991 一致）で確定し、重複生成を明示的に禁じた**<br>③**そのうえで「既存レコードに解決してよい」とも言わなかった —— 🏛 TTB COLA が `Vieilles Vignes` を独立した銘柄名として記録しているからである**<br>④**`label = null` が Dunn 型（不在）と本件（未印字かもしれない）で意味が違うことを分離した**<br>⚠️ **減点：どちらの行も**現物ラベルが無いと最終決着しない**（COLA のラベル画像が塞がっている）** |
| 🔴 **Canonical Conflict** | 🔴 **High** | 🔴 **5 件を機械確認で確定した。うち②（matcher の判定不一致）と③（`label = null` の意味不明）は新規の設計指摘である**<br>🔴 **事前チェック `CDX-43` を確認し、さらに `Bachelet-Ramonet ×2` と `Bernard Bachelet`（同村）とドメイン帰属という 3 段の追加発見を得た** |
| 🔴 **Staff Notes** | 🔴 **High** | 🔴 **3 つの芯と **15 の Must-Not-Say**。🔴 面積・醸造数値・1983 年・生産本数・1991 年の作柄・「ジャダ土壌」・「コート・ド・ニュイ・ヴィラージュです」・「ヴィエイユ・ヴィーニュです」・農法・公式サイト案内・姓だけの言及・Bachelet-Monnot との混同・第三者点数・「ピノ 100%」・畑の所有、の 15 を個別に塞いだ** |
| **総合** | 🔴 **Low-Medium — sub-bar。ただし unresolved を減らす方向には強く効く。** | 🔴 **言えること：この生産者が誰か（Gevrey-Chambertin の `DOMAINE BACHELET` SIRET `42400454700016`、gérant は Denis 1963 年生と Nicolas 1988 年生の 2 名）、同姓の別法人 21 件との分離、公式資料が**存在しない**こと（22 ドメイン・CDX 5 ホスト・Agence Bio 2 経路の不在証明）、`Côte de Nuits` と `Côte de Nuits-Villages` が条文上まったく別物であること、OBP 2 行の matcher 判定が**両方とも誤っている**こと、行 2 を新規作成すると重複が生まれること。**<br>🔴 **言えないこと：ワインの中身のすべて（栽培・醸造・スタイル・面積・樹齢・生産本数）、1991 年と 2006 年に何が起きたか、物理ラベルに何と刷ってあるか、2 行がどのボトルか。**<br>🔴 **本ドシエの性格：Bachelet-Monnot（Batch 5–8）と**同型**である —— 公式資料ゼロ、公的登録簿だけで組む型。違いは 2 点あり、どちらも重要である ——①**Bachelet-Monnot はメールドメインを持っていたが、こちらは何も持っていない**（不在がより深い）②**こちらは matcher の判定が 2 行とも誤っており、しかも片方が `confidence 1.0` である**（誤りがより高い信頼度で提示されている）。** |

---

## Open Questions

1. 🔴🔴 **行 2 の 1991 年ジュヴレは `Vieilles Vignes` か、村名の非 VV か。**
   🔍 **canonical は `bachelet-gevrey-1991` = `Gevrey-Chambertin Vieilles Vignes` の 1 件のみを保持する。**
   🏛 🔴 **TTB COLA はこの蔵の米国ラベルに `VIEILLES VIGNES` を冠するものと冠さないものが**別々に存在する**ことを示す。**
   🔴 **したがって「既存 1 件に解決」も「新規作成」も、いま決めると誤る可能性がある。**
   → 🔴 **決着手段は 2 つだけ：① **卓上での現物ラベル確認**（`Vieilles Vignes` の語があるか）
   ② TTB COLA の `publicFormDisplay` からラベル画像を取得する（現在 CAPTCHA で塞がっている）。**
   🔴 **①は当店で今日できる。**最優先。**

2. 🔴🔴 **行 1 の 2006 年は本当に `Côte de Nuits-Villages` か。**
   🔍 **メニューの印字は `Côte de Nuits`。🏛 これは AOC 名ではない。**
   🔴 **代替仮説：①`Côte de Nuits-Villages` の略記 ②`Bourgogne Hautes-Côtes de Nuits` の略記 ③節見出し由来の地域名。**
   → 🔴 **①〜③は現物ラベルで即決する。**卓上確認案件。**
   🔴 **確認できるまで `confidence 1.0` を信用してはならない。**

3. 🔴 **この生産者に本当に公表資料が無いのか（不在証明の完全性）。**
   🔴 **本書は 22 ドメイン・CDX 5 ホスト・Agence Bio 2 経路・INSEE 6 クエリで不在を示したが、
   **紙の資料（輸入者に配られる蔵の fiche、蔵の名刺、蔵が署名した書簡）**の可能性は潰していない。**
   → 🔴 **蔵への直接照会案件。**輸入者経由で「蔵が書いた資料はあるか」を訊くのは、輸入者資料を採用することとは別である。**

4. 🔴 **TTB COLA の `publicFormDisplay` 再試行。**
   🔴 **本セッションの測定は Batch 19 の既存測定を**更新する** —— 検索フォームと `publicDisplaySearchBasic`（COLA 詳細）は
   通常のブラウザで**完全に開通した**（Colgin エージェントの観測と一致）。curl は 2 回とも Imperva に阻まれた。**
   🔴🔴 **しかし `action=publicFormDisplay`（ラベル画像が付く唯一の経路）だけは **3 回とも CAPTCHA** が返った
   （support ID `…082437673` / `…082437785` / `…082440601` / `…082441097`）。🔒 **回避は一切行っていない**。**
   🔴 **報告：`CDX-46` は「サイト単位で開いている／閉じている」ではなく、**アクション単位で挙動が違う**。
   `publicSearchColasBasicProcess.do` と `viewColaDetails.do?action=publicDisplaySearchBasic` は開き、
   `viewColaDetails.do?action=publicFormDisplay` は閉じる。次バッチはこの粒度で記録すべきである。**
   ⚠️ 🔴 **併せて、ブリーフが警告する `publicViewAttachment.do` の取り違え（同一セッションで直前の COLA の添付が返る）には
   **一切曝露していない**（添付を 1 件も取得していないため）。md5 検証も実施していない（対象が無い）。**

5. 🔴 **`Bachelet-Ramonet` の 2 法人と `Bernard Bachelet`（Gevrey 同村）を除外リストに入れるか。**
   🏛 **`DOMAINE BACHELET-RAMONET`（`310370077`）と `DOMAINE BACHELET-RAMONET PERE ET FILS`（`429240302`）は
   同一住所・同一代表・両方稼働中である。canonical には 1 件も入っていない。**
   🏛 **`BERNARD BACHELET`（`305530636`・Gevrey-Chambertin `54 route de Beaune`・稼働中）は
   **Denis Bachelet と同じ村の別の栽培者**である。**
   → 🔴 **将来 canonical に `Bachelet-Ramonet` が入るとき、どちらの SIREN に紐づけるかを先に決めておく必要がある。**

6. 🔴 **`DOMAINE BACHELET`（`424004547`）と `DENIS BACHELET`（`349338939`）のどちらが畑を持つか。**
   🏛 **前者は NAF `01.21Z`（栽培）、後者は NAF `68.20B`（不動産賃貸）で、同じ通りに登記されている。**
   🔴 **後者が土地保有法人である可能性が高いが、**登記はそれを述べていない**。本書は推測を採らない。**
   🔴 **`D-2026-08-05-08` の SIRET 粒度分離は、**どちらが生産主体か**という点についてはこの生産者では未完である。**

7. ⚠️ **BIVB の生産者ディレクトリ。**
   ⚠️ 🔴 **`vins-bourgogne.fr` の professional directory は本調査のクエリで HTTP 404 を返した（URL 形式が変わった可能性）。
   BIVB は生産者資料ではないが、蔵の連絡先・自己申告の所在を持つことがある。次回の探索対象として残す。**

8. ⚠️ 🔴 **`domaine-bachelet.com`（GoDaddy パーキング・2025-05-02 登録）の性格。**
   ⚠️ **売却用か、なりすまし準備か、単なる投機かは判別できない。**アクセスは 1 度（114 バイトの lander リダイレクタのみ）**。
   `/lander` は追跡していない。**この生産者の名を騙るドメインが最近登録されたという事実だけを記録する。**

---

## Sources

### ✅ 生産者著作

🔴🔴 **0 件。存在しない。**（不在証明は下記 🏛 と ⚠️ に記載）

### 📄 生産者著作だが現行サイトから消えている資料（Internet Archive 経由）

🔴 **0 件。Internet Archive CDX に該当ホストのスナップショットが 1 件も存在しない。**

### 🏛 公的登録簿・規制一次資料

- 🏛 🔴 **INAO 公示 AOC « Côte de Nuits-Villages » 明細書** — `https://extranet.inao.gouv.fr/fichier/PNOCDCCoteDeNuits-Villages.pdf`
  （13 頁 / 411,669 B / `md5 1232f816222a36c1b9614422f86d7e83` / 2010-09-17 版 v2.2 / 国内異議申立手続版）
  🔴 **⚠️ 推測ファイル名 4 本（`CDC-CoteDeNuitsVillages.pdf` / `CDCCoteDeNuitsVillages.pdf` / `3-CDC-CoteDeNuitsVillages.pdf` /
  `CDC-Cote-de-Nuits-Villages.pdf`）はいずれも **HTTP 200 で 6.9 KB の HTML** を返す。`file` で本体検証した**
- 🏛 🔴 **INAO 公示 AOC « Gevrey-Chambertin » 明細書** — `https://extranet.inao.gouv.fr/fichier/PNOCDCGevreyChambertin.pdf`
  （14 頁 / 452,802 B / 2010-10-20 版 v2.2）
  🔴 **⚠️ ハイフン入り `PNOCDCGevrey-Chambertin.pdf` は HTTP 200 で HTML。同じ罠が同一セッションで 2 度出た**
- 🏛 **`recherche-entreprises.api.gouv.fr`** — 6 クエリ：
  - `?q=denis bachelet&per_page=25`（`total_results: 55`）
  - 🔴 **`?q=bachelet&activite_principale=01.21Z&per_page=25`（`total_results: 21` / 1 頁 / **全 21 件を列挙**）**：
    `AGNES BACHELET (DE VOLONTAT)` 410746606 / `AURORE BACHELET` 818916819 / **`BERNARD BACHELET` 305530636（Gevrey-Chambertin）** /
    `BERTRAND BACHELET` 508112547 / `CHRISTIAN BACHELET` 441258852 / **`DOMAINE BACHELET` 424004547（本件）** /
    `DOMAINE BACHELET VINCENT` 503039760 / `DOMAINE BACHELET-MONNOT` 481461374 /
    **`DOMAINE BACHELET-RAMONET` 310370077** / **`DOMAINE BACHELET-RAMONET PERE ET FILS` 429240302** /
    `EARL ANNICK ET JEAN MARC LAFONT` 389627589 / `EARL DE LA COUME DU ROY` 424291052 / `EARL DOMAINE BERTRAND BACHELET` 888070463 /
    `ETIENNE BACHELET` 840321541 / `GABRIEL BACHELET` 394354237 / `GROUPEMENT FONCIER AGRICOLE DE VERGY` 840343800 /
    `JEAN BACHELET` 349861393 / `JUMEAUX` 484394069 / `MADELEINE BACHELET (PRUDHON)` 423958388 /
    `MICHELLE MACCOU (BACHELET)` 412428922 / **`SCEA DOMAINE JEAN CLAUDE BACHELET ET FILS` 449564764**
  - `?q=424004547` / `?q=349338939` / `?q=305530636` / `?q=310370077` / `?q=429240302`（各法人の SIRET・dirigeants）
- 🏛 🔴 **Agence Bio opendata** — `?siret=42400454700016`（`nbTotal: 0`）／`?nom=bachelet&nb=50`（8 件・**陽性対照成立**）
- 🏛 🔴 **TTB Public COLA Registry**（通常のブラウザセッション。🔒 **CAPTCHA は 1 度も回避していない**）
  - **`publicSearchColasBasicProcess.do`：`%BACHELET%`（Either / 2012-01-01〜2026-08-08）→ **961 件****
  - **同：`%DENIS BACHELET%` → **24 件**（全件の一覧を取得）**
  - **`viewColaDetails.do?action=publicDisplaySearchBasic`：`19170001001348` / `13058001000398` / `23164001000028` の 3 件を実読**
  - 🔴 **観測された COLA 側のデータ誤り 2 件：①`11343001000220`（`Brand Name: DOMAINE BACHELET`）が
    `Class/Type 88 = DESSERT /PORT/SHERRY/(COOKING) WINE` として登録されている ②`23181001000048` の Fanciful Name が
    **`VIELLES VIGNES`**（`I` 欠落）。ブリーフが警告する「COLA 自身の格納値に誤りがある」型が本件でも再現した**
  - 🔴 **`%BACHELET%` 961 件の先頭 20 件に、`Brand Name: DOMAINE BACHELET` が **少なくとも 3 つの異なる輸入者許可番号**
    （`WA-I-1044` / `PA-I-15121`）で現れ、Fanciful Name に `CLOS DES MOUCHES` を持つ証明書まである。
    🔴 **すなわち米国ラベル上でも `DOMAINE BACHELET` は一意キーではない**（`CDX-43` の 5 度目の発動）**
- 🏛 **AFNIC RDAP** — `domaine-bachelet.fr`（registrant = **`Domaine Jean-Claude Bachelet et Fils`** / Saint-Aubin 21190 /
  登録 `2013-03-08` / 満了 `2027-03-08`）／`domainebachelet.fr`（同一 registrant）
- 🏛 **Verisign RDAP** — `domaine-bachelet.com`（登録 `2025-05-02` / NS `NS43,44.DOMAINCONTROL.COM` / GoDaddy パーキング）
- 🏛 🔴 **DNS 総当たり 22 ドメイン**（`dig` の `status:` を毎回記録）：
  **NXDOMAIN = `denis-bachelet.{com,fr,net,wine}` `denisbachelet.{com,fr,net}` `domaine-denis-bachelet.{com,fr,net,wine}`
  `domainedenisbachelet.{com,fr}` `bacheletdenis.fr` `gevrey-bachelet.fr` `domainebachelet.net`**
  **NOERROR = `domaine-bachelet.fr` / `domaine-bachelet.com` / `domainebachelet.fr` / `domainebachelet.com` / `bachelet.wine` / `bachelet.fr`**
  🔴 **陽性対照：`philipponnat.com`（A ＋ MX）と `bachelet-monnot.com`（MX のみ・A 無し）が既知どおり返る**
- 🏛 🔴 **Internet Archive CDX API** — 5 ホスト（`denis-bachelet.com*` `denisbachelet.com*` `domaine-denis-bachelet.com*`
  `denis-bachelet.fr*` `domainedenisbachelet.com*`）で **全部 0 行**。🔴 **陽性対照 `philipponnat.com*` は 2001 年からのスナップショットを返す**

### 🏷 輸入者・小売・評論の資料

🚫 🔴 **本ドシエは 1 件も採用していない。**
🔴 **探索の過程で多数（CellarTracker / wine-searcher / Sotheby's Wine / K&L / Rue Pinard / Thatcher's / SommPicks /
bourgogne-info.eu のインタビュー等）に遭遇したが、いずれも生産者による執筆であることを立証できないため、
**面積・樹齢・生産量・継承年・醸造工程のいずれも本書に取り込んでいない**。**
🔴 **とくに「4.3 ha」「1.8 ha を 18 歳で継承」「年産数百ケース」「1983 年」は、**すべてこの層に由来する**。本書は使っていない。**
🔴 **Batch 18 の Hubert Lamy が、輸入者作成の裏ラベル由来の `1ER CRU` 欠陥を canonical に持ち込んだ実例である。**

### ⚠️ 取得できなかったもの／読めなかったもの —— **到達不能は不在の証拠ではない**

| 対象 | 結果 |
|---|---|
| 🔴🔴 **TTB COLA `action=publicFormDisplay`（ラベル画像）** | ⚠️ 🔴 **取得できなかった。**🔴 **`ttbid=19170001001348`（2 回）と `23151001000048`（1 回）に対して通常のブラウザで遷移したが、3 回とも Imperva の CAPTCHA（`Your support ID is: 5964387807082437673` / `…082437785` / `…082440601` / `…082441097`）が返った**<br>🔒 🔴 **回避は一切行っていない**<br>🔴 **一方、検索フォームと `action=publicDisplaySearchBasic`（COLA 詳細）は**完全に開通した**。curl（2 回・support ID `…082427513` 他）は阻まれた**<br>🔴 **→ `CDX-46` は**アクション単位**で挙動が異なる。次バッチはこの粒度で記録すべきである**<br>⚠️ 🔴 **その結果、**物理ラベルを 1 枚も実読していない**。行 1・行 2 とも最終決着していないのはこれが直接の原因である** |
| ⚠️ **`ttbonline.gov/robots.txt`** | ⚠️ 🔴 **Imperva に阻まれて取得できなかった（curl は本文の代わりにチャレンジスクリプトを返す）。TTB の robots.txt の内容は不明である**<br>🔒 **通常のブラウザで公開検索と COLA 詳細のみを閲覧した。ロボット除外の指示があったかどうかは確認できていない** |
| ⚠️ **BIVB 生産者ディレクトリ** | ⚠️ **`vins-bourgogne.fr` の professional directory 検索 URL が HTTP 404 を返した。URL 形式が変わった可能性がある** → Open Questions 7 |
| ⚠️ **Gevrey-Chambertin コミューン公式サイト** | ⚠️ **`gevreychambertin.fr` への接続が `Connection reset by peer` で失敗した。再試行していない** |
| ⚠️ **`domaine-bachelet.fr` の HTTPS** | ⚠️ **`https://` は TLS ハンドシェイクで失敗（`tlsv1 alert internal error`）。`http://` で 301 を辿り、Saint-Aubin の別人であることを確認した** |
| ⚠️ **`jcbachelet.com`** | ⚠️ **HTTPS 接続失敗。RDAP の registrant email として記録するにとどめ、内容は取得していない**（そもそも別人であり本件の対象外） |
| ⚠️ **HVE / Terra Vitis / Demeter / Biodyvin** | ⚠️ 🔴 **照会していない。**生産者側に主張が 0 件（そもそも生産者の言葉が 0 件）であるため優先しなかった。**「取得していない」とは言わない** |
| ⚠️ **DGFiP / Etalab 地籍** | ⚠️ 🔴 **照会していない。**所有者情報が公開されていない以上、区画の帰属は確定できず、面積の主張も本書は行わないため優先しなかった |
| ⚠️ **官報公示済の在効 AOC 明細書** | ⚠️ **取得できたのは 2010 年の国内異議申立手続版（PNO 版）2 本。**🔴 **本書が引用した条項（生産コミューン一覧・近接区域・代替名称）は取消線の対象外であり、判断は変わらない。**⚠️ **収量の数値だけは取消線問題（`40 50` / `45 57`）が残るため、本書は数字を断定していない** |
| ⚠️ **生産者の紙資料** | ⚠️ 🔴 **輸入者に配られる蔵の fiche、蔵の名刺、蔵名義の書簡の可能性は潰していない** → Open Questions 3 |

⚠️ **本書の件数はすべて `obp_intake_normalized_20260804.json` と canonical export の実測から取ったものであり、
`research/out/t-01/mapping.json` は参照していない（`CDX-4`）。**
⚠️ **intake の `evidence` 文字列にある `canonical 384 生産者` は誤り（実測 383）。本書は 384 を一度も引用していない。**
🔍 **canonical export の総レコード数は **928** であり、本書はこれを機械的に実測した。**
🔒 **canonical・`REGISTER.md`・intake・matcher・`migration/`・`docs/state/`・ARIADNE のいずれも編集していない。**
