---
title: Hormone Integration Node (激素整合节点)
aliases: [激素整合, 信号整合节点, Hormone Node]
created: 2026-05-18
tags: [concept, mechanism, hormone-signaling, signal-integration]
source: 2012-CR-GA-Ethylene-Apical-Hook
doi: 10.1038/cr.2012.29
inlinks: 1
---

# Hormone Integration Node (激素整合节点)

## 基本定义

**定义**：在多条激素信号通路交汇处，整合不同激素信号并产生统一输出的关键蛋白或复合体。

**特征**：
- 接收多个激素信号输入
- 整合信号并产生统一输出
- 通常位于信号通路的核心位置

## EIN3/EIL1作为GA-乙烯整合节点（2012 CR）

### 整合机制

```
GA信号 ──────────────→ DELLA降解
                          ↓
                     解除对EIN3抑制
                          ↓
乙烯信号 → EIN3稳定 → EIN3激活 ──→ HLS1表达
                          ↓
                     弯钩形成
```

### 关键证据

1. **GA需要乙烯信号**：
   - GA3增强弯钩需要完整乙烯信号通路
   - ein2或ein3 eil1抑制GA效应

2. **DELLA抑制EIN3**：
   - DELLA与EIN3 DNA结合域互作
   - DELLA抑制EIN3转录活性
   - GA解除DELLA抑制

3. **共同下游**：
   - GA和乙烯都诱导HLS1表达
   - 都依赖EIN3/EIL1

### 整合节点特征

| 特征 | EIN3/EIL1 |
|-----|----------|
| 多信号输入 | GA（通过DELLA）、乙烯（通过稳定性） |
| 整合方式 | DELLA抑制解除 + 蛋白稳定 |
| 统一输出 | HLS1表达 → 弯钩形成 |
| 位置 | 乙烯信号通路核心转录因子 |

## 其他激素整合节点示例

| 整合节点 | 整合信号 | 输出 | 发现年份 |
|---------|---------|------|---------|
| **EIN3/EIL1** | **GA + 乙烯** | **弯钩形成** | **2012** |
| PIF3/PIF4 | 光 + GA | 下胚轴伸长 | 2008 |
| ARF | 生长素 + 其他 | 多种发育过程 | 多年研究 |
| BZR1 | BR + 光 + GA | 生长调控 | 2012 |

## 批判性思考

### EIN3整合节点的特点

1. **双重调控**：
   - 乙烯：调控蛋白稳定性
   - GA：调控转录活性（通过DELLA）
   - 两种调控方式不同但协同

2. **DELLA作为桥梁**：
   - DELLA不是直接接收GA信号
   - 而是作为GA信号的"抑制器"
   - GA通过降解DELLA解除抑制

3. **存在非依赖途径**：
   - HLS1不是唯一下游
   - 暗示EIN3还调控其他基因
   - 或存在其他整合节点

### 未解决问题

- ⚠️ EIN3是否还整合其他激素信号？
- ⚠️ HLS1非依赖途径的本质是什么？
- ⚠️ 不同激素信号的权重如何分配？

## 方法论启示

**鉴定激素整合节点的策略**：
```
1. 发现激素协同效应（如GA增强乙烯效应）
2. 遗传上位性分析（如della ein3 eil1）
3. 分子机制验证（如DELLA-EIN3互作）
4. 共同下游鉴定（如HLS1）
```

## 交叉引用

- [[EIN3]] — GA-乙烯整合节点
- [[HLS1]] — 整合节点的下游输出
- [[DELLA-transcription-factor-interaction]] — 整合机制
- [[Apical-Hook-Development]] — 整合节点的功能输出

## 参考文献

1. de Lucas M et al. (2008) Nature 451:480-484 — PIF作为光-GA整合节点
2. An F et al. (2012) Cell Research 22:915-927 — EIN3作为GA-乙烯整合节点（本文）

## 相关条目
- [[Min-axis-concept]]
