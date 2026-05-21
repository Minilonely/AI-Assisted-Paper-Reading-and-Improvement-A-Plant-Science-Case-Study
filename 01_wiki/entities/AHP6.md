---
title: AHP6 (拟南芥组氨酸磷酸转移蛋白6)
aliases: [AHP6, ARABIDOPSIS HISTIDINE PHOSPHOTRANSFER PROTEIN6]
created: 2026-05-14
tags: [entity, gene, cytokinin, auxin]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 17
---

# AHP6 (拟南芥组氨酸磷酸转移蛋白6)

## 基本定义

**定义**: AHP6是拟南芥中一种组氨酸磷酸转移蛋白，参与细胞分裂素信号转导调控，可作为生长素响应基因的天然报告子。受MONOPTEROS/ARF5直接转录调控。

**特征**:
- 非细胞自主性（non-cell autonomous）调控叶序（phyllotaxis）
- 在侧生器官原基中表达
- 细胞分裂素信号抑制因子

## 基因特征

### 基本信息

| 属性 | 信息 |
|------|------|
| **基因ID** | AT1G80160 |
| **基因类型** | 组氨酸磷酸转移蛋白 |
| **功能** | 细胞分裂素信号抑制 |
| **下游调控** | MONOPTEROS/ARF5 |

### 表达模式

在花分生组织中（Kong et al., 2025）：

| 发育阶段 | 表达位置 |
|---------|---------|
| **Stage 1** | 远轴-中央区域 |
| **Stage 2a** | 侧生萼片原基 |
| **Stage 2b/c** | 四个萼片原基 |

## 在本研究中的发现

### 表达模式
- 在花分生组织表皮中，AHP6先在阶段1的远轴中央区表达，后在阶段2a的侧生花被原基、阶段2b-2c的四萼片原基中高表达（Fig 5a）
- 与DR5不同，AHP6双报告子两个通道高度相关（Fig 5a,b）

### 噪声特征
- 全局噪声：η_ext = 1.394, η_int = 0.525（Fig 5b）——胞内噪声远低于DR5
- 胞外噪声在外周区高于中央区（Fig 5d）
- 胞内噪声在萼片原基区域更低（Fig 5e）→ 与高表达区域负相关
- 胞外噪声不随发育阶段变化（Fig 5h）
- 胞内噪声在阶段1-2过渡期升高，阶段2b-2c降低（Fig 5i）

## 批判性思考
- ⚠️ AHP6的噪声调控可能来源于其更复杂的启动子结构（多种AuxRE变体+耦合元件），而非特定的分子过滤机制
- ⚠️ 其噪声的空间模式暗示上游调控网络（如MP/ARF5、细胞分裂素信号）可能提供额外的噪声过滤

## 交叉引用
- [[DR5-reporter|DR5报告子]] — 对比对象（AHP6噪声远低于DR5）
- [[DOF5.8|DOF5.8]] — 同为内源生长素响应基因
- [[intrinsic-vs-extrinsic-noise|胞内噪声与胞外噪声]] — 噪声分类框架
- [[stochastic-gene-expression-auxin|生长素信号的随机表达]]

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4
2. Besnard et al. (2013) Nature 505:417-421. (AHP6在叶序中的功能)

## 相关条目

- [[stochastic-gene-expression-auxin]]
- [[DR5-reporter]]
- [[DOF5.8]]
- [[intrinsic-vs-extrinsic-noise]]

