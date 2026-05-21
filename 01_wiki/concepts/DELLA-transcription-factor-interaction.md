---
title: DELLA-Transcription Factor Interaction (DELLA-转录因子互作)
aliases: [DELLA互作, DELLA-TF互作, DELLA抑制机制]
created: 2026-05-18
tags: [concept, mechanism, DELLA, transcription-factor, GA-signaling]
source: 2012-CR-GA-Ethylene-Apical-Hook
doi: 10.1038/cr.2012.29
inlinks: 2
---

# DELLA-Transcription Factor Interaction (DELLA-转录因子互作)

## 基本定义

**定义**：DELLA蛋白通过与转录因子物理互作，抑制其转录活性，从而调控下游基因表达。GA通过降解DELLA解除这种抑制。

**核心机制**：
- DELLA没有DNA结合能力
- 通过与转录因子互作间接调控基因表达
- 互作区域通常是转录因子的DNA结合域或功能域

## 已知DELLA互作转录因子

| 转录因子 | 互作DELLA | 功能 | 发现年份 |
|---------|----------|------|---------|
|| PIF3/PIF4 | RGA/GAI/RGL | 光信号-GA整合，下胚轴伸长 | 2008 ||
|| ALC | RGA/GAI | 果实发育，瓣缘分离 | 2010 ||
|| SCL3 | RGA/GAI | 根发育，GA反馈调控 | 2011 ||
|| [[JAZ]] | RGA/GAI/RGL | JA信号整合 | 2010 ||
|| **EIN3/EIL1** | **RGA/GAI** | **乙烯信号整合，弯钩形成** | **2012** ||

## DELLA-EIN3互作机制（2012 CR）

### 互作特征
- **互作蛋白**：RGA/GAI与EIN3/EIL1互作
- **互作区域**：EIN3 DNA结合域（aa 200-500）
- **功能**：抑制EIN3转录活性，不改变蛋白稳定性

### 机制推测

**空间位阻假说**：
```
DELLA结合EIN3 DNA结合域
        ↓
阻碍EIN3与DNA结合
        ↓
抑制下游基因（HLS1）表达
```

**⚠️ 未验证**：DELLA是否直接阻止EIN3-DNA结合？

### 与其他DELLA-TF互作的对比

| 互作类型 | 蛋白稳定性 | 转录活性 | DNA结合 |
|---------|-----------|---------|---------|
| DELLA-PIF | 不影响PIF稳定性 | 抑制PIF活性 | 阻碍PIF-DNA结合（已验证） |
| DELLA-JAZ | 不影响JAZ稳定性 | 解除JAZ抑制 | JAZ被隔离 |
| **DELLA-EIN3** | **不影响EIN3稳定性** | **抑制EIN3活性** | **阻碍EIN3-DNA结合？（未验证）** |

## 批判性思考

### 关键未验证问题

1. **DELLA是否直接阻止EIN3-DNA结合？**
   - EMSA竞争实验可验证
   - 文章未做此实验

2. **是否招募共抑制因子？**
   - DELLA可能招募HDAC或其他抑制因子
   - 需要鉴定DELLA复合体组分

3. **为何RGL不与EIN3互作？**
   - DELLA家族成员功能分工
   - RGL可能负责其他发育过程

### 方法论启示

**验证DELLA-TF互作的标准流程**：
```
1. Y2H筛选 → 发现互作
2. Co-IP → 体内验证
3. 定位互作区域 → 功能域定位
4. 报告基因实验 → 功能抑制验证
5. EMSA竞争实验 → DNA结合阻碍验证（本文缺失）
```

## 交叉引用

- [[RGA]] — 与EIN3互作的DELLA蛋白
- [[GAI]] — 与EIN3互作的DELLA蛋白
- [[EIN3]] — DELLA互作转录因子
- [[HLS1]] — DELLA-EIN3调控的下游基因
- [[Apical-Hook-Development]] — DELLA-EIN3调控弯钩形成

## 参考文献

1. de Lucas M et al. (2008) Nature 451:480-484 — DELLA-PIF互作
2. Hou X et al. (2010) Dev Cell 19:884-894 — DELLA-JAZ互作
3. Arnaud N et al. (2010) Genes Dev 24:2127-2132 — DELLA-ALC互作
4. An F et al. (2012) Cell Research 22:915-927 — DELLA-EIN3互作（本文）

## 相关条目

- [[HLS1]]
- [[EIN3]]
- [[JAZ]]
- [[Apical-Hook-Development]]
- [[RGA]]

