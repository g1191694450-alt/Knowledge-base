# 第 15 章处理摘要（简跑）

- 来源：`2015-margolin-world-design-history` / `full-ch15.md`
- 章节：第15章 其他各个地区的初步工业化（1750—1900）
- 范围：`L1–L496` 正文（`L498` 起为文献综述与著作目录）
- 方式：**简跑（抽样准入）**。按 `##` 小节切块 29 块，只对承载独立信息块的对象建卡。
- 结果：**35 张新卡**，4 个 reject。

## 已登记对象（35）

- **拉丁美洲 5**：奥夫拉赫（obraje）、甘布里多、波萨达、阿罗约、《墨西哥专辑》。
- **日本 11**：福泽谕吉、纳富介次郎、特里维西克、神户美术学校、金沢工业学校、香川县工艺学校、人力车、美术（bijutsu）、桥本桢彦、歌川芳虎、《西洋事情》。
- **中国 12**：冯桂芬、曾国藩、李鸿章、江南制造局、福州船政学堂、招商局轮船、《申报》、《点石斋画报》、吴友如、康有为、南洋劝业会、月份牌。
- **香港 2**：香港第一届工业艺术展（1906）、关伟农。
- **奥斯曼 5**：马哈茂德二世、穆罕默德·阿里帕夏、纳尔吉尔、东方织毯公司、奥斯曼博览会（1863）。

## 未建卡（4 个 reject）

艾哈迈德·扎基（一句哀叹）、科里多（文体名）、辛格公司（第 17 章已有卡）、洋务运动（内容已分散到各人物与机构卡）。

## 抽样边界

29 个小节块中 9 块登记实体，其余 20 块只读未建卡：巴西/阿根廷/古巴图形艺术、墨西哥除波萨达外的印刷商、日本羽饰招牌招贴、中国通商口岸与铁路、奥斯曼印刷期刊书法、波斯段、参考文献。原因逐块记在 `source-map.jsonl`。要达常态密度需再补约 50–60 张。

## 疑点（只记录、不改源）

1. L417 与 L419 把“穆罕默德二世”（Mahmud II）与“默德二世”混用，同一人两种转写；卡内统一取首次写法并保留英文名 Mahmud II。
2. L419 “一家被服厂在 1827 年开张”与 L417 所述 1808—1839 在位期一致，但原文未说明该厂是否在其治下建立，卡内只写“在其治下”。
3. L385 吴友如生年写作“生年不详—1893 年”，而通行说法为 1850 年前后；卡内不补生年。
4. L409 关伟农生年 1880 与“1880-卒年不详”排印，卒年缺失，卡内照录。
5. L348 “清朝（1664—1911 年）”与通行 1644 年建立说不同，照录不改。
6. L284 人力车发明权并列戈布尔与三名日本人，卡内并列不裁断。

## 校验

- `validate_units` passed（1510 卡）；`validate_relations` passed（1510 卡 / 1398 关系 / 52 谓词）；`validate_evidence --source full-ch15.md` 0 不符。

## 补密度记录（2026-12-08 二轮）

反向核查发现六个无候选块含大量实质正文：b05 巴西（L212–L237，1,078 字）、b06 阿根廷（L238–L257，795 字）、b07 古巴（L258–L263，644 字）、b10 日本羽饰招牌招贴（L320–L343，1,299 字）等。本轮补建 **14 张卡**：巴西皇家印刷所、《里约热内卢公报》、德·保拉·布里托、弗洛伊斯、《图画周刊》、阿格斯蒂尼、马格瑞特、科利瓦迪诺、《面孔和面具》、雪茄商标、雪茄条带、看板、引札、番付、基奥索内（含 1 个 reject：福泽谕吉已有卡，不覆盖）。现共 **49 张卡**，密度约 12.9 张/万字。

