---
title: IVI-MS (In vivo interaction proteomics)
aliases: [体内交联互作蛋白质组学, 甲醛交联IP-MS]
created: 2026-05-11
tags: [method, proteomics, protein-interaction, crosslinking]
source: 2022-Two-zinc-finger-proteins-m6A-HAKAI-NatComms
doi: 10.1038/s41467-022-28753-3
inlinks: 10
---

# IVI-MS (In vivo interaction proteomics)

## 基本定义

**定义**: 一种体内交联互作蛋白质组学方法，通过甲醛交联稳定体内蛋白复合体，结合免疫沉淀和质谱鉴定互作蛋白。

**核心优势**: 
- 捕获体内瞬时互作
- 避免裂解过程中假阳性
- 适用于不稳定的复合体组分鉴定

## 在本研究中的应用

### 实验流程

```
1. 甲醛交联（1% formaldehyde）
   ↓
2. 核分离（HONDA buffer）
   ↓
3. 核裂解（SDS buffer + sonication）
   ↓
4. GFP-Trap免疫沉淀
   ↓
5. 交联逆转（90°C, 30 min）
   ↓
6. SDS-PAGE分离
   ↓
7. 胶内酶切（trypsin）
   ↓
8. LC-MS/MS分析
   ↓
9. MaxQuant数据库搜索
   ↓
10. Perseus统计分析
```

### 关键参数

| 参数 | 设置 |
|------|------|
| 交联剂 | 1% formaldehyde |
| 交联终止 | 0.125 M glycine |
| 核分离buffer | HONDA buffer |
| 质谱平台 | LTQ Orbitrap Velos Pro |
| 数据分析 | MaxQuant 1.6.0.16 + Perseus 1.6.15.0 |
| FDR阈值 | 0.01-0.1（可调） |
| S0参数 | 1-2 |

### 鉴定结果

**HAKAI IP-MS**:
- 鉴定到HIZ1和HIZ2
- 已知互作MTA作为阳性对照
- FDR阈值从10%验证至1%

**MTA IP-MS**:
- 鉴定到HIZ1（依赖HAKAI）
- HAKAI缺失时HIZ1不再与MTA共纯化

## 审稿人关注点

### R3-M1: FDR阈值10%过高
**问题**: 大多数研究用1%或5%，10%可能导致假阳性
**作者回应**: 重新分析数据，更新至5%和1%阈值，目标蛋白仍在pull-down中
**审稿态度**: 满意

### R3-M2: LC-MS/MS方法细节缺失
**问题**: 缺少数据库搜索参数
**作者回应**: 添加详细MaxQuant参数（见Source Data）
**审稿态度**: 满意

### R3-M3: 0 unique peptides的蛋白鉴定
**问题**: 部分蛋白含0 unique peptides，如何鉴定？
**作者回应**: 使用"unique and razor peptides"进行蛋白定量，razor peptides贡献鉴定
**审稿态度**: 满意

### R3-m1: 交联方法描述需求
**问题**: 需描述如何确保鉴定的是体内互作而非裂解过程中假阳性
**作者回应**: 添加IVI-MS protocol详细描述
**审稿态度**: 满意

## 方法优势与局限

### 优势
1. **体内交联**: 捕获真实生理状态下的互作
2. **瞬时互作**: 甲醛交联稳定弱互作
3. **复合体完整性**: 保持复合体结构

### 局限
1. **交联效率**: 可能遗漏部分互作
2. **甲醛特异性**: 交联距离有限（~2 Å）
3. **假阳性风险**: 需严格对照和阈值控制
4. **间接互作**: 无法区分直接vs间接互作

## 数据分析流程

### MaxQuant参数
```
- Label-free quantification (LFQ)
- Unique and razor peptides for protein quantification
- Protein FDR: 0.01
- Peptide FDR: 0.01
```

### Perseus统计分析
```
- Student's t-test
- -log10(p-value) vs log2(fold change)火山图
- FDR阈值: 0.01-0.1
- S0参数: 1-2（曲线弯曲度）
```

## 交叉引用

### 相关方法
- [[IP-MS]] — 传统免疫沉淀质谱（无交联）
- [[CoIP]] — 免疫共沉淀（验证用）
- [[LC-MS-MS-m6A-quantification]] — m6A定量（本研究配套方法）

### 相关概念
- [[m6A-writer-complex]] — 本研究鉴定的目标复合体

### 相关实体
- [[HAKAI]] — IP靶标蛋白
- [[HIZ1]] — 鉴定到的互作蛋白
- [[HIZ2]] — 鉴定到的互作蛋白

## 参考文献

1. Zhang et al. (2022) Nat Commun. DOI: 10.1038/s41467-022-28753-3
2. IVI-MS方法参考: Reference 14 (Elife published version)
3. MaxQuant: Cox & Mann (2008) J Proteome Res
4. Perseus: Tyanova et al. (2016) Nat Methods

## 相关条目
- [[MYC2]]
