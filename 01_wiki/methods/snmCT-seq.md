---
title: snmCT-seq
category: methods
created: 2026-05-19
source: Paper-28
doi: 10.1038/s41467-025-65686-z
inlinks: 1
---

# snmCT-seq（single-nucleus methylcytosine and transcriptome sequencing）

## 定义

snmCT-seq是一种**单核水平同时检测DNA甲基化和转录组**的多组学测序技术。该技术能够在单个细胞核内同时获取DNA甲基化信息和基因表达信息，实现表观遗传修饰与转录调控的联合分析，为研究细胞类型特异性表观遗传动态提供了强大工具。

原文描述：
> "simultaneous single-nucleus methylcytosine and transcriptome profiling of single pollen nuclei (snmCT-seq)"
>
> "This work also highlights the power of using single-nucleus simultaneous transcriptome and methylome sequencing in plants to probe methylation dynamics at a high resolution"

---

## 技术原理

snmCT-seq 的核心原理是利用**逆转录过程中掺入的甲基化dCTP**来区分RNA和DNA来源的序列信息：

1. **逆转录标记**：在逆转录反应中使用5-methyl-dCTP替代普通dCTP，使得合成的cDNA中胞嘧啶被甲基化标记
2. **亚硫酸氢盐转化**：对样本进行亚硫酸氢盐（bisulfite）处理，未甲基化的胞嘧啶被转化为尿嘧啶，而甲基化的胞嘧啶保持不变
3. **序列区分**：
   - **RNA来源的reads**：由于cDNA中掺入了甲基化dCTP，经过bisulfite处理后仍保持为C
   - **基因组DNA来源的reads**：原始DNA中的甲基化状态被保留，可用于分析真实DNA甲基化水平

原文描述：
> "RT with mCs" - 逆转录过程中掺入甲基化胞嘧啶
>
> "Bisulfite conversion" - 亚硫酸氢盐转化
>
> "RNA reads" 和 "genomic DNA reads" 分别对应转录组和甲基组数据

---

## 方法步骤

### 1. 样本制备

原文描述：
> "Sample preparation for snmCT-seq was performed as previously described for snRNA-seq with the 10X genomics platform, with a minor variation in the last step prior to nuclei sorting"

**具体步骤**：
- 从开放花朵中分离混合孢子
- 破碎花粉释放细胞核
- 过滤并离心收集细胞核
- 细胞核重悬于DAPI缓冲液中进行流式分选

### 2. 单细胞核分选

原文描述：
> "Single nuclei were sorted into a 1 μl reverse transcription reaction"

**分选参数**：
- 使用BD FACS ARIAII和BD FACS ARIA两台仪器
- 70 μm喷嘴
- 每个基因型分选4个384孔板
- 每孔含单个细胞核

### 3. 逆转录反应

**反应体系**（1 μl）：
- 1X First-Strand buffer (Invitrogen)
- 2.5 mM MgCl2
- 5 mM DTT
- 0.1% Triton X-100
- 0.38 mM each dATP, dTTP, dGTP 和 **5-methyl-dCTP** (NEB)
- 1 μM dT30VN_5 引物
- 2 μM N6_3 引物
- 2 μM TSO_4 引物
- 0.4 U RNaseOUT (Invitrogen)
- 0.2 U SuperaseIn (Invitrogen)
- 2 U Superscript II (Invitrogen)

**反应条件**：
> "25 °C for 5 min, 42 °C for 60 min, 70 °C for 15 min followed by 4 °C incubation"

### 4. cDNA扩增

原文描述：
> "The cDNA was amplified by adding 3 μl PCR mix into each reverse transcription reaction"

**PCR条件**：
> "95 °C for 3 min for the initiation denaturing, 8 cycles amplification (95 °C for 15 s, 60 °C for 30 s, 72 °C for 120 s), followed by a final elongation at 72 °C for 5 min"

### 5. 文库构建与测序

- 使用paired-end 100 bp × 100 bp测序
- 拟南芥样本扩增20个循环（因其基因组较小，约130 Mb）
- 平均每个pool获得约70-124 M reads

---

## 数据分析流程

### 1. 初始处理

原文描述：
> "Each pool was initially processed using a custom pipeline (snmCT_seq_map.sh) which handled well demultiplexing, quality filtering, alignment, and extraction of WGBS per-position methylation data and RNA-seq per-gene count data"

**关键步骤**：
- 孔条形码解复用
- 序列修剪：5'端和3'端各修剪10 bp
- 额外修剪read 1的5'端8 bp以去除孔条形码
- 去除接头序列和低质量序列

### 2. 序列比对

**转录组比对**：
- 使用STAR比对到转录组
- 仅保留唯一比对reads
- 参数：`--alignEndsType EndToEnd --outFilterMultimapNmax 1`

**甲基化比对**：
- 未比对到转录组的reads使用Bismark比对到bisulfite转化后的基因组
- 参数：`-N 0 -L 20 --non_directional`
- 仅保留唯一比对reads

### 3. 质量控制

**基本过滤标准**：
> "This filtering retained all wells with at least 1000 RNA-seq reads over at least 200 genes and at least 10% of 1 kb bins tiled genome-wide with 1 + WGBS read"

**双细胞核检测**：
> "We then applied an additional filter designed to detect potential doublets (two or more nuclei stuck together and sorted into a single well)"
>
> "163 nuclei across the dataset with substantially elevated rates of >1x coverage were censored as likely doublets"

