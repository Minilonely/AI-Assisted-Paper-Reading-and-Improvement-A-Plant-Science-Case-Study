inlinks: 16

# 95th Percentile Metric for Puzzle Cell Capacity

**定义**：使用细胞叶瓣度的第95百分位数作为物种形成拼图细胞能力的指标，而非平均值。

## 提出

**Trozzi et al. (2026)** 在跨物种分析中提出此指标，用于区分"有能力形成"和"实际形成"。

## 为何使用95th Percentile？

### 问题：平均值不反映能力

**困境**：
- 某些物种"有能力"但"不形成"
- 平均叶瓣度低
- 错误分类为"无能力"

**例子**：
- Tilia cordata：叶片无叶瓣，苞片有叶瓣
- 平均值：低（叶片主导）
- 能力：有（苞片证明）

### 解决方案：95th Percentile

**原理**：
- 代表能力上限
- 捕获"最佳情况"
- 减少对异常值敏感

**优势**：
- 区分能力vs表型
- 更准确反映潜能
- 跨物种可比

## 计算

### 方法

**步骤**：
1. 收集物种所有细胞叶瓣度
2. 排序
3. 取第95百分位数

**公式**：
```
95th percentile = 叶瓣度排序后的第 0.95 × N 个值
```

其中N为细胞总数。

### 示例

**物种A**：
- 细胞数：100
- 叶瓣度范围：1.0-1.5
- 95th percentile：1.45

**物种B**：
- 细胞数：100
- 叶瓣度范围：1.0-2.5
- 95th percentile：2.3

**解释**：
- 物种B能力更高
- 虽然平均值可能相近

## 应用

### 跨物种比较

**数据**（Figure 7B,C）：
- 327物种
- 95th percentile范围：1.0-2.6
- 代表细胞轮廓展示

**阈值**：
- 1.1：显著叶瓣开始出现
- 1.0-1.1：弱叶瓣
- >1.1：明显叶瓣

### 能力分类

**高能力物种**（95th percentile > 1.5）：
- Adiantum hispidulum（2.5）
- Phanerophlebia（2.0）
- Alstroemeria aurea（1.5）

**低能力物种**（95th percentile ~1.0）：
- Widdringtonia nodiflora（1.0）
- Carludovica palmata（1.05）

### 突变体分析

**数据**（Figure 5S）：
- Col-0：95th percentile ~1.35
- CA-ROP2：95th percentile ~1.05
- any1：95th percentile ~1.08
- ctr1：95th percentile ~1.10

**解释**：
- 突变体能力降低
- 95th percentile敏感检测

## 统计考虑

### Bootstrap标准误

**方法**：
- 10,000次Bootstrap重采样
- 计算95th percentile分布
- 估计标准误

**优势**：
- 无需假设分布
- 稳健估计
- 提供置信区间

### 与其他指标比较

| 指标 | 优势 | 劣势 |
|------|------|------|
| 平均值 | 简单 | 不反映能力 |
| 中位数 | 稳健 | 不反映上限 |
| 最大值 | 反映上限 | 对异常值敏感 |
| **95th percentile** | 反映能力，稳健 | 需要足够样本量 |

## 局限

### 样本量要求

**问题**：
- 小样本量（<20）不可靠
- 需要足够细胞数

**解决**：
- 至少50个细胞
- 理想>100个细胞

### 采样偏差

**问题**：
- 采样位置影响
- 发育阶段影响
- 器官类型影响

**解决**：
- 标准化采样方案
- 多器官、多阶段采样
- 报告采样细节

### 异常值

**问题**：
- 分割错误
- 追踪错误
- 真实极端值

**解决**：
- 质量控制
- 手动检查极端值
- 使用99th percentile作为补充

## 相关概念

### 其他百分位数

**90th percentile**：
- 更保守
- 对异常值更不敏感
- 可能低估能力

**99th percentile**：
- 更激进
- 接近最大值
- 对异常值更敏感

### 替代指标

**最大值**：
- 完全反映上限
- 但对异常值极敏感

**上四分位数（75th percentile）**：
- 介于中位数和95th percentile
- 更保守

## 应用案例

### 案例1：Vőfély et al. (2019)数据重新分析

**原结论**：
- 许多物种"无拼图细胞"
- 平均叶瓣度低

**重新分析**（Trozzi et al. 2026）：
- 95th percentile分析
- 大多数物种有能力
- 修正原结论

### 案例2：环境可塑性

**问题**：
- 同一物种不同环境
- 如何比较能力？

**方法**：
- 比较不同环境95th percentile
- 取最高值作为能力指标

### 案例3：器官特异性

**问题**：
- 同一物种不同器官
- 如何评估能力？

**方法**：
- 比较不同器官95th percentile
- 取最高值作为能力指标

## 相关条目

### 同集群条目
- [[Growth-history-recording]] — 生长历史记录
- [[Min-axis-concept]] — 细胞最短轴概念
- [[LEC-mechanical-stress]] — LEC与机械应力
- [[Anisotropic-isotropic-transition]] — 各向异性-各向同性转换
- [[Developmental-plasticity]] — 发育可塑性
- [[Microtubule-cellulose-feedback]] — 微管-纤维素反馈
- [[Mechanical-stress-hypothesis]] — 机械应力假说
- [[Lobeyness-metric]] — 叶瓣度指标
- [[Spring-model-puzzle-cells]] — 弹簧模型
- [[Cross-species-conservation]] — 跨物种保守性
- [[MorphoGraphX]] — 形态测量软件
- [[puzzle-cell-formation]] — 拼图细胞形成
- [[mechanical-adaptation-puzzle-cells]] — 机械适应

## 参考文献

### 核心文献

- **Trozzi et al. (2026)** EMBO reports. DOI: 10.1038/s44319-026-00755-y. Growth history leaves a geometric trace in puzzle cells.

### 统计方法

- Efron & Tibshirani (1993) An Introduction to the Bootstrap.
- Wilcox (2011) Introduction to Robust Estimation and Hypothesis Testing.

### 相关研究

- Vőfély et al. (2019) New Phytol. Of puzzles and pavements: a quantitative exploration of leaf epidermal cell shape.
- Sapala et al. (2018) eLife. Why plants make puzzle cells, and how their shape emerges.

---

**创建日期**: 2026-05-19
