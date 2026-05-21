inlinks: 21

# MorphoGraphX

**定义**：用于植物组织3D成像和细胞分割的开源软件，特别适用于曲面器官（如萼片、叶片）的定量分析。

## 软件信息

- **开发者**：Pierre Barbier de Reuille等
- **平台**：Linux, Windows, macOS
- **开源**：GPL许可证
- **网站**：https://morphographx.org/

## 核心功能

### 1. 3D曲面重建

**原理**：
- 从共聚焦z-stack重建3D曲面
- 处理曲面器官（非平面）
- 保持真实几何

**应用**：
- 萼片曲面重建
- 叶片形态分析
- 分生组织成像

### 2. 细胞分割

**流程**：
1. 信号处理（高斯模糊、边缘检测）
2. 二值化
3. 生成曲面网格
4. 自动分割
5. 手动校正

**优势**：
- 2D分割（曲面投影）
- 3D分割（核体积）
- 高通量（整个器官）

### 3. 信号量化

**功能**：
- 细胞面积测量
- 核体积测量
- 信号强度量化
- 生长速率计算

## 在Robinson et al. (2018)中的应用

### 双分割流程

**目标**：同时量化核体积和细胞面积。

**步骤**：

#### 1. 样品准备
- 表达ML1:mCitrine-RCI2A（质膜标记）
- 表达ML1:H2B-TFP（核标记）
- 共聚焦成像（1:1:1分辨率）

#### 2. 核分割（3D）
```
1. brighten darken (2.0)
2. Gaussian blur (x,y,z sigma = 0.7)
3. binarize stack (threshold 10,000)
4. hand-correct stack
5. generate marching cubes 3D mesh
6. watershed segmentation
```

#### 3. 细胞分割（2D）
```
1. Gaussian blur 2× (x,y,z sigma = 1)
2. edge detect (threshold = 8000)
3. fill holes 1 to 3×
4. generate marching cubes surface
5. delete adaxial face
6. smooth and subdivide mesh
7. project plasma membrane signal
8. smooth mesh signal
9. autosegmentation
10. hand-correct
```

#### 4. 配对
- 使用Lineage Tracking工具
- 手动配对核与细胞
- 导出数据

### 数据输出

**核数据**：
- 体积（μm³）
- 位置（x, y, z）
- 信号强度

**细胞数据**：
- 面积（μm²）
- 位置（曲面坐标）
- 邻接关系

**衍生数据**：
- KR（核体积/细胞面积）
- 细胞大小分布
- 空间模式

## 技术优势

### 1. 曲面处理

**问题**：传统2D分割假设平面组织。

**MorphoGraphX解决方案**：
- 重建3D曲面
- 在曲面上进行2D分割
- 避免投影畸变

### 2. 高通量

**能力**：
- 整个器官成像
- 数千细胞同时分析
- 避免采样偏差

### 3. 多通道整合

**功能**：
- 同时处理多个荧光通道
- 核-细胞配对
- 多参数分析

## 局限性

### 1. 手动校正需求

**问题**：自动分割不完美，需要手动校正。

**影响**：
- 耗时（每个萼片数小时）
- 主观性
- 难以完全自动化

### 2. 计算资源要求

**需求**：
- 高性能GPU
- 大内存（>16GB）
- 大存储空间

### 3. 样品质量依赖

**要求**：
- 高质量共聚焦图像
- 清晰的细胞边界
- 均匀的信号

## 相关软件

### 2D分割
- **FIJI/ImageJ**：通用图像分析
- **CellProfiler**：高通量细胞分析
- **Ilastik**：机器学习分割

### 3D分割
- **Imaris**：商业软件，功能强大
- **Bitplane**：3D可视化
- **Fiji 3D**：开源3D分析

### 植物特异性
- **MorphoGraphX**：曲面器官
- **LeafJ**：叶片分析
- **CellSeT**：细胞追踪

## 研究应用

### 发育生物学
- 细胞生长追踪
- 细胞分裂模式
- 器官形态发生

### 细胞生物学
- 核大小测量
- 细胞大小分布
- KR分析

### 遗传学
- 突变体表型分析
- 基因剂量效应
- 细胞自主性分析

## 数据分析流程

### 典型流程

```
1. 成像
   ├── 共聚焦z-stack
   └── 多通道（核、质膜）

2. 预处理
   ├── 通道分离
   └── 信号增强

3. MorphoGraphX处理
   ├── 核分割（3D）
   ├── 细胞分割（2D）
   └── 配对

4. 数据导出
   ├── CSV格式
   └── 统计分析

5. 后续分析
   ├── R/Python统计
   ├── 可视化
   └── 假设检验
```

## 引用

Robinson et al. (2018) 使用MorphoGraphX分析：
- 5318个细胞（核+细胞配对）
- 3个倍性水平
- KR计算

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
- [[95th-percentile-metric]] — 第95百分位数指标
- [[puzzle-cell-formation]] — 拼图细胞形成
- [[mechanical-adaptation-puzzle-cells]] — 机械适应

### 跨集群连接
- [[Karyoplasmic-ratio]] — 核质比（核体积测量相关）

## 参考文献

- Barbier de Reuille, P., et al. (2015). MorphoGraphX: A platform for quantifying morphogenesis in 4D.
- Robinson, D. O., et al. (2018). Ploidy and Size at Multiple Scales in the Arabidopsis Sepal. Plant Cell, 30(10), 2308-2329.
- Roeder, A. H., et al. (2010). Variability in the control of cell division underlies sepal epidermal patterning.

---

**创建日期**: 2026-05-19
