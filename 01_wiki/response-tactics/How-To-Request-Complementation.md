---
title: 如何要求回补实验验证
aliases: [complementation-test-requirement, 回补实验必要性]
created: 2026-05-06
tags: [reviewer-tactics, complementation, causality, validation]
source: 2021-The-histone-variant-H2AW-and-linker-histone-H1-NatComms
doi: 10.1038/s41467-021-22993-5
inlinks: 11
---

# 如何要求回补实验验证

## 审稿人提问模式

### 直接要求型

**典型表述**：
> "Functional complementation of the original h2a.w-1 triple mutant was missing in the Cell report and now a functional complementation of the new h2a.w-2 triple mutant is missing in this report. I'm not sure about the rationale of not presenting or not conducting complementation experiments, but in my opinion this manuscript should only be published when successful complementation can be shown."

**特征**：
- 明确指出回补实验缺失
- 强调"should only be published when"
- 给出参考文献（Kumar and Wigge, 2010 Cell）

### 间接质疑型

**典型表述**：
> "It's really surprising and unfortunate that the original report in Cell has no complementation data which would have clearly indicated that there is an issue with the hta6-1 allele."

**特征**：
- 指出前人缺失回补实验
- 暗示当前文章也应该有
- 强调回补实验的诊断价值

## 何时必须要求回补实验

### 场景1：纠正前人错误

**特征**：
- 文章声称前人结论错误
- 创建新突变体纠正
- 需要证明新突变体表型确实由目标基因缺失导致

**审稿策略**：
- **必须要求回补实验**
- 强调"纠正前人错误"类文章的特殊要求
- 参考本文Reviewer #2的做法

**理由**：
- 前人错误可能源于突变体问题
- 新突变体也可能有问题
- 回补实验是证明因果关系的金标准

### 场景2：null突变体表型subtle

**特征**：
- null突变体表型轻微
- 质疑是否真的由目标基因缺失导致

**审稿策略**：
- 要求回补实验证明因果关系
- 检测关键表型（不需要完全回补）

**理由**：
- 表型subtle可能是背景变异导致
- 回补实验排除背景变异干扰

### 场景3：关键机制验证

**特征**：
- 文章声称某基因调控某机制
- 缺少遗传证据

**审稿策略**：
- 要求回补实验或双突变体分析
- 验证机制特异性

### 场景4：T-DNA插入突变体

**特征**：
- 使用T-DNA插入突变体
- 可能有染色体重排

**审稿策略**：
- 要求验证插入位点完整性
- 要求回补实验或CRISPR新突变体

**理由**：本文发现h2a.w-1有染色体重排

## 回补实验的标准

### 完全回补（Full rescue）

**定义**：回补株表型完全恢复到WT水平

**要求**：
- 所有检测表型完全恢复
- 统计学上与WT无差异

**适用场景**：单基因功能研究

### 部分回补（Partial rescue）

**定义**：回补株表型部分恢复，介于突变体和WT之间

**要求**：
- 关键表型显著改善
- 统计学上与突变体有差异

**适用场景**：
- 多基因冗余
- 剂量效应
- 时间窗口限制

**本文案例**：
- HTA6 genomic construct回补h2a.w-2
- Chromocenter decompaction部分恢复
- 基因表达部分恢复
- **审稿人接受partial rescue**

### 回补实验设计要点

#### 1. 启动子选择

**内源启动子**（推荐）：
- 克隆基因组片段（包含内源启动子）
- 保证表达水平和时空模式正确
- 本文使用HTA6 genomic construct

**组成型启动子**（慎用）：
- 35S, Ubiquitin等
- 可能overexpression
- 表达水平不自然

#### 2. 检测表型选择

**关键表型**：
- 文章声称的主要表型
- 与机制直接相关的表型

**本文案例**：
- Chromocenter decompaction（染色质结构）
- 基因表达（转录调控）

#### 3. 对照设置

**必需对照**：
- WT（阳性对照）
- 突变体（阴性对照）
- 回补株（实验组）

**统计分析**：
- 回补株 vs 突变体（显著改善）
- 回补株 vs WT（部分或完全恢复）

## 作者如何回应回补实验要求

