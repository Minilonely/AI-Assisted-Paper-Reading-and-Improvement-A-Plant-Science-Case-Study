---
title: "NuA3 HAT Complex - Yeast Histone Acetyltransferase"
aliases: ["NuA3 complex", "NuA3 HAT", "Sas3 complex", "yeast NuA3", "NuA3a/NuA3b"]
created: 2026-05-14
tags: [entity, HAT, NuA3, Sas3, Nto1, Yng1, Eaf6, Taf14, Pdp3, MYST-family, cryo-EM, H3K14ac]
source: "Mechanistic insights into histone recognition and H3K14 acetylation by the NuA3 histone acetyltransferase complex"
doi: "10.1038/s41467-025-67049-0"
related_entities: ["H3K14-Acetylation", "Histone-H3", "HLS1", "SAGA-complex", "NuA4-complex"]
inlinks: 9
---

# NuA3 HAT Complex - Yeast Histone Acetyltransferase

## 基本概述

NuA3（Nucleosomal Acetyltransferase of Histone H3）是酿酒酵母（*Saccharomyces cerevisiae*）中唯一的H3K14特异性组蛋白乙酰转移酶（HAT）复合体。它属于MYST家族HAT，包含6个亚基——Sas3（催化亚基）、Nto1（非催化支架亚基）、Yng1、Eaf6、Taf14和Pdp3。该复合体以两种形式存在：NuA3a（通过Yng1 PHD识别H3K4me3，定位于启动子）和NuA3b（通过Pdp3 PWWP识别H3K36me3，定位于基因体）。

本论文（[10.1038/s41467-025-67049-0](https://doi.org/10.1038/s41467-025-67049-0)）首次通过冷冻电镜解析了完整六亚基NuA3复合体的三种状态结构（apo 3.7Å, 乙酰CoA结合态 3.1Å, H3尾+乙酰CoA结合态 3.2Å），揭示了底物识别和催化的结构基础。

## 亚基组成与功能

### Sas3（催化亚基，UniProt: P34218）

- **类型**：MYST家族HAT催化亚基
- **结构域**：N端结构域（1-178，含PZP结合区）+ MYST结构域（179-453）+ 酸性区（454-654）
- **催化机制**：通过Cys418和Glu452组成催化中心（与HLS1的GNAT结构域不同，MYST家族使用不同的催化三联体）
- **底物结合**：与Nto1协同形成H3尾部结合凹槽——这是本论文的核心发现
- **表达与纯化**：在昆虫细胞中与其它5个亚基共表达

### Nto1（非催化亚基，UniProt: Q12311）

- **结构域**：N端结构域（1-175）+ PZP域（176-370，含两个PHD指）+ C端区域（371-584）
- **核心功能**：此前被认为仅负责组蛋白甲基化标记的识别，但本论文发现其PZP域的核心功能是结构支撑和与Sas3协同形成底物结合凹槽
- **争论点**：本论文初稿中关于PZP域结合特异性存在事实性错误

### Yng1（识别亚基，UniProt: Q08465）

- **结构域**：N端区 + PHD指结构域（13-58）
- **功能**：识别H3K4me3修饰（由COMPASS/SET1复合体催化）
- **结构状态**：在EM结构中因柔性/动态未被完全解析（Taverna et al., 2006 Mol Cell已有生化验证）

### Eaf6（结构亚基，UniProt: P47128）

- **功能**：通过螺旋束组装稳定复合体结构
- **保守性**：在酵母NuA3和NuA4以及人源TIP60和HBO1复合体中都存在同源亚基

### Taf14（识别亚基）

- **结构域**：YEATS结构域
- **功能**：结合H3K9ac/crotonyl修饰，通过EBM motif与Sas3互作
- **最新进展**：Nguyen et al., 2024 Nat Commun报道了Taf14-Yng1-Sas3亚基互作的分子机制

### Pdp3（识别亚基，UniProt: Q06188）

- **结构域**：PWWP结构域
- **功能**：识别H3K36me3修饰（由Set2甲基转移酶催化）
- **结构状态**：在EM结构中因柔性未被完全解析

## 结构特征

### 整体架构（三种状态）

| 状态 | PDB ID | 分辨率 | 关键特征 |
|------|--------|--------|---------|
| Apo | 9UUO | 3.7Å | 组蛋白结合环处于"上锁"构象 |
| +乙酰CoA | 9VKM | 3.1Å | 组蛋白结合环外移2.5Å |
| +乙酰CoA+H3尾 | 9UUS | 3.2Å | 预反应状态（含K14M突变） |

### 底物结合凹槽

核心发现：H3尾部结合凹槽由Sas3（催化亚基）和Nto1（非催化亚基）**协同形成**，这与NuA4仅由Esa1催化亚基形成浅凹槽的结构模式形成鲜明对比。

- **疏水核心**：Sas3的L369/P375/F376/F409/F580/I582/M585 + Nto1的I298/F299/Y357
- **极性互作**：N354(Nto1)-H3-M14、S366(Sas3)-H3-A15、S456(Sas3)-H3-R17
- **特异性筛选**：Gly13的小侧链（G13R导致空间位阻）

### 催化机制

1. 乙酰CoA结合→CoA结合螺旋重排→推动组蛋白结合环外移→扩大凹槽
2. H3尾进入凹槽→疏水核心捕获残基9-12→极性互作定位
3. 催化残基Cys418和Glu452定位于H3K14两侧→乙酰基转移

## 与HLS1课题的关联

NuA3与HLS1都是HAT酶，但属于不同家族：

| 特征 | NuA3 (MYST家族) | HLS1 (GNAT家族) |
|------|-----------------|-----------------|
| 催化残基 | Cys-Glu二联体 | 无（使用不同的催化机制） |
| 底物 | H3K14（单个位点） | H3K9ac, H3K27ac（多个位点） |
| 亚基数 | 6个亚基 | 含非催化亚基的复合体 |
| 底物识别 | 催化+非催化亚基协同凹槽 | 待研究 |
| 结构数据 | 三种状态cryo-EM (3.1-3.7Å) | 仅有AlphaFold预测 |

NuA3的**"单氨基酸(底物位置-1)空间位阻筛选"机制**提示：HLS1的底物选择性可能也涉及类似机制，但HLS1靶向H3K9ac和H3K27ac两个位点，其选择逻辑可能更复杂。

## 参考文献

- John et al., 2000, Genes Dev (Sas3是NuA3催化亚基) PMID: 10809667
- Taverna et al., 2006, Mol Cell (Yng1 PHD结合H3K4me3) PMID: 17157256
- Gilbert et al., 2014, MCP (Pdp3 PWWP识别H3K36me3) PMID: 25004967
- Martin et al., 2017, Genetics (H3K4/K36me3独立招募NuA3) PMID: 27986818
- Nguyen et al., 2024, Nat Commun (Taf14-Yng1-Sas3互作) PMID: 38909032
- Shi et al., 2025, Nat Commun (本论文) DOI: 10.1038/s41467-025-67049-0

## 相关条目

（待补充）

