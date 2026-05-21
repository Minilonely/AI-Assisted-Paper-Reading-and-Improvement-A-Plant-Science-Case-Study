---
title: hdWGCNA（高维WGCNA）
aliases: [high-dimensional WGCNA, 高维加权基因共表达网络分析, hdWGCNA]
created: 2026-05-14
tags: [method, bioinformatics, scRNA-seq, network-analysis]
source: 2024-CB-single-cell-Physcomitrium-patens
doi: 10.1016/j.celrep.2024.114524
inlinks: 1
---

# hdWGCNA（高维WGCNA）

## 基本定义
**定义**：加权基因共表达网络分析（WGCNA）的扩展版本，专门针对高维转录组数据（如scRNA-seq）设计。由Morabito et al. (2023)开发。

**与传统WGCNA的区别**：
- 传统WGCNA用于bulk RNA-seq（样本数通常<100）
- hdWGCNA可处理scRNA-seq数据（细胞数通常>10,000）
- 通过metacell策略降维后再构建共表达模块

## 在Chen et al. (2024)中的应用

### 分析流程
1. 从scRNA-seq数据（17,849个细胞）中提取表达矩阵
2. 使用hdWGCNA R包（v0.2.16）构建共表达网络
3. 鉴定出21个与生长素通路显著相关/负相关的基因
4. 网络包含：HCT/NDPK2（生长素运输）、bCA2/bCA6（碳酸酐酶）、PRK/RBCS3B（碳固定）、HAT5/AMS（转录因子）

### 关键结果
- HCT和NDPK2与bCA2/bCA6高度正相关（PCC>0.90, p<0.001）
- CHS（查尔酮合酶）与HCT/NDPK2负相关（PCC>0.80, p<0.01）
- 碳固定基因（PRK, RBCS3B）与生长素运输基因正相关

### 局限性（批判性分析）
- 论文仅展示了21个基因的局部网络（Fig 5K），缺少完整的模块-性状相关性分析
- 标准WGCNA应报告：模块大小、模块连通性、模块-性状热图、hub基因鉴定等
- 未展示模块特征基因（Module Eigengene）与细胞类型的相关性
- WGCNA本质是相关性分析，不能推断因果关系

## 作者结论
WGCNA分析发现bCAs与生长素通路在转录水平上共表达，为后续功能验证（CRISPR多重突变体）提供了假设基础。

## 此类分析的价值
- 在缺少前期知识的非模式物种中，通过无偏分析产生可验证假设
- 将bulk RNA-seq的成熟分析方法迁移到单细胞层面

## 交叉引用
- [[bCA-b型碳酸酐酶|bCA（b型碳酸酐酶）]] — 通过hdWGCNA发现与生长素共表达
- [[scRNA-seq-cell-atlas|单细胞转录组图谱（scRNA-seq Atlas）]] — 高质量单细胞数据是hdWGCNA分析的前提
- [[2D-3D-growth-transition|2D到3D生长转变]] — hdWGCNA在此研究中的应用

## 参考文献
1. Morabito et al. (2023) Cell Rep Methods. DOI: 10.1016/j.crmeth.2023.100498
2. Chen et al. (2024) Cell Reports. DOI: 10.1016/j.celrep.2024.114524

## 相关条目

- [[bCA-b型碳酸酐酶]]
- [[2D-3D-growth-transition]]
- [[scRNA-seq-cell-atlas]]

