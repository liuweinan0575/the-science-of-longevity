# The Science of Longevity

**From Aging Mechanisms to Anti-Aging Practice**

An evidence-based popular-science book about why we age, which anti-aging methods are supported by evidence, and how to live longer and healthier.

> 中文书名：《长寿的科学：从衰老机制到抗衰实践》
> 中文版说明见 [README.zh-CN.md](README.zh-CN.md)

## Status

| Item | Status |
|------|--------|
| Chinese draft (`zh-CN`) | **Complete** — preface + introduction + 6 parts / 52 chapters + conclusion + 8 appendices (~90,000 Chinese characters) |
| English translation (`en`) | Planned |
| Other languages | Planned |
| Website | **Built (static)** — four entries: 阅读全书 (`read/`), 长寿地图 (`bluezones.html`), 自律一周 (`map.html`), 知识图谱 (`knowledge.html`); live at https://liuweinan0575.github.io/the-science-of-longevity/ |
| PDF export (`zh-CN`) | Done — 206 pages (`build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf`; if locked by a viewer, the script writes `...-new.pdf`) |
| EPUB export | Planned |

## About the book

The book is organized around five questions:

1. **Why do we age?** — Part I: the hallmarks of aging, from DNA damage and telomeres to mitochondria, cellular senescence, inflammation, stem cells, the gut microbiome and the brain.
2. **Which anti-aging methods have evidence?** — Part II: caloric restriction and intermittent fasting, keto and protein restriction, rapamycin, metformin, NAD+ precursors, senolytics, hormones, supplements, exercise, sleep, cold/heat/light/oxygen therapies, dietary patterns, skin aging, the gut microbiome and frontier technologies.
3. **How can we live longer and healthier?** — Part III: healthspan first, modifiable risk factors, prescriptions for exercise, diet, sleep, psychology and social connection, screening and vaccines, chronic-disease management and social conditions.
4. **What matters at different ages?** — Part IV: 20–35, 35–50, 50–65, 65–80 and 80+.
5. **What can we learn from the rich, ordinary people and Blue Zones?** — Parts V–VI: inequality in longevity, what money can and cannot buy, and the world's longevity villages.

Every chapter ends with **Key Points** and **References**. Evidence levels (A–E) are used throughout. The book is written for general readers and **does not constitute medical advice**.

## Repository structure

```text
.
├── README.md                  # English overview (this file)
├── README.zh-CN.md            # Chinese overview
├── book.yaml                  # Book metadata and language status
├── content/
│   ├── zh-CN/                 # Simplified Chinese content (complete draft)
│   │   ├── README.md          # Chinese table of contents with links
│   │   ├── 00-introduction.md
│   │   ├── part1-aging-mechanisms/
│   │   ├── part2-anti-aging-approaches/
│   │   ├── part3-how-to-live-longer/
│   │   ├── part4-age-specific-strategies/
│   │   ├── part5-wealth-and-longevity/
│   │   ├── part6-blue-zones/
│   │   ├── 90-conclusion.md
│   │   └── appendices/
│   └── en/                    # English translation (planned, mirrors zh-CN)
├── scripts/
│   ├── build_book.py          # Merge a language into build/<lang>/full-book.md
│   ├── build_pdf.py           # Build the Chinese PDF via XeLaTeX
│   ├── build_site.py          # Generate static HTML pages under website/read/
│   ├── deploy_pages.py        # Push website/ to the gh-pages branch
│   └── check_content.py       # Validate chapter structure and numbering
├── assets/                    # Covers, images, fonts
├── docs/                      # Architecture, translation guide, roadmap
│   └── ci/validate.yml.example # CI workflow template
└── website/                   # Website plan and future site source
```

## Languages

| Language | Status | Path |
|----------|--------|------|
| 简体中文 (`zh-CN`) | Complete draft | [`content/zh-CN/`](content/zh-CN/) |
| English (`en`) | Planned | [`content/en/`](content/en/) |
| Other languages | Planned | `content/<lang>/` |

All translations mirror the same file paths and chapter numbering, so the website and build scripts can work across languages without special cases. See [docs/translation-guide.md](docs/translation-guide.md).

## Build

