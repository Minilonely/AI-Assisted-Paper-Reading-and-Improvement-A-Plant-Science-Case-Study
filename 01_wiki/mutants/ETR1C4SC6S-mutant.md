---
title: ETR1C4SC6S突变体
aliases: [ETR1C4SC6S mutant, ETR1二硫键突变体, C4SC6S]
category: mutants
created: 2026-05-20
tags: [mutant, ETR1, ethylene, ER-redox, Arabidopsis, disulfide-bond]
source: Paper-14-2026-Cell-ER-Redox-Ethylene-Receptors
doi: 10.1016/j.cell.2026.04.004
gene: ETR1 (ETHYLENE RESPONSE 1, AT1G66340)
---

# ETR1C4SC6S突变体

## 基本信息

**基因**: ETR1 (ETHYLENE RESPONSE 1)
**基因ID**: AT1G66340
**突变体类型**: 点突变体（Cys→Ser）
**功能分类**: ER氧化还原感知缺陷型
**突变位点**: Cys4和Cys6（二硫键位点）

## 构建方法

- **类型**: 点突变（C4S, C6S）
- **目的**: 破坏ETR1二硫键
- **验证**: 非还原胶检测二聚体缺失

## 表型特征

### DTT响应表型
- **DTT超敏**: 对DTT处理高度敏感
- **三重反应**: DTT诱导更强的三重反应
- **EIN3积累**: DTT诱导更强的EIN3积累

### 在不同背景下的表现
- **etr1 ers1双突变体背景**: 部分功能保留
- **五突变体背景**: 几乎无功能
- **结论**: 二硫键在无其他受体时必需

### 蛋白稳定性
- **稳定性降低**: ETR1C4SC6S蛋白稳定性降低
- **降解加速**: DTT加速降解（3小时）

## 分子机制

```
野生型ETR1：
Cys4-Cys6二硫键 ──> ETR1二聚体稳定 ──> 正常乙烯信号
    ↓
ER氧化还原感知功能

ETR1C4SC6S突变体：
无二硫键 ──> ETR1不稳定 ──> DTT超敏
    ↓
ER氧化还原感知缺陷
```

**二硫键功能**:
- 稳定ETR1构象
- 感知ER氧化还原状态
- 维持ETR1-EIN2互作

## 实验验证

### 二硫键检测
- **非还原胶**: 二聚体（D）vs 单体（M）
- **DTT处理**: D→M转换
- **ETR1C4SC6S**: 无二聚体

### 功能验证
- **DTT超敏**: 在五突变体背景下DTT超敏
- **部分功能**: 在双突变体背景下部分功能
- **稳定性**: CHX chase检测稳定性降低

### 结构预测
- **AlphaFold3**: ETR1C4SC6S跨膜区构象改变
- **分子动力学**: 300 ns模拟

## 二硫键位置效应

| 位置 | 突变体 | 功能 |
|------|--------|------|
| 4/6 | ETR1C4SC6S | 天然位置，功能正常（突变后缺陷） |
| 5/7 | ETR1C5SC7S | 可恢复功能 |
| 7/9 | ETR1C7SC9S | 可恢复功能 |
| 3/5 | ETR1C3SC5S | 张力不足，不能稳定 |
| 9/11 | ETR1C9SC11S | 锁定非功能构象 |

## 使用场景

### 研究ER氧化还原感知
- 验证ETR1二硫键在ER氧化还原感知中的作用
- 研究ER稳态与激素信号的连接

### 研究乙烯信号调控
- 分析独立于乙烯的信号激活机制
- 研究ETR1构象与功能的关系

### 研究环境适应
- 低氧响应
- 光形态建成

## 相关突变体

- [[etr1-3-mutant]] - ETR1经典突变体
- [[ein3-mutant]] - 乙烯信号转录因子

## 参考文献

1. Hao et al. (2026) Cell. DOI: 10.1016/j.cell.2026.04.004
2. Guo lab - 乙烯信号研究
3. ETR1二硫键发现（1990s）

## 相关条目

- [[etr1-3-mutant]]
- [[ein3-mutant]]

---

**创建日期**: 2026-05-20
**来源文献**: Hao et al. (2026) Cell
**DOI**: 10.1016/j.cell.2026.04.004