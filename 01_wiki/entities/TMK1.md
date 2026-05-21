---
title: TMK1
aliases: [Transmembrane Kinase 1, 跨膜激酶1]
created: 2026-05-19
tags: [entity, receptor-kinase, auxin-signaling]
source: 2019-Nature-TMK1-Auxin-Hook
doi: 10.1038/s41586-019-1069-7
inlinks: 3
---

# TMK1（Transmembrane Kinase 1）

## 基本信息

| 项目 | 内容 |
|------|------|
| 全称 | Transmembrane Kinase 1 |
| 基因ID | AT1G33910 |
| 类型 | 受体激酶（Receptor-like Kinase, RLK） |
| 结构 | 胞外域 + 跨膜域 + 胞内激酶域（C-terminus） |
| 分子量 | 全长 ~100 kDa，切割片段 ~50 kDa |

## 分子机制

### Auxin受体功能
- **响应浓度**：高浓度Auxin（>1 μM）
- **激活方式**：Auxin诱导TMK1切割
- **切割位点**：aa 511处
- **切割产物**：C-terminus（aa 511-942）释放并入核

### 信号转导
1. **Auxin诱导切割** → C-terminus释放
2. **C-terminus入核** → 磷酸化IAA32/34
3. **IAA32/34稳定** → 抑制ARF转录因子
4. **生长抑制** → 差异生长调控

### 激酶活性
- **激酶域**：C-terminus含有激酶活性
- **底物**：IAA32、IAA34（非经典Aux/IAA）
- **磷酸化效应**：稳定IAA32/34蛋白

## 在本研究中的发现

### 核心发现
TMK1是**细胞表面Auxin受体**，通过**非降解通路**调控顶端弯钩差异生长。

### 关键证据
1. **突变体表型**：`tmk1-1/2/3`弯钩维持缺陷，凹面生长抑制释放
2. **切割特异性**：仅在弯钩维持期（45 h）凹面发生切割
3. **Auxin剂量依赖**：外源Auxin浓度越高，切割越强
4. **外源Auxin无效**：不能拯救`tmk1`表型（证明在信号下游）

### 批判性思考

#### 未解问题
1. **切割机制**：切割酶是谁？切割如何被Auxin调控？
2. **浓度阈值**：TMK1激活的精确阈值是多少？
3. **时空特异性**：为何仅在维持期切割？形成期和开放期如何调控？

#### 需要验证的假设
- 切割酶是否为Metacaspase或Separase？
- TMK1是否在其他差异生长过程（向重力性、向光性）中发挥作用？

## 遗传学证据

### 突变体表型
- **tmk1-1/2/3**：弯钩维持缺陷，凹面生长抑制释放
- **外源Auxin**：无法拯救表型
- **互补实验**：`gTMK1-FLAG`可恢复表型

### 家族成员
- **TMK2**：也能结合IAA32/34，但不在弯钩表达
- **TMK3/4**：不结合IAA32/34，弯钩中无功能

## 表达模式

| 组织/时期 | 表达/定位 |
|-----------|-----------|
| 弯钩维持期凹面 | 胞质+核内（切割后） |
| 弯钩形成期 | 仅膜上 |
| 弯钩开放期 | 仅膜上 |
| 根尖 | 有表达 |

## 交叉引用

### 相关实体
- [[IAA32-34]] — TMK1的底物和效应子
- [[ARF-family]] — 被IAA32/34抑制的转录因子
- [[PINs]] — 生长素外流载体
- [[EIN3]] — 乙烯信号转录因子（弯钩调控）

### 相关概念
- [[差异生长]] — TMK1调控的发育过程
- [[Auxin浓度依赖性响应]] — TMK1的核心机制
- [[Apical-Hook-Development]] — 顶端弯钩发育
- [[Auxin-Gradient]] — 生长素梯度

### 相关论文
- Dai et al. (2013) Plant Cell 25:3843-3855 — 首次报道TMK1参与Auxin信号
- Cao et al. (2019) Nature 568:240-247 — 本论文

## 参考文献

1. Dai et al. (2013) The transmembrane kinase TMK1 mediates auxin signaling and regulates morphogenesis in Arabidopsis. Plant Cell 25:3843-3855
2. Cao et al. (2019) TMK1-mediated auxin signalling regulates differential growth of the apical hook. Nature 568:240-247

## 相关条目

- [[差异生长]]
- [[Auxin浓度依赖性响应]]
- [[Auxin-Gradient]]
- [[ARF-family]]
- [[IAA32-34]]

