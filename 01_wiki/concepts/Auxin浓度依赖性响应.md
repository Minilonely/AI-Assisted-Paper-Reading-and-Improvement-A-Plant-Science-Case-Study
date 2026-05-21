---
title: Auxin浓度依赖性响应
aliases: [Auxin Concentration-Dependent Response, Auxin浓度解码]
created: 2026-05-19
tags: [concept, signaling, auxin]
source: 2019-Nature-TMK1-Auxin-Hook
doi: 10.1038/s41586-019-1069-7
inlinks: 3
---

# Auxin浓度依赖性响应

## 定义

不同浓度的Auxin激活不同信号通路，产生不同生物学输出的机制。

## 经典问题

**核心矛盾**：Auxin在多种组织中形成浓度梯度，但**不同浓度如何解码**产生不同输出？

### 历史背景
- **1930s-1940s**：Auxin被发现，浓度梯度被观察
- **2005-2007**：TIR1/AFB被鉴定为受体，但仅解释了降解通路
- **2010s**：Auxin功能多样性被广泛讨论，但浓度解码机制不明

## 本论文解答

### 双通路模型

| 浓度范围 | 激活通路 | IAA命运 | ARF状态 | 输出 |
|----------|----------|---------|---------|------|
| **低浓度**（<1 μM） | TIR1/AFB | 降解 | 激活 | 生长促进 |
| **高浓度**（>1 μM） | TMK1 | 稳定 | 抑制 | 生长抑制 |

### 通路对比

| 特征 | TIR1通路 | TMK1通路 |
|------|----------|----------|
| **受体位置** | 核内 | 细胞表面 |
| **IAA靶标** | 经典IAA（含Domain II） | 非经典IAA32/34（无Domain II） |
| **IAA命运** | 降解 | 稳定（磷酸化） |
| **输出** | ARF激活 | ARF抑制 |
| **激活阈值** | 低 | 高 |

## 生物学意义

### 1. 功能多样性
同一激素，不同浓度，不同输出。解释了Auxin的多功能性。

### 2. 空间特异性
Auxin梯度 → 不同区域激活不同通路 → 差异生长

### 3. 发育调控
形态建成依赖于浓度依赖性响应：
- **弯钩凹面**：高Auxin → TMK1 → 生长抑制
- **弯钩凸面**：低Auxin → TIR1 → 生长促进
- **结果**：差异生长 → 弯曲

## 类比

### 动物Morphogen
- **BMP、Shh**：浓度梯度决定细胞命运
- **阈值响应**：不同浓度激活不同基因
- **Auxin**：类似Morphogen的浓度依赖性

### 区别
- Morphogen：决定细胞**命运**（分化）
- Auxin：决定细胞**行为**（生长速率）

## 批判性思考

### 已阐明
- TMK1和TIR1通路并行存在
- 高浓度激活TMK1，低浓度激活TIR1
- 两通路产生相反输出

### 未阐明
1. **精确阈值**：TMK1激活的最低浓度是多少？
2. **交叉激活**：是否存在浓度范围两通路同时激活？
3. **组织特异性**：不同组织阈值是否不同？
4. **其他通路**：是否存在第三、第四条浓度依赖性通路？

## 开放问题

### 需要验证的假设
1. **阈值测量**：定量测定不同浓度下两通路的激活比例
2. **竞争性激活**：两通路是否竞争Auxin？
3. **其他组织**：TMK1是否在根、叶等组织也响应高浓度Auxin？

## 交叉引用

### 相关实体
- [[TMK1]] — 高浓度Auxin受体
- [[IAA32-34]] — TMK1通路的效应子
- [[ARF-family]] — 生长响应转录因子

### 相关概念
- [[差异生长]] — 浓度依赖性响应的典型应用
- [[Auxin-Gradient]] — 生长素梯度
- [[Apical-Hook-Development]] — 顶端弯钩发育

### 相关论文
- Bargmann et al. (2013) Mol Syst Biol 9:688 — Auxin响应图谱
- Cao et al. (2019) Nature 568:240-247 — TMK1通路

## 参考文献

1. Bargmann et al. (2013) A map of cell type-specific auxin responses. Mol Syst Biol 9:688
2. Kepinski & Leyser (2005) The Arabidopsis F-box protein TIR1 is an auxin receptor. Nature 435:446-451
3. Dharmasiri et al. (2005) The F-box protein TIR1 is an auxin receptor. Nature 435:441-445
4. Cao et al. (2019) TMK1-mediated auxin signalling regulates differential growth of the apical hook. Nature 568:240-247

## 相关条目

- [[Auxin-Gradient]]
- [[差异生长]]
- [[TMK1]]
- [[ARF-family]]
- [[IAA32-34]]

