---
title: Physcomitrium patens（小立碗藓）
aliases: [小立碗藓, Physcomitrella patens, moss, 苔藓模式植物]
created: 2026-05-14
tags: [entity, plant-model-system, bryophyte]
source: 2024-CB-single-cell-Physcomitrium-patens
doi: 10.1016/j.celrep.2024.114524
inlinks: 1
---

# Physcomitrium patens（小立碗藓）

## 基本定义
**定义**：苔藓植物门的模式物种，原名 *Physcomitrella patens*，后更名为 *Physcomitrium patens*。其生命周期包含2D丝状体（原丝体）和3D配子体两个截然不同的生长阶段。

**特征**：
- 生命周期始于2D丝状体（原丝体），由丝状藻丝（chloronema）和鞘丝（caulonema）组成
- 侧枝起始细胞可以维持2D尖端延伸生长，也可以进入3D芽分化 → 配子体
- 丝状体可无限繁殖（通过尖端延伸），是研究2D→3D形态转变的理想系统
- 高同源重组效率（>90%），便于基因靶向操作

## 在本研究中的发现（Chen et al., 2024）

### scRNA-seq图谱
- 17,849个细胞 → 7个簇 → 5种细胞类型（丝状藻丝2种、配子体2种、鞘细胞、尖端细胞、芽细胞）
- 丝状藻丝被发现具有两个转录不同的亚群：侧枝型（簇0）和延伸型（簇1）
- 芽细胞虽细胞最少但CEG比率最高（29.69%）

### bCAs与生长素连接
- b型碳酸酐酶（bCA2-bCA6）与生长素运输/响应基因共表达
- bcaq四重突变体（bCA2-bCA5）在配子体叶片发育中表现出缺陷
- bCAs通过影响生长素响应来调控配子体发育

## 研究意义
- 首个苔藓植物单细胞转录组图谱
- 揭示了2D→3D生长转变的细胞异质性

## 交叉引用
- [[CRISPR-LbCas12a|CRISPR-LbCas12a多重编辑系统]] — 在P. patens中高效实现多重敲除
- [[bCA-b型碳酸酐酶|bCA（b型碳酸酐酶）]] — 在P. patens配子体发育中发挥作用
- [[2D-3D-growth-transition|2D到3D生长转变]] — P. patens作为研究此转变的模式系统
- [[scRNA-seq-cell-atlas|单细胞转录组图谱（scRNA-seq Atlas）]] — 首个苔藓单细胞图谱
- [[hdWGCNA|hdWGCNA（高维WGCNA）]] — 在P. patens scRNA-seq数据上的应用

## 参考文献
1. Chen et al. (2024) Cell Reports 43, 114524. DOI: 10.1016/j.celrep.2024.114524
2. Rensing et al. (2020) Plant Cell 32, 1361-1376. DOI: 10.1105/tpc.19.00828
3. Moody (2019) Curr Opin Plant Biol 47, 88-95. DOI: 10.1016/j.pbi.2018.10.001

## 相关条目

- [[hdWGCNA]]
- [[scRNA-seq-cell-atlas]]
- [[bCA-b型碳酸酐酶]]
- [[2D-3D-growth-transition]]
- [[CRISPR-LbCas12a]]

