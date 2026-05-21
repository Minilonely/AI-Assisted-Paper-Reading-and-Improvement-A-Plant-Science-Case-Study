---
title: Population Genetics Analysis Pitfalls
aliases: [群体遗传学分析陷阱, population-genetics-pitfalls]
source_paper: multiple
tags: [population-genetics, methodology, pitfalls]
created: 2026-05-10
inlinks: 4
---

# Population Genetics Analysis Pitfalls (群体遗传学分析陷阱)

## 问题背景

群体遗传学分析涉及复杂的统计方法和进化假设，容易陷入各种分析陷阱。本文总结常见错误和预防措施。

## 常见陷阱

### 陷阱1: 忽略群体结构

**问题描述**:
- 未考虑群体分层（population stratification）
- 导致假阳性选择信号

**案例**:
- 群体间存在亚结构
- 直接计算FST检测选择
- 亚结构导致的FST升高被误判为选择

**解决方案**:
- 使用PCA或STRUCTURE分析群体结构
- 使用混合模型控制群体结构（如LFMM）
- 使用Bayescan等对群体结构不敏感的方法

### 陷阱2: 混淆选择类型

**问题描述**:
- Bayescan负alpha值既可能是平衡选择，也可能是净化选择
- 未区分两者导致错误结论

**案例**:
- 检测到负alpha值
- 直接解释为平衡选择
- 实际可能是净化选择

**解决方案**:
- 使用MAF分析区分（详见[[purifying-vs-balancing-selection-discrimination]]）
- 检查非同义vs同义突变频率
- 可视化验证

### 陷阱3: 低频变异误判

**问题描述**:
- 低频变异检测能力有限
- 假阴性率高

**案例**:
- 研究关注低频变异
- 使用Bayescan检测
- 检测力不足导致假阴性

**解决方案**:
- 使用MAF过滤（如MAF > 0.05）
- 增加样本量
- 使用对低频变异敏感的方法

### 陷阱4: 多重检验校正不足

**问题描述**:
- 全基因组扫描涉及数千次检验
- 未校正导致假阳性泛滥

**案例**:
- 检测10,000个SNPs
- 使用p < 0.05作为阈值
- 期望假阳性数 = 500个

**解决方案**:
- 使用FDR控制（BH方法）
- 报告校正后p值
- 使用更严格的阈值（如q < 0.01）

### 陷阱5: 参考基因组偏差

**问题描述**:
- 参考基因组可能不代表研究群体
- 导致比对偏差和假阳性

**案例**:
- 使用异源参考基因组
- 某些区域比对率低
- 比对率差异被误判为选择

**解决方案**:
- 使用同源参考基因组
- 检查比对率分布
- 过滤比对率异常区域

### 陷阱6: 连锁不平衡影响

**问题描述**:
- 连锁位点不独立
- 导致选择信号膨胀

**案例**:
- 检测到选择热点
- 实际是连锁位点
- 选择只作用于一个位点

**解决方案**:
- 使用LD修剪（r² < 0.2）
- 报告LD区块
- 使用单倍型分析

### 陷阱7: 样本量不足

**问题描述**:
- 样本量小导致统计检验力不足
- 结果不稳定

**案例**:
- 每个群体只有5个个体
- FST估计不精确
- 选择检测假阴性

**解决方案**:
- 每个群体≥10个体（推荐≥20）
- 使用bootstrap估计置信区间
- 报告统计检验力

## 预防措施清单

### 数据收集阶段

- [ ] 确定足够样本量（每群体≥10）
- [ ] 选择合适的参考基因组
- [ ] 记录采样地点和时间

### 数据处理阶段

- [ ] 质量过滤（缺失率、MAF）
- [ ] LD修剪（如需要）
- [ ] 检查比对率分布

### 分析阶段

- [ ] 分析群体结构（PCA/STRUCTURE）
- [ ] 选择合适的方法（考虑群体结构）
- [ ] 多重检验校正
- [ ] 区分选择类型

### 结果解释阶段

- [ ] 检查候选位点是否合理
- [ ] 验证结果（独立数据集或方法）
- [ ] 讨论局限性

## 案例分析

### 案例: TE下游选择信号检测

**论文**: Transposable elements maintain genome-wide heterozygosity (Nat. Comms. 2022)

**潜在陷阱及应对**:

1. **群体结构陷阱**
   - 应对: 使用Bayescan（对群体结构不敏感）
   - 验证: PCA分析显示北美和欧洲群体分化

2. **选择类型混淆陷阱**
   - 应对: MAF分析区分净化选择与平衡选择
   - 结果: 97.4%负alpha SNPs为平衡选择

3. **多重检验陷阱**
   - 应对: FDR控制（q < 0.05）
   - 结果: 295个候选SNPs（从5935个）

4. **参考基因组偏差陷阱**
   - 应对: 使用A. lyrata参考基因组（同源）
   - 验证: 检查TE islands和重复插入模式

## 相关Wiki

- [[purifying-vs-balancing-selection-discrimination]] - 选择类型区分
- [[Selection-Signal-Detection-Methods]] - 方法选择
- [[GLMM-model-design-specification]] - 统计模型规范

---

**字数**: 900字
**创建时间**: 2026-05-10
**最后更新**: 2026-05-10

## 相关条目

- [[Selection-Signal-Detection-Methods]]
- [[GLMM-model-design-specification]]
- [[purifying-vs-balancing-selection-discrimination]]

