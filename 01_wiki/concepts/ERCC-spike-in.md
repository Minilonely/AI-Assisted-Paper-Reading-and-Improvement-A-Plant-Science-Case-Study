inlinks: 10

# ERCC Spike-in

**定义**：External RNA Controls Consortium (ERCC) 外源RNA对照，用于RNA-seq绝对定量和标准化。

## 背景

### RNA-seq定量问题

**传统方法**：
- TPM/FPKM：相对定量
- 样本间比较困难
- 无法跨条件比较

**挑战**：
- 不同样本RNA总量不同
- 文库制备效率差异
- 测序深度差异

### ERCC解决方案

**原理**：
- 添加已知量外源RNA
- 作为内标标准化
- 实现绝对定量

## ERCC组成

### ERCC Mix 1 & Mix 2

**成分**：
- 92个合成RNA转录本
- 不同长度（250-2000 nt）
- 不同浓度（7个数量级）
- polyA尾

**特点**：
- 已知序列
- 已知浓度
- 不存在于生物样本

### 浓度范围

| 转录本 | 浓度范围 |
|--------|----------|
| 高浓度 | 1.5 × 10⁶ copies/μL |
| 中浓度 | 1.5 × 10³ copies/μL |
| 低浓度 | 1.5 copies/μL |

## 在Robinson et al. (2018)中的应用

### 实验设计

**目标**：定量不同倍性萼片的mRNA/细胞。

**挑战**：
- 不同倍性细胞大小不同
- RNA总量不同
- 需要绝对定量

### 方案

#### 1. 样品准备
- 剥离萼片（stage 12）
- 3个生物学重复
- 每重复100-200个萼片

#### 2. 核酸共提取
- GTC裂解缓冲液
- 匀浆柱
- Clean & Concentrator-5

#### 3. RNA/DNA分离
- 一部分：DNase处理→RNA
- 另一部分：RNase处理→DNA
- Qubit定量

#### 4. ERCC添加

**关键创新**：根据DNA/RNA比值调整ERCC添加量。

**计算**：
```
DNA/RNA比值：
  二倍体：0.0278
  四倍体：0.0294
  八倍体：0.0315
  平均：0.0296

相对DNA/单位RNA：
  二倍体：0.941
  四倍体：0.995
  八倍体：1.064

ERCC添加量（μL 1:100稀释/μg RNA）：
  二倍体：1.88
  四倍体：1.99
  八倍体：2.13
```

**原理**：
- DNA含量反映倍性
- RNA含量反映转录组大小
- 按DNA/RNA比例添加ERCC
- 允许跨倍性比较

#### 5. mRNA-seq
- NEBNext Ultra Directional RNA library kit
- polyA选择
- Illumina NextSeq 500

#### 6. 数据分析

**步骤**：
1. Trimmomatic过滤
2. HISAT2比对（Arabidopsis + ERCC）
3. HTSeq计数
4. DESeq2分析
5. ERCC标准化

**标准化公式**：
```
表达/基因组 = (Arabidopsis reads) / (ERCC size factor)
表达/细胞 = (表达/基因组) × (平均倍性)
```

### 结果

| 倍性 | mRNA/细胞（相对值） | 增长倍数 |
|------|---------------------|----------|
| 2C   | 1.00                | -        |
| 4C   | 2.10                | 2.10×    |
| 8C   | 3.36                | 1.60×    |

## 技术优势

### 1. 绝对定量

**传统方法**：
- TPM：相对定量
- 无法比较样本间绝对表达

**ERCC方法**：
- 已知ERCC浓度
- 计算绝对转录本数
- 跨样本比较

### 2. 校正文库制备差异

**问题**：
- 反转录效率差异
- PCR扩增偏差
- 文库制备效率差异

**ERCC解决**：
- ERCC经历相同处理
- 反映文库制备效率
- 用于标准化

### 3. 质量控制

**用途**：
- 检测技术变异
- 评估文库质量
- 识别异常样本

## 局限性

### 1. 成本

**需求**：
- ERCC Mix（昂贵）
- 额外测序深度
- 精确定量设备

### 2. 复杂性

**挑战**：
- 精确添加量计算
- 需要DNA/RNA共提取
- 数据分析复杂

### 3. 动态范围

**问题**：
- ERCC浓度范围有限
- 高表达基因可能超出范围
- 低表达基因可能检测不到

## 替代方法

### 1. UMIs (Unique Molecular Identifiers)

**原理**：
- 每个分子标记唯一序列
- 去除PCR重复
- 绝对计数

**优势**：
- 不需要外源对照
- 更精确

**劣势**：
- 需要特殊文库制备
- 成本更高

### 2. Spike-in alternatives

**选项**：
- **SIRV**：Spike-In RNA Variants
- **Sequins**：合成RNA对照
- **RNAScope**：原位杂交定量

## 研究应用

### 转录组大小定量

- Coate & Doyle (2015)：植物转录组大小
- Robinson et al. (2018)：倍性与转录组

### 细胞大小与转录

- Zhurinsky et al. (2010)：酵母转录-细胞大小
- Padovan-Merhar et al. (2015)：哺乳动物细胞

### 跨条件比较

- 不同发育阶段
- 不同组织
- 不同基因型

## 数据分析工具

### R包

**ERCCdashboard**：
- ERCC质量控制
- 标准化
- 可视化

**DESeq2**：
- 支持ERCC标准化
- 差异表达分析

### 流程

```
1. 比对
   ├── HISAT2/STAR
   └── Arabidopsis + ERCC参考

2. 计数
   └── HTSeq/featureCounts

3. 标准化
   ├── DESeq2 size factor
   └── ERCC-based

4. 定量
   ├── 表达/基因组
   └── 表达/细胞

5. 分析
   ├── 差异表达
   └── 功能富集
```

## 相关条目

### 同集群条目
- [[Compensation-mechanism]] — 补偿机制（核心概念）
- [[Karyoplasmic-ratio]] — 核质比（KR）
- [[Endoreduplication-compensation]] — 内复制补偿
- [[Octoploid-KR-anomaly]] — 八倍体KR异常
- [[Genome-copy-number-hypothesis]] — 基因组拷贝数假说
- [[Cell-type-specific-scaling]] — 细胞类型特异性缩放
- [[Transcriptome-scaling]] — 转录组缩放
- [[Ploidy-sensing-mechanism]] — 倍性感知机制
- [[DOF5.8]] — DOF5.8转录因子

## 参考文献

- External RNA Controls Consortium (2005). The External RNA Controls Consortium.
- Coate, J. E., & Doyle, J. J. (2015). Quantifying whole transcriptome size.
- Robinson, D. O., et al. (2018). Ploidy and Size at Multiple Scales in the Arabidopsis Sepal. Plant Cell, 30(10), 2308-2329.
- Jiang, L., et al. (2011). Synthetic spike-in standards for RNA-seq experiments.

---

**创建日期**: 2026-05-19
