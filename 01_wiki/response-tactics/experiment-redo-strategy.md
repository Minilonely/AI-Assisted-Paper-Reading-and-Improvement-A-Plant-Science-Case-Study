inlinks: 6

# 彻底重做实验策略

## 策略定义

彻底重做实验策略是指当审稿人质疑核心数据可靠性时，作者采用更先进的方法、更大的样本量、更严格的质控重新进行实验，而非简单修补原有数据的回应策略。

## 适用场景

1. **核心数据被质疑**: 数据可靠性问题威胁主要结论
2. **方法学缺陷**: 原方法不足以支撑结论
3. **样本量不足**: 统计效力不够
4. **数据处理不规范**: 存在技术缺陷

## 典型应用案例（本研究）

### 审稿人质疑

**Reviewer #2, Comment 1**:
> "The DNA methylation changes are not significant enough to support their hypothesis. The methylation results in Fig. 1d, Fig. 3d, Fig. 4e, and Fig. 5f are misleading since the DNA methylation only occurs in several clones... Furthermore, subclones from PCR should be removed during bisulfite sequencing."

### 问题严重性评估

| 维度 | 严重程度 | 是否威胁核心结论 |
|------|---------|-----------------|
| 样本量不足 | ⭐⭐⭐⭐⭐ | 是 |
| 方法学缺陷 | ⭐⭐⭐⭐⭐ | 是 |
| 数据处理问题 | ⭐⭐⭐⭐ | 是 |
| 数据模式异常 | ⭐⭐⭐ | 部分 |

**结论**: 核心数据受到根本性质疑，简单修补无法解决。

### 作者应对措施

#### 措施1: 方法升级
- **原方法**: 克隆测序（Sanger法）
- **新方法**: Illumina高通量测序
- **优势**: 
  - 数据量大（覆盖度高）
  - 代表性强（全基因组）
  - 可重复性好

#### 措施2: 增加重复
- **重复次数**: 3次生物学重复
- **目的**: 提供统计可靠性

#### 措施3: 规范数据处理
- **处理**: 移除PCR亚克隆
- **目的**: 消除扩增偏差

#### 措施4: 数据公开
- **平台**: NCBI GEO
- **编号**: GSE188968
- **目的**: 增加透明度和可信度

### 应对效果

**Reviewer #2第二轮评价**:
> "The authors have successfully addressed all of my concerns"

**结果**: 完全解决质疑，论文接受。

## 策略优势分析

| 优势 | 说明 | 效果 |
|------|------|------|
| 根本解决 | 从源头解决问题 | ⭐⭐⭐⭐⭐ |
| 提升质量 | 新数据质量更高 | ⭐⭐⭐⭐⭐ |
| 增加可信度 | 高通量数据更可信 | ⭐⭐⭐⭐⭐ |
| 数据共享 | 增加透明度 | ⭐⭐⭐⭐ |

## 策略成本分析

| 成本类型 | 具体成本 | 估算 |
|---------|---------|------|
| 时间成本 | 实验设计+执行+分析 | 2-3个月 |
| 经济成本 | 高通量测序费用 | 高 |
| 人力成本 | 实验人员投入 | 中 |

## 与其他策略比较

| 策略 | 适用场景 | 成功率 | 成本 |
|------|---------|--------|------|
| **彻底重做** | 核心数据问题 | 高 | 高 |
| 增补数据 | 次要数据问题 | 中 | 中 |
| 文献论证 | 解释性问题 | 中 | 低 |
| 修改表述 | 表述问题 | 高 | 低 |

## 应用决策树

```
数据被质疑 → 是否核心数据？
    ├─ 是 → 是否方法学缺陷？
    │       ├─ 是 → 彻底重做实验 ★推荐
    │       └─ 否 → 增补数据
    └─ 否 → 是否可解释？
            ├─ 是 → 文献论证
            └─ 否 → 增补数据
```

## 实施要点

### 实施前
1. 评估问题严重性
2. 确定新方法选择
3. 设计实验方案
4. 预估时间和成本

### 实施中
1. 严格质控
2. 充分重复
3. 详细记录
4. 规范处理

### 实施后
1. 完整呈现结果
2. 与原数据对比
3. 数据公开共享
4. 更新图表和文字

## 相关Wiki

- [[data-reliability-questioning]]
- 
- [[high-throughput-priority]]

---

*分类: response-tactics*
*创建时间: 2026-05-07*
*论文: 2022-Geminiviruses-NatComms*


## 🔗 相关条目

**Response Tactics:**
- [[How-To-Respond-To-Methodology-Concerns]]
- [[How-To-Respond-To-Methodology-Challenge]]
- [[data-reanalysis]]

**审稿策略:**
- [[How-To-Question-Methodology]]
- [[Methodology-Question-Patterns]]

**预防措施:**
- [[How-To-Prevent-Methodology-Issues]]
- [[methodology-completeness]]

## 相关条目

- [[high-throughput-priority]]
- [[data-reliability-questioning]]
- [[methodology-completeness]]
- [[How-To-Prevent-Methodology-Issues]]
- [[Methodology-Question-Patterns]]

---

**创建日期**: 2026-05-21
