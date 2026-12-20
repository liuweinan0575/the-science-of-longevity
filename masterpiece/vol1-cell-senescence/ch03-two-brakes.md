# 第3章 p53/p21 与 p16/Rb：两条刹车通路

> 细胞周期不是一条只能前进的单行道。它有两个主要的检查点、两组刹车蛋白，以及一套决定「暂停、修复，还是永久退出」的谈判机制。

如果把细胞周期比作一辆汽车，那么 CDK（周期蛋白依赖性激酶）就是油门，Rb（视网膜母细胞瘤蛋白）是传动装置，E2F 转录因子是启动 DNA 复制的钥匙。要阻止细胞进入 S 期，最有效的办法不是把油门踩坏，而是让 Rb 保持「未磷酸化」状态，把 E2F 锁住。细胞衰老的两条经典通路——p53–p21 和 p16–Rb——正是通过不同的方式做到这一点的。理解它们的分工与交叉，是理解「为什么有些细胞只是暂停，有些却永久退休」的关键。

## 3.1 G1/S 检查点：Rb–E2F 开关

在哺乳动物细胞中，从 G1 期进入 S 期需要 Cyclin D–CDK4/6 和 Cyclin E–CDK2 的先后激活。它们使 Rb 蛋白逐步磷酸化，释放原本被 Rb 抑制的 E2F 转录因子，后者启动 DNA 聚合酶、胸苷酸合成酶等 S 期基因的表达。这一过程一旦越过「限制点」（restriction point），细胞就会在没有外界生长信号的情况下继续完成分裂。

这套系统有两个天然的刹车家族：

- **INK4 家族**（p16INK4a、p15INK4b、p18INK4c、p19INK4d）：特异抑制 CDK4 和 CDK6，阻止 Rb 的初始磷酸化；
- **Cip/Kip 家族**（p21CIP1、p27KIP1、p57KIP2）：抑制 CDK2 等复合物，并可与 Cyclin D–CDK4/6 复合物结合，参与更广泛的周期调控。

因此，细胞要停下来，既可以直接抑制 CDK4/6（p16 路线），也可以通过 p53 诱导 p21 来抑制 CDK2 和 CDK4/6（p21 路线）。两条路线最后都汇聚到同一个结果：**Rb 保持低磷酸化，E2F 被抑制，G1/S 转换无法进行。**

> **证据边界｜检查点模型**
> Rb–E2F 和 CDK 抑制因子的核心生化机制在体外实验中研究得很清楚，但细胞不是只有「通过/不通过」两个状态。不同细胞类型中 Cyclin–CDK 复合物的组成、Rb 家族蛋白（p107、p130）的代偿、以及细胞外基质信号都会改变检查点的行为。把通路图当成「开关电路」来理解是可以的，但不要忘了它是一个动态网络。

## 3.2 ATM/ATR–p53–p21：从损伤信号到停滞

p53 被称为「基因组卫士」，它的核心功能是在 DNA 损伤、癌基因激活、缺氧和复制压力下，决定细胞是停止分裂、修复损伤，还是启动凋亡。p53 蛋白在正常细胞中半衰期很短，被 MDM2 泛素化后持续降解；当 DNA 双链断裂激活 ATM 激酶、单链 DNA 激活 ATR 时，p53 被磷酸化并稳定下来，在核内积累。

稳定的 p53 会转录激活一系列靶基因，其中最重要之一是 *CDKN1A*，编码 p21CIP1。p21 与 CDK2/Cyclin E 结合并抑制其活性，阻止 Rb 进一步磷酸化，使细胞停在 G1 期。端粒失去保护时，细胞正是通过这条通路触发停滞的：2003 年，达达·迪·法尼亚等人发现，复制性衰老的人成纤维细胞中，端粒末端出现了与 γH2AX 共定位的 DNA 损伤焦点；2004 年，赫比希等人进一步证明，在端粒缩短诱导的人成纤维细胞衰老中，ATM、p53 和 p21 都是必需的（d'Adda di Fagagna et al., 2003; Herbig et al., 2004）。

但 p53 并不总是把细胞推向衰老。p53 的靶基因还包括促凋亡蛋白 PUMA、NOXA、BAX 等；当损伤过于严重、持续时间过长，或细胞类型的「凋亡阈值」较低时，p53 更倾向于启动程序性死亡。细胞如何在这几种命运之间选择，取决于许多因素：DNA 损伤的类型和数量、p53 蛋白的振荡模式、其他转录因子（如 NF-κB、E2F）的活性、细胞类型的差异，以及微环境中的生存信号。

