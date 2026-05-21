---
title: NO signaling in SAM (一氧化氮在茎尖分生组织中的信号功能)
aliases: [Nitric oxide signaling in shoot apical meristem]
created: 2026-05-11
tags: [concept, signaling, stem-cell, Arabidopsis]
source: 2023-Nitric-oxide-controls-shoot-meristem-activity-NatComms
doi: 10.1038/s41467-023-43705-1
inlinks: 29
---

# NO signaling in SAM (一氧化氮在茎尖分生组织中的信号功能)

## 基本定义

**定义**: 一氧化氮（NO）作为气体信号分子，在拟南芥茎尖分生组织（SAM）中调控干细胞稳态，通过抑制WUS表达促进外周区（PZ）细胞命运。

**特征**:
- 气体分子，可自由扩散
- 在SAM中呈空间梯度分布（PZ > CZ）
- 通过AGO4-RdDM途径调控DNA甲基化

## 在本研究中的发现

### NO空间分布
- **PZ高表达**：DAF-2DA染色显示NO在PZ和边界区域积累
- **CZ低表达**：干细胞区NO水平较低
- **合成基因表达**：NIA1、NIA2、NOA1在PZ特异性表达

### NO功能验证
- **遗传学证据**：nia1/nia2/noa1三重突变体SAM变小、WUS/CLV3增加
- **药理学证据**：
  - SNP（NO供体）：3h处理降低WUS表达
  - cPTIO（NO清除剂）：3h处理增加WUS表达

### NO调控机制
- **转录水平**：抑制AGO4 mRNA表达
- **翻译后水平**：S-nitrosylation修饰AGO4蛋白
- **细胞定位**：促进AGO4细胞质积累

## 分子功能/机制

```
NO合成基因（NIA1/NIA2/NOA1）
        ↓
    NO产生（PZ高）
        ↓
    ┌───┴───┐
    ↓       ↓
抑制WUS   抑制AGO4
    ↓       ↓
限制干细胞  降低RdDM活性
    ↓       ↓
促进PZ命运  靶基因去甲基化
```

**⚠️ 关键未解问题**:
1. NO如何抑制WUS转录？直接还是间接？
2. NO是否修饰WUS蛋白？
3. NO是否调控其他干细胞调控因子？

## 审稿人关注点

### R2-m1: DAF-2DA染色结果不清晰
**问题**: PZ vs CZ差异难以判断
**作者回应**: 补充更多样本和量化分析
**审稿态度**: 仍有疑虑但接受

### R3-M4: DAF-2DA信号定位不清
**问题**: 是在原基还是边界？
**作者回应**: 信号从边界到中心呈梯度分布

## 实验方法

### NO检测
- **DAF-2DA荧光探针**：检测NO分布
- **局限性**：可能与N2O3等其他RNS反应

### NO处理
- **SNP（硝普钠）**：NO供体，1mM处理
- **cPTIO**：NO清除剂，1mM处理
- **处理时间**：3h（短期）或24h（长期）

### 遗传材料
- **nia1/nia2/noa1三重突变体**：NO合成缺陷
- **CLV3::NOA1**：在干细胞区过表达NOA1

## 交叉引用

### 相关实体
- [[WUS]] — 被NO抑制的干细胞转录因子
- [[AGO4]] — 被NO调控的RdDM核心成员
- [[NIA1-NIA2]] — NO合成酶

### 相关概念
- [[S-nitrosylation]] — NO介导的蛋白质修饰
- [[RdDM-in-development]] — RdDM在发育中的作用

### 相关方法
- [[DAF-2DA-staining]] — NO检测方法

## 参考文献

1. Zeng et al. (2023) Nat Commun. DOI: 10.1038/s41467-023-43705-1
2. He et al. (2004) Science — NO抑制开花
3. Sanz et al. (2014) Plant Physiol — NO在干细胞中的作用

---

## 相关条目

### 同集群条目
- [[NO-signaling-in-SAM]] — NO在SAM中的信号功能
- [[S-nitrosylation]] — S-亚硝基化修饰
- [[WUS-AGO4-interaction]] — WUS-AGO4蛋白互作
- [[AGO4]] — RdDM核心效应蛋白
- [[WUS]] — 干细胞转录因子

### 跨集群连接
- [[RdDM-pathway]] — RdDM通路
- [[ethylene-signal-transduction]] — 乙烯信号

## 相关链接

- [[WUS-AGO4-interaction]]
