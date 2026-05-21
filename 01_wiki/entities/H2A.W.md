---
title: H2A.W
aliases: [histone variant H2A.W, HTA6, HTA7, HTA12]
created: 2026-05-06
tags: [entity, histone-variant, heterochromatin, Arabidopsis]
source: 2021-The-histone-variant-H2AW-and-linker-histone-H1-NatComms
doi: 10.1038/s41467-021-22993-5
inlinks: 16
---

# H2A.W

## 基本信息

**类型**：组蛋白变体（Histone H2A variant）
**物种**：拟南芥（Arabidopsis thaliana）
**基因**：HTA6, HTA7, HTA12（三个isoform）
**定位**：异染色质特异性（constitutive heterochromatin）
**特征**：含SPKK motif（与H1竞争结合linker DNA）

## 核心功能

### 1. 异染色质特异性标记
- **特异性定位**：严格定位于组成性异染色质（pericentromeric regions）
- **与其他变体区分**：
  - H2A.Z：常染色质，与H3K27me3或H3K36me3相关
  - H2A.X：DNA损伤响应
  - Replicative H2A：基因体

### 2. 拮抗H1沉积
- **机制**：H2A.W和H1都含SPKK motif，竞争结合linker DNA
- **结果**：H2A.W缺失 → H1在异染色质增加 → 染色质可及性降低
- **生物学意义**：维持异染色质适度可及性，允许DNA甲基化维持

### 3. 促进non-CG DNA甲基化
- **通路**：CMT2（CHH）和CMT3（CHG）介导的甲基化
- **机制**：通过抑制H1过度沉积，维持CMT2/CMT3访问异染色质
- **位置特异性**：
  - Pericentromeric TEs：促进non-CG甲基化
  - Chromosome arms TEs：拮抗RdDM（DRM1/2依赖）

### 4. 核小体稳定性
- **体外实验**：H2A.W核小体稳定性介于H2A和H2A.Z之间
- **体内功能**：促进染色质压缩（chromocenter形成）

## 分子机制

### SPKK motif的关键作用

**序列特征**：
- H2A.W：含SPKK或SPKK-like motif
- H1：含SPKK motif
- H2A/H2A.X/H2A.Z：**不含**SPKK motif

**功能**：
- 结合linker DNA
- 竞争性抑制H1沉积
- 调控染色质可及性

### 与H1的拮抗-共调控模型

```
WT状态：
H2A.W存在 → 抑制H1过度沉积 → 维持适度可及性 → CMT2/CMT3可访问 → non-CG甲基化维持

h2a.w-2突变体：
H2A.W缺失 → H1沉积增加 → 可及性降低 → CMT2/CMT3访问受限 → non-CG甲基化降低

h1突变体：
H1缺失 → 可及性升高 → CMT2/CMT3访问增加 → non-CG甲基化升高

h1 h2a.w双突变体：
H2A.W和H1都缺失 → 可及性进一步升高 → non-CG甲基化进一步升高
```

**关键发现**：H2A.W和H1虽然竞争异染色质occupancy，但**共同调控**异染色质可及性和DNA甲基化

## 突变体表型

### h2a.w-1（错误材料）

**问题**：
- hta6-1 T-DNA插入导致染色体重排
- ~5 Mb缺失 + 易位到Chr5
- CMT3基因duplication

**表型**：
- 严重发育缺陷（**非H2A.W缺失所致**）
- CHG高甲基化（**CMT3 duplication所致**）

**教训**：T-DNA插入突变体可能有隐藏的染色体重排，需要验证

### h2a.w-2（正确材料）

**创建方法**：CRISPR-Cas9
- hta6-2：单碱基插入导致移码（+89 bp）
- Western blot验证H2A.W完全缺失

**表型**：
- **发育正常**（纠正前人错误结论）
- Chromocenter增大
- 异染色质可及性降低
- Pericentromeric TEs non-CG甲基化降低
- Chromosome arms TEs CHH甲基化升高

**回补实验**：
- HTA6 genomic construct（内源启动子）
- Partial rescue（chromocenter + 基因表达）
- 证明因果关系

## 审稿人关注点

### 机制验证类

**问题1**：H2A.W如何拮抗H1沉积？
- **审稿人**：Reviewer #1
- **关注点**：SPKK motif机制
- **文章回应**：H2A.W和H1都含SPKK motif，竞争结合linker DNA

