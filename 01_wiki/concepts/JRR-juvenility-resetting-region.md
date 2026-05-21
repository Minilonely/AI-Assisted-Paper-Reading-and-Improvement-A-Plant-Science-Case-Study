inlinks: [[MIR156]] [[BCL7A]] [[BCL7B]] [[BRM]] [[chromatin-accessibility]] [[juvenile-phase]]

# 幼年期重置区域（JRR）

## 定义

**幼年期重置区域**（Juvenility Resetting Region, JRR）是MIR156A和MIR156C基因上游的染色质开放区域，其可及性与MIR156A/C转录活性正相关，是植物幼年期维持的关键调控元件。

## 基本信息

| 属性 | 描述 |
|------|------|
| 位置 | MIR156A/C转录起始位点上游 |
| 核心元件 | RY顺式元件（CATGCA） |
| 染色质状态 | 胚胎期和幼苗期开放，成年期关闭 |
| 功能 | 调控MIR156A/C转录 |

## 核心特征

### 1. 染色质可及性动态

| 发育阶段 | JRR状态 | MIR156A/C表达 | miR156水平 |
|----------|---------|---------------|------------|
| 胚胎期 | 开放 | 高 | 高 |
| 幼苗期 | 开放 | 高 | 高 |
| 成年期 | 关闭 | 低 | 低 |

### 2. 顺式元件

- **RY元件**：CATGCA序列
- **功能**：LEC2结合位点
- **重要性**：胚胎期建立开放状态的关键

## 调控机制

### 胚胎期：开放状态建立

```
LEC2（胚胎特异性转录因子）
    ↓
结合RY元件
    ↓
招募染色质重塑复合物
    ↓
建立JRR开放状态
    ↓
MIR156A/C高表达
```

**关键因子**：LEC2（LEAFY COTYLEDON2）

### 幼苗期：开放状态维持

```
BAS复合物（BCL7A/B-BRM）
    ↓
结合JRR区域
    ↓
维持染色质开放状态
    ↓
MIR156A/C持续表达
    ↓
维持幼年期
```

**关键因子**：
- BRM（BRAHMA ATPase）
- BCL7A/B（活性调控亚基）

### 成年期：开放状态关闭

```
PRC2复合物
    ↓
沉积H3K27me3
    ↓
关闭JRR开放状态
    ↓
MIR156A/C表达下降
    ↓
成年期转换
```

**关键因子**：
- PRC2（Polycomb Repressive Complex 2）
- H3K27me3（抑制性组蛋白标记）

## 实验证据

### ATAC-seq证据

| 基因型 | MIR156A JRR可及性 | MIR156C JRR可及性 |
|--------|-------------------|-------------------|
| WT | 高 | 高 |
| bcl7a bcl7b | 中等下降 | 中等下降 |
| brm-3 | 中等下降 | 中等下降 |
| brm-1 | 几乎消失 | 几乎消失 |
| syd minu | 无变化 | 无变化 |

**结论**：
- JRR可及性主要依赖BRM
- BCL7A/B调控BRM的重塑活性
- SYD和MINU不参与JRR调控

### ChIP-seq证据

| 蛋白 | JRR结合 | brm-1中结合 |
|------|---------|-------------|
| BRM | 有 | 无 |
| BCL7A | 有 | 无 |
| BCL7B | 有 | 无 |

**结论**：
- BRM和BCL7A/B结合JRR
- BCL7A/B结合依赖BRM

## 生物学意义

### 1. 幼年期记忆机制

JRR是"表观遗传记忆"的载体：
- 胚胎期：LEC2建立开放状态
- 幼苗期：BAS复合物维持开放状态
- 成年期：PRC2关闭开放状态

### 2. 发育时序调控

JRR可及性决定发育时序：
- 开放 → miR156高 → SPL低 → 幼年期
- 关闭 → miR156低 → SPL高 → 成年期

### 3. SWI/SNF复合物的新功能

首次发现SWI/SNF复合物参与发育时序调控：
- 不仅调控器官发育
- 还调控发育时序

## 研究历史

| 时间 | 发现 | 参考文献 |
|------|------|----------|
| 2022 | 发现JRR与MIR156A/C转录活性相关 | Gao et al., Nat Plants |
| 2022 | 发现LEC2通过RY元件建立JRR开放状态 | Gao et al., Nat Plants |
| 2024 | 发现BAS复合物维持JRR开放状态 | Lei et al., Nat Commun (Paper-37) |

## 未解决问题

### 1. 胚胎到幼苗的记忆传递

**问题**：LEC2仅在胚胎中表达，如何在幼苗期维持JRR开放状态？

**答案**：BAS复合物（本文发现）

### 2. 成年期关闭机制

**问题**：BAS复合物在整个生命周期中都存在，为何成年期JRR关闭？

**答案**：PRC2与BAS的拮抗作用
- PRC2逐渐沉积H3K27me3
- H3K27me3拮抗BAS活性
- 最终关闭JRR

### 3. 组织特异性

**问题**：JRR调控是否具有组织特异性？

**答案**：待研究

## 相关概念

- **染色质可及性**：JRR开放状态的本质
- **表观遗传记忆**：JRR从胚胎到幼苗的记忆传递
- **发育时序**：JRR调控的生物学过程

## 相关分子

- **MIR156A/C**：JRR调控的靶基因
- **LEC2**：胚胎期建立JRR开放状态
- **BRM**：幼苗期维持JRR开放状态
- **BCL7A/B**：调控BRM重塑活性
- **PRC2**：成年期关闭JRR

## 相关条目

- [[MIR156]]：JRR调控的microRNA
- [[chromatin-accessibility]]：JRR的核心特征
- [[juvenile-phase]]：JRR调控的发育阶段
- [[BCL7A]]、[[BCL7B]]：JRR维持的关键因子
- [[BRM]]：JRR重塑的催化核心

## 参考文献

1. Gao J, et al. (2022) A robust mechanism for resetting juvenility during each generation in Arabidopsis. Nature Plants 8:257-268.
2. Lei Y, et al. (2024) BCL7A and BCL7B potentiate SWI/SNF-complex-mediated chromatin accessibility. Nature Communications 15:935.

---

**创建日期**: 2026-05-21
