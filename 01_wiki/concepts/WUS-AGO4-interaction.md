---
title: WUS-AGO4 interaction (WUS-AGO4蛋白互作)
aliases: [WUSCHEL-AGO4 protein interaction]
created: 2026-05-11
tags: [concept, protein-interaction, stem-cell, RdDM, Arabidopsis]
source: 2023-Nitric-oxide-controls-shoot-meristem-activity-NatComms
doi: 10.1038/s41467-023-43705-1
inlinks: 12
---

# WUS-AGO4 interaction (WUS-AGO4蛋白互作)

## 基本定义

**定义**: 拟南芥干细胞转录因子WUS与RdDM核心成员AGO4的蛋白-蛋白互作，该互作被NO信号破坏。

**特征**:
- WUS homeodomain介导互作
- NO处理破坏互作
- 可能参与招募AGO4到WUS靶基因

## 在本研究中的发现

### 互作验证
- **FRET实验**：WUS-GFP与AGO4-mCherry在烟草叶片中互作
- **CoIP实验**：
  - 烟草瞬时表达：WUS-GFP pull-down AGO4-mCherry
  - 拟南芥稳定转化：mCherry-GR-WUS pull-down内源AGO4
- **AlphaFold预测**：WUS homeodomain和C端无序区与AGO4接触

### NO调控
- **SNP处理破坏互作**：NO供体处理后WUS-AGO4互作减弱
- **机制推测**：S-nitrosylation修饰可能改变蛋白构象

### 遗传互作
- **ago4/wus-7双突变体**：SAM比单突变体更小
- **CLV3::WUS在RdDM突变体中**：干细胞扩增表型被抑制

## 分子功能/机制

```
WUS ──┬── Homeodomain ──→ DNA结合
      │
      └── Homeodomain + C端 ──→ AGO4互作
                                  ↓
                            招募到靶基因启动子
                                  ↓
                            RdDM介导甲基化
                                  ↓
                            靶基因沉默

NO ──→ S-nitrosylation ──→ 破坏WUS-AGO4互作 ──→ 降低甲基化
```

**⚠️ 关键未解问题**:
1. AGO4是否被招募到所有WUS靶基因？
2. 互作是否依赖AGO4装载的小RNA？
3. S-nitrosylation修饰哪个蛋白（WUS还是AGO4）？

## 审稿人关注点

### R2-M1: 互作验证需在拟南芥中进行
**问题**: 烟草瞬时表达可能不代表生理状态
**作者回应**: 在拟南芥稳定转化系中验证CoIP
**审稿态度**: 满意

### R2-M2: AGO4招募是否依赖小RNA？
**问题**: 需测试pol iv/v突变体中互作是否受影响
**作者回应**: nrpe1突变体中NO响应基因仍响应SNP，不依赖Pol V
**审稿态度**: 满意

### R2-M3: AGO4是否招募到WUS靶位点？
**问题**: 需ChIP-PCR验证
**作者回应**: AGO4 ChIP-PCR显示结合ARR7启动子
**审稿态度**: 满意

### R3-M3: 互作生物学意义不清
**问题**: 需分析WUS靶基因在ago4中的表达变化
**作者回应**: 分析了WUS结合TE，可能参与TE沉默

## 实验方法

### FRET检测
- **载体**：p35S::WUS-GFP + p35S::AGO4-mCherry
- **对照**：SVP-GFP（阴性对照）
- **平台**：烟草叶片瞬时表达

### CoIP检测
- **烟草**：anti-GFP IP，anti-mCherry检测
- **拟南芥**：mCherry-GR-WUS，Dex诱导，anti-mCherry IP

### AlphaFold预测
- **工具**：AlphaFold2
- **结果**：WUS homeodomain和C端与AGO4中央裂隙接触

## 交叉引用

### 相关实体
- [[WUS]] — 干细胞转录因子
- [[AGO4]] — RdDM核心成员
- [[ARR7]] — 共同靶基因

### 相关概念
- [[NO-signaling-in-SAM]] — NO破坏WUS-AGO4互作
- [[S-nitrosylation]] — 可能的修饰机制
- [[RdDM-in-development]] — RdDM在发育中的作用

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

## 参考文献

1. Zeng et al. (2023) Nat Commun. DOI: 10.1038/s41467-023-43705-1
2. Ma et al. — WUS ChIP-seq数据
3. Zheng et al. — AGO4 ChIP-seq数据