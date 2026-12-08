# 第 12 章处理摘要

- 来源：`2015-margolin-world-design-history` / `full-ch12.md`
- 提取方式：pypdf 从 `第12章新艺术和装饰的冲动.pdf`（54 页）提取，未做 MinerU 解析
- 行数：2948；非空行：2894
- 区块：55（47 read + 8 no_candidate）
- 状态：**completed（语义验收已通过）**

## 五个处理工件

| 工件 | 状态 |
|---|---|
| `source-map.jsonl` | 55 个 block 全部处理完毕，按页分块，行跨度无缺口（L1–L2948） |
| `semantic-units.jsonl` | 79 个语义单元 |
| `candidate-ledger.jsonl` | 188 个候选：176 admit（175 张新卡 + 1 张合并补足）/ 0 pending / 12 reject |
| `manifest.json` | 状态 `completed`，含 `semantic_acceptance` 与四类输出哈希 |
| `summary.md` | 本文件 |

## 章节结构（按页块）

| 段落 | 范围 | 语义单元 | 候选 |
|---|---|---:|---:|
| 简介：术语、非统一风格、文化现代性、象征主义 | L7–L66 | 3 | 8 |
| 比利时：工业化、慕斯、《现代艺术》、“二十人”“自由美学” | L67–L131 | 3 | 7 |
| 色瑞-博威：访英、列日商店、工匠之家、“艺术品”展 | L132–L198 | 3 | 2 |
| 霍塔：鞭形线、塔塞尔公馆、材料论辩、维欧勒·勒·杜克 | L199–L250 | 2 | 5 |
| 凡·德·维尔德：演讲、扶手椅、居住的房子 | L251–L307 | 2 | 4 |
| 于克勒工作室、1897 布鲁塞尔博览会刚果展 | L308–L336 | 2 | 3 |
| 刚果展的伦理问题、比利时平面艺术三因素 | L337–L386 | 2 | 3 |
| 莱曼、康巴斯、比利时海报作者群 | L387–L441 | 2 | 4 |
| 法国两中心、宾、《风雅日本》、赴美报告 | L442–L484 | 2 | 5 |
| “新艺术之家”、麦耶-格拉非、三位首席设计师 | L485–L551 | 2 | 4 |
| 1900 巴黎博览会、现代之家、六人集团、吉玛德 | L552–L603 | 2 | 6 |
| 吉玛德：抽象自然主义、贝郎榭公寓 | L604–L650 | 1 | 2 |
| 巴黎地铁入口、大都会体、公共空间 | L651–L704 | 2 | 4 |
| 南锡：葛莱、夹层玻璃、南锡学派、马若雷勒 | L705–L769 | 2 | 6 |
| 法国平面：奥拉茨、格拉谢特、《埃蒙四子之史》、培诺特 | L770–L836 | 2 | 4 |
| 格拉谢特理论、穆夏与贝恩哈特 | L837–L875 | 1 | 4 |
| 《茶花女》海报、香槟、图案书、奥理奥勒 | L876–L937 | 2 | 4 |
| 尼德兰：Nieuwe Kunst、蜡染、库帕斯、贝尔拉格 | L938–L1004 | 2 | 7 |
| 宾恩会斯、凡·韦斯林、迪塞霍夫、克兰荷译本 | L1005–L1069 | 2 | 5 |
| 荷兰书籍与海报：托罗普、格罗斯伯格、德·罗斯 | L1070–L1134 | 2 | 3 |
| 苏格兰：格拉斯哥艺术学院、纽伯瑞、麦克唐纳姊妹 | L1135–L1169 | 2 | 5 |
| 麦金托什、艺术爱好者之家、希尔住宅 | L1170–L1226 | 2 | 5 |
| 柳茶茶馆、德国工业背景、《青年》 | L1227–L1289 | 2 | 5 |
| 艾克曼与艾克曼体 | L1290–L1348 | 1 | 3 |
| 博科林体、伯恩斯-施密特体 | L1349–L1405 | 1 | 1 |
| 因色-沃莱革、《同步画派》 | L1406–L1457 | 2 | 3 |
| 《装饰艺术》、奥布里斯特、恩代尔、工作室联合会 | L1458–L1522 | 2 | 4 |
| 瑞莫施密特、机器家具、德布茨学校 | L1523–L1575 | 2 | 3 |
| 科赫、达姆施塔特宫、艺术家领地、伯恩斯 | L1576–L1642 | 2 | 6 |
| WMF、分离派、瓦格纳、霍夫曼与穆萨 | L1643–L1706 | 3 | 6 |
| 分离派展览馆、第八届展览、苏格兰屋 | L1707–L1741 | 2 | 4 |
| 维也纳工作室、卢斯 | L1742–L1793 | 2 | 2 |
| 普科斯多夫疗养院、坐的机器 | L1794–L1835 | 1 | 2 |
| 斯托克雷特宫 | L1836–L1866 | 1 | 1 |
| 《圣春》、凡·拉里奇 | L1867–L1932 | 1 | 2 |
| 匈牙利：克洛索夫-克里奇、葛德乐聚居地 | L1933–L1971 | 1 | 2 |
| 乔纳伊陶瓷公司 | L1972–L2038 | 1 | 2 |
| 捷克：艺术合作社、科特拉、马内斯协会 | L2039–L2090 | 1 | 3 |
| 波兰：沃斯皮安斯基、《幻想》 | L2091–L2141 | 1 | 3 |
| 俄国：阿布拉姆采沃、塔拉什基诺、《世界艺术》 | L2142–L2207 | 1 | 8 |
| 俄罗斯芭蕾舞团、丹麦银器 | L2208–L2242 | 1 | 5 |
| 芬兰馆、维特拉斯科、意大利“花风格” | L2243–L2307 | 1 | 5 |
| 都灵博览会、布加迪、意大利刊物 | L2308–L2338 | 1 | 4 |
| 利卡迪印刷厂、海恩斯坦、西班牙“现代主义” | L2339–L2403 | 1 | 2 |
| 高迪、戈埃尔、圣家族大教堂 | L2404–L2460 | 1 | 4 |
| 卡萨斯、土耳其达让可、美国 | L2461–L2523 | 1 | 3 |
| 斯迪克里、蒂芙尼、法夫赖尔玻璃、德里斯科尔 | L2524–L2575 | 1 | 5 |

