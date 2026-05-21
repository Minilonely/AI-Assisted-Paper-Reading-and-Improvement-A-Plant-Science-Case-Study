inlinks: 19

# Meiotic Recombination

## 定义

**减数分裂重组（Meiotic Recombination）**：减数分裂过程中，同源染色体之间发生的遗传物质交换，是遗传多样性的主要来源。

---

## 核心过程

### 1. DNA双链断裂（DSB Formation）

**关键蛋白**：
- **SPO11**：拓扑异构酶样蛋白，诱导DSB
- **PRDM1/PRDM9**：决定DSB热点位置

**时序**：Leptotene期

**频率**：每Mb约1-2个DSB

### 2. 链入侵（Strand Invasion）

**关键蛋白**：
- **RAD51**：重组酶
- **DMC1**：减数分裂特异性重组酶

**过程**：
```
DSB 5'端降解
    ↓
RAD51/DMC1介导单链入侵同源染色体
    ↓
形成D-loop结构
```

### 3. 交叉决定（Crossover Designation）

**两条途径**：

#### Class I途径（干扰型）

**依赖蛋白**：ZMM复合体
- ZIP4
- MER3
- MSH4-MSH5
- HEI10

**特征**：
- 交叉干扰现象
- 约占70-85%总交叉
- 强制性交叉来源

#### Class II途径（非干扰型）

**依赖蛋白**：
- MUS81-EME1核酸内切酶
- SLX1-SLX4

**特征**：
- 无交叉干扰
- 约占15-30%总交叉
- 补偿机制

### 4. 交叉形成（Crossover Formation）

**Class I交叉**：
```
ZMM复合体组装
    ↓
HEI10介导交叉决定
    ↓
MutL复合体（MLH1-MLH3）解离
    ↓
形成交叉
```

**Class II交叉**：
```
MUS81识别Holliday连接
    ↓
核酸内切酶切割
    ↓
解离形成交叉
```

---

## 小麦中的重组调控

### 多倍体特殊性

**基因组组成**：
- 四倍体：AABB（2n=4x=28）
- 六倍体：AABBDD（2n=6x=42）

**同源配对**：
- Ph1基因控制同源配对特异性
- 多倍体需区分同源（homologous）和同祖（homoeologous）染色体

### 交叉分布

**染色体特征**：
| 染色体类型 | 交叉频率 | 基因密度 |
|-----------|---------|---------|
| B基因组 | 高 | 高 |
| A基因组 | 中 | 中 |
| D基因组 | 低 | 低 |

**区域差异**：
- 端粒区：交叉频率高
- 着丝粒区：交叉频率低
- 异染色质区：交叉频率低

---

## FANCM在小麦重组中的作用

### 双功能机制

**促进Class I交叉**：
- 时序：Zygotene期汇聚至Class I位点
- 机制：与HEI10共定位，参与交叉决定
- 证据：fancm突变体HEI10焦点减少20-29%

**抑制Class II交叉**：
- 机制：抑制MUS81介导的交叉形成
- 证据：msh5/fancm双突变体Class II交叉激活2.6倍

### 与拟南芥的差异

| 物种 | FANCM功能 | Class I | Class II |
|------|----------|---------|---------|
| 拟南芥 | 抑制交叉 | 减少 | 激活 |
| 小麦 | 双功能 | 促进 | 抑制 |

**可能原因**：
1. 多倍体基因组稳定性需求
2. Class I/II比例调控
3. 物种特异性重组机制

---

## 重组频率调控

### 影响因素

**遗传因素**：
- 基因型差异
- 突变体（如fancm, msh5）
- 性别差异（雌雄配子重组率不同）

**表观遗传因素**：
- DNA甲基化
- 组蛋白修饰（H3K4me3标记DSB热点）
- 染色质可及性

**环境因素**：
- 温度
- 辐射
- 病毒感染

### 小麦中的调控

**FANCM突变效应**：
- 总遗传图距：增加31%
- 区间异质性：11增/5减/4不变
- 提示区域特异性调控

---

## 重组与育种

### 遗传多样性

**重组作用**：
1. 打破连锁累赘
2. 创造新基因组合
3. 加速育种进程

**重组限制**：
- 交叉数有限（约50-60个/细胞）
- 染色体端粒倾向
- 着丝粒抑制

### 提高重组率的策略

**遗传操作**：
1. **fancm突变**：增加交叉数31%
2. **msh4/msh5突变**：激活Class II交叉
3. **Ph1突变**：允许同祖配对

**风险**：
- 育性下降
- 染色体不稳定
- 非整倍体

---

## 研究方法

### 细胞学方法

1. **免疫定位**：
   - HEI10：Class I交叉标记
   - MLH1：晚期交叉标记
   - RAD51/DMC1：DSB标记

2. **FISH**：检测特定染色体交叉

3. **电子显微镜**：观察联会复合体

### 遗传学方法

1. **遗传图谱构建**：测量重组率
2. **连锁不平衡分析**：检测历史重组
3. **单倍型分析**：重组热点鉴定

### 分子生物学方法

1. **ChIP-seq**：DSB热点定位
2. **Hi-C**：染色质相互作用
3. **全基因组测序**：重组事件检测

---

## 关键蛋白

### DSB形成
- SPO11：诱导DSB

### 链入侵
- RAD51：重组酶
- DMC1：减数分裂特异性重组酶

### Class I途径
- ZIP4：ZMM复合体
- MER3：ZMM复合体
- MSH4-MSH5：MutS同源蛋白
- HEI10：E3泛素连接酶
- MLH1-MLH3：MutL同源蛋白

### Class II途径
- MUS81-EME1：核酸内切酶
- SLX1-SLX4：核酸内切酶

### 调控因子
- FANCM：解旋酶（小麦中双功能）
- FIGL1：调控Class II交叉
- RECQ4：抗重组因子

---

## 参考文献

1. Desjardins et al. (2022) Nature Communications. FANCM in wheat meiosis
2. Mercier et al. (2015) Nature Reviews Genetics. Meiotic recombination in plants
3. Zickler & Kleckner (2015) Cold Spring Harbor Perspectives in Biology. Meiosis
4. Lambing et al. (2020) Nature Communications. Arabidopsis FANCM function

---

## 相关Wiki

- [[FANCM]] - FANCM解旋酶
- [[Crossover]] - 交叉类型
- [[How-To-Design-Robust-Genetic-Experiments]] - 遗传实验设计

## 相关条目

- [[How-To-Design-Robust-Genetic-Experiments]]
- [[Crossover]]
- [[ZMM]]
- [[Balancing-Selection]]
- [[crossover-interference]]

---

**创建日期**: 2026年5月9日
**最后更新**: 2026年5月9日


## 🔗 相关条目

**减数分裂交叉:**
- [[meiotic-crossover]]
- [[Crossover-Landscape]]
- [[crossover-hotspot]]
- [[crossover-interference]]

**关键蛋白:**
- [[HEI10]]
- [[FANCM]]
- [[MLH1]]
- [[ZMM]]


---

## 相关链接

- [[Inbreeding-Coefficient-FIS]]

- [[Balancing-Selection]]
