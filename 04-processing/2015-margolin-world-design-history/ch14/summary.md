# 第 14 章处理摘要（简跑）

- 来源：`2015-margolin-world-design-history` / `full-ch14.md`
- 章节：第14章 加拿大、澳大利亚和新西兰（1300—1900）
- 范围：`L1–L360` 正文（`L362` 起为文献综述与著作目录）
- 方式：**简跑（抽样准入）**。按 `##` 小节切块共 24 块，只对承载独立信息块的对象建卡。
- 结果：**34 张新卡**，4 个 reject，0 merged。

## 已登记对象（34）

- **加拿大 15**：泰龙、福尔日·圣-莫里斯、CPR、范·霍恩、梅西-哈里斯、克罗森、科堡车辆厂、万纳、德巴拉茨、莱戈、《加拿大新闻画报》、《格里普》、本戈、多伦多平版印刷公司、布里格登。
- **澳大利亚 12**：吕西安·亨利、沃尔斯利、哈里森、麦凯、弗菲、绰德尔、布拉迈尔·杨、《公报》、阿奇博尔德、霍普金斯、林顿、凤凰铸铁厂。
- **新西兰 7**：戴维森、密尔顿陶瓷厂、哈丁、《排字工》、赖利、博伊德、达尼丁博览会（1865）。

## 未建卡（4 个 reject）

制造业议院（按殖民地并列罗列）、回飞镖（仅一句功能）、杭吉地灶（名目级）、毛利语报刊群（《军舰鸟报》一例）。

## 抽样边界

全章 24 个小节块中，11 块登记了实体，其余 13 块（原住民器物段、铁路车辆细目、家具商行名目、报纸期刊名录、参考文献）只读未建卡，原因记在 `source-map.jsonl` 的 `no_candidate_reason`。若要达常态密度需再补约 40–50 张，主要是加拿大安大略地方厂商、澳大利亚各殖民地展会与报刊、新西兰省级艺术学校。

## 疑点（只记录、不改源）

1. L139–L141 小麦剥离机同时归给约翰·拉索尔·布尔与约翰·里德利（里德利模型获官方认可），原文未判定首创，卡内不建该作品卡。
2. L187–L189 丹尼尔·怀特公司一段在“维多利”处被版面切断，车型名不完整，未据以推断产品系列。
3. L243–L245 有插图刊物名录在《澳大利亚掠影》处跨页断开，刊名与年份不全，未逐条建卡。
4. L297 “南辛辛顿博物馆”为“南肯辛顿”的转写异写，卡内按原转写引用，不改正。
5. L316–L318 中文名《新西兰人报》对应的英文原名被截断（“New”后断行），未补全英文名。

## 校验

- `validate_units` passed（1475 卡）；`validate_relations` passed（1475 卡 / 1387 关系 / 52 谓词）；`validate_evidence --source full-ch14.md` 1,542 行 0 不符。

## 补密度记录（2026-12-08 二轮）

反向核查发现 b09「家具和家居用品」（L169–L184，中文 1,359 字）原标无候选；该段有澳大利亚工艺美术运动的实质叙述。本轮补建 **8 张卡**：瓦拉赫兄弟公司、考斯梅克公司、詹姆斯·马歇尔公司、《工艺美术》期刊、伯纳德·霍尔、盖伊恩·珀切斯、马什曼兄弟陶瓷公司、澳大利亚玻璃制品公司。现共 **42 张卡**，密度约 10.1 张/万字。

b02（章题）与 b17「文献综述」（1,067 字）仍不建卡——后者为研究书目流水。其余无候选块均为铁路车辆细目、商行名目、报刊名录与参考文献，无独立信息块。若要达常态 22–27 密度仍需再补约 40 张，但原文按名目罗列的部分不具备独立知识元条件。

## 全量精跑补登（2026-12-08 14:15）

- 本轮按原文段落反向核查，新增 **18** 张卡片；既有卡片、证据与关系未改动。
- 新增卡片均从原文命中行逐字摘录事实，不编造、不注水；只出现一次且无独立信息块的名目继续列入 reject 或写明理由。
- 新增候选 18 条，均走 admit/applied；无新建跨章关系边。

