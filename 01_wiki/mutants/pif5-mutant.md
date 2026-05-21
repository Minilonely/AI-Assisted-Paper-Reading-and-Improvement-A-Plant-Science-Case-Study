---
title: pif5突变体
aliases: [pif5 mutant, PIF5 mutant, pif5-1, PHYTOCHROME INTERACTING FACTOR 5]
category: mutants
created: 2026-05-20
tags: [mutant, PIF5, light-signaling, apical-hook, Arabidopsis, transcription-factor]
source: 2012-Dev-WAG2-Apical-Hook-Opening
doi: 10.1242/dev.081240
gene: PIF5 (PHYTOCHROME INTERACTING FACTOR 5, AT3G59060)
---

# pif5突变体

## 基本信息

**基因**: PIF5 (PHYTOCHROME INTERACTING FACTOR 5)
**基因ID**: AT3G59060
**突变体类型**: 功能缺失突变体
**功能分类**: 光调控转录因子（bHLH家族）
**功能角色**: 弯钩发育正调控因子

## 构建方法

- **类型**: T-DNA插入突变体
- **常用等位基因**: pif5-1, pif5-2
- **验证**: 基因型鉴定

## 表型特征

### 弯钩发育表型
- **弯钩形成**: 减弱
- **WAG2表达**: 降低
- **光响应**: 增强（光抑制弯钩）

### 与GA的关系
- **GA响应**: 受损
- **DELLA-PIF5**: 互作关系

## 分子机制

```
野生型：
GA ──降解──> DELLA ──释放──> PIF5 ──激活──> WAG2 ──> 弯钩维持
    ↓
暗条件下弯钩形成

pif5突变体：
无PIF5 ──> WAG2表达降低 ──> 弯钩形成减弱
    ↓
光抑制弯钩增强
```

**PIF5功能**:
- 作为bHLH转录因子
- 直接结合WAG2启动子
- 调控弯钩发育
- 光降解PIF5抑制弯钩

## 实验验证

### 表达调控
- **GA诱导**: GA诱导PIF5表达
- **光抑制**: 光降解PIF5

### 遗传验证
- **pif5单突变体**: 弯钩减弱
- **PIF5ox**: 弯钩增强

### ChIP验证
- **PIF5-WAG2**: PIF5直接结合WAG2启动子

## 使用场景

### 研究光-弯钩调控
- 验证PIF5在光调控弯钩中的作用
- 研究光降解PIF5机制

### 研究GA-PIF通路
- 分析GA-DELLA-PIF5通路
- 研究激素信号整合

## 相关突变体

- [[della-mutant]] - GA信号抑制因子
- [[wag2-mutant]] - PIF5下游靶标
- [[pif1-mutant]] - PIF家族成员
- [[pif3-mutant]] - PIF家族成员

## 参考文献

1. de Lucas et al. (2008) - DELLA-PIF互作
2. Willige et al. (2012) Development. DOI: 10.1242/dev.081240
3. Feng et al. (2008) - PIF功能

## 相关条目

- [[pif3-mutant]]
- [[wag2-mutant]]
- [[della-mutant]]
- [[pif1-mutant]]

---

**创建日期**: 2026-05-20
**来源文献**: Willige et al. (2012) Development
**DOI**: 10.1242/dev.081240