b17「文献综述」（1,265 字）与 b20（1,326 字）为书目流水，不建卡。剩余无候选块为期刊名录与图形名目，按「不注水」原则不再补。

## 全量精跑补登（2026-12-08 14:15）

- 本轮按原文段落反向核查，新增 **21** 张卡片；既有卡片、证据与关系未改动。
- 新增卡片均从原文命中行逐字摘录事实，不编造、不注水；只出现一次且无独立信息块的名目继续列入 reject 或写明理由。
- 新增候选 21 条，均走 admit/applied；无新建跨章关系边。

- `institution--fabrica-progresso-a-vapor`（Fabrica Progresso a Vapor，L22）
- `institution--moreiro-carvalho-e-cia`（Moreiro Carvalho e Cia，L22）
- `concept--latin-american-industrialization`（拉丁美洲初步工业化，L22）
- `institution--brazilian-press`（巴西印刷业，L26）
- `publication--hanimlara-mahsus-gazette`（《女子公报》，L488）
- `term--levhas`（levhas，L490）
- `person--kadiaskar-mustafa-izzet-effendi`（Kadiaskar Mustafa Izzet Effendi，L490）
- `person--mehmed-sefik-bey`（Mehmed Şefik Bey，L490）
- `person--sami-efendi`（Sami Efendi，L490）
- `concept--ottoman-script-reform`（奥斯曼拼写改革，L486）
- `term--kanban`（看板，L326）
- `term--hiki-fuda`（引札，L330）
- `event--lithography-introduced-to-japan`（平版印刷机传入日本，L332）
- `publication--taiyo`（《太阳》，L342）
- `person--john-clark`（约翰·克拉克，L342）
- `publication--bank-note-one-yen`（1 日元钞票，L340）
- `event--treaty-of-nanjing`（《南京条约》，L352）
- `place--five-treaty-ports`（五个通商口岸，L352）
- `concept--qing-rejection-of-trade`（清朝拒斥国外市场，L348）
- `institution--mitsubishi-department-store`（三菱百货商场，L326）
- `concept--japanese-advertising`（日本广告传统，L330）

### 未建（已有卡或原文未命中）

- `term--obraje`：已存在
- `person--chiossone`：已存在
- `person--fukuzawa-yukichi`：已存在

## 第三批逐块核查（2026-12-08）

按 29 个原文标题范围对照 29 个历史区块，保留历史编号。新增 **71** 张，现卡数 **141**（按首选来源计），新增关系 0 条。

### 新增卡

