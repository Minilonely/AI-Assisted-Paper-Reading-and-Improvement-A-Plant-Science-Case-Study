---
title: GE1
category: entities
created: 2026-05-20
source: Paper-36
doi: 10.1038/s41467-024-47292-7
---

# GE1 (GAME Enhancer 1)

## 定义

GE1是番茄第7号染色体上的一个远端增强子，调控GAME基因簇的表达，从而控制甾体糖生物碱(SGA)的生物合成。

> "We report here on the characterization of a tomato T-DNA insertional mutant displaying wrinkled fruit surface (ws) that guided the identification of GAME enhancer 1 (GE1) topologically associating with GAME cluster genes region in chromosome 7."

## 位置与结构

**基因组位置**：chr07: 57,125,923附近（基因间区）

**长度**：2.9 kb（2922 bp）

**核心结构域**：
- **EIII**（1-769 bp）：MYC2和GAME9结合的核心区域
- **EI**（2032-2922 bp）：辅助区域
- **EII**（943-1871 bp）：辅助区域

> "EI, EII and EIII are located within the GE1 region (2922 bp) at the following coordinates: 2032-2922 (EI), 943-1871 (EII), and 1-769 (EIII), respectively."

## 功能

**核心功能**：作为远端增强子调控GAME基因簇（GAME1、GAME17、GAME18等）的表达

**调控机制**：
1. 招募MYC2-GAME9转录复合体
2. 通过染色质环与GAME基因启动子互作
3. 激活SGA生物合成基因的表达

> "GE1 recruits MYC2-GAME9 transcriptional complex to physically bind the promoter of GAME genes through an enhancer-promoter chromatin loop leading to the upregulation of the GAME cluster genes."

## 增强子特征

| 特征 | 证据 |
|------|------|
| 染色质可及性 | DHS富集 |
| 组蛋白修饰 | H3K27ac、H3K4me3富集 |
| RNAPII招募 | ChIP-qPCR验证 |
| eRNA转录 | RT-qPCR检测到转录本 |
| 染色质环 | Hi-C验证与GAME基因互作 |

> "Mining available data for DNase I hypersensitivity site (DHS) and histone modification profiles, we identified a region of 2.9-kb near the T-DNA insertion site that shifts from high to low levels of chromatin accessibility and H3K27ac and H3K4me3 histone marks from 7 to 17 DPA fruits."

## 自然变异

**GE1^76**（野生型等位基因）：
- 含有76bp序列
- 增强子活性更强
- SGA含量高
- 频率：PIM 54.5% → CER 18.1% → BIG 8.3%

**GE1**（栽培型等位基因）：
- 缺失76bp序列
- 增强子活性较弱
- SGA含量低
- 驯化过程中被选择

> "An naturally occurring GE1^76 allelic variant is found to be more active in stimulating GAME expression. We show that the weaker GE1 allele has been the main driver for selecting reduced SGAs levels during tomato domestication."

## 突变体表型

**ws突变体**（T-DNA插入）：
- T-DNA插入破坏染色质环
- eRNA增加，GAME1/17上调
- GAME18下调
- γ-番茄碱积累，果实皱缩

**ge1 CRISPR突变体**：
- GE1完全缺失
- 无eRNA产生
- 所有GAME基因下调
- 多种SGA积累

> "All three ge1 lines displayed wrinkled surfaces that phenocopy the ws mutants. Moreover, transcript levels of GAME1, GAME17 and GAME18, shown to be directly regulated by GE1, were significantly lower in all three ge1 lines than in WT."

## 关键结合位点

| 位点 | 序列 | 结合蛋白 |
|------|------|----------|
| G-box | 5'-CATGTG-3' | MYC2 |
| GC-rich | 5'-GGCTGGCCAGCCG-3' | GAME9 |

> "The direct binding of both MYC2 and GAME9 to EIII via the G-box and GC-rich elements was further validated by both Y1H and EMSA assays."

## 相关论文

- Paper-36: A distal enhancer guides the negative selection of toxic glycoalkaloids during tomato domestication (Nature Communications, 2024)

## 相关条目

- [[MYC2]]
- [[GAME9]]
- [[distal-enhancer]]
- [[GAME-gene-cluster]]
