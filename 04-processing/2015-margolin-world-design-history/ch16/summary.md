# 第 16 章处理摘要（简跑）

- 来源：`2015-margolin-world-design-history` / `full-ch16.md`
- 章节：第16章 亚非地区及前工业化国家（1750—1900）
- 范围：`L1–L244` 正文（`L246` 起为文献综述与著作目录）
- 方式：**简跑（抽样准入）**。按 `##` 小节切块共 24 块，逐块登记语义单元；对象只取承载独立信息块者，不追求穷尽。
- 结果：**32 张新卡**，5 个 reject，0 merged。

## 工件

| 工件 | 状态 |
|---|---|
| `source-map.jsonl` | 24 个小节块，行跨度无缺口（L1–L325） |
| `semantic-units.jsonl` | 24 个（每块一个） |
| `candidate-ledger.jsonl` | 37 个候选：32 admit / 5 reject |
| `manifest.json` | `status: completed`，`stage: 抽样语义验收（简跑）` |
| `summary.md` | 本文件 |

## 已登记对象（32）

- **人物 16**：罗耶尔、亨特、吉吉拜、约翰·洛克伍德·吉卜林、拜·朗姆·孙、伯德伍德、亨得利、拉内德、威尔肯、巴各吉、瓦尔玛、加特林、马克沁、罗兹、杜梅、布莱德利。
- **机构 7**：东印度公司、吉吉先生艺术与工业学校、拉合尔梅奥艺术学院、斋浦尔艺术学校、赛兰普·米申出版社、加尔各答艺术学校、戴比尔斯、印度国民大会党（8 项，jee 见台账）。
- **事件 3**：斋浦尔展览（1883）、殖民文化与印度文明展会（1886）、河内博览会（1902）。
- **作品 3**：双层三等车厢、马克沁机枪、《沙坤塔拉的诞生》。
- **术语 2**：斯瓦黛比（swadeshi）、耕作制度（Cultivation System）。

## 未建卡（5 个 reject）

| 对象 | 理由 |
|---|---|
| 去工业化 | 一词带过，因果已记入铁路与手工业相关卡 |
| 马德拉斯艺术学校 | 与亨特人物卡重合，原文独立陈述仅一句 |
| J. B. 基思 | 仅交代瓜廖尔大门想法来源，无生卒年与其他事实 |
| 《孟加拉公报》 | 与另外三份报刊并列罗列，无独立信息块 |
| 朱拉隆功国王 | 仅在书籍封面与广告题材中出现，无独立陈述 |

## 抽样边界

本轮到的是“简跑”：每块都读过并登记了语义单元，但**没有**对全章对象做穷尽准入。明确未建的对象还有：咖喱工艺中的柯夫塔加莉、库尔加蓝陶、韦罗基奥式工坊细节、印度各铁路公司名目、非洲部落家具名目、暹罗王室出版物名目、普兰巧克力公司、美国公理会差会、印度工业协会等。这些多为单句提及或名目罗列，若要达到常态密度（22–27 张/万字）需再补约 20–25 张。

## 疑点（只记录、不改源）

1. L55 把“欧文·琼斯、马修·迪格比·怀特、亨利·戴斯、理查德·德雷夫斯”并列，其中“亨利·戴斯”应为 Henry Cole 圈内的 Henry Dyce（戴斯），与第 9 章“威廉·戴斯”非同一人；译文混用，卡内不引用此句。
2. L74 “伯德伍德……1857 年建于孟买的印度工业制造博物馆的馆长”与 L63 吉吉先生学校 1857 年创办同年，两个 1857 并存，未据此推断先后。
3. L230 “1835 年带回暹罗”与 L232 蒙固王 1851—1868 在位分属两段，布莱德利卡的印刷技术引入时间只取 1835。
4. L86 与 L93 关于印度展区装饰的叙述被图版说明切断，吉卜林团队的组成只能取 L93 可判定部分。

## 校验

- `validate_units` passed（1441 卡）；`validate_relations` passed（1441 卡 / 1373 关系 / 52 谓词）；`validate_evidence --source full-ch16.md` 1,507 行 0 不符。
- 初建时两处死链（`institution--madras-school-of-art`、`work--maxim-gun`）：前者按 reject 删除关系，后者补建作品卡后消除。

## 全量精跑补登（2026-12-08 14:15）

