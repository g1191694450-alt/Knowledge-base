# 新艺术运动专题知识库

《设计史论》任务一专题知识库，整理新艺术运动的建筑、公共设施与商业海报（1890—1914）。

| 项目 | 数量 |
| --- | ---: |
| 专题知识元 | 216 |
| 专题有向存储关系 | 277 |

按《世界设计史》第 1 卷第 12 章准入账本提取对象，在当前图谱按 ID 去重。关系限两端均在专题范围内的记录。

## 在线入口（GitHub Pages）

| 入口 | 地址 |
| --- | --- |
| 知识库首页 | [https://g1191694450-alt.github.io/Knowledge-base/](https://g1191694450-alt.github.io/Knowledge-base/) |
| 知识图谱 | [https://g1191694450-alt.github.io/Knowledge-base/knowledge-graph.html](https://g1191694450-alt.github.io/Knowledge-base/knowledge-graph.html) |
| 概念表 | [https://g1191694450-alt.github.io/Knowledge-base/concept-table.html](https://g1191694450-alt.github.io/Knowledge-base/concept-table.html) |
| 知识元索引 | [https://g1191694450-alt.github.io/Knowledge-base/knowledge/index.html](https://g1191694450-alt.github.io/Knowledge-base/knowledge/index.html) |
| 层级总览 | [https://g1191694450-alt.github.io/Knowledge-base/knowledge/hierarchy/](https://g1191694450-alt.github.io/Knowledge-base/knowledge/hierarchy/) |

仓库内可直接查看下方网络，以及 [概念表](concepts.md)、[知识元索引](units.md)和[层级总览](#层级总览)。

### 在浏览器中打开交互版

- **本地打开**。点击 [下载完整网页压缩包](https://github.com/g1191694450-alt/Knowledge-base/archive/refs/heads/main.zip)，先解压，再用 Chrome 或 Edge 打开解压目录最外层的 `index.html`。五个页面与 `graph.js`、`styles.css` 需保留原目录结构。
- **在线发布**。仓库所有者在 [Settings → Pages](https://github.com/g1191694450-alt/Knowledge-base/settings/pages) 选择 `Deploy from a branch`、`main`、`/(root)`，保存后等部署成功，再点 `Visit site`。

## 知识图谱

### 住宅与室内

```mermaid
flowchart LR
n6["塔塞尔公馆"] -->|由霍塔设计| n147["维克多·霍塔"]
n21["鞭形线"] -->|由霍塔确立| n147["维克多·霍塔"]
n21["鞭形线"] -->|经吉玛德国际化| n107["赫克托·吉玛德"]
n91["欧仁·维欧勒·勒·杜克"] -->|霍塔遵循其铁的可见性准则| n147["维克多·霍塔"]
n91["欧仁·维欧勒·勒·杜克"] -->|吉玛德受其影响| n107["赫克托·吉玛德"]
n107["赫克托·吉玛德"] -->|1895 年结识霍塔后确立鞭形线主题| n147["维克多·霍塔"]
style n6 fill:#d9e5dc,stroke:#315647,stroke-width:2px
```

### 公共设施与材料

```mermaid
flowchart LR
n3["贝郎榭公寓"] -->|设计与建造| n107["赫克托·吉玛德"]
n13["抽象自然主义"] -->|由其提出并实践| n107["赫克托·吉玛德"]
n21["鞭形线"] -->|由霍塔确立| n147["维克多·霍塔"]
n21["鞭形线"] -->|经吉玛德国际化| n107["赫克托·吉玛德"]
n37["贝尔蒂尔和杜雷公司"] -->|铸造并发布| n201["大都会体"]
n52["巴黎地铁公司"] -->|委托设计入口| n204["巴黎地铁入口"]
n91["欧仁·维欧勒·勒·杜克"] -->|霍塔遵循其铁的可见性准则| n147["维克多·霍塔"]
n91["欧仁·维欧勒·勒·杜克"] -->|吉玛德受其影响| n107["赫克托·吉玛德"]
n107["赫克托·吉玛德"] -->|1895 年结识霍塔后确立鞭形线主题| n147["维克多·霍塔"]
n107["赫克托·吉玛德"] -->|1900—1913 年设计地铁入口| n204["巴黎地铁入口"]
n201["大都会体"] -->|取自地铁标志字体| n204["巴黎地铁入口"]
style n204 fill:#d9e5dc,stroke:#315647,stroke-width:2px
```

### 海报与商业传播

```mermaid
flowchart LR
n21["鞭形线"] -->|被视为新艺术的代表性母题| n14["新艺术"]
n21["鞭形线"] -->|由霍塔确立| n147["维克多·霍塔"]
n21["鞭形线"] -->|经吉玛德国际化| n107["赫克托·吉玛德"]
n74["阿方斯·穆夏"] -->|设计该海报| n191["《吉斯蒙达》海报"]
n74["阿方斯·穆夏"] -->|设计《茶花女》海报| n199["《茶花女》海报"]
n107["赫克托·吉玛德"] -->|1895 年结识霍塔后确立鞭形线主题| n147["维克多·霍塔"]
n156["《装饰文档》"] -->|汇集该母题及衍生图案| n21["鞭形线"]
n156["《装饰文档》"] -->|主要作者| n74["阿方斯·穆夏"]
n199["《茶花女》海报"] -->|以鞭形线作边框| n21["鞭形线"]
style n199 fill:#d9e5dc,stroke:#315647,stroke-width:2px
```

## 层级总览

- 设计史论
  - 设计思潮与风格
    - 新艺术运动
      - 住宅与室内、公共设施与材料、海报与商业传播
        - [知识元分类与索引](units.md)
