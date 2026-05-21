---
title: MorphoGraphX Surface Quantification Method (MorphoGraphX曲面定量分析)
aliases: [MorphoGraphX, 曲面分析, 共聚焦定量, surface quantification]
created: 2026-05-14
tags: [method, imaging, quantification, morphometrics]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 3
---

# MorphoGraphX Surface Quantification Method (MorphoGraphX曲面定量分析)

## 基本定义

**定义**: 使用MorphoGraphX软件从弯曲表面的共聚焦显微图像中提取特定细胞层（如L1表皮层）的信号并建立标准坐标系统的定量分析方法。

## 在本研究中的应用

### 处理流程
1. **表面重建**：使用pATML1::H2B-TFP（组成型表皮核标记）进行边缘检测→Marching Cubes→网格细分→平滑
2. **提取上表皮**：仅保留赤道以上（upper epidermis）的网格和细胞核
3. **核定位**：Local Maxima检测核中心点，Mesh From Local Maxima建立核网格
4. **坐标标准化**：
   - 芽中心设为原点
   - x轴指向侧向（lateral），y轴指向远轴（abaxial）
   - 80th百分位半径归一化
5. **信号提取**：将各通道荧光信号投影到核网格，记录每个核的坐标和信号强度
6. **Binning**：0.25×0.25 tiles分组

### 关键创新
- 在弯曲的花分生组织表面提取信号，而非二维投影→避免曲面变形导致的信号偏差
- 标准化坐标系统允许不同大小的芽之间进行比较→跨芽定量分析
- 核中心检测+核网格（而非像素级分析）→单细胞分辨率

## 实验注意事项
- 需要高质量的多通道共聚焦图像
- L1层标记（pATML1::H2B-TFP）是关键前提
- 核分割参数（Gaussian blur sigma, threshold）需要针对不同图像调整
- 坐标归一化使用了80th百分位而非最大值→避免异常值影响

## 交叉引用
- [[DR5-reporter|DR5报告子]] — 信号提取的对象
- [[dual-reporter-noise-analysis|双报告子噪声分析法]] — 数据使用的下游分析
- [[conditioned-noise-calculation|条件化噪声计算]] — 坐标binning后的分析

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4
2. Strauss et al. (2022) eLife 11:e72601. (MorphoGraphX 2.0)
3. Robinson et al. (2018) Plant Cell 30:2308-2329. (pATML1::H2B-TFP)

## 相关条目

- [[conditioned-noise-calculation]]
- [[dual-reporter-noise-analysis]]
- [[DR5-reporter]]