## 无候选区块（8 个）

| block | 原因 |
|---|---|
| ch12-b01 / b02 | 章标题行与标题重复页 |
| ch12-b50 | 文献综述，列举既有研究作者与书名，属研究状况交代 |
| ch12-b51–b54 | 参考文献书目列表（按国别分组） |
| ch12-b55 | 著作章节、论文与网络资料条目 |

## 写回结果

- 新增 **175 张卡** + **1 张合并补足**，合计 176 条 applied。
- 新增卡片分布：人物 73、机构 31、文献 19、作品 21、建筑 12、概念 9、事件 9、术语 1。
- 卡片结构：元数据 + 描述（中英双语）/ 知识主体 / 来源语境 / 关系；每卡配 1 行 9 列证据，引文按 `source_span` 逐字拼接。
- 关系一律使用 `01-rules/predicates.yml` 的受控谓词；本章无表外谓词。
- 本章与第 10 章有大量跨国连线（莫里斯、拉斯金、克兰、比亚兹莱、红屋、凯尔姆斯哥特、自由协会、手工艺行会与学校），全部指向既有卡片，不重复建卡。

### 跨章连线（本章指向第 10 章既有卡的关系）

| 本章对象 | 关系 | 第 10 章对象 |
|---|---|---|
| 自由美学 | associated_institution | 艺术与手工艺运动 |
| 居住的房子 | variant_of | 红屋 |
| 《埃蒙四子之史》 | derived_from | 凯尔姆斯哥特印刷厂 |
| 《装饰艺术的主张》 | author_of | 瓦尔特·克兰 |
| 伯恩斯-施密特体 | derived_from | 《乔叟作品集》 |
| 瑞莫施密特椅 | associated_institution | 自由协会（Liberty） |
| 贝列-司各特 | same_as | 红屋（作用类比） |
| 苏格兰屋 / 第八届展览 | contributor_to | 手工艺行会与学校 |
| 《工作室》（合并补足） | merged_into | 《工作室》 |
| 欧坤 | influenced | 比亚兹莱 |

## 拒绝的候选（12 个）

