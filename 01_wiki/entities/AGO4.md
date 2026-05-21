---
title: AGO4 (ARGONAUTE 4)
aliases: [ARGONAUTE4, AT2G27040, RdDM核心成员]
created: 2026-05-11
tags: [entity, RdDM, DNA-methylation, Arabidopsis, AGO-family]
source: 2023-Nitric-oxide-controls-shoot-meristem-activity-NatComms
doi: 10.1038/s41467-023-43705-1
inlinks: 34
---

# AGO4 (ARGONAUTE 4)

## 基本定义

**定义**: 拟南芥ARGONAUTE家族成员，RNA介导的DNA甲基化（RdDM）途径核心效应蛋白，负责装载24-nt siRNA并介导de novo DNA甲基化。

**基因信息**:
- 基因ID: AT2G27040
- 蛋白类型: ARGONAUTE家族蛋白
- 定位: 细胞核（正常条件下）
- 分子量: ~100 kDa

**结构特征**:
- PAZ结构域：siRNA 3'端结合
- PIWI结构域：催化核心（但AGO4无切割活性）
- MID结构域：siRNA 5'端结合
- N端结构域：蛋白互作

## 在本研究中的发现

### NO调控AGO4
- **转录水平**：SNP处理后AGO4 mRNA降低
- **翻译后水平**：S-nitrosylation修饰AGO4蛋白
- **细胞定位**：SNP处理后AGO4在细胞质积累

### AGO4与WUS互作
- **FRET验证**：WUS-GFP与AGO4-mCherry在烟草叶片中互作
- **CoIP验证**：拟南芥稳定转化系中内源AGO4与WUS互作
- **互作区域**：WUS homeodomain介导互作
- **NO效应**：SNP处理破坏WUS-AGO4互作

### AGO4在SAM中的功能
- **ago4单突变体**：无明显SAM表型（功能冗余）
- **ago4/ago6/ago9三重突变体**：SAM变小，WUS表达降低
- **drm1/drm2/met1三重突变体**：类似表型
- **ago4/wus-7双突变体**：SAM比单突变体更小（遗传互作）

### AGO4招募到靶基因
- **ChIP-PCR**：AGO4结合ARR7启动子
- **与WUS共定位**：31% AGO4靶基因也是WUS靶基因（255/820）

## 分子功能/机制

```
Pol IV转录 ──→ 24-nt siRNA前体
                  ↓
            RDR2复制 ──→ 双链RNA
                  ↓
            DCL3切割 ──→ 24-nt siRNA
                  ↓
            AGO4装载siRNA
                  ↓
    ┌─────────────┼─────────────┐
    ↓             ↓             ↓
与Pol V转录本互作  与WUS互作    招募DRM2
    ↓             ↓             ↓
介导甲基化      调控干细胞基因  de novo甲基化

NO ──→ S-nitrosylation ──→ AGO4细胞质积累
          ↓
    WUS-AGO4互作破坏
          ↓
    RdDM活性降低
```

## 审稿人关注点

### R2-M1: 互作需在拟南芥中验证
**问题**: 烟草瞬时表达不代表生理状态
**作者回应**: 在拟南芥稳定转化系中验证CoIP
**审稿态度**: 满意

### R2-M7: met1选择不当
**问题**: met1有全局效应，应使用纯RdDM突变体
**作者回应**: 补充drm1/drm2和rdm1突变体实验
**审稿态度**: 满意

### R2-M8: DNA甲基化分析需区分CG/CHG/CHH
**问题**: AGO4主要介导CHH甲基化
**作者回应**: 重新分析，区分CG/CHG/CHH
**审稿态度**: 满意

### R2-m11: AGO4探针特异性需验证
**问题**: AGO4是10个高表达AGO之一
**作者回应**: ago4突变体中信号降至背景水平
**审稿态度**: 满意

## 实验方法

### 遗传材料
- **ago4-5**: SALK突变体
- **ago4/ago6/ago9三重突变体**: 功能冗余验证
- **drm1/drm2/met1三重突变体**: DNA甲基化突变体
- **mCherry-AGO4**: 功能性荧光标记系

### 功能验证
- **In situ hybridization**: AGO4 mRNA在SAM中表达
- **ChIP-PCR**: AGO4结合靶基因启动子
- **Biotin-switch assay**: S-nitrosylation检测

## 交叉引用

### 相关实体
- [[WUS]] — 互作伙伴
- [[DRM2]] — AGO4招募的甲基转移酶
- [[Pol-IV-Pol-V]] — RdDM途径RNA聚合酶
- [[AGO6]] — 功能冗余AGO
- [[AGO9]] — 功能冗余AGO

### 相关概念
- [[RdDM-in-development]] — RdDM在发育中的作用
- [[S-nitrosylation]] — AGO4的翻译后修饰
- [[WUS-AGO4-interaction]] — 蛋白互作
- [[NO-signaling-in-SAM]] — NO调控AGO4

### 相关方法
- [[Biotin-switch-assay]] — S-nitrosylation检测
- [[ChIP-PCR]] — AGO4结合位点检测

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
2. Duan et al. (2015) EMBO J — AGO4/AGO6功能
3. Stroud et al. (2013) Nat Commun — AGO4与CHH甲基化
4. Zheng et al. — AGO4 ChIP-seq数据