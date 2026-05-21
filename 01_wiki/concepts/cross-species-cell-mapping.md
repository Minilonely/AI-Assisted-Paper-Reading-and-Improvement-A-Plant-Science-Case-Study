---
title: Cross-Species Cell Mapping (跨物种细胞映射)
aliases: [cell type mapping, cross-species comparison, 细胞类型比较]
created: 2026-05-14
tags: [concept, evolution, single-cell, comparative-biology]
source: 2026-science-transcriptformer
doi: 10.1126/science.aec8514
inlinks: 2
---

# Cross-Species Cell Mapping (跨物种细胞映射)

## 基本定义

**定义**: 通过将不同物种的细胞转录组嵌入到共享的、物种无关的表征空间中，在全转录组水平上定量比较细胞类型的相似性和进化保守性的方法。

## 在本研究中的实现
- TranscriptFormer使用ESM-2蛋白嵌入作为基因输入，不同物种的直系/非直系同源基因被映射到同一空间
- 细胞嵌入通过自回归聚合生成→物种无关
- k-NN跨物种映射：源物种的注释转移到目标物种
- 关键发现：
  - 海绵choanocytes→感觉神经元（支持"感觉纤毛"进化假说）
  - 海绵neuroid cells→分泌腺细胞
  - 酵母状态→动物胚胎前体细胞（虽不确定）

## 局限性
- 缺乏植物数据
- 批次效应与生物学差异混杂
- 跨王国映射的生物学解释困难

## 交叉引用
- [[generative-foundation-model-scRNA|生成式单细胞基础模型]]
- [[contextualized-gene-embedding|语境化基因嵌入]]

## 参考文献
1. Pearce et al. (2026) Science. DOI: 10.1126/science.aec8514

## 相关条目

- [[generative-foundation-model-scRNA]]
- [[contextualized-gene-embedding]]