**问题2**：H1增加是否是可及性降低的直接原因？
- **审稿人**：Reviewer #1, #2
- **关注点**：因果关系验证
- **文章回应**：创建h1 h2a.w双突变体，可及性进一步升高，证明H1是关键因子

**问题3**：H2A.X/H2A替代是否影响可及性？
- **审稿人**：Reviewer #1, #2
- **关注点**：替代变体的角色
- **文章回应**：无法完全排除，正在创建h2a.w h2a.x双突变体验证

### 方法学类

**问题4**：缺少回补实验
- **审稿人**：Reviewer #2 (Major concern #1)
- **关注点**：因果关系证明
- **文章回应**：补充HTA6回补实验，partial rescue

**问题5**：ChIP-seq数据质量
- **审稿人**：Reviewer #2
- **关注点**：数据可靠性
- **文章回应**：提供GEO访问 + 基因组浏览器截图 + 与已发表数据对比

### 数据解读类

**问题6**：DNA甲基化变化subtle
- **审稿人**：Reviewer #1
- **关注点**：H2A.W是否只是部分参与
- **文章回应**：明确指出H2A.W部分参与DNA甲基化通路

**问题7**：CHG与H3K9me2关系
- **审稿人**：Reviewer #1
- **关注点**：CHG降低但H3K9me2不变
- **文章回应**：SUVH4/5/6可能对可及性变化不敏感，或变化低于检测阈值

**问题8**：H2A.Z为何不变
- **审稿人**：Reviewer #1
- **关注点**：为何只有H2A.X/H2A替代
- **文章回应**：H2A.Z被CG甲基化排除，h2a.w-2中CG甲基化不变

## 与其他组蛋白变体的关系

| 变体 | 定位 | 功能 | 稳定性 | 与DNA甲基化关系 |
|------|------|------|--------|----------------|
| **H2A.W** | 异染色质 | 拮抗H1，维持可及性 | 中 | 促进non-CG甲基化 |
| **H2A.Z** | 常染色质 | 转录调控 | 低 | 拮抗DNA甲基化 |
| **H2A.X** | 全基因组 | DNA损伤响应 | 中 | 中性 |
| **H2A** | 基因体 | 复制相关 | 高 | 中性 |

## 对HLS1课题的启示

### 1. 突变体质量验证
- HLS1现有突变体是否有隐藏问题？
- 是否需要CRISPR创建新突变体？
- Western blot验证蛋白完全缺失

### 2. 染色质可及性分析
- HLS1缺失是否影响弯钩相关基因可及性？
- ATAC-seq分析弯钩形成过程
- 与H3K9ac/H3K27ac分布关联

### 3. 组蛋白变体/修饰替代
- HLS1缺失后是否有其他HAT补偿？
- ChIP-seq分析其他HAT在弯钩基因的分布
- 双突变体验证共调控

### 4. 纠错精神
- 如果发现前人结论有问题，勇敢纠正
- 系统验证，创建新材料
- 客观表述，不攻击前人

## 关键文献

### 本文
- Bourguet et al. (2021) Nat Commun 12:2683 [10.1038/s41467-021-22993-5]

### 前人研究（含错误）
- Yelagandula et al. (2014) Cell [h2a.w-1染色体重排]

### 相关机制
- Coleman-Derr and Zilberman (2012) [H2A.Z与CG甲基化]
- Zilberman et al. (2008) [H2A.Z排除机制]
- Bernatavichute et al. (2008) [pericentromeric定义]

## 交叉引用
- 
- 
- 
- [[CMT2]]
- [[CMT3]]
- 
- 


## 🔗 相关条目

**组蛋白相关:**
- [[H1-linker-histone]]

**相关概念:**
- [[heterochromatin]]
- [[Chromatin-Accessibility-Regulation]]

**审稿策略:**
- [[How-To-Request-Complementation]]

**回应策略:**
- [[How-To-Use-Double-Mutants]]


---

## 相关链接

- [[h2a.w-2-mutant]]

- [[Heterochromatin-Formation]] — Heterochromatin-Formation相关概念

## 相关条目

- [[How-To-Request-Complementation]]
- [[How-To-Use-Double-Mutants]]
- [[CMT2]]
- [[heterochromatin]]
- [[H1-linker-histone]]

