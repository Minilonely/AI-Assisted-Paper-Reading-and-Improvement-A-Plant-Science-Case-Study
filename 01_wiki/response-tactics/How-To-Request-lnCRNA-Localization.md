---
id: How-To-Request-lnCRNA-Localization
title: 如何要求lncRNA定位验证
source: 10.1038/s41467-021-26795-7
category: reviewer-tactics
created: 2026-05-07
inlinks: 9
---

# 如何要求lncRNA定位验证

## 适用场景

当作者使用过表达系统或异位组织进行lncRNA亚细胞定位时，审稿人应质疑其可靠性。

## 质疑要点

### 1. 组织特异性

**问题**：在非目标组织中定位可能产生假象

**审稿策略**：
- 要求在目标组织中验证
- 或使用核质分离+qPCR

**话术模板**：
> The RNA FISH was performed in BEERBELLY-OX root cells, which could lead to artefactual observations due to over-expression in a different tissue. To be convincing, authors must do it in WT condition and in the seed. Alternatively, separate nuclear vs cytoplasmic fractions in rice grains and test for lncRNA accumulation.

### 2. 过表达假象

**问题**：过表达可能导致异常定位

**审稿策略**：
- 要求WT条件下的定位
- 或使用内源检测方法

**判断标准**：
| 方法 | 可靠性 |
|------|--------|
| WT目标组织FISH | 高 |
| 核质分离+qPCR | 高 |
| 过表达异位组织FISH | 低 |

### 3. 方法局限性

**常见问题**：
- 过表达改变定位
- 异位组织缺乏互作伙伴
- 探针特异性不足

## 验证方法推荐

### 优先方法
1. **核质分离+qPCR**
   - 定量准确
   - 无需抗体/探针
   - 可在目标组织进行

2. **WT组织FISH**
   - 直观
   - 空间分辨率高

### 补充方法
3. 原位杂交
4. 亚细胞组分分离

## MISSEN案例

### 初稿问题
- FISH在MISSEN-OX根细胞中进行
- 过表达+异位组织

### 审稿人质疑
> This conclusion come from the RNA fluorescence in situ hybridization (FISH) done in BEERBELLY-OX using root cells which could lead to artefactual observations due to the over-expression in a different tissue.

### 作者回应
- 进行核质分离实验
- 在3 DAP胚乳中验证
- 证明主要在细胞质

## 质量检查清单

- [ ] 是否在目标组织中验证？
- [ ] 是否使用WT或内源条件？
- [ ] 是否有定量数据支持？
- [ ] 是否有多种方法验证？

## 相关Wiki

- [[MISSEN-lncRNA]] - 定位案例
- [[How-To-Validate-lnCRNA-Localization]] - 作者回应策略
- [[lncRNA-protein-hijacking]] - 定位与功能

## 参考文献

1. Zhou et al. (2021) Nat Commun. 12:6525
2. Chen (2016) Trends Biochem Sci. 41:761-772


## 🔗 相关条目

**lncRNA 印记:**
- [[lncRNA-imprinting-vs-parent-of-origin]]
- [[Parent-of-Origin-lnCRNA]]
- [[parent-of-origin-lncRNA]]
- [[MISSEN-lncRNA]]
- [[How-To-Question-lnCRNA-Imprinting]]
- [[How-To-Prevent-lnCRNA-Imprinting-Misuse]]
- [[How-To-Design-lnCRNA-Mechanism-Study]]

**印记概念:**
- [[imprinting]]
- [[MISSEN]]

## 相关条目

- [[lncRNA-imprinting-vs-parent-of-origin]]
- [[parent-of-origin-lncRNA]]
- [[MISSEN-lncRNA]]
- [[Parent-of-Origin-lnCRNA]]
- [[How-To-Validate-lnCRNA-Localization]]