- `person--john-forbes`（约翰·福布斯，L51）
- `institution--kingston-agricultural-fair`（金斯顿农业博览会，L61）
- `institution--toronto-art-students-league`（多伦多艺术学生联盟，L96）
- `publication--toronto-art-students-league-almanac`（多伦多艺术学生联盟年历，L96）
- `person--a-h-howard`（A.H.霍华德，L96）
- `culture--aboriginal-australians`（澳洲原住民，L118）
- `institution--manufacturing-councils-australia`（澳大利亚制造业议院，L122）
- `institution--wallach-bros`（瓦拉赫兄弟公司，L171）
- `event--melbourne-centennial-exhibition`（墨尔本百年展，L171）
- `institution--south-australian-school-of-art`（南澳艺术学校，L209）
- `person--harry-gill`（哈里·吉尔，L209）
- `institution--working-mens-college-melbourne`（墨尔本劳动者学院，L209）
- `person--james-w-r-linton`（杰姆斯·W.R.林顿，L211）
- `institution--linton-art-school`（林顿艺术学院，L211）
- `culture--maori`（毛利人，L269）
- `work--waka-hourua`（瓦卡奥拉独木舟，L269）
- `procedure--hangi`（杭吉土灶，L269）
- `work--maori-spear`（毛利枪，L269）

## 六章反向补跑（2026-12-08）

按 24 个原文标题范围对照 24 个历史区块，保留历史编号。新增 **2** 张，现卡数 **62**（按首选来源计），新增关系 0 条。

### 新增卡

- 1866年墨尔本跨殖民地展会（L197），event--melbourne-intercolonial-exhibition-1866。
- 墨尔本工业和技术博物馆（L197），institution--melbourne-industrial-and-technological-museum。

### 无准入候选的块

- ch14-b01 L1-L2（13 个中文字符）。标题、断代。
- ch14-b02 L3-L6（233 个中文字符）。L5以开拓型／占领型殖民地作比较框架，并列三地的政治沿革。此处没有新造物、机构或具体设计活动。
- ch14-b06 L114-L115（4 个中文字符）。澳大利亚总标题，正文从下一子节开始。
- ch14-b16 L362-L363（4 个中文字符）。参考文献总标题。
- ch14-b17 L364-L373（1067 个中文字符）。L366–L372依三国综述工业化、工艺与平面设计研究，提供书目线索，未出现新的章内设计事例。
- ch14-b18 L374-L375（2 个中文字符）。著作总标题。
- ch14-b19 L376-L408（3 个中文字符）。加拿大著作书目。
- ch14-b20 L409-L462（4 个中文字符）。澳大利亚著作书目。
- ch14-b21 L463-L482（3 个中文字符）。新西兰著作书目。
- ch14-b22 L483-L492（4 个中文字符）。著作章节书目。
- ch14-b23 L493-L498（2 个中文字符）。论文书目。
- ch14-b24 L499-L503（4 个中文字符）。学位论文书目。

### 其他排除项

- L201 1888年墨尔本百年展。已有对应事件，维持既有卡。
- L201 朗塞斯顿、霍巴特等会展名录。同段只给几届展会的地点与年份，未说明其独立展陈内容。

## 第三批逐块核查（2026-12-08）

按 24 个原文标题范围对照 24 个历史区块，保留历史编号。新增 **91** 张，现卡数 **153**（按首选来源计），新增关系 0 条。

### 新增卡