1997 年塞拉诺等人的实验提供了一个经典例子：致癌性 RAS 激活正常成纤维细胞中的 p53 和 p16，细胞并未发生恶性转化，而是进入不可逆的生长停滞（Serrano et al., 1997）。这说明 p53 的「刹车」功能在肿瘤抑制中至关重要；如果 p53 失活，同样的致癌信号可能把细胞推向增殖和转化。

## 3.3 p16INK4a–CDK4/6–Rb：把脚一直踩在刹车上

如果 p53–p21 是一个「报警—暂停」系统，p16INK4a 更像是「长期驻车制动」。p16 由 *CDKN2A* 基因编码，是 CDK4/6 的特异性抑制蛋白。它通过与 CDK4/6 结合，阻止 Cyclin D–CDK4/6 复合物磷酸化 Rb，从而把细胞锁在 G1 期。

p16 的表达在多种衰老模型中持续升高，并且随年龄增长在人组织中积累。与 p21 不同，p16 的升高往往更难被逆转；当 p53 通路受损或被持续激活的癌基因「绕过」时，p16–Rb 通路可以成为维持长期停滞的第二道防线。正因如此，p16INK4a 常被当作衰老的分子标志物，也常被用来构建遗传学小鼠模型（Baker et al., 2011, 2016）。

但两条通路的分工并不是绝对的。在赫比希等人的端粒缩短模型中，p16INK4a 的升高并不是启动停滞所必需的；而在另一些体系（如致癌 RAS 诱导的衰老）中，p16 和 p53 同时累积，似乎共同负责停滞的建立。2003 年博塞茹尔等人的实验则显示，抑制 p53 或 p16 通路可以在部分细胞中逆转衰老表型，但两条通路的作用并不对称：在某些细胞中，沉默 p53/p21 可以让细胞恢复增殖，而另一些细胞则需要同时解除 p16/Rb 的抑制（Beauséjour et al., 2003）。这说明两条通路彼此有重叠，也有先后和侧重的差别。

> **证据边界｜「p16 是衰老标志物」**
> p16INK4a 是研究衰老的重要分子，但把它等同于衰老细胞会产生误导。p16 在某些免疫细胞、肿瘤细胞和发育组织中也有表达；不同组织的 p16 阳性细胞可能处于不同状态。更重要的是，p16 阳性细胞中有一部分可能是「静止」而非衰老，或者只是表达 p16 而没有完整的衰老表型。实验研究中通常需要结合其他标志物和功能检测。

## 3.4 两条通路的时间动力学与交叉

把两条通路放在同一个时间轴上，可以看到一个大致的时间顺序：

1. **早期**：DNA 损伤或端粒失保护激活 ATM/ATR，p53 稳定，p21 迅速升高，细胞在 G1/S 检查点暂停；如果损伤可以修复，p21 下降，细胞恢复正常周期。
2. **中期**：如果损伤持续存在（如端粒无法修复、致癌基因持续激活），p53/p21 信号维持，p16INK4a 逐渐升高；染色质重塑、组蛋白修饰改变开始出现。
3. **长期**：p16–Rb 通路可能成为维持停滞的主要力量；细胞获得对凋亡的抵抗，建立 SASP 分泌程序，形态和代谢发生不可逆改变，进入典型的「深衰老」状态。

这个时间模型有助于解释为什么不同研究中的标志物组合不同：如果检测的是早期衰老细胞，p21 和 γH2AX 可能更明显；如果检测的是长期存在的衰老细胞，p16、lamin B1 丢失和 SASP 可能更突出。也解释了为什么 p21 可以在损伤修复后下降，而 p16 更常被用来标记长期停滞的细胞。

当然，现实比线性时间表复杂。两条通路之间存在交叉调控：p53 可以通过多种机制影响 p16 的表达；p16–Rb 轴可以改变细胞对 p53 诱导凋亡的敏感性；p21 在某些情况下也可以通过非激酶依赖的方式影响转录和分泌。此外，DNA 损伤反应的强度、持续时间和染色质环境都会影响细胞最终走向凋亡、暂时停滞还是永久衰老。

## 3.5 为什么同样激活 p53，有时凋亡，有时衰老？

这是细胞命运决定中最引人入胜的问题之一。目前的研究提示，至少有四类因素参与：

- **损伤的强度和持续时间**：可修复的轻度损伤倾向于触发暂时停滞和修复；不可修复的重度损伤更可能触发凋亡或持续衰老；
- **p53 的动态模式**：p53 蛋白在细胞核内的浓度可以呈现脉冲式振荡或持续升高，不同的动力学可能诱导不同的靶基因程序；
- **细胞类型和凋亡阈值**：不同细胞中抗凋亡蛋白（如 BCL-2、BCL-xL）和促凋亡蛋白的比例不同，决定了它们对 p53 信号的「死亡敏感性」；
- **微环境和生存信号**：细胞外基质、生长因子、免疫细胞和炎症因子可以改变细胞对 p53 的反应，使本来会凋亡的细胞转向衰老，或者相反。

