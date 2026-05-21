---
title: RGA (Repressor of ga1-3)
aliases: [RGA, Repressor of ga1-3, DELLA蛋白]
created: 2026-05-18
tags: [entity, protein, DELLA, GA-signaling, arabidopsis]
source: 2012-CR-GA-Ethylene-Apical-Hook
doi: 10.1038/cr.2012.29
inlinks: 2
---

# RGA (Repressor of ga1-3)

## 基本定义

**定义**：DELLA蛋白家族成员，GA信号的负调控因子。RGA积累时抑制GA响应，GA处理导致RGA降解。

**特征**：
- 基因ID：AT2G01570
- 蛋白家族：GRAS家族（DELLA亚家族）
- 功能：抑制GA响应的转录调控因子
- 降解机制：GA诱导泛素化-蛋白酶体降解

## 分子机制

### DELLA结构域
- **DELLA域**：N端，GA响应必需，突变导致GA不敏感
- **GRAS域**：C端，转录调控功能

### 蛋白互作网络

**已知互作转录因子**：
1. **PIF3/PIF4** — 光信号-GA信号整合（2008）
2. **ALC** — 果实发育调控（2010）
3. **SCL3** — 根发育调控（2011）
4. **JAZ** — JA信号整合（2010）
5. **EIN3/EIL1** — 乙烯信号整合（2012 CR，本文发现）

### 与EIN3互作（本文发现）

**互作特征**：
- RGA M5片段（aa 209-587）与EIN3互作
- 互作区域：EIN3 DNA结合域（aa 200-500）
- 功能：抑制EIN3转录活性，不改变蛋白稳定性

**机制模型**：
```
GA缺乏 → RGA积累 → 结合EIN3 DNA结合域
                    ↓
              阻碍EIN3-DNA结合？（推测）
                    ↓
              抑制HLS1表达 → 弯钩形成受阻

GA存在 → RGA降解 → 解除对EIN3抑制
                    ↓
              EIN3激活HLS1 → 弯钩形成
```

## 功能特异性

**RGA vs GAI vs RGL**：
- RGA和GAI与EIN3互作
- RGL1/2/3不与EIN3互作
- 暗示DELLA家族成员功能分工

## 批判性思考

### 未验证的关键问题
- ⚠️ **DELLA是否直接阻止EIN3-DNA结合？**
  - 文章推测是空间位阻，但未做EMSA竞争实验验证
  - 可能是招募共抑制因子而非直接阻碍

### 需要进一步验证
- [ ] EMSA竞争实验：RGA是否减弱EIN3-EBS结合？
- [ ] 结构生物学：RGA-EIN3复合体结构
- [ ] 其他DELLA靶点：RGA是否还有其他弯钩相关靶基因？

## 交叉引用

- [[EIN3]] — RGA的互作蛋白
- [[GAI]] — 另一个与EIN3互作的DELLA蛋白
- [[HLS1]] — EIN3-RGA调控的下游基因
- [[Apical-Hook-Development]] — RGA调控弯钩形成
- [[DELLA-transcription-factor-interaction]] — DELLA-转录因子互作机制

## 参考文献

1. Silverstone AL et al. (1997) Plant Cell 9:1-15 — RGA发现
2. Dill A et al. (2001) PNAS 98:14162-14167 — DELLA域功能
3. de Lucas M et al. (2008) Nature 451:480-484 — DELLA-PIF互作
4. An F et al. (2012) Cell Research 22:915-927 — DELLA-EIN3互作（本文）

## 相关条目

- [[GAI]]
- [[HLS1]]
- [[Apical-Hook-Development]]
- [[DELLA-transcription-factor-interaction]]
- [[EIN3]]

