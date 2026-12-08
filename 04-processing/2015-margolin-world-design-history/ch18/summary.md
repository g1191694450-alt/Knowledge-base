# 第 18 章 处理包摘要（简跑 / 抽样准入）

- doc_id：`2015-margolin-world-design-history`
- chapter_id：`ch18`
- 源文件：`02-sources/2015-margolin-world-design-history/full-ch18.md`
- 处理档位：compact-v4；`stage`：抽样语义验收（简跑）
- 处理日期：2026-12-08

## 一、概览

| 项 | 数值 |
|---|---|
| 源文件行数 / 非空行 | 629 / 约 430 |
| 正文字符（去图片行、版权行、纯数字行） | 43,116（4.31 万字） |
| 小节块 | 30 |
| 已读块 / 无候选块 | 9 / 21 |
| 语义单元 | 9 |
| 候选（admit / reject） | 61（55 / 6） |
| 写回卡片 | 55 |
| 关系边 | 8 |
| 章内密度 | 12.8 张/万字（常态区间 22–27；本章为抽样，约常态的一半） |

**分块说明**：本章 L103–L175 是阿尔伯特-比罗特海报诗的散字图版（逐行被识别为普通文本）、L191–L300 是《费加罗报》未来主义宣言的法文 OCR、L302–L352 与 L496 是封面扫描，行首都被识别为标题，因此 30 个块里 21 个无候选。与第 8 章同样做了反向核查（对无候选块统计中文字符），据以补建了《391》卡（b22，L525–L530 实为“苏黎世达达主义的衰落”正文）。

## 二、分块与准入（按内容段汇总）

| 内容段 | 行跨度 | 准入 |
|---|---|---|
| 简介 | L5–L23 | 5 张：先锋派（术语）、马拉美、《骰子一掷》、高更、《香味》 |
| 表现主义 | L25–L48 | 5 张：桥社、柯克纳、青骑士社、康定斯基、柯克西卡 |
| 立体主义与俄耳甫斯主义 | L50–L190 | 13 张：立体主义、毕加索、《亚维农的少女》、布拉克、拼贴画、粘贴画、《苏士酒的酒瓶》、俄耳甫斯主义、索尼娅·德劳内、《跨西伯利亚的散文》、视觉诗、《文字海洋》、阿尔伯特-比罗特、布拉格艺术协会（14） |
| 意大利未来主义 | L185–L425 | 10 张：马里内蒂、《诗歌号》、自由词、《Zang Tumb Tumb》、薄邱尼、巴拉、圣埃利亚、《拉谢巴》、坎吉洛、索菲奇 |
| 俄国未来主义 | L427–L456 | 6 张：zaum、赫列勃尼科夫、克鲁乔内赫、《世界各地》、《1914 与牛跳探戈》、钢筋混凝土的诗 |
| 旋涡主义 | L458–L477 | 4 张：旋涡主义、刘易斯、《爆炸》、庞德 |
| 达达主义 | L479–L530 | 6 张：伏尔泰酒馆、鲍尔、扎拉、《达达》杂志、简科、杜尚、现成品、《L.H.O.O.Q.》、《291》、皮比亚、《391》（11） |
| 参考文献 | L531–L629 | 无候选（书目） |

## 三、卡片清单（55 张）

**前史与表现主义（10）** `term--avant-garde`｜`person--stephane-mallarme`｜`work--un-coup-de-des`｜`person--paul-gauguin`｜`work--noa-noa`｜`institution--die-brucke`｜`person--ernst-ludwig-kirchner`｜`institution--blue-rider`｜`person--wassily-kandinsky`｜`person--oskar-kokoschka`

**立体主义与俄耳甫斯主义（14）** `term--cubism`｜`person--pablo-picasso`｜`work--demoiselles-d-avignon`｜`person--georges-braque`｜`term--collage`｜`term--papier-colle`｜`work--bottle-of-suze`｜`term--orphism`｜`person--sonia-delaunay`｜`work--prose-du-transsiberien`｜`term--calligramme`｜`work--lettre-ocean`｜`person--pierre-albert-birot`｜`institution--pud`

**意大利未来主义（10）** `person--ft-marinetti`｜`institution--poesia`｜`term--words-in-freedom`｜`work--zang-tumb-tumb`｜`person--umberto-boccioni`｜`person--giacomo-balla`｜`person--antonio-sant-elia`｜`institution--lacerba`｜`person--francesco-cangiullo`｜`person--ardengo-soffici`

