---
title: CMT2
aliases: [CMT2, Chromomethylase 2, 染色质甲基化酶2]
created: 2026-05-06
tags: [DNA-methyltransferase, CHH-methylation, heterochromatin, plant-specific]
source: 2021-H2AW-H1-heterochromatin
doi: 10.1038/s41467-021-22993-5
inlinks: 20
---

# CMT2

## 基本信息

- **基因名**：CMT2 (Chromomethylase 2)
- **AGI ID**：AT4G19020
- **蛋白类型**：DNA甲基转移酶
- **序列偏好**：CHH (H = A/C/T)
- **定位**：异染色质

## 结构特征

### 结构域组成
- **BAH结构域**：x2，蛋白-蛋白互作
- **Chromo结构域**：染色质识别，可能识别H3K9me2
- **甲基转移酶结构域**：催化DNA甲基化

### 与CMT3的关系
- **同源性**：同属Chromomethylase家族
- **序列相似性**：约60%相似
- **功能差异**：CMT2主要在异染色质，CMT3在常染色质

## 生物学功能

### 1. CHH甲基化维持
- **异染色质CHH甲基化**：主要在pericentromeric区域
- **转座子沉默**：沉默异染色质转座子
- **非CG甲基化**：与CMT3功能冗余

### 2. 与H2A.W的关系
**研究发现（PMID: 34006895）**：
- **H2A.W缺失**：h2a.w-2中pericentromeric CHH甲基化降低
- **CMT2招募**：H2A.W可能促进CMT2招募
- **染色质可及性**：H2A.W维持异染色质适度可及性，利于CMT2作用

### 3. 与其他途径的关系
- **RdDM途径**：功能冗余，RdDM主要在常染色质
- **CMT3途径**：功能冗余，CMT3主要在euchromatic TEs
- **DDM1途径**：DDM1促进CMT2招募

## 突变体表型

### cmt2单突变体
- **CHH甲基化**：pericentromeric CHH降低
- **转座子激活**：部分转座子表达上调
- **发育表型**：无明显发育缺陷

### cmt2 cmt3双突变体
- **CHH甲基化**：全基因组CHH严重降低
- **转座子激活**：大量转座子激活
- **发育表型**：严重发育缺陷

### cmt2 nrpe1双突变体
- **CHH甲基化**：几乎完全丧失
- **基因组稳定性**：转座子大规模激活
- **致死性**：部分背景致死

## 研究方法

### 遗传学
- **T-DNA突变体**：cmt2-1, cmt2-2等
- **CRISPR突变体**：cmt2 null
- **双突变体**：cmt2 cmt3, cmt2 nrpe1

### 表观基因组学
- **BS-seq**：全基因组CHH甲基化分析
- **ChIP-seq**：CMT2定位
- **ATAC-seq**：染色质可及性

### 生化实验
- **体外甲基化**：CMT2催化活性
- **蛋白互作**：CMT2互作蛋白鉴定
- **染色质结合**：CMT2染色质招募

## 审稿人关注点

### 常见问题
1. **与CMT3的功能区分**：如何区分CMT2和CMT3？
2. **招募机制**：CMT2如何被招募到异染色质？
3. **与RdDM的关系**：CMT2与RdDM是否冗余？

### 回应策略
1. **序列偏好分析**：CMT2偏好pericentromeric，CMT3偏好euchromatic
2. **遗传互作**：双突变体分析
3. **染色质因子**：H2A.W, DDM1等招募因子

## 在H2A.W研究中的发现

### 关键发现（PMID: 34006895）
1. **H2A.W缺失**：pericentromeric CHH甲基化降低
2. **CMT2活性依赖H2A.W**：H2A.W促进CMT2功能
3. **染色质可及性**：H2A.W维持异染色质适度可及性

### 机制模型
```
H2A.W沉积 → 异染色质适度开放 → CMT2招募 → CHH甲基化
    ↓
维持异染色质沉默
```

## 交叉引用

- [[H2A.W]] - 异染色质组蛋白变体，促进CMT2功能
- [[CMT3]] - 染色质甲基化酶3，功能冗余
- [[Chromatin-Accessibility-Regulation]] - 染色质可及性调控

## 参考文献

1. PMID: 34006895 - H2A.W与CMT2介导的CHH甲基化
2. Zemach A et al. (2013) - CMT2与CHH甲基化
3. Stroud H et al. (2014) - CMT2与CMT3功能冗余


## 🔗 相关条目

**DNA 甲基化相关蛋白:**
- [[CMT3]]
- [[DME-DNA-glycosylase]]
- [[ROS1L-DNA-glycosylase]]

**相关概念:**
- [[DNA-methylation]]
- [[active-DNA-demethylation]]
- [[heterochromatin]]

**审稿策略:**
- [[How-To-Request-Complementation]]


---

## 相关链接

- [[Heterochromatin-Formation]] — Heterochromatin-Formation相关概念

## 相关条目

- [[DNA-methylation]]
- [[How-To-Request-Complementation]]
- [[heterochromatin]]
- [[CMT3]]
- [[active-DNA-demethylation]]

