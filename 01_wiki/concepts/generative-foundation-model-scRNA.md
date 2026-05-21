---
title: Generative Foundation Model for scRNA-seq (生成式单细胞基础模型)
aliases: [single-cell foundation model, generative scRNA model, TranscriptFormer]
created: 2026-05-14
tags: [concept, AI, single-cell, transcriptomics]
source: 2026-science-transcriptformer
doi: 10.1126/science.aec8514
inlinks: 2
---

# Generative Foundation Model for scRNA-seq (生成式单细胞基础模型)

## 基本定义

**定义**: 在大规模单细胞转录组数据上预训练的生成式自回归模型，学习基因及其表达水平的联合概率分布，可用于跨物种细胞类型分类、疾病状态预测、基因调控网络推断和虚拟实验。

**代表模型**:
- **TranscriptFormer** (本文): 112M细胞×12物种，自回归+零截断Poisson
- Geneformer (2023): 人类数据，仅基因排序
- scGPT (2024): 生成式GPT架构
- UCE (2024): 跨物种嵌入模型（非生成式）

## 在本研究中的关键特性
- 自回归预测：每次预测一个基因及其表达水平
- 表达感知注意力：高表达基因的注意力权重更大
- 双输出：基因分布 + 细胞/基因嵌入
- ESM-2蛋白嵌入作为输入→跨物种基因表征统一
- 三版本消融：TF-Metazoa (12种) > TF-Exemplar (5种) > TF-Sapiens (仅人类)

## 交叉引用
- [[contextualized-gene-embedding|语境化基因嵌入]]
- [[cross-species-cell-mapping|跨物种细胞映射]]
- [[methods/expression-aware-attention|表达感知注意力机制]]

## 参考文献
1. Pearce et al. (2026) Science. DOI: 10.1126/science.aec8514

## 相关条目

- [[cross-species-cell-mapping]]
- [[methods/expression-aware-attention]]
- [[contextualized-gene-embedding]]

