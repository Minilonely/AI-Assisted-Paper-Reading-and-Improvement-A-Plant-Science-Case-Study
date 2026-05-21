---
title: HIZ2 (HAKAI-interacting zinc finger protein 2)
aliases: [HAKAI互作锌指蛋白2, AT5G43550, plant ZC3H13]
created: 2026-05-11
tags: [entity, m6A-writer, zinc-finger, Arabidopsis, core-component]
source: 2022-Two-zinc-finger-proteins-m6A-HAKAI-NatComms
doi: 10.1038/s41467-022-28753-3
inlinks: 21
---

# HIZ2 (HAKAI-interacting zinc finger protein 2)

## 基本定义

**定义**: 拟南芥CCCH型锌指蛋白，m6A writer复合体核心成员，可能是植物版ZC3H13/Flacc功能同源物。

**基因信息**:
- 基因ID: AT5G43550
- 蛋白类型: CCCH型锌指蛋白
- 定位: 细胞核
- 特征: 含低复杂度区域（low-complexity regions）

## 在本研究中的发现

### 互作鉴定
- 通过IVI-MS鉴定为HAKAI互作蛋白
- 与writer复合体多个成员共纯化（MTA, MTB, FIP37, VIR）

### m6A调控功能
- **knockout**: m6A降低85%
- 与hypomorphic m6A writer mutants（fip37-4, vir-1）相当
- 表明HIZ2是复合体核心成员

### 表型效应
- **严重发育缺陷**:
  - 生长迟缓
  - 顶端优势减弱
  - 莲座叶小而丛生
- **根系缺陷**:
  - 主根短
  - 几乎无侧根
  - NPA/NAA处理仅诱导少量短侧根
- **Trichome异常**:
  - 分支增加（65% >3分支 vs WT 15%）
  - 14%有5+分支 vs WT 0.3%

### 与ZC3H13/Flacc的类比

| 特征 | HIZ2 | ZC3H13/Flacc |
|------|------|--------------|
| 锌指类型 | CCCH | CCCH |
| 氨基酸数量 | 相似 | 相似 |
| 低复杂度区域 | 有 | 有 |
| 序列保守性 | 低 | — |
| 功能 | m6A writer核心成员 | m6A writer核心成员 |

## 分子功能/机制

```
HIZ2 ──┬── 与HAKAI互作 ──→ 进入writer复合体
       │
       ├── 与MTA/MTB/FIP37/VIR互作 ──→ 复合体完整性
       │
       └── 促进m6A沉积 ──→ 机制不明
                           ├─ 支架功能？
                           ├─ RNA招募？
                           └─ 催化辅助？
```

**⚠️ 关键未解问题**:
1. 分子功能未阐明（支架？催化辅助？）
2. 靶标转录本未知
3. 与其他writer成员的具体互作方式

## 审稿人关注点

### R2-M2: HIZ2靶标和互作机制未阐明
**问题**: "What are the targets of HIZ2? How does it interact with other writers?"
**作者回应**: "future studies"
**审稿态度**: Reviewer #2认为这是借口，不可接受

### R2-R2: 深度表征缺失
**问题**: HIZ2导致85% m6A降低和严重表型，但未深入表征
**作者回应**: ZC3H13/Flacc的分子功能也不清楚，发现植物同源物本身是重要贡献
**审稿态度**: Reviewer #2仍不满意

## 实验方法

### 遗传材料
- hiz2-1, hiz2-2, hiz2-3: T-DNA插入突变体

### 功能验证
- LC-MS/MS定量m6A/A比值
- 表型分析：株高、叶片形态、根长、侧根、trichome分支

## 交叉引用

### 相关实体
- [[HAKAI]] — 互作伙伴
- [[MTA]] — writer催化核心，共纯化
- [[FIP37]] — writer成员，共纯化
- [[VIR]] — writer成员，共纯化
- [[ZC3H13]] — 动物功能同源
- [[Flacc]] — 果蝇功能同源

### 相关概念
- [[m6A-writer-complex]] — HIZ2是核心成员
- [[MACOM]] — m6A-METTL Associated Complex

### 相关方法
- [[IVI-MS]] — 互作鉴定方法

## 参考文献

1. Zhang et al. (2022) Nat Commun. DOI: 10.1038/s41467-022-28753-3
2. ZC3H13/Flacc发现: Wen et al. (2018) Nat Commun; Knuckles et al. (2018) PLoS Genet

---

## 相关链接

- [[m6A-writer复合物]]

- [[m6A-Methylation]]

## 相关条目

- [[m6A-Methylation]]
- [[IVI-MS]]
- [[m6A-writer-complex]]
- [[FIP37]]
- [[VIR]]

