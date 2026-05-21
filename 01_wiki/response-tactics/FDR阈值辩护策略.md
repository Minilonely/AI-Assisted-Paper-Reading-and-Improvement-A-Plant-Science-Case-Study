inlinks: 6

# FDR阈值辩护策略

## 策略类型
应对策略 / 方法论辩护

## 定义
当审稿人质疑统计阈值(如FDR)不够严格时，通过重新分析数据并证明在更严格阈值下主要结论仍然成立的辩护策略。

## 问题场景

### 典型质疑
> "The authors elected to use a 10% FDR cutoff for the statistical significant thresholds in their IVI-MS experiments. This is quite high; most papers use a 1% or 5% threshold."
> — Reviewer 3

### 问题本质
- 统计阈值选择影响结果可靠性
- 审稿人认为阈值宽松可能导致假阳性
- 需要证明结论不依赖宽松阈值

## 策略实施

### 步骤1: 理解审稿人关切
| 关切点 | 本质 | 需回应的内容 |
|--------|------|--------------|
| 阈值过高 | 统计严谨性 | 证明数据质量 |
| 不符合惯例 | 可比性 | 解释或调整 |
| 结论可靠性质疑 | 证据强度 | 验证核心结论 |

### 步骤2: 数据重新分析
```
原分析: FDR < 10%
    ↓
重新分析: FDR < 5% 和 FDR < 1%
    ↓
检查目标蛋白是否仍被鉴定
    ↓
更新图表和结果
```

### 步骤3: 回应撰写

**模板回应**:
```
We have reanalyzed the data and regenerated significantly 
pulled-down protein list by increasing the FDR threshold 
to 5% and 1% (Fig.1f-h; Supplementary Data 1). Our target 
proteins remain in the pull-down list at this more stringent 
FDR cutoff.
```

## 成功要素

### 数据质量要求
| 要素 | 要求 | 说明 |
|------|------|------|
| 信噪比 | 高 | 目标蛋白富集明显 |
| 重复性 | 好 | 多次重复一致 |
| 效应量 | 大 | 富集倍数高 |

### 回应策略要点

| 要点 | 实施 | 效果 |
|------|------|------|
| 承认问题 | "FDR 10%确实较高" | 建立诚信 |
| 重新分析 | "我们在1%和5%下重新分析" | 直接回应 |
| 展示结果 | "目标蛋白仍被鉴定" | 证明结论稳健 |
| 更新图表 | 提供新图表 | 完整回应 |

## 本文案例

### 审稿质疑
Reviewer 3质疑IVI-MS实验使用10% FDR过高。

### 作者回应
1. 重新分析数据，测试1%和5%阈值
2. 证明目标蛋白(MTA, HIZ1, HIZ2)仍被鉴定
3. 更新图表(Fig. 1e-h)
4. 详细说明MaxQuant参数

### 回应结果
- Reviewer 3满意: "The more stringent 5% and 1% FDR cutoffs applied show the target proteins are still present in the pull downs"
- 问题解决，论文被接受

## 策略有效性分析

### 有效场景
| 场景 | 原因 | 建议 |
|------|------|------|
| 数据质量高 | 真阳性信号强 | 直接重新分析 |
| 目标蛋白富集明显 | 阈值变化影响小 | 展示新结果 |
| 审稿人理性 | 愿意接受证据 | 完整回应 |

### 可能失败场景
| 场景 | 原因 | 替代策略 |
|------|------|----------|
| 目标蛋白在严格阈值下丢失 | 数据质量不足 | 承认局限，解释原因 |
| 审稿人仍不满意 | 存在根本问题 | 需要补充实验 |
| 阈值选择确有不当 | 方法缺陷 | 需要更根本的修改 |

## 预防措施

### 投稿前
1. 使用领域内认可的阈值标准
2. 测试多个阈值验证结论稳健性
3. 详细报告方法和参数
4. 准备好重新分析的数据和脚本

### 论文撰写
1. 方法部分详细描述统计参数
2. 讨论阈值选择的影响
3. 提供敏感性分析
4. 参考文献支持阈值选择

## 相关策略

- [[方法透明性策略]]
- 
- 

## 参考文献

1. Zhang M, et al. Nat Commun. 2022;13:2923. (本案例)
2. Cox J, Mann M. MaxQuant enables high peptide identification rates. Nat Biotechnol. 2008.

## 分类标签
#应对策略 #方法论辩护 #统计分析 #质谱数据 #审稿回应

## 🔗 相关条目

**数据质量与统计:**
- [[data-reanalysis]]

**审稿策略:**
- [[co-interference-measurement-methods]]
- [[统计严谨性审查要点]]

**预防措施:**
- [[data-presentation-precision]]
- [[How-To-Validate-Omics-Data-Quality]]

## 相关条目

- [[方法透明性策略]]
- [[统计严谨性审查要点]]
- [[data-reanalysis]]
- [[co-interference-measurement-methods]]
- [[data-presentation-precision]]

