---
title: Spatial Averaging and Developmental Robustness (空间平均与发育稳健性)
aliases: [spatial averaging, 空间平均, 发育稳健性, developmental robustness]
created: 2026-05-14
tags: [concept, development, robustness, gene-expression-noise]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 11
---

# Spatial Averaging and Developmental Robustness (空间平均与发育稳健性)

## 基本定义

**定义**: 空间平均（spatial averaging）是指随着器官体积增大和细胞数目增多，单细胞水平的随机基因表达噪声在细胞群体中被统计平均化，从而在组织尺度上产生稳健的统一模式的现象。

**特征**:
- 不改变细胞水平的噪声幅度
- 通过增加"样本数"（细胞数）稀释随机性对宏观模式的影响
- 是发育稳健性的一种被动（passive）缓冲机制
- 与主动调控（如反馈回路、分子过滤）形成互补

## 在本研究中的发现

### 观察背景
- DR5报告子在花分生组织中的表达在细胞水平持续受胞内分子噪声影响（η_int不变）
- 但全局DR5模式从阶段1a到2c越来越稳健（CV从~0.7降至~0.2）
- 上表皮细胞数从~100（阶段1a）增至~350（阶段2c）
- 这三者相结合提示：细胞数增加→噪声被空间平均→模式稳健

### 核心实验验证
- **Oryzalin处理**（微管解聚→抑制细胞分裂）：上表皮细胞数减少59%
  - 全局DR5模式CV从0.86升至1.06（p=0.0022）
  - 胞外噪声（p=0.561）、胞内噪声（p=0.356）均无显著变化
  - 有些本该有生长素极大值的萼片原基区域完全没有DR5表达的细胞（Fig 7d）
  - 致论证：细胞数减少→空间平均能力下降→全局模式变差
- **Hydroxyurea处理**（抑制DNA合成→细胞周期阻滞）：细胞数减少33%
  - 全局模式CV增加11%，趋势一致（Supp Fig 8）

### 机制图解
```
阶段1a (~100细胞)：
  [高] [低] [高] [低]  ← 细胞随机表达
   ↓   ↓   ↓   ↓
  总体模式：随机斑块，芽间高度变异

阶段2c (~350细胞)：
  [高][低][高][低][低][高][低][高][低][低][高]...
   ↓   ↓   ↓   ↓
  在四个萼片区域：总有细胞表达
  在边界区域：少数细胞表达被稀释
  总体模式：四个稳健极大值
```

## 批判性思考

### 潜在问题
- ⚠️ Oryzalin不仅减少细胞数，也影响微管→可能改变细胞极性和信号转导，独立于细胞数效应
- ⚠️ Hydroxyurea效果较弱（33%减少vs Oryzalin 59%），不显著但趋势一致
- ⚠️ 空间平均不能解释为何四个极大值恰好出现在萼片位置——需要额外位置信息

### 需要进一步验证
- 在自然发育过程中直接追踪细胞数增加与模式稳健化的时序关系
- 在其他器官（叶原基、根尖）中验证空间平均机制的普遍性
- 探索空间平均与主动调控（如反馈回路）的相对贡献

## 交叉引用
- [[auxin-signaling-canalization|生长素信号的通道化]] — 空间平均的具体表现
- [[intrinsic-vs-extrinsic-noise|胞内噪声与胞外噪声]] — 空间平均的对象
- [[DR5-reporter|DR5报告子]] — 空间平均验证的工具
- [[conditioned-noise-calculation|条件化噪声计算]] — 区分噪声与确定性信号的方法

## 相关条目

### 同集群条目
- [[stochastic-gene-expression]] — 随机基因表达
- [[stochastic-gene-expression-auxin]] — 生长素随机表达
- [[intrinsic-vs-extrinsic-noise]] — 内在vs外在噪声
- [[spatial-averaging-robustness]] — 空间平均与发育稳健性
- [[DR5-reporter]] — DR5报告子
- [[R2D2-reporter]] — R2D2报告子
### 跨集群连接
- [[stochastic-gene-expression]] — 随机基因表达（根目录）
- [[Intrinsic-Noise]] — 内在噪声
- [[Extrinsic-Noise]] — 外在噪声
- [[AHP6]] — AHP6基因
- [[DOF5.8]] — DOF5.8基因

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4
2. Hong et al. (2016) Dev Cell 38:15-32. (空间平均在细胞生长中的应用)
3. Roeder (2018) Curr Opin Plant Biol 41:8-15. (植物发育中的随机性综述)
