---
title: Inbreeding Coefficient (FIS)
aliases: [近交系数, F-statistics]
source_paper: 10.1038/s41467-022-34795-4
tags: [entities, population-genetics, evolution]
created: 2026-05-10
doi: 10.1038/s41467-022-34795-4
inlinks: 8
---

# Inbreeding Coefficient (FIS)

## 定义

近交系数（Inbreeding Coefficient, FIS）是衡量个体或群体近交程度的指标，表示实际杂合度与期望杂合度的偏差。

## 数学表达

### FIS的计算

```
FIS = (He - Ho) / He

其中：
He = 期望杂合度（基于Hardy-Weinberg平衡）
Ho = 观察杂合度
```

### 取值范围

- **FIS = 0**：随机交配，杂合度符合HWE
- **FIS > 0**：近交，杂合度低于期望
- **FIS < 0**：远交或杂合子优势，杂合度高于期望

## 生物学意义

### 1. 近交衰退

**FIS > 0.5**：严重近交
- 隐性有害基因纯合
- 适合度下降
- 灭绝风险增加

### 2. 遗传多样性

**FIS接近0**：遗传多样性高
- 杂合度维持
- 进化潜力强
- 适应能力强

### 3. 交配系统

- **自交物种**：FIS通常 > 0.5
- **远交物种**：FIS通常 < 0.1
- **混合交配**：FIS变化大

## 在本研究中的应用

### 拟南芥的交配系统

**Arabidopsis lyrata**：混合交配系统

- 北美群体：FIS = 0.2-0.8（自交为主）
- 欧洲群体：FIS = -0.24 to -0.64（远交为主）

### TE效应的FIS依赖性

**核心发现**：
TE对杂合度的影响依赖FIS值：

| FIS范围 | TE效应 | 解释 |
|---------|--------|------|
| FIS > 0.6 | 显著 | 近交压力下TE维持杂合度 |
| FIS < 0.6 | 不显著 | 远交群体杂合度本来就高 |

**机制**：
- 近交降低背景杂合度
- TE下游区域通过平衡选择维持杂合度
- 形成TE效应的"近交特异性"

## FIS的计算方法

### 1. 基于基因型频率

```
FIS = 1 - (Ho / He)

Ho = 观察杂合子频率
He = 2p(1-p)  # p为等位基因频率
```

### 2. 基于系谱

```
FIS = Σ(1/2)^n * (1 + FA)

n = 共同祖先到个体的代数
FA = 共同祖先的近交系数
```

### 3. 基于分子标记

使用SNP数据估计：
- PLINK软件
- VCFtools
- 自定义脚本

## FIS与其他F统计量的关系

### F-statistics层次

```
FIT: 总体近交系数（相对于总群体）
FIS: 个体内近交系数（相对于亚群体）
FST: 亚群体间分化系数

关系：FIT = FIS + (1-FIS)*FST
```

### 解读

- **FST高**：群体间分化大
- **FIS高**：群体内近交严重
- **FIT高**：总体近交程度高

## 影响FIS的因素

### 1. 交配系统

- 自交：FIS高
- 远交：FIS低
- 混合：FIS中等

### 2. 有效群体大小

- 小群体：近交增加，FIS升高
- 大群体：近交减少，FIS降低

### 3. 选择压力

- 净化选择：清除有害等位基因，FIS降低
- 平衡选择：维持杂合度，FIS降低

### 4. 群体历史

- 瓶颈：FIS升高
- 扩张：FIS降低
- 迁移：FIS变化

## 本研究的FIS梯度

### 北美群体

**FIS分布**：
- 最小值：0.2
- 最大值：0.8
- 中位数：0.6

**TE效应**：
- 在FIS > 0.6的群体中显著
- 在FIS < 0.6的群体中不显著

### 欧洲群体

**FIS分布**：
- 最小值：-0.64
- 最大值：-0.24
- 中位数：-0.44

**TE效应**：
- 不显著（FIS < 0）

## FIS与杂合度的关系

### 理论关系

```
Ho = He * (1 - FIS)

当FIS升高时，Ho降低
```

### 本研究的例外

**TE下游区域**：
- FIS高（> 0.6）
- 但Ho不降低（维持高水平）
- **违反理论预期** → 提示TE的特殊作用

## 参考文献

1. De Kort et al. (2022) Nature Communications - FIS依赖的TE效应
2. Wright (1951) - F统计量的提出
3. Hedrick (2005) - 群体遗传学教科书

---

**创建日期**：2026-05-10
**来源论文**：10.1038/s41467-022-34795-4
**字数**：约800字

---

## 相关条目

### 同集群条目
- [[Balancing-Selection]] — 平衡选择
- [[Physical-Shape-Selection]] — 物理形状选择
- [[Inbreeding-Coefficient-FIS]] — 近交系数
- [[NRPE3B]] — Pol V亚基3B
### 跨集群连接
- [[Transposable-Elements]] — 转座子
- [[RdDM-pathway]] — RdDM通路
- [[heterosis]] — 杂种优势

## 相关链接

- [[Heterochiasmy]]
- [[Balancing-Selection]]
- [[Meiotic-Recombination]]
