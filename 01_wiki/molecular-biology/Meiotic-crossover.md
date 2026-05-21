inlinks: 6

# Meiotic Crossover（减数分裂交叉）

## 定义

减数分裂交叉（crossover，CO）是减数分裂过程中同源染色体之间发生的DNA交换事件，通过同源重组机制产生新的等位基因组合，是遗传多样性的主要来源。

## 发现历史

- **1909年**: Frans Alfons Janssens首次观察到交叉（chiasma）
- **1911年**: Thomas Hunt Morgan提出交叉是遗传重组的细胞学基础
- **1960s**: 确立交叉的分子机制（Holliday junction模型）
- **2000s**: 发现Class I和Class II两类交叉
- **2023年**: 揭示MSH2拮抗调控两类交叉（Dluzewska et al., Nat Comms）

## 分类

### Class I交叉（干扰型）

| 特征 | 描述 |
|------|------|
| 通路 | ZMM（ZIP1-4, MSH4/5, MER3） |
| 干涉 | 有（一个交叉抑制附近交叉形成） |
| 数量 | 约85-90%（拟南芥） |
| 功能 | 确保遗传多样性 |
| 分布 | 受交叉干涉调控，均匀分布 |

### Class II交叉（非干扰型）

| 特征 | 描述 |
|------|------|
| 通路 | 非ZMM（MUS81-EME1等） |
| 干涉 | 无 |
| 数量 | 约10-15%（拟南芥） |
| 功能 | 消除未修复DSB，维护基因组稳定性 |
| 分布 | 随机分布 |

## 形成机制

### 前提事件：程序性DSB

```
减数分裂前期I → SPO11催化DSB → 同源重组起始
```

### Class I交叉形成

```
DSB → 5'端切除 → RAD51/DMC1介导链入侵
→ D-loop形成 → ZMM复合体稳定
→ 双Holliday junction → Class I交叉
```

**关键蛋白**:
- **ZIP3/4/4A**: 泛素连接酶
- **MSH4/5**: MutS家族蛋白，识别异源双链
- **MER3**: 解旋酶
- **HEI10**: E3泛素连接酶

### Class II交叉形成

```
DSB → 5'端切除 → 链入侵失败或ZMM缺失
→ MUS81-EME1切割 → Class II交叉
```

**关键蛋白**:
- **MUS81-EME1**: 内切酶
- **FANCM**: 解旋酶，抑制Class II
- **RECQ4**: 解旋酶，抑制Class II

## 交叉干涉

### 定义

一个交叉的形成抑制附近另一个交叉形成的现象，仅见于Class I交叉。

### 特征

- **距离依赖性**: 距离越近，抑制越强
- **干涉强度**: 不同物种不同（拟南芥较强）
- **分子基础**: 可能与联会复合体（SC）相关

### 测量方法

- **干涉距离**: 两交叉间的最小距离
- **干涉系数**: 观察交叉数/预期交叉数

## 交叉分布

### 染色体特征

| 区域 | 交叉频率 | 原因 |
|------|----------|------|
| 染色体末端 | 高 | 开放染色质 |
| 着丝粒附近 | 低 | 异染色质 |
| 基因区 | 中 | 开放染色质 |
| 转座子区 | 低 | 异染色质 |

### 多态性影响

**杂合区域**:
- Class I交叉增加（MSH2刺激）
- Class II交叉减少（MSH2抑制）

**杂合/纯合边界**:
- Class I交叉显著增加
- 遗传多样性重分布

## 调控因子

### 促进因子

| 因子 | 功能 | 影响交叉类型 |
|------|------|--------------|
| HEI10 | E3泛素连接酶 | Class I |
| MSH4/5 | 异源双链识别 | Class I |
| ZIP3/4 | 泛素化 | Class I |

### 抑制因子

| 因子 | 功能 | 影响交叉类型 |
|------|------|--------------|
| FANCM | 解旋酶 | Class II |
| RECQ4 | 解旋酶 | Class II |
| FIGL1 | 解旋酶调节 | Class II |
| MSH2 | 错配识别 | Class II（多态性区域） |

## 生物学功能

### 遗传多样性

```
交叉 → 等位基因重组 → 新基因型组合 → 遗传多样性
```

### 染色体分离

```
交叉 → 同源染色体连接 → 正确分离 → 可育配子
```

**交叉缺失后果**:
- 同源染色体不分离
- 单价体（univalent）形成
- 不育

### 基因组稳定性

```
Class II交叉 → 消除未修复DSB → 防止染色体断裂 → 基因组稳定性
```

## 研究方法

### 细胞学方法

- **Chiasma计数**: 染色体配对分析
- **MLH1/YFP焦点**: Class I交叉标记
- **HEI10焦点**: Class I交叉标记

### 遗传学方法

- **FTL（Fluorescent Tagged Lines）**: 特定区间交叉频率
- **全基因组测序**: 交叉位点鉴定
- **连锁分析**: 遗传图谱构建

### 分子方法

- **ChIP-seq**: 交叉相关蛋白结合位点
- **SSDS（Spo11-oligo）**: DSB位点

## 研究争议

### Class II交叉是否"异常"

**传统观点**: Class II交叉是"备选"通路，主要功能是消除未修复DSB

**新观点**: Class II交叉在fancm/recq4突变体中大量增加，可能不完全是"正常"的Class II交叉

**影响**: 需谨慎解读fancm/recq4突变体数据

### chiasma计数vs FTL数据矛盾

**问题**: 两种方法测量交叉频率结果不一致

**解释**: 
- chiasma计数检测所有细胞
- FTL只检测可育配子
- 不育突变体导致差异

## 关键文献

1. **Morgan (1911) Science**: 交叉是遗传重组基础
2. **Holliday (1964) Genet Res**: Holliday junction模型
3. **Crismani et al. (2012) Science**: Class I/II分类
4. **Dluzewska et al. (2023) Nat Comms**: MSH2拮抗调控（本文）
5. **Ziolkowski et al. (2015) Nat Comms**: HEI10调控交叉

## 知识网络

- [[MSH2]] - 拮抗调控Class I/II交叉
- [[crossover-interference]] - Class I交叉特征
- [[ZMM-pathway]] - Class I交叉形成通路
- [[FANCM]] - Class II交叉抑制因子
- [[HEI10]] - Class I交叉促进因子
- [[Meiotic-DSB]] - 交叉形成前提

---

**创建时间**: 2026-05-11
**来源论文**: Paper-25（Dluzewska et al. 2023 Nat Comms）

## 相关条目
- [[Biotin-switch-assay]]
