---
title: Missing Experiment
aliases: [缺失实验, 实验gap, Missing Data]
created: 2026-05-18
tags: [reviewer-tactics, critical-thinking, experimental-design]
inlinks: 3
---

# Missing Experiment（缺失实验识别）

## 核心原则

> **每个结论都需要实验支持**

审稿人必须识别：
1. **结论与证据的gap**
2. **缺失的关键实验**
3. **替代解释未排除**

## 识别缺失实验的策略

### 1. 结论-证据映射

**方法**：
- 列出每个结论
- 列出支持证据
- 识别gap

**模板**：
| 结论 | 证据 | Gap | 缺失实验 |
|------|------|-----|----------|
| A导致B | 相关性 | 因果未验证 | 诱导实验 |
| X调控Y | 表达相关 | 机制不明 | ChIP |

### 2. 替代解释排除

**方法**：
- 列出所有可能解释
- 识别未排除的解释
- 设计实验排除

**案例**：
- **观察**：乙烯扩大细胞分裂区
- **解释1**：乙烯直接调控细胞周期基因
- **解释2**：乙烯通过生长素间接调控
- **缺失实验**：区分直接vs间接

### 3. 机制深度检查

**方法**：
- 追问"如何"
- 每个机制环节是否有证据？

**案例**：
- **结论**：乙烯调控细胞分裂
- **追问**：如何调控？
- **缺失**：EIN3是否结合细胞周期基因启动子？

### 4. 假设验证检查

**方法**：
- 识别模型假设
- 检查是否验证

**案例**：
- **假设**：生长素负调控细胞伸长
- **验证**：无
- **缺失**：测量细胞伸长速率

## 审稿人质疑模板

### 模板1：机制gap

> "A regulates B, but the mechanism remains unclear. Does A directly regulate B? [Biochemical experiments / ChIP / Protein-protein interaction] would help address this question."

### 模板2：因果验证

> "The correlation between A and B is intriguing, but causality is not established. [Time-course experiments / Induction experiments] would help establish causality."

### 模板3：假设验证

> "The model assumes that A causes B, but this assumption is not directly validated. [Measurements of B / Experiments manipulating A] would help validate this assumption."

### 模板4：替代解释

> "The authors conclude that A causes B, but alternative explanations (C, D) are not excluded. [Experiments controlling for C / D] would help rule out these alternatives."

## 本研究案例

### 案例1：乙烯调控细胞分裂机制gap

**结论**：乙烯扩大细胞分裂区

**证据**：
- 乙烯扩大KN-GFP表达区
- CYCA2被乙烯上调

**Gap**：机制不明

**审稿人质疑**：
> "Ethylene expands the cell proliferation zone, but the mechanism remains unclear. Does ethylene directly regulate cell cycle genes? Is EIN3 involved? ChIP experiments to test EIN3 binding to CYCA2 promoters would help address this question."

**缺失实验**：
- EIN3是否结合CYCA2启动子？
- 生长素是否介导？

### 案例2：PIN不对称建立机制gap

**结论**：PIN不对称表达建立生长素最大值

**证据**：
- PIN在凸侧表达更高
- 计算模型预测

**Gap**：PIN不对称如何建立？

**审稿人质疑**：
> "The model assumes PIN asymmetry as given, but the mechanism establishing PIN asymmetry is not explored. What signals lead to higher PIN expression on the convex side? [Promoter analysis / Transcription factor screening] would help address this question."

**缺失实验**：
- PIN启动子活性分析
- 转录因子筛选

## 交叉引用

- [[因果关系验证策略|因果关系验证策略]]
- [[mechanism-gap|机制gap识别]]

## 参考文献

1. Brown, C.D. (2017) Reviewer's Guide to Experimental Design
2. Hulme, C. (2019) Critical Appraisal of Research

## 相关条目

- [[因果关系验证策略]]
- [[mechanism-gap]]