| 候选 | 理由 |
|---|---|
| 维克多·霍塔（简介处） | 正式论述在 b04 起，另处建卡 |
| 麦金托什（简介处） | 正式论述在 b24，另处建卡 |
| 司汤达 | 仅一句转述其现代性思考 |
| 奥迪隆·雷东 | 仅作为象征主义画家举例 |
| 爱多尔德·卡拉那 | 仅列名与门类，信息不足 |
| 查尔斯·普罗米特 | 仅作为“六人集团”成员列名 |
| 尤金·瓦林 | 仅一句风格描述 |
| 莱恩·科柴特 | 仅作为凡·韦斯林工作室设计师之一列名 |
| 柯林斯坡铸造厂 | 为鲁哈德斯铸造厂改名后的同一机构，避免同物异名 |
| 托瓦尔·宾德斯波尔 | 仅一句陶器风格描述 |
| 威廉·鲁道夫·哈斯特 | 仅作为美国人着迷老欧洲的例证，与设计无关 |
| 鲁道夫·凡·拉里奇 | 理论仅一段转述，暂不单独立卡 |

## 未解决项

- `ch12-b27` 前半为博科林体样张（OCR 严重失真），只据后段文字建卡，未采信样张上的字符；若论文需引用字形细节，应回 PDF 原页核对。
- 本章涉及殖民主义（刚果展、荷属东印度蜡染）与民族主义（匈牙利、波兰、捷克、芬兰、加泰罗尼亚）的叙述，卡片只记录原书陈述，未做外部史实核验。
- 第 12 章与第 9 章共享“博览会”机制，但本章未建独立的“博览会”概念卡，相关判断分散在具体事件卡中。

## 校验

| 校验脚本 | 结果 |
|---|---|
| `validate_processing_package.py` | 见本轮收口记录 |
| `validate_units.py` | 见本轮收口记录 |
| `validate_evidence.py --source full-ch12.md` | 见本轮收口记录 |

## 第三批逐块核查（2026-12-08）

按 1 个原文标题范围对照 55 个历史区块，保留历史编号。新增 **40** 张，现卡数 **213**（按首选来源计），新增关系 0 条。

### 新增卡

- 卡拉那的绘图室（1900）（L540-L545,L553），work--colonna-drawing-room-1900。
- 德·弗赫的沙龙套装家具（1900）（L542-L549,L599-L600），work--de-feure-salon-suite-1900。
- 希尔住宅梯背椅（1904）（L1199-L1204），work--hill-house-ladderback-chair-1904。
- 霍夫曼的金属板花瓶（1905）（L1787-L1791），work--hoffmann-sheet-metal-vase-1905。
- 穆萨的扶手椅（1903，图12.23）（L1794-L1796,L1813-L1814），work--moser-armchair-1903-fig-12-23。
- 穆萨为里尔克诗作绘制的《早春》插图（1901）（L1934），work--moser-early-spring-illustration-1901。
- 茱莉亚·乔纳伊的咖啡和茶具（1900）（L2040-L2042），work--zsolnay-coffee-and-tea-service-1900。
- 卡萨·卡尔文特的长椅（1900）（L2418-L2425），work--gaudi-casa-calvet-bench-1900。
- 蒂芙尼工作室蜻蜓桌灯（1900）（L2562-L2572），work--tiffany-dragonfly-table-lamp-1900。
- 黑恩的《同步画派》海报（1897）（L1444-L1449,L1452-L1454），work--heine-simplicissimus-poster-1897。
- 柏林文学杂志《潘》（L1271-L1282），publication--pan-berlin-journal。
- 《艺术字体范例》（L1928-L1930,L1936-L1939），publication--beispiele-kunstlerischer-schrift。
- 《装饰字体指导》（L1939-L1943），publication--unterricht-in-ornamentaler-schrift。
- 亚历山大·德·瑞克（L2449-L2458,L2462-L2464），person--alexandre-de-riquer。
- 巴塞罗那现代欧洲海报展（1896）（L2455-L2458,L2462-L2464），event--barcelona-modern-european-poster-exhibition-1896。
- 奥理奥勒体（1901）（L892-L902,L922），work--auriol-typeface-1901。
- 格拉谢特体（1898）（L767,L771-L779），work--grasset-typeface-1898。
- 设计师范学校（1881）（L780-L787），institution--normal-school-for-design-instruction-1881。
- 维克多·普欧沃（L697-L702,L706-L708），person--victor-prouve。
- 贾奎斯·古柏（L697-L699），person--jacques-gruber。
- 卡拉斯·格罗斯伯格（L1032-L1040），person--klaas-groesbeek。
- 科里斯·勒博（L1040-L1046），person--chris-lebeau。
- 《隐藏的力量》蜡染装帧（L1040-L1046），work--hidden-force-batik-binding-lebeau。
- 《高王牌》封面与装帧（L1051-L1056），work--hooge-troeven-binding-berlage。
- 《艺术与社会》荷兰语转译版（1903）（L1059-L1067），publication--kunst-en-maatschappy-1903。
- 《艾克曼体范例》（1901）（L1333-L1335），publication--eckmann-type-specimen-1901。
- 《岛》（1899–1902）（L1379-L1382,L1407-L1422），publication--die-insel-1899。
- 因色-沃莱革出版社帆船标志（L1417-L1422），work--insel-verlag-sailboat-mark。
- 《查拉图斯特拉如是说》1908年版设计（L1422-L1430），work--zarathustra-van-de-velde-1908-design。
- 《看这个人》1908年版设计（L1422-L1430），work--ecce-homo-van-de-velde-1908-design。
- 1897年德累斯顿国际博览会（L1465-L1475），event--dresden-international-exhibition-1897。
- 玛格丽特·凡·布劳希奇（L1526-L1537），person--margarethe-von-brauchitsch。
- 弗里德里希-威廉亲王号纺织墙板（1909）（L1530-L1537），work--prinz-friedrich-wilhelm-textile-panels-1909。
- 彼得·伯恩斯的达姆施塔特住宅（L1621-L1631），building--behrens-house-darmstadt。
- 欧根涅·夸蒂（L2325-L2332），person--eugenio-quarti。
- 埃奈斯托·巴希尔（L2332-L2334,L2340-L2342），person--ernesto-basile。
- 四只猫酒吧（L2472-L2480），institution--els-quatre-gats。
- 《刷子与钢笔》（L2477-L2483），publication--pel-i-ploma。
- 米格尔·乌特利落（L2480-L2483），person--miguel-utrillo。
- 爱多尔德·卡拉那（L520-L527,L531-L541,L553），person--edouard-colonna。

