# 第4章 数据与方法：证据分级、引用规范与审计

> 一本关于证据的书，自己也要接受证据标准的检验：参考文献是否可核对？引用是否准确？每个结论的证据等级是否说清楚？

## 7.1 证据分级

Handbook 导论和附录 C 采用 A–E 证据等级：

- **A**：人体随机对照试验（RCT）及其系统综述/荟萃分析；
- **B**：人体观察性研究（队列、病例对照）；
- **C**：动物实验；
- **D**：机制研究、细胞或体外实验、理论推断；
- **E**：个案、经验之谈或传统说法；
- **—**：尚无人体抗衰（寿命/健康寿命）证据。

等级只表示「主要证据层级」，不代表效果大小；A 级也不等于适合每个人。写作中应避免把 C 级说成「对人体有效」，也不要把「没有证据」写成「证明无效」。

## 7.2 引用规范

- 正文采用「作者—年份」夹注，如（López-Otín et al., 2023）；
- 参考文献采用近 APA 格式，按第一作者字母排序；
- 每条参考文献尽量附 DOI，便于核对；
- 未被正文直接引用的条目作为「延伸阅读」保留；
- 新增文献需通过 Crossref、PubMed 或出版社页面核对，避免编造。

## 7.3 自动化审计

为了保证 52 章 Handbook 和 Masterpiece 草稿的一致性，项目使用了若干脚本：

- `check_content.py`：检查章节数量、必需小节、文件结构；
- `audit_handbook.py`：检查每章汉字数、小节、参考文献、正文引用匹配、重复文献和模板完整性；
- `normalize_refs.py`：按第一作者字母排序参考文献；
- `add_dois.py`：通过 Crossref 查询为参考文献补充 DOI，并记录匹配结果；
- `build_masterpiece_site.py`：从 Markdown 自动生成 Masterpiece 网站页面，保证正文与网站一致。

审计结果保存在 `docs/handbook-audit.md/json`，DOI 匹配日志在 `docs/doi-enrichment-log.txt`。

## 7.4 局限

自动审计可以检查格式和引用匹配，但不能证明每个结论都正确。事实核查仍需要人工阅读、专家审读和持续更新。本书的 Masterpiece 卷目前为初稿，仍需领域专家审读；Handbook 也欢迎读者指出错误。

> **证据边界｜自动化审计的边界**
> 脚本可以检查「引用是否存在」「正文引用与参考文献是否匹配」「结构是否完整」，但不能判断研究质量、因果推断是否合理或结论是否夸大。技术审计不能替代学术审稿。

## 本章结论：让书本身可核对

证据分级、统一引用格式、DOI 核对和自动化审计，使本书的结论尽可能可追溯、可核对。但工具只能帮助发现格式和匹配问题，事实与解释的正确性仍需人工和专家审读。

## 本章参考文献

- Button, K. S., Ioannidis, J. P. A., Mokrysz, C., et al. (2013). Power failure: Why small sample size undermines the reliability of neuroscience. *Nature Reviews Neuroscience*, 14(5), 365–376. https://doi.org/10.1038/nrn3475
- Ioannidis, J. P. A. (2005). Why most published research findings are false. *PLoS Medicine*, 2(8), e124. https://doi.org/10.1371/journal.pmed.0020124
- Moqri, M., Herzog, C., Poganik, J. R., et al. (2023). Biomarkers of aging for the identification and evaluation of longevity interventions. *Cell*, 186(18), 3758–3775. https://doi.org/10.1016/j.cell.2023.08.003
