# 长寿的科学：从衰老机制到抗衰实践

> English title: *The Science of Longevity: From Aging Mechanisms to Anti-Aging Practice*

一本关于衰老机制、抗衰老思路与长寿实践的科普书：既有学术味，也有科普味；每章附「本章要点」与「参考文献」。

## 现状

| 项目 | 状态 |
|------|------|
| 简体中文初稿（`zh-CN`） | **已完成**：导论 + 6 篇 52 章 + 结语 + 7 个附录，约 9 万汉字正文 |
| 英文翻译（`en`） | 计划中 |
| 其他语言 | 计划中 |
| 网站 | **已完成静态版**：四个入口——阅读全书 (`read/`)、长寿地图 (`bluezones.html`)、自律一周 (`map.html`)、知识图谱 (`knowledge.html`)；`scripts/deploy_pages.py` 可推送到 `gh-pages` |
| PDF 导出（`zh-CN`） | 已完成：193 页，`build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf`（若被阅读器占用，脚本输出 `...-new.pdf`） |
| EPUB 导出 | 计划中 |

## 全书结构

- **导论**：为什么现在要谈衰老；五个核心问题；证据分级约定（A–E）。
- **第一篇 衰老的机制**（1–12 章）：衰老的十二个标志及其背后的机制。
- **第二篇 抗衰老的常见思路**（13–29 章）：热量限制与间歇性禁食、生酮/低碳/蛋白质限制、药物、NAD+ 前体、senolytics、激素与抗衰针、补充剂、运动、睡眠、冷热光氧、饮食模式、皮肤、肠道菌群、前沿科技、如何识别骗局。
- **第三篇 如何长寿**（30–38 章）：健康寿命优先，以及运动、饮食、睡眠、心理、体检筛查、慢病管理与安全等具体处方。
- **第四篇 不同年龄层的策略**（39–44 章）：20–35、35–50、50–65、65–80、80+ 及行动清单。
- **第五篇 富人与普通人**（45–48 章）：富人的抗衰实践、金钱能买与不能买的东西、普通人的优先级、健康不平等。
- **第六篇 全球长寿村**（49–52 章）：五大「蓝区」、共同特征、解释与争议、能否复制。
- **结语 + 附录 A–G**：健康寿命自评表、分年龄段筛查参考、抗衰补剂与疗法证据速查表、参考文献与延伸阅读、自律的一周（含杭州四季案例）、研究论文专题（按主题与年份）、难懂概念与术语解释。

完整目录见 [content/zh-CN/README.md](content/zh-CN/README.md)。

## 目录规划

```text
.
├── README.md                  # 英文项目说明
├── README.zh-CN.md            # 中文项目说明（本文件）
├── book.yaml                  # 书籍元数据与多语言状态
├── content/
│   ├── zh-CN/                 # 简体中文内容（初稿已完成）
│   │   ├── README.md          # 中文目录（带链接）
│   │   ├── 00-introduction.md
│   │   ├── part1-aging-mechanisms/
│   │   ├── part2-anti-aging-approaches/
│   │   ├── part3-how-to-live-longer/
│   │   ├── part4-age-specific-strategies/
│   │   ├── part5-wealth-and-longevity/
│   │   ├── part6-blue-zones/
│   │   ├── 90-conclusion.md
│   │   └── appendices/
│   └── en/                    # 英文翻译（计划中，结构镜像 zh-CN）
├── scripts/
│   ├── build_book.py          # 合并单语言全书为 build/<lang>/full-book.md
│   ├── build_pdf.py           # 生成中文 PDF（XeLaTeX + ctex）
│   ├── build_site.py          # 生成网站静态阅读页 website/read/*.html
│   ├── deploy_pages.py        # 把 website/ 推送到 gh-pages 分支
│   └── check_content.py       # 校验章节数量、命名与必备小节
├── assets/                    # 封面、图片、字体
├── docs/                      # 架构、翻译规范、路线图
│   └── ci/validate.yml.example # CI 校验模板
└── website/                   # 网站规划与后续站点源码
```

## 构建与校验

```bash
python scripts/build_book.py      # 合并为 build/zh-CN/full-book.md
python scripts/build_pdf.py       # 生成 build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf（需 XeLaTeX + ctex）
python scripts/build_knowledge.py  # 生成 knowledge.json 与附录 F/G
python scripts/build_site.py      # 生成 website/read/*.html 静态阅读页（需 markdown-it-py）
python -m http.server 8000 --directory website   # 本地预览网站
python scripts/deploy_pages.py    # 推送 website/ 到 gh-pages 分支
python scripts/check_content.py   # 检查结构
```

## 写作约定

1. 每章按「引入 → 机制/证据 → 争议 → 对读者的意义」展开，章末附 `## 本章要点` 与 `## 参考文献`。
2. 正文采用「作者—年份」夹注；参考文献逐条列出，尽量核实。
3. 明确区分人体随机对照试验、观察性研究、动物实验和机制推测，并注明证据等级。
4. 本书为科普读物，不构成医疗建议。

## 后续

- 英文版与其他语言版本：镜像 `content/zh-CN/` 的文件路径与章节编号。
- 网站：见 [website/README.md](website/README.md) 与 [docs/architecture.md](docs/architecture.md)。
- 路线图：见 [docs/roadmap.md](docs/roadmap.md)。

## 赞助

本书与网站免费开放。如果它对你有帮助，欢迎通过微信支付或支付宝扫码支持作者，用于后续的多语言翻译、网站维护与内容更新。赞助不附带任何权益承诺，也不影响内容的独立性与证据标准。谢谢！

| 微信支付 | 支付宝 |
| :---: | :---: |
| <img src="website/assets/sponsor/weixin_pay.jpg" alt="微信支付" width="200"> | <img src="website/assets/sponsor/alipay.jpg" alt="支付宝" width="200"> |

## 许可

待定；在选定许可证之前，保留所有权利。
