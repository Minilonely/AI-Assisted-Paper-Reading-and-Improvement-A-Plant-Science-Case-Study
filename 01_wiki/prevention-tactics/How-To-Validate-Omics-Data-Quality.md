---
title: 如何验证组学数据质量
aliases: [omics-data-quality-validation, ChIP-seq-validation, ATAC-seq-validation]
created: 2026-05-06
tags: [prevention-tactics, data-quality, ChIP-seq, ATAC-seq, BS-seq]
source: 2021-The-histone-variant-H2AW-and-linker-histone-H1-NatComms
doi: 10.1038/s41467-021-22993-5
inlinks: 11
---

# 如何验证组学数据质量

## 审稿人常见质疑

### 质疑模式1：数据质量不可见

**典型表述**：
> "The quality of ChIP-seq datasets are hard to know just based on the plots provided. Genome browser shots should be presented at least for their H2A.Z ChIP-seq data."

**关注点**：
- 仅凭metaplot无法判断数据质量
- 需要基因组浏览器截图
- 需要与已发表数据对比

### 质疑模式2：重复性未知

**典型表述**：
> "BS-seq data in Fig. 2a and 2b seem to present the average levels of two replicates. To see if each replicate is similar to the other, 1st and 2nd replicate data of h2a.w-2 could be shown as separate lines along with WT replicates in a supplementary figure."

**关注点**：
- 重复性是否良好
- 需要单独展示重复
- 需要相关性分析

### 质疑模式3：抗体特异性不明

**典型表述**：
> "The authors should better describe the antibodies used in their study. It's hard to judge their specificity from just a reference in Material & Methods section. For example, does the H2A antibody recognizes H2A.X?"

**关注点**：
- 抗体是否特异性识别目标蛋白
- 是否有交叉反应
- 需要验证实验

## ChIP-seq数据质量验证

### 1. 基本质量控制指标

#### 测序质量
- [ ] FastQC检测测序质量
- [ ] 去除低质量reads
- [ ] 去除adapter contamination

#### 比对质量
- [ ] 比对率（mapping rate）> 70%
- [ ] 唯一比对率（uniquely mapped）> 60%
- [ ] 去除PCR duplicates

#### 富集质量
- [ ] FRiP score（Fraction of Reads in Peaks）> 1%
- [ ] NSC/RSC（cross-correlation）> 1.05
- [ ] Peak数量合理

### 2. 重复性验证

**方法**：
- 至少2个生物学重复
- 计算IDR（Irreproducible Discovery Rate）
- Spearman correlation > 0.9

**可视化**：
- Scatter plot展示重复相关性
- Heatmap展示重复一致性
- Peak overlap Venn diagram

### 3. 与已发表数据对比

**方法**：
- 下载已发表数据（GEO/SRA）
- 计算Spearman correlation
- 基因组浏览器截图对比

**本文案例**：
```
We also include spearman correlation coefficients of the comparison of our WT ATAC-seq 
samples with several available WT datasets, showing that our data are highly similar 
to published data.
```

### 4. 基因组浏览器截图

**目的**：直观展示数据质量

**选择区域**：
- 已知阳性区域（目标蛋白富集）
- 已知阴性区域（背景）
- 全基因组代表性区域

**本文案例**：
```
Following reviewer's request, we included genome browser screenshots in supplementary 
Fig. 11, showing that our H2A.Z datasets compare favorably with previously published data.
```

### 5. 抗体特异性验证

**方法**：
- Peptide competition assay
- 使用突变体作为阴性对照
- Western blot验证特异性

**本文案例**：
```
We supplemented the Methods section with information about the peptides used to generate 
the antibodies. Our previous characterization of the H2A antibody (Yelagandula et al. 
2014 Cell) showed that H2A does not recognize H2A.X.
```

**关键信息**：
- 抗体来源（公司/自制）
- 免疫原（peptide序列）
- 特异性验证（Western blot）
- 交叉反应测试

