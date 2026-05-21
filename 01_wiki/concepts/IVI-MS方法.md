inlinks: 6

# IVI-MS方法

## 基本信息

| 属性 | 内容 |
|------|------|
| 全称 | In Vivo Immunoprecipitation-Mass Spectrometry |
| 中文 | 体内免疫沉淀-质谱 |
| 用途 | 鉴定体内蛋白质相互作用 |
| 关键技术 | 甲醛交联 + 免疫沉淀 + 质谱鉴定 |

## 方法流程

### 标准流程
```
1. 甲醛交联（1%甲醛）
2. 甘氨酸淬灭（0.125 M）
3. 核分离（HONDA缓冲液）
4. 核裂解（SDS裂解液）
5. 免疫沉淀（GFP-Trap beads）
6. 洗涤
7. 交联逆转（90°C, 30 min）
8. SDS-PAGE分离
9. 胶内酶切
10. LC-MS/MS分析
```

### 关键参数

#### 交联参数
- 甲醛浓度：1%
- 交联时间：根据实验优化
- 淬灭：0.125 M甘氨酸

#### 核分离缓冲液（HONDA）
- 20 mM Hepes KOH pH 7.4
- 10 mM MgCl2
- 440 mM sucrose
- 1.25% Ficoll
- 2.5% Dextran T40
- 0.5% Triton X-100
- 5 mM DTT
- 5 mM PMSF
- 1% Protease Inhibitor Cocktail

#### 质谱参数
- 仪器：LTQ Orbitrap Velos Pro
- 软件：MaxQuant 1.6.0.16
- 定量：Label-free quantification (LFQ)
- FDR：0.01（蛋白和肽段）

## 数据分析

### 软件工具
- MaxQuant：原始数据处理
- Perseus：统计分析和可视化

### 统计阈值
- FDR：1-5%（推荐）
- S0（曲线弯曲度）：1-2
- 显著性：双曲线阈值

### 火山图展示
- X轴：log2(LFQ ratio)
- Y轴：-log10(p-value)
- 阈值曲线：双曲线

## 审稿关注点

### 常见问题
1. FDR阈值选择
2. 交联效率验证
3. 非特异性结合对照
4. 生物学重复数量

### 应对策略
1. 提供多种FDR阈值结果
2. 说明交联条件优化
3. 使用WT作为阴性对照
4. 至少3次生物学重复

## 优势与局限

### 优势
- 捕获体内真实相互作用
- 减少提取过程中的人工互作
- 可检测弱相互作用

### 局限
- 交联可能影响抗体识别
- 难以区分直接和间接相互作用
- 可能存在RNA/DNA介导的间接互作

## 应用案例

### HIZ1/HIZ2鉴定
- 使用GFP-HAKAI作为诱饵
- 鉴定到HIZ1和HIZ2
- FDR阈值验证（1%, 5%, 10%）

### 注意事项
- 需要验证相互作用特异性
- 配合CoIP等独立方法验证
- 考虑遗传学验证

## 相关方法

- ：非交联免疫沉淀
- ：亲和纯化-质谱
- ：邻近标记技术

## 参考文献

1. PMID: 待补充（本研究）
2. Elife（方法原始文献）


## 🔗 相关条目

**实验技术:**
- [[atac-seq]]
- [[chip-seq]]

**相关概念:**
- [[Chromatin-Accessibility-Regulation]]


---

## 相关链接

- [[chip-seq]]

## 相关条目

- [[Chromatin-Accessibility-Regulation]]
- [[atac-seq]]
- [[chip-seq]]

---

**创建日期**: 2026-05-21