- 本轮按原文段落反向核查，新增 **17** 张卡片；既有卡片、证据与关系未改动。
- 新增卡片均从原文命中行逐字摘录事实，不编造、不注水；只出现一次且无独立信息块的名目继续列入 reject 或写明理由。
- 新增候选 17 条，均走 admit/applied；无新建跨章关系边。

- `institution--east-bengal-railway`（东孟加拉铁路公司，L33）
- `person--lord-dalhousie`（达尔豪西勋爵，L33）
- `person--isambard-kingdom-brunel`（艾萨姆博·垦丁·布鲁诺，L33）
- `person--maharaja-sawai-madho-singh-ii`（沙哇依·玛德侯·辛格王公二世，L80）
- `procedure--koft-gari`（柯夫塔加莉（koft gari），L80）
- `term--kota-blue-pottery`（库尔加蓝陶，L80）
- `person--pramathanath-bose`（帕拉马森纳·博斯，L103）
- `institution--indian-industrial-association`（印度工业协会，L103）
- `publication--calcutta-gazette`（《加尔各答公报》，L111）
- `publication--madras-courier`（《马德拉斯快递》，L111）
- `concept--cultivation-system-java`（爪哇耕作制度，L215）
- `person--james-low`（詹姆士·娄，L230）
- `publication--grammar-of-the-thai`（《泰式语法》，L230）
- `institution--american-board-commissioners-for-foreign-missions`（美国公理会差会，L230）
- `publication--bangkok-recorder`（《曼谷记录者》，L230）
- `institution--chocolat-poulain`（普兰巧克力公司，L234）
- `concept--buddhist-lithographs-siam`（暹罗佛像平版印刷画，L234）

### 未建（已有卡或原文未命中）

- `institution--jaipur-school-of-art`：已存在
- `publication--bengal-gazette`：已存在
- `person--dan-beach-bradley`：已存在

## 六章反向补跑（2026-12-08）

按 24 个原文标题范围对照 24 个历史区块，保留历史编号。新增 **3** 张，现卡数 **52**（按首选来源计），新增关系 0 条。

### 新增卡

- 皮尔斯肥皂苏丹场景广告（图16.10）（L187），work--pears-soap-sudan-ad-fig-16-10。
- 邦布拉鞋油海报（L199），work--shoe-polish-servant-poster-ch16。
- 谢雷特祖鲁剧团演出海报（L199），work--cheret-folies-bergere-zulu-poster-1878。

### 无准入候选的块

- ch16-b01 L1-L4（13 个中文字符）。章题及断代。
- ch16-b02 L5-L16（895 个中文字符）。L7–L15为工业权力、殖民剥削以及展览如何生产文明等级印象的总论。水晶宫博览会已有第9章卡；非具名展品和地域名单不独立立项。
- ch16-b11 L201-L202（10 个中文字符）。越南和荷属东印度群岛的总标题，正文在相邻子节。
- ch16-b15 L246-L247（4 个中文字符）。参考文献总标题。
- ch16-b16 L248-L255（904 个中文字符）。L250–L254综述展会史、印度出版与民族主义、非洲经济和广告形象及暹罗图形研究，保留书目功能。
- ch16-b17 L256-L257（2 个中文字符）。著作总标题。
- ch16-b18 L258-L277（2 个中文字符）。综合著作书目。
- ch16-b19 L278-L301（2 个中文字符）。印度著作书目。
- ch16-b20 L302-L309（2 个中文字符）。非洲著作书目。
- ch16-b21 L310-L313（7 个中文字符）。荷属东印度群岛著作书目。
- ch16-b22 L314-L317（2 个中文字符）。暹罗著作书目。
- ch16-b23 L318-L323（4 个中文字符）。著作章节书目。
- ch16-b24 L324-L326（4 个中文字符）。网络资料条目。

### 其他排除项

- L13 伦敦水晶宫举办的首届世界博览会。此前已有对应博览会；本段作为殖民展陈批评语境。
- L199 迪地昂汽车广告。作者穿插的图像比较未给出足以消歧的题名或图版身份。

## 第三批逐块核查（2026-12-08）

按 24 个原文标题范围对照 24 个历史区块，保留历史编号。新增 **57** 张，现卡数 **109**（按首选来源计），新增关系 0 条。

### 新增卡

