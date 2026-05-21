inlinks: [[BCL7A]] [[BCL7B]] [[BRM]] [[SWI-SNF-complex]] [[chromatin-remodeling]] [[JRR-juvenility-resetting-region]]

# 染色质可及性（Chromatin Accessibility）

## 定义

**染色质可及性**（Chromatin Accessibility）是指染色质的开放程度，反映DNA序列被转录因子、重塑复合物等蛋白结合的能力，是基因表达调控的关键因素。

## 核心特征

| 特征 | 开放染色质 | 关闭染色质 |
|------|-----------|-----------|
| 核小体密度 | 低 | 高 |
| DNA暴露程度 | 高 | 低 |
| 转录因子结合 | 容易 | 困难 |
| 基因表达 | 激活 | 抑制 |
| 组蛋白标记 | H3K4me3、H3K27ac | H3K27me3、H3K9me2 |

## 检测方法

### ATAC-seq

**Assay for Transposase-Accessible Chromatin with sequencing**

- **原理**：Tn5转座酶切割开放染色质
- **优点**：灵敏度高、样本量少
- **应用**：全基因组可及性图谱

### DNase-seq

**DNase I hypersensitive sites sequencing**

- **原理**：DNase I切割开放染色质
- **优点**：经典方法
- **应用**：鉴定调控元件

### MNase-seq

**Micrococcal Nuclease sequencing**

- **原理**：MNase消化核小体
- **应用**：核小体定位图谱
- **与ATAC-seq互补**：检测核小体占据区域

## 调控机制

### 1. 染色质重塑复合物

```
SWI/SNF复合物 + ATP
    ↓
滑动/排出核小体
    ↓
染色质开放
    ↓
转录因子结合
```

### 2. 组蛋白修饰

| 修饰 | 效应 | 机制 |
|------|------|------|
| H3K4me3 | 开放 | 招募激活因子 |
| H3K27ac | 开放 | 中和正电荷 |
| H3K27me3 | 关闭 | 招募抑制因子 |
| H3K9me2 | 关闭 | 异染色质形成 |

### 3. DNA甲基化

- **CG甲基化**：通常抑制
- **CHG/CHH甲基化**：抑制
- **基因体甲基化**：复杂效应

## 生物学功能

### 1. 基因表达调控

- 开放染色质 → 转录激活
- 关闭染色质 → 转录抑制

### 2. 发育调控

- 细胞类型特异性可及性
- 发育阶段可及性变化
- 表观遗传记忆

### 3. 胁迫响应

- 环境胁迫诱导可及性变化
- 激素信号调控可及性

## Paper-37发现

### BCL7A/B调控染色质可及性

| 突变体 | 可及性变化 | 机制 |
|--------|-----------|------|
| brm-1 | 显著下降 | ATPase完全缺失 |
| bcl7a bcl7b | 中等下降 | 活性部分受损 |

### JRR可及性调控

| 发育阶段 | JRR可及性 | 调控因子 |
|----------|-----------|----------|
| 幼苗期 | 高 | BAS复合物 |
| 成年期 | 低 | PRC2 |

## 相关条目

- [[SWI-SNF-complex]]：染色质重塑复合物
- [[BCL7A]]、[[BCL7B]]：可及性调控亚基
- [[BRM]]：染色质重塑ATPase
- [[JRR-juvenility-resetting-region]]：可及性调控区域

## 参考文献

1. Klemm SL, et al. (2019) Chromatin accessibility and the regulatory epigenome. Nat Rev Genet 20:207-220.
2. Buenrostro JD, et al. (2013) ATAC-seq: A method for assaying chromatin accessibility genome-wide. Curr Protoc Mol Biol 27:21.29.1-21.29.9.
3. Lei Y, et al. (2024) BCL7A and BCL7B potentiate SWI/SNF-complex-mediated chromatin accessibility. Nature Communications 15:935.

---

**创建日期**: 2026-05-21
