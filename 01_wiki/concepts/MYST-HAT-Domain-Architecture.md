---
title: "MYST家族HAT复合体结构域架构 - 催化与非催化亚基的组装逻辑"
aliases: ["MYST HAT domain architecture", "MYST complex assembly", "MYST family conservation", "HAT complex evolution"]
created: 2026-05-14
tags: [concept, MYST-family, HAT, domain-architecture, structural-biology, protein-complex, evolution, enzyme-mechanism]
source: "Mechanistic insights into histone recognition and H3K14 acetylation by the NuA3 histone acetyltransferase complex"
doi: "10.1038/s41467-025-67049-0"
related_entities: ["NuA3-HAT-Complex", "HAT-Substrate-Recognition-Mechanism", "Histone-H3", "HLS1"]
inlinks: 5
---

# MYST家族HAT复合体结构域架构 - 催化与非催化亚基的组装逻辑

## MYST家族概述

MYST（MOZ, Ybf2/Sas3, Sas2, TIP60）是组蛋白乙酰转移酶（HAT）家族中最古老、最多样化的分支之一，以其保守的MYST催化结构域为特征。MYST结构域是一个约250个氨基酸的模块，包含：

- **乙酰CoA结合位点**：包含保守的A-motif和B-motif
- **催化中心**：典型的Cys-Glu二联体（Cys418/Glu452 in Sas3）
- **底物结合区域**：不同MYST成员中可变（用于识别不同底物）

本论文[[NuA3-HAT-Complex|NuA3 HAT复合体]]属于MYST家族，解析了其完整六亚基复合体的结构，为理解MYST家族的组装逻辑提供了关键信息。

## MYST家族复合体成员

| 复合体 | 酵母/人 | 催化亚基 | 关键非催化亚基 | 底物 | 结构状态 |
|--------|---------|---------|--------------|------|---------|
| NuA3 | 酵母 | Sas3 | Nto1, Yng1, Eaf6, Taf14, Pdp3 | H3K14 | 完整cryo-EM (本论文) |
| NuA4 | 酵母 | Esa1 | Epl1, Eaf1, Eaf2, Eaf3, Eaf5, Eaf6, Eaf7, Yng2, Arp4, Act1 | H4K5/K8/K12/K16 | 完整cryo-EM |
| TIP60 | 人 | KAT5 | p400, TRRAP, BRD8, EPC1, ING3, DMAP1... | H4/H2AK5 | 完整cryo-EM (2024) |
| HBO1 | 人 | KAT7 | BRPF1/2/3, ING4/5, MEAF6, EAF6 | H3K14/H4 | 仅AlphaFold预测 |
| MOZ | 人 | KAT6A | BRPF1/2/3, ING5, MEAF6, EAF6 | H3K9/K14/K23 | 仅催化域晶体 |
| MORF | 人 | KAT6B | 同上 | 同上 | 仅催化域晶体 |
| MOF | 人 | KAT8 | MSL1/2/3, MRG15 | H4K16 | 部分结构 |

## 结构域架构的保守与变异

### 催化亚基结构域架构

MYST催化亚基（Sas3/Esa1/HBO1等）的典型结构域架构：

```
N端 - [变区] - [MYST域(~250aa)] - [变区] - C端
```

- **N端变区**：负责与非催化亚基的互作（Sas3通过PZP结合区与Nto1互作）
- **MYST域**：乙酰CoA结合 + 催化中心 + 底物结合环
- **C端变区**：Sas3含有独特的酸性区（功能未知）

### 人源-酵母比较

人的MYST家族已大幅扩展（HBO1, TIP60, MOZ, MORF, MOF, KAT8），但保留了核心���装逻辑：

- **催化亚基 + 含PHD/PWWP的识别亚基**：在酵母和人中保守
- **Eaf6同源物**：在所有MYST复合体中保守
- **FxN环**：本论文揭示了这个在底物识别中关键的基序在进化上保守

## 复合体组装的多层逻辑

基于本论文的结构分析，MYST复合体的组装遵循以下逻辑：

### 第一层：核心催化模块（催化亚基+支架亚基）

NuA3中Sas3（催化）和Nto1（支架）形成核心催化模块。这一组装在所有MYST复合体中保守：
- NuA4：Esa1（催化）+ Epl1（支架）
- TIP60：KAT5（催化）+ EPC1（支架）
- HBO1：HBO1（催化）+ BRPF1/2/3（支架）

### 第二层：读码模块（组蛋白修饰识别亚基）

通过PHD、PWWP、YEATS、bromo等结构域识别预存的组蛋白修饰，将复合体靶向到特定染色质区域：
- Yng1 PHD → H3K4me3
- Pdp3 PWWP → H3K36me3
- Taf14 YEATS → H3K9ac/crotonyl

### 第三层：调控模块（动态结合的调控因子）

与ATP酶（如Arp4/Act1）或其它染色质重塑复合体的互作，调控HAT活性。

## 审稿结构生物学部分的关注点

### Reviewer #2的技术质疑

1. **分辨率不足**（R2-M1）：3.8Å→3.7Å（局部优化后）→ 重新收集数据至3.1-3.2Å
2. **关键区段EM密度不清晰**（R2-M2）：Yng1 PHD未解析区域的讨论
3. **实验策略合理性**（R2-M3）：K14M突变体的使用质疑

### Reviewer #1的机制质疑

1. **PZP域功能陈述错误**（R1-C16/17）：影响了复合体中非催化亚基功能的理解
2. **与NuA4的比较不充分**（R1-C14）：需要更全面的结构和机制对比
3. **人源保守性推断的证据强度**（R1关于Fig. 7）：仅有AlphaFold预测

## 对HLS1课题的启示

HLS1属于GNAT家族而非MYST家族，但复合体组装的逻辑可能相似：

1. **寻找非催化亚基的参与**：HLS1复合体中是否存在功能性非催化亚基参与底物识别？
2. **结构域构成差异**：GNAT vs MYST的结构域差异意味着底物识别机制的根本不同
3. **已有的结构数据**：HLS1是否有cryo-EM或AlphaFold结构？可以用来分析组装方式
4. **亚基互作界面**：HLS1复合体中每个亚基的互作界面是否能从已知互作数据推断？

## 关键文献

- Yan et al., 2002, J Biol Chem (MYST家族分类) PMID: 11714705
- John et al., 2000, Genes Dev (Sas3是NuA3催化亚基) PMID: 10809667
- Taverna et al., 2006, Mol Cell (Yng1 PHD识别H3K4me3) PMID: 17157256
- Gilbert et al., 2014, MCP (Pdp3 PWWP识别H3K36me3) PMID: 25004967
- Martin et al., 2017, Genetics (独立招募) PMID: 27986818
- Nguyen et al., 2024, Nat Commun (Taf14-Yng1-Sas3互作) PMID: 38909032
- Qu et al., 2022, Nat Struct Mol Biol (NuA4 cryo-EM) PMID: 35236984
- Xu et al., 2016, Mol Cell (NuA4结构) PMID: 27810901
- Shi et al., 2025, Nat Commun (本论文) DOI: 10.1038/s41467-025-67049-0

## 相关条目

- [[NuA3-HAT-Complex]]

