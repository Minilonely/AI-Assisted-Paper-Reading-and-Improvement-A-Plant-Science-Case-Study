---
title: RdDM靶向机制
aliases: [RdDM targeting, chromatin recruitment of RdDM]
created: 2026-05-02
tags: [concept, RdDM, DNA-methylation, chromatin-targeting]
source: 2021-A-histone-H3K4me1-specific-binding-protein-NatComms
doi: 10.1038/s41467-021-23637-4
inlinks: 6
---

# RdDM靶向机制

## 定义
RNA导向的DNA甲基化（RNA-directed DNA methylation, RdDM）通路如何识别并结合特定基因组位点，从而实现位点特异性的DNA甲基化。

## 已知的靶向机制

### 1. SHH1介导的Pol IV招募

**识别标记**：
- H3K9me2（二甲基化）
- H3K4me0（未甲基化）

**结构域**：SAWADEE结构域

**机制**：
- SHH1识别异染色质标记H3K9me2
- 同时检测H3K4me0（避免活跃基因）
- 招募Pol IV起始siRNA生成

**文献**：Law et al. (2013) Cell

### 2. SUVH2/SUVH9介导的Pol V招募

**识别标记**：甲基化DNA（CG、CHG、CHH）

**结构域**：SRA结构域

**机制**：
- 识别已存在的DNA甲基化
- 形成正反馈循环
- 维持DNA甲基化

**文献**：Johnson et al. (2014) PNAS

### 3. RDM15介导的Pol V招募（本文新发现）

**识别标记**：H3K4me1（单甲基化）

**结构域**：Tudor结构域

**机制**：
- RDM15识别H3K4me1
- 与Pol V亚基NRPE3B互作
- 招募Pol V到部分RdDM靶位点
- 影响下游siRNA积累

**特点**：
- 不影响上游Pol IV-only siRNA
- 影响约1300个RdDM靶位点（部分）

**文献**：Niu et al. (2021) Nat Commun

## 靶向机制的组合模型

```
异染色质区域
    ↓
SHH1识别H3K9me2 + H3K4me0
    ↓
招募Pol IV → siRNA生成（上游）
    ↓
已存在的DNA甲基化
    ↓
SUVH2/SUVH9识别甲基化DNA
    ↓
招募Pol V → 支架RNA转录（下游）
    ↓
RDM15识别H3K4me1（部分位点）
    ↓
siRNA-AGO4/6与支架RNA配对
    ↓
招募DRM2 → DNA甲基化
```

## RDM15的独特性

| 维度 | SHH1 | SUVH2/SUVH9 | RDM15 |
|------|------|------------|-------|
| **识别标记** | H3K9me2 + H3K4me0 | 甲基化DNA | H3K4me1 |
| **招募聚合酶** | Pol IV | Pol V | Pol V |
| **影响siRNA** | 上游siRNA | 下游siRNA | 下游siRNA |
| **靶位点范围** | 大部分RdDM位点 | 大部分RdDM位点 | 部分RdDM位点（~1300个） |
| **通路位置** | 起始步骤 | 维持/扩展 | 靶向特定位点 |

## H3K4me1在RdDM中的意义

### 矛盾现象
- **H3K4me1通常在基因体富集**：与活跃转录相关
- **RdDM主要靶向转座子**：异染色质区域
- **矛盾**：为什么RDM15识别"活跃"标记却在异染色质发挥作用？

### 可能解释
1. **Pol V转录活性**：
   - Pol V转录的区域可能比沉默区域更"活跃"
   - H3K4me1可能标记Pol V转录位点

2. **特异性机制**：
   - RDM15可能通过与其他因子协同实现特异性
   - RXKme1 motif + 其他特征

3. **未知功能**：
   - H3K4me1在转座子区域的功能尚不清楚
   - 可能有新的生物学意义

## 未解决的问题

### 1. H3K4me1在RdDM靶位点的来源
**问题**：谁负责在转叶子上沉积H3K4me1？
**推测**：
- 可能是特定的组蛋白甲基转移酶（HMT）
- 可能与Pol V转录相关
- 需要进一步研究

### 2. 特异性识别问题
**问题**：RDM15如何区分RdDM靶位点的H3K4me1 vs 基因区的H3K4me1？
**可能机制**：
- 与其他染色质因子协同
- 识别额外的序列或结构特征
- 局部浓度差异

**审稿人关注**：Reviewer #3提出此问题，文章未完全解决

### 3. 与其他靶向机制的关系
**问题**：RDM15与SHH1、SUVH2/SUVH9是协同还是独立？
**需要研究**：
- 双突变体分析
- 靶位点重叠分析
- 功能冗余性测试

### 4. RDM15在基因区的功能
**问题**：RDM15在基因区H3K4me1位点有什么功能？
**发现**：ChIP-seq显示RDM15也在基因区富集
**推测**：可能有RdDM非依赖的功能

## 审稿人关注点

### 1. RdDM位点特异性
**问题**（Reviewer #3）："It is necessary to clarify how RDM15 specially recognizes RdDM loci with H3K4me1 but does not recognized other chromatin loci with H3K4me1."

**文章回应**：
- ChIP-seq显示RDM15与H3K4me1共定位
- 但未完全解决特异性问题

### 2. H3K4me1结合与功能的关系
**问题**（Reviewer #1）：H3K4me1结合是否对RDM15功能必需？

**文章回应**：
- 四突变体无法回补rdm15表型
- 证明H3K4me1结合必需

### 3. Pol V功能影响
**问题**（Reviewer #3）：RDM15如何影响Pol V功能？

**文章回应**：
- IGN25/IGN27转录水平降低
- 证明影响Pol V转录活性

## 对HLS1课题的启示

### 1. HLS1的染色质靶向
**问题**：HLS1如何被招募到弯钩相关基因？
**借鉴**：
- HLS1 ChIP-seq确定基因组结合位点
- 与H3K9ac/H3K27ac分布对比
- 寻找可能的招募因子

### 2. HLS1的底物特异性
**问题**：HLS1如何选择底物（弯钩相关基因）？
**借鉴**：
- 可能通过识别特定组蛋白标记
- 可能与其他因子协同
- 需要结构生物学研究

### 3. HLS1在弯钩形成通路中的位置
**问题**：HLS1在弯钩形成通路中的位置？
**借鉴**：
- 类似siRNA分类策略
- 分析上游标记（乙烯信号）vs 下游标记（弯钩发育基因）
- 确定通路位置

## 关键文献

### 本文
- Niu et al. (2021) Nat Commun 12:3367 [10.1038/s41467-021-23637-4]

### 对比文献
- Law et al. (2013) Cell [SHH1]
- Johnson et al. (2014) PNAS [SUVH2/SUVH9]
- Wierzbicki et al. (2009) Cell [Pol V功能]
- Matzke and Mosher (2014) Nat Rev Mol Cell Biol [RdDM综述]

## 交叉引用
- [[RDM15]]
- [[RdDM-pathway]]（Pol IV）
- [[NRPE3B]]（Pol V亚基）
- [[H3K4me1]]
- 
- 
- 
- 


## 🔗 相关条目

**RdDM 通路:**
- [[RdDM-pathway]]

**DNA 甲基化:**
- [[DNA-methylation]]
- [[CMT2]]
- [[CMT3]]

## 相关条目

- [[RDM15]]
- [[NRPE3B]]
- [[CMT2]]
- [[RdDM-pathway]]
- [[H3K4me1]]

