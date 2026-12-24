# 路线图（Roadmap）

> 当前版本：**Handbook v0.2（精修版）**，2026-12-20。版本变化见 [CHANGELOG.md](../CHANGELOG.md)。

## 已完成（截至 Handbook v0.2）

- [x] 中文版结构：序 + 导论 + 6 篇 52 章 + 结语 + 8 个附录（A–H），约 12 万汉字。
- [x] 导论新增「如何使用这本手册」；附录 D「自律的一周」含年龄、季节调整与杭州案例。
- [x] 统一章末体例：每章含「本章要点」「常见误区」「行动清单」「参考文献与延伸阅读」。
- [x] 扩充 19 个偏短章节，平均每章汉字数由约 1465 提升至约 1940。
- [x] 参考文献按第一作者排序；253 条文献经 Crossref 核对补充 DOI。
- [x] 12 幅核心概念图（`assets/images/fig-*.png`，由 `scripts/make_figures.py` 生成）。
- [x] 仓库结构：`content/<lang>/` 多语言目录、`scripts/`、`docs/`、`assets/`、`website/`；章节使用英文 slug 路径。
- [x] 元数据与版本：`book.yaml`、`CHANGELOG.md`、`CITATION.cff`、`docs/handbook-style-guide.md`。
- [x] 构建脚本：`build_book.py`、`check_content.py`、`build_pdf.py`、`build_site.py`、`build_search.py`、`build_epub.py`、`build_plan.py`、`audit_handbook.py`。
- [x] 静态网站：双版本入口（Handbook / Masterpiece）、`read/` 全书阅读、`masterpiece/` 第一卷在线阅读（10 章，Python 自动生成）、全文搜索、长寿地图、自律一周、知识图谱、一生、写作计划；GitHub Pages 已上线：https://liuweinan0575.github.io/the-science-of-longevity/
- [x] 网站支持 PDF / EPUB 下载与「Handbook v0.2」版本标识；移动端导航优化。
- [x] PDF：266 页（XeLaTeX + ctexbook），含版权与版本页、小节级目录、插图；0 错误、0 overfull、0 缺字。
- [x] EPUB 3：`build/epub/The-Science-of-Longevity-zh-CN.epub`（63 个文档）。
- [x] 网站知识库：附录 E（12 主题、81 篇论文）、附录 F（71 个概念）、附录 G（一生），章节页自动链接难点概念。

## 下一步（P2：接近 Masterpiece）

- [x] 建立 Masterpiece「知识单元表」：概念 → 对应章节 → 关键论文 → 图表 → 扩写方向 → 分卷（`docs/masterpiece-plan.md`，26 个知识单元示例）。
- [x] 确定 Masterpiece 的定位、读者、卷册结构与发布形式（建议 7 卷，见 `docs/masterpiece-plan.md`）。
- [x] 试点卷《细胞衰老：从「僵尸细胞」到 Senolytics》完成 10 章初稿（约 3 万汉字；第一章为 6,000 字样章，PDF 样张 13 页），目录与正文在 `masterpiece/vol1-cell-senescence/`。
- [x] 第二卷《吃与不吃：饮食、代谢与长寿》完成 10 章初稿（约 2.2 万汉字，含图 1-1 饮食证据地图），正文在 `masterpiece/vol2-diet-metabolism/`，网站已自动生成。
- [x] 第三卷《药片、分子与前沿疗法》完成 10 章初稿（约 1.6 万汉字），正文在 `masterpiece/vol3-drugs-and-frontiers/`，网站已自动生成。
- [x] 制定 Handbook 与 Masterpiece 的差异规范（深度、叙事、证据、图表、审校、版式；见 `docs/masterpiece-plan.md` 第 1 节）。
- [ ] 建立共享资料库、引用库与知识图谱，实现 Handbook ↔ Masterpiece 双向关联。

## 中期

- [ ] 英文版翻译：先序言 + 导论 + 第一篇，再逐步推进其余章节。
- [ ] 其他语言版本（按需求逐个增加）。
- [ ] 网站多语言切换与翻译状态展示。
- [ ] 补充表题与图目录（PDF 的图表索引）；视需要增加交互式图表。
- [ ] 根据专家审读和读者反馈继续修订 Handbook v0.3。

## 长期

- [ ] 定期更新研究进展（特别是抗衰老临床试验与监管变化）。
- [ ] 接受公开反馈，维护勘误表与版本日志。
- [ ] 确定正文与代码的开放许可协议（当前：保留所有权利，待作者决定）。
