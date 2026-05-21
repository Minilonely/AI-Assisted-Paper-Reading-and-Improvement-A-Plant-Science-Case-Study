inlinks: 16

# LEC (Largest Empty Circle) and Mechanical Stress

**定义**：LEC（Largest Empty Circle，最大空圆）是能够完全放入细胞轮廓内的最大圆的直径，作为膨压驱动机械应力的代理指标。

## 原文定义

**Trozzi et al. (2026) 第81-92行**：

> "stress and can be approximated by the largest empty circle (LEC), deﬁned as the largest circle that ﬁts within a cell outline. Although the LEC is computed from 2D outlines, 3D ﬁnite element modeling showed that it provides a good proxy for turgor-induced stress by capturing the maximal unsupported span of the outer periclinal wall while integrating surface curvature and 3D shape effects (Sapala et al, 2018)."

**关键要点**：
- LEC = 细胞轮廓内最大圆的直径
- 从2D轮廓计算
- 3D有限元模型验证：LEC是膨压应力的良好代理
- 捕获外切向壁的最大无支撑跨度
- 整合表面曲率和3D形状效应

## 生物学意义

### 与机械应力的关系

**原文（第108-110行）**：

> "Lobes decrease the LEC, reduce mechanical stress, and help maintain tissue integrity under tension"

**机制**：
```
膨压 → 壁应力 → 破裂风险
  ↓
LEC（最大无支撑跨度）
  ↓
叶瓣减少LEC → 降低应力 → 维持完整性
```

### 与细胞形状的关系

**原文（第384-390行）**：

> "Elongated cells can maintain a small LEC through aspect ratio alone, whereas cells that expand in two directions would otherwise generate larger stress-prone regions unless lobes form. Consistent with this, cells that expand in two directions reduce the LEC by developing lobes, whereas highly elongated, anisotropically growing cells can enlarge while maintaining small LECs and are therefore not expected to develop lobes."

**两种策略**：

| 细胞类型 | LEC维持方式 | 是否需要叶瓣 |
|----------|-------------|--------------|
| 细长细胞 | 长宽比维持小LEC | 不需要 |
| 双向扩张细胞 | 叶瓣降低LEC | 需要 |

## 定量验证

### LEC面积增长分析

**原文（第823-835行）**：

> "Consequently, large cells are expected to exhibit a smaller increase in LEC area for the same increase in cell area. To test this prediction, we plotted LEC area versus cell area and ﬁt a quadratic constrained to pass through the origin (Appendix Fig. S12A). If our hypothesis holds, the relationship should be concave downward (α < 0), indicating that LEC area increases more slowly than cell area. We observed this pattern (Appendix Fig. S12B,C)."

**方法**：
- 绘制LEC面积 vs 细胞面积
- 二次函数拟合（过原点）
- 检验α < 0（凹向下）

**预测**：
- α < 0：LEC增长慢于细胞面积
- 支持叶瓣限制LEC假说

### 跨物种统计

**原文（第836-841行）**：

> "Overall, 87% of species (286 of 327) exhibited negative α values (Appendix Fig. S13). An exact binomial test rejects the null expectation that positive and negative α values are equally frequent (two-sided p = 2.32 × 10−46). Negative α values are consistent with LEC increasing more slowly than cell width."

**数据**：
- 物种总数：327
- 负α值物种：286（87%）
- 统计检验：精确二项检验
- p值：2.32 × 10⁻⁴⁶

**结论**：
- LEC直径增长慢于min-axis
- 支持叶瓣降低LEC假说
- 跨物种保守

## 计算方法

### 从2D轮廓计算LEC

**原文（第81-92行）**：

> "the LEC is computed from 2D outlines"

**步骤**：
1. 提取细胞2D轮廓
2. 计算轮廓内最大内切圆
3. LEC直径 = 最大内切圆直径

### 3D验证

**原文引用Sapala et al. (2018)**：

> "3D ﬁnite element modeling showed that it provides a good proxy for turgor-induced stress by capturing the maximal unsupported span of the outer periclinal wall while integrating surface curvature and 3D shape effects"

**适用条件**：
- 器官尺度曲率小（如叶片）
- 细胞尺度曲率大（叶瓣和颈部）
- 2D LEC仍是稳健的代理指标

## 应用

### 预测叶瓣形成

**原理**：
- 细胞LEC超过阈值 → 形成叶瓣
- 不同物种阈值不同
- 同一物种不同条件下阈值不同

### 评估应力水平

**方法**：
- 从细胞轮廓计算LEC
- LEC作为应力代理
- 无需直接测量应力

## 局限性

### 2D简化

**原文承认（第81-92行）**：

> "Although the LEC is computed from 2D outlines..."

**局限**：
- 未完全反映3D应力分布
- 细胞壁厚度变异未考虑
- 相邻细胞约束未考虑

**缓解**：
- 有限元分析支持LEC作为代理
- 适用于相对平坦器官（叶片）

### 未考虑因素

**细胞壁材料属性**：
- 壁厚度
- 壁组成（纤维素、半纤维素、果胶）
- 材料各向异性

**相邻细胞**：
- 细胞-细胞机械耦合
- 组织尺度应力分布

## 相关概念

- [[Min-axis-concept]] - 最小轴概念
- [[Mechanical-stress-hypothesis]] - 机械应力假说
- [[Lobeyness-metric]] - 叶瓣度指标

## 相关条目

### 同集群条目
- [[Growth-history-recording]] — 生长历史记录
- [[Min-axis-concept]] — 细胞最短轴概念
- [[Anisotropic-isotropic-transition]] — 各向异性-各向同性转换
- [[Developmental-plasticity]] — 发育可塑性
- [[Microtubule-cellulose-feedback]] — 微管-纤维素反馈
- [[Mechanical-stress-hypothesis]] — 机械应力假说
- [[Lobeyness-metric]] — 叶瓣度指标
- [[Spring-model-puzzle-cells]] — 弹簧模型
- [[Cross-species-conservation]] — 跨物种保守性
- [[MorphoGraphX]] — 形态测量软件
- [[95th-percentile-metric]] — 第95百分位数指标
- [[puzzle-cell-formation]] — 拼图细胞形成
- [[mechanical-adaptation-puzzle-cells]] — 机械适应

## 参考文献

### 核心文献（原文引用）

- **Trozzi et al. (2026)** EMBO reports. DOI: 10.1038/s44319-026-00755-y. Growth history leaves a geometric trace in puzzle cells.
  - 第81-92行：LEC定义
  - 第108-110行：LEC功能
  - 第384-390行：LEC与叶瓣关系
  - 第823-841行：LEC定量验证

- **Sapala et al. (2018)** eLife 7:e32794. Why plants make puzzle cells, and how their shape emerges.
  - 3D有限元模型验证LEC作为应力代理

### 相关文献（原文引用）

- Bidhendi et al. (2019) Cell Rep. Mechanical stress initiates and sustains the morphogenesis of wavy leaf epidermal cells.
- Bidhendi & Geitmann (2019) J Exp Bot. Methods to quantify primary plant cell wall mechanics.
- Bidhendi et al. (2023) Nat Commun. Cell geometry regulates tissue fracture.
- Majda et al. (2017) Dev Cell. Mechanochemical polarization of contiguous cell walls shapes plant pavement cells.

## 数据来源

本文所有引用均来自Trozzi et al. (2026)原文，具体行号标注如下：

- LEC定义：第81-92行
- LEC功能：第108-110行
- LEC与叶瓣关系：第384-390行
- LEC定量验证：第823-841行
- 跨物种统计：第836-841行

---

**创建日期**: 2026-05-19