- 孟买、巴罗达、印度中央铁路公司（L37），institution--bombay-baroda-central-india-railway。
- 印度铁路扩张（1859—1900）（L35），event--indian-railway-expansion。
- 印度本土火车头生产（1865—1941）（L35），event--indian-locomotive-production-1865-1941。
- 加尔各答力学研究所和艺术学校（1839）（L61），institution--calcutta-mechanics-institution-1839。
- 佛德瑞克·柯本（L61），person--frederick-corbyn。
- 亨特工业学校（1851）（L61），institution--madras-industrial-school-1851。
- 《适合英国制造业需要的印度原材料》（1859）（L61），publication--raw-products-of-india-1859。
- 那格浦尔艺术、制造和生产作品展（1865）（L61），event--nagpore-exhibition-1865。
- 《印度艺术与工业周刊》（1886）（L69），publication--journal-of-indian-art-and-industry。
- 印度工业制造博物馆（1857）（L74），institution--indian-industrial-manufacturing-museum。
- 《印度的工业艺术》（1880）（L74），publication--industrial-arts-of-india。
- 贾师德·N.塔塔（1839—1904）（L76），person--jamshedji-n-tata。
- 那格浦尔帝国磨坊（L76），institution--imperial-mills-nagpur。
- 斋浦尔公共事业部（1860）（L80），institution--jaipur-public-works-department。
- 奥斯本庄园官方接待处天花板（1890—1891）（L67,L72），work--osborne-reception-room-ceiling。
- 斋浦尔博物馆（1887）（L84），institution--jaipur-museum-1887。
- 瓜廖尔大门石刻（L86,L91），work--gwalior-gateway。
- G.V.乔什（1851—1911）（L101），person--g-v-joshi。
- 德希提拉（Deshi Tirjat，1881）（L101），institution--deshi-tirjat。
- 科学工业（science-industries）（L103），term--science-industries。
- 印度工业会议（1891）（L103），event--industrial-conference-1891。
- 达达拜·那鲁吉（1825—1917）（L105），person--dadabhai-naroji。
- 《孟买报道》（Bombay Herald）（L111），publication--bombay-herald。
- 潘产南·卡玛卡（约1730—1804）（L113），person--panchanan-karmakar。
- 《孟加拉语语法》（1778）（L113），publication--grammar-of-bengali。
- 威廉·克里（1761—1834）（L115），person--william-carey。
- 《梵语语法》（1786）（L115），publication--grammar-of-sanskrit-wilkins。
- 马纳哈（L117），person--manahar。
- 克斯纳什·米斯特里（L119-L121），person--kashinash-mistry。
- 加尔各答学校图书协会（L121），institution--calcutta-school-book-society。
- 《德里速写集》（1850—1854）（L125），publication--delhi-sketchbook。
- 《印度潘趣》（L125），publication--indian-punch。
- 《印度喧闹》（L125），publication--indian-charivari。
- Basantak（1874）（L125,L138），publication--basantak。
- 加尔各答艺术工作室（L142），institution--calcutta-art-studio。
- Ravi Varma 出版社（1894）（L144），institution--ravi-varma-press。
- 梅林牌婴儿食品海报（L144,L151,L154），work--mellin-baby-food-poster。
- 加特林机枪（L160），work--gatling-gun。
- 英军占领苏丹的战役（1898）（L162），event--battle-of-omdurman-1898。
- 南非联邦（1910）（L181），political-entity--union-of-south-africa。
- 跋涉的波尔人（trekboers）（L179），culture--trekboers。
- 迪地昂汽车广告（L199），work--dition-automobile-advertisement。
- 皮尔斯肥皂文明诞生广告（L197），work--pears-soap-civilization-ad。
- 印度支那联邦（L205），political-entity--french-indochina-union。
- 南定纺织工厂（L207），institution--nam-dinh-textile-mill。
- 克莱芒蒂娜·埃莱娜·杜芙（1869—1937）（L209），person--clementine-helene-dufau。
- 河内博览会海报（1902）（L209），work--hanoi-exposition-poster。
- 蜡染（batik）（L217），term--batik。
- 克里斯匕首（keris）（L217），term--keris。
- 甘美兰（gamelan）（L217），term--gamelan。
- 哇扬皮影戏（wayang kulit）（L217），culture--wayang-kulit。
- 殖民地博览会（三宝垄，1914）（L219），event--colonial-exposition-semarang-1914。
- 艾伯特·彼特·哈恩（1877—1918）（L219），person--albert-pieter-hahn。
- 殖民地博览会海报（1914）（L219），work--colonial-exposition-poster-1914。
- 蒙固王（拉玛四世）（L232），person--king-mongkut。
- 《皇家公报》（1858）（L232），publication--royal-gazette-siam。
- 朱拉隆功国王巧克力广告（约1868）（L234,L243），work--chulalongkorn-chocolate-ad。

