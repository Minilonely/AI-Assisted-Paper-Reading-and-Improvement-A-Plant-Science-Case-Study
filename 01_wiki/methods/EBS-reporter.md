---
title: EBS报告基因
aliases: [EBS::GUS, EBS reporter, EBS报告基因]
category: methods
created: 2026-05-20
tags: [reporter, ethylene, EBS, GUS, Arabidopsis]
source: 2021-Plant-Physiol-CTL1-Ethylene-Hook
doi: 10.1093/plphys/kiab334
---

# EBS报告基因

## 基本信息

**类型**: 乙烯信号报告基因
**构建**: EBS启动子驱动 GUS
**功能**: 监测乙烯信号通路活性

## 工作原理

```
乙烯 ──> EIN3/EIL1 ──结合EBS启动子──> GUS表达
    ↓
表达强度 ∝ 乙烯信号通路活性
```

**EBS特点**:
- EIN3结合位点（EIN3 Binding Site）
- 直接反映EIN3转录活性
- 乙烯信号强度的直接报告
- 由Stepanova等设计

## 应用场景

### 乙烯信号研究
- 监测乙烯信号通路活性
- 分析乙烯信号时空分布
- 比较突变体中乙烯信号

### 弯钩发育研究
- 监测弯钩发育中乙烯信号
- 分析乙烯信号与弯钩形成关系
- 比较突变体中乙烯信号缺陷

## 使用案例

### CTL1研究
- **WT**: EBS::GUS信号强
- **ctl1**: EBS::GUS信号减弱
- **ACC处理**: 增强EBS::GUS信号

### 突变体分析
- etr1-3: EBS::GUS信号异常
- ein2: EBS::GUS信号缺失
- ein3 eil1: EBS::GUS信号缺失

## 相关报告基因

- [[DR5-reporter|DR5报告基因]] - 生长素响应报告基因
- [[EIN3-GFP]] - EIN3蛋白定位

## 注意事项

1. **直接报告**: EBS直接反映EIN3转录活性
2. **发育延迟**: 信号减弱可能是发育延迟导致的次级效应
3. **组织特异性**: 不同组织信号强度不同

## 参考文献

1. Wang et al. (2021) Plant Physiol. DOI: 10.1093/plphys/kiab334
2. Stepanova et al. (2007) - EBS设计
3. An et al. (2010) - EBS应用

## 相关条目

- [[EIN3-GFP]]
- [[DR5-reporter]]

---

**创建日期**: 2026-05-20
**来源文献**: Wang et al. (2021) Plant Physiol