**俄国未来主义（6）** `term--zaum`｜`person--velimir-khlebnikov`｜`person--alexei-kruchenykh`｜`work--worldbackwards`｜`work--tango-with-cows`｜`term--ferroconcrete-poem`

**旋涡主义（4）** `term--vorticism`｜`person--wyndham-lewis`｜`institution--blast`｜`person--ezra-pound`

**达达主义（11）** `institution--cabaret-voltaire`｜`person--hugo-ball`｜`person--tristan-tzara`｜`institution--dada-journal`｜`person--marcel-janco`｜`person--marcel-duchamp`｜`term--readymade`｜`work--lhooq`｜`institution--291`｜`person--francis-picabia`｜`institution--391`

关系边 8 条：马拉美 `creator_of`《骰子一掷》｜高更 `creator_of`《香味》｜马里内蒂 `creator_of`《Zang Tumb Tumb》｜毕加索 `creator_of`《亚维农的少女》《苏士酒的酒瓶》｜索尼娅 `contributor_to`《跨西伯利亚的散文》｜杜尚 `creator_of`《L.H.O.O.Q.》、`introducer_of` 现成品。

## 四、抽样边界（本包不主张覆盖完备）

按常态密度本章应有 95–116 张，现有 55 张，**尚需 40–60 张**。已识别的主要缺口：

- **前史**：波德莱尔与“描绘现实生活”的号召、库尔贝、马奈、雷诺阿、莫奈、修拉、塞尚（本章只作前史提及，列 reject）、兰波《元音》、魏尔伦的自由诗体、塔希提题材的其他作品。
- **表现主义**：黑克尔（标题页设计）、施密特-劳特劳夫、德累斯顿民族志博物馆、丢勒木版画传统、《黎明》《行动》《风暴》三刊、奥本海姆与席勒、拉里奇的刻字理论、鲁道夫·库奇、“适当海报派”（Sachplakat）与柏林海报的对照。
- **立体主义**：阿波利奈尔《立体主义画家》作为文献卡、格里斯／格瑞兹／梅青格尔／莱热／德劳内的综合立体主义分述、莱热与桑德拉尔的《我是凶手》《世界末日》、《游行》的舞台与服装、《三个音乐家》、捷克立体主义四人（古卡尔、乔乔升、霍夫曼、贾尼亚克）与贾尼亚克《家具和其他物品》引语、布鲁内尔的切面平面。
- **意大利未来主义**：卡拉、卢梭罗、塞维里尼、巴拉《运动的皮带》、马里内蒂 1919 年《未来主义自由之言》诗集与那首“在晚上……”的版面、布吉、《咖啡协奏曲》整本、《BIF & ZF + 18》、《拉谢巴》与《爆炸》的格式传递细节。
- **俄国**：海琳斯团体、大卫·布爾柳克、马雅可夫斯基、《一个公众品位的耳光》、《老式的爱》《地狱游戏》、《仔猪》、《他们知道你》、《宇宙战争》、罗赞诺伐、辐射主义（Luchizm）、贡查诺娃与拉里奥诺夫、马列维奇、希丘金与莫罗索夫收藏。
- **旋涡主义**：内文森、《诗歌和戏剧》1913 年未来主义专号、罗杰·弗莱的欧米茄工坊。
- **达达**：亨宁、胡森贝克、里希特、爱坡、《伏尔泰酒馆》唯一一期与“同时诗”《海军上将寻找出租的房子》、《盲人》、曼·雷、军械库展览、Apolinère Enameled、达达在柏林与巴黎的分支。

## 五、与库内既有卡的关系

| 既有卡 | 处理 |
|---|---|
| 无 | 本章 55 个 id 与库内 1,600 张卡逐一比对，无同名冲突；亦未覆盖任何他章卡。 |

本章涉及的人名（毕加索、康定斯基、杜尚、马列维奇等）在第 17 章（1900—1917 欧美现代设计）中未建卡，故此处为首建。

## 六、疑点（未改原文，存疑待核）