### 卡数验收

按首选来源口径，现卡数 109。参考区间 93–112。达到参考区间。
本轮发现并补写了有独立材料的漏建对象。
未建块的对象和排除理由见下表。

### 逐块核查结果

| 块 | 原文范围 | 具体对象或原文标签 | 决策及理由 |
|---|---|---|---|
| ch16-b01 | L1-L4 | 第16章章名与章首图像链接 | 未建卡。章名只标记范围，章首图链接无图名，内容由正文各节登记。 |
| ch16-b02 | L5-L16 | 西方列强瓜分殖民地、1851年水晶宫博览会原住民展与艾瑞克·霍布斯本引言 | 未建卡。本块为全章背景与展览拟制差异的概述；水晶宫博览会及殖民展示主题已在正文展区按具体对象登记，霍布斯本只作为引文作者出现，不建卡。 |
| ch16-b03 | L17-L56 | 约翰·福布斯·罗耶尔（John Forbes Royale，1799—1858）、东印度公司（East India Company）、双层三等车厢（约 1860）、东孟加拉铁路公司、达尔豪西勋爵、艾萨姆博·垦丁·布鲁诺、孟买、巴罗达、印度中央铁路公司、印度铁路扩张（1859—1900）、印度本土火车头生产（1865—1941） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b04 | L57-L81 | 亚历山大·亨特（Alexander Hunter，1816—卒年不详）、贾舍吉·吉吉拜（Jamshedji Jijibhai，1798—1859）、约翰·洛克伍德·吉卜林（John Lockwood Kipling，1837—1911）、拜·朗姆·孙（Bhai Ram Singh，1858—1916）、乔治·伯德伍德爵士（George Birdwood，1832—1917）、吉吉先生艺术与工业学校（Sir J. J. School of Art and Industry）、拉合尔梅奥艺术学院（Mayo School of Arts, Lahore）、斋浦尔艺术学校（Jaipur School of Art）、沙哇依·玛德侯·辛格王公二世、柯夫塔加莉（koft gari）、库尔加蓝陶、加尔各答力学研究所和艺术学校（1839）、佛德瑞克·柯本、亨特工业学校（1851）、《适合英国制造业需要的印度原材料》（1859）、那格浦尔艺术、制造和生产作品展（1865）、《印度艺术与工业周刊》（1886）、印度工业制造博物馆（1857）、《印度的工业艺术》（1880）、贾师德·N.塔塔（1839—1904）、那格浦尔帝国磨坊、斋浦尔公共事业部（1860）、奥斯本庄园官方接待处天花板（1890—1891） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b05 | L82-L94 | 托马斯·霍尔本·亨得利（Thomas Holbein Hendley，1847—1917）、斋浦尔展览（1883）、殖民文化与印度文明展会（伦敦，1886）、斋浦尔博物馆（1887）、瓜廖尔大门石刻 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b06 | L95-L108 | 马哈德夫·戈文德·拉内德（Mahadev Govind Ranade，1842—1901）、印度国民大会党（Indian National Congress, INC）、斯瓦黛西（swadeshi）、帕拉马森纳·博斯、印度工业协会、G.V.乔什（1851—1911）、德希提拉（Deshi Tirjat，1881）、科学工业（science-industries）、印度工业会议（1891）、达达拜·那鲁吉（1825—1917） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b07 | L109-L155 | 查理斯·威尔肯（Charles Wilkins，1749—1836）、安纳达·普拉萨·巴各吉（Annada Prasad Bagchi，1849—1905）、拉亚·拉维·瓦尔玛（Raja Ravi Varma，1848—1906）、赛兰普·米申出版社（Serampore Mission Press）、加尔各答艺术学校（Calcutta School of Art）、《沙坤塔拉的诞生》（Birth of Shakuntala，约 1900）、《加尔各答公报》、《马德拉斯快递》、《孟买报道》（Bombay Herald）、潘产南·卡玛卡（约1730—1804）、《孟加拉语语法》（1778）、威廉·克里（1761—1834）、《梵语语法》（1786）、马纳哈、克斯纳什·米斯特里、加尔各答学校图书协会、《德里速写集》（1850—1854）、《印度潘趣》、《印度喧闹》、Basantak（1874）、加尔各答艺术工作室、Ravi Varma 出版社（1894）、梅林牌婴儿食品海报 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b08 | L156-L176 | 理查德·乔丹·加特林（Richard Jordan Gatling，1818—1903）、海勒姆·马克沁（Hiram Maxim，1840—1916）、马克沁机枪（Maxim gun）、加特林机枪、英军占领苏丹的战役（1898） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b09 | L177-L184 | 塞西尔·罗兹（Cecil Rhodes，1853—1902）、戴比尔斯联合矿业有限公司（De Beers Consolidated Mines Ltd.）、南非联邦（1910）、跋涉的波尔人（trekboers） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b10 | L185-L200 | 皮尔斯肥皂苏丹场景广告（图16.10）、邦布拉鞋油海报、谢雷特祖鲁剧团演出海报、迪地昂汽车广告、皮尔斯肥皂文明诞生广告 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b11 | L201-L202 | 殖民地图形 | 未建卡。上位节标题，皮尔斯肥皂、邦布拉鞋油、谢雷特与迪地昂广告在后续正文登记。 |
| ch16-b12 | L203-L210 | 保罗·杜梅（Paul Doumer，1837—1932）、河内博览会（1902）、印度支那联邦、南定纺织工厂、克莱芒蒂娜·埃莱娜·杜芙（1869—1937）、河内博览会海报（1902） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b13 | L211-L223 | 耕作制度（Cultivation System）、爪哇耕作制度、蜡染（batik）、克里斯匕首（keris）、甘美兰（gamelan）、哇扬皮影戏（wayang kulit）、殖民地博览会（三宝垄，1914）、艾伯特·彼特·哈恩（1877—1918）、殖民地博览会海报（1914） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b14 | L224-L245 | 丹·比奇·布莱德利（Dr. Dan Beach Bradley，1804—1873）、詹姆士·娄、《泰式语法》、美国公理会差会、《曼谷记录者》、普兰巧克力公司、暹罗佛像平版印刷画、蒙固王（拉玛四世）、《皇家公报》（1858）、朱拉隆功国王巧克力广告（约1868） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch16-b15 | L246-L247 | 越南和荷属东印度群岛 | 未建卡。上位节标题，两地具体对象分别在后继子节登记。 |
| ch16-b16 | L248-L255 | 文献综述 | 未建卡。按研究主题推荐二次文献，提供书目线索，不是本章的历史设计对象。 |
| ch16-b17 | L256-L257 | 著作 | 未建卡。书目分类标题，实际书目分别在 b18–b22。 |
| ch16-b18 | L258-L277 | 综合著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch16-b19 | L278-L301 | 印度著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch16-b20 | L302-L309 | 非洲著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch16-b21 | L310-L313 | 荷属东印度群岛著作书目 | 未建卡。仅列一种图书的题名与出版项，且条目跨行截断，不据以补全。 |
| ch16-b22 | L314-L317 | 暹罗著作书目 | 未建卡。仅列一种图书的题名与出版项，不提供历史设计对象。 |
| ch16-b23 | L318-L323 | 著作章节 | 未建卡。单篇章节著录，仅给题名、文集与年份信息。 |
| ch16-b24 | L324-L326 | 网络资料 | 未建卡。空标题，无可用正文，不建卡。 |

