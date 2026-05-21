---
title: DR5报告基因
aliases: [DR5::GFP, DR5::GUS, DR5 reporter, DR5报告基因]
category: methods
created: 2026-05-20
tags: [reporter, auxin, DR5, GFP, GUS, Arabidopsis]
source: 2021-JIPB-Growth-Asymmetry-Apical-Hook
doi: 10.1111/jipb.13190
---

# DR5报告基因

## 基本信息

**类型**: 生长素响应报告基因
**构建**: DR5启动子驱动 GFP/GUS
**功能**: 监测生长素响应/分布

## 工作原理

```
生长素 ──> ARF转录因子 ──结合DR5启动子──> GFP/GUS表达
    ↓
表达强度 ∝ 生长素响应水平
```

**DR5特点**:
- 人工合成的生长素响应启动子
- 包含多个AuxRE元件
- 对生长素高度敏感
- 广泛用于生长素分布可视化

## 应用场景

### 弯钩发育研究
- 监测弯钩内外侧生长素分布
- 分析生长素不对称分布
- 比较突变体中生长素分布

### 器官发育研究
- 根尖生长素分布
- 叶原基生长素分布
- 花器官生长素分布

## 使用案例

### 弯钩发育
- **WT**: DR5::GFP在弯钩凹面增强
- **ctl1**: DR5::GFP对称分布
- **etr1-3**: DR5::GFP分布异常

### 突变体分析
- 比较各突变体中DR5::GFP分布
- 定量内外侧比值
- 分析生长素响应缺陷

## 相关报告基因

- [[EBS-reporter|EBS报告基因]] - 乙烯信号报告基因
- [[PIN-GFP]] - PIN蛋白定位

## 注意事项

1. **半定量**: DR5信号反映生长素响应，非直接浓度
2. **时空特异性**: 不同发育阶段信号强度不同
3. **突变体背景**: 需在相同背景下比较

## 参考文献

1. Wang et al. (2021) JIPB. DOI: 10.1111/jipb.13190
2. Ulmasov et al. (1997) - DR5设计
3. Heisler et al. (2005) - DR5应用

## 相关条目

- [[PIN-GFP]]
- [[EBS-reporter]]

---

**创建日期**: 2026-05-20
**来源文献**: Wang et al. (2021) JIPB