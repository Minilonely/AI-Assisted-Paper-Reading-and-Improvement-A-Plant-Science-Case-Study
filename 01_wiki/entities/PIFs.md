---
title: PIFs
aliases: [PHYTOCHROME INTERACTING FACTORs, 光敏色素互作因子]
created: 2026-05-18
tags: [entity, transcription-factor, light-signaling]
source: 2018-PC-EIN3-PIFs-Integration
doi: 10.1105/tpc.18.00018
inlinks: 9
---

# PIFs

## 基本信息

|| 项目 | 内容 |
|------|------|
| 全称 | PHYTOCHROME INTERACTING FACTORs |
| 类型 | bHLH转录因子家族 |
| 成员 | PIF1, PIF3, PIF4, PIF5（主要） |
| 功能 | 抑制光形态建成，促进暗形态建成 |

## 分子机制

### 光调控
- **黑暗中**：PIFs积累，抑制光响应基因
- **光照下**：phyB与PIF互作，促进PIF泛素化降解（分钟级）
- **降解机制**：SCFEBF1/2 E3连接酶介导

### 转录调控
- **结合位点**：E-box（CANNTG）、G-box（CACGTG）
- **靶基因**：PIL1、YUC8、HLS1等
- **功能冗余**：四PIF功能部分冗余

## 在本研究中的发现

### 核心发现
PIFs与EIN3/EIL1**平行作用**，通过结合HLS1启动子上**E-box位点**（不同于EIN3的EBS位点），独立激活HLS1转录，促进弯钩形成。

### 关键证据
1. **遗传学**：
   - pifq四重突变体近乎无钩
   - pifq ein3 eil1六重突变体完全无钩
2. **分子机制**：
   - ChIP-PCR：PIF4富集HLS1启动子A片段（含E-box）
   - EMSA：PIF4结合E-box（CAAATG）
   - DLR：E-box突变后PIF4无法激活HLS1
3. **诱导实验**：在pifq和pifq ein3 eil1背景下诱导PIF3/4/5均能恢复弯钩

### 功能差异
- **PIF4/5**：诱导效果强
- **PIF3**：诱导效果较弱（原因不明）
- **PIF1**：因萌发延迟未做诱导实验

### 批判性思考

#### 未解问题
1. **功能差异机制**：为何PIF3效果弱于PIF4/5？
   - 表达水平差异？
   - 内在转录活性差异？
   - 靶基因特异性？
2. **PIF1贡献**：PIF1在弯钩发育中的作用未验证
3. **HLS1非依赖途径**：PIF4在hls1背景下仍能产生轻微弯曲，下游机制不明

#### 需要验证的假设
- PIF1/3/5是否也结合HLS1启动子的同一E-box？
- PIF3截短突变体（去除萌发抑制结构域）是否能恢复弯钩？

## 信号整合

### 正调控
- **黑暗**：PIFs积累 → 促进弯钩形成
- **GA**：降解DELLA → 释放对PIF的抑制

### 负调控
- **光照**：快速降解PIF（分钟级）
- **JA**：MYC2抑制PIF功能 + 降低PIF蛋白水平

## 相关研究

### 前期工作
- Leivar & Quail (2011): PIFs是暗形态建成的核心调控因子
- Zhong et al. (2012): PIF3是EIN3的靶基因

### 本研究推进
- 首次证明PIFs直接激活HLS1
- 揭示PIFs与EIN3/EIL1平行作用
- 发现MYC2抑制PIF功能

## 交叉引用

### 相关实体
- [[EIN3]] — 与PIFs平行作用
- [[HLS1]] — PIFs的靶基因
- [[MYC2]] — 抑制PIF功能
- [[DELLA]] — 抑制PIF活性
- [[phyB]] — 光敏色素，促进PIF降解

### 相关概念
- [[Skotomorphogenesis]] — 暗形态建成
- [[Transcriptional-Coupling]] — 转录偶联
- [[Apical-Hook-Development]] — 顶端弯钩发育

### 相关论文
- Leivar & Quail (2011) Trends Plant Sci 16:19-28
- Zhang et al. (2018) Plant Cell 30:1971-1988

## 参考文献

1. Leivar & Quail (2011) PIFs: pivotal components in a cellular signaling hub. Trends Plant Sci 16:19-28
2. Zhong et al. (2012) A molecular framework of light-controlled phytohormone action in Arabidopsis. Curr Biol 22:1530-1535
3. Zhang et al. (2018) Integrated Regulation of Apical Hook Development by Transcriptional Coupling of EIN3/EIL1 and PIFs in Arabidopsis. Plant Cell 30:1971-1988

## 相关条目
- [[How-To-Request-Nascent-RNA-Evidence]]