对医学而言，这一问题的意义在于：如果我们想用药物激活 p53 来治疗癌症，理想的结果是让肿瘤细胞凋亡；但在正常组织中，同样的药物可能诱导衰老，长期甚至可能产生 SASP 相关的副作用。反过来，如果我们想清除衰老细胞，需要理解它们为什么能长期存活、为什么对凋亡抵抗——这正是 senolytics 研究的出发点之一（见第七章）。

## 本章结论：两条刹车，一套决策

p53–p21 和 p16–Rb 是细胞应对损伤和致癌压力的两条主要刹车通路。它们都通过维持 Rb 的低磷酸化状态阻止 G1/S 转换，但时间动力学、触发条件和细胞类型依赖性不同：p53–p21 更像「损伤报警后的快速暂停」，p16–Rb 更像「长期驻车制动」。两者既有分工又有交叉，共同决定了细胞是修复、凋亡还是进入长期衰老。

但「停止分裂」只是衰老的开始。下一章将进入衰老细胞的另一个核心特征：它们会向周围分泌一整套炎症因子、趋化因子和蛋白酶——SASP。正是这套「会说话的」分泌程序，让衰老细胞从细胞层面的现象，变成了组织衰老和慢性疾病的重要参与者。

## 本章参考文献

- Baker, D. J., Wijshake, T., Tchkonia, T., et al. (2011). Clearance of p16Ink4a-positive senescent cells delays ageing-associated disorders. *Nature*, 479(7372), 232–236. https://doi.org/10.1038/nature10600
- Baker, D. J., Childs, B. G., Durik, M., et al. (2016). Naturally occurring p16Ink4a-positive cells shorten healthy lifespan. *Nature*, 530(7589), 184–189. https://doi.org/10.1038/nature16932
- Beauséjour, C. M., Krtolica, A., Galimi, F., et al. (2003). Reversal of human cellular senescence: Roles of the p53 and p16 pathways. *The EMBO Journal*, 22(16), 4212–4222. https://doi.org/10.1093/emboj/cdg417
- Campisi, J., & d'Adda di Fagagna, F. (2007). Cellular senescence: When bad things happen to good cells. *Nature Reviews Molecular Cell Biology*, 8(9), 729–740. https://doi.org/10.1038/nrm2233
- d'Adda di Fagagna, F., Reaper, P. M., Clay-Farrace, L., et al. (2003). A DNA damage checkpoint response in telomere-initiated senescence. *Nature*, 426(6963), 194–198. https://doi.org/10.1038/nature02118
- Di Micco, R., Fumagalli, M., Cicalese, A., et al. (2006). Oncogene-induced senescence is a DNA damage response triggered by DNA hyper-replication. *Nature*, 444(7119), 638–642. https://doi.org/10.1038/nature05327
- Gorgoulis, V., Adams, P. D., Alimonti, A., et al. (2019). Cellular senescence: Defining a path forward. *Cell*, 179(4), 813–827. https://doi.org/10.1016/j.cell.2019.10.005
- Herbig, U., Jobling, W. A., Chen, B. P. C., Chen, D. J., & Sedivy, J. M. (2004). Telomere shortening triggers senescence of human cells through a pathway involving ATM, p53, and p21CIP1, but not p16INK4a. *Molecular Cell*, 14(4), 501–513. https://doi.org/10.1016/S1097-2765(04)00256-4
- Michaloglou, C., Vredeveld, L. C. W., Soengas, M. S., et al. (2005). BRAFE600-associated senescence-like cell cycle arrest of human naevi. *Nature*, 436(7051), 720–724. https://doi.org/10.1038/nature03890
- Serrano, M., Lin, A. W., McCurrach, M. E., Beach, D., & Lowe, S. W. (1997). Oncogenic ras provokes premature cell senescence associated with accumulation of p53 and p16INK4a. *Cell*, 88(5), 593–602. https://doi.org/10.1016/S0092-8674(00)81902-9
- Sharpless, N. E., & Sherr, C. J. (2015). Forging a signature of in vivo senescence. *Nature Reviews Cancer*, 15(7), 397–408. https://doi.org/10.1038/nrc3960

## 延伸阅读

- Collado, M., Blasco, M. A., & Serrano, M. (2007). Cellular senescence in cancer and aging. *Cell*, 130(2), 223–233. https://doi.org/10.1016/j.cell.2007.07.003
- Hernandez-Segura, A., Nehme, J., & Demaria, M. (2018). Hallmarks of cellular senescence. *Trends in Cell Biology*, 28(6), 436–453. https://doi.org/10.1016/j.tcb.2018.02.001