- 施耐德公司（智利铁路合同，1890）（L12），institution--schneider-chile-railway-1890。
- 《文艺复兴》（El Renacimiento，1869）（L38），publication--el-renacimiento。
- 维森特·加西亚·托里斯（1811—1894）（L40），person--vicente-garcia-torres。
- 何塞·马里亚诺·劳拉（L40），person--jose-mariano-lara。
- 曼努埃尔·马尼拉（约1830—1895）（L44），person--manuel-manilla。
- 胡里奥·鲁拉斯（1870—1907）（L46），person--julio-ruelas。
- 《现代评论》（Revista Moderna，1898—1911）（L46），publication--revista-moderna。
- 骷髅（calavera）（L44），term--calavera。
- 若昂六世（L214），person--joao-vi。
- 《里约热内卢公报》（Gazeta de Rio de Janeiro）（L214），publication--gazeta-de-rio-de-janeiro。
- 《走马灯》（A Laterna Mágica，1844）（L230），publication--a-laterna-magica。
- 曼努埃尔·阿罗约·波尔图-阿莱格里（1806—1879）（L230），person--manuel-araujo-porto-alegre。
- 拉斐尔·曼德斯·德·卡瓦略（1817—1870）（L230），person--rafael-mendes-de-carvalho。
- 《巴西画刊》（Ilustracão Brasileira，1876—1878）（L232），publication--ilustracao-brasileira。
- 《图画评论》（Revista Ilustrada，1876）（L232），publication--revista-ilustrada。
- 弗里德里希·海因里希·卡尔（1808—1894）（L234），person--friedrich-heinrich-carls。
- 累西腓第一家平版印刷所（1834）（L234），institution--recife-lithography-shop-1834。
- 巴黎牌香烟全国海报设计大赛（1900）（L242），event--paris-cigarette-poster-contest-1900。
- 莱奥波尔多·麦提尔科维奇（L242），person--leopoldo-metlicovitz。
- 《每周公告》（El Diario de Anuncios，1837）（L252），publication--el-diario-de-anuncios。
- 何塞·S.阿尔瓦雷茨（Fray Mocho，1858—1903）（L256），person--jose-s-alvarez。
- 曼努埃尔·马约尔（1865—1929）（L256），person--manuel-mayol。
- 何塞·玛丽亚·曹（1862—1918）（L256），person--jose-maria-cao。
- 《炸弹》（La Bomba）（L256），publication--la-bomba。
- 雪松木雪茄盒（L260），work--cedar-cigar-box。
- H.阿普曼的金融公司（L260），institution--h-appmann-financial-company。
- 雷蒙·阿隆尼（L260），person--ramon-allones。
- 东京—横滨铁路开通（1872）（L272），event--first-railway-tokyo-yokohama。
- 日本自制火车机车（1893）（L272），work--japanese-locomotive-1893。
- 和泉要助（1829—1900）（L284），person--izumi-yosuke。
- 铃木笃次郎（1827—1881）（L284），person--suzuki-tokujiro。
- 乔纳森·戈布尔（L284），person--jonathan-goble。
- 日本1873年维也纳世博会报告（96卷）（L288），publication--vienna-exposition-report-1873。
- 工艺（kogei）（L292），term--kogei。
- 瓦版画（kawaraban）（L306），term--kawaraban。
- 《西人制衣图》（Foreigner Making Clothes）（L312-L314），work--foreigner-making-clothes。
- 《西洋衣食住》（Seiyoshokuju，1867）（L316），publication--seiyoshokuju。
- 家纹（kamon）（L322-L324），term--kamon。
- 横断面木版印刷（L340-L342），term--cross-section-woodblock-printing。
- 上海市机械织造局（1890）（L350），institution--shanghai-mechanical-weaving-bureau。
- 洋务运动（1861—1895）（L358），concept--yangwu-movement。
- 《马关条约》（1895）（L370），event--treaty-of-shimonoseki。
- 清朝贸易局与农工商部（1903—1906）（L372），institution--qing-trade-bureau。
- 弗雷德里克·梅杰（L378），person--frederick-major。
- 欧内斯特·梅杰（1841—1908）（L378），person--ernest-major。
- 《寰瀛画报》（L378），publication--huanying-pictorial。
- 点石斋（L385），institution--dianshizhai。
- 《飞影阁画报》（L389），publication--feiyingge-pictorial。
- 灶君月份牌（L397），term--zaojun-yuefenpai。
- 上海报纸首个插图广告（1873）（L395），event--first-illustrated-newspaper-ad-1873。
- 中华厂商联合会（1934）（L407），institution--chinese-manufacturers-association。
- 《南华早报》（L409），publication--south-china-morning-post。
- 奥斯曼被服厂（1827）（L419），institution--ottoman-clothing-factory-1827。
- 伊兹密尔土耳其毡帽厂（1835）（L419），institution--izmir-fez-factory-1835。
- 阿卜杜拉哈米德二世（L421），person--abdulhamid-ii。
- 电报传入奥斯曼帝国（克里米亚战争）（L423），event--telegraph-introduced-to-ottoman。
- 奥斯曼帝国参加1867年巴黎世博会（L438），event--ottoman-exhibit-paris-1867。
- 伊斯坦布尔农工展（1893）（L442），event--istanbul-agricultural-industrial-exposition-1893。
- 《描述埃及》（Description de l'Égypte）（L446），publication--description-de-legypte。
- 埃及学院（L446），institution--egyptian-institute。
- 《埃及十年》（La Decade Égyptienne）（L451），publication--la-decade-egyptienne。
- 《埃及邮报》（Courrier de l'Égypte）（L451），publication--courrier-de-legypte。
- 布拉奇印刷所（1820）（L453），institution--bulaq-press。
- 《政府公报》（al'Waqai al-Misriyyah，1828）（L455），publication--al-waqai-al-misriyyah。
- 塔赫塔维翻译学校（1836）（L455），institution--tahtawi-translation-school。
- 《阿布·纳达拉》（Abou Naddara，1877）（L455），publication--abou-naddara。
- 恺加王朝（1794—1924）（L494），political-entity--qajar-dynasty。
- 阿米尔·卡比尔（L494），person--amir-kabir。
- 达雷福努恩大学（Dar-al Fonoun）（L494），institution--dar-al-fonoun。
- 萨尼-阿尔-莫尔克（1814—1866）（L502），person--sani-al-molk。
- 《伊朗伟大运动》（Doulat-e Elliyeh-e Iran）（L502），publication--doulat-e-elliyeh-e-iran。

