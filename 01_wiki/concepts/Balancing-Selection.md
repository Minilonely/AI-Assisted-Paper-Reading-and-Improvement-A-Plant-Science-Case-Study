---
title: Balancing Selection
aliases: [平衡选择, heterozygote-advantage]
source_paper: 10.1038/s41467-022-34795-4
tags: [concepts, evolution, selection]
created: 2026-05-10
doi: 10.1038/s41467-022-34795-4
inlinks: 9
---

# Balancing Selection (平衡选择)

## 定义

平衡选择（Balancing Selection）是一种自然选择形式，它维持群体中的遗传多样性，使多个等位基因在群体中保持相对稳定的频率。

## 核心机制

### 1. 杂合子优势 (Heterozygote Advantage)

杂合子比纯合子具有更高的适合度，导致两个等位基因都被保留。

**数学表达**：
```
AA: 适合度 = 1 - s
Aa: 适合度 = 1
aa: 适合度 = 1 - t

平衡频率：p* = t/(s+t)
```

### 2. 频率依赖选择 (Frequency-Dependent Selection)

等位基因的适合度取决于其在群体中的频率。

**负频率依赖**：稀有等位基因具有优势
**正频率依赖**：常见等位基因具有优势

### 3. 时空异质性 (Spatial-Temporal Heterogeneity)

不同环境或时间点选择不同的等位基因。

## 在TE研究中的应用

### TE下游区域的平衡选择

在近交群体中，转座子（TE）下游区域富集平衡选择信号：

**证据**：
- Copia和Harbinger TE下游SNPs显示负α值（Bayescan检测）
- 这些SNPs维持高杂合度，即使在FIS > 0.6的近交群体中
- 杂合子优势可能来自TE介导的基因表达调控

**机制假说**：
1. TE插入产生新的调控元件
2. 不同等位基因响应不同环境条件
3. 杂合子能够适应更广泛的环境变化

## 检测方法

### 1. Bayescan分析

基于FST outlier检测，识别偏离中性的位点。

**平衡选择信号**：
- α < 0（负值）
- 高频变异（MAF > 0.1）
- 低FST值

### 2. Tajima's D

**D > 0**：提示平衡选择或种群收缩
**D < 0**：提示净化选择或种群扩张

### 3. HKA检验

比较种内多态性和种间分歧度，检测偏离中性的位点。

## 与净化选择的区分

| 特征 | 平衡选择 | 净化选择 |
|------|---------|---------|
| α值 | 负值 | 负值 |
| MAF | 高频 | 低频 |
| FST | 低 | 高 |
| 密码子使用 | 混合 | 非同义富集 |

## 生物学意义

### 1. 维持遗传多样性

平衡选择防止遗传变异的丢失，为未来进化提供原料。

### 2. 适应环境变化

维持多个等位基因使群体能够响应环境变化。

### 3. 近交群体的生存

在近交群体中，平衡选择维持的杂合度可能抵消近交衰退。

## 案例研究

### 拟南芥TE下游区域

**发现**：
- Copia/Harbinger下游富集平衡选择信号
- 这些SNPs位于单拷贝基因中
- 功能富集：RNA加工、蛋白质转运、胁迫响应

**解释**：
- TE插入影响邻近基因表达
- 不同等位基因适应不同环境条件
- 杂合子具有更广泛的适应性

## 理论发展

### 经典理论
- Haldane (1930s): 杂合子优势的数学理论
- Lewontin (1970s): 多位点平衡选择

### 现代发展
- 分子标记时代的实证研究
- 全基因组扫描方法
- TE与平衡选择的关联

## 参考文献

1. De Kort et al. (2022) Nature Communications - TE维持近交群体杂合度
2. Charlesworth (2006) - 平衡选择的进化动力学
3. Fijarczyk & Babik (2015) - 检测平衡选择的方法学

---

**创建日期**：2026-05-10
**来源论文**：10.1038/s41467-022-34795-4
**字数**：约800字


---

## 相关条目

### 同集群条目
- [[Balancing-Selection]] — 平衡选择
- [[Physical-Shape-Selection]] — 物理形状选择
- [[Inbreeding-Coefficient-FIS]] — 近交系数
- [[NRPE3B]] — Pol V亚基3B
### 跨集群连接
- [[Transposable-Elements]] — 转座子
- [[RdDM-pathway]] — RdDM通路
- [[heterosis]] — 杂种优势

## 相关链接

- [[Inbreeding-Coefficient-FIS]]

- [[Heterochiasmy]]
- [[Crossover-Landscape]]
- [[Meiotic-Recombination]]