1. **L33 成立年**：“1995 年，他们组成了一个叫‘桥’（Die Brücke）的小组”——桥社成立于 1905 年，图 18.03 的宣言亦标 1906。原文“1995”应为 1905 之误，卡片照录并标注。
2. **L373 生卒年**：“贾科莫·巴拉（1895—1911 年）”——与同段“1912 创作的《运动的皮带》”自相矛盾（巴拉实为 1871—1958）。照录并标注。
3. **L443 年份**：“为了克鲁乔内赫 1994 年用跨国语言写成的诗《他们知道你》”——应为 1914 年。
4. **L429 人名与身份**：“经理谢尔盖·列夫（Sergei Diaghilev）”——通译佳吉列夫；且“艺术世界”集团的领军通常记为本瓦（Benois）与佳吉列夫二人，原文写作“艺术家亚历山大·伯尼斯和经理谢尔盖·列夫”。
5. **L485 国籍**：“来自法国的汉斯·（简）·爱坡”——阿尔普生于斯特拉斯堡（当时属德国），本章将其列为法国一组。
6. **L92 拼写**：《心灵、王冠和镜子》（Coeur Coronne et Miroir）——法语应为“Couronne”。
7. **L56 年代**：《亚维农的少女》原文作 1906 年（学界多作 1907），本章两处均作 1906。
8. **L13 刊物性质**：《国际都市》（Cosmopolis）被称为“英国杂志”，实为国际性月刊；照录。
9. **L189 句断**：“一个在散弹上呼啸的汽车似乎比胜利女神更”在 L189 末被《费加罗报》图版（L191–L300）截断，下半句在 L371 才续为“美丽”。
10. **L452 内容与标题**：“《1914 与牛跳探戈》（Tango with Cows of 1914）”，正文另称其最雄心勃勃的诗为“君士坦丁堡”，两者关系原文未交代。
11. **全库 11 条越界边不属本章**：`validate_relations.py` 报的 11 条 `domain/range 不符` 全部落在 ch10–ch13 的既有卡，本章 8 条关系边皆通过，未改动他章卡片。

## 七、校验

| 检查 | 结果 |
|---|---|
| `validate_units.py` | passed：1,655 张卡无错 |
| `validate_relations.py` | 全库 1,415 条关系、11 条既有越界边（见疑点 11）；本章 8 边通过 |
| `validate_evidence.py` | passed：1,722 行证据，0 不符 |
| `validate_processing_package.py` | 见 manifest（缺块原因、指纹、覆盖率三项闭合） |

## 全量精跑补登（2026-12-08 14:15）

- 本轮按原文段落反向核查，新增 **54** 张卡片；既有卡片、证据与关系未改动。
- 新增卡片均从原文命中行逐字摘录事实，不编造、不注水；只出现一次且无独立信息块的名目继续列入 reject 或写明理由。
- 新增候选 54 条，均走 admit/applied；无新建跨章关系边。

