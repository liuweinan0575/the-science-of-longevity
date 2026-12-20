# 第7章 Senolytics 的发现

> 衰老细胞和癌细胞有一个相似之处：它们都只想要「活着」，但自己已经不再适合继续存在。科学家的想法是，找到它们依赖的生存通路，然后把这条路抽掉。

如果在小鼠中清除 p16 阳性细胞可以改善健康寿命，那么能不能不用转基因，而是用药物做到同样的事？这是 2010 年代细胞衰老领域最直接、也最有挑战性的问题。答案的一部分，来自一种被称为「senolytics」的药物类别。它们的名字由「seno-」（衰老）和「-lytic」（溶解、破坏）组合而成，意思是「选择性地让衰老细胞死亡」。

与之前所有「抗衰老补剂」不同，senolytics 不是靠抗氧化、补充营养或「激活长寿基因」来讲述故事，而是基于一个具体的机制假说：衰老细胞为了长期存活，依赖某些抗凋亡通路；只要抑制这些通路，就能让衰老细胞选择性凋亡，而不伤害正常细胞。这个假说是否成立、在哪些条件下成立，是本章要讲清楚的问题。

## 7.1 找到「阿喀琉斯之踵」

2015 年，梅奥诊所柯克莱恩（James Kirkland）团队（第一作者 Zhu 等）在《衰老细胞》（Aging Cell）上发表了一篇关键论文，标题很形象：「衰老细胞的阿喀琉斯之踵：从转录组到 senolytic 药物」（Zhu et al., 2015）。

他们的思路是：先比较衰老细胞与正常增殖细胞的基因表达，找出衰老细胞中上调的「生存通路」；然后用小分子抑制剂或 siRNA 逐一抑制这些通路，看哪些处理能让衰老细胞死亡、而正常细胞不受影响。结果发现，衰老细胞普遍上调抗凋亡蛋白 BCL-2 家族成员、PI3K/AKT 通路、p53 相关通路、HSP90 等；抑制这些通路中的某些节点，可以诱导衰老细胞凋亡。研究者把这类能够选择性杀伤衰老细胞的药物称为 senolytics，把衰老细胞依赖的生存通路网络称为「衰老细胞抗凋亡通路」（senescent cell anti-apoptotic pathways, SCAPs）。

这个思路听起来简单，但做起来很难：正常细胞和衰老细胞的差别不是「有」和「没有」某个蛋白，而是表达水平、依赖程度和信号网络的差异。一个药物能否成为 senolytic，取决于它能否在杀死衰老细胞的剂量下，对正常细胞足够安全；也取决于不同组织、不同诱导方式的衰老细胞是否依赖同一条通路。

> **证据边界｜SCAP 网络与选择性**
> 「衰老细胞依赖特定抗凋亡通路」是体外和部分动物实验支持的概念，但不同衰老细胞依赖的通路并不相同。没有一种 senolytic 能杀死所有类型的衰老细胞，也没有一种在人体中已被证明能安全、有效地清除全身衰老细胞。

## 7.2 达沙替尼 + 槲皮素：第一个被广泛研究的组合

在 Zhu 等人的筛选中，两个已有药物的组合脱颖而出：**达沙替尼（dasatinib）** 和 **槲皮素（quercetin）**，简称 D+Q。

达沙替尼是一种多靶点酪氨酸激酶抑制剂，已被批准用于治疗慢性髓系白血病（CML）；槲皮素是一种天然存在的黄酮类化合物，存在于洋葱、苹果、茶叶等食物中，作为补充剂销售，但作为药物并未被批准用于抗衰老。Zhu 等人的研究发现，达沙替尼对某些衰老细胞（如衰老的前脂肪细胞）有效，槲皮素对另一些（如衰老的内皮细胞）有效；两者联合使用可以覆盖更广的衰老细胞类型。

2018 年，Ming Xu 等人在《自然·医学》上报告，给老年小鼠间歇性（每两周一次，连续数天）使用 D+Q，可以减少多种组织中的衰老细胞，改善身体功能，并在部分实验中延长寿命（Xu et al., 2018）。他们的结果还提示，senolytics 不需要持续给药：因为衰老细胞是长期存活的，间歇性地「打击」它们的生存通路，可能足以让一部分衰老细胞死亡，同时给正常组织修复的时间。这种给药策略后来被称为「hit-and-run」（打了就跑）。