### 卡数验收

参考区间 213–256。按首选来源口径，现卡数 213，达到参考区间。本轮发现并补写了有独立材料的漏建对象。未建块中的图版与书目证据见下表。

### 逐块核查结果

| 块 | 原文范围 | 具体对象或原文标签 | 决策及理由 |
|---|---|---|---|
| ch12-b01 | L1-L2 | 第12章标题 | 未建卡。本行仅标记章名，章内论述另定位到正文。 |
| ch12-b02 | L3-L6 | 重复章标题与1890—1914时间范围 | 未建卡。标题页重复章名并标明全章范围，没有另指一个事件或对象。 |
| ch12-b03 | L7-L66 | 新艺术（Art Nouveau）、查尔斯·波德莱尔（Charles Baudelaire）、文化现代性（Cultural Modernity）、象征主义（Symbolism） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b04 | L67-L131 | 奥克塔瓦·慕斯（Octave Maus）、二十人（Les Vingt / Société des Vingt）、自由美学（La Libre Esthétique）、《现代艺术》（L'Art Moderne）、亨利·凡·德·维尔德（Henry van de Velde）、古斯塔夫·色瑞-博威（Gustave Serrurier-Bovy）、维克多·霍塔（Victor Horta） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b05 | L132-L198 | 艺术品展（L'Oeuvre Artistique）、工匠之家（Chambre d'Artisan） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b06 | L199-L250 | 塔塞尔公馆（Hôtel Tassel）、欧仁·维欧勒·勒·杜克（Eugène Viollet-le-Duc）、《建筑访谈》（Entretiens sur l'Architecture）、《逆天》（À rebours）、鞭形线（Whiplash Line） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b07 | L251-L307 | 居住的房子（Bloemenwerf）、凡·德·维尔德扶手椅（1893）、“为艺术清理道路”演讲（Le Déblaiement d'Art）、扬·托罗普（Jan Toorop） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b08 | L308-L336 | 凡·德·维尔德工作室（于克勒）、1897 年布鲁塞尔国际博览会、刚果出口物品展厅 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b09 | L337-L386 | 《主》（Dominical）扉页、《今天和明天》（Van Nu en Straks）、Tropon 海报（1897） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b10 | L387-L441 | 乔治·莱曼（Georges Lemmen）、吉伯特·康巴斯（Gisbert Combaz）、普瑞沃特·利弗曼特（Privat Livemont）、“自由美学”海报（1897） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b11 | L442-L484 | 希格菲尔德·宾（Siegfried Bing）、《风雅日本》（Le Japon Artistique）、《美国的艺术文化》（La Culture Artistique en Amérique）、路易斯·康福特·蒂芙尼（Louis Comfort Tiffany）、Rajah 咖啡海报（1898） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b12 | L485-L551 | 新艺术之家（L'Art Nouveau，宾的商店）、朱尔斯·麦耶-格拉非（Julius Meier-Graefe）、乔治·德·弗赫（Georges de Feure）、卡拉那的绘图室（1900）、德·弗赫的沙龙套装家具（1900）、爱多尔德·卡拉那 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b13 | L552-L603 | 现代之家（La Maison Moderne）、六人集团（Les Six）、赫克托·吉玛德（Hector Guimard）、1900 年巴黎国际博览会、亚历山大·察平特（Alexandre Charpentier）、卡拉那的绘图室（1900）、德·弗赫的沙龙套装家具（1900）、爱多尔德·卡拉那 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b14 | L604-L650 | 贝郎榭公寓（Castel Béranger）、抽象自然主义（Abstract Naturalism） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b15 | L651-L704 | 巴黎地铁入口（1900—1913）、大都会体（Métropolitaines）、巴黎地铁公司（Compagnie du Métropolitain）、贝尔蒂尔和杜雷公司（Berthier et Durey）、维克多·普欧沃、贾奎斯·古柏 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b16 | L705-L769 | 艾米勒·葛莱（Emile Gallé）、南锡学派（École de Nancy）、路易斯·马若雷勒（Louis Majorelle）、夹层玻璃（Verre Double）、橡树叶花瓶（1895，南锡）、格拉谢特体（1898）、维克多·普欧沃 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b17 | L770-L836 | 尤金·格拉谢特（Eugène Grasset）、《埃蒙四子之史》（Histoire de Quatre Fils Aymon）、哀默努尔·奥拉茨（Emmanuel Orazi）、培诺特铸造厂（Peignot et Cie）、设计师范学校（1881）、格拉谢特体（1898） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b18 | L837-L875 | 阿方斯·穆夏（Alphonse Mucha）、莎拉·贝恩哈特（Sarah Bernhardt）、《吉斯蒙达》海报（1894）、《植物及其装饰化应用》（La Plante et ses Applications Ornementales） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b19 | L876-L937 | 《茶花女》海报（1896）、费迪南·香槟（Ferdinand Champenois）、乔治·奥理奥勒（Georges Auriol）、《装饰文档》（Documents Décoratifs）、奥理奥勒体（1901） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b20 | L938-L1004 | 新艺术（Nieuwe Kunst，荷兰）、库帕斯（P. J. H. Cuypers）、阿姆斯特丹国立博物馆（Rijksmuseum）、亨德里克·皮塔斯·贝尔拉格（Hendrik Petrus Berlage）、阿姆斯特丹证券交易所（Amsterdam Beurs）、1883 年阿姆斯特丹殖民地博览会 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b21 | L1005-L1069 | 宾恩会斯（Binnenhuis）、格瑞特·威尔姆·迪塞霍夫（Gerrit Willem Dijsselhof）、《装饰艺术的主张》（The Claims of Decorative Art）、荷兰艺术与手工艺协会（VAN.K.）、凡·韦斯林公司（E. J. Van Wisselingh & Co.）、卡拉斯·格罗斯伯格、科里斯·勒博、《隐藏的力量》蜡染装帧、《高王牌》封面与装帧、《艺术与社会》荷兰语转译版（1903） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b22 | L1070-L1134 | 代尔夫特色拉油海报、德·罗斯（Sjoerd H. De Roos）、《工作室》（The Studio） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b23 | L1135-L1169 | 格拉斯哥艺术学院（Glasgow School of Art）、弗朗西斯·纽伯瑞（Francis Newbery）、玛格丽特·麦克唐纳（Margaret Macdonald）、弗朗西斯·麦克唐纳（Frances Macdonald）、格拉斯哥风格（Glasgow Style） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b24 | L1170-L1226 | 查尔斯·雷尼·麦金托什（Charles Rennie Mackintosh）、赫伯特·麦克奈尔（Herbert MacNair）、希尔住宅（Hill House）、“艺术爱好者之家”竞赛（1901）、亚历山大·科赫（Alexander Koch）、希尔住宅梯背椅（1904） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b25 | L1227-L1289 | 凯瑟琳·克兰斯顿（Catherine Cranston）、柳茶茶馆（Willow Tea Rooms）、青年风格（Jugendstil）、《青年》（Jugend）、乔治·赫斯（George Hirth）、柏林文学杂志《潘》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b26 | L1290-L1348 | 奥托·艾克曼（Otto Eckmann）、艾克曼体（Eckmann-Schrift）、《艾克曼体范例》（1901） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b27 | L1349-L1405 | 博科林体（Böcklin）、《岛》（1899–1902） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b28 | L1406-L1457 | 因色-沃莱革出版社（Insel-Verlag）、《同步画派》（Simplicissimus）、汤姆斯·西奥多·黑恩（Thomas Theodor Heine）、黑恩的《同步画派》海报（1897）、因色-沃莱革出版社帆船标志、《查拉图斯特拉如是说》1908年版设计、《看这个人》1908年版设计、《岛》（1899–1902） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b29 | L1458-L1522 | 《装饰艺术》（Dekorative Kunst）、赫曼·奥布里斯特（Herman Obrist）、奥古斯特·恩代尔（August Endell）、手工艺术工作室联合会（Vereinigte Werkstätten für Kunst im Handwerk）、1897年德累斯顿国际博览会 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b30 | L1523-L1575 | 理查德·瑞莫施密特（Richard Riemerschmid）、瑞莫施密特椅（1899）、德布茨学校（Debschitz School）、玛格丽特·凡·布劳希奇、弗里德里希-威廉亲王号纺织墙板（1909） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b31 | L1576-L1642 | 麦克·休·贝列-司各特（Mackay Hugh Baillie-Scott）、达姆施塔特“艺术家领地”（Künstler-Kolonie）、皮特·伯恩斯（Peter Behrens）、伯恩斯-施密特体（Behrens-Schrift）、《德国艺术与装饰》（Deutsche Kunst und Dekoration）、《室内设计杂志》（Zeitschrift für Innendekoration）、彼得·伯恩斯的达姆施塔特住宅 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b32 | L1643-L1706 | 符腾堡金属制品厂（WMF）、维也纳分离派（Vienna Secession）、古斯塔夫·克里姆特（Gustav Klimt）、约瑟夫·霍夫曼（Joseph Hofmann）、卡拉曼·穆萨（Koloman Moser）、奥托·瓦格纳（Otto Wagner） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b33 | L1707-L1741 | 分离派展览馆（Secession Building）、第八届维也纳分离派展览（1900）、苏格兰屋（Scottish Room）、约瑟夫·玛利亚·奥布里兹（Joseph Maria Olbrich） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b34 | L1742-L1793 | 维也纳工作室（Wiener Werkstätte）、阿道夫·卢斯（Adolf Loos）、霍夫曼的金属板花瓶（1905） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b35 | L1794-L1835 | 普科斯多夫疗养院（Purkersdorf Sanatorium）、坐的机器（Sitzmachine）、穆萨的扶手椅（1903，图12.23） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b36 | L1836-L1866 | 斯托克雷特宫（Palais Stoclet） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b37 | L1867-L1932 | 《圣春》（Ver Sacrum）、《艺术字体范例》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b38 | L1933-L1971 | 阿拉达·克洛索夫-克里奇（Aladár Körösfői-Kriesch）、葛德乐艺术家聚居地（Gödöllő）、穆萨为里尔克诗作绘制的《早春》插图（1901）、《装饰字体指导》、《艺术字体范例》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b39 | L1972-L2038 | 乔纳伊陶瓷公司（Zsolnay）、茱莉亚·乔纳伊（Júlia Zsolnay） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b40 | L2039-L2090 | 艺术合作社（Artel Cooperative）、扬·科特拉（Jan Kotěra）、马内斯协会（Mánes Society）、茱莉亚·乔纳伊的咖啡和茶具（1900） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b41 | L2091-L2141 | 斯坦尼斯拉夫·沃斯皮安斯基（Stanisław Wyspiański）、《幻想》（Chimera）、爱德华·欧坤（Edward Okun） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b42 | L2142-L2207 | 阿布拉姆采沃木工工作室（Abramtsevo）、艾琳娜·泼勒诺娃（Elena Polenova）、塔拉什基诺工作室（Talashkino）、玛利亚·台尼舍娃（Maria Tenisheva）、谢尔盖·马留汀（Sergei Maliutin）、《世界艺术》（Mir Iskusstva）、亚历山大·贝诺斯（Alexander Benois）、谢尔盖·佳吉列夫（Sergei Diaghilev） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b43 | L2208-L2242 | 俄罗斯芭蕾舞团（Ballets Russes）、乔治·杰森（Georg Jensen）、雷奥·巴克斯特（Léon Bakst）、约翰·罗德（Johan Rohde） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b44 | L2243-L2307 | 1900 年巴黎博览会芬兰馆、埃利尔·沙里宁（Eliel Saarinen）、阿克塞利·卡伦-卡勒拉（Akseli Gallen-Kallela）、鸢尾花工作室（Iris Workshop）、肯特-路易斯·斯派尔（Count Louis Sparre） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b45 | L2308-L2338 | 卡罗·布加迪（Carlo Bugatti）、蜗牛屋（Snail Room）、1902 年都灵博览会、《新装饰艺术》（L'Arte Decorativa Moderna）、欧根涅·夸蒂、埃奈斯托·巴希尔 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b46 | L2339-L2403 | 阿道夫·海恩斯坦（Adolfo Hohenstein）、利卡迪印刷厂（Officine Grafiche Ricordi）、埃奈斯托·巴希尔 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b47 | L2404-L2460 | 安东尼·高迪（Antoni Gaudí）、圣家族大教堂（Sagrada Família）、现代主义（Modernisme，加泰罗尼亚）、尤塞培·戈埃尔（Eusebi Güell）、卡萨·卡尔文特的长椅（1900）、亚历山大·德·瑞克、巴塞罗那现代欧洲海报展（1896） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b48 | L2461-L2523 | 拉蒙·卡萨斯（Ramon Casas）、雷蒙德·达让可（Raimondo D'Aronco）、伊尔迪兹陶瓷厂（Yıldız Porcelain Factory）、四只猫酒吧、《刷子与钢笔》、米格尔·乌特利落、亚历山大·德·瑞克、巴塞罗那现代欧洲海报展（1896） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b49 | L2524-L2575 | 古斯塔夫·斯迪克里（Gustave Stickley）、蒂芙尼工作室（Tiffany Studios）、法夫赖尔玻璃（Favrile Glass）、克拉拉·德里斯科尔（Clara Driscoll）、蒂芙尼工作室蜻蜓桌灯（1900） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch12-b50 | L2576-L2641 | 古德沃特《象征主义》、迈德森《新艺术的来源》等 | 未建卡。作者在此说明所采用的研究文献及评价；象征主义的历史论述已由正文候选承载。 |
| ch12-b51 | L2642-L2708 | 芬兰艺术研究、加泰罗尼亚现代主义研究、蒂凡尼研究等 | 未建卡。各地研究著作及设计师专著的导读；书名用于指向后世研究，所述历史设计对象需以正文证据为准。 |
| ch12-b52 | L2709-L2774 | 卡洛·穆萨、约瑟夫·霍夫曼、布加迪与蒂凡尼等专题文献 | 未建卡。承接专著导读并进入推荐资料；此处人物名嵌在著作题名或引导语中。 |
| ch12-b53 | L2775-L2837 | Petzendorfer 编的字母与装饰图集、Pevsner 和 Richards 的 The Anti-Rationalists 等 | 未建卡。列举研究用途的图集、专著及出版项；未提供与正文工作范围独立的历史设计事实。 |
| ch12-b54 | L2838-L2899 | 慕尼黑青年风格研究、霍夫施塔特《Jugendstil Druckkunst》、马科拉《The Munich Secession》等 | 未建卡。交代研究文献的卷名、出版地和年份；分离派等历史机构按正文候选归并。 |
| ch12-b55 | L2900-L2948 | The Amazing Bugattis、Weisberg 的 Stile Floreale、Cervera 的 Modernismo 等 | 未建卡。按国家提供专题研究索引；布加迪及加泰罗尼亚现代主义已按本章正文定义覆盖。 |

### 去重保留

- L520-L530,L536-L541 欧仁·盖拉德。库内已有欧仁·盖拉德人物卡，首选来源与原卡保持。