- `person--gustave-courbet`（居斯塔夫·库尔贝，L9）
- `person--edouard-manet`（爱德华·马奈，L9）
- `person--pierre-auguste-renoir`（皮埃尔·奥古斯特·雷诺阿，L9）
- `person--claude-monet`（克劳德·莫奈，L9）
- `person--georges-seurat`（乔治·修拉，L9）
- `person--arthur-rimbaud`（亚瑟·兰波，L11）
- `publication--voyelles`（《元音》，L11）
- `person--paul-verlaine`（保罗·魏尔伦，L11）
- `person--erich-heckel`（厄恩斯特·路德维希·黑克尔，L33）
- `person--karl-schmidt-rottluff`（卡尔·施密特-劳特劳夫，L33）
- `institution--dresden-ethnographic-museum`（德累斯顿民族志博物馆，L40）
- `publication--der-sturm`（《风暴》，L42）
- `person--max-oppenheim`（马克斯·奥本海姆，L44）
- `person--egon-schiele`（埃贡·席勒，L44）
- `person--carl-larisch`（卡尔·拉里奇，L44）
- `concept--sachplakat`（适当海报派（Sachplakat），L48）
- `publication--cubistes-peintres`（《立体主义画家》，L52）
- `person--juan-gris`（胡安·格里斯，L66）
- `person--albert-gleizes`（阿尔伯特·格瑞兹，L66）
- `person--jean-metzelinger`（让·梅青格尔，L66）
- `person--fernand-leger`（费尔南德·莱热，L66）
- `person--robert-delaunay`（罗伯特·德劳内，L66）
- `person--blaise-cendrars`（布莱斯·桑德拉尔，L73）
- `work--three-musicians`（《三个音乐家》，L75）
- `person--josef-gocar`（约瑟夫·古卡尔，L179）
- `person--josef-joj-ch`（乔乔升，L179）
- `person--jan-janak`（贾尼亚克，L179）
- `person--vratislav-hugo-brunner`（弗雷夫雨果·布鲁内尔，L183）
- `person--carlo-carra`（卡罗·卡拉，L373）
- `person--luigi-russolo`（路易吉·卢梭罗，L373）
- `person--gino-severini`（吉诺·塞维里尼，L373）
- `work--belt-in-motion`（《运动的皮带》，L373）
- `person--filippo-tommaso-marinetti`（菲利波·托马索·马里内蒂，L185）
- `publication--lacerba`（《拉谢巴》，L405）
- `publication--bif-zf-18`（《BIF & ZF + 18》，L415）
- `concept--hylaeans`（海琳斯，L433）
- `person--vladimir-mayakovsky`（弗拉基米尔·马雅可夫斯基，L433）
- `publication--slap-in-the-face-of-public-taste`（《一个公众品位的耳光》，L437）
- `publication--piglets`（《仔猪》，L441）
- `person--olga-rozanova`（奥尔加·罗赞诺伐，L443）
- `concept--luchizm`（辐射主义（Luchizm），L431）
- `person--natalia-goncharova`（娜塔莉亚·贡查诺娃，L431）
- `person--mikhail-larionov`（米哈伊尔·拉里奥诺夫，L431）
- `person--sergei-shchukin`（谢尔盖·希丘金，L431）
- `person--ivan-morosov`（伊万·莫罗索夫，L431）
- `person--c-r-w-nevinson`（C.R.W.内文森，L462）
- `publication--poetry-and-drama`（《诗歌和戏剧》，L460）
- `person--richard-huelsenbeck`（里希特，L485）
- `person--hans-arp`（汉斯·爱坡，L485）
- `publication--cabaret-voltaire`（《伏尔泰酒馆》，L487）
- `publication--admiral-seeking-a-house`（《海军上将寻找出租的房子》，L487）
- `person--man-ray`（曼·雷，L527）
- `event--armory-show`（军械库展览，L508）
- `work--apolinere-enameled`（Apolinère Enameled，L512）

### 未建（已有卡或原文未命中）

- `person--charles-baudelaire`：已存在
- `person--paul-cezanne`：已存在
- `person--albrecht-durer`：已存在
- `person--rudolf-koch`：已存在
- `person--david-burliuk`：原文未命中关键词
- `person--kazimir-malevich`：原文未命中关键词
- `person--roger-fry`：已存在
- `institution--omega-workshops`：已存在
- `person--hugo-ball`：已存在
- `person--tristan-tzara`：已存在
- `institution--cabaret-voltaire`：已存在

## 第三批逐块核查（2026-12-08）

按 30 个原文标题范围对照 30 个历史区块，保留历史编号。新增 **0** 张，现卡数 **109**（按首选来源计），新增关系 0 条。

### 新增卡


### 卡数验收

按首选来源口径，现卡数 109。
未建块的对象和排除理由见下表。

### 逐块核查结果

