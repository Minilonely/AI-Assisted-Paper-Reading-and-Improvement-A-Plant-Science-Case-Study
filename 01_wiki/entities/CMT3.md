---
title: CMT3
aliases: [CMT3, Chromomethylase 3, 染色质甲基化酶3]
created: 2026-05-06
tags: [DNA-methyltransferase, CHG-methylation, gene-silencing, plant-specific]
source: 2021-H2AW-H1-heterochromatin
doi: 10.1038/s41467-021-22993-5
inlinks: 20
---

# CMT3

## 基本信息

- **基因名**：CMT3 (Chromomethylase 3)
- **AGI ID**：AT1G69770
- **蛋白类型**：DNA甲基转移酶
- **序列偏好**：CHG (H = A/C/T)
- **定位**：常染色质转座子、基因间区

## 结构特征

### 结构域组成
- **BAH结构域**：x2，蛋白-蛋白互作
- **Chromo结构域**：染色质识别，识别H3K9me2
- **甲基转移酶结构域**：催化DNA甲基化

### 关键机制
**H3K9me2-CMT3正反馈回路**：
1. **CMT3 Chromo结构域**识别H3K9me2
2. **CMT3催化CHG甲基化**
3. **CHG甲基化招募KYP**（H3K9甲基转移酶）
4. **KYP催化H3K9me2**
5. **H3K9me2招募CMT3**
6. **正反馈维持**

## 生物学功能

### 1. CHG甲基化维持
- **主要CHG甲基转移酶**：负责大部分CHG甲基化
- **转座子沉默**：沉默常染色质转座子
- **基因沉默**：部分基因启动子甲基化

### 2. 与H3K9me2的协同
- **正反馈回路**：H3K9me2-CMT3相互维持
- **染色质沉默**：双重标记维持沉默状态
- **表观遗传记忆**：细胞分裂过程中维持

### 3. 与H2A.W的关系
**研究发现（PMID: 34006895）**：
- **H2A.W缺失**：chromosome arms的TEs CHH升高
- **CMT3活性**：H2A.W缺失后CMT3可能补偿
- **功能拮抗**：H2A.W与CMT3在某些区域功能拮抗

## 突变体表型

### cmt3单突变体
- **CHG甲基化**：全基因组CHG严重降低（>80%）
- **CHH甲基化**：部分降低（与CMT2冗余）
- **转座子激活**：部分转座子激活
- **发育表型**：轻微发育缺陷

### cmt3 kyp双突变体
- **CHG/H3K9me2**：几乎完全丧失
- **转座子激活**：大量转座子激活
- **发育表型**：严重发育缺陷

### cmt3 cmt2双突变体
- **CHH甲基化**：全基因组CHH严重降低
- **CHG甲基化**：严重降低
- **致死性**：部分背景致死

## 研究方法

### 遗传学
- **T-DNA突变体**：cmt3-1, cmt3-2等
- **CRISPR突变体**：cmt3 null
- **双突变体**：cmt3 kyp, cmt3 cmt2

### 表观基因组学
- **BS-seq**：全基因组CHG/CHH甲基化分析
- **ChIP-seq**：CMT3定位、H3K9me2分布
- **RNA-seq**：基因表达分析

### 生化实验
- **体外甲基化**：CMT3催化活性
- **Chromo结构域结合**：H3K9me2识别
- **蛋白互作**：CMT3互作蛋白

## 审稿人关注点

### 常见问题
1. **CHG特异性**：CMT3如何实现CHG偏好？
2. **与KYP的关系**：H3K9me2-CMT3正反馈的证据？
3. **功能冗余**：与CMT2、RdDM的关系？

### 回应策略
1. **结构生物学**：Chromo结构域-H3K9me2复合物
2. **遗传互作**：cmt3 kyp双突变体分析
3. **全基因组分析**：BS-seq + ChIP-seq整合

## 在H2A.W研究中的发现

### 关键发现（PMID: 34006895）
1. **H2A.W缺失**：chromosome arms TEs CHH升高
2. **CMT3补偿**：H2A.W缺失后CMT3活性可能增加
3. **功能拮抗**：H2A.W在某些区域拮抗CMT3

### 机制假说
```
H2A.W存在 → 染色质适度开放 → CMT2主导CHH甲基化
    ↓
H2A.W缺失 → 染色质状态改变 → CMT3补偿性增加
```

## 与其他DNA甲基转移酶的比较

| 酶 | 序列偏好 | 主要区域 | 招募机制 |
|------|---------|---------|---------|
| CMT3 | CHG | Euchromatic TEs | H3K9me2识别 |
| CMT2 | CHH | Heterochromatin | H2A.W/DDM1 |
| DRM2 | CG/CHG/CHH | RdDM靶位点 | RdDM途径 |
| MET1 | CG | 全基因组 | CG维持

## 交叉引用

- [[H2A.W]] - 异染色质组蛋白变体
- [[CMT2]] - 染色质甲基化酶2，功能冗余
- [[Chromatin-Accessibility-Regulation]] - 染色质可及性调控

## 参考文献

1. PMID: 34006895 - H2A.W与CMT3的关系
2. Lindroth AM et al. (2001) - CMT3突变体鉴定
3. Du J et al. (2012) - CMT3结构与其机制
4. Stroud H et al. (2014) - CMT3与CMT2功能冗余


## 🔗 相关条目

**DNA 甲基化相关蛋白:**
- [[CMT2]]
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

- [[H2A.W]]

- [[H1-linker-histone]]

- [[DME-DNA-glycosylase]]

- [[CMT2]]

- [[RdDM-Targeting-Mechanisms]]

- [[RdDM-pathway]]

- [[heterochromatin]]

- [[H3K4me1]]

- [[H3K4-methylation]]

- [[DNA-methylation]]

- [[Chromatin-Accessibility-Regulation]]

- [[active-DNA-demethylation]]

- [[Heterochromatin-Formation]] — Heterochromatin-Formation相关概念

## 相关条目

- [[DNA-methylation]]
- [[How-To-Request-Complementation]]
- [[CMT2]]
- [[RdDM-pathway]]
- [[H3K4me1]]

