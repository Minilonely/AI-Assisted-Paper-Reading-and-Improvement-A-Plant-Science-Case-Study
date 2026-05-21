# SAUR-PP2C-D竞争调控机制

## 概念定义

**SAUR-PP2C-D竞争调控机制**：SAUR家族成员通过竞争结合PP2C-D磷酸酶，实现拮抗调控细胞扩张的机制。

## 发现背景

### 经典认知（Spartz et al., 2014）

SAUR抑制PP2C-D → H⁺-ATPase激活 → 细胞扩张

### 本文突破（Wang et al., 2020）

SAUR17高亲和力结合但不抑制PP2C-D1 → 保护PP2C-D1免受抑制性SAUR作用 → 维持细胞扩张抑制状态

## 核心要素

### 三类SAUR功能

| 类型 | 代表成员 | 功能 | 表达模式 |
|-----|---------|------|---------|
| 保护型 | SAUR17 | 结合但不抑制PP2C-D | 暗特异，光抑制 |
| 抑制型 | SAUR50, SAUR14 | 结合并抑制PP2C-D | 光诱导 |
| 空间特异型 | SAUR57 | 抑制PP2C-D，凸面表达 | 暗表达，凸面富集 |

### 竞争动力学

**亲和力差异**：
- SAUR17-PP2C-D1: Kd = 2.73×10⁻⁸ M（高亲和力）
- SAUR50-PP2C-D1: Kd = 4.64×10⁻⁸ M（低亲和力）

**竞争结果**：
- 相同浓度下SAUR17优先结合PP2C-D1
- SAUR17可置换已结合的SAUR50
- SAUR50需高浓度才能置换SAUR17

## 实验证据

### 三种验证方法

1. **酶活恢复实验**：SAUR17浓度依赖性恢复被SAUR50抑制的PP2C-D1活性
2. **酵母三杂交**：SAUR17削弱SAUR50-PP2C-D1互作
3. **体外pull-down**：SAUR17更有效竞争PP2C-D1结合

### IP-MS体内证据

**暗生长条件下**：
- SAUR17-GFP IP-MS：PP2C-D1是主要互作蛋白
- PP2C-D1-GFP IP-MS：SAUR17是主要SAUR互作蛋白
- SAUR50未被检测到（被SAUR17竞争排除）

## 工作模型

### 暗条件下

```
SAUR17（高表达） + PP2C-D1 → 保护性复合体
PP2C-D1活性维持 → H⁺-ATPase抑制 → 细胞扩张受阻 → 弯钩维持/子叶闭合
```

### 光照后

```
SAUR17（下降） + SAUR50（上升） + PP2C-D1
SAUR50竞争结合 → PP2C-D1抑制 → H⁺-ATPase激活 → 细胞扩张 → 弯钩开放/子叶展开
```

## 结构域功能

### SAUR结构域决定抑制活性

| 嵌合蛋白 | 抑制活性 |
|---------|---------|
| SAUR50 SAUR结构域 | 有 |
| SAUR17 SAUR结构域 | 无 |
| SAUR17 NTD + SAUR50 SAUR结构域 | 有 |
| SAUR50 NTD + SAUR17 SAUR结构域 | 无 |

### NTD调控结合亲和力

- SAUR17 NTD：增强PP2C-D1结合
- SAUR50 NTD：抑制PP2C-D1结合

## 概念扩展

### 其他潜在保护型SAUR

**推测**：SAUR19可能保护PP2C-D2/D4（Spartz et al., 2014显示SAUR19不抑制PP2C-D2/D4）

### SAUR家族功能多样性

- 抑制型：多数SAUR
- 保护型：SAUR17（本文发现）
- 空间特异型：SAUR57（凸面表达）

## 相关文献

1. Wang et al. (2020) The Plant Cell - 发现竞争机制
2. Spartz et al. (2014) PNAS - SAUR-PP2C-D经典机制
3. Sun et al. (2016) Plant Physiology - SAUR50功能

## Wiki链接

- [[SAUR17]] - 保护型SAUR
- [[SAUR50]] - 抑制型SAUR
- [[PP2C-D1]] - 调控靶点
- [[Apical Hook Development]] - 功能背景

## 相关条目

- [[SAUR17]]
- [[Apical Hook Development]]
- [[SAUR50]]
- [[PP2C-D1]]

