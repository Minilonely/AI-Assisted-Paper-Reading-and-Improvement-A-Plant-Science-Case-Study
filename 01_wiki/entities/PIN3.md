---
title: PIN3 (生长素外流载体)
aliases: [PIN3, PIN-FORMED 3, AT1G70940]
created: 2026-05-19
tags: [entity, auxin-transport, PIN-protein, apical-hook]
source: 2016-PC-Differential-Growth-Model
doi: 10.1105/tpc.15.00569
---

# PIN3 (生长素外流载体)

## 基本定义
**定义**: PIN3是拟南芥中PIN-FORMED家族的生长素外流载体蛋白，在顶端弯钩发育中负责将生长素从中央维管组织向外层组织运输。
**基因ID**: AT1G70940
**蛋白家族**: PIN-FORMED (PIN) auxin efflux carriers

## 在本研究中的发现
### 表达模式
- **皮层**: 在皮层细胞中，PIN3在弯钩凸侧（convex side）的表达高于凹侧（concave side）
- **表皮**: 在表皮细胞中，PIN3表达无明显不对称性
- **定量数据**: PIN3-GFP信号在凸侧皮层显著高于凹侧（*P < 0.05, n=10）

### 功能验证
- **pin3突变体**: 生长素最大值在表皮中扩散，但仍有约44%表皮细胞显示DR5rev信号
- **与pin4/pin7比较**: pin3单突变体表型较轻，暗示PIN4/PIN7可部分补偿
- **多重突变体**: pin1+/2 pin3 pin4 pin7多重突变体中DR5rev阳性细胞达62.74%

## 分子功能/机制
```
维管组织（生长素源）
    ↓ PIN1介导
内皮层
    ↓ PIN3介导
皮层（凸侧高表达）
    ↓ PIN3/PIN4/PIN7介导
表皮（凹侧积累生长素）
```

**关键机制**: PIN3在皮层的不对称表达（凸侧高）驱动生长素向凹侧运输，为表皮生长素最大值的形成提供基础。

## 批判性思考
### 潜在问题
- ⚠️ **表达调控机制未知**: PIN3在皮层凸侧高表达的 upstream 调控未阐明
- ⚠️ **极性定位机制**: PIN3的极性定位（向哪个细胞膜富集）如何决定未研究
- ⚠️ **活性调控**: PIN3蛋白活性是否受磷酸化等翻译后修饰调控未验证

### 需要进一步验证
- PIN3凸侧高表达的转录调控因子
- PIN3与其他PIN蛋白的协同作用机制
- PIN3在弯钩不同发育阶段的动态表达

## 实验方法
### PIN3-GFP报告基因
- **构建**: PIN3:PIN3-GFP
- **检测**: 共聚焦显微镜，488nm激发
- **定量**: ImageJ软件分析膜信号强度

### pin3突变体表型分析
- **突变体**: pin3-4
- **背景**: Col-0
- **检测**: DR5rev:GFP报告基因

## 交叉引用
- [[PIN4]] — 在表皮层与PIN3协同作用
- [[PIN7]] — 与PIN4功能冗余
- [[AUX1]] — 生长素内流载体，与PIN3协同
- [[Apical-Hook-Development]] — PIN3调控的发育过程
- [[Auxin-Gradient]] — PIN3参与建立的信号梯度

## 参考文献
1. Žádníková et al. (2010) — PIN3在弯钩发育中的初始研究
2. 本文 (2016) Plant Cell — PIN3在皮层的不对称表达机制
3. Vieten et al. (2005) — PIN蛋白功能冗余性

## 相关条目

- [[Auxin-Gradient]]
- [[AUX1]]
- [[Apical-Hook-Development]]
- [[PIN4]]
- [[PIN7]]

