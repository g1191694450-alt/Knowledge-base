# 第 10 章处理摘要

- 来源：`2015-margolin-world-design-history` / `full-ch10.md`
- 提取方式：pypdf 从 `第10章手工艺理想与艺术运动：英国及其他地区.pdf`（34 页）提取，未做 MinerU 解析
- 行数：1867；非空行：1832
- 区块：35（26 read + 9 no_candidate）
- 状态：**completed（语义验收已通过）**

## 五个处理工件

| 工件 | 状态 |
|---|---|
| `source-map.jsonl` | 35 个 block 全部处理完毕，按页分块，行跨度无缺口 |
| `semantic-units.jsonl` | 64 个语义单元 |
| `candidate-ledger.jsonl` | 112 个候选：100 admit（全部 applied）/ 0 pending / 12 reject |
| `manifest.json` | 状态 `completed`，含 `semantic_acceptance` 与四类输出哈希 |
| `summary.md` | 本文件 |

## 章节结构（按页块）

| 段落 | 范围 | 语义单元 | 候选 |
|---|---|---:|---:|
| 简介：科尔、卡莱尔、拉斯金 | L8–L65 | 3 | 9 |
| 拉斯金三条规则、拉斐尔前派、工人学院 | L68–L131 | 3 | 6 |
| 术语确立、莫里斯生平、红屋 | L134–L255 | 7 | 12 |
| 莫里斯商行：彩绘玻璃、瓷砖、绿色餐厅 | L258–L328 | 4 | 7 |
| 壁纸、织物、默顿修道院、刺绣 | L329–L420 | 6 | 8 |
| 家具、次要艺术、政治活动 | L421–L542 | 6 | 6 |
| 世纪行会、圣乔治公会、雷恩市教堂 | L545–L635 | 4 | 5 |
| 1862 年展览、艺术运动、戈德温、惠斯勒 | L636–L716 | 4 | 8 |
| 孔雀屋、塔伯特、戴依、伊斯特列克、王尔德 | L715–L779 | 4 | 8 |
| 书籍插图、比亚兹莱、艺术工作者协会 | L782–L891 | 5 | 8 |
| 协会传播、莱斯比、沃塞、阿什比 | L894–L958 | 3 | 6 |
| 行会产品、达姆施塔特、奇平坎普登 | L961–L1015 | 3 | 7 |
| 吉姆森、希尔、本森、适宜性 | L1018–L1092 | 3 | 5 |
| 阿什比著作、利伯提 | L1095–L1214 | 5 | 4 |
| 《木马》、字体排印、凯尔姆斯哥特 | L1217–L1323 | 4 | 5 |
| 《闪亮平原》《乔叟作品集》 | L1326–L1390 | 2 | 2 |
| 艾什德尼、丹弗、艾塞克斯府 | L1433–L1497 | 3 | 4 |
| 设计教育：中央工艺美术学校、皇家艺术学院 | L1549–L1620 | 3 | 5 |
| 国际传播：工作室、穆特修斯、制造联盟 | L1621–L1663 | 2 | 4 |

## 无候选区块（9 个）

| block | 原因 |
|---|---|
| ch10-b01 / b02 | 章节标题行与标题重复页 |
| ch10-b26 | 《闪亮平原的故事》整页书影 |
| ch10-b27 | 图版说明与版权信息 |
| ch10-b29 | 《丹弗圣经》整页书影 |
| ch10-b32–b35 | 参考文献、文献综述与书目 |

## 写回结果

- 新增 **100 张卡**，覆盖 8 类实体：人物 38、机构 20、文献 15、作品 11、概念 7、地点 6、事件 3。
- 卡片结构：14 项元数据 + 描述（中英双语）/ 知识主体 / 来源语境 / 关系；每卡配 1 行 9 列证据，引文按 `source_span` 逐字拼接。
- 关系一律使用 `01-rules/predicates.yml` 的受控谓词；谓词表无对应者标 `status: needs_evidence`，不升级为正式关系。
- 本章为全书现代部分，与第 1、2 章（史前、早期文明）无重叠对象，故无 `existing_target` 与合并写回。

## 拒绝的候选（12 个）

仅提及、信息不足以独立成卡：亚当·斯密、普金、密尔、特纳、诺曼·肖、黑塞大公爵、威廉·瓦特、约瑟夫·霍夫曼、托马斯·马洛礼；材质与风格名词：印花棉布、摄政风格；过于泛化的地点：伦敦。

