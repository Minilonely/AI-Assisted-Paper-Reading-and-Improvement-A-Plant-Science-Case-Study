---
title: StkyC结构域
category: concepts
created: 2026-05-19
source: Paper-28
inlinks: 2
---

# StkyC结构域

## 定义

StkyC结构域是MBD蛋白的C端结构域，负责介导蛋白互作，是MBD蛋白招募下游效应因子的关键功能模块。该结构域决定了MBD蛋白的功能特异性，不同MBD蛋白通过StkyC结构域招募不同的蛋白复合体。

## 功能特点

### 结构域特异性

StkyC结构域具有蛋白互作特异性，不同MBD蛋白的StkyC结构域招募不同的下游复合体：

**MBD5/6的StkyC结构域**：
- 招募ACD15-ACD21-SLN复合体
- 介导基因沉默功能
- 维持TE和甲基化基因的抑制状态

**MBD7的StkyC结构域**：
- 招募IDM3-IDM2-IDM1复合体
- 介导DNA去甲基化功能
- 促进基因表达激活

### 功能验证

本研究通过域交换实验验证了StkyC结构域的功能特异性：

1. **实验设计**：将MBD7的StkyC结构域融合到MBD6
2. **预期效果**：人工招募MBD7复合体到MBD5/6靶位点
3. **实验结果**：成功诱导部分去甲基化和转录上调
4. **结论**：直接证明MBD7复合体的去甲基化活性

## 生物学意义

StkyC结构域的特异性决定了MBD蛋白的功能分化：

- **功能多样性**：相同甲基化读取结构域（MBD）通过不同的StkyC结构域实现相反功能
- **拮抗机制基础**：MBD5/6和MBD7通过StkyC招募功能相反的复合体
- **调控灵活性**：通过改变StkyC结构域可以改变MBD蛋白的功能

## 研究方法

域交换实验是验证StkyC结构域功能的关键方法：

1. 构建融合蛋白（MBD6-StkyC(MBD7)）
2. 在突变体背景下表达
3. 检测甲基化和表达变化
4. 验证因果关系

## 相关论文

- [[Paper-28-2025-MBD-antagonism-pollen]]
- Ichino et al., 2022, Cell Reports - MBD5/6-ACD复合体发现

## 相关条目

- [[MBD-proteins]]
- [[Domain-Swap]]
