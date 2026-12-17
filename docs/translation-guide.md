# 翻译规范与术语表

## 1. 基本原则

1. **路径镜像**：`content/en/`、未来的 `content/<lang>/` 与 `content/zh-CN/` 的文件路径、文件名、章号完全一致。翻译只改文件内容，不改路径。
2. **逐章翻译**：一章一个文件，便于进度追踪与校对；不要新建合并文件。
3. **结构一致**：保留 H1 标题、各小节层级和 `## 本章要点` / `## 参考文献` 的结构。英文版使用 `## Key Points` / `## References`。
4. **引用不译**：正文的「作者—年份」夹注和文末参考文献保持原文（英文文献标题不翻译）；中文文献条目可保留中文并附英译。
5. **证据等级一致**：A–E 的含义与导论一致；术语使用术语表。
6. **语气**：英文版保持「通俗 + 严谨」的风格，避免营销化表达和 AI 腔。

## 2. 章节标题格式

中文：

```text
# 第 14 章 热量限制与间歇性禁食：最古老的「长寿药」
```

英文：

```text
# Chapter 14 Caloric Restriction and Intermittent Fasting: The Oldest "Longevity Drug"
```

文件名始终保持英文 slug（如 `14-caloric-restriction-and-intermittent-fasting.md`）。

## 3. 核心术语表

| 中文 | English | 备注 |
|---|---|---|
| 衰老 | aging / ageing | 正文可统一用 aging；参考文献按原刊 |
| 抗衰老（名词/形容词） | anti-aging | |
| 寿命 | lifespan | |
| 健康寿命 | healthspan | |
| 衰老标志 | hallmarks of aging | |
| 基因组不稳定 | genomic instability | |
| 端粒 / 端粒酶 | telomere / telomerase | |
| 表观遗传 | epigenetics | |
| 表观遗传时钟 / 生物时钟 | epigenetic clock / biological clock | |
| 蛋白质稳态 | proteostasis | |
| 自噬 | autophagy | |
| 线粒体 | mitochondrion (pl. mitochondria) | |
| 线粒体自噬 | mitophagy | |
| 营养感应 | nutrient sensing | |
| 细胞衰老 | cellular senescence | |
| 衰老细胞 | senescent cell | |
| 衰老相关分泌表型 | senescence-associated secretory phenotype (SASP) | |
| 炎症性衰老 | inflammaging | |
| 慢性低度炎症 | chronic low-grade inflammation | |
| 干细胞耗竭 | stem cell exhaustion | |
| 肠道菌群 | gut microbiota / gut microbiome | 指生态系统时用 microbiome |
| 菌群失调 | dysbiosis | |
| 热量限制 | caloric restriction (CR) | |
| 间歇性禁食 | intermittent fasting (IF) | |
| 限时进食 | time-restricted eating (TRE) | |
| 轻断食（5:2） | 5:2 intermittent fasting | |
| 禁食模拟饮食 | fasting-mimicking diet (FMD) | |
| 生酮饮食 | ketogenic diet | |
| 雷帕霉素 | rapamycin | |
| 二甲双胍 | metformin | |
| 衰老细胞清除剂 | senolytics | |
| 雷帕霉素靶蛋白 | mechanistic target of rapamycin (mTOR) | |
| 抗氧化剂 | antioxidant | |
| 补充剂 | supplement | |
| 随机对照试验 | randomized controlled trial (RCT) | |
| 观察性研究 | observational study | |
| 证据等级 | evidence level | |
| 蓝区 | Blue Zones | |
| 长寿村 | longevity village / longevity hotspot | |
| 衰弱 | frailty | |
| 肌少症 | sarcopenia | |
| 骨质疏松 | osteoporosis | |
| 疫苗 | vaccine | |
| 筛查 | screening | |

（随翻译推进补充新术语。）

## 4. 翻译流程

1. 从 `content/zh-CN/` 复制一章到 `content/en/` 的同名路径。
2. 翻译标题与正文；保留引用、参考文献、章节结构。
3. 对照 `scripts/check_content.py` 检查 `## Key Points` / `## References` 是否存在。
4. 在 PR / commit 信息中注明章节号与语言。
5. 建议先完成导论 + 第一篇，确定术语与语气后再推进其余部分。

## 5. 翻译进度记录

可在 `docs/translation-status.md` 中维护（可后续用脚本生成）：每章一行，列 `章节 | zh-CN | en | 其他语言`，状态用 `done` / `in progress` / `todo`。

## 6. 其他语言

新增语言时：

- 在 `book.yaml` 的 `languages` 下增加条目；
- 新建 `content/<lang>/`，镜像 `zh-CN` 结构；
- 在 `scripts/check_content.py` 的 `LANGUAGE_SECTIONS` 中增加该语言的必备小节标题（如日文 `## 本章のポイント`、`## 参考文献`）。
