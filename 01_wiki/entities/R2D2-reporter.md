---
title: R2D2 Reporter (生长素感知R2D2报告子)
aliases: [R2D2, 生长素感知报告子, auxin perception reporter, DII-mDII]
created: 2026-05-14
tags: [entity, reporter, auxin, perception]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 8
---

# R2D2 Reporter (生长素感知R2D2报告子)

## 基本定义

**定义**: R2D2（RPS5A::mDII-ntdTomato RPS5A::DII-n3×VENUS）是基于DII-mDII比值报告生长素感知的双荧光报告子系统。

**工作原理**:
- DII（Aux/IAA的Domain II）介导生长素依赖的蛋白降解 → TIR1/AFB感知生长素时，DII被降解
- mDII（突变的不可降解DII）作为内参
- mDII/DII比值越高 → 生长素感知越强（更多Aux/IAA被降解）
- 由组成型启动子RPS5A驱动，不受生长素信号本身调控

## 在本研究中的发现

### 表达模式稳健
- R2D2在花分生组织中呈现典型的、可重复的模式（Fig 3b）
- 阶段1a：隐苞片中低比值
- 阶段1b：近轴中央区
- 阶段2a：两个侧生花被
- 阶段2b：四个花被原基
- 阶段2c：内部轮生原基

### 关键对比：R2D2 vs DR5
- R2D2的芽间模式变异（CV）仅为DR5的一半（Fig 3e,f）
- 尤其是阶段1a芽的近轴中央区：R2D2均匀低比值，DR5有随机高表达斑块
- → 生长素感知层面几乎无噪声，噪声主要来自下游基因转录

## 批判性思考
- ⚠️ R2D2的RPS5A启动子是组成型的，本身噪声特性可能与DR5不同，但不影响mDII/DII比值的横向比较
- ⚠️ DII降解动力学（半衰期、成熟时间）可能影响比值的精确度

## 交叉引用
- [[DR5-reporter|DR5报告子]] — 主要对比对象
- [[stochastic-gene-expression-auxin|生长素信号的随机表达]]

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
2. Liao et al. (2015) Nature Methods 12:207-210. (R2D2原始论文)