### 策略1：补充回补实验（最佳）

**做法**：
- 快速创建回补株
- 检测关键表型
- 展示partial或full rescue

**本文案例**：
```
We introduced a HTA6 genomic construct under control of the endogenous HTA6 promoter 
in the h2a.w-2 triple mutant and used these lines to quantify chromocenter decompaction 
and transcript accumulation at selected genes upregulated in h2a.w-2 mutants.

We found that the HTA6 genomic construct partially rescued the defects in heterochromatin 
condensation and gene expression provoked by the h2a.w-2 mutations.
```

**效果**：✓ 审稿人满意

### 策略2：解释为何无法回补（次选）

**合理理由**：
- 基因过大无法克隆
- 时间限制（需要多代杂交）
- 技术限制（无法转化）

**注意**：
- 需要充分理由
- 审稿人可能不接受
- 最好还是补充实验

### 策略3：提供其他遗传证据（替代）

**替代证据**：
- CRISPR创建多个独立突变体
- 双突变体分析
- 剂量效应分析

**适用场景**：回补实验技术困难

## 审稿人如何评估回补实验

### 评估标准

#### 1. 实验设计是否合理

**检查点**：
- [ ] 启动子是否正确（内源 vs 组成型）
- [ ] 检测表型是否关键
- [ ] 对照是否完整
- [ ] 统计分析是否规范

#### 2. 回补效果是否可信

**检查点**：
- [ ] 表型改善是否显著
- [ ] 多个独立转化株是否一致
- [ ] 是否排除位置效应

#### 3. Partial rescue是否可接受

**判断标准**：
- 关键表型显著改善 → 可接受
- 改善不显著 → 不可接受
- 需要解释为何partial（冗余、剂量、时间）

## 参考案例

### 成功案例

**本文**：
- HTA6 genomic construct回补h2a.w-2
- Partial rescue
- Reviewer #2: "Although it only shows a partial rescue the new complementation data is acceptable."

**Kumar and Wigge (2010) Cell**：
- HTA11:HTA11-GFP回补hta9 hta11
- 完全回补
- 审稿人引用作为正面案例

### 失败案例（教训）

**Yelagandula et al. (2014) Cell**：
- h2a.w-1突变体无回补实验
- 实际有染色体重排
- 本文发现错误

**教训**：无回补实验的突变体研究不可靠

## 对HLS1课题的启示

### HLS1突变体验证

**问题**：
- HLS1现有突变体是否有验证？
- 是否需要回补实验？
- HLS1回补是否恢复弯钩表型？

**建议**：
- 创建HLS1回补株
- 检测弯钩形成、基因表达、H3K9ac水平
- 证明因果关系

### HLS1寡聚化突变体

**问题**：
- 寡聚化缺失突变体是否需要回补？
- 如何区分HAT活性 vs 寡聚化功能？

**建议**：
- 创建HLS1 HAT-dead回补株
- 创建HLS1 oligomerization-defective回补株
- 分别检测表型

## 关键文献

### 本文
- Bourguet et al. (2021) Nat Commun 12:2683 [10.1038/s41467-021-22993-5]

### 回补实验正面案例
- Kumar and Wigge (2010) Cell [HTA11回补]

### 回补实验缺失反面案例
- Yelagandula et al. (2014) Cell [h2a.w-1无回补，有染色体重排]

## 交叉引用
- [[How-To-Prevent-Mutant-Quality-Issues]]
- [[How-To-Use-Double-Mutants]]
- [[How-To-Ask-Mechanism-Validation]]


## 🔗 相关条目

**回补实验策略链:**
- [[How-To-Request-Complementation]]
- [[How-To-Use-Double-Mutants]]
- [[How-To-Prevent-Mutant-Quality-Issues]]

**相关概念:**
- [[heterochromatin]]
- [[DNA-methylation]]


---

## 相关链接

- [[H2A.W]]

- [[H1-linker-histone]]

- [[CMT3]]

- [[CMT2]]

## 相关条目

- [[H2A.W]]
- [[CMT2]]
- [[How-To-Use-Double-Mutants]]
- [[H1-linker-histone]]
- [[CMT3]]