```bash
# Merge the Chinese chapters into one Markdown file
python scripts/build_book.py           # -> build/zh-CN/full-book.md

# Build the Chinese PDF (requires XeLaTeX with ctex)
python scripts/build_pdf.py            # -> build/pdf/zh-CN/The-Science-of-Longevity-zh-CN.pdf

# Regenerate the knowledge base JSON + Appendices F/G
python scripts/build_life.py          # -> website/data/life.json + Appendix H
python scripts/build_knowledge.py

# Generate the static website's book pages (requires markdown-it-py)
python scripts/build_site.py           # -> website/read/*.html

# Wrap JSON data as JS globals (so map/knowledge pages work offline) and sync plan/Todolist
python scripts/build_site_data.py
python scripts/build_plan.py

# Preview the static site
python -m http.server 8000 --directory website

# Publish website/ to the gh-pages branch (after enabling Pages on GitHub)
python scripts/deploy_pages.py

# Validate chapter count and required sections
python scripts/check_content.py
```

<!-- TODOLIST:START -->
## Todolist / 写作计划

> 与网站「写作计划」页面（`website/plan.html`）同步。
> 流程：中文初稿 ✅ → 逐章精修 ⬜ → 中译英（zh → en）⬜。

- [x] 中文初稿完成：52 章 + 8 个附录
- [ ] 逐章精修：0 / 52 章
- [ ] 附录精修：0 / 8 篇
- [ ] 中译英（zh → en）：0 / 52 章（全部精修完成后开始）

