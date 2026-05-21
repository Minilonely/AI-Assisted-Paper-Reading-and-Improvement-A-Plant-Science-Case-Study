inlinks: 14

# Spring Model for Puzzle Cells

**定义**：基于质量-弹簧系统的计算模型，用于模拟拼图细胞形态发生。

## 模型框架

**基础**：
- 完全阻尼质量-弹簧模型
- C++实现
- MorphoDynamX平台

## 关键组件

### 点质量和弹簧

**细胞表示**：
- 点质量（顶点）
- 线性弹簧连接

### 细胞内连接

**代表微管取向**：
- 引导纤维素沉积
- 受几何约束
- 在允许位置形成

## 生长模拟

**方法**：
- 固定外边界顶点
- 逐步向外移动
- 找到内顶点平衡位置

**生长序列**：
- 均匀生长：恒定速率
- 非均匀生长：变速率

## 关键发现

**生长序列效应**：
- 各向同性→各向异性：纵向叶瓣
- 各向异性→各向同性：横向叶瓣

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
- [[Cross-species-conservation]] — 跨物种保守性
- [[MorphoGraphX]] — 形态测量软件
- [[95th-percentile-metric]] — 第95百分位数指标
- [[puzzle-cell-formation]] — 拼图细胞形成
- [[mechanical-adaptation-puzzle-cells]] — 机械适应

## 参考文献

- Sapala et al. (2018) eLife.
- Trozzi et al. (2026) EMBO reports.

---

**创建日期**: 2026-05-19
