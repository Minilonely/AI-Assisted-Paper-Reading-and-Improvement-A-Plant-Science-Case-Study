inlinks: 24

# Crossover

## 定义

**交叉（Crossover, CO）**：减数分裂过程中，同源染色体之间发生的DNA片段交换事件，是遗传重组的细胞学基础。

---

## 分类

### Class I 交叉（Class I Crossover）

**特征**：
- **干扰型交叉**（Interfering crossover）
- 依赖ZMM蛋白复合体（ZIP4/MER3/MSH4-5/HEI10）
- 表现交叉干扰现象
- 约占总交叉数的70-85%

**分子标记**：
- HEI10：Class I交叉特异性标记
- MLH1：晚期交叉标记

**干扰现象**：
- 一个交叉的存在会抑制附近区域形成另一个交叉
- 干扰距离：约10-20 Mb

### Class II 交叉（Class II Crossover）

**特征**：
- **非干扰型交叉**（Non-interfering crossover）
- 依赖MUS81等核酸内切酶
- 无交叉干扰现象
- 约占总交叉数的15-30%

**分子标记**：
- MUS81：Class II交叉相关酶

**分布特征**：
- 符合泊松分布（随机分布）
- 无干扰现象

---

## 小麦中的交叉调控

### 正常情况

| 参数 | 四倍体小麦 | 六倍体小麦 |
|------|----------|----------|
| 总交叉数 | 约40-50 | 约50-60 |
| Class I比例 | 约75% | 约75% |
| Class II比例 | 约25% | 约25% |

### FANCM突变后

| 参数 | 四倍体fancm | 六倍体fancm |
|------|-----------|-----------|
| Class I交叉 | 减少20-29% | 减少9% |
| Class II交叉 | 激活2.6倍 | 激活 |
| 总交叉数 | 增加约30% | 增加约31% |

---

## 交叉干扰（Crossover Interference）

### 定义

交叉干扰：一个交叉的形成会抑制其附近区域形成另一个交叉的现象。

### 测量方法

1. **干扰系数（Coefficient of Coincidence, CoC）**：
   - CoC = 观察双交叉数 / 期望双交叉数
   - CoC < 1：存在干扰
   - CoC = 1：无干扰

2. **泊松分布拟合**：
   - Class I交叉：偏离泊松分布（有干扰）
   - Class II交叉：符合泊松分布（无干扰）

### 小麦中的干扰

- **野生型**：强干扰（CoC ≈ 0.2）
- **fancm突变体**：干扰减弱（Class II激活）
- **msh5/fancm双突变**：无干扰（仅Class II）

---

## 强制性交叉（Obligatory Crossover）

### 定义

强制性交叉：每对同源染色体在减数分裂中必须形成至少一个交叉，确保染色体正确分离。

### 生物学意义

1. **染色体分离**：确保同源染色体正确配对和分离
2. **基因组稳定性**：防止单价体形成和染色体错分离
3. **育性维持**：缺失强制性交叉导致育性下降

### FANCM的作用

- **维持强制性交叉**：FANCM促进Class I交叉，确保强制性交叉形成
- **缺失后果**：fancm突变体单价体对增加（64% vs 5%）

---

## 交叉形成过程

### 分子机制

```
DNA双链断裂（DSB）
    ↓
RAD51/DMC1介导链入侵
    ↓
分支1：Class I途径
    ├─ ZMM蛋白复合体组装
    ├─ HEI10介导交叉形成
    └─ 干扰型交叉
    ↓
分支2：Class II途径
    ├─ MUS81核酸内切酶切割
    └─ 非干扰型交叉
```

### FANCM的作用位置

- **Class I途径**：促进HEI10介导的交叉形成
- **Class II途径**：抑制MUS81介导的交叉形成

---

## 遗传图谱

### 定义

遗传图谱（Genetic Map）：基于交叉频率绘制的染色体图谱，单位为厘摩（centiMorgan, cM）。

### 图距计算

- **Kosambi作图函数**：考虑交叉干扰
- **Haldane作图函数**：假设无干扰

### FANCM对遗传图谱的影响

| 参数 | 野生型 | fancm突变体 | 变化 |
|------|--------|------------|------|
| 总遗传图距 | 3245 cM | 4250 cM | ↑31% |
| 区间异质性 | - | 11增/5减/4不变 | 区域特异性 |

---

## 育种应用

### 提高重组率

- **fancm突变体**：遗传图距增加31%
- **应用**：打破连锁累赘，加速育种进程

### 风险

- **育性下降**：强制性交叉丢失导致染色体错分离
- **基因组不稳定**：单价体增加
- **需平衡**：重组率 vs 育性

---

## 研究方法

### 细胞学观察

1. **FISH（荧光原位杂交）**：检测特定染色体交叉
2. **免疫定位**：HEI10、MLH1标记Class I交叉
3. **DAPI染色**：观察单价体对

### 遗传学分析

1. **遗传图谱构建**：测量交叉率
2. **连锁分析**：检测重组频率
3. **泊松分布拟合**：验证交叉类型

---

## 参考文献

1. Desjardins et al. (2022) Nature Communications. FANCM in wheat meiosis
2. Mercier et al. (2015) Nature Reviews Genetics. Meiotic recombination in plants
3. Zickler & Kleckner (2015) Cold Spring Harbor Perspectives in Biology. Recombination, pairing, and synapsis of homologs during meiosis

---

## 相关Wiki

- [[FANCM]] - FANCM解旋酶
- [[Meiotic-Recombination]] - 减数分裂重组
- [[How-To-Design-Robust-Genetic-Experiments]] - 遗传实验设计

## 相关条目

- [[FANCM]]
- [[Class-I-Crossover]]
- [[Class-II-Crossover]]
- [[crossover-hotspot]]
- [[MLH1]]

---

**创建日期**: 2026年5月9日
**最后更新**: 2026年5月9日


## 🔗 相关条目

**交叉互换类型:**
- [[Class-I-Crossover]]
- [[Class-II-Crossover]]
- [[meiotic-crossover]]

**交叉互换概念:**
- [[Crossover-Landscape]]
- [[crossover-hotspot]]
- [[crossover-interference]]

**相关基因:**
- [[HEI10]]
- [[FANCM]]
- [[MLH1]]


---

## 相关链接

- [[FANCM]]

- [[Class-II-Crossover]]

- [[Meiotic-Recombination]]

- [[meiotic-crossover]]

- [[meiosis-regulation]]

- [[Heterochiasmy]]

- [[Crossover-Landscape]]

- [[crossover-interference]]

- [[crossover-hotspot]]
