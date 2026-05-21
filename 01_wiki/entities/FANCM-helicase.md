---
title: FANCM解旋酶
aliases: [FANCM, FANCM helicase, Fanconi anemia complementation group M]
created: 2026-05-07
tags: [protein, helicase, meiosis, crossover, wheat]
source_doi: 10.1038/s41467-022-31438-6
inlinks: 13
---

# FANCM解旋酶

## 概述

FANCM（Fanconi anemia complementation group M homolog）是一种DNA解旋酶，在减数分裂重组中发挥关键调控作用。FANCM属于DEAD-like解旋酶超家族，具有ATP依赖的DNA解旋酶活性。

## 结构特征

### 保守结构域

1. **DEXDc结构域**（DEAD-like helicases superfamily）
   - 位于N端
   - 氨基酸序列保守性：70.7% (135/191)
   - 具有ATP酶活性

2. **HELICc结构域**（Helicase superfamily c-terminal）
   - 位于C端
   - 氨基酸序列保守性：67.9% (93/137)
   - 参与DNA结合

### 小麦FANCM

- **四倍体小麦**: 2个同源基因（TtFANCM-A1, TtFANCM-B1）
- **六倍体小麦**: 3个同源基因（TaFANCM-A1, TaFANCM-B1, TaFANCM-D1）
- **序列保守性**: 三个同源基因间94.2%氨基酸一致性
- **与拟南芥同源性**: 38.8%总体氨基酸一致性

## 生物学功能

### 在减数分裂中的作用

#### 1. 维持强制性交叉（Obligate Crossover）

FANCM对于确保每对同源染色体至少形成一个交叉至关重要：

- **四倍体小麦fancm突变体**: 64%细胞出现单价体（野生型仅5%）
- **六倍体小麦fancm突变体**: 37%细胞出现单价体（野生型仅1.3%）
- **结果**: 染色体错误分离，花粉活力下降，种子减少

#### 2. 促进Class I交叉形成

FANCM促进干扰敏感的Class I交叉形成：

- **机制**: 通过定位HEI10蛋白到Pachytene期染色体
- **证据**: fancm突变体中HEI10焦点减少20-29%
- **时间窗口**: 在交叉成熟阶段（Pachytene-Diakinesis）发挥作用

#### 3. 抑制Class II交叉

FANCM抑制非干扰敏感的Class II交叉：

- **证据**: msh5/fancm双突变体中交叉数增加2.6倍
- **特征**: 增加的交叉符合泊松分布（无干扰）
- **意义**: FANCM是Class II交叉的负调控因子

### 分子机制

#### D-loop解旋模型

FANCM作为DNA解旋酶，可以解旋D-loop中间体：

1. **DSB形成**: SPO11催化DNA双链断裂
2. **链侵入**: 形成D-loop中间体
3. **FANCM作用**: 解旋姐妹染色单体间的D-loop
4. **结果**: 促进同源染色体间的重组

#### 与MHF1/MHF2协同

FANCM与MHF1和MHF2形成复合物：
- 增强DNA结合能力
- 提高解旋酶活性
- 协同调控重组中间体

## 表达与定位

### 减数分裂期动态

| 时期 | 焦点数 | 焦点大小 | 定位特征 |
|------|--------|----------|----------|
| Leptotene | 991±42 | 小(0.4µm) | 轴相关 |
| Early-zygotene | 20±1.3 | 大(0.7µm) | 部分与ASY1/ZYP1相关 |
| Mid-zygotene | 29±1.5 | 大 | 峰值，与Class I位点数相关 |
| Late-zygotene | 18±1.8 | 大 | 减少 |
| Pachytene | 12±1.0 | 大 | 进一步减少 |

### 与HEI10共定位

- **共定位比例**: 59% FANCM焦点与HEI10重叠
- **意义**: 参与Class I交叉形成
- **非共定位部分**: 41%，可能参与NCO形成

## 突变表型

### 拟南芥

- **inbred lines**: 交叉增加3倍
- **hybrid context**: 无显著影响
- **矛盾**: 交叉数增加但chiasmata减少

### 小麦

| 性状 | 四倍体fancm | 六倍体fancm |
|------|-------------|-------------|
| 种子数 | 减少36% | 减少15% |
| 花粉活力 | 76% (WT 92%) | - |
| 单价体/细胞 | 0.98对 | 0.53对 |
| 交叉数/细胞 | 减少18% | 减少9% |
| 遗传图距 | 无显著变化 | 增加31% |

### 其他物种

- **Brassica**: 交叉增加
- **水稻**: 交叉增加
- **豌豆**: 交叉增加
- **莴苣**: 强制性交叉丢失

## 研究意义

### 基础研究

1. **理解减数分裂调控**: FANCM是交叉形成的关键调控因子
2. **交叉干扰机制**: 参与Class I vs Class II交叉的平衡
3. **多倍体适应性**: 解释多倍体如何维持减数分裂稳定性

### 应用研究

1. **作物育种**: fancm突变可增加重组，加速育种
2. **遗传图谱构建**: 提高标记密度
3. **新基因组合**: 创造新的等位基因组合

## 研究方法

### 突变体创建

1. **TILLING**: EMS诱变筛选
   - 四倍体: K3873, K0234, K3842
   - 六倍体: C0641, C1195, C0827

2. **VIGS**: 病毒诱导基因沉默
   - 靶点: TaFANCM-A1 cds 259-572 bp
   - 接种时间: 4-4.5叶期（约28天）

### 检测方法

1. **细胞学分析**: 单价体/二价体计数
2. **免疫定位**: HEI10, FANCM抗体
3. **遗传作图**: KASP标记, Axiom芯片
4. **FISH**: 染色体识别

## 参考文献

1. Crismani W et al. (2012) Nature Genetics 44: 82-86
2. Desjardins SD et al. (2022) Nature Communications 13: 3644
3. Mercier R et al. (2015) Annu Rev Plant Biol 66: 297-327

## 相关实体

- [[HEI10]] - Class I交叉标记蛋白
- [[Class-I-Crossover]] - I型交叉
- [[Class-II-Crossover]] - II型交叉
- [[MSH4-MSH5]] - MutSγ复合物

---

*最后更新: 2026-05-07*
*来源论文: 10.1038/s41467-022-31438-6*


## 🔗 相关条目

**减数分裂相关蛋白:**
- [[MSH4-MSH5]]
- [[MUS81-EME1]]
- [[ZMM-complex]]

**交叉互换:**
- [[Crossover]]
- [[HEI10]]
- [[MLH1]]

**相关概念:**
- [[meiotic-crossover]]
- [[Meiotic-Recombination]]


---

## 相关链接

- [[meiosis-regulation]]

- [[Class-II-Crossover]]

- [[Class-I-Crossover]]

- [[fancm-mutant]]

## 相关条目

- [[ZMM-complex]]
- [[Class-I-Crossover]]
- [[Class-II-Crossover]]
- [[MLH1]]
- [[MUS81-EME1]]

