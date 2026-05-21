---
title: WAG2 (WAVY ROOT GROWTH 2)
aliases: [WAG2, WAVY ROOT GROWTH 2, AGCVIII激酶]
created: 2026-05-18
tags: [entity, protein, kinase, AGCVIII, auxin-transport, arabidopsis]
source: 2012-Dev-WAG2-Hook-Opening
doi: 10.1242/dev.081240
inlinks: 1
---

# WAG2 (WAVY ROOT GROWTH 2)

## 基本定义

**定义**：AGCVIII蛋白激酶家族成员，调控PIN蛋白磷酸化和生长素运输极性。在弯钩发育中抑制弯钩开放。

**特征**：
- 基因ID：AT3G14370
- 蛋白家族：AGCVIII激酶（与PID, WAG1同家族）
- 功能：磷酸化PIN蛋白，调控生长素运输
- 突变表型：根波浪生长（root waving），弯钩提前开放

## 分子机制

### 作为PIN激酶

**磷酸化底物**：
- PIN1, PIN2, PIN3, PIN4, PIN7（2012 Dev验证）
- 磷酸化位点：PIN胞内环保守TPRXS(N/S)基序

**磷酸化后果**：
- 调控PIN极性定位（根中验证）
- 可能调控PIN运输活性（推测）

### 在弯钩发育中的功能（2012 Dev）

**表达模式**：
- 弯钩凹面（concave side）特异性表达
- GA诱导表达
- 光抑制表达

**功能**：
- 抑制弯钩开放（wag2提前开放）
- 维持弯钩生长素最大值（DR5信号）
- 在弯钩开放期（3-4天）起作用

### 调控通路

```
GA → DELLA降解 → PIF5释放
              ↓
         激活WAG2转录
              ↓
         WAG2蛋白激酶
              ↓
      磷酸化PIN1/3/4/7
              ↓
    调控生长素运输/极性
              ↓
      维持生长素最大值
              ↓
        抑制弯钩开放
```

## 与WAG1的关系

**相似性**：
- 同家族成员，序列相似
- 在根生长中功能冗余

**差异**（2012 Dev发现）：
- WAG2在弯钩表达，WAG1不表达
- WAG2启动子有G-box（PIF结合位点），WAG1无
- WAG2参与弯钩调控，WAG1不参与
- **结论**：在弯钩发育中功能不冗余

## 批判性思考

### 未验证的关键问题

1. ⚠️ **PIN磷酸化的体内后果**
   - WAG2体外磷酸化PIN
   - 但wag2中PIN极性和丰度不变
   - 磷酸化是否改变PIN活性？未验证

2. ⚠️ **WAG2如何维持生长素最大值？**
   - DR5信号在wag2中减弱
   - 是生长素合成、运输还是响应改变？
   - 机制不明

3. ⚠️ **弯钩内层组织的PIN行为**
   - 技术限制无法成像
   - 内层可能是主要作用位点

### 需要进一步验证

- [ ] PIN磷酸化位点突变体的弯钩表型
- [ ] WAG2是否改变PIN运输活性（体外运输实验）
- [ ] WAG2与HLS1是否协同（双突变体分析）

## 交叉引用

- PIF5 — WAG2上游转录因子
- PIN1/3/4/7 — WAG2磷酸化底物
- [[Apical-Hook-Development|Apical Hook Development]] — WAG2调控弯钩开放
- WAG1 — 同家族成员，弯钩中不参与

## 参考文献

1. Santner AA, Watson JC (2006) Plant J 45:752-764 — WAG1/WAG2发现
2. Dhonukshe P et al. (2010) Development 137:3245-3255 — WAG2磷酸化PIN2
3. Willige BC et al. (2012) Development 139:4020-4028 — WAG2调控弯钩开放（本文）

## 相关条目
- [[H3K4甲基化调控机制]]
