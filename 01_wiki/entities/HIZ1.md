---
title: HIZ1 (HAKAI-interacting zinc finger protein 1)
aliases: [HAKAI互作锌指蛋白1, AT3G52710]
created: 2026-05-11
tags: [entity, m6A-regulator, zinc-finger, Arabidopsis]
source: 2022-Two-zinc-finger-proteins-m6A-HAKAI-NatComms
doi: 10.1038/s41467-022-28753-3
inlinks: 20
---

# HIZ1 (HAKAI-interacting zinc finger protein 1)

## 基本定义

**定义**: 拟南芥C2H2型锌指蛋白，通过HAKAI与m6A writer复合体互作，作为m6A甲基化的负调控因子。

**基因信息**:
- 基因ID: AT3G52710
- 蛋白类型: C2H2型锌指蛋白
- 定位: 细胞核
- 表达模式: 根尖分生组织、根毛细胞、trichoblast细胞

## 在本研究中的发现

### 互作鉴定
- 通过IVI-MS鉴定为HAKAI互作蛋白
- 与HAKAI和MTA共纯化
- HAKAI缺失时，HIZ1不再与MTA互作 → HAKAI介导HIZ1-MTA互作

### m6A调控功能
- **knockout**: m6A水平与WT无差异
- **过表达（35S promoter）**: m6A降低24%
- **过表达（native promoter）**: m6A水平与WT相似

### 表型效应
- **knockout**: 无明显表型
- **过表达**: 
  - 根毛密度和长度增加（NPA处理下）
  - 侧根形成减少
  - 表型依赖HAKAI存在

### 表达定位
- GFP融合蛋白定位于细胞核
- 在根尖分生组织和根毛细胞高表达
- NPA处理诱导根毛细胞表达增强

## 分子功能/机制

```
HIZ1 ──┬── 与HAKAI互作 ──→ 进入writer复合体
       │
       └── 抑制m6A沉积 ──→ 机制不明
                          ├─ 竞争性结合？
                          ├─ 变构抑制？
                          └─ 干扰复合体组装？
```

**⚠️ 关键未解问题**:
1. knockout无表型 → 内源功能存疑
2. 抑制机制未阐明
3. 靶标转录本未知

## 审稿人关注点

### R2-M1: HIZ1功能证据不足
**问题**: 功能仅基于过表达，knockout无m6A变化，质疑内源功能
**作者回应**: HIZ1表达局限于少数细胞，whole seedling extract检测不到局部变化
**审稿态度**: Reviewer #2仍不满意

### R3-M4: knockout无m6A增加与负调控假设矛盾
**问题**: 如果HIZ1是负调控因子，knockout应导致m6A增加
**作者回应**: 同上，表达局限导致检测困难

## 实验方法

### 遗传材料
- hiz1-1, hiz1-2: T-DNA插入突变体
- HIZ1pro:HIZ1-GFP/hiz1: 互补系
- 35Spro:HIZ1-GFP/WT: 过表达系

### 功能验证
- LC-MS/MS定量m6A/A比值
- Confocal microscopy观察GFP定位
- 表型分析：根毛密度/长度、侧根数量

## 交叉引用

### 相关实体
- [[HAKAI]] — 互作伙伴，介导HIZ1-MTA结合
- [[MTA]] — writer催化核心，间接互作
- [[ZFP217]] — 小鼠功能类比（m6A负调控）

### 相关概念
- [[m6A-writer-complex]] — HIZ1通过HAKAI进入复合体
- [[m6A-negative-regulator]] — HIZ1的功能分类

### 相关方法
- [[IVI-MS]] — 互作鉴定方法
- [[LC-MS-MS-m6A-quantification]] — m6A定量方法

## 参考文献

1. Zhang et al. (2022) Nat Commun. DOI: 10.1038/s41467-022-28753-3
2. ZFP217研究: Balzi et al. (2017) Cell Stem Cell

---

## 相关链接

- [[m6A-writer复合物]]

- [[m6A-Methylation]]

## 相关条目

- [[m6A-Methylation]]
- [[IVI-MS]]
- [[LC-MS-MS-m6A-quantification]]
- [[m6A-writer-complex]]
- [[ZFP217]]

