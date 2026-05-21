---
title: Dual-Reporter Noise Analysis Method (双报告子噪声分析法)
aliases: [dual-reporter, 双报告子方法, 噪声分析, noise analysis]
created: 2026-05-14
tags: [method, gene-expression, quantitative-biology, imaging]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 4
---

# Dual-Reporter Noise Analysis Method (双报告子噪声分析法)

## 基本定义

**定义**: 通过在同一细胞中共表达两个由相同启动子驱动的不同荧光报告子，利用两个通道信号的相关性来分离和定量基因表达噪声中胞内成分（intrinsic noise）和胞外成分（extrinsic noise）的方法。

## 在本研究中的应用

### 系统构建
- DR5双报告子：DR5::3×VENUS-N7 + DR5::mScarlet-I-N7
- AHP6双报告子：pAHP6::mNG-N7 + pAHP6::mScarlet-I-N7
- DOF5.8双报告子：pDOF5.8::mNG-N7 + pDOF5.8::mScarlet-I-N7
- 所有报告子含核定位信号（N7），便于单细胞定量
- 单拷贝插入系筛选（dual-PCR），避免多拷贝位置效应

### 成像与分析流程
1. 共聚焦显微成像（TFP/VENUS/mNG + mScarlet-I 多通道）
2. MorphoGraphX提取L1层细胞核信号
3. 坐标标准化（80th百分位半径归一化）
4. 位置binning（0.25×0.25 tiles）
5. 按位置（x,y）和发育阶段（s）条件化计算噪声

### 噪声计算公式

**全局噪声**（不分位置）：
- η²_ext = ⟨c₁c₂⟩ / (⟨c₁⟩⟨c₂⟩)
- η²_int = ⟨(c₁-c₂)²⟩ / (2⟨c₁⟩⟨c₂⟩)

**条件化噪声**（按位置和阶段）：
- η²_ext|(x,y,s) = ⟨c₁c₂⟩|(x,y,s) / (⟨c₁⟩|(x,y,s) ⟨c₂⟩|(x,y,s))
- η²_int|(x,y,s) = ⟨(c₁-c₂)²⟩|(x,y,s) / (2⟨c₁⟩|(x,y,s) ⟨c₂⟩|(x,y,s))

### 关键改进
与经典方法（Elowitz 2002, Araújo 2017）的关键区别：
- 经典方法适用于组成型启动子，所有细胞视为同一群体
- 本文对激素响应启动子创新性地加入位置和阶段条件化
- 条件化后，原全局分析中的"胞外噪声"大幅降低，因为位置和阶段决定的确定性信号被从噪声中分离

## 实验注意事项
- 需要两种荧光蛋白的光谱分离足够好（本文使用Venus/mNG + mScarlet-I，用帧切换避免串扰）
- 荧光蛋白成熟时间应相近（但本文Venus~3min vs mScarlet-I~30min的差异未讨论）
- 需要足够的细胞数进行位置binning后的统计分析
- 荧光微球对照校正仪器噪声

## 交叉引用
- [[DR5-reporter|DR5报告子]] — 本研究应用对象
- [[intrinsic-vs-extrinsic-noise|胞内噪声与胞外噪声]] — 测量的理论基础
- [[conditioned-noise-calculation|条件化噪声计算]] — 本文的方法学创新
- [[morphographx-surface-quantification|MorphoGraphX曲面定量分析]] — 数据提取工具

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4
2. Elowitz et al. (2002) Science 297:1183-1186. (方法首创)
3. Raser & O'Shea (2004) Science 304:1811-1814. (方法推广)
4. Araújo et al. (2017) Nature Communications 8:2132. (拟南芥中的应用)

## 相关条目

- [[conditioned-noise-calculation]]
- [[morphographx-surface-quantification]]
- [[DR5-reporter]]
- [[intrinsic-vs-extrinsic-noise]]

