inlinks: 17

# Min-axis Concept

**定义**：细胞最短维度，定义为能够完全包围细胞的最小矩形的宽度。

## 原文定义

**Trozzi et al. (2026) 第391-398行**：

> "To quantify this, we introduced the minimum axis (min-axis), deﬁned as the shortest dimension of the cell, measured by the width of the smallest rectangle that fully encloses it (Fig. 3A). This measure better reﬂects the aspect of cell size relevant to mechanical stress; long, thin cells have low min-axis values, while cells that are large in both length and width exhibit higher min-axis values, which are expected to be positively correlated with lobeyness."

**关键要点**：
- min-axis = 细胞最短维度
- 计算方法：最小包围矩形的宽度
- 反映与机械应力相关的细胞尺寸
- 细长细胞：低min-axis值
- 双向大细胞：高min-axis值
- 预期与叶瓣度正相关

## 计算方法

### 原文算法（第1516-1523行）

> "For a 2D contour, the min-axis is the axis along which the contour has minimum width. To accelerate computations, we use the convex hull of the contour, which substantially reduces the complexity of the contour without affecting its width with respect to a given axis. To ﬁnd the min-axis, we densely sample axis orientations between 0 and 2π, and project the convex hull onto each axis to determine the contour's width. Once the min-axis has been identiﬁed, we set its length to be equal to the contour's width along this axis."

**步骤**：
1. **计算凸包**：减少轮廓复杂度，不影响宽度
2. **密集采样轴方向**：0到2π
3. **投影凸包到每个轴**：确定轮廓宽度
4. **找到最小宽度**：对应min-axis方向
5. **设置min-axis长度**：等于最小宽度

### 计算效率

**优化**：
- 使用凸包而非原始轮廓
- 大幅减少计算复杂度
- 保持宽度准确性

## 为何优于细胞面积

### 原文解释（第1327-1334行）

> "Unlike cell area, the min-axis accounts for the smallest dimension of the cell by measuring the width of the minimum bounding rectangle (Fig. 3A). This approach allows for a more accurate representation of cell size in the context of lobing, as elongated cells with large areas but small LECs are not expected to form lobes. The min-axis parameter distinguishes between long, thin cells (low min-axis values) and cells that are large in both dimensions (high min-axis values)."

**对比**：

| 指标 | 细长细胞 | 双向大细胞 | 预测叶瓣 |
|------|----------|------------|----------|
| 细胞面积 | 大 | 大 | 不准确 |
| min-axis | 小 | 大 | 准确 |

**例子**：
- 细长细胞：面积大，min-axis小，LEC小，**不需要叶瓣**
- 拼图细胞：面积大，min-axis大，LEC大，**需要叶瓣**

## 与叶瓣度的相关性

### 原文数据（第414-418行）

> "Our analysis of Arabidopsis revealed a stronger correlation between min-axis and lobeyness than between cell area and lobeyness (Fig. 3B–G), consistent with the idea that combined min-axis and lobeyness better reﬂect mechanical constraints and stress-mitigation strategies."

**拟南芥数据**（Figure 3F,G）：
- 面积 vs 叶瓣度：Corr = 0.64
- min-axis vs 叶瓣度：**相关性更强**（未给出具体值）

**解释**：
- min-axis更好反映机械约束
- 更好预测叶瓣形成
- 支持机械应力假说

### 跨物种验证（第734行附近）

**数据**：
- 327物种分析
- 72%物种（235/327）min-axis与叶瓣度正相关（r ≥ 0.3）
- 高相关性物种：
  - 烟草（Nicotiana tabacum）：Corr = 0.96
  - 雪茄花（Cuphea ignea）：Corr = 0.90
  - 牵牛花（Ipomoea tricolor）：Corr = 0.91

## 生物学意义

### 与机械应力的关系

**逻辑链**：
```
min-axis大 → 细胞双向大 → LEC大 → 机械应力高 → 需要叶瓣
min-axis小 → 细胞细长 → LEC小 → 机械应力低 → 不需要叶瓣
```

### 与LEC的关系

**原文（第834-835行）**：

> "Using the min-axis as a proxy for cell width, we found that LEC diameter increases more slowly than the min-axis"

**数据**：
- 87%物种LEC增长慢于min-axis
- 支持叶瓣限制LEC假说

## 应用

### 细胞形状分析

**替代指标**：
- 传统：使用细胞面积
- 建议：使用min-axis

**优势**：
- 更准确反映机械约束
- 更好预测叶瓣度
- 区分细长细胞和拼图细胞

### 跨物种比较

**标准化**：
- 不同物种细胞大小差异大
- min-axis提供可比指标
- 结合95th percentile评估能力

## 局限性

### 不适用情况

**原文（第799行附近）**：

> "The min-axis does not capture this case well, as substantial variability comes from branching rather than an increase in lobes, as the cells are all highly lobed."

**例子**：
- 高度分支细胞（如蕨类）
- 所有细胞都高叶瓣度
- 变异性来自分支而非叶瓣增加

**解决**：
- 采样从分裂细胞到成熟细胞的梯度
- 考虑其他指标（如分支度）

## 相关概念

- [[LEC-mechanical-stress]] - LEC与机械应力
- [[Lobeyness-metric]] - 叶瓣度指标
- [[Mechanical-stress-hypothesis]] - 机械应力假说

## 相关条目

### 同集群条目
- [[Growth-history-recording]] — 生长历史记录
- [[LEC-mechanical-stress]] — LEC与机械应力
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
  - 第391-398行：min-axis定义
  - 第414-418行：min-axis与叶瓣度相关性
  - 第1327-1334行：min-axis优势
  - 第1516-1523行：min-axis计算方法
  - 第834-835行：min-axis与LEC关系

### 相关研究

- Sapala et al. (2018) eLife. Why plants make puzzle cells, and how their shape emerges.
- Vőfély et al. (2019) New Phytol. Of puzzles and pavements: a quantitative exploration of leaf epidermal cell shape.

## 数据来源

本文所有引用均来自Trozzi et al. (2026)原文，具体行号标注如下：

- Min-axis定义：第391-398行
- 与叶瓣度相关性：第414-418行
- 优势说明：第1327-1334行
- 计算方法：第1516-1523行
- 与LEC关系：第834-835行

---

**创建日期**: 2026-05-19