### 去重保留

- L33 罗伯特·斯蒂芬孙。库内已有斯蒂芬孙人物卡，本章只作为达尔豪西交通观点的来源提及。
- L213 荷兰东印度公司。库内已有荷兰东印度公司卡，本章只述其17世纪特许执照背景。
- L19 亨利·科尔。他章已有科尔人物卡，本章只述其水晶宫博览会殖民地展筹划。
- L19 约瑟夫·帕克斯顿。他章已有帕克斯顿人物卡，本章只提及水晶宫建筑设计。
- L55 欧文·琼斯。他章已有琼斯人物卡，本章只列其为印度装饰美学促进者。
- L55 理查德·德雷夫斯。他章已有瑞德戈瑞人物卡，本章只提及其制图教学大纲。
- L78 约翰·拉斯金。他章已有拉斯金人物卡，本章只引其对印度工艺的矛盾评价。
- L78 威廉·莫里斯。他章已有莫里斯人物卡，本章只引其1879年讲座立场。
- L187 皮尔斯肥皂公司。库内已有皮尔斯肥皂公司卡，本章仅提供其殖民地广告案例。
- L160 理查德·乔丹·加特林。本章已有加特林人物卡，武器另建作品卡，人物不重建。
- L101 穆罕默德·甘地。本章只以20世纪20年代纺纱作对照，未给独立事实，不建卡。
