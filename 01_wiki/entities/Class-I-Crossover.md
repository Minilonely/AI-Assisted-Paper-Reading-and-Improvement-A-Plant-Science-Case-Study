---
title: Class I交叉
aliases: [Class I Crossover, Class-I-CO, 干扰敏感型交叉, ZMM依赖型交叉]
created: 2026-05-07
tags: [concept, meiosis, crossover, interference, ZMM]
source_doi: 10.1038/s41467-022-31438-6
inlinks: 31
---

# Class I交叉

## 概述

Class I交叉（Class I Crossover）是减数分裂中干扰敏感型交叉，由ZMM蛋白复合物介导形成，通过Double Holliday Junction（dHJ）途径产生。Class I交叉是大多数真核生物中主要的交叉类型，确保同源染色体正确分离。

## 定义特征

### 核心特征

1. **干扰敏感性（Crossover Interference）**
   - 相邻交叉间存在距离约束
   - 一个交叉的存在抑制邻近交叉形成
   - 分布偏离泊松分布

2. **ZMM蛋白依赖**
   - 需要8个ZMM蛋白协同作用
   - 包括MSH4, MSH5, ZIP4, MER3, SHOC1, HEI10, PTD, ZIP3

3. **Double Holliday Junction途径**
   - 通过dHJ中间体形成
   - 交叉与非交叉同时产生

### 数量特征

| 物种 | Class I交叉比例 | 总交叉数 | Class I交叉数 |
|------|-----------------|----------|---------------|
| 拟南芥 | ~85% | 10 | 8-9 |
| 小麦（四倍体） | ~90% | 26 | 23-24 |
| 小麦（六倍体） | ~90% | 40 | 36-37 |
| 酵母 | ~70% | 4 | 3 |

## 形成机制

### ZMM蛋白复合物

ZMM蛋白协同调控Class I交叉形成：

```
DSB → RAD51/DMC1介导链侵入 → ZMM蛋白组装 → dHJ形成 → Class I CO
```

#### 关键ZMM蛋白

| 蛋白 | 功能 | 突变表型 |
|------|------|----------|
| MSH4-MSH5 | MutSγ复合物，识别HJ | CO减少90% |
| ZIP4 | 交叉形成必需 | CO减少90% |
| MER3 | HJ解旋酶 | CO减少 |
| HEI10 | E3泛素连接酶 | CO减少 |
| SHOC1 | 交叉形成因子 | CO减少 |

### Double Holliday Junction途径

1. **DSB形成**: SPO11催化
2. **链侵入**: RAD51/DMC1介导
3. **dHJ形成**: 双Holliday junction中间体
4. **解旋**: MUS81或其他解旋酶
5. **交叉形成**: dHJ解旋产生CO或NCO

## 交叉干扰

### 干扰机制

Class I交叉具有干扰敏感性：

1. **干扰系数**: γ = 0.5-0.8（小麦）
2. **分布特征**: 均匀分布，避免相邻交叉
3. **意义**: 确保交叉沿染色体均匀分布

### 干扰测量方法

1. **泊松分布偏离度**
   - Class I交叉分布偏离泊松分布
   - Class II交叉符合泊松分布

2. **Coefficient of Coincidence (CoC)**
   - CoC = 观察双交叉数 / 预期双交叉数
   - Class I: CoC < 1（有干扰）
   - Class II: CoC ≈ 1（无干扰）

3. **γ干扰系数**
   - γ = 1 - CoC
   - 小麦Class I: γ ≈ 0.5-0.8

## 强制性交叉

### Obligate Crossover

每对同源染色体必须至少形成一个交叉：

1. **生物学意义**
   - 确保同源染色体正确配对
   - 防止单价体形成
   - 保证染色体正确分离

2. **Class I的作用**
   - Class I交叉是强制性交叉的主要来源
   - Class II交叉不能替代强制性交叉

3. **FANCM的调控**
   - FANCM缺失导致强制性交叉丢失
   - 64%四倍体fancm细胞出现单价体
   - 表明FANCM维持Class I交叉形成

## 检测方法

### HEI10免疫定位

HEI10是Class I交叉的标记蛋白：

- **Pachytene期**: HEI10焦点数 ≈ Class I交叉数
- **Diakinesis期**: HEI10焦点数 ≈ 成熟交叉数

### 细胞学分析

通过二价体形态推断交叉数：

- **环状二价体**: ≥2个交叉
- **杆状二价体**: 1个交叉
- **单价体**: 0个交叉

### 遗传作图

通过遗传距离推断交叉数：

- **1 cM ≈ 1个交叉/100个配子**
- **干扰分析**: 通过标记间距离分布

## 与Class II交叉的区别

| 特征 | Class I | Class II |
|------|---------|----------|
| 干扰敏感性 | 有 | 无 |
| ZMM依赖 | 是 | 否 |
| 形成途径 | dHJ | MUS81依赖 |
| 比例 | 85-90% | 10-15% |
| 强制性交叉 | 主要来源 | 不能替代 |
| 分布 | 均匀 | 随机 |

## 审稿人关注点

### Nature Communications审稿意见

**Reviewer #1质疑**:
> "Although there is a notable decrease (20%) in HEI10 foci in mutants at pachytene stage, it still seems ambiguous to say that FANCM directly promotes class I COs."

**关键问题**:
1. HEI10是否完全代表Class I交叉？
2. 如何区分Class I和Class II交叉？
3. Class I交叉减少是否必然导致强制性交叉丢失？

## 参考文献

1. Mercier R et al. (2015) Annu Rev Plant Biol 66: 297-327
2. Desjardins SD et al. (2022) Nature Communications 13: 3644
3. Osman K et al. (2011) New Phytol 190: 523-544

## 相关实体

- [[Class-II-Crossover]] - II型交叉
- [[crossover-interference]] - 交叉干扰
- [[HEI10]] - Class I交叉标记蛋白
- [[FANCM-helicase]] - FANCM解旋酶
- [[MSH4-MSH5]] - MutSγ复合物

---

*最后更新: 2026-05-07*
*来源论文: 10.1038/s41467-022-31438-6*

## 🔗 相关条目

**交叉互换类型:**
- [[Crossover]]
- [[Class-II-Crossover]]
- [[meiotic-crossover]]

**交叉互换概念:**
- [[Crossover-Landscape]]
- [[crossover-hotspot]]
- [[crossover-interference]]

**相关基因:**
- [[HEI10]]
- [[FANCM]]
- [[MLH1]]


---

## 相关链接

- [[Class-II-Crossover]]

- [[fancm-mutant]]

## 相关条目

- [[FANCM]]
- [[MLH1]]
- [[Class-II-Crossover]]
- [[crossover-hotspot]]
- [[crossover-interference]]

