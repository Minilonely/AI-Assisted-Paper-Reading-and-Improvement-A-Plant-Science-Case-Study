---
title: S-nitrosylation (S-亚硝基化修饰)
aliases: [S-nitrosation, 蛋白质S-亚硝基化]
created: 2026-05-11
tags: [concept, post-translational-modification, nitric-oxide, protein-modification]
source: 2023-Nitric-oxide-controls-shoot-meristem-activity-NatComms
doi: 10.1038/s41467-023-43705-1
inlinks: 11
---

# S-nitrosylation (S-亚硝基化修饰)

## 基本定义

**定义**: 一氧化氮（NO）介导的蛋白质翻译后修饰，在半胱氨酸残基上形成S-NO键，可改变蛋白功能、定位或互作。

**特征**:
- 可逆修饰
- 靶向半胱氨酸残基
- 可被还原剂（如DTT）逆转
- 影响蛋白构象、活性、定位

## 在本研究中的发现

### AGO4 S-nitrosylation
- **检测方法**：Biotin-switch assay
- **结果**：AGO4蛋白有多个S-nitrosylation位点
- **功能影响**：
  - AGO4细胞质积累
  - WUS-AGO4互作被破坏

### 潜在修饰位点
- **未鉴定具体位点**：需质谱分析
- **推测**：可能在NLS或NES附近

## 分子功能/机制

```
NO ──→ S-nitrosylation（半胱氨酸残基）
          ↓
    蛋白构象改变
          ↓
    ┌─────┼─────┐
    ↓     ↓     ↓
  活性改变  定位改变  互作改变
```

**在本研究中的机制**：
```
NO ──→ AGO4 S-nitrosylation
          ↓
    AGO4细胞质积累
          ↓
    WUS-AGO4互作破坏
          ↓
    RdDM活性降低
```

**⚠️ 关键未解问题**:
1. AGO4的具体S-nitrosylation位点？
2. S-nitrosylation是否影响AGO4的小RNA装载？
3. WUS是否也被S-nitrosylation修饰？

## 审稿人关注点

### R1-m1: AGO4可能被S-nitrosylation修饰
**问题**: 需验证修饰
**作者回应**: Biotin-switch assay证实AGO4有多个S-nitrosylation位点

### R2-m13: S-nitrosylation位点是否在NLS/NES？
**问题**: 可能解释细胞质积累
**作者回应**: 需要详细的结构功能分析，超出本研究范围

### R3-M7: 需突变所有S-nitrosylation位点验证功能
**问题**: 需质谱鉴定位点后突变验证
**作者回应**: 承认这是未来工作方向

## 实验方法

### Biotin-switch assay
**原理**：
1. 封闭游离巯基（MMTS）
2. 还原S-NO键（抗坏血酸）
3. 新暴露的巯基用biotin-HPDP标记
4. Streptavidin pull-down检测

**在本研究中的应用**：
- 检测AGO4 S-nitrosylation
- 比较SNP处理前后修饰水平

### 验证方法
- **质谱分析**：鉴定具体修饰位点
- **位点突变**：Cys→Ala突变验证功能

## 交叉引用

### 相关实体
- [[AGO4]] — 被S-nitrosylation修饰
- [[WUS]] — 可能被修饰（未验证）
- [[NO-signaling-in-SAM]] — NO介导修饰

### 相关概念
- [[NO-signaling-in-SAM]] — NO信号
- [[WUS-AGO4-interaction]] — 被S-nitrosylation破坏

### 相关方法
- [[Biotin-switch-assay]] — S-nitrosylation检测方法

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

1. Jaffrey & Snyder (2001) Sci STKE — Biotin-switch方法
2. Feng et al. (2019) J Integr Plant Biol — 植物S-nitrosylation综述
3. Zeng et al. (2023) Nat Commun — 本研究