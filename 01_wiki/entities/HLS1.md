---
title: HLS1
aliases: [HOOKLESS1, 弯钩形成必需基因]
created: 2026-05-18
tags: [entity, enzyme, auxin-regulation]
source: 2018-PC-EIN3-PIFs-Integration
doi: 10.1105/tpc.18.00018
inlinks: 13
---

# HLS1

## 基本信息

|| 项目 | 内容 |
|------|------|
| 全称 | HOOKLESS1 |
| 类型 | N-乙酰转移酶（推测） |
| 功能 | 弯钩形成的必需调控因子 |
| 突变表型 | hookless（无弯钩） |

## 分子机制

### 功能推测
- **酶活性**：推测具有N-乙酰转移酶活性（未完全证实）
- **下游效应**：调控生长素不对称分布
- **靶基因**：ARF2（下游转录因子）

### 转录调控
- **启动子元件**：
  - EBS（EIN3 Binding Site）
  - E-box（PIF Binding Site）
- **上游调控因子**：EIN3/EIL1、PIFs

## 在本研究中的发现

### 核心发现
HLS1是EIN3/EIL1和PIFs的**共同靶基因**，两类转录因子通过结合**不同的顺式元件**独立激活HLS1转录。

### 关键证据
1. **表达相关性**：HLS1转录水平与弯钩角度高度相关（R=0.89-0.97）
2. **启动子结合**：
   - EIN3结合EBS位点
   - PIF4结合E-box位点（CAAATG）
3. **功能验证**：E-box突变/删除后PIF4无法激活HLS1

### 批判性思考

#### 未解问题
1. **酶活性机制**：HLS1的N-乙酰转移酶活性如何影响生长素分布？
   - 乙酰化什么底物？
   - 如何调控生长素运输或信号？
2. **HLS1非依赖途径**：
   - iPIF4/hls1中PIF4诱导仍能产生轻微弯曲
   - PIF4可能调控其他下游基因（如YUC8）
3. **ARF2调控**：ARF2如何介导HLS1的功能？

#### 需要验证的假设
- HLS1是否乙酰化生长素运输载体（PINs、AUX1）？
- HLS1是否调控PINs的定位或稳定性？

## 遗传学证据

### 突变体表型
- **hls1单突变体**：完全无钩
- **hls1 arf2双突变体**：部分恢复弯钩（ARF2是下游负调控因子）

### 上位性分析
- **pifq ein3 eil1** ≈ **hls1**（表型相似）
- 提示HLS1是主要下游效应因子

## 交叉引用

### 相关实体
- [[EIN3]] — HLS1的上游转录激活因子
- [[PIFs]] — HLS1的上游转录激活因子
- [[ARF2]] — HLS1的下游因子
- [[PINs]] — 生长素外流载体（可能的HLS1底物）

### 相关概念
- [[Auxin-Asymmetric-Distribution]] — 生长素不对称分布
- [[Apical-Hook-Development]] — 顶端弯钩发育

### 相关论文
- Lehman et al. (1996) Cell 85:183-194 — HLS1克隆
- Li et al. (2004) Dev Cell 7:193-204 — ARF2下游
- An et al. (2012) Cell Res 22:915-927 — EIN3激活HLS1
- Zhang et al. (2018) Plant Cell 30:1971-1988 — PIFs激活HLS1

## 参考文献

1. Guzmán & Ecker (1990) Exploiting the triple response of Arabidopsis to identify ethylene-related mutants. Plant Cell 2:513-523
2. Lehman et al. (1996) HOOKLESS1, an ethylene response gene, is required for differential cell elongation in the Arabidopsis hypocotyl. Cell 85:183-194
3. Li et al. (2004) Convergence of signaling pathways in the control of differential cell growth in Arabidopsis. Dev Cell 7:193-204
4. Zhang et al. (2018) Integrated Regulation of Apical Hook Development by Transcriptional Coupling of EIN3/EIL1 and PIFs in Arabidopsis. Plant Cell 30:1971-1988

## 相关条目
- [[H3K4甲基化调控机制]]
