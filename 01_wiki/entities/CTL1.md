---
title: CTL1 (胆碱转运蛋白样蛋白1)
aliases: [CHER1, Choline Transporter-Like 1]
created: 2026-05-20
tags: [entity, membrane-transport, ethylene-signaling, auxin-transport]
source: 2020-BBRC-CTL1-Apical-Hook
doi: 10.1016/j.bbrc.2020.02.124
---

# CTL1 (胆碱转运蛋白样蛋白1)

## 基本定义

**定义**: Choline Transporter-Like 1 (CTL1)，又称CHER1，是拟南芥中调控囊泡运输和膜蛋白定位的关键蛋白。

**特征**:
- **定位**: TGN/EE（反式高尔基网络/早期内体）、PVC（前液泡区室）、PM（质膜）
- **结构**: 含多个跨膜区，非跨膜区96-277 aa可用于Y2H分析
- **功能**: 调控PIN型生长素转运蛋白的膜定位、参与乙烯信号正调控

## 在本研究中的发现

### 乙烯诱导CTL1表达
- **转录水平**: qPCR显示CTL1受ACC诱导上调（Fig 1A）
- **蛋白水平**: CTL1-EGFP在弯钩凹面累积，ACC处理后增强（Fig 1C）
- **剂量效应异常**: 10 μM ACC诱导效果 > 50/100 μM（机制不明）

### CTL1正调控乙烯信号
- **EBS::GUS报告基因**: ctl1突变体中乙烯信号减弱（Fig 3）
- **弯钩表型**: ctl1突变体弯钩角度缺陷、乙烯敏感性降低（Fig 2）

### CTL1与乙烯受体互作
- **Y2H**: CTL1与ETR1/ETR2/ERS1/ERS2互作，与EIN4不互作（Fig 4A）
- **BiFC**: CTL1-ETR1在本氏烟叶片中互作（Fig 4B）
- **遗传上位性**: etr1-3突变体中CTL1-EGFP诱导受阻（Fig 4C-D）

## 分子功能/机制

```
乙烯 → ETR1/ETR2/ERS1/ERS2（受体）
         ↓
      CTL1（正调控因子）
         ↓
      EIN3活性增强 → EBS::GUS信号增强
         ↓
      弯钩发育增强
```

**已知通路**（Wang et al., 2017）:
```
[[ctl1-mutant|CTL1]] → PINs膜定位 → 生长素分布 → 弯钩发育
```

**推测整合通路**:
```
乙烯 → CTL1表达上调 → PINs膜运输增强 → 弯钩发育
```

## 批判性思考

### 潜在问题
- ⚠️ CTL1如何影响EIN3活性？机制不明
- ⚠️ CTL1-ETR1互作的功能意义未验证
- ⚠️ 剂量效应异常（10 μM > 50/100 μM）未解释
- ⚠️ 统计方法缺失，无法判断显著性

### 需要进一步验证
1. CTL1是否直接调控EIN3？还是通过CTR1/EIN2？
2. CTL1-ETR1互作是否影响受体活性？
3. 乙烯是否通过CTL1调控PINs膜定位？
4. CTL1启动子是否有乙烯响应元件？

## 实验方法

### Y2H互作验证
- 使用CTL1非跨膜区（96-277 aa）
- 与ETR1/ETR2/ERS1/ERS2/EIN4非跨膜区互作测试

### BiFC互作验证
- nYFP-CTL1 + ETR1-cYFP在本氏烟叶片表达
- 检测YFP荧光信号

### 遗传上位性分析
- CTL1-EGFP × etr1-3杂交
- 检测ACC处理后的EGFP信号

## 交叉引用

- [[ETR1]] — CTL1与ETR1互作
- [[乙烯信号-囊泡运输整合]] — CTL1正调控乙烯信号
- [[弯钩起始机制]] — CTL1调控弯钩形成
- [[PINs]] — CTL1调控PINs膜定位（Wang et al., 2017）
- [[EBS-GUS报告基因]] — 用于检测CTL1对乙烯信号的影响

## 参考文献

1. 本文 (2020) BBRC — CTL1参与乙烯信号
2. Wang et al. (2017) PLoS Biol — CTL1调控PINs膜定位
3. Gao et al. (2017) PLoS Biol — CTL1调控离子稳态
4. Dettmer et al. (2014) Nat Commun — CTL1参与筛板发育

## 相关条目

- [[乙烯信号-囊泡运输整合]]
- [[ETR1]]
- [[EBS-GUS报告基因]]
- [[PINs]]
- [[ctl1-mutant]]

