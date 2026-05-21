---
title: Intrinsic vs Extrinsic Noise (胞内噪声与胞外噪声)
aliases: [intrinsic noise, extrinsic noise, 胞内噪声, 胞外噪声, 基因表达噪声, gene expression noise]
created: 2026-05-14
tags: [concept, gene-expression, stochasticity, quantitative-biology]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 15
---

# Intrinsic vs Extrinsic Noise (胞内噪声与胞外噪声)

## 基本定义

**定义**: 基因表达噪声的经典二分法，描述两个同源报告子在相同细胞中表达差异的来源。

- **胞外噪声（Extrinsic noise, η_ext）**：细胞间的系统性差异导致的表达变化。两个报告子同向变化（都高或都低），反映细胞大小、细胞周期阶段、转录/翻译机器的丰度等全局性细胞状态差异。
- **胞内噪声（Intrinsic noise, η_int）**：同一细胞内分子过程（转录起始、染色质状态波动、mRNA降解等）的随机性。两个报告子独立变化（一个高另一个低）。

## 在本研究中的发现

### DR5的噪声特征
- 所有细胞不分位置分析：η_ext = 1.822, η_int = 1.689（Fig 4d）
- 按位置和阶段条件化后：η_int >> η_ext（Fig 4f,g）
- → DR5的表达变异主要由胞内分子噪声驱动
- → 胞外噪声中很大一部分实际上是细胞位置/阶段决定的确定性信号

### 内源基因的噪声特征
- **AHP6**: η_ext = 1.394, η_int = 0.525（Fig 5b）
  - 胞内噪声远低于DR5，且胞内噪声在萼片原基区域更低（Fig 5e）
  - 胞外噪声在外周区高于中央区（Fig 5d）
- **DOF5.8**: η_ext = 1.437, η_int = 0.825（Fig 6b）
  - 噪声介于AHP6和DR5之间

### 噪声不随发育阶段降低
- DR5的胞内噪声在所有阶段类似（Fig 4k）
- AHP6的胞内噪声从阶段1a到2a升高, 2a到2c降低（与表达模式变化相关）
- 这些噪声的持续存在与全局模式变稳健的对比，引出了空间平均假说

### 条件化噪声计算的意义
作者提出：对于非均匀启动子（如激素响应启动子），必须在控制位置（x,y）和发育阶段（s）后再计算噪声，因为：
- 不条件化时，确定性的位置信号（如"萼片区域 vs 边界区域"）被错误算作胞外噪声
- 条件化后才能真正反映分子过程的随机性

## 测量方法

```
dual-reporter系统：
  Promoter::Fluor1 + Promoter::Fluor2 → 在同一细胞中共表达

η²_ext = ⟨c₁c₂⟩ / (⟨c₁⟩⟨c₂⟩)
η²_int = ⟨(c₁-c₂)²⟩ / (2⟨c₁⟩⟨c₂⟩)

其中 c₁, c₂ 是两个通道的信号强度

条件化后：
η²_ext|(x,y,s) = ⟨c₁c₂⟩|(x,y,s) / (⟨c₁⟩|(x,y,s) ⟨c₂⟩|(x,y,s))
η²_int|(x,y,s) = ⟨(c₁-c₂)²⟩|(x,y,s) / (2⟨c₁⟩|(x,y,s) ⟨c₂⟩|(x,y,s))
```

## 批判性思考

### 潜在问题
- ⚠️ 荧光蛋白成熟时间的差异（Venus ~3min vs mScarlet-I ~30min）可能导致低估相关性
- ⚠️ 双报告子的基因座位置效应（position effect）可能引入额外的系统性偏差
- ⚠️ η_ext 和 η_int 的分离依赖于两个报告子的表达机制完全相同的假设

### 需要进一步验证
- 使用不同荧光蛋白组合（如mNG + mScarlet-I）验证结果的通用性
- 通过SMG（single-molecule gene expression）直接观测转录爆发的随机性

## 交叉引用
- [[DR5-reporter|DR5报告子]] — 高intrinsic noise的报告系统
- [[AHP6|AHP6]] — 低intrinsic noise的内源基因
- [[spatial-averaging-robustness|空间平均与发育稳健性]] — 持续存在的噪声如何被缓冲
- [[dual-reporter-noise-analysis|双报告子噪声分析法]] — 测量方法
- [[conditioned-noise-calculation|条件化噪声计算]] — 本文的方法学创新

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
2. Elowitz et al. (2002) Science 297:1183-1186. (dual-reporter方法首创)
3. Raser & O'Shea (2004) Science 304:1811-1814. (真核生物噪声控制)
4. Araújo et al. (2017) Nature Communications 8:2132. (拟南芥中35S/UBQ10的噪声分析)