D+Q 之所以成为研究最广泛的组合，有几个原因：两个药物都已有较长时间的人体使用经验（达沙替尼是处方药，槲皮素是常见膳食补充剂）；在动物实验中显示出多种组织的效果；2019 年，希克森（Larissa Hickson）等人在糖尿病肾病患者中进行了开放标签的小规模试验，报告 D+Q 治疗后患者脂肪组织和皮肤中的衰老细胞标志物减少，且总体耐受性尚可（Hickson et al., 2019）。但这项研究样本量很小、缺乏对照组，不能证明 D+Q 能治疗糖尿病肾病或延缓衰老。

> **证据边界｜D+Q 的人体证据**
> D+Q 的人体研究目前主要是个案、开放标签或小样本试验，缺少大规模随机双盲对照，也没有「延缓衰老」「延长寿命」的临床终点。达沙替尼有明确的副作用（如血小板减少、感染、出血风险等），不能因为它在体外能杀死衰老细胞，就把它当作健康人可用的「抗衰老药」。

## 7.3 Navitoclax 与 BCL-2 家族抑制剂

另一类 senolytics 瞄准的是 BCL-2 家族的抗凋亡蛋白。BAX/BAK 介导的线粒体外膜通透化是细胞凋亡的关键步骤，而 BCL-2、BCL-xL、BCL-w 等蛋白可以抑制这一过程。衰老细胞常常上调这些抗凋亡蛋白，因此抑制它们可能让衰老细胞重新走向凋亡。

2016 年，常（Jianhui Chang）等人在《自然·医学》上报告，小分子 BCL-2/BCL-xL 抑制剂 ABT263（navitoclax）可以选择性清除某些衰老细胞（包括骨髓中的衰老造血干细胞），改善老年小鼠的造血功能（Chang et al., 2016）。但 navitoclax 的临床使用受到血小板减少等副作用的限制：BCL-xL 在血小板存活中很重要，抑制它会降低血小板。更重要的是，navitoclax 并不能杀死所有衰老细胞，其效果高度依赖细胞类型和 BCL-2 家族成员的表达谱。

这个例子再次说明，senolytics 不是「广谱抗生素」式的存在：不同的衰老细胞有不同的依赖通路，需要不同的药物组合。

## 7.4 Fisetin 与其他候选分子

非瑟酮（fisetin）是一种存在于草莓、苹果、柿子等水果中的黄酮类化合物。2018 年，尤塞夫扎德（Matthew Yousefzadeh）等人在《EBioMedicine》上报告，给老年小鼠喂食非瑟酮可以减少多种组织中的衰老细胞，延长健康寿命并延长寿命（Yousefzadeh et al., 2018）。这项研究引起了广泛关注，因为非瑟酮是一种价格低廉、可口服的天然化合物，似乎比处方药更容易「转化」。

但需要注意几点：第一，研究中的非瑟酮剂量和给药方式与人类膳食摄入相差很大；第二，动物实验中的效果不能直接推断人类；第三，非瑟酮作为补充剂的质量和纯度不受药品监管，人体长期安全性数据有限。目前已有一些小规模人体试验在探索非瑟酮对骨质疏松、炎症等指标的影响，但尚无证据支持它能「抗衰老」或延长寿命。

此外，还有多种候选 senolytics 在研究中，包括热休克蛋白 90 抑制剂、p53 调节剂、PI3K/AKT 抑制剂、靶向 BCL-2 家族的新一代药物，以及基于免疫细胞的清除策略。它们大多处于临床前或早期临床阶段。

## 7.5 Senolytics 的局限：为什么还不能临床「抗衰老」

把 senolytics 从实验室推进到临床，面临至少四个挑战：

**第一，选择性不够。** 一种药物在体外能杀死某种衰老细胞，不等于在体内能只杀死衰老细胞而不伤害正常细胞。许多 senolytics 靶向的是正常细胞也需要的通路（如 BCL-2 家族、酪氨酸激酶），治疗窗可能很窄。

**第二，衰老细胞的异质性。** 不同组织、不同诱导方式的衰老细胞依赖不同的生存通路。一种 senolytic 可能只清除一部分衰老细胞，甚至可能「按下葫芦浮起瓢」：清除了一类细胞，另一类衰老细胞仍然存在，或者被诱导出来。

