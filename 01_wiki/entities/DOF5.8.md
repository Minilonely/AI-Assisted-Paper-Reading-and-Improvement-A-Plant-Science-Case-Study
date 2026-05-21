---
title: DOF5.8 (拟南芥DOF转录因子5.8)
aliases: [DOF5.8, DNA BINDING WITH ONE FINGER5.8]
created: 2026-05-14
tags: [entity, gene, transcription-factor, vascular]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 26
---

# DOF5.8 (拟南芥DOF转录因子5.8)

## 基本定义

**定义**: DOF5.8是植物特异性DOF（DNA binding with one finger）转录因子家族成员，参与维管分化。受MONOPTEROS/ARF5直接转录激活。

**特征**:
- 在维管前体细胞中高表达
- 对于叶片脉纹网络形成至关重要
- 在花分生组织中可作为生长素响应基因的报告子

## 基因特征

### 基本信息

| 属性 | 信息 |
|------|------|
| **基因ID** | AT1G69570 |
| **基因家族** | DOF转录因子家族 |
| **功能** | 维管束分化调控 |
| **下游调控** | MONOPTEROS/ARF5 |

### 表达模式

在花分生组织中（Kong et al., 2025）：

| 发育阶段 | 表达位置 |
|---------|---------|
| **Stage 1** | 中央区（L1） |
| **Stage 2** | 萼片原基 |

在维管束前体细胞中：
- L2和L3层细胞表达
- 随发育阶段扩展为多列细胞

## 在本研究中的发现

### 表达模式
- 在花分生组织表皮中，先高表达于中央区（阶段1），后降至萼片原基区域（阶段2）（Fig 6a）
- 全局模式相对稳健，类似AHP6，但受胞内分子噪声影响

### 噪声特征
- 全局噪声：η_ext = 1.437, η_int = 0.825（Fig 6b）——介于DR5和AHP6之间
- 胞外噪声在外周区高于中央区（Fig 6d）
- 胞内噪声无明显空间模式（Fig 6e）
- 深层（L2, L3）细胞的胞内噪声低于表层（L1）细胞（Supp Fig 7f）
- 独立插入系显示胞内噪声可达更高水平，部分区域接近DR5

## 批判性思考
- ⚠️ DOF5.8在两个独立插入系中噪声水平差异较大（Fig 6 vs Supp Fig 6），可能受插入位点位置效应影响
- ⚠️ 维管前体细胞中的DOF5.8功能研究（Supp Fig 7）仅分析了胞内噪声，未分析胞外噪声

## 交叉引用
- [[DR5-reporter|DR5报告子]] — 对比对象
- [[AHP6|AHP6]] — 同为内源生长素响应基因
- [[intrinsic-vs-extrinsic-noise|胞内噪声与胞外噪声]]

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4
2. Konishi & Yanagisawa (2007) Plant Physiol Biochem 45:623-629. (DOF5.8启动子)
3. Konishi & Yanagisawa (2015) J Plant Res 128:643-652. (DOF5.8功能)

## 相关条目

- [[DR5-reporter]]
- [[AHP6]]
- [[intrinsic-vs-extrinsic-noise]]

