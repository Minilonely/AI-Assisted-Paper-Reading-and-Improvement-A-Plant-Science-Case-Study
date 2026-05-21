---
title: WUS (WUSCHEL)
aliases: [WUSCHEL, AT2G17950, 干细胞转录因子]
created: 2026-05-11
tags: [entity, transcription-factor, stem-cell, homeodomain, Arabidopsis]
source: 2023-Nitric-oxide-controls-shoot-meristem-activity-NatComms
doi: 10.1038/s41467-023-43705-1
inlinks: 13
---

# WUS (WUSCHEL)

## 基本定义

**定义**: 拟南芥同源域转录因子，茎尖分生组织（SAM）干细胞诱导的关键调控因子，在组织中心（OC）表达，蛋白移动到干细胞区激活CLV3等靶基因。

**基因信息**:
- 基因ID: AT2G17950
- 蛋白类型: Homeodomain转录因子
- 定位: 细胞核
- 表达位置: 组织中心（OC）

**结构特征**:
- Homeodomain（HD）：DNA结合结构域，也介导与AGO4互作
- C端无序区：蛋白互作区域
- N端区域：功能未知

## 在本研究中的发现

### NO调控WUS
- **NO抑制WUS表达**：
  - nia1/nia2/noa1三重突变体：WUS表达增加
  - SNP处理（3h）：WUS表达降低
  - cPTIO处理（3h）：WUS表达增加
- **空间调控**：NO在PZ高表达，抑制WUS，限制干细胞区

### WUS抑制NO合成基因
- **靶基因**：NIA1、NIA2（NO合成酶）
- **ChIP-seq验证**：WUS结合NIA1和NIA2启动子
- **负反馈回路**：WUS抑制NO合成 → NO抑制WUS → 维持稳态

### WUS与AGO4互作
- **互作区域**：Homeodomain介导互作
- **互作功能**：可能招募AGO4到WUS靶基因
- **NO效应**：SNP处理破坏互作

### WUS结合转座元件
- **ChIP-seq发现**：WUS结合~4000个TE
- **功能推测**：可能参与干细胞中TE沉默

## 分子功能/机制

```
WUS在OC表达
    ↓
蛋白移动到干细胞区
    ↓
    ┌───────┼───────┐
    ↓       ↓       ↓
激活CLV3  抑制分化基因  抑制NIA1/NIA2
    ↓       ↓       ↓
维持干细胞  限制分化   限制NO合成
    ↓       ↓       ↓
    └───────┴───────┘
            ↓
        干细胞稳态

NO ──→ 抑制WUS转录 ──→ WUS降低
          ↓
    破坏WUS-AGO4互作
          ↓
    RdDM活性降低
```

**⚠️ 关键未解问题**:
1. NO如何抑制WUS转录？直接还是间接？
2. WUS蛋白是否被S-nitrosylation修饰？
3. WUS-AGO4互作的生物学意义是什么？

## 审稿人关注点

### R3-M5: nia三重突变体WUS和CLV3都增强
**问题**: 如果NO抑制WUS，为什么CLV3也增强？
**作者回应**: 目前无法提供机制解释
**审稿态度**: 接受（承认局限）

### R3-M3: WUS-AGO4互作生物学意义不清
**问题**: 需分析WUS靶基因在ago4中的表达变化
**作者回应**: WUS结合大量TE，可能参与TE沉默
**审稿态度**: 接受

## 实验方法

### 遗传材料
- **wus-7**: 弱等位基因
- **CLV3::WUS**: 异位表达WUS
- **pWUS::2xVenusNLS**: WUS报告基因

### 功能验证
- **In situ hybridization**: WUS mRNA定位
- **ChIP-seq**: WUS结合位点分析（eChIP方法）
- **药理学处理**: SNP/cPTIO短期处理

## 交叉引用

### 相关实体
- [[AGO4]] — 互作伙伴
- [[CLV3]] — WUS靶基因
- [[NIA1-NIA2]] — 被WUS抑制的NO合成酶
- [[ARR7]] — WUS靶基因

### 相关概念
- [[NO-signaling-in-SAM]] — NO抑制WUS
- [[WUS-AGO4-interaction]] — 蛋白互作
- [[SAM-stem-cell-regulation]] — SAM干细胞调控网络

### 相关方法
- [[eChIP]] — 改进的ChIP方法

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
2. Mayer et al. (1998) Cell — WUS功能发现
3. Yadav et al. (2011) Genes Dev — WUS蛋白移动
4. Ma et al. — WUS ChIP-seq数据