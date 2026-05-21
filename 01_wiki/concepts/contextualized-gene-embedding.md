---
title: Contextualized Gene Embedding (语境化基因嵌入)
aliases: [CGE, 基因语境嵌入]
created: 2026-05-14
tags: [concept, representation-learning, gene-expression]
source: 2026-science-transcriptformer
doi: 10.1126/science.aec8514
inlinks: 2
---

# Contextualized Gene Embedding (语境化基因嵌入，CGE)

## 基本定义

**定义**: 在特定细胞语境中表示的基因嵌入向量，不同于固定的蛋白序列嵌入（如ESM-2），CGE根据该基因在本细胞中的转录环境（其他共表达的基因）动态调整其表示。

## 在本研究中的实现
- CGE = transformer对某个基因位置的输出，受该细胞中排在它前面的所有基因影响
- 同一个基因在不同细胞类型中的CGE不同→反映细胞类型特异性
- 方差分解：CGE的变异95%来自细胞类型、<2%来自组织、<7%来自供体
- 富集了共表达模式和基因调控网络信息

## 意义
- 比传统"平均嵌入"（如ESM2-CE）信息更丰富
- 可实现基因功能的细胞类型特异性分析
- 无需细胞类型标注即可自发组织

## 交叉引用
- [[generative-foundation-model-scRNA|生成式单细胞基础模型]]
- [[cross-species-cell-mapping|跨物种细胞映射]]

## 参考文献
1. Pearce et al. (2026) Science. DOI: 10.1126/science.aec8514

## 相关条目

- [[generative-foundation-model-scRNA]]
- [[cross-species-cell-mapping]]