## ATAC-seq数据质量验证

### 1. 基本质量控制指标

#### 测序质量
- [ ] FastQC检测测序质量
- [ ] 去除低质量reads
- [ ] 去除adapter（Tn5序列）

#### 比对质量
- [ ] 比对率 > 70%
- [ ] 去除线粒体reads（植物：叶绿体）
- [ ] 去除PCR duplicates

#### 富集质量
- [ ] TSS enrichment > 8
- [ ] Nucleosome-free reads比例
- [ ] Fragment size distribution（显示核小体周期）

### 2. 重复性验证

**方法**：
- 至少2个生物学重复
- Spearman correlation > 0.9
- Peak overlap > 70%

### 3. 与已发表数据对比

**方法**：
- 下载已发表ATAC-seq数据
- 计算相关性
- 基因组浏览器截图对比

**本文案例**：
- 发现原ATAC-seq质量不佳（signal-to-noise ratio低）
- 重新实验
- 与已发表数据对比验证

### 4. 信号特征验证

**关键特征**：
- TSS周围富集
- Nucleosome-free region清晰
- Nucleosome positioning可见（+1, +2, +3 nucleosomes）

**可视化**：
- TSS enrichment plot
- Fragment size distribution
- Heatmap around TSS

## BS-seq数据质量验证

### 1. 基本质量控制指标

#### 测序质量
- [ ] FastQC检测测序质量
- [ ] 去除低质量reads
- [ ] 去除adapter

#### 转化效率
- [ ] Bisulfite conversion rate > 99%
- [ ] 使用lambda DNA作为对照
- [ ] 检测未转化的胞嘧啶

#### 比对质量
- [ ] 比对率 > 60%（bisulfite比对）
- [ ] 覆盖度（coverage）> 10x
- [ ] 去除PCR duplicates

### 2. 重复性验证

**方法**：
- 至少2个生物学重复
- Pearson/Spearman correlation > 0.95
- 甲基化水平分布一致

**本文案例**：
```
The two BS-seq replicates of h2a.w-2 and respective wild types are highly similar. 
As requested, we now show these separately in supplementary figure 3.
```

### 3. 甲基化模式验证

**关键特征**：
- CG甲基化水平（~25-30% in Arabidopsis）
- CHG甲基化水平（~5-10%）
- CHH甲基化水平（~1-5%）
- Pericentromeric heterochromatin高甲基化

**可视化**：
- 甲基化水平分布图
- Chromosome-wide methylation profile
- Metaplot around TSS/TEs

### 4. Coverage均匀性

**检查点**：
- [ ] Coverage分布均匀
- [ ] 无异常高coverage区域（可能duplication）
- [ ] 无异常低coverage区域（可能缺失）

**本文案例**：
- BS-seq coverage分析发现Chr1 ~5 Mb异常
- 识别CMT3 duplication
- 发现染色体重排

## 数据访问与共享

### GEO/SRA提交

**必需信息**：
- Accession number（GSEXXXXX）
- Secure token（审稿期间）
- Raw data（fastq files）
- Processed data（bigwig files）

**本文案例**：
```
Our data can be accessed from the GEO repository using the record number GSE146948 
with the following secure token: gjqbsoyorxwllex

Bigwig tracks are provided for easy visualization in genome browsers.
```

### 基因组浏览器链接

**最佳实践**：
- 提供UCSC Genome Browser track hub
- 或提供IGV session file
- 方便审稿人直接查看

## 投稿前自查清单

### ChIP-seq

- [ ] 测序质量报告（FastQC）
- [ ] 比对率 > 70%
- [ ] FRiP score > 1%
- [ ] 重复性 correlation > 0.9
- [ ] 与已发表数据对比
- [ ] 基因组浏览器截图
- [ ] 抗体特异性验证
- [ ] Peak calling参数说明
- [ ] GEO提交

### ATAC-seq

