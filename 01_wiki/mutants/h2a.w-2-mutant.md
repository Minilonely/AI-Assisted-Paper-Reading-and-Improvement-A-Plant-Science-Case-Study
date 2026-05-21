---
title: h2a.w-2 突变体
type: mutant
species: Arabidopsis thaliana
gene: HTA6 (H2A.W)
mutant_type: null (complete loss-of-function)
creation_method: CRISPR-Cas9
background: Col-0
status: validated
doi: 10.1038/s41467-021-22993-5
inlinks: 4
---

# h2a.w-2 突变体

## 基本信息

**基因**：HTA6 (Histone H2A variant W)
**突变类型**：Null突变体（完全缺失）
**创建方法**：CRISPR-Cas9
**背景生态型**：Col-0
**突变详情**：hta6-2等位基因，单碱基插入（+89 bp）导致移码

## 表型特征

### 发育表型
- **营养生长**：正常，无明显缺陷
- **生殖生长**：正常，可育
- **结论**：H2A.W非发育必需

### 染色质表型
- **Chromocenter**：增大，异染色质压缩
- **染色质可及性**：异染色质可及性降低（ATAC-seq）
- **DNA甲基化**：pericentromeric TEs CHG/CHH降低

### 分子表型
- **H2A.W蛋白**：完全缺失（Western blot验证）
- **H1沉积**：在异染色质增加（ChIP-seq）
- **H2A.X/H2A**：在H2A.W区域增加（ChIP-seq）
- **H2A.Z**：不变

## 与h2a.w-1的区别

| 特征 | h2a.w-1 | h2a.w-2 |
|------|---------|---------|
| 创建方法 | T-DNA插入 | CRISPR-Cas9 |
| 染色体重排 | 有（~5 Mb缺失/易位） | 无 |
| CMT3 duplication | 有 | 无 |
| 发育表型 | 严重缺陷 | 正常 |
| CHG甲基化 | 升高 | 降低 |
| H2A.W蛋白 | 部分缺失 | 完全缺失 |
| 结论 | 表型由重排导致 | 真实H2A.W功能 |

## 遗传材料

### 单突变体
- **hta6-2**：单碱基插入突变体

### 多重突变体
- **h2a.w-2**：hta6-2 hta9 hta11三重突变体
- **h1 h2a.w**：h1.1 h1.2 hta6 hta9 hta11五重突变体

## 关键实验数据

### Western Blot
- H2A.W抗体检测：无信号（完全缺失）
- 内参：ACTIN

### ChIP-seq
- H2A.W：无信号
- H1：异染色质信号增强
- H2A.X/H2A：H2A.W区域信号增强
- H2A.Z：不变

### ATAC-seq
- 异染色质可及性降低
- 与WT H2A.W水平正相关

### BS-seq
- Pericentromeric TEs CHG/CHH降低
- Chromosome arms TEs CHH升高
- CG甲基化基本不变

## 回补实验

**载体**：HTA6 genomic construct（内源启动子）
**回补效果**：Partial rescue
- Chromocenter形态部分恢复
- 基因表达部分恢复
- 证明H2A.W缺失导致表型

## 对HLS1课题的启示

### 突变体质量验证
1. **检查染色体重排**：
   - BS-seq coverage分析
   - Southern blot验证
   - PCR验证基因型

2. **Western Blot验证**：
   - 证明蛋白完全缺失
   - 使用特异性抗体
   - 多次重复验证

3. **CRISPR创建新突变体**：
   - 避免T-DNA插入的副作用
   - 设计多个gRNA
   - 测序验证突变

### 表型分析策略
1. **发育表型**：全生命周期观察
2. **染色质表型**：ATAC-seq + chromocenter形态
3. **分子表型**：ChIP-seq + Western blot
4. **遗传验证**：回补实验 + 双突变体

## 数据存放位置

- **BS-seq**：GEO GSE146948
- **ATAC-seq**：GEO GSE146948
- **ChIP-seq**：GEO GSE146948
- **图片**：`05_output/peer-review-learning/2021-H2AW-H1-heterochromatin-regulation/figures/`

## 参考文献

- **原论文**：Bourguet et al. 2021, Nat Comms 12:2683
- **前人论文**：Yelagandula et al. 2014, Cell
- **DOI**：10.1038/s41467-021-22993-5

## 相关Wiki

- [[H2A.W]] - H2A.W组蛋白变体
- [[H1-linker-histone]] - H1连接组蛋白
- [[How-To-Prevent-Mutant-Quality-Issues]] - 突变体质量问题预防

## 相关条目

- [[H2A.W]]
- [[How-To-Prevent-Mutant-Quality-Issues]]
- [[H1-linker-histone]]

