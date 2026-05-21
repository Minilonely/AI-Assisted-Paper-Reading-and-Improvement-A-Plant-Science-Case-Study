---
title: DR5 Reporter (DR5报告子)
aliases: [DR5, DR5rev, 生长素响应报告子, auxin signaling reporter]
created: 2026-05-14
tags: [entity, reporter, auxin]
source: 2025-NC-Stochastic-Auxin-Signaling
doi: 10.1038/s41467-025-59943-4
inlinks: 23
---

# DR5 Reporter (DR5报告子)

## 基本定义

**定义**: DR5是一个人工合成启动子驱动的荧光报告子，广泛用于检测植物中的生长素响应。由9个反向串联的TGTCTC生长素响应元件（AuxRE）与最小35S启动子融合而成。

**特征**:
- 人工构建，非内源启动子
- 对生长素信号高度敏感
- 被ARF转录因子直接激活
- 在拟南芥发育生物学中是生长素响应的金标准报告子

## 在本研究中的发现

### DR5在花分生组织中表达高度随机
- 在早期花分生组织（阶段1a-2a）中，DR5::mScarlet-I-N7的荧光信号形成随机斑块，位置/大小/形状在不同芽间高度变异（Fig 1c, 2a）
- 活体时序成像显示：早期的随机斑块逐渐消散，在阶段2b形成四个稳健的花被原基生长素极大值（Fig 1e）
- 定量分析：CV从阶段1a约0.7降至阶段2c约0.2（Fig 2c-e），H2B对照稳定在约0.1

### DR5的随机性主要来源于胞内分子噪声
- Dual-DR5系统（VENUS + mScarlet-I）显示：两个通道信号在单细胞水平高度不相关，η_int = 1.689, η_ext = 1.822（Fig 4d）
- 按位置和发育阶段条件化后，η_int显著高于η_ext（Fig 4f,g）
- 胞内噪声不随发育阶段降低（Fig 4j,k），与全局模式变稳健形成悖论

### DR5比内源生长素响应基因更"吵"
- AHP6的η_int = 0.525，DOF5.8的η_int = 0.825，均远低于DR5的1.689
- 推测：DR5的9个紧密排列AuxRE赋予ARF过高亲和力，导致随机转录爆发（Supp Fig 9）

### DR5的使用建议
- **可在细胞邻域水平作为生长素信号proxy**：全局模式因空间平均而稳健（Fig 7）
- **不推荐在单细胞水平使用**：高噪声使单细胞DR5信号不可靠
- 需用内源生长素响应基因的报告子验证结论

## 分子功能/机制

```
生长素 → TIR1/AFB → Aux/IAA降解 → ARF释放
                                       ↓
                              DR5表达（高度随机）
                              η_int 主导
                                       ↓
                   信号在细胞群体中空间平均化
                    （细胞数越多→模式越稳健）
                    → 组织水平的生长素信号模式
```

## 批判性思考

### 潜在问题
- ⚠️ DR5的人工结构（9个串联AuxRE）可能放大了正常生长素响应中的噪声
- ⚠️ 本研究仅使用了DR5::mScarlet-I-N7版本，不同荧光蛋白的DR5报告子系统可能有不同噪声特性
- ⚠️ 该研究揭示的DR5局限性可能影响此前大量基于DR5的生长素研究结论

### 需要进一步验证
- 启动子突变实验：逐步减少DR5的AuxRE数量，观察噪声是否降低
- 在根尖、胚轴等其他组织中的DR5噪声特征
- 不同生长素响应强度的条件下DR5噪声的变化

## 交叉引用
- [[AHP6|AHP6]] — 内源生长素响应基因，噪声低于DR5
- [[DOF5.8|DOF5.8]] — 内源生长素响应基因
- [[R2D2-reporter|R2D2报告子]] — 生长素感知报告子，模式稳健
- [[intrinsic-vs-extrinsic-noise|胞内噪声与胞外噪声]] — DR5噪声的主要来源分类
- [[spatial-averaging-robustness|空间平均与发育稳健性]] — DR5全局模式稳健的机制

## 相关条目

