# 长寿的科学 · Masterpiece

> 状态：十卷初稿全部完成（2026-12-29，共 92 章；在前七卷基础上新增卷八器官衰老、卷九测量衰老、卷十比较生物学）  
> 与 Handbook 的关系：**Handbook 是总纲、索引与公众版；Masterpiece 是独立的多卷本深描版。** 两者分目录存放、分别构建，不混编。

## 1. 两个版本的区分

| | Handbook | Masterpiece |
|---|---|---|
| 目录 | [`content/zh-CN/`](../content/zh-CN/) | [`masterpiece/`](.) |
| 定位 | 52 章 + 8 附录，一本书读完，也可查 | 多卷本，每卷围绕一个核心问题展开，可独立阅读 |
| 单章规模 | 约 1,500–2,500 汉字 | 约 6,000–10,000 汉字；每卷约 8–12 章 |
| 文风 | 科普为主，先结论后要点 | 问题驱动，展开实验史、证据细节、争议与未解问题 |
| 证据呈现 | A–E 等级 + 本章要点/常见误区/行动清单 | 正文中穿插「证据边界」框；关键结论交代研究设计、样本与局限 |
| 引用 | 章末 5–10 条 + 延伸阅读 | 章末 20–40 条核心文献，尽量附 DOI；正文夹注可追溯到具体论文 |
| 图表 | 12 幅核心概念图 | 每卷 15–25 幅原创图（示意图、时间线、证据矩阵、数据重绘图） |
| 当前产物 | Handbook v0.2（PDF / EPUB / 网站） | 规划稿 + 第一卷第一章样章（PDF 样张） |

Handbook 的构建脚本（`scripts/build_book.py`、`build_pdf.py`、`build_site.py`）只读取 `content/zh-CN/`，不会把 `masterpiece/` 混入 Handbook；Masterpiece 单独构建。

## 2. 七卷结构

| 卷 | 卷名 | 核心问题 | 状态 |
|---|---|---|---|
| 卷一 | 细胞与分子：衰老如何发生 | 一个细胞怎样变老？哪些机制有因果证据？ | **试点卷**：十章初稿已完成（第一章为完整样章），可在线或 PDF 阅读 |
| 卷二 | 吃与不吃：饮食、代谢与长寿 | 热量限制、禁食、生酮、蛋白质和整体饮食模式各自证明了什么？ | **十章初稿已完成**，可在线阅读 |
| 卷三 | 药片、分子与前沿疗法 | 从雷帕霉素到重编程：哪些进入了人体试验，哪些还停在动物？ | **十章初稿已完成**，可在线阅读 |
| 卷四 | 身体的使用方式：运动、睡眠、心理与环境 | 证据最强的日常干预，如何从「知道」走到「做到」？ | **十章初稿已完成** |
| 卷五 | 一生的健康管理 | 如何按年龄、风险和功能状态设计筛查、慢病管理与照护？ | **十章初稿已完成** |
| 卷六 | 长寿的社会：财富、不平等与长寿村 | 钱、社会结构与地理环境怎样塑造寿命？ | **十章初稿已完成** |
| 卷七 | 研究工具、概念与数据 | 怎样读懂抗衰研究、查概念、追溯论文与数据？ | **六章初稿已完成（工具卷）** |
| 卷八 | 器官的一生：从心到脑的衰老地图 | 心脏、大脑、肺、肾、肝胰、肌肉骨骼、免疫、感官、生殖与多器官衰老如何发生？ | **十章初稿已完成** |
| 卷九 | 测量衰老：生物标志物、生物时钟与临床终点 | 如何测量衰老、验证标志物、设计临床试验？ | **八章初稿已完成** |
| 卷十 | 自然界的寿命实验：比较生物学与进化 | 不同物种为什么寿命差这么多？进化如何解释衰老？ | **八章初稿已完成** |

更完整的知识单元表（26 个知识单元示例）、Handbook ↔ Masterpiece 差异规范和试点卷说明见 [`docs/masterpiece-plan.md`](../docs/masterpiece-plan.md)。

## 3. 目录结构

```text
masterpiece/
├── README.md                              # 本文件：总览与版本区分
├── vol1-cell-senescence/                  # 第一卷：细胞与分子：衰老如何发生（10 章）
│   ├── README.md / TOC.md
│   ├── ch01-a-cell-retires.md … ch10-*.md
│   └── assets/fig-1-1-senescence-entry.png
├── vol2-diet-metabolism/                  # 第二卷：吃与不吃：饮食、代谢与长寿（10 章）
│   ├── README.md / TOC.md
│   ├── ch01-evidence-map-of-diet.md … ch10-making-it-work.md
│   └── assets/fig-2-1-diet-evidence-map.png
└── vol3-drugs-and-frontiers/              # 第三卷：药片、分子与前沿疗法（10 章）
    ├── README.md / TOC.md
    └── ch01-drugs-evidence-map.md … ch10-gene-therapy-ai-future.md
```

## 4. 样章 PDF

生成命令：

```bash
python scripts/make_masterpiece_figures.py
python scripts/build_masterpiece_pdf.py
```

输出（本地 `build/` 目录，不进入 Handbook 的 PDF）：

- `build/pdf/masterpiece/The-Science-of-Longevity-Masterpiece-Vol1-Ch01-Sample.pdf`

样章 PDF 使用独立封面与版式（A4，ctexbook，小章节级目录、页眉页脚、图注、证据边界框），用于在投入整卷写作前确认 Masterpiece 的阅读体验。样章不是最终出版稿，定稿前仍需要领域专家审读。

## 5. 第一卷样章内容

- 标题：**一个细胞的「退休」决定**
- 核心问题：细胞为什么会停止分裂？端粒、DNA 损伤、p53–p21 与 p16–Rb 通路如何共同决定「退休」？
- 结构：6 个小节 + 4 个「证据边界」框 + 本章结论 + 20 条核心文献 + 4 条延伸阅读
- 关键区分：复制性衰老 vs 压力诱导的早熟性衰老（SIPS）；衰老 vs 凋亡、静息、终末分化；标志物与 SASP 的局限与争议

后续步骤：完成第一章全文审读后，再扩展至第一卷 10 章（目录见 [`vol1-cell-senescence/README.md`](vol1-cell-senescence/README.md)）。
