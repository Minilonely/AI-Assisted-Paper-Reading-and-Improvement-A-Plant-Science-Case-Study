---
title: MorphoGraphX
aliases: [MGX, MorphoGraphX software]
created: 2026-05-20
tags: [method, image-analysis, cell-segmentation]
source: 2016-PC-Differential-Growth-Apical-Hook
doi: 10.1105/tpc.15.00569
---

# MorphoGraphX

## 基本定义

**定义**: MorphoGraphX是用于植物细胞形态分析和4D发育追踪的图像处理软件。

**特征**:
- **功能**: Confocal图像分割、细胞模板提取、形态定量
- **应用**: 弯钩发育、茎尖分生组织、器官形态分析
- **优势**: 高精度细胞分割、时间序列追踪

## 在本研究中的应用

### 提取弯钩细胞模板
- **用途**: 从Confocal图像提取弯钩横切面细胞模板
- **输出**: 用于计算模型的细胞网格

### 细胞形态定量
- **参数**: 细胞面积、位置、PIN表达水平
- **分析**: 凸面vs凹面PIN表达差异

## 方法原理

```
Confocal图像输入
         ↓
图像预处理（去噪、增强）
         ↓
细胞边界检测
         ↓
细胞分割（3D分割）
         ↓
细胞模板生成（网格化）
         ↓
形态参数提取
```

## 批判性思考

### 方法优势
- ✅ 高精度细胞分割
- ✅ 4D时间序列追踪
- ✅ 与计算模型集成

### 方法局限
- ⚠️ 需高质量Confocal图像
- ⚠️ 细胞边界检测可能出错
- ⚠️ 计算密集型

## 交叉引用

- [[差异生长模型]] — 使用MorphoGraphX提取细胞模板

## 参考文献

1. 本文 (2016) Plant Cell — 用于弯钩细胞模板
2. Barbier de Reuille et al. (2015) eLife — MorphoGraphX平台介绍
3. Kierzkowski et al. (2012) Science — 茎尖分生组织分析

## 相关条目

- [[差异生长模型]]