**第三，长期风险未知。** 衰老细胞参与伤口愈合、胚胎发育和肿瘤抑制等生理过程。长期、反复清除衰老细胞可能影响组织修复和免疫监视。动物实验中的短期获益，不能排除长期风险。

**第四，缺乏可靠的疗效终点。** 什么是「senolytic 治疗成功」？是检测到组织中衰老细胞减少？是某个器官功能改善？还是延缓某种疾病？目前没有公认的、能用于临床试验的衰老细胞生物标志物，也没有被监管机构接受的「抗衰老」适应证。

柯克莱恩和奇科尼亚（Tamara Tchkonia）在 2020 年的综述中，把 senolytics 的发展比作从「发现」到「转化」的过程：基础研究已经提供了概念验证，但真正转化为临床，需要针对具体疾病开展严格的随机对照试验，而不是把「清除衰老细胞」当作一个笼统的健康口号（Kirkland & Tchkonia, 2020）。

## 本章结论：从假说到药物，还有很长的路

Senolytics 的发现，是细胞衰老领域从「观察」走向「干预」的重要一步。通过比较衰老细胞与正常细胞的生存依赖，研究者找到了 D+Q、navitoclax、非瑟酮等候选药物，并在动物模型中观察到清除衰老细胞可以改善某些衰老相关表型。这些成果为年龄相关疾病的治疗提供了新的思路。

但 senolytics 还不是「抗衰老药」。它们的细胞选择性、组织特异性、长期安全性和临床终点都还没有解决。把动物实验中的「清除衰老细胞」直接翻译成人类「返老还童」，是对科学的过度简化。下一章将进入人体临床试验：这些候选药物在人类身上到底看到了什么？

## 本章参考文献

- Chang, J., Wang, Y., Shao, L., et al. (2016). Clearance of senescent cells by ABT263 rejuvenates aged hematopoietic stem cells in mice. *Nature Medicine*, 22(1), 78–83. https://doi.org/10.1038/nm.4010
- Childs, B. G., Gluscevic, M., Baker, D. J., et al. (2017). Senescent cells: An emerging target for diseases of ageing. *Nature Reviews Drug Discovery*, 16(10), 718–735. https://doi.org/10.1038/nrd.2017.116
- Gorgoulis, V., Adams, P. D., Alimonti, A., et al. (2019). Cellular senescence: Defining a path forward. *Cell*, 179(4), 813–827. https://doi.org/10.1016/j.cell.2019.10.005
- Hickson, L. J., Langhi Prata, L. G. P., Bobart, S. A., et al. (2019). Senolytics decrease senescent cells in humans: Preliminary report from a clinical trial of Dasatinib plus Quercetin in individuals with diabetic kidney disease. *EBioMedicine*, 47, 446–456. https://doi.org/10.1016/j.ebiom.2019.08.069
- Kirkland, J. L., & Tchkonia, T. (2020). Senolytic drugs: From discovery to translation. *Journal of Internal Medicine*, 288(5), 518–536. https://doi.org/10.1111/joim.13141
- Xu, M., Pirtskhalava, T., Farr, J. N., et al. (2018). Senolytics improve physical function and increase lifespan in old age. *Nature Medicine*, 24(8), 1246–1256. https://doi.org/10.1038/s41591-018-0092-9
- Yousefzadeh, M. J., Zhu, Y., McGowan, S. J., et al. (2018). Fisetin is a senotherapeutic that extends health and lifespan. *EBioMedicine*, 36, 18–28. https://doi.org/10.1016/j.ebiom.2018.09.015
- Zhu, Y., Tchkonia, T., Pirtskhalava, T., et al. (2015). The Achilles' heel of senescent cells: From transcriptome to senolytic drugs. *Aging Cell*, 14(4), 644–658. https://doi.org/10.1111/acel.12344

## 延伸阅读

- Justice, J. N., Nambiar, A. M., Tchkonia, T., et al. (2019). Senolytics in idiopathic pulmonary fibrosis: Results from a first-in-human, open-label, pilot study. *EBioMedicine*, 40, 554–563. https://doi.org/10.1016/j.ebiom.2018.12.052
- Coppé, J.-P., Desprez, P.-Y., Krtolica, A., & Campisi, J. (2010). The senescence-associated secretory phenotype: The dark side of tumor suppression. *Annual Review of Pathology: Mechanisms of Disease*, 5, 99–118. https://doi.org/10.1146/annurev-pathol-121808-102144
