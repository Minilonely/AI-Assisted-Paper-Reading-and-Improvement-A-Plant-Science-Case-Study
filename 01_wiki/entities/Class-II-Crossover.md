---
title: Class II交叉
aliases: [Class II Crossover, Class-II-CO, 非干扰敏感型交叉, MUS81依赖型交叉]
created: 2026-05-07
tags: [concept, meiosis, crossover, MUS81, non-interfering]
source_doi: 10.1038/s41467-022-31438-6
inlinks: 28
---

# Class II交叉

## 概述

Class II交叉（Class II Crossover）是减数分裂中非干扰敏感型交叉，由MUS81-EME1内切酶复合物介导形成。Class II交叉不依赖ZMM蛋白，分布符合泊松分布，是Class I交叉的补充途径。

## 定义特征

### 核心特征

1. **无干扰敏感性（No Crossover Interference）**
   - 相邻交叉间无距离约束
   - 分布符合泊松分布
   - 随机分布

2. **MUS81-EME1依赖**
   - 由MUS81-EME1内切酶复合物介导
   - 不依赖ZMM蛋白
   - 独立的交叉形成途径

3. **替代途径**
   - Class I缺失时可被激活
   - 不能替代强制性交叉
   - 补充Class I交叉

### 数量特征

| 物种 | Class II交叉比例 | 总交叉数 | Class II交叉数 |
|------|------------------|----------|----------------|
| 拟南芥 | ~15% | 10 | 1-2 |
| 小麦（四倍体） | ~10% | 26 | 2-3 |
| 小麦（六倍体） | ~10% | 40 | 4-5 |
| 酵母 | ~30% | 4 | 1 |

## 形成机制

### MUS81-EME1途径

Class II交叉通过MUS81-EME1内切酶途径形成：

```
DSB → 链侵入 → D-loop/HJ中间体 → MUS81-EME1切割 → Class II CO
```

#### MUS81-EME1复合物

| 亚基 | 功能 | 特征 |
|------|------|------|
| MUS81 | 内切酶活性 | XPF家族成员 |
| EME1 | 调节亚基 | 增强酶活性 |

### 底物特异性

MUS81-EME1可切割多种DNA结构：

1. **D-loop**: 链侵入中间体
2. **Holliday Junction**: 四链交叉结构
3. **Flap DNA**: 分叉DNA结构
4. **Nick HJ**: 带缺口的HJ

## 与Class I的区别

| 特征 | Class I | Class II |
|------|---------|----------|
| 干扰敏感性 | 有 | 无 |
| ZMM依赖 | 是 | 否 |
| 形成途径 | dHJ | MUS81-EME1 |
| 比例 | 85-90% | 10-15% |
| 强制性交叉 | 主要来源 | 不能替代 |
| 分布 | 均匀 | 随机/泊松 |
| HEI10标记 | 是 | 否 |

## FANCM的调控作用

### FANCM抑制Class II交叉

FANCM是Class II交叉的负调控因子：

1. **证据来源**
   - msh5/fancm双突变体中交叉数增加2.6倍
   - 增加的交叉符合泊松分布（无干扰）
   - 表明Class II交叉被激活

2. **分子机制**
   - FANCM解旋D-loop中间体
   - 减少MUS81-EME1的底物
   - 抑制Class II交叉形成

### 实验证据

| 基因型 | 交叉数/细胞 | 环状二价体比例 | 分布特征 |
|--------|-------------|----------------|----------|
| WT | 26 | 70% | 有干扰 |
| Ttfancm | 22 | 60% | 有干扰 |
| Ttmsh5 | 4.7 | 3.2% | 无干扰（泊松） |
| Ttmsh5 Ttfancm | 12.4 | 21% | 无干扰（泊松） |

**关键发现**: Ttmsh5 Ttfancm双突变体交叉数比Ttmsh5单突变增加2.6倍，证明Class II交叉被激活。

## 检测方法

### 泊松分布分析

Class II交叉分布符合泊松分布：

1. **泊松分布公式**: P(k) = (λ^k × e^(-λ)) / k!
2. **拟合检验**: χ²检验或Kolmogorov-Smirnov检验
3. **判定标准**: p > 0.05则符合泊松分布

### MUS81免疫定位

MUS81焦点可标记Class II交叉位点：

- **局限性**: MUS81抗体特异性需验证
- **审稿人质疑**: Nature Communications审稿人质疑MUS81抗体特异性

### 遗传分析

通过干扰分析推断Class II交叉：

1. **CoC分析**: CoC ≈ 1表明无干扰
2. **分布分析**: 符合泊松分布
3. **突变体分析**: zmm突变体中的交叉为Class II

## 审稿人关注点

### Nature Communications审稿意见

**Reviewer #3质疑**:
> "Immunostaining against MUS81 was conducted using a primary antibody (Ab) raised against TaMUS81, which was first described in a previous paper (Desjardins et al., 2020). Unless I am mistaken, the specificity of this antibody has never been validated."

**作者回应**:
- 删除MUS81免疫定位数据
- 依靠msh5/fancm双突变体证据

### 关键问题

1. **如何区分Class I和Class II交叉？**
   - 干扰分析
   - 突变体分析
   - 免疫定位（需验证抗体）

2. **Class II交叉能否替代强制性交叉？**
   - 不能
   - fancm突变体仍出现单价体
   - 表明Class II不能替代Class I的强制性交叉功能

3. **FANCM如何选择性抑制Class II？**
   - 解旋D-loop中间体
   - 减少MUS81底物
   - 具体机制仍需研究

## 生物学意义

### 补充途径

Class II交叉作为Class I的补充：

1. **正常情况**: 仅占10-15%
2. **Class I缺失时**: 可被激活
3. **功能**: 增加遗传多样性

### 育种应用

Class II交叉激活可增加重组：

1. **fancm突变**: 增加交叉31%
2. **育种价值**: 创造新的基因组合
3. **局限**: 不能解决强制性交叉问题

## 参考文献

1. Berchowitz LE et al. (2007) Genes Dev 21: 2995-3008
2. Desjardins SD et al. (2022) Nature Communications 13: 3644
3. Mercier R et al. (2015) Annu Rev Plant Biol 66: 297-327

## 相关实体

- [[Class-I-Crossover]] - I型交叉
- [[crossover-interference]] - 交叉干扰
- [[FANCM-helicase]] - FANCM解旋酶
- [[MUS81-EME1]] - MUS81-EME1复合物

---

*最后更新: 2026-05-07*
*来源论文: 10.1038/s41467-022-31438-6*

## 🔗 相关条目

**交叉互换类型:**
- [[Crossover]]
- [[Class-I-Crossover]]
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

- [[Crossover-Landscape]]

- [[Class-I-Crossover]]

## 相关条目

- [[FANCM]]
- [[Class-I-Crossover]]
- [[MLH1]]
- [[crossover-hotspot]]
- [[crossover-interference]]

