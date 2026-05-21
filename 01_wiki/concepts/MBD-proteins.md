---
title: MBD蛋白
category: concepts
created: 2026-05-19
source: Paper-28
inlinks: 5
---

# MBD蛋白（Methyl-CpG-Binding Domain proteins）

## 定义

MBD蛋白是一类能够识别甲基化CG位点的蛋白质家族，作为DNA甲基化的关键"读取者"（readers），通过识别甲基化CG位点招募下游效应因子调控基因表达。在拟南芥中，MBD家族包含多个成员，其中MBD5、MBD6和MBD7是研究最为深入的CG特异性甲基化读取蛋白。

## 功能分类

MBD蛋白根据其功能可分为两大类：

### 抑制型MBD蛋白（MBD5/6）

- **功能**：维持TE和启动子甲基化基因的沉默
- **机制**：通过StkyC结构域招募ACD15-ACD21-SLN复合体
- **表达模式**：在全株表达，但转录去抑制仅限于花粉营养核（VN）
- **靶位点**：偏好深异染色质区域（高mCG+mCHG+mCHH+H3K9me2）

### 激活型MBD蛋白（MBD7）

- **功能**：防止转基因沉默，促进DNA去甲基化，功能与MBD5/6相反
- **机制**：招募IDM3-IDM2-IDM1复合体，促进DNA去甲基化
- **表达模式**：在幼苗中缺失导致轻微高甲基化
- **靶位点**：偏好基因体甲基化区域（高mCG，低mCHG/mCHH）

## 拮抗机制

本研究揭示了MBD5/6和MBD7在相同靶位点发挥拮抗作用：

1. **竞争性结合**：MBD6和MBD7虽然都偏好高mCG密度区域，但存在反相关性（r=-0.6）
2. **功能平衡**：甲基化位点表达水平由激活型（MBD7）和抑制型（MBD5/6）MBD复合体的比例决定
3. **保护机制**：MBD5/6通过排斥MBD7来维持沉默，当MBD5/6缺失时，MBD7异位结合并增强主动去甲基化

## 关键发现

- mbd5/6/7三突变体中，>50%的mbd5/6上调转录本恢复到野生型水平
- MBD5/6结合位点在VN早期经历DME/ROS1介导的主动去甲基化
- MBD5/6保护甲基化位点免于MBD7介导的去甲基化

## 相关论文

- [[Paper-28-2025-MBD-antagonism-pollen]]
- Ichino et al., 2022, Cell Reports - MBD5/6-ACD15-ACD21-SLN复合体
- Wang et al., 2015, Mol Cell - MBD7-IDM复合体促进去甲基化

## 相关条目

- [[StkyC-domain]]
- [[Vegetative-Nucleus]]
- [[Domain-Swap]]
