---
title: 2D到3D生长转变（植物）
aliases: [2D-to-3D growth transition, 2D-3D转变, 植物三维形态建成]
created: 2026-05-14
tags: [concept, plant-development, evo-devo, morphology]
source: 2024-CB-single-cell-Physcomitrium-patens
doi: 10.1016/j.celrep.2024.114524
inlinks: 6
---

# 2D到3D生长转变（植物）

## 基本定义
**定义**：植物从二维（2D）生长模式转变为三维（3D）生长模式的过程，是陆生植物（embryophytes）约4.5亿年前登陆时关键的形态创新。

**核心问题**：
- 是什么决定了丝状体细胞维持2D尖端延伸 vs 进入3D芽分化？
- 3D模式的分子机制在陆生植物中是否保守？

## 在苔藓P. patens中的表现
- **2D阶段**：原丝体（丝状藻丝+鞘丝）通过尖端延伸生长
- **3D阶段**：侧枝起始细胞→芽→配子体（具叶状结构）
- 约5%的侧枝细胞进入芽分化途径（Aoyama et al., 2012）

## 关键研究发现

### Chen et al. (2024) Cell Reports
- scRNA-seq揭示了2D和3D细胞具有截然不同的分子特征：
  - **2D尖端延伸**：主要依赖光合作用相关基因（bCA2, bCA6, PSAD-2-2等）
  - **3D芽分化**：需要细胞壁重塑、生长素信号和细胞分裂的多过程协同
- WGCNA发现b型碳酸酐酶（bCAs）与生长素通路共表达
- bcaq四重突变体配子体叶片发育缺陷，但**不影响2D→3D转变本身**

### 已知调控基因
| 基因 | 功能 | 参考文献 |
|------|------|---------|
| APB (AP2-type TF) | 决定芽干细胞身份 | Aoyama et al., 2012 |
| DEK1 | 负调控芽形成，正调控分裂面 | Perroud et al., 2014 |
| CLE1-7 / RPK2 | 调控分裂面向和原丝体干细胞活性 | Whitewoods et al., 2018 |
| NOG1 / NOG2 | 芽形成和3D生长建立的正调控因子 | Moody et al., 2018, 2021 |
| myoXIa / ROP1 / Rab-E14 | 极化运输和尖端延伸 | Vidali et al., 2010; Orr et al., 2021 |

## 比较分析
- **被子植物**：2D→3D转变发生在胚胎发育阶段，破坏此过程通常是致死的
- **苔藓植物**：原丝体可无限繁殖2D生长，诱导后才进入3D→适合研究
- **进化意义**：3D生长使植物能够建立更复杂的组织结构，可能是陆地适应的前提

## 未解问题
- 侧枝起始细胞的命运决定机制（生长素梯度？局部信号？）
- 已鉴定的基因在维管植物中是否功能保守？
- bCAs影响生长素响应的具体分子机制

## 交叉引用
- [[Physcomitrium-patens|Physcomitrium patens（小立碗藓）]] — 研究2D-3D转变的模式系统
- [[bCA-b型碳酸酐酶|bCA（b型碳酸酐酶）]] — 在3D配子体发育中发挥作用
- [[scRNA-seq-cell-atlas|单细胞转录组图谱（scRNA-seq Atlas）]] — 解析细胞异质性的工具

## 参考文献
1. Chen et al. (2024) Cell Reports. DOI: 10.1016/j.celrep.2024.114524
2. Moody (2019) Curr Opin Plant Biol. DOI: 10.1016/j.pbi.2018.10.001
3. Whitewoods et al. (2018) Curr Biol. DOI: 10.1016/j.cub.2018.05.068

## 相关条目
- [[Response-Triple-Evidence-Strategy]]
