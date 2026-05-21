---
title: Conditioned Noise Calculation Method (条件化噪声计算法)
aliases: [conditioned noise, 条件化噪声, η|(x,y,s), position-conditioned noise]
created: 2026-05-14
tags: [method, statistics, noise-analysis, quantitative-biology]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 5
---

# Conditioned Noise Calculation Method (条件化噪声计算法)

## 基本定义

**定义**: 对非均匀/非组成型启动子的基因表达噪声分析时，按细胞的空间位置（x,y）和发育阶段（s）分组后再计算胞内/胞外噪声的方法。该方法确保确定性信号（位置决定的表达水平、阶段相关的表达变化）不被错误归入"噪声"。

## 与本研究中广泛应用

### 为什么需要条件化
- 组成型启动子（35S, UBQ10）在所有细胞中均匀表达 → 所有细胞可视为同一群体
- 激素响应启动子（DR5, AHP6, DOF5.8）在特定位置/时间高表达 → 不分位置计算的"胞外噪声"中混入了位置决定的确定性信号
- 本文发现：不分位置时η_ext > η_int（类似Araújo 2017），但条件化后η_int >> η_ext——说明此前的"胞外噪声"主要是位置信号

### 计算公式

**条件化前**（经典公式）：
- η²_ext = ⟨c₁c₂⟩ / (⟨c₁⟩⟨c₂⟩)
- η²_int = ⟨(c₁-c₂)²⟩ / (2⟨c₁⟩⟨c₂⟩)

**条件化后**（本文创新）：
- η²_ext|(x,y,s) = ⟨c₁c₂⟩|(x,y,s) / (⟨c₁⟩|(x,y,s) ⟨c₂⟩|(x,y,s))
- η²_int|(x,y,s) = ⟨(c₁-c₂)²⟩|(x,y,s) / (2⟨c₁⟩|(x,y,s) ⟨c₂⟩|(x,y,s))

### 分析流程
1. 所有细胞核按(x,y)坐标0.25×0.25 tiles分bin
2. 每个bin内的核再按发育阶段（1a, 1b, 2a, 2b, 2c）分组
3. 在每个(x,y,s)组内计算η_ext和η_int
4. 绘制噪声热图展示空间模式

## 实验注意事项
- Binning大小影响统计功效：太细→每组细胞太少；太粗→丢失空间分辨率
- 需要足够的细胞总数（本文每阶段8-22个芽）
- tiles内细胞数≥2才有统计学意义

## 交叉引用
- [[intrinsic-vs-extrinsic-noise|胞内噪声与胞外噪声]] — 理论基础
- [[dual-reporter-noise-analysis|双报告子噪声分析法]] — 数据来源
- [[morphographx-surface-quantification|MorphoGraphX曲面定量分析]] — 坐标提取

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4

## 相关条目

- [[dual-reporter-noise-analysis]]
- [[morphographx-surface-quantification]]
- [[intrinsic-vs-extrinsic-noise]]

