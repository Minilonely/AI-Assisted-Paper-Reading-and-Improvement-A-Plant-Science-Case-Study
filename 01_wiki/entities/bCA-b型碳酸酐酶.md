---
title: bCA-b型碳酸酐酶
aliases: [bCA, beta carbonic anhydrase, bCA2, bCA6]
category: entities
created: 2026-05-20
updated: 2026-05-20
tags: [enzyme, carbonic-anhydrase, Physcomitrium, 3D-growth]
source: 2024-CB-single-cell-Physcomitrium-patens
doi: 10.1016/j.celrep.2024.114524
---

# bCA-b型碳酸酐酶

## 基本定义

**定义**：beta型碳酸酐酶（beta carbonic anhydrase, bCA）是催化 CO₂ + H₂O ⇌ HCO₃⁻ + H⁺ 可逆反应的金属酶，在植物光合作用、pH稳态和信号传导中发挥重要作用。

**基因家族**：
- 在 *Physcomitrium patens* 中有多个 bCA 基因（bCA2, bCA6 等）
- 属于 β-CA 家族，与 α-CA（动物）、γ-CA（细菌）结构不同

## 在本研究中的发现

### Chen et al. (2024) Cell Reports

**表达模式**：
- **2D原丝体高表达**：bCA2, bCA6 在丝状体尖端延伸细胞中高表达
- **3D配子体低表达**：芽分化后表达下降
- **与光合作用协同**：bCAs 与光合作用基因（PSAD-2-2 等）共表达

**功能验证**：
- **bcaq 四重突变体**：配子体叶片发育缺陷
- **但不影响 2D→3D 转变本身**：说明 bCAs 主要影响 3D 组织的形态建成

**WGCNA 分析**：
- bCAs 与生长素信号通路基因共表达
- 提示可能参与生长素响应的调控

## 分子功能/机制

```
CO₂ + H₂O ←bCA→ HCO₃⁻ + H⁺
              ↓
        光合作用碳供应
              ↓
        细胞pH稳态
              ↓
        生长素信号？（推测）
              ↓
        3D配子体发育
```

**可能的机制**：
1. **光合作用支持**：提供 HCO₃⁻ 作为光合作用底物
2. **pH 调控**：维持细胞质 pH，影响酶活性
3. **生长素响应**：通过 pH 变化影响生长素极性运输（待验证）

## 审稿人关注点

### 功能特异性
- **问题**：bCAs 是影响光合作用还是直接影响发育？
- **证据**：bcaq 突变体配子体缺陷，但原丝体正常
- **推测**：可能通过代谢影响发育，而非直接调控

### 与生长素的关系
- **问题**：bCAs 如何与生长素信号关联？
- **现状**：共表达分析提示关联，但机制不清
- **需要**：遗传互作实验验证

## 实验方法

### 遗传材料
- **bcaq 四重突变体**：bca2 bca6 等多基因敲除
- **CRISPR-LbCas12a**：在 P. patens 中高效实现多重敲除

### 分析方法
- **scRNA-seq**：解析 bCAs 在不同细胞类型的表达
- **WGCNA**：共表达网络分析，发现与生长素通路的关联

## 交叉引用

### 相关实体
- [[Physcomitrium-patens]] — 研究模式系统
- [[2D-3D-growth-transition]] — bCAs 在此过程中发挥作用
- [[hdWGCNA]] — 发现 bCAs 与生长素共表达的分析方法

### 相关概念
- [[scRNA-seq-cell-atlas]] — 单细胞转录组图谱

## 未解问题

1. ⚠️ **机制不清**：bCAs 如何影响配子体发育？
2. ⚠️ **生长素关联**：bCAs 与生长素信号的因果关系？
3. ⚠️ **进化保守性**：在维管植物中是否有类似功能？

## 参考文献

1. Chen et al. (2024) Cell Reports. DOI: 10.1016/j.celrep.2024.114524
2. Fabre et al. (2007) Plant Physiol — P. patens bCA 基因家族
3. Moroney et al. (2001) Plant Physiol — 植物 CA 功能综述

## 相关条目

- [[2D-3D-growth-transition]]
- [[Physcomitrium-patens]]
- [[hdWGCNA]]
- [[scRNA-seq-cell-atlas]]

---

**创建日期**: 2026-05-20
**更新日期**: 2026-05-20
**来源文献**: Chen et al. (2024) Cell Reports
**DOI**: 10.1016/j.celrep.2024.114524
