---
title: della突变体
aliases: [della mutant, DELLA五重突变体, della quintuple mutant]
category: mutants
created: 2026-05-20
tags: [mutant, DELLA, apical-hook, Arabidopsis, GA-signaling]
source: Paper-02-2012-CR-Coordinated-Regulation-Apical-Hook
doi: 10.1038/cr.2012.29
gene: DELLA (GA信号抑制因子家族)
---

# della突变体

## 基本信息

**基因**: DELLA家族（5个成员：GAI, RGA, RGL1, RGL2, [[rgl3-mutant|RGL3]]）
**突变体类型**: 五重突变体（quintuple mutant）
**功能分类**: GA信号负调控因子缺失
**构建方法**: 杂交获得五重突变体

## 构建方法

- **类型**: 多重突变体（杂交获得）
- **包含**: gai, rga, rgl1, rgl2, [[rgl3-mutant|rgl3]] 五个基因突变
- **验证**: 遗传杂交 + 基因型鉴定

## 表型特征

### 弯钩发育表型
- **弯钩弯曲**: 过度弯曲（比野生型更强）
- **叶片表型**: epinastic（叶片下卷）
- **激素响应**: 对[[PAC]]不敏感（GA合成抑制剂）

### 与乙烯信号的关系
- **AVG处理**: 不影响della过度弯曲（乙烯合成抑制剂）
- **ein2背景**: 抑制della过度弯曲
- **ein3 eil1背景**: 抑制della过度弯曲
- **结论**: della表型依赖乙烯信号但不依赖乙烯合成

## 分子机制

```
野生型：
DELLA ──抑制──> EIN3/EIL1 ──> HLS1 ──> 弯钩形成
    ↓
GA降解DELLA ──> 释放EIN3/EIL1 ──> 弯钩正常

della突变体：
无DELLA ──> EIN3/EIL1持续激活 ──> HLS1过表达 ──> 过度弯曲
    ↓
依赖乙烯信号（EIN3/EIL1）
```

## 实验验证

### 遗传验证
- **五重突变体**: 过度弯曲表型
- **上位性分析**: ein2 della, ein3 eil1 della 双突变体
- **药理学**: AVG, PAC处理

### 关键发现
- DELLA通过结合EIN3/EIL1的DNA结合域抑制其功能
- GA通过降解DELLA解除对EIN3/EIL1的抑制
- EIN3/EIL1是GA-乙烯信号整合节点

## 使用场景

### 研究GA-乙烯信号互作
- 验证DELLA在GA-乙烯协同中的作用
- 研究激素信号整合机制

### 研究弯钩发育
- 分析弯钩过度弯曲的分子基础
- 研究DELLA-EIN3/EIL1互作

## 相关突变体

- [[ein3-mutant]] - 乙烯信号转录因子
- [[etr1-3-mutant]] - 乙烯受体
- [[hls1-1-mutant]] - 弯钩发育必需因子

## 参考文献

1. An et al. (2012) Cell Research. DOI: 10.1038/cr.2012.29
2. Achard et al. (2003) - GA-乙烯协同发现
3. Sun & Gubler (2004) - DELLA功能综述

## 相关条目

- [[rgl3-mutant]]
- [[etr1-3-mutant]]
- [[ein3-mutant]]
- [[PAC]]
- [[hls1-1-mutant]]

---

**创建日期**: 2026-05-20
**来源文献**: An et al. (2012) Cell Research
**DOI**: 10.1038/cr.2012.29