| 章节 | 精修 | 中译英 |
|---|---|---|
| 第1章 认识衰老：从「变老」到衰老科学 | ⬜ 待办 | ⬜ 待办 |
| 第2章 衰老的十二个标志：一张全景图 | ⬜ 待办 | ⬜ 待办 |
| 第3章 基因组不稳定与端粒磨损 | ⬜ 待办 | ⬜ 待办 |
| 第4章 表观遗传改变与「生物时钟」 | ⬜ 待办 | ⬜ 待办 |
| 第5章 蛋白质稳态与自噬：细胞的质量管控系统 | ⬜ 待办 | ⬜ 待办 |
| 第6章 线粒体功能障碍：能量工厂的磨损 | ⬜ 待办 | ⬜ 待办 |
| 第7章 营养感应失调：mTOR、AMPK、Sirtuins 与胰岛素/IGF-1 | ⬜ 待办 | ⬜ 待办 |
| 第8章 细胞衰老与慢性炎症：「僵尸细胞」与炎症性衰老 | ⬜ 待办 | ⬜ 待办 |
| 第9章 干细胞耗竭与组织修复能力下降 | ⬜ 待办 | ⬜ 待办 |
| 第10章 肠道菌群失调：新上榜的衰老标志 | ⬜ 待办 | ⬜ 待办 |
| 第11章 大脑如何变老：认知、睡眠与脑内清理 | ⬜ 待办 | ⬜ 待办 |
| 第12章 为什么我们都会老：进化、基因与偶然 | ⬜ 待办 | ⬜ 待办 |
| 第13章 抗衰观念史：从长生不老药到循证抗衰 | ⬜ 待办 | ⬜ 待办 |
| 第14章 热量限制与间歇性禁食：最古老的「长寿药」 | ⬜ 待办 | ⬜ 待办 |
| 第15章 生酮、低碳与蛋白质限制：其他饮食干预 | ⬜ 待办 | ⬜ 待办 |
| 第16章 药物干预：雷帕霉素、二甲双胍与「老药新用」 | ⬜ 待办 | ⬜ 待办 |
| 第17章 NAD+ 与 NMN、NR：证据到了哪一步 | ⬜ 待办 | ⬜ 待办 |
| 第18章 清除衰老细胞：Senolytics 的现状与前景 | ⬜ 待办 | ⬜ 待办 |
| 第19章 激素、肽类与「抗衰针」：生长激素、IGF-1、胸腺肽及其他 | ⬜ 待办 | ⬜ 待办 |
| 第20章 补充剂逐个评：白藜芦醇、亚精胺、AKG、姜黄素、胶原蛋白、维生素 D、Omega-3…… | ⬜ 待办 | ⬜ 待办 |
| 第21章 运动：证据最强的抗衰干预 | ⬜ 待办 | ⬜ 待办 |
| 第22章 冷、热、光、氧：物理疗法抗衰的证据 | ⬜ 待办 | ⬜ 待办 |
| 第23章 睡眠与昼夜节律：被低估的长寿因素 | ⬜ 待办 | ⬜ 待办 |
| 第24章 心理、社交与目的感 | ⬜ 待办 | ⬜ 待办 |
| 第25章 饮食模式：地中海、DASH、MIND 与常见误区 | ⬜ 待办 | ⬜ 待办 |
| 第26章 环境暴露与皮肤抗衰老 | ⬜ 待办 | ⬜ 待办 |
| 第27章 肠道菌群干预：益生菌、益生元与粪菌移植 | ⬜ 待办 | ⬜ 待办 |
| 第28章 前沿科技：表观遗传重编程、年轻血液、干细胞与基因治疗 | ⬜ 待办 | ⬜ 待办 |
| 第29章 如何读懂抗衰老研究与识别骗局 | ⬜ 待办 | ⬜ 待办 |
| 第30章 长寿的第一原则：健康寿命优先 | ⬜ 待办 | ⬜ 待办 |
| 第31章 影响寿命的可改变因素：流行病学告诉我们什么 | ⬜ 待办 | ⬜ 待办 |
| 第32章 运动处方：每周该怎么练 | ⬜ 待办 | ⬜ 待办 |
| 第33章 饮食处方：吃什么、吃多少 | ⬜ 待办 | ⬜ 待办 |
| 第34章 睡眠处方：时长、规律与质量 | ⬜ 待办 | ⬜ 待办 |
| 第35章 心理与社交处方：孤独、压力与目的感 | ⬜ 待办 | ⬜ 待办 |
| 第36章 体检、筛查与疫苗清单 | ⬜ 待办 | ⬜ 待办 |
| 第37章 慢病管理与安全：血压、血糖、血脂、体重与防跌倒 | ⬜ 待办 | ⬜ 待办 |
| 第38章 长寿的社会条件：医疗、教育与公共卫生 | ⬜ 待办 | ⬜ 待办 |
| 第39章 20–35 岁：储备期——把身体的「本金」存够 | ⬜ 待办 | ⬜ 待办 |
| 第40章 35–50 岁：转折期——代谢开始「报警」 | ⬜ 待办 | ⬜ 待办 |
| 第41章 50–65 岁：管理期——筛查前移与慢病防控 | ⬜ 待办 | ⬜ 待办 |
| 第42章 65–80 岁：维护期——肌肉、骨骼、认知与社交 | ⬜ 待办 | ⬜ 待办 |
| 第43章 80 岁以上：衰弱期——独立生活、防跌倒与照护 | ⬜ 待办 | ⬜ 待办 |
| 第44章 一张表看懂：各年龄段行动清单 | ⬜ 待办 | ⬜ 待办 |
| 第45章 富人如何抗衰老：顶级医疗、生物黑客与长寿产业 | ⬜ 待办 | ⬜ 待办 |
| 第46章 钱能买到什么，买不到什么 | ⬜ 待办 | ⬜ 待办 |
| 第47章 普通人如何抗衰老：低成本、高回报的优先级 | ⬜ 待办 | ⬜ 待办 |
| 第48章 健康不平等：为什么贫富寿命差在拉大 | ⬜ 待办 | ⬜ 待办 |
| 第49章 长寿村地图：五大「蓝区」与其他高寿地区 | ⬜ 待办 | ⬜ 待办 |
| 第50章 长寿村的共同特征 | ⬜ 待办 | ⬜ 待办 |
| 第51章 为什么长寿：解释与争议 | ⬜ 待办 | ⬜ 待办 |
| 第52章 我们能「复制」长寿村吗 | ⬜ 待办 | ⬜ 待办 |
| 附录 A 健康寿命自我评估表 | ⬜ 待办 | ⬜ 待办 |
| 附录 B 分年龄段体检与筛查参考 | ⬜ 待办 | ⬜ 待办 |
| 附录 C 常见抗衰补剂与疗法证据速查表 | ⬜ 待办 | ⬜ 待办 |
| 附录 D 主要参考文献与延伸阅读 | ⬜ 待办 | ⬜ 待办 |
| 附录 E 自律的一周：日常安排、年龄与季节调整及杭州案例 | ⬜ 待办 | ⬜ 待办 |
| 附录 F 研究论文专题：各主题的关键论文与最新进展 | ⬜ 待办 | ⬜ 待办 |
| 附录 G 难懂概念与术语解释 | ⬜ 待办 | ⬜ 待办 |
| 附录 H 一生：从细胞到人 | ⬜ 待办 | ⬜ 待办 |
<!-- TODOLIST:END -->

## Roadmap

See [docs/roadmap.md](docs/roadmap.md), [docs/architecture.md](docs/architecture.md) and [website/README.md](website/README.md).

## Sponsor / 赞助

This book and its website are free and open. If they are useful to you, you are welcome to support the ongoing work — multilingual translations, website maintenance, and content updates — via WeChat Pay or Alipay. Sponsorship comes with no promise of benefits and does not affect the independence of the content or its evidence standards. Thank you!

| 微信支付 | 支付宝 |
| :---: | :---: |
| <img src="website/assets/sponsor/weixin_pay.jpg" alt="微信支付" width="200"> | <img src="website/assets/sponsor/alipay.jpg" alt="支付宝" width="200"> |

## License

TBD. Until a license is selected, all rights reserved.