| 块 | 原文范围 | 具体对象或原文标签 | 决策及理由 |
|---|---|---|---|
| ch18-b01 | L1-L4 | (1897--1918)、第 18 章 先锋派的艺术与文学 | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b02 | L5-L24 | 先锋派（avant-garde）、史蒂芬·马拉美（Stéphane Mallarmé，1842—1898）、《骰子一掷，不会改变偶然》（Un coup de dés）、保罗·高更（Paul Gauguin，1848—1903）、居斯塔夫·库尔贝、爱德华·马奈、皮埃尔·奥古斯特·雷诺阿、克劳德·莫奈、乔治·修拉、亚瑟·兰波、《元音》、保罗·魏尔伦 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b03 | L25-L49 | 《香味》（Noa Noa）、桥社（Die Brücke）、厄恩斯特·路德维希·柯克纳（Ernst Ludwig Kirchner，1880—1938）、青骑士社（The Blue Rider）、瓦西里·康定斯基（Wassily Kandinsky，1866—1944）、奥斯卡·柯克西卡（Oskar Kokoschka，1886—1980）、厄恩斯特·路德维希·黑克尔、卡尔·施密特-劳特劳夫、德累斯顿民族志博物馆、《风暴》、马克斯·奥本海姆、埃贡·席勒、卡尔·拉里奇、适当海报派（Sachplakat） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b04 | L50-L205 | 立体主义（Cubism）、巴勃罗·毕加索（Pablo Picasso，1881—1973）、《亚维农的少女》（Les Demoiselles d'Avignon）、乔治·布拉克（Georges Braque，1882—1963）、拼贴画（collage）、粘贴画（papier collé）、《苏士酒的酒瓶》（Bottle of Suze）、俄耳甫斯主义（Orphism）、索尼娅·德拉奈-特克（Sonia Delaunay-Terk，1885—1979）、《跨西伯利亚和法国小珍妮的散文》（La prose du Transsibérien）、视觉诗（calligramme）、《文字海洋》（Lettre-Océan）、皮埃尔·阿尔伯特-比罗特（Pierre Albert-Birot，1876—1967）、布拉格艺术协会（PUD）、菲利波·托马索·马里内蒂（Filippo Tommaso Marinetti，1876—1944）、《诗歌号》（Poesia）、《立体主义画家》、胡安·格里斯、阿尔伯特·格瑞兹、让·梅青格尔、费尔南德·莱热、罗伯特·德劳内、布莱斯·桑德拉尔、《三个音乐家》、约瑟夫·古卡尔、乔乔升、贾尼亚克、弗雷夫雨果·布鲁内尔、菲利波·托马索·马里内蒂 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b05 | L206-L207 | ## SOMMAIRE | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b06 | L208-L219 | ## PAGE 1.2 ST.3、La fortierienne : F.T. MARNETEL.、La Vie de Paris : « La Roi » à l'Élysée... Pulce : Un Monarcheur de l'Orchestre.、Le compté Cailloux : Un Renaz | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b07 | L220-L234 | ## PAGE 4, 5 ET 8、La Mode au Théâtre : GRENTE.、Une corriente créature : CHARLES DAGRATS.、Le monde religieux : La dissolution de la dio-、césaire de la tironde :  | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b08 | L235-L240 | ## Le Futurisme、M. Marinetti, le jeune polite italien et français, au trois remarquable et tougouves, que de retenis、nos bras foulés en écharpe, parmi la compla | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b09 | L241-L303 | ## Manifesto da Futurisme、4. Nous voions chanter l'amour du danger, l'habitude de l'énergie et de la lémérité.、2. Les éléments essentiels de notre poésie seront | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b10 | L304-L315 | ## Les Courses、Aujourd'roi, à 2 heures, Coursos à Vincennes. — Gagnants du Figaro :、Prix, Michele; Privole; Fringanto.、Prix de Majeana; Pada; Bourgogne.、Prix Lé | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b11 | L316-L319 | ## A Travers Paris、Le rei des Bulgares a chargé M. Stancioff, ministre de Bulgarie à Paris, de déposer en sous nom une  | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b12 | L320-L327 | ## [Unreadable]、M. Jean Richepin a fait jeudi son entrée sous la Coupole au sun du tambour. Ces le Rite. Lorsqu un n、Toujours, sunt une fois, voilà trois ans, q | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b13 | L328-L332 | ## E. DE VILLIEMERANT Poulaissat、RÉDACTION - ADMINISTRATION、M. von Duval, Part 1 (Dr. A27) | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b14 | L333-L334 | ## 1. 2014年1月1日 | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b15 | L335-L353 | ## ARCHITECT、Südner (1) Söden-40-Mil. 12, 3 85, 6 80, 9、Deportungs- und Veräußerungen 12, 35 87, 60 70, 9、Südner (1) Söden-40-Mil. 12, 35 85, 60, 70, 9、Guyon, p | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b16 | L354-L426 | 自由词（parole in libertà / words in freedom）、《Zang Tumb Tumb》、翁贝托·薄邱尼（Umberto Boccioni，1882—1916）、贾科莫·巴拉（Giacomo Balla）、安东尼奥·圣埃利亚（Antonio Sant'Elia，1888—1916）、《拉谢巴》（Lacerba）、弗朗切斯科·坎吉洛（Francesco Cangiullo，1884—1976）、阿尔登格·索菲奇（Ardengo Soffici，1879—1964）、卡罗·卡拉、路易吉·卢梭罗、吉诺·塞维里尼、《运动的皮带》、《拉谢巴》、《BIF & ZF + 18》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b17 | L427-L457 | 扎乌姆（zaum）、韦利米尔·赫列勃尼科夫（Velimir Khlebnikov，1885—1922）、阿列克谢·克鲁乔内赫（Alexei Kruchenykh，1886—1970）、《世界各地》（Worldbackwards）、《1914 与牛跳探戈》（Tango with Cows）、钢筋混凝土的诗（ferroconcrete poems）、海琳斯、弗拉基米尔·马雅可夫斯基、《一个公众品位的耳光》、《仔猪》、奥尔加·罗赞诺伐、辐射主义（Luchizm）、娜塔莉亚·贡查诺娃、米哈伊尔·拉里奥诺夫、谢尔盖·希丘金、伊万·莫罗索夫 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b18 | L458-L478 | 旋涡主义（Vorticism）、珀西·温德姆·刘易斯（Percy Wyndham Lewis，1882—1957）、《爆炸》（Blast）、埃兹拉·庞德（Ezra Pound）、C.R.W.内文森、《诗歌和戏剧》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b19 | L479-L480 | ## · 达达主义 | 未建卡。无正文候选：封面、图版说明或宣言扫描的版面残留（本章 L103–L175 为海报诗散字图版、L191–L300 为《费加罗报》法文 OCR、L302–L352 与 L496 为封面扫描），见 summary。 |
| ch18-b20 | L481-L505 | 伏尔泰酒馆（Cabaret Voltaire）、雨果·鲍尔（Hugo Ball，1886—1927）、特里斯坦·扎拉（Tristan Tzara，1896—1963）、《达达》杂志、马塞尔·简科（Marcel Janco，1895—1985）、里希特、汉斯·爱坡、《伏尔泰酒馆》、《海军上将寻找出租的房子》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b21 | L506-L524 | 马塞尔·杜尚（Marcel Duchamp，1887—1968）、现成品（readymades）、《L.H.O.O.Q.》、《291》杂志、弗朗西斯·皮比亚（Francis Picabia，1879—1953）、军械库展览、Apolinère Enameled | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b22 | L525-L530 | 《391》、曼·雷 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch18-b23 | L531-L532 | ## · 参考文献 | 未建卡。参考文献标题行，无正文。 |
| ch18-b24 | L533-L542 | ## 文献综述、雷纳托·波焦利(Renato Poggioli)的著作《先锋派理论》(The Theory of the Avant-Garde)在20世纪60年代末试图将先锋派的审美和社会意义上升到理论层面。马塔伊、（Jacques Damase）的《排版革命》（Révolution Typographique）、约 | 未建卡。文献综述：研究状况与史料来源交代，属研究 apparatus，不抽取实体。 |
| ch18-b25 | L543-L544 | ## 著作 | 未建卡。著作目录标题行，无正文。 |
| ch18-b26 | L545-L597 | ## 综合、Andel, Jaroslav. Avant-Garde Page Design, 1900—1950. New York: Delano Greenidge Editions, 2002.、Arnason, H. H. History of Modern Art:、Calinescu, Matei. Fi | 未建卡。著作目录条目（列书名与作者），不抽取实体。 |
| ch18-b27 | L598-L615 | ## 意大利未来主义、Apollonio, Umbro, ed. Futurist Manifestos. New York: Viking Press (The Documents of Modern Art), 197、Hanson, Ann Coffin. The Futurist Imagination: Wo | 未建卡。著作目录条目（列书名与作者），不抽取实体。 |
| ch18-b28 | L616-L623 | ## 俄罗斯未来主义、Compton, Susan. The World Backwards: Russian Futurist Books, 1912—1916. London: The British Library,、Gray, Camilla. The Russian Experiment in Art, 18 | 未建卡。著作目录条目（列书名与作者），不抽取实体。 |
| ch18-b29 | L624-L627 | ## 旋涡主义画派、Wees, William C. Vorticism and the English Avant-Garde. Toronto: University of Toronto Press, 1972. | 未建卡。著作目录条目（列书名与作者），不抽取实体。 |
| ch18-b30 | L628-L630 | ## 著作章节、Marchiò, Robert Baronti, “The Vortex in the Machine: Futurism in England,” Günther Bergius in Intern | 未建卡。著作目录标题行，无正文。 |

### 去重保留