- 开拓型殖民地（L5），concept--settler-colony。
- 奥吉布瓦桦树皮天书（L11），work--ojibwe-birchbark-scroll。
- 因纽特木架蒙皮船（L11,L13），work--inuit-umiak。
- 因纽特单人划子（L11,L13,L17），work--inuit-kayak。
- 哥伦布号帆船（L21），work--columbus-sailing-ship-nova-scotia。
- 仁弗鲁男爵号帆船（L21），work--baron-of-renfrew-sailing-ship。
- 加拿大大西部铁路公司（L27），institution--great-western-railway-canada。
- 亨利·拉坦（L31），person--henry-ruttan。
- 拉坦铁路车厢冷却系统（L31），work--ruttan-railway-car-cooling-system。
- 莱斯利扶轮雪犁（L33），work--leslie-rotary-snowplow。
- 梅西农机公司（1891年合并前）（L41,L43），institution--massey-agricultural-company-pre-1891。
- 哈里斯农机公司（1891年合并前）（L43），institution--harris-agricultural-company-pre-1891。
- 哈里斯开放式捆扎机（L43），work--harris-open-end-binder。
- 帕特森-威斯纳公司（L45），institution--paterson-wisner。
- 加拿大车轮与马达公司（L49），institution--canadian-cycle-and-motor-company。
- 罗素汽车公司（L49,L54），institution--russell-motor-car-company。
- 罗素汽车（图14.02）（L49,L54），work--russell-motor-car-fig-14-02。
- 福布斯弹簧溜冰鞋（L51），work--forbes-spring-skates。
- 万纳灯（L51），work--wanzer-lamp。
- 小万纳缝纫机（L51,L58），work--little-wanzer-sewing-machine。
- 多伦多工业展览会（L61-L62），event--toronto-industrial-exhibition。
- 多伦多工业展览会获奖名册（1885）（L61-L62），publication--toronto-industrial-exhibition-prize-list-1885。
- 《哈利法克斯公报》（L70），publication--halifax-gazette。
- 《魁北克公报》（L70），publication--quebec-gazette。
- 《魁北克杂志》（L70），publication--quebec-magazine-1792。
- 《克里语音律的赞美诗》（L70），publication--cree-syllabic-hymn-book-1841。
- 詹姆斯·埃文斯（L70），person--james-evans-cree-printer。
- 蒙特利尔铸字厂（L72），institution--montreal-type-foundry。
- 多伦多铸字厂（L72），institution--toronto-type-foundry。
- 约翰·阿伦森（L74），person--john-allanson。
- 多伦多刻版公司（L74,L82），institution--toronto-engraving-company。
- 《风景如画的加拿大》（L76,L79），publication--picturesque-canada。
- 卢修斯·李察·奥布莱恩（L76），person--lucius-richard-obrien。
- A.麦基姆公司（L82），institution--a-mckim-company。
- 《民意》（加拿大）（L86），publication--lopinion-publique-canada。
- 格里普有限公司（L94,L96），institution--grip-limited-toronto。
- 多伦多艺术学生联盟1898年年历封面（L96），work--toronto-art-students-calendar-1898。
- 《新公路向东》（L102,L106），publication--the-new-highway-to-the-east。
- 威廉·诺特曼父子公司（L108），institution--william-notman-and-son。
- 弗兰特纳克饭店（L104），building--chateau-frontenac。
- 班芙温泉酒店（L102,L104），building--banff-springs-hotel。
- 跨殖民地制造业议院会议（1899）（L122），event--australian-intercolonial-manufacturing-chambers-conference-1899。
- 澳大利亚原住民回飞镖（L130,L134,L137），work--aboriginal-australian-boomerang。
- 里德利小麦剥离机（L139,L141），work--ridley-wheat-stripper。
- 库尔加迪保冷食柜（L143,L146），work--coolgardie-safe。
- 哈里森的机械制冰机（L149），work--harrison-mechanical-ice-maker。
- 沃尔斯利机械羊毛剪（L151,L285），work--wolseley-mechanical-shears。
- 沃尔斯利剪毛机有限公司（L151），institution--wolseley-sheep-shearing-machine-company。
- 史密斯垦荒犁（L153,L161），work--stump-jump-plough。
- 阳光收割机（L161），work--sunshine-harvester。
- 弗菲水车（L163,L166），work--furphy-water-cart。
- 詹姆斯·马歇尔黑木长靠椅（L173），work--james-marshall-blackwood-settee-1885。
- 本迪戈陶瓷厂（L181），institution--bendigo-pottery。
- 澳大利亚玻璃制造有限公司（L183），institution--australian-glass-manufacturers-company。
- 丹尼尔·怀特有限公司（L187,L189），institution--daniel-white-and-company。
- 邓肯和弗雷泽公司（L187,L189），institution--duncan-and-fraser。
- 柯布有限公司（L191），institution--cobb-and-company。
- 纽波特铁路工厂（L193），institution--newport-railway-workshops。
- 悉尼大都会展览（1872）（L197），event--sydney-metropolitan-exhibition-1872。
- 悉尼技术学院（L207），institution--sydney-technical-college。
- 吕西安·亨利《澳大利亚艺术》（L207），publication--lucien-henry-australian-art-1888。
- 吕西安·迪尚尼约（L207），person--lucien-dechaineaux。
- 约瑟夫·奥古斯丁·克拉克（L213），person--joseph-augustine-clarke。
- 刘易斯·贾维斯·哈维（L213），person--lewis-jarvis-harvey。
- 《墨尔本潘趣》（L219,L223-L224），publication--melbourne-punch。
- 《悉尼先驱报》（L217），publication--sydney-herald。
- 鲁比·琳达·林赛（L228），person--ruby-lind-lindsay。
- 林赛的《克拉里恩》封面（1897）（L228），work--clarion-cover-ruby-lindsay-1897。
- 《来自曼利的小男孩》（L240,L243），work--little-boy-from-manly。
- 绰德尔有限公司（L247,L251），institution--troedel-and-co。
- 悉尼艺术家协会海报展（1897）（L251），event--sydney-society-of-artists-poster-exhibition-1897。
- 布拉迈尔·杨栎树茶海报（L253），work--blamire-young-oak-tea-poster。
- 塞缪尔·托马斯·吉尔（L257），person--samuel-thomas-gill。
- 比利茶流浪袋鼠商标（L259），work--billy-tea-swagman-kangaroo-trademark。
- 格雷齐尔肉类出口公司商标（1896）（L262,L265），work--grazier-meat-export-trademark-1896。
- 悉尼市政厅《澳洲》彩绘玻璃窗（L265），work--oceania-sydney-town-hall-window。
- 《怀唐伊条约》（L277），publication--treaty-of-waitangi。
- 托马斯·布赖登（L281），person--thomas-brydone。
- 达尼丁号冷藏帆船（L281），work--dunedin-refrigerated-sailing-ship。
- 贝尔科尔曼压缩式制冷机（L281），work--bell-coleman-refrigeration-machine。
- 奥克兰纽顿陶瓷厂（L293），institution--newton-pottery-auckland。
- 汤森·加利克公司（L299），institution--tonson-garlick-company。
- 斯库拉和奇瑟姆公司（L299,L301），institution--scoullar-and-chisholm。
- 新西兰和南部海域博览会（1889–1890）（L301,L306），event--new-zealand-south-seas-exhibition-1889。
- 达尼丁1889年博览会展览建筑（L301,L306），building--dunedin-1889-exhibition-building。
- 奥塔哥艺术学校（L308,L310），institution--otago-art-school。
- 坎特伯雷艺术学院（L310），institution--canterbury-college-school-of-art。
- 《军舰鸟报》（L318），publication--te-hokioi。
- 《新西兰图景和妇女杂志》（L320,L328-L330），publication--new-zealand-graphic-and-ladies-journal。
- 《哈丁新西兰年鉴》（L322,L324），publication--hardings-new-zealand-almanac。
- 惠特科姆和图穆兹公司（L338），institution--whitcombe-and-tombs。