### 4. 细胞聚类分析

使用Seurat进行转录组聚类：
- 基于转录模式识别细胞核类型
- 使用UMAP降维可视化
- 整合不同样本数据

**UMAP参数**：
- 特征选择：高变基因
- 参数：n_neighbors=30, min_dist=0.3
- 聚类：Leiden算法

**Pseudotime分析**：
- 工具：Monocle3
- 起点定义：MN cluster
- 轨迹：MN → VN1 → VN2 → VN3

---

## 应用案例：花粉发育中的DNA甲基化动态

原文描述：
> "Developing pollen was an optimal system for testing the snmCT-seq protocol in plants, since vegetative nuclei undergo substantial changes to their methylome"

### 细胞类型鉴定

> "This analysis identified all the expected pollen cell types: microspore nuclei (MN), generative nuclei (GN), sperm nuclei (SN), and a progression of clusters of vegetative nuclei (VN), spanning from immediately post-mitosis I (VN1) to mature (VN5)"

**Marker基因**：
| 细胞类型 | Marker基因 |
|----------|-----------|
| MN（微孢子） | DMC1, SPO11 |
| GN（生殖核） | GEM |
| VN（营养核） | LAT52, LAT59 |
| SN（精子核） | H3.10, HTR10 |

### 关键发现

1. **VN发育中CG甲基化持续丢失**：
   - MN: 85% → VN1: 70% → VN2: 55% → VN3: 40%
   > "Methylation loss, presumably due to DME activity, was already apparent in the VN1 cluster"
   >
   > "This suggests that active removal of CG methylation in VN by DME and/or ROS1 primarily occurs immediately after pollen mitosis I, rather than gradually throughout VN maturation"

2. **MBD5/6靶位点甲基化动态**：
   - mbd5/6突变体在VN1和VN2阶段甲基化降低20%
   - mbd5/6/7三突变体可部分挽救甲基化水平
   > "We observed a marked loss of CG and CHG methylation specifically in the mbd5/6 VN relative to wild-type"
   >
   > "MBD5/6 help protect their bound targets from the wave of active demethylation that occurs during VN development"

3. **时序关系**：去甲基化先于转录激活

4. **时间分辨率优势**：
   > "Our snmCT-seq data was able to reveal the precise timing of these methylation changes relative to expression changes during VN maturation, and allowed us to clearly observe and characterize methylation changes in mbd5/6 that occurred primarily in the VN and were hard to detect in bulk pollen"

---

## 注意事项

### UMAP空间≠物理时间

审稿人指出的重要问题：
- UMAP是降维空间，不是物理时间
- Pseudotime是计算顺序，需要时间marker校准
- 应表述为"事件顺序"而非"时间"

### 细胞类型注释

需要使用已知marker基因定义细胞类型，多marker验证提高准确性。

---

## 优势与局限

### 优势

1. **单细胞分辨率**：
   > "revealing novel antagonistic interactions between the MBD5/6 and MBD7 complexes"
   
   能够检测异质性组织中的细胞类型特异性甲基化模式

2. **多组学联合**：同时获取同一细胞的转录组和甲基组数据，可直接关联基因表达与DNA甲基化

3. **时间动态解析**：
   > "Our data shows that DNA methylation loss due to DME activity plateaus by VN3"
   
   可追踪发育过程中的表观遗传动态

4. **检测稀有事件**：
   > "allowed us to clearly observe and characterize methylation changes in mbd5/6 that occurred primarily in the VN and were hard to detect in bulk pollen"

### 局限

1. **覆盖度限制**：
   > "single-nuclei methylomes alone are insufficient to identify most pollen nuclei types, at least with the level of resolution possible from low-coverage single-nucleus data"

2. **需要大量细胞**：本研究获得了8284个花粉细胞核（Col: 4150, mbd5/6: 4134）

3. **技术复杂性**：
   - 需要精确的流式分选
   - 需要优化的逆转录和扩增条件
   - 数据分析流程复杂
   - 成本较高

---

## 技术参数总结

| 参数 | 数值 |
|------|------|
| 测序平台 | NovaSeq 6000 |
| 测序模式 | Paired-end 100 bp × 100 bp |
| 平均reads/pool | 70-124 M |
| 细胞核数量 | 8284 (本研究) |
| 过滤标准 | ≥1000 RNA reads, ≥200 genes, ≥10% genome coverage |
| 拟南芥文库扩增 | 20 cycles |

---

## 相关条目

- [[Vegetative-Nucleus]]
- [[MBD-proteins]]
- [[DNA-methylation]]
- [[Paper-28-2025-MBD-antagonism-pollen]]

---

## 参考文献

1. Picard CL, Ichino L, Buckley TJ, et al. An antagonistic epigenetic mechanism regulating gene expression in pollen revealed through single-nucleus multiomics. Nature Communications. 2025;16:10662. doi:10.1038/s41467-025-65686-z

2. snmCT-seq protocol: https://www.protocols.io/view/snmcat-v2-x54v9jby1g3e/v2/

3. Luo C, et al. Single-cell methylomes identify neuronal subtypes and regulatory elements in mammalian cortex. Science. 2017. (参考文献27)

4. Walker et al., 2018, Nat Genet - 花粉单核甲基化组

---

**创建日期**：2026-05-19
**来源文献**：Paper-28