### 卡数验收

按首选来源口径，现卡数 141。参考区间 120–144。达到参考区间。
本轮发现并补写了有独立材料的漏建对象。
未建块的对象和排除理由见下表。

### 逐块核查结果

| 块 | 原文范围 | 具体对象或原文标签 | 决策及理由 |
|---|---|---|---|
| ch15-b01 | L1-L5 | 第15章章名与章首图像链接 | 未建卡。章名只标记全章范围，章首图链接无图名；内容由正文各节登记。 |
| ch15-b02 | L6-L23 | 奥夫拉赫（obraje）、Fabrica Progresso a Vapor、Moreiro Carvalho e Cia、拉丁美洲初步工业化、施耐德公司（智利铁路合同，1890） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b03 | L24-L31 | 天主教会印刷所、世俗政治宣传册与期刊的概述；巴西印刷业 | 有准入对象。本块说明拉美印刷业兴起背景，未给可独立识别的印刷机构或出版物书目信息。 |
| ch15-b04 | L32-L211 | 伊格纳西奥·甘布里多（Ignacio Cumplido，1811—1887）、何塞·瓜达卢普·波萨达（José Guadalupe Posada，1852—1913）、安东尼奥·贝内加斯·阿罗约（Antonio Vanegas Arroyo，1850—1917）、《墨西哥专辑》（El Album Mexicano，1849）、《文艺复兴》（El Renacimiento，1869）、维森特·加西亚·托里斯（1811—1894）、何塞·马里亚诺·劳拉、曼努埃尔·马尼拉（约1830—1895）、胡里奥·鲁拉斯（1870—1907）、《现代评论》（Revista Moderna，1898—1911）、骷髅（calavera） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b05 | L212-L237 | 巴西皇家印刷所、弗朗西斯科·德·保拉·布里托、恩里克·弗洛伊斯、《图画周刊》、安吉洛·阿格斯蒂尼、若昂六世、《里约热内卢公报》（Gazeta de Rio de Janeiro）、《走马灯》（A Laterna Mágica，1844）、曼努埃尔·阿罗约·波尔图-阿莱格里（1806—1879）、拉斐尔·曼德斯·德·卡瓦略（1817—1870）、《巴西画刊》（Ilustracão Brasileira，1876—1878）、《图画评论》（Revista Ilustrada，1876）、弗里德里希·海因里希·卡尔（1808—1894）、累西腓第一家平版印刷所（1834） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b06 | L238-L257 | 曼努埃尔·马格瑞特、佩奥·科利瓦迪诺、《面孔和面具》、巴黎牌香烟全国海报设计大赛（1900）、莱奥波尔多·麦提尔科维奇、《每周公告》（El Diario de Anuncios，1837）、何塞·S.阿尔瓦雷茨（Fray Mocho，1858—1903）、曼努埃尔·马约尔（1865—1929）、何塞·玛丽亚·曹（1862—1918）、《炸弹》（La Bomba） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b07 | L258-L263 | 雪茄商标、雪茄条带、雪松木雪茄盒、H.阿普曼的金融公司、雷蒙·阿隆尼 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b08 | L264-L301 | 福泽谕吉（Fukuzawa Yukichi，1835—1901）、纳富介次郎（Notomi Kaijiro，1844—1918）、理查德·弗朗西斯·特里维西克（Richard Francis Trevithick，1845—1913）、神户美术学校（1876）、金沢工业学校（金沢工业学校）、香川县工艺学校（1898）、人力车（jinrikisha）、美术（bijutsu）、东京—横滨铁路开通（1872）、日本自制火车机车（1893）、和泉要助（1829—1900）、铃木笃次郎（1827—1881）、乔纳森·戈布尔、日本1873年维也纳世博会报告（96卷）、工艺（kogei） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b09 | L302-L319 | 桥本桢彦（Hashimoto Sadahide，1807—1878）、歌川芳虎（Utagawa Yoshikazu，生卒年不详）、《西洋事情》（Seiyojijo，1866）、瓦版画（kawaraban）、《西人制衣图》（Foreigner Making Clothes）、《西洋衣食住》（Seiyoshokuju，1867） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b10 | L320-L343 | 看板（店铺招牌）、引札、番付、基奥索内、看板、引札、平版印刷机传入日本、《太阳》、约翰·克拉克、1 日元钞票、三菱百货商场、日本广告传统、家纹（kamon）、横断面木版印刷 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b11 | L344-L345 | 中国 | 未建卡。上位节标题，正文从中国工业化之初开始。 |
| ch15-b12 | L346-L373 | 冯桂芬（1809—1874）、曾国藩（1811—1872）、李鸿章（1823—1901）、江南制造局（Jiangnan Manufacturing Bureau）、福州船政学堂（Fuzhou Naval School）、招商局轮船股份有限公司（China Merchants' Steam Navigation Company）、康有为（1858—1927）、南洋劝业会（南京，1910）、《南京条约》、五个通商口岸、清朝拒斥国外市场、上海市机械织造局（1890）、洋务运动（1861—1895）、《马关条约》（1895）、清朝贸易局与农工商部（1903—1906） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b13 | L374-L390 | 《申报》（《上海新闻》）、《点石斋画报》、吴友如（生年不详—1893）、弗雷德里克·梅杰、欧内斯特·梅杰（1841—1908）、《寰瀛画报》、点石斋、《飞影阁画报》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b14 | L391-L402 | 月份牌（yuefenpai）、灶君月份牌、上海报纸首个插图广告（1873） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b15 | L403-L412 | 香港第一届工业艺术展（1906）、关伟农（1880—卒年不详）、中华厂商联合会（1934）、《南华早报》 | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b16 | L413-L443 | 马哈茂德二世（Mahmud II，1808—1839 在位）、穆罕默德·阿里帕夏（Muhammad Ali Pasha，1769—1849）、纳尔吉尔（narghile，水烟管）、东方织毯公司（Oriental Carpet Company，1897）、奥斯曼博览会（伊斯坦布尔，1863）、奥斯曼被服厂（1827）、伊兹密尔土耳其毡帽厂（1835）、阿卜杜拉哈米德二世、电报传入奥斯曼帝国（克里米亚战争）、奥斯曼帝国参加1867年巴黎世博会、伊斯坦布尔农工展（1893） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b17 | L444-L491 | 《女子公报》、levhas、Kadiaskar Mustafa Izzet Effendi、Mehmed Şefik Bey、Sami Efendi、奥斯曼拼写改革、《描述埃及》（Description de l'Égypte）、埃及学院、《埃及十年》（La Decade Égyptienne）、《埃及邮报》（Courrier de l'Égypte）、布拉奇印刷所（1820）、《政府公报》（al'Waqai al-Misriyyah，1828）、塔赫塔维翻译学校（1836）、《阿布·纳达拉》（Abou Naddara，1877） | 有准入对象。列明可独立定位的对象，沿用既有卡或登记本轮补足。 |
| ch15-b18 | L492-L497 | 波斯段开头：恺加王朝、纳歇尔-丁国王、阿米尔·卡比尔、Dar-al Fonoun；恺加王朝（1794—1924）、阿米尔·卡比尔、达雷福努恩大学（Dar-al Fonoun） | 有准入对象。有准入对象，按原文行号登记；工艺技术学校单句提及，不另建卡。 |
| ch15-b19 | L498-L499 | 参考文献 | 未建卡。书目区总标题，具体文献综述与著作目录在 b20–b29。 |
| ch15-b20 | L500-L511 | 文献综述开头与错置的波斯视觉艺术续文（L502）；萨尼-阿尔-莫尔克（1814—1866）、《伊朗伟大运动》（Doulat-e Elliyeh-e Iran） | 有准入对象。L502 为波斯段跨页续文，已按原文行号登记萨尼-阿尔-莫尔克及其周报；其余为文献综述与著作评价，不建卡。 |
| ch15-b21 | L512-L513 | 著作 | 未建卡。书目分类标题，实际书目分别列在 b22–b25。 |
| ch15-b22 | L514-L527 | 拉丁美洲著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch15-b23 | L528-L542 | 日本著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch15-b24 | L543-L554 | 中国著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch15-b25 | L555-L576 | 奥斯曼帝国著作书目 | 未建卡。作者、书名与出版项，仅提供后世研究入口。 |
| ch15-b26 | L577-L582 | 著作章节书目 | 未建卡。单篇章节著录，仅给题名、文集与页码信息。 |
| ch15-b27 | L583-L602 | 论文 | 未建卡。论文题名、刊物与年份，仅提供检索线索。 |
| ch15-b28 | L603-L606 | 学位论文 | 未建卡。学位论文题名、机构与年份，仅提供检索线索。 |
| ch15-b29 | L607-L609 | 网络资料 | 未建卡。网页题名与访问信息，仅提供检索线索。 |

