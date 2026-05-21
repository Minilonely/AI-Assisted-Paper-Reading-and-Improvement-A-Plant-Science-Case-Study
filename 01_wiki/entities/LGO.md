inlinks: 4

# LGO (LOSS OF GIANT CELLS FROM ORGANS)

**基因信息**：
- 基因ID：AT3G10525
- 别名：SIAMESE RELATED1 (SMR1)
- 蛋白家族：细胞周期蛋白依赖性激酶抑制剂（CKI）
- 功能：核内复制调控

## 发现历史

- **2010年**：Roeder等发现lgo突变体缺失巨大细胞
- **2012年**：Roeder等证明LGO调控萼片核内复制
- **2016年**：Schwarz和Roeder揭示LGO剂量效应
- **2018年**：Robinson等利用LGO剂量系列研究补偿机制

## 蛋白特征

### 结构域
- **SIM结构域**：细胞周期蛋白结合
- **CKI结构域**：CDK抑制

### 功能机制
- 结合CDK-cyclin复合物
- 抑制CDK活性
- 促进进入核内周期

## 突变体表型

### lgo缺失突变体
- 巨大细胞缺失
- 核内复制减少（8C以上细胞极少）
- 细胞变小
- 细胞数量增加

### LGO过表达
- 巨大细胞增多
- 核内复制增加
- 细胞变大
- 细胞数量减少

## 关键实验：基因剂量系列（Robinson et al. 2018）

### 实验设计

通过操纵LGO基因剂量，创建连续的核内复制梯度：

| 基因型 | LGO剂量 | 核内复制水平 |
|--------|---------|--------------|
| sim-1 lgo-2 | 0 | 极低 |
| lgo-2 | 1 | 低 |
| lgo-2/WT | 2 | 中低 |
| WT | 2 | 中 |
| LGO OX/WT | 3 | 高 |
| LGO OX | 4 | 极高 |

### 关键发现

**现象1：细胞大小与LGO剂量正相关**
- LGO剂量越高，细胞越大
- 平均细胞面积从~100 μm²增至~450 μm²

**现象2：器官大小恒定**
- 尽管细胞大小变化4.5倍
- 萼片面积基本不变（1.38-1.48 mm²）

**现象3：细胞数量补偿**
- 细胞变大，数量减少
- LGO OX比WT少770个细胞
- sim-1 lgo-2比WT多270个细胞

## 概念模型

### 基因组拷贝数假说

Robinson et al. (2018) 提出：

```
核内复制不改变总基因组拷贝数
仅改变包装方式：
  4个2C细胞 = 2个4C细胞 = 1个8C细胞
→ 器官大小由总基因组拷贝数决定
```

### 证据
- 核内复制改变细胞大小，不改变器官大小
- WGM改变总基因组拷贝数，改变器官大小

## 遗传调控

### 上游调控
- **ATML1**：转录激活LGO
- ATML1剂量依赖性调控核内复制

### 下游效应
- 抑制CDK活性
- 促进进入核内周期
- 终止有丝分裂

## 与SIM的关系

### SIM (SIAMESE)
- LGO的最近缘同源基因
- 主要调控毛状体核内复制
- 功能部分冗余

### sim-1 lgo-2双突变体
- 核内复制几乎完全缺失
- 细胞最小
- 细胞数量最多

## 研究方法

### 流式细胞术
- PI染色
- 定量倍性分布
- 计算8C-64C细胞比例

### 细胞分割
- PI染色细胞壁
- MATLAB模块分割
- 测量细胞面积

### 统计分析
- 每个基因型4个萼片
- 共17658个细胞

## 研究意义

### 揭示补偿机制

LGO剂量系列是研究补偿机制的理想系统：
- 基因剂量连续变化
- 细胞大小连续变化
- 器官大小恒定

### 支持基因组拷贝数假说

证明器官大小不由细胞大小或数量决定，而由总基因组拷贝数决定。

## 未解问题

1. **LGO如何被激活？**
   - ATML1是已知上游，但完整通路不明
   - 是否有其他调控因子？

2. **为何某些细胞进入核内复制？**
   - 细胞命运决定机制？
   - 空间位置效应？

3. **LGO是否参与倍性感知？**
   - LGO表达是否受倍性调控？
   - 是否参与细胞大小设定？

## 相关条目

### 跨集群连接
- [[Endoreduplication-compensation]] — 内复制补偿（LGO/SMR1是CDK抑制剂，调控内复制）
- [[Compensation-mechanism]] — 补偿机制
- [[Genome-copy-number-hypothesis]] — 基因组拷贝数假说
- [[Karyoplasmic-ratio]] — 核质比（巨细胞形成与KR）
- [[Ploidy-sensing-mechanism]] — 倍性感知机制

## 参考文献

- Roeder, A. H., et al. (2010). Variability in the control of cell division underlies sepal epidermal patterning in Arabidopsis thaliana.
- Roeder, A. H., et al. (2012). Cell cycle regulates cell type in the Arabidopsis sepal.
- Schwarz, E. M., & Roeder, A. H. (2016). Transcriptional control of the Arabidopsis sepal.
- Robinson, D. O., et al. (2018). Ploidy and Size at Multiple Scales in the Arabidopsis Sepal. Plant Cell, 30(10), 2308-2329.