### 卡数验收

按首选来源口径，现卡数 153。参考区间 139–167。达到参考区间。
本轮发现并补写了有独立材料的漏建对象。
未建块的对象和排除理由见下表。

### 逐块核查结果

| 块 | 原文范围 | 具体对象或原文标签 | 决策及理由 |
|---|---|---|---|
| ch14-b01 | L1-L2 | 加拿大、澳大利亚和新西兰（1300—1900）章名 | 未建卡。章题标记范围，三地对象按正文分节登记。 |
| ch14-b02 | L3-L6 | 开拓型殖民地 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b03 | L7-L67 | 让·泰龙（Jean Talon，1625—1694）、福尔日·圣-莫里斯（Forges St.-Maurice）、加拿大太平洋铁路公司（Canadian Pacific Railway, CPR）、梅西-哈里斯公司（Massey-Harris）、杰姆斯·克罗森（James Crossen，1826—1890）、科堡车辆厂（Cobourg Car Works）、R. M. 万纳（R. M. Wanzer，约 1818—1900）、约翰·福布斯、金斯顿农业博览会、奥吉布瓦桦树皮天书、因纽特木架蒙皮船、因纽特单人划子、哥伦布号帆船、仁弗鲁男爵号帆船、加拿大大西部铁路公司、亨利·拉坦、拉坦铁路车厢冷却系统、莱斯利扶轮雪犁、梅西农机公司（1891年合并前）、哈里斯农机公司（1891年合并前）、哈里斯开放式捆扎机、帕特森-威斯纳公司、加拿大车轮与马达公司、罗素汽车公司、罗素汽车（图14.02）、福布斯弹簧溜冰鞋、万纳灯、小万纳缝纫机、多伦多工业展览会、多伦多工业展览会获奖名册（1885） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b04 | L68-L99 | 乔治·爱德华·德巴拉茨（Georges-Édouard Desbarats，1838—1893）、威廉·莱戈（William Leggo，1830—1915）、《加拿大新闻画报》（Canadian Illustrated News）、《格里普》（Grip）、约翰·本戈（John Bengough，1851—1923）、多伦多平版印刷公司（Toronto Lithographing Company）、弗雷德里克·布里格登（Frederick Brigden Sr.，1841—1917）、多伦多艺术学生联盟、多伦多艺术学生联盟年历、A.H.霍华德、《哈利法克斯公报》、《魁北克公报》、《魁北克杂志》、《克里语音律的赞美诗》、詹姆斯·埃文斯、蒙特利尔铸字厂、多伦多铸字厂、约翰·阿伦森、多伦多刻版公司、《风景如画的加拿大》、卢修斯·李察·奥布莱恩、A.麦基姆公司、《民意》（加拿大）、格里普有限公司、多伦多艺术学生联盟1898年年历封面 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b05 | L100-L113 | 威廉·科尼利厄斯·范·霍恩（William Cornelius Van Horne，1843—1915）、《新公路向东》、威廉·诺特曼父子公司、弗兰特纳克饭店、班芙温泉酒店 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b06 | L114-L115 | 澳大利亚 | 未建卡。上位节标题，原住民、交通、工艺产品、印刷与设计教育均在后续段落建账。 |
| ch14-b07 | L116-L127 | 澳洲原住民、澳大利亚制造业议院、跨殖民地制造业议院会议（1899） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b08 | L128-L168 | 弗里德里克·约克·沃尔斯利（Frederick York Wolseley，1837—1889）、詹姆斯·哈里森（James Harrison，1816—1893）、休·维克多·麦凯（Hugh Victor McKay，1865—1926）、约翰·弗菲（John Furphy，1842—1920）、澳大利亚原住民回飞镖、里德利小麦剥离机、库尔加迪保冷食柜、哈里森的机械制冰机、沃尔斯利机械羊毛剪、沃尔斯利剪毛机有限公司、史密斯垦荒犁、阳光收割机、弗菲水车 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b09 | L169-L184 | 瓦拉赫兄弟公司、考斯梅克有限公司、詹姆斯·马歇尔公司、《工艺美术》（澳大利亚，1895—1898）、伯纳德·霍尔、盖伊恩·珀切斯、马什曼兄弟陶瓷公司、澳大利亚玻璃制品公司、瓦拉赫兄弟公司、墨尔本百年展、詹姆斯·马歇尔黑木长靠椅、本迪戈陶瓷厂、澳大利亚玻璃制造有限公司 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b10 | L185-L202 | 凤凰铸铁厂（Phoenix Foundry）、1866年墨尔本跨殖民地展会、墨尔本工业和技术博物馆、丹尼尔·怀特有限公司、邓肯和弗雷泽公司、柯布有限公司、纽波特铁路工厂、悉尼大都会展览（1872） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b11 | L203-L214 | 吕西安·亨利（Lucien Henry，1850—1896）、杰姆斯·W. R. 林顿（James W. R. Linton，1869—1947）、南澳艺术学校、哈里·吉尔、墨尔本劳动者学院、杰姆斯·W.R.林顿、林顿艺术学院、悉尼技术学院、吕西安·亨利《澳大利亚艺术》、吕西安·迪尚尼约、约瑟夫·奥古斯丁·克拉克、刘易斯·贾维斯·哈维 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b12 | L215-L244 | 《公报》（Bulletin）、J. F. 阿奇博尔德（J. F. Archibald，1856—1919）、利文斯顿·“跳”·霍普金斯（Livingston 'Hop' Hopkins，1846—1927）、《墨尔本潘趣》、《悉尼先驱报》、鲁比·琳达·林赛、林赛的《克拉里恩》封面（1897）、《来自曼利的小男孩》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b13 | L245-L266 | 查尔斯·绰德尔（Charles Troedel，约 1836—1906）、布拉迈尔·杨（Blamire Young，1862—1935）、绰德尔有限公司、悉尼艺术家协会海报展（1897）、布拉迈尔·杨栎树茶海报、塞缪尔·托马斯·吉尔、比利茶流浪袋鼠商标、格雷齐尔肉类出口公司商标（1896）、悉尼市政厅《澳洲》彩绘玻璃窗 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b14 | L267-L313 | 威廉·戴维森（William Davidson，1826—1924）、密尔顿陶瓷厂（Milton Pottery）、亚瑟·杜赫斯特·赖利（Arthur Dewhurst Riley，1860—1929）、乔治·博伊德（George Boyd，1825—1886）、新西兰博览会（达尼丁，1865）、毛利人、瓦卡奥拉独木舟、杭吉土灶、毛利枪、《怀唐伊条约》、托马斯·布赖登、达尼丁号冷藏帆船、贝尔科尔曼压缩式制冷机、奥克兰纽顿陶瓷厂、汤森·加利克公司、斯库拉和奇瑟姆公司、新西兰和南部海域博览会（1889–1890）、达尼丁1889年博览会展览建筑、奥塔哥艺术学校、坎特伯雷艺术学院、沃尔斯利机械羊毛剪 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b15 | L314-L361 | 罗伯特·库普兰·哈丁（Robert Coupland Harding，1849—1916）、《排字工：月报和文学评论》（Typo）、《军舰鸟报》、《新西兰图景和妇女杂志》、《哈丁新西兰年鉴》、惠特科姆和图穆兹公司 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch14-b16 | L362-L363 | 参考文献 | 未建卡。书目区总标题，无设计活动、人物或载体的正文资料。 |
| ch14-b17 | L364-L373 | 布朗的加拿大发明史、丹尼森的梅西-哈里斯研究、霍芬伯格的展览史等 | 未建卡。按研究主题推荐二次文献。梅西-哈里斯实体在 b03 登记，展览实体在各地正文按原文命中。 |
| ch14-b18 | L374-L375 | 著作 | 未建卡。只有书目分类标题，实际书目分别列在 b19–b21。 |
| ch14-b19 | L376-L408 | Brown 的 Ideas in Exile、Colgate 的 Canadian Art 等 | 未建卡。加拿大部分的作者、书名与出版项；著录用途为定位后世研究。 |
| ch14-b20 | L409-L462 | Bogle 的 Design in Australia 和 Designing Australia 等 | 未建卡。澳大利亚设计史专题文献著录；此处没有作品细节或可独立归并的历史叙述。 |
| ch14-b21 | L463-L482 | Calhoun 的新西兰工艺美术运动研究、Jenkins 的新西兰家居设计史等 | 未建卡。新西兰研究著作的书目信息；陶瓷、展会和教学设计案例已由正文登记。 |
| ch14-b22 | L483-L492 | Ngapine Allen 的 Maori Vision and the Imperialist Gaze 等 | 未建卡。论文集中的章节著录，提供文献入口；毛利工艺按本章正文的具体描述登记。 |
| ch14-b23 | L493-L498 | Canadian Pacific Poster Art 1881—1955、Non Clamor Sed Amor | 未建卡。回顾展或图录书目，所指铁路宣传和艺术学生联盟年历已分别在 b04、b05 处理。 |
| ch14-b24 | L499-L503 | Simon 的澳大利亚工业设计史论文、Thompson 的新西兰陶瓷设计论文 | 未建卡。两条学位论文著录，仅列研究主题、学校与年份。 |

### 去重保留

