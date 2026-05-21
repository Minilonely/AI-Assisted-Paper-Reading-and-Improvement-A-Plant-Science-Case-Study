---
title: H1 (Linker Histone)
aliases: [linker histone, H1.1, H1.2]
created: 2026-05-06
tags: [entity, linker-histone, heterochromatin, Arabidopsis]
source: 2021-The-histone-variant-H2AW-and-linker-histone-H1-NatComms
doi: 10.1038/s41467-021-22993-5
inlinks: 13
---

# H1 (Linker Histone)

## 基本信息

**类型**：连接组蛋白（Linker histone）
**物种**：拟南芥（Arabidopsis thaliana）
**基因**：H1.1, H1.2（主要isoform）
**定位**：异染色质富集（pericentromeric heterochromatin）
**特征**：含SPKK motif，结合linker DNA，稳定核小体

## 核心功能

### 1. 染色质压缩
- **机制**：结合linker DNA，稳定核小体
- **结果**：降低染色质可及性
- **生物学意义**：维持异染色质压缩状态（chromocenter形成）

### 2. 限制DNA甲基转移酶访问
- **靶标**：CMT2, CMT3（non-CG甲基化）
- **机制**：H1阻碍酶访问异染色质DNA
- **结果**：H1缺失 → 可及性升高 → non-CG甲基化升高

### 3. 与H2A.W的拮抗-共调控
- **竞争机制**：H1和H2A.W都含SPKK motif，竞争结合linker DNA
- **平衡状态**：H2A.W抑制H1过度沉积，维持适度可及性
- **共调控**：虽然竞争occupancy，但共同调控异染色质可及性和DNA甲基化

## 突变体表型

### h1突变体（h1.1 h1.2双突变）

**表型**：
- Chromocenter分散
- 异染色质可及性升高
- Pericentromeric TEs non-CG甲基化升高
- Chromosome arms TEs CHH甲基化降低（RdDM重定向）

**机制**：
- H1缺失 → 可及性升高 → CMT2/CMT3访问增加
- RdDM从arms重定向到pericentromeres → arms CHH降低

### h1 h2a.w五重突变体

**表型**：
- Chromocenter进一步分散
- 异染色质可及性进一步升高
- Non-CG甲基化进一步升高

**意义**：
- 证明H2A.W和H1共同调控异染色质
- H2A.W在H1缺失时起"backup"作用

## 审稿人关注点

### 机制验证类

**问题**：H1增加是否是h2a.w-2可及性降低的直接原因？
- **审稿人**：Reviewer #1, #2
- **关注点**：因果关系验证
- **文章回应**：创建h1 h2a.w双突变体，可及性进一步升高，证明H1是关键因子

**问题**：H1增加可能是间接的
- **审稿人**：Reviewer #1
- **关注点**：H2A.W缺失可能更直接与H2A.X/H2A相关
- **文章回应**：计算相关性系数，H2A/H2A.X相关性更高（但这是预期的，因为它们在WT异染色质几乎不存在）

## 分子机制

### SPKK motif

**序列**：Ser-Pro-Lys-Lys
**功能**：
- 结合linker DNA
- 与H2A.W竞争
- 调控染色质可及性

### 与DNA甲基化的关系

```
H1高水平 → 可及性低 → CMT2/CMT3访问受限 → non-CG甲基化低
H1低水平 → 可及性高 → CMT2/CMT3访问增加 → non-CG甲基化高
```

**位置特异性**：
- Pericentromeric TEs：H1富集，缺失后甲基化升高
- Chromosome arms TEs：H1较少，缺失后RdDM重定向，CHH降低

## 对HLS1课题的启示

### 1. HLS1与染色质压缩
- HLS1是否影响染色质压缩？
- HLS1缺失是否改变chromocenter形态？
- HLS1与H1是否有功能关系？

### 2. HLS1与DNA甲基化
- HLS1是否影响DNA甲基化？
- HLS1缺失是否改变可及性？
- HLS1与CMTs的关系？

### 3. 寡聚化与H1竞争
- HLS1寡聚化是否影响H1沉积？
- HLS1是否通过寡聚化调控染色质可及性？
- 类似H2A.W的拮抗机制？

## 关键文献

### 本文
- Bourguet et al. (2021) Nat Commun 12:2683 [10.1038/s41467-021-22993-5]

### H1功能
- Zemach et al. (2013) Cell [H1与DNA甲基化]
- Rutowicz et al. (2019) Nat Plants [H1与染色质可及性]

## 交叉引用
- [[H2A.W]]
- [[CMT2]]
- [[CMT3]]
- [[Chromatin-Accessibility-Regulation]]（染色质可及性调控）
- [[Heterochromatin-Formation]]（异染色质形成机制）


## 🔗 相关条目

**组蛋白相关:**
- [[H2A.W]]

**相关概念:**
- [[heterochromatin]]
- [[Chromatin-Accessibility-Regulation]]

**审稿策略:**
- [[How-To-Request-Complementation]]

**回应策略:**
- [[How-To-Use-Double-Mutants]]


---

## 相关链接

- [[DNA-methylation]]

- [[h2a.w-2-mutant]]

## 相关条目

- [[How-To-Request-Complementation]]
- [[How-To-Use-Double-Mutants]]
- [[CMT2]]
- [[DNA-methylation]]
- [[heterochromatin]]

