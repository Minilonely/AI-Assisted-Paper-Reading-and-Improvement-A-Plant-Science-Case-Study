---
title: WGD Establishment Rate (WGD建立率)
aliases: [WGD建立率, Polyploid establishment rate]
created: 2026-05-11
tags: [concept, evolution, statistics]
source: 2026-Cell-polyploids-environmental-upheaval
doi: 10.1016/j.cell.2026.04.008
inlinks: 6
---

# WGD Establishment Rate (WGD建立率)

## 基本定义

**定义**: 单位时间、单位谱系的WGD事件数，衡量多倍体在进化历史中的建立频率。

**特征**:
1. 时间维度：随时间变化
2. 谱系维度：不同分类群差异
3. 环境维度：与环境因素关联

**⚠️ 定义模糊点**: "建立"是指WGD发生还是多倍体存活？两者生物学意义不同。

## 在本研究中的发现

### 计算方法

```
WGD建立率 = WGD事件数 / (谱系数 × 时间窗口)
```

### 时间趋势

- **负相关**: 与物种丰富度呈强负相关（R²=0.27-0.82, p<0.0001）
- **早期高**: 早白垩世WGD建立率高（物种少）
- **晚期低**: 新近纪WGD建立率低（物种多）

### 峰值检测

- **10个峰值**: LOESS残差分析发现10个WGD峰值
- **6个显著**: Monte Carlo分析显示6个峰值超过95% CI
- **时间聚类**: 峰值聚类于环境动荡期

## 分子功能/机制

```
物种丰富度低
    ↓
竞争强度低？
    ↓
多倍体建立机会高？
    ↓
WGD建立率高

环境动荡
    ↓
生态位开放/灭绝
    ↓
多倍体优势显现？
    ↓
WGD建立率峰值
```

**⚠️ 机制未验证**: 竞争减少、多倍体优势等假设缺乏直接证据。

## 批判性思考

### 潜在问题

- ⚠️ **定义模糊**: "建立"指发生还是存活？可能混淆
- ⚠️ **检测偏差**: 古老WGD信号可能丢失，导致晚期建立率低估
- ⚠️ **相关性≠因果性**: 与物种丰富度负相关可能反映检测偏差而非真实生物学
- ⚠️ **时间窗口选择**: R²变化大（0.27-0.82），窗口选择影响结果

### 需要进一步验证

- "建立"的精确定义是什么？
- 是否存在检测偏差？
- 控制分类群后趋势是否依然存在？
- 竞争强度的直接测量？

## 实验方法

### 计算方法
- **时间窗口**: 不同窗口大小（影响R²）
- **谱系计数**: 系统发育树分支数
- **事件计数**: WGD事件数

### 峰值检测方法
- **LOESS**: 局部加权回归平滑
- **高斯混合模型**: 拟合多个峰值
- **Monte Carlo**: 随机化检验显著性

### 统计检验
- **线性回归**: WGD率 vs 物种丰富度
- **Monte Carlo随机化**: 时间聚类显著性
- **置信区间**: 95% CI阈值

## 交叉引用

- [[Polyploidy-WGD]] — WGD实体
- [[Lineage-diversity-dependence]] — 谱系多样性依赖
- [[Monte-Carlo-randomization-test]] — 统计检验方法
- [[Environmental-upheaval-WGD-coupling]] — 环境耦合

## 相关条目

### 同集群条目
- [[ploidy-size-relationship]] — 倍性-大小关系
- [[WGD-establishment-rate]] — WGD建立率
- [[Polyploidy-WGD]] — 全基因组复制
- [[Transposable-Elements]] — 转座子
### 跨集群连接
- [[Compensation-mechanism]] — 补偿机制
- [[Karyoplasmic-ratio]] — 核质比
- [[heterosis]] — 杂种优势

## 参考文献

1. Chen et al. (2026) Cell — 本文
2. Fawcett et al. (2009) PNAS — 早期WGD率研究
3. Van de Peer et al. (2020) Nat Plants — WGD频率分析