## 未解决项

- 本章卡片全部为第一遍写回，`confidence: medium`，未做外部独立核实；同一本书不同章节不构成独立来源。
- `person--dante-gabriel-rossetti → work--sussex-chair`（据称构思原型）、`person--ambrose-heal → concept--craft-ideal`（机器生产与手工艺理想的张力）等 9 条关系标 `needs_evidence`，待补谓词或补证。
- OCR 噪声（如 `7%e Seven Lamps of Architecture 9`）保留原样，未改写原文；引用时以行号定位。

## 校验

- `validate_units.py`：377 张卡通过。
- `validate_evidence.py --source full-ch10.md`：395 行证据逐字核对通过。
- `validate_processing_package.py`：通过。

## 批次复核与补登（2026-12-08）

按 1 个原文标题范围对照 35 个历史区块，保留历史编号。新增 **0** 张，现卡数 **98**（按首选来源计），新增关系 0 条。

### 新增卡


### 无准入候选的块

- ch10-b01 L1-L2（19 个中文字符）。章节标题行，无知识对象
- ch10-b02 L3-L6（19 个中文字符）。章节标题重复页（PDF 首页），无知识对象
- ch10-b26 L1392-L1425（34 个中文字符）。《闪亮平原的故事》书影的一部分，已有出版物卡。
- ch10-b27 L1426-L1431（47 个中文字符）。L1428定位《杰弗雷·乔叟作品集》封底标题页，已有该出版物卡；版面和版权信息不另计对象。
- ch10-b29 L1499-L1547（65 个中文字符）。《丹弗圣经》出版物已有卡，所示书影不拆另卡。
- ch10-b32 L1662-L1720（600 个中文字符）。参考文献与文献综述，书目信息不建知识元
- ch10-b33 L1721-L1786（292 个中文字符）。参考文献书目
- ch10-b34 L1787-L1851（9 个中文字符）。参考文献书目
- ch10-b35 L1852-L1866（25 个中文字符）。参考文献书目（论文与学位论文）

### 已核查的纳入块

- ch10-b03 L7-L66。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b04 L67-L132。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b05 L133-L197。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b06 L198-L256。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b07 L257-L312。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b08 L313-L347。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b09 L348-L414。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b10 L415-L478。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b11 L479-L543。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b12 L544-L610。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b13 L611-L657。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b14 L658-L713。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b15 L714-L780。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b16 L781-L845。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b17 L846-L892。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b18 L893-L959。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b19 L960-L1016。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b20 L1017-L1093。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b21 L1094-L1158。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b22 L1159-L1215。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b23 L1216-L1266。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b24 L1267-L1324。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b25 L1325-L1391。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b28 L1432-L1498。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b30 L1548-L1612。已有准入候选，原文范围和既有候选引用见本块。
- ch10-b31 L1613-L1661。已有准入候选，原文范围和既有候选引用见本块。

### 其他排除项


## 第二批重新逐块核查（2026-12-08）

按 1 个原文标题范围对照 35 个历史区块，保留历史编号。新增 **40** 张，现卡数 **138**（按首选来源计），新增关系 0 条。

### 新增卡

