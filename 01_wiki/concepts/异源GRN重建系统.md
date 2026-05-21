---
title: 异源GRN重建系统
aliases: [heterologous GRN reconstitution, 三模块重建系统, GRN异源重建]
created: 2026-05-14
tags: [concept, method, circadian-clock, synthetic-biology]
source: 2026-Cell-quasi-circadian-GRN
doi: 10.1016/j.cell.2026.04.033
inlinks: 1
---

# 异源GRN重建系统

## 基本定义
**定义**：在异源宿主（本氏烟 *Nicotiana benthamiana*）中重建真核生物昼夜节律基因调控网络（GRN）的三模块系统。由 Wang et al. (2026) 开发。

## 三模块组成

### 1. Driving Module（驱动模块）
- 内容：由35S启动子驱动的TF编码序列（每个TF一个质粒）
- 原理：多拷贝35S启动子共表达 → 植物基因沉默效应 → 初始表达后自动下降
- 功能：提供GRN"点火"的初始驱动力

### 2. GRN Module（GRN模块）
- 内容：由天然启动子驱动的TF编码序列
- 功能：在初始驱动下降后接管TF表达
- 包含5个核心TF（草莓）或CCA1+PRR9+TOC1（拟南芥）

### 3. Reporter Module（报告模块）
- 内容：靶基因启动子驱动的荧光素酶（FLUC）+ 内参（RLUC）
- 功能：报告GRN驱动的节律性表达

## 应用验证
- **草莓非经典GRN**：5个TF全部表达 → 成功驱动节律（Fig 4V）
- **拟南芥经典GRN**：CCA1+TOC1不足 → CCA1+TOC1+PRR9成功（Fig S5）
- **系统压制**：NbLHY过表达压制烟草自身时钟背景干扰

## 方法学创新
- 首次实现真核生物基于GRN的昼夜节律网络的异源重建
- 巧用35S多拷贝基因沉默效应，将"问题"变"工具"
- 模块化设计便于替换组分和定量调节

## 局限性
- 不同时间点来自不同样品（破坏时间相关性）
- 烟草自身节律时钟干扰重建结果（需额外压制）
- 目前仅用于TF-GRN重建，mRNA和蛋白水平调控未整合

## 交叉引用
- [[拟南芥昼夜节律核心振荡器]] — 在重建系统中验证的经典GRN
- [[quasi-circadian|quasi-circadian（准昼夜节律）]] — 重建系统验证的非经典GRN
- [[昼夜节律与植物免疫|昼夜节律门控植物免疫]] — 重建系统的功能验证目标

## 参考文献
1. Wang et al. (2026) Cell. DOI: 10.1016/j.cell.2026.04.033

## 相关条目

- [[quasi-circadian]]
- [[昼夜节律与植物免疫]]
- [[拟南芥昼夜节律核心振荡器]]