- [ ] 测序质量报告
- [ ] TSS enrichment > 8
- [ ] Fragment size distribution
- [ ] 重复性 correlation > 0.9
- [ ] 与已发表数据对比
- [ ] 基因组浏览器截图
- [ ] Peak calling参数说明
- [ ] GEO提交

### BS-seq

- [ ] 转化效率 > 99%
- [ ] Coverage > 10x
- [ ] 重复性 correlation > 0.95
- [ ] 甲基化水平合理
- [ ] Coverage分布均匀
- [ ] 无异常区域
- [ ] 重复单独展示
- [ ] GEO提交

## 审稿人如何评估数据质量

### 评估标准

#### 1. 基本质量指标

**检查点**：
- [ ] 测序深度是否足够
- [ ] 比对率是否合理
- [ ] 富集质量是否良好
- [ ] 是否有技术问题

#### 2. 重复性

**检查点**：
- [ ] 是否有生物学重复
- [ ] 重复相关性是否高
- [ ] 是否展示重复数据

#### 3. 与已发表数据对比

**检查点**：
- [ ] 是否与已发表数据一致
- [ ] 是否有异常模式
- [ ] 是否提供对比分析

#### 4. 数据访问

**检查点**：
- [ ] 是否提供GEO/SRA号
- [ ] 是否提供secure token
- [ ] 是否方便查看

## 作者如何回应数据质量质疑

### 策略1：提供完整质量报告

**做法**：
- FastQC报告
- 比对统计
- 富集质量指标
- 重复性分析

### 策略2：提供基因组浏览器截图

**做法**：
- 选择代表性区域
- 展示阳性/阴性对照
- 与已发表数据对比

### 策略3：提供数据访问

**做法**：
- GEO提交
- Secure token
- Bigwig tracks
- Track hub

### 策略4：补充验证实验

**做法**：
- 抗体特异性验证
- 独立重复实验
- qPCR验证富集

## 对HLS1课题的启示

### HLS1 ChIP-seq数据质量

**问题**：
- HLS1 ChIP-seq数据质量如何？
- 是否有生物学重复？
- 是否与已发表数据对比？

**建议**：
- 至少2个生物学重复
- Spearman correlation > 0.9
- 与已发表HAT ChIP-seq对比
- 提供基因组浏览器截图

### HLS1 ATAC-seq数据质量

**问题**：
- HLS1缺失是否影响染色质可及性？
- ATAC-seq数据质量如何？

**建议**：
- TSS enrichment > 8
- Fragment size distribution清晰
- 与已发表ATAC-seq对比
- 提供GEO访问

### HLS1 RNA-seq数据质量

**问题**：
- HLS1缺失是否影响基因表达？
- RNA-seq数据质量如何？

**建议**：
- 至少2个生物学重复
- 与已发表数据对比
- 提供基因组浏览器截图
- qRT-PCR验证关键基因

## 关键文献

### 本文
- Bourguet et al. (2021) Nat Commun 12:2683 [10.1038/s41467-021-22993-5]

### ChIP-seq质量指南
- Landt et al. (2012) Genome Res [ChIP-seq guidelines]
- ENCODE Consortium (2012) [ChIP-seq standards]

### ATAC-seq质量指南
- Buenrostro et al. (2013) Nat Methods [ATAC-seq method]
- Corces et al. (2017) Nat Methods [ATAC-seq analysis]

### BS-seq质量指南
- Krueger and Andrews (2011) Bioinformatics [Bismark]

## 交叉引用
- 
- 
- 


## 🔗 相关条目

**数据质量与统计:**
- [[data-presentation-precision]]
- [[high-throughput-priority]]

**审稿策略:**
- [[co-interference-measurement-methods]]
- [[统计严谨性审查要点]]

**回应策略:**
- [[FDR阈值辩护策略]]
- [[data-reanalysis]]


## 相关条目
- [[Nucleosome-Positioning-Plus1]]