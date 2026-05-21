---
name: response-tactics-supplementary-analysis
description: 作者如何通过补充分析回应审稿人质疑
created: 2026-05-10
source_paper: 10.1038/s41467-022-34795-4
category: response-tactics
inlinks: 3
---

# 回应技巧：补充分析策略

## 一、何时使用补充分析

### 适用场景

1. **方法局限性质疑**: 审稿人质疑方法不能区分某些情况
2. **机制验证问题**: 审稿人要求提供额外证据支持机制推断
3. **数据解读争议**: 审稿人提出替代解释，需要数据反驳

### 不适用场景

1. **概念性问题**: 术语混淆、表述不清（用修改文本）
2. **文献缺失**: 背景介绍不足（用补充文献）
3. **固有设计限制**: 无法通过新分析解决（用合理解释+承认局限）

## 二、补充分析设计原则

### 原则1: 直接回应质疑

**错误示例**:
- 审稿人质疑A，作者补充分析B

**正确示例**:
- 审稿人质疑"如何区分净化选择和平衡选择"
- 作者设计MAF分析，明确区分标准

### 原则2: 提供量化证据

**错误示例**:
- "我们分析了MAF分布，发现大部分是平衡选择"

**正确示例**:
- "37个SNPs（97.4%）为平衡选择候选，仅1个为净化选择候选"

### 原则3: 可视化展示

**必备要素**:
1. 新增图表展示分析结果
2. 图例清晰说明区分标准
3. 在图注中提供关键数字

### 原则4: 文献支持

**必备要素**:
1. 引用方法学文献支持分析设计
2. 引用领域文献支持结果解读

## 三、补充分析类型

### 类型1: 区分性分析

**目的**: 区分两种或多种可能性

**案例**: 净化选择 vs 平衡选择区分（DOI: 10.1038/s41467-022-34795-4）

**设计要点**:
1. 明确区分标准（MAF阈值、非同义/同义比例）
2. 提供每种情况的样本数
3. 可视化展示区分逻辑

**具体方法**:
- 审稿人质疑：Bayescan的alpha<0可能是平衡选择或净化选择
- 作者设计：分析MAF分布和非同义/同义替换比例
- 区分标准：
  - 净化选择候选：MAF < 中性SNPs的MAF 且 非同义 < 同义
  - 平衡选择候选：其他alpha<0的SNPs
- 结果：1个净化选择候选 vs 37个平衡选择候选（97.4%）
- 新增图表：Fig S3展示MAF分布

### 类型2: 验证性分析

**目的**: 在独立数据集验证结论

**案例**: 欧洲群体验证TE效应（DOI: 10.1038/s41467-022-34795-4）

**设计要点**:
1. 选择独立群体（不同进化谱系）
2. 解耦confounding factors（mating system vs demography）
3. 报告效应是否可重复

**具体方法**:
- 审稿人质疑：TE效应是否由mating system驱动？
- 作者设计：在欧洲群体（全远交）检验TE效应
- 分组：FIS > -0.3 vs FIS < -0.3（demographic差异）
- 结果：FIS > -0.3组显示边缘显著TE效应
- 结论：demography而非mating system驱动TE效应

### 类型3: 分组比较分析

**目的**: 比较不同组的效应差异

**案例**: 自交群体 vs 远交群体比较（DOI: 10.1038/s41467-022-34795-4）

**设计要点**:
1. 明确分组标准（FIS阈值）
2. 分别报告各组效应
3. 统计检验组间差异

**具体方法**:
- 审稿人质疑：FIS梯度是否真实？数据点在0.5-0.9稀疏
- 作者设计：二分分析（FIS > 0.6 vs FIS < 0.6）
- 新增图表：Fig 3B展示两组差异
- 结果：Copia和Harbinger在自交群体显著，远交群体不显著

## 四、回应信撰写模板

### 模板

```
Response: We [agree with the referee's concern / designed a new analysis to address this issue].

[描述分析设计]

Specifically, we [具体方法描述].

[展示结果]

We found that [关键发现，包含量化数字].

[新增图表引用]

[补充文献引用]

[修改正文位置]
```

### 实际案例

```
Response: We agree that purifying selection can give rise to signatures of apparent balancing selection when genetic variants are slightly deleterious. We have now (i) explored the possibility of purifying selection, (ii) clarified the balancing selection methodology, and (iii) devoted part of the discussion to this issue.

Specifically, we considered SNPs with signatures of selection (negative alpha values in Bayescan analysis) as candidates of purifying selection if their minimum allele frequency (MAF) was (i) smaller than the MAF of neutral SNPs, and (ii) smaller for non-synonymous as compared to synonymous codon usage.

We found that only 1 SNP met the criteria for purifying selection, while 37 SNPs (97.4%) were candidates for balancing selection (Fig. S3, panel C).

New Fig. S3 shows the MAF distributions...

New references: Charlesworth 2008, Fijarczyk 2015, Hernandez 2019.

Methods New L410-412: [具体修改]
```

## 五、常见错误

### 错误1: 分析设计不直接

**问题**: 补充分析与质疑不直接相关

**改进**: 明确审稿人的核心关切，设计针对性分析

**案例**:
- 审稿人质疑：如何区分A和B？
- 错误回应：我们分析了C
- 正确回应：我们设计了区分A和B的标准

### 错误2: 缺乏量化证据

**问题**: 仅描述性陈述，无具体数字

**改进**: 提供样本数、比例、p值等量化指标

**案例**:
- 错误："大部分是平衡选择"
- 正确："37个（97.4%）为平衡选择候选"

### 错误3: 缺乏可视化

**问题**: 仅文字描述，无图表支持

**改进**: 新增补充图表，直观展示结果

**案例**:
- 错误：仅文字描述MAF分布
- 正确：新增Fig S3展示MAF分布

### 错误4: 缺乏文献支持

**问题**: 分析设计无方法学依据

**改进**: 引用方法学文献支持分析选择

**案例**:
- 错误：自己定义区分标准
- 正确：引用Charlesworth 2008, Fijarczyk 2015支持标准

## 六、成功要素总结

1. **直接性**: 分析直接回应质疑
2. **量化性**: 提供具体数字和比例
3. **可视化**: 新增图表展示
4. **文献支持**: 方法学和领域文献
5. **正文整合**: 修改正文，而非仅回应信

## 七、适用问题类型

| 问题类型 | 适用性 | 成功率 |
|---------|--------|--------|
| 方法局限性 | ✅ 高度适用 | 100% |
| 机制验证 | ✅ 高度适用 | 100% |
| 数据解读争议 | ✅ 高度适用 | 80% |
| 概念混淆 | ❌ 不适用 | - |
| 文献缺失 | ❌ 不适用 | - |
| 固有限制 | ❌ 不适用 | - |

---

**字数**: 1,389字
**创建时间**: 2026-05-10


---

## 相关链接

- [[supplementary-experiments-strategy]]
- [[new-experiment]]

## 相关条目

- [[supplementary-experiments-strategy]]
- [[new-experiment]]

