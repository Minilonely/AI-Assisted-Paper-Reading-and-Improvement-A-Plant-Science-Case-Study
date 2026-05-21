---
id: How-To-Prevent-Mutant-Quality-Issues
title: 如何预防突变体质量问题
source: 10.1038/s41467-021-26795-7
category: prevention-tactics
created: 2026-05-07
inlinks: 9
---

# 如何预防突变体质量问题

## 问题背景

MISSEN论文中RNAi株系出现21.21%三柱头表型，审稿人质疑脱靶效应。

## 预防策略

### 策略1：多株系验证

**最低要求**：
- ≥3个独立株系
- 不同构建来源
- 统计分析

**理想情况**：
- ≥5个独立株系
- CRISPR突变体验证
- T-DNA突变体验证
- 回补实验

### 策略2：脱靶预测

**RNAi脱靶预测**：
- 使用在线工具预测脱靶位点
- 检查基因家族成员
- 检查相似序列

**工具推荐**：
- si-Fi (http://labtools.ipk-gatersleben.de/)
- pssRNAit (https://plantgrn.noble.org/pssRNAit/)

### 策略3：相关性分析

**必做分析**：
- 测量表型强度
- 测量敲降效率
- 分析相关性
- 绘制散点图

**判断标准**：
| 相关性 | 解释 |
|--------|------|
| 正相关 | 提示非脱靶 |
| 无相关 | 可能脱靶 |
| 负相关 | 可能脱靶 |

### 策略4：异常表型记录

**必做记录**：
- 记录所有异常表型
- 统计异常比例
- 分析与敲降相关性
- 讨论可能机制

## MISSEN案例教训

### 问题
- RNAi株系21.21%三柱头
- 审稿人质疑脱靶

### 回应
- 分析5个株系
- 发现正相关
- 承认机制不明

### 教训
- 投稿前应分析相关性
- 应预测脱靶位点
- 应记录异常表型

## 预防措施

### 措施1：投稿前脱靶分析

**必做**：
- 预测脱靶位点
- 检查基因家族
- 设计特异性siRNA

### 措施2：投稿前相关性分析

**必做**：
- 分析表型-敲降相关性
- 绘制散点图
- 计算相关系数

### 措施3：多方法验证

**建议**：
- RNAi + CRISPR
- RNAi + T-DNA
- RNAi + 回补

## 质量检查清单

- [ ] 是否有≥3个独立株系？
- [ ] 是否预测脱靶位点？
- [ ] 是否分析表型-敲降相关性？
- [ ] 是否记录异常表型？
- [ ] 是否有其他方法验证？

## 相关Wiki

- [[How-To-Validate-RNAi-Off-Target]] - 审稿人视角
- [[How-To-Respond-To-RNAi-Off-Target]] - 作者回应
- [[MISSEN-lncRNA]] - RNAi案例

## 参考文献

1. Zhou et al. (2021) Nat Commun. 12:6525
2. Xu et al. (2006) Plant Cell 18:2391-2402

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

- [[h2a.w-2-mutant]]

## 相关条目

- [[How-To-Validate-RNAi-Off-Target]]
- [[How-To-Use-Double-Mutants]]
- [[MISSEN-lncRNA]]
- [[h2a.w-2-mutant]]
- [[How-To-Respond-To-RNAi-Off-Target]]

