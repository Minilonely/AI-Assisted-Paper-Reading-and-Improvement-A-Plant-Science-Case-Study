inlinks: 32

# VIGS技术陷阱

**定义**：使用VIGS（Virus-Induced Gene Silencing）技术时常见的问题和审稿人关注点

---

## 概述

VIGS是一种利用病毒载体诱导基因沉默的技术，广泛应用于植物功能基因组学研究。然而，VIGS技术存在一些潜在问题，审稿人常对此提出质疑。

---

## 常见问题

### 1. TRV本身的影响

**问题描述**：
- TRV（Tobacco rattle virus）作为VIGS载体，可能影响宿主基因表达
- TRV可能影响DNA甲基化状态

**审稿人关注点**：
> "Is there any possible scenario by which TRV itself could influence the outcome of subsequent infections in this experiment?" (Reviewer #1)

**应对策略**：
1. 添加TRV-free对照（如pCambia1300）
2. 检测TRV对宿主基因表达的影响
3. 引用文献支持TRV不影响结果

**本研究应对**：
- 添加pCambia1300对照
- 证明TRV-GUS与pCambia1300表型一致
- 引用Li et al., 2014支持结论

### 2. 沉默特异性

**问题描述**：
- VIGS可能沉默多个同源基因
- 难以区分单个基因的功能

**审稿人关注点**：
> "Since βC specifically interact with NbROS1L, but not other member of the family, the authors should specifically silencing NbROS1L by VIGS in Fig.1." (Reviewer #2)

**应对策略**：
1. 设计特异性沉默片段
2. 检测同源基因表达，验证特异性
3. 如果无法特异性沉默，提供序列比对证据

**本研究应对**：
- 解释NbROS1L与NbROS1序列高度相似
- 提供序列比对（Supplementary Fig. 2）
- 承认技术限制

### 3. 沉默效率

**问题描述**：
- 不同基因沉默效率不同
- 沉默效率可能影响表型分析

**应对策略**：
1. RT-qPCR验证沉默效率
2. 选择沉默效率高的时间点取样
3. 多个生物学重复

### 4. 脱靶效应

**问题描述**：
- VIGS可能沉默非目标基因
- 影响结果解读

**应对策略**：
1. 使用VIGS工具预测脱靶
2. 检测潜在脱靶基因表达
3. 使用多个独立VIGS构建体

---

## 对照组设计

### 必需对照

| 对照类型 | 作用 | 本研究的对照 |
|---------|------|-------------|
| TRV-GUS | 阴性对照 | ✓ |
| TRV-free | 排除TRV影响 | ✓（修改后添加） |
| 未接种对照 | 基线对照 | ✓ |

### 可选对照

| 对照类型 | 作用 |
|---------|------|
| 正对照 | 验证VIGS系统工作 |
| 多个VIGS构建体 | 验证特异性 |

---

## 审稿人常见质疑

### 质疑类型统计

| 质疑类型 | 频率 | 典型问题 |
|---------|------|---------|
| TRV影响 | 高 | 是否有TRV-free对照？ |
| 沉默特异性 | 高 | 是否特异性沉默目标基因？ |
| 沉默效率 | 中 | 沉默效率如何？ |
| 脱靶效应 | 中 | 是否有脱靶？ |

### 本研究审稿人质疑

| 审稿人 | 质疑内容 | 作者回应 |
|--------|---------|---------|
| Reviewer #1 | TRV-free对照缺失 | 添加pCambia1300对照 |
| Reviewer #2 | 应特异性沉默NbROS1L | 解释技术限制 |
| Reviewer #3 | VIGS方法描述不足 | 补充详细方法 |

---

## 最佳实践

### 投稿前自查清单

- [ ] 是否有TRV-GUS阴性对照？
- [ ] 是否有TRV-free对照？
- [ ] 是否验证沉默效率（RT-qPCR）？
- [ ] 是否检测同源基因表达？
- [ ] 是否预测脱靶效应？
- [ ] 方法描述是否完整（OD、dpi、取样部位）？

### 方法描述要点

| 要素 | 内容 |
|------|------|
| 载体 | TRV1、TRV2载体信息 |
| OD值 | 农杆菌OD600 |
| 接种方式 | 共浸润或顺序接种 |
| 取样时间 | dpi（days post inoculation） |
| 取样部位 | 系统感染叶片 |
| 生物学重复 | 至少3个 |

---

## 相关文献

1. **Diezma-Navas et al., 2019 (Mol Plant Pathol)**
   - TRV对DNA甲基化的影响

2. **Li et al., 2014 (PLoS Pathog)**
   - TRV不影响后续感染

3. **Gui et al., 2022 (Nat Commun)**（本研究）
   - VIGS沉默NbDMLs

---

## 相关Wiki

- 
- 


## 🔗 相关条目

**实验方法策略链:**
- [[Chemical-Feature-Selection]]
- [[dap-seq]]
- [[VIGS实验设计要点]]
- [[methodology-challenge]]
- [[supplementary-experiments-strategy]]
- [[new-experiment]]
- [[literature-benchmarking]]
- [[方法透明性策略]]
- [[method-controls-verification]]


---

## 相关链接

- [[geminivirus]]

## 相关条目

- [[new-experiment]]
- [[方法透明性策略]]
- [[method-controls-verification]]
- [[dap-seq]]
- [[Chemical-Feature-Selection]]