- 福特·马多克斯·布朗（L113-L118），person--ford-madox-brown。
- 露西·福克纳（L288-L291），person--lucy-faulkner-ceramic-designer。
- 凯特·福克纳手绘牡丹纹样（L291-L297, L309），work--kate-faulkner-peony-design-1880。
- 沃灵顿·泰勒（L305-L308），person--warrington-taylor。
- 托马斯·瓦德（L362-L370），person--thomas-wardle-textile-printer。
- 乔治·杰克（L421-L429），person--george-jack-morris-furniture。
- 莫里斯公司萨塞克斯椅目录页（L474），work--morris-company-sussex-chair-catalogue-page。
- 希文·伊米奇（L546-L549, L1231-L1235），person--selwyn-image。
- 惠斯勒白屋（L683-L687），building--godwin-whistler-white-house。
- 威廉·瓦特（L673-L677），person--william-watt-furniture-manufacturer。
- 托马斯·爱德华·科尔卡特（L721-L730），person--thomas-edward-collcutt。
- 《图案剖析》（L739-L747），publication--day-anatomy-of-pattern。
- 《装饰策划》（L739-L747），publication--day-planning-of-ornament。
- 《装饰中的自然》（L745-L747），publication--day-nature-in-ornament。
- 王尔德《家庭装饰》演讲（L768-L779），event--wilde-house-decoration-lecture。
- 西沃工作室（L1147-L1154），institution--liberty-supplier-silver-studio。
- 亚瑟·西沃（L1147-L1153），person--arthur-silver-textiles。
- 莱克斯·西沃（L1148-L1152），person--rex-silver-studio。
- 西沃工作室孔雀羽毛棉布（L1151-L1154），work--silver-studio-peacock-feather-cotton。
- 克诺斯Tudric托盘与茶具（L1160, L1203），work--knox-tudric-tray-and-tea-set。
- 依兰诺·福特斯库—布里克代（L1186-L1189），person--eleanor-fortescue-brickdale。
- 乔治·加斯林（L1189-L1193），person--georgie-gaskin。
- 亚瑟·加斯林（L1189-L1193），person--arthur-gaskin。
- 杰西·马琳·金（L1193-L1196），person--jessie-marion-king。
- 伊米奇《木马》图饰（图10.11）（L1231-L1235, L1245），work--image-hobby-horse-cover-1884。
- 莫里斯金色字体（L1277-L1295），work--morris-golden-type。
- 莫里斯特洛伊字体（L1296-L1304），work--morris-troy-type。
- 莫里斯乔叟字体（L1304-L1308），work--morris-chaucer-type。
- 凯尔姆斯哥特《金色传说》（L1277-L1283），publication--kelmscott-golden-legend。
- 《杰弗雷·乔叟作品集》封底标题页（图10.14）（L1428），work--kelmscott-chaucer-title-page-1896。
- 威廉·亨利·胡珀（L1332-L1338），person--william-henry-hooper-engraver。
- 查尔斯·吉尔（L1333-L1338），person--charles-gere-illustrator。
- 艾什德尼苏比亚科字体（L1443-L1449），work--ashendene-subiaco-type。
- 维尔印刷厂（L1553-L1556），institution--vale-press。
- 厄哈格尼印刷厂（L1553-L1558），institution--eragny-press。
- 《应用于家具、金属加工和家庭装饰的哥特形式》（L732-L738），publication--talbert-gothic-forms-1868。
- 《闪亮平原的故事》金色字体印页（图10.13）（L1422），work--kelmscott-glittering-plain-golden-type-page。
- 《丹弗圣经》版面（图10.15）（L1543-L1544），work--doves-press-bible-page-fig-10-15。
- 丹弗印刷厂罗马字体（L1459-L1463），work--doves-press-roman-type。
- 比亚兹莱《工作室》封面（图10.16）（L1658），work--beardsley-studio-cover-1895-fig-10-16。

### 卡数验收

参考区间 136–163。按首选来源口径，现卡数 138，达到参考区间。本轮发现并补写了有独立材料的漏建对象。未建块中的图版与书目证据见下表。

### 逐块核查结果

