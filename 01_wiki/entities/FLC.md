---
title: FLC (拟南芥)
aliases: [FLOWERING LOCUS C, AT5G10140, FLC基因, 开花抑制因子]
created: 2026-05-14
tags: [gene, arabidopsis, flowering, vernalization, MADS-box, transcription-factor, polycomb]
source: Cold-induced nucleosome dynamics linked to silencing of Arabidopsis FLC
doi: 10.1038/s41467-025-60735-z
inlinks: 2
---

# FLC (FLOWERING LOCUS C)

## 基本信息

- **AGI ID**: AT5G10140
- **染色体位置**: 5号染色体
- **蛋白结构**: MADS-box转录因子，含保守的MADS结构域（DNA结合）、I结构域（二聚化）、K结构域（四聚化）和C端转录激活结构域
- **功能**: 开花抑制因子，抑制开花整合因子（FT、SOCI、FD）的表达
- **表达模式**: 在茎尖分生组织和幼叶中高表达，根系中低表达

## 发现历程

FLC于1999-2000年间由多个实验室独立发现（Michaels & Amasino, 1999; Sheldon et al., 1999），是拟南芥春化作用（vernalization）的核心靶标。春化作用指长期冷暴露（通常3-6周）获得的开花能力加速，其本质是FLC的表观遗传沉默。

## FLC调控网络的原理解析

FLC的转录调控整合了多条环境信号通路：

### 激活通路
- **FRIGIDA (FRI)**: 自然生态型中显性FRI等位基因维持FLC高表达，赋予冬季一年生习性
- **FRIGIDA-LIKE复合体**: FRI与FRL1、FES1、SUF4、FLX/FLX-LIKE形成复合体，通过拮抗FPA/FCA介导的COOLAIR多聚腺苷酸化来维持FLC活性

### 抑制通路
- **自主途径**: FCA、FPA、FY、LD、FLD等基因突变导致FLC上调，这些基因通过调控COOLAIR剪接和多聚腺苷酸化影响FLC表达
- **春化途径**: 冷暴露通过COOLAIR-依赖和PRC2-依赖的双重机制沉默FLC
- **温敏途径**: 环境温度通过H2A.Z核小体的温度敏感性影响FLC表达

## FLC的染色质状态转换

### 1. 活跃转录态（温暖、有FRI）

在温暖条件下（无冷暴露），FLC转录处于活跃状态：
- 启动子区域H3K4me3和H3K36me3富集
- 基因体（gene body）区域H3K36me3标记
- H2A.Z存在于nucleation区域（前~3个核小体）但非过度积累
- 核小体排列松散，+1核小体距离TSS较远
- 染色质处于相对开放的构象

### 2. 冷暴露中的动态转变

冷暴露触发一系列有序事件：
1. **早期（1-2周）**: COOLAIR反义转录本延伸进入FLC NDR，通过转录延伸耦合机制促进H3K4me3/H3K36me3去甲基化
2. **中期（2-4周）**: +1核小体向TSS逐渐重新定位，这是在单个等位基因水平上逐级发生的
3. **后期（4-6周）**: PRC2在nucleation区域建立H3K27me3标记，以ON/OFF开关模式逐个等位基因沉默FLC
4. **冷后稳定**: 回到温暖后，H3K27me3以细胞周期依赖方式扩展到整个基因座

### 3. 沉默态（春化后）

- H3K27me3覆盖整个FLC基因座
- H3K4me3/H3K36me3几乎消失
- 染色质高度压缩，+1核小体处于重新定位后的近端位置
- 核小体动态性显著降低

## 本文对FLC研究的贡献（2025）

Montez et al. (2025) 的核心贡献在于将FLC沉默的"表观遗传"理解推进到"染色质物理结构"层面：

### +1核小体重新定位的发现
利用高分辨率靶向MNase-seq，本文首次以高精度量化了FLC +1核小体在冷暴露下的重新定位。在vrn1突变体中，+1核小体定位异常且冷诱导重定位受阻，揭示了VRN1在这一过程中的关键作用。

### 染色质3D结构模拟
通过粗粒化MD模拟，本文展示了FLC 5'端染色质在活跃态和沉默态间的结构转换。活跃态时核小体排列开放、可及性高；沉默态时核小体排列紧凑、TSS被物理性遮挡。

### H2A.Z与核小体动态的因果关系
通过vrn1 arp6双突变体分析，证明了H2A.Z积累是vrn1核小体超动态和+1定位异常的罪魁祸首，而非其他蛋白因子的缺失。

## FLC与HLS1的潜在连接

1. **染色质状态与转录调控的通用原则**: FLC的+1核小体重新定位机制可能适用于其他植物发育过程——如HLS1调控的下胚轴/弯钩发育中是否也存在类似机制？
2. **温度感知的交叉**: FLC的冷感知通过H2A.Z核小体实现，而HLS1的活性是否受温度影响？
3. **PRC2介导的沉默**: FLC通过PRC2建立H3K27me3实现记忆性沉默，HLS1的靶基因（如WRKY33、ABI5）是否也存在类似的双稳态表观遗传调控？

## 关键参考文献

- Michaels & Amasino (1999) Plant Cell — FLC的发现
- Sheldon et al. (1999) Plant Cell — FLC的春化响应
- Levy et al. (2002) Science — VRN1和VRN2的发现
- Angel et al. (2015) Dev Cell — FLC沉默的数字化模型
- Yang et al. (2017) Nat Genet — PRC2扩展机制
- Montez et al. (2025) Nat Commun — 核小体动力学发现

## 相关条目
- [[Cross-species-conservation]]