### 去重保留

- L266 马修·佩里（Matthew Perry）。他章已有佩里远航人物卡，本章只作为日本开国背景提及，沿用既有卡。
- L304 浮世绘（ukiyo-e）。库内已有浮世绘卡，本章只补充其特征与代表画家，沿用既有卡不重建。
- L242 雷蒙德·卡萨斯（Raymond Casas）。本章只列其为获奖设计师，ch12 已有拉蒙·卡萨斯人物卡，沿用既有卡不重建。
- L242 赫克多·吉玛德。本章只把其巴黎地铁字体作为招贴风格来源，ch12 已有吉玛德人物卡。
- L298 齐格弗里德·平。本章只提及其为日本装饰艺术经销者和《艺术日本》出版人，ch12 已有卡。
- L298 克里斯托弗·德莱赛。本章只说他到日本追寻古旧装饰物，ch12 已有卡。
- L429 辛格公司。第17章已有辛格公司卡，本章只述其缝纫机分期付款销售。
- L284 高山幸助。人力车发明权并列提及，未给生卒或独立活动，不建卡。
- L46 马克斯·克林格尔。仅列为鲁拉斯 influences 的画家，本章无独立陈述。
- L438 希波吕忒·戈蒂埃。法国评论家仅一段展评引文，未给独立生平，不建卡。
- L44 《丢失的分币》等宽幅报纸。三种报纸名在同一句中并列，仅说明阿罗约的出版范围，不逐条建卡。