| 块 | 原文范围 | 具体对象或原文标签 | 决策及理由 |
|---|---|---|---|
| ch10-b01 | L1-L2 | 章节首题 | 未建卡。卷页标题与范围。 |
| ch10-b02 | L3-L6 | 重复章节标题、1861–1915断代 | 未建卡。同章首页标记与空行。 |
| ch10-b03 | L7-L66 | 托马斯·卡莱尔（Thomas Carlyle）、约翰·拉斯金（John Ruskin）、亨利·科尔（Henry Cole）、机械时代（Mechanical Age）、材料的诚实、南肯辛顿博物馆（South Kensington Museum）、《时代的标志》（Signs of the Times）、《建筑的七盏灯》（The Seven Lamps of Architecture）、《威尼斯之石》（The Stones of Venice）、1851 年水晶宫博览会 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b04 | L67-L132 | 爱德华·伯恩-琼斯（Edward Burne-Jones）、但丁·加百利·罗塞蒂（Dante Gabriel Rossetti）、弗里德里克·丹尼森·莫里斯（F. D. Maurice）、拉斐尔前派兄弟会（Pre-Raphaelite Brotherhood）、伦敦工人学院（Working Men's College）、福特·马多克斯·布朗 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b05 | L133-L197 | 阿瑟·赫吉特·马克穆多（Arthur Heygate Mackmurdo）、科布登-桑德森（T. J. Cobden-Sanderson）、艺术与手工艺运动（Arts and Crafts Movement）、手工艺理想、《给未来者言》（Unto This Last）、“艺术与手工艺”术语确立（1887） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b06 | L198-L256 | 菲利普·韦伯（Philip Webb）、威廉·莫里斯（William Morris）、莫里斯公司（Morris & Co.）、红屋（Red House）、贝克斯利希斯（Bexleyheath） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b07 | L257-L312 | 威廉·德·摩根（William de Morgan）、凯特·福克纳（Kate Faulkner）、露西·福克纳、凯特·福克纳手绘牡丹纹样、沃灵顿·泰勒 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b08 | L313-L347 | 绿色餐厅（Green Dining Room）、莨苕壁纸（Acanthus） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b09 | L348-L414 | 梅·莫里斯（May Morris）、杰弗里公司（Jeffrey & Co.）、埃文洛德印花棉布（Evenlode）、圣杯挂毯（Holy Grail Tapestry）、默顿修道院（Merton Abbey）、托马斯·瓦德 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b10 | L415-L478 | 萨塞克斯椅（Sussex Chair）、莫里斯椅（Morris Chair）、乔治·杰克、莫里斯公司萨塞克斯椅目录页 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b11 | L479-L543 | 次要艺术（The Lesser Arts）、维也纳工作室（Wiener Werkstätte）、《乌有乡消息》（News from Nowhere） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b12 | L544-L610 | 世纪行会（Century Guild）、圣乔治公会（Guild of St George）、希文·伊米奇 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b13 | L611-L657 | 尼古拉斯·佩夫斯纳（Nikolaus Pevsner）、艺术运动 / 唯美主义（Aesthetic Movement）、《雷恩市教堂》（Wren's City Churches）、1862 年伦敦国际博览会 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b14 | L658-L713 | 爱德华·威廉·戈德温（E. W. Godwin）、詹姆斯·麦克尼尔·惠斯勒（James McNeill Whistler）、戈德温餐柜（Godwin Sideboard）、惠斯勒白屋、威廉·瓦特 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b15 | L714-L780 | 奥斯卡·王尔德（Oscar Wilde）、查尔斯·伊斯特列克（Charles Eastlake）、路易斯·戴依（Lewis F. Day）、布鲁斯·塔伯特（Bruce Talbert）、《家居品位指导》（Hints on Household Taste）、孔雀屋（The Peacock Room）、托马斯·爱德华·科尔卡特、《图案剖析》、《装饰策划》、《装饰中的自然》、王尔德《家庭装饰》演讲、《应用于家具、金属加工和家庭装饰的哥特形式》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b16 | L781-L845 | 瓦尔特·克兰（Walter Crane）、奥博利·比亚兹莱（Aubrey Beardsley）、艾德蒙·伊文斯（Edmund Evans）、凯特·格林纳威（Kate Greenaway）、《仙船》（The Fairy Ship） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b17 | L846-L892 | 艺术与手工艺展览协会、艺术工作者协会（Art Workers' Guild）、《莎乐美》（Salome） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b18 | L893-L959 | 查尔斯·安尼斯莱·沃塞（C. F. A. Voysey）、威廉·理查德·莱斯比（W. R. Lethaby）、查尔斯·罗伯特·阿什比（C. R. Ashbee）、手工艺行会与学校（Guild and School of Handicraft） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b19 | L960-L1016 | 巴里·司各特（M. H. Baillie Scott）、奇平坎普登（Chipping Campden）、科茨沃尔德（Cotswolds）、达姆施塔特（Darmstadt） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b20 | L1017-L1093 | 恩斯特·吉姆森（Ernest Gimson）、安布罗斯·希尔（Ambrose Heal）、本森（W. A. S. Benson）、适宜性（Fitness）、肯顿公司（Kenton & Co.） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b21 | L1094-L1158 | 亚瑟·莱森比·利伯提（Arthur Lasenby Liberty）、利伯提公司（Liberty & Co.）、《竞争性行业中的工艺》（Craftsmanship in Competitive Industry）、西沃工作室、亚瑟·西沃、莱克斯·西沃、西沃工作室孔雀羽毛棉布 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b22 | L1159-L1215 | 阿奇博·克诺斯（Archibald Knox）、Cymric 茶具（Cymric Tea Set）、马恩岛（Isle of Man）、克诺斯Tudric托盘与茶具、依兰诺·福特斯库—布里克代、乔治·加斯林、亚瑟·加斯林、杰西·马琳·金 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b23 | L1216-L1266 | 艾莫瑞·沃克（Emery Walker）、《木马》（The Hobby Horse）、伊米奇《木马》图饰（图10.11）、希文·伊米奇 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b24 | L1267-L1324 | 凯尔姆斯哥特印刷厂（Kelmscott Press）、莫里斯金色字体、莫里斯特洛伊字体、莫里斯乔叟字体、凯尔姆斯哥特《金色传说》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b25 | L1325-L1391 | 《杰弗雷·乔叟作品集》（The Works of Geoffrey Chaucer）、《闪亮平原的故事》（The Story of the Glittering Plain）、威廉·亨利·胡珀、查尔斯·吉尔 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b26 | L1392-L1425 | 《闪亮平原的故事》题名、图10.13及金色字体；《闪亮平原的故事》金色字体印页（图10.13） | 有准入对象。明确图注的印页已建卡；其余OCR为同页排印文字。 |
| ch10-b27 | L1426-L1431 | 图10.14《杰弗雷·乔叟作品集》封底标题页；《杰弗雷·乔叟作品集》封底标题页（图10.14） | 有准入对象。已补可独立定位的1896年标题页，出版物主体仍使用原卡。 |
| ch10-b28 | L1432-L1498 | 查尔斯·亨利·圣约翰·霍恩斯比（C. H. St. J. Hornsby）、丹弗印刷厂（Doves Press）、艾什德尼印刷厂（Ashendene Press）、艾塞克斯府印刷厂（Essex House Press）、《丹弗圣经》（Doves Bible）、艾什德尼苏比亚科字体、丹弗印刷厂罗马字体 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b29 | L1499-L1547 | 《创世记》英文版面与图10.15；《丹弗圣经》版面（图10.15） | 有准入对象。已补对应丹弗圣经的1903至1905年图版；经文排印不再拆其他对象。 |
| ch10-b30 | L1548-L1612 | 爱德华·约翰斯顿（Edward Johnston）、艾瑞克·吉尔（Eric Gill）、中央工艺美术学校（Central School of Arts and Crafts）、皇家艺术学院（Royal College of Art）、维尔印刷厂、厄哈格尼印刷厂 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b31 | L1613-L1661 | 赫曼·穆特修斯（Hermann Muthesius）、德意志制造联盟（Deutscher Werkbund）、《工作室》（The Studio）、《英国的房子》（The English House）、比亚兹莱《工作室》封面（图10.16） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch10-b32 | L1662-L1720 | 穆特修斯与制造联盟正文续句；佩夫斯纳《现代运动的先驱》 | 未建卡。L1663续L1657，穆特修斯及联盟已有卡；L1664起为参考文献。 |
| ch10-b33 | L1721-L1786 | 斯宾塞《瓦尔特·克兰》等 | 未建卡。历来参考研究；克兰原有卡。 |
| ch10-b34 | L1787-L1851 | 《从科茨沃尔德到芝加哥的工艺美术运动》等 | 未建卡。书目续行和著录，无新正文案例。 |
| ch10-b35 | L1852-L1866 | 克劳福德关于本森与机器的论文等 | 未建卡。论文及学位论文著录，本森设计史在正文已有卡。 |

### 去重保留


## 重跑验收结果

重跑累计新增 40 张，原文证据逐条核对。首选来源卡 138 张，跨章来源或补证计入后在用卡 140 张，均达到 136–163 张。纳入 29/35 块。

### 最终未建块（逐块）

| 块号 | 原文范围 | 具体对象或原文标签 | 未建理由 |
|---|---|---|---|
| ch10-b01 | L1-L2 | 章节首题 | 卷页标题与范围。 |
| ch10-b02 | L3-L6 | 重复章节标题、1861–1915断代 | 同章首页标记与空行。 |
| ch10-b32 | L1662-L1720 | 穆特修斯与制造联盟正文续句；佩夫斯纳《现代运动的先驱》 | L1663续L1657，穆特修斯及联盟已有卡；L1664起为参考文献。 |
| ch10-b33 | L1721-L1786 | 斯宾塞《瓦尔特·克兰》等 | 历来参考研究；克兰原有卡。 |
| ch10-b34 | L1787-L1851 | 《从科茨沃尔德到芝加哥的工艺美术运动》等 | 书目续行和著录，无新正文案例。 |
| ch10-b35 | L1852-L1866 | 克劳福德关于本森与机器的论文等 | 论文及学位论文著录，本森设计史在正文已有卡。 |
