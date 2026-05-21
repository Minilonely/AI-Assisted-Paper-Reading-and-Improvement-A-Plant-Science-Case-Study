---
title: NRPE3B
aliases: [RNA Polymerase V Subunit 3B, AT2G15400]
created: 2026-05-02
tags: [entity, Pol-V, RdDM, protein-interaction]
source: 2021-A-histone-H3K4me1-specific-binding-protein-NatComms
doi: 10.1038/s41467-021-23637-4
inlinks: 8
---

# NRPE3B

## 基本信息
- **基因ID**：AT2G15400
- **功能**：RNA聚合酶V（Pol V）特异性亚基
- **特点**：Pol V特有，不存在于Pol IV
- **定位**：细胞核

## 分子功能

### Pol V组成
- 作为Pol V复合体的亚基
- 参与Pol V的转录功能
- Pol V负责转录长链非编码RNA（支架RNA）

### 蛋白互作
- **与RDM15互作**：
  - IP-MS：RDM15-3xMYC/FLAG免疫共沉淀NRPE3B
  - BiFC：RDM15-cYFP + NRPE3B-nYFP → YFP信号
  - Split-LUC：RDM15-nLUC + NRPE3B-cLUC → 荧光

## 生物学意义

### RdDM下游步骤
Pol V负责转录长链非编码RNA，作为siRNA的支架：
1. Pol IV转录生成siRNA前体
2. Pol V转录生成长链非编码RNA
3. siRNA-AGO4/6与长链RNA配对
4. 招募DRM2进行DNA甲基化

### RDM15招募
- 可能通过NRPE3B将RDM15招募到染色质
- RDM15识别H3K4me1，与Pol V互作
- 可能协助Pol V定位到特定基因组位点

## 审稿人关注点

### 1. RDM15是否影响Pol V招募？
**问题**：RDM15是否通过NRPE3B影响Pol V在染色质上的结合？
**验证**：需要Pol V-tag/rdm15材料进行ChIP实验
**未解**：文章未直接验证

### 2. RDM15是否影响Pol V转录活性？
**问题**：RDM15是否影响Pol V的转录功能？
**验证**：IGN25/IGN27转录水平在rdm15中降低
**结论**：RDM15影响Pol V功能

## 关键实验证据

### 蛋白互作验证
1. **IP-MS**：
   - 材料：RDM15-3xMYC/rdm15-3
   - 方法：免疫共沉淀+质谱
   - 结果：鉴定到NRPE3B

2. **BiFC**：
   - 材料：RDM15-cYFP + NRPE3B-nYFP
   - 结果：YFP荧光信号（核内）

3. **Split-LUC**：
   - 材料：RDM15-nLUC + NRPE3B-cLUC
   - 结果：荧光信号

## 相关基因

### Pol V亚基
- **NRPE1**：最大亚基，催化核心
- **NRPE3B**：特异性亚基，与RDM15互作
- 其他亚基：NRPE2、NRPE4、NRPE5等

### Pol IV亚基
- **NRPD1**：最大亚基
- 与Pol V共用部分亚基

## 在RdDM通路中的位置

```
Pol IV → siRNA生成
    ↓
AGO4/6装载siRNA
    ↓
Pol V（含NRPE3B）→ 支架RNA转录
    ↓
RDM15与NRPE3B互作
    ↓
siRNA-AGO4/6与支架RNA配对
    ↓
DRM2招募 → DNA甲基化
```

## 未解决问题

1. **RDM15-NRPE3B互作的分子细节**：哪个结构域介导互作？
2. **互作的调控**：H3K4me1结合是否影响RDM15-NRPE3B互作？
3. **其他互作蛋白**：NRPE3B是否还有其他功能伙伴？

## 关键文献
- Niu et al. (2021) Nat Commun 12:3367 [本文]
- Wierzbicki et al. (2009) Cell [Pol V功能]
- Law et al. (2013) Cell [RdDM通路综述]

## 交叉引用
- [[RDM15]]
- [[NRPE3B]]（RNA聚合酶V亚基）
- [[RdDM-pathway]]（RdDM通路）
- [[RdDM-Targeting-Mechanisms]]（RdDM靶向机制）


## 🔗 相关条目

**相关概念:**
- [[DNA-methylation]]

---

## 相关条目

### 同集群条目
- [[Balancing-Selection]] — 平衡选择
- [[Physical-Shape-Selection]] — 物理形状选择
- [[Inbreeding-Coefficient-FIS]] — 近交系数
- [[NRPE3B]] — Pol V亚基3B
### 跨集群连接
- [[Transposable-Elements]] — 转座子
- [[RdDM-pathway]] — RdDM通路
- [[heterosis]] — 杂种优势

## 相关链接

- [[RDM15]] — H3K4me1读取器，RdDM组分