### 同集群条目
- [[stochastic-gene-expression]] — 随机基因表达
- [[stochastic-gene-expression-auxin]] — 生长素随机表达
- [[intrinsic-vs-extrinsic-noise]] — 内在vs外在噪声
- [[spatial-averaging-robustness]] — 空间平均与发育稳健性
- [[DR5-reporter]] — DR5报告子
- [[R2D2-reporter]] — R2D2报告子
### 跨集群连接
- [[stochastic-gene-expression]] — 随机基因表达（根目录）
- [[Intrinsic-Noise]] — 内在噪声
- [[Extrinsic-Noise]] — 外在噪声
- [[AHP6]] — AHP6基因
- [[DOF5.8]] — DOF5.8基因

## 参考文献
1. Kong et al. (2025) Nature Communications 16:4682. DOI: 10.1038/s41467-025-59943-4
2. Ulmasov et al. (1997) Plant Cell 9:1963-1971. (DR5原始构建)

---

## 结构特征

### 启动子组成

| 元件 | 数量 | 特征 |
|------|------|------|
| **AuxRE元件** | 9个 | TGTCTC反向重复序列 |
| **Y-patch** | 8个 | 富含嘧啶的序列 |
| **最小35S启动子** | 1个 | 提供基础转录 |

### AuxRE排列

- 9个TGTCTC元件紧密排列
- 位于近端启动子区（-191 to -98 bp）
- 元件间夹有Y-patch序列

## 工作原理

### 生长素信号通路

```
生长素 → TIR1/AFB → Aux/IAA降解 → ARF释放 → 结合AuxRE → DR5转录
```

### ARF结合特性

- ARF转录因子识别AuxRE元件（TGTCNN）
- DR5的紧密排列可能允许ARF协同结合
- 协同结合可能导致"全有或全无"的转录模式

## Kong et al. (2025)的关键发现

### 噪声特征

| 特征 | 发现 |
|------|------|
| **全局模式** | Stage 1高度可变，Stage 2稳健 |
| **内在噪声** | 高（ηint ≈ 1.69） |
| **外在噪声** | 条件化后较低 |
| **空间模式** | 无明显空间模式 |

### 与内源基因的比较

| 报告基因 | 噪声水平 | AuxRE特征 |
|---------|---------|-----------|
| **DR5** | 最高 | 9个紧密TGTCTC |
| **AHP6** | 较低 | 分散、多样AuxRE |
| **DOF5.8** | 中等 | 分散、多样AuxRE |

### 使用建议

Kong et al. (2025)提出两个注意事项：

1. **不代表所有响应基因**：
   - DR5表达不一定与所有生长素响应基因相关
   - 需验证特定发育程序的下游基因

2. **邻域水平解读**：
   - 单细胞噪声高
   - 应在细胞邻域水平解读
   - 不应在单细胞水平解读

## 常见变体

| 变体 | 特点 | 用途 |
|------|------|------|
| **DR5::GFP** | GFP报告基因 | 常规检测 |
| **DR5::VENUS** | YFP变体 | 更亮信号 |
| **DR5::mScarlet-I** | 红色荧光 | 多通道成像 |
| **DR5::3×VENUS-N7** | 核定位 | 定量分析 |
| **DR5rev** | 反向排列 | 标准版本 |

## 局限性

### 作为人工启动子的问题

1. **噪声高于内源基因**：
   - 紧密排列的AuxRE可能导致高噪声
   - 不完全代表内源基因行为

2. **信号响应可能不同**：
   - 可能对低浓度生长素更敏感
   - 或响应模式与内源基因不同

3. **缺乏其他调控元件**：
   - 内源启动子有其他调控元件
   - DR5仅含AuxRE

## 相关条目

### 同集群条目
- [[stochastic-gene-expression]] — 随机基因表达（核心概念）
- [[Intrinsic-Noise]] — 内在噪声
- [[Extrinsic-Noise]] — 外在噪声
- [[Dual-Reporter-System]] — 双报告系统
- [[Spatial-Averaging]] — 空间平均

### 跨集群连接
- [[AHP6]] — AHP6基因（生长素响应检测）
- [[DOF5.8]] — DOF5.8基因（生长素响应检测）
- [[Growth-history-recording]] — 生长历史记录（发育稳健性）

## 参考文献

1. Ulmasov T, et al. Plant Cell 9, 1963–1971 (1997) - DR5设计
2. Heisler MG, et al. Curr. Biol. 15, 1899–1911 (2005) - DR5应用
3. Liao CY, et al. Nat. Methods 12, 207–210 (2015) - 报告基因比较
4. Kong S, et al. Nat. Commun. 16, 4682 (2025) - 噪声分析
