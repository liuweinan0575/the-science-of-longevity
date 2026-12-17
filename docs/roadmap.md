# 路线图（Roadmap）

## 已完成

- [x] 完成中文初稿：导论 + 6 篇 52 章 + 结语 + 5 个附录，约 8.2 万汉字正文。
- [x] 新增附录 E「自律的一周」（含年龄、季节调整与杭州案例）。
- [x] 网站原型 v0.1：首页 + 互动世界地图/地球（14 个地区，含杭州四季案例与地区建议卡）。
- [x] 建立仓库结构：`content/<lang>/` 多语言目录、`scripts/`、`docs/`、`assets/`、`website/`。
- [x] 章节文件改为稳定的英文 slug 路径，并按篇分目录。
- [x] 建立 `book.yaml` 元数据与 `README.md` / `README.zh-CN.md`。
- [x] 建立 `build_book.py`（合并全书）与 `check_content.py`（结构校验）。
- [x] 建立 GitHub 仓库：`liuweinan0575/the-science-of-longevity`。
- [x] 中文版 PDF 初版编译（XeLaTeX + ctexbook，201 页，脚本 `scripts/build_pdf.py`）。
- [x] 静态网站完成：`website/` 首页 + `read/` 全书阅读页（59 页 + 目录 + 单页全文）+ 互动世界地图/地球；`scripts/build_site.py` + `scripts/deploy_pages.py`。
- [x] 新增附录 F「研究论文专题」（12 主题、81 篇论文）与附录 G「难懂概念与术语解释」（71 个概念）。
- [x] 网站知识图谱页 `website/knowledge.html`：概念点线图 + 按年份展开论文 + 章节页「本章难点概念」链接。

## 近期

- [ ] 通读校对中文初稿（事实、引用、错别字、格式统一）。
- [ ] 选取许可证（如 CC BY-NC-SA 4.0 用于正文，MIT 用于脚本）。
- [ ] 制作封面与基础插图（`assets/cover/`、`assets/images/`）。
- [x] 启用 GitHub Pages：仓库已设为公开，`gh-pages` 分支已部署，线上地址 https://liuweinan0575.github.io/the-science-of-longevity/
- [ ] 网站全文搜索、更多地区数据、语言切换。

## 中期

- [ ] 英文版翻译：先导论 + 第一篇，再逐步推进全部 52 章。
- [ ] 其他语言版本（按需求逐个增加）。
- [ ] 网站多语言切换与翻译状态展示。
- [ ] 电子书导出：HTML / PDF / EPUB。
- [ ] 章节内图片、表格和交互元素完善。

## 长期

- [ ] 公开仓库与网站，接受读者反馈。
- [ ] 定期更新研究进展（特别是抗衰临床试验与监管变化）。
- [ ] 建立版本号与 changelog 机制。
