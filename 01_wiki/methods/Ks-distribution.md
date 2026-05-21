---
title: Ks Distribution (同义替换率分布)
aliases: [Ks distribution, Synonymous substitution rate distribution, 同义替换率分布]
created: 2026-05-11
tags: [method, genomics, evolution]
source: 2026-Cell-polyploids-environmental-upheaval
doi: 10.1016/j.cell.2026.04.008
inlinks: 5
---

# Ks Distribution (同义替换率分布)

## 基本定义

**定义**: 基因对之间同义替换率（Ks, synonymous substitution rate）的频率分布，用于检测全基因组复制（WGD）事件。

**特征**:
1. WGD产生大量同时复制的基因对
2. 这些基因对Ks值相近，形成分布峰值
3. 峰值位置反映WGD发生时间

**原理**: 同义替换率作为分子钟，Ks值越大，复制事件越古老。

## 在本研究中的发现

### WGD检测方法

- **数据**: 470个被子植物基因组
- **基因对**: 旁系同源基因对
- **Ks计算**: 使用标准方法（如KaKs_Calculator）
- **峰值识别**: Ks分布中的峰值提示WGD

### 定年应用

```
Ks峰值 → 分子钟速率 → WGD时间
```

- 结合贝叶斯松弛分子钟
- 使用44个化石校准点
- 90% HCR置信区间

## 分子功能/机制

```
WGD事件
    ↓
产生大量重复基因对
    ↓
随时间积累同义突变
    ↓
Ks值分布形成峰值
    ↓
峰值位置 = WGD时间
```

**⚠️ 假阳性风险**: 小规模复制（SSD）也可能产生峰值，需结合系统发育定位区分。

## 批判性思考

### 潜在问题

- ⚠️ **假阳性**: SSD可能被误判为WGD
- ⚠️ **假阴性**: 古老WGD信号因基因丢失而消失
- ⚠️ **速率变异**: 不同基因/谱系分子钟速率不同
- ⚠️ **峰值重叠**: 多个WGD事件峰值可能重叠

### 需要进一步验证

- 假阳性率是多少？
- 如何区分WGD vs SSD？
- 分子钟速率变异如何影响定年？
- 古老WGD检测power如何？

## 实验方法

### Ks计算流程
1. 鉴定旁系同源基因对
2. 多序列比对
3. 计算Ks值（同义替换率）
4. 构建Ks分布直方图
5. 识别峰值

### 峰值识别方法
- **混合模型**: 拟合多个正态分布
- **非参数方法**: 核密度估计
- **系统发育定位**: 确认WGD在系统树上的位置

### 定年方法
- **分子钟**: Ks = 2rt (r=速率, t=时间)
- **化石校准**: 校准分子钟速率
- **贝叶斯方法**: 考虑速率变异

## 交叉引用

- [[Polyploidy-WGD]] — WGD检测的目标
- [[Bayesian-relaxed-molecular-clock]] — 定年方法
- [[Fossil-calibration-molecular-dating]] — 化石校准

## 参考文献

1. Chen et al. (2026) Cell — 本文
2. Blanc & Wolfe (2004) Plant Cell — Ks分布方法
3. Vanneste et al. (2013) Methods Mol Biol — WGD检测综述
4. Lynch & Conery (2000) Science — 基因复制进化

## 相关条目
- [[NuA3-H3K14-reviewer-tactics]]
