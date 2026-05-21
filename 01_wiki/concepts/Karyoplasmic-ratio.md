inlinks: 19

# Karyoplasmic Ratio (KR)

**定义**：核体积与细胞面积（或细胞质体积）的比值，反映核与细胞大小的比例关系。

## 历史背景

- **1945年**：Fankhauser首次报道核与细胞大小维持恒定比例
- **1972年**：Bennett在核型理论中提及KR概念
- **2006年**：Jovtchev等在拟南芥中定量验证KR恒定
- **2018年**：Robinson等首次报道八倍体KR降低

## 计算方法

```
KR = 核体积（μm³）/ 细胞面积（μm²）
```

**注意**：
- 对于高度液泡化的植物细胞，细胞面积比细胞体积更能反映细胞质体积
- Melaragno等（1993）提出细胞质体积是关键参数

## 拟南芥萼片铺板细胞KR值

| 倍性 | 平均KR | 标准误 | 来源 |
|------|--------|--------|------|
| 2C   | 4.00   | 0.04   | Robinson et al. 2018 |
| 4C   | 3.98   | 0.04   | Robinson et al. 2018 |
| 8C   | 3.51   | 0.08   | Robinson et al. 2018 |
| crwn1 (2C) | 8.72 | 0.15 | Robinson et al. 2018 |

## 关键发现

### 1. KR在二倍体和四倍体中恒定

二倍体和四倍体萼片铺板细胞的KR几乎相同（~4.0），暗示核与细胞同步增长。

### 2. 八倍体KR显著降低

八倍体KR降至3.51，表明：
- 核增长快于细胞增长，或
- 细胞大小接近上限

### 3. crwn1突变体KR翻倍

crwn1突变体核体积减少50%，但细胞大小不变，KR从4.0增至8.7。这证明：
- **核大小不决定细胞大小**
- **KR可以被遗传调控**

## 理论意义

### 挑战核骨架理论

核骨架理论（Cavalier-Smith 2005）预测：
- 核大小决定细胞大小
- KR应保持恒定

crwn1数据挑战这一理论：
- 核大小减少，细胞大小不变
- KR可变，非固定

### 支持倍性直接作用假说

Robinson等（2018）提出：
- 倍性直接决定细胞大小
- 核大小与细胞大小的相关性是共同上游（倍性）的结果
- 非因果关系

## 研究方法

### MorphoGraphX双分割流程

1. **核分割**：
   - 使用H2B-GFP/TFP标记
   - 3D分割（1:1:1分辨率）
   - 计算体积

2. **细胞分割**：
   - 使用质膜标记（mCitrine-RCI2A）
   - 2D分割（曲面投影）
   - 计算面积

3. **配对**：
   - 手动配对核与细胞
   - 计算KR

## 相关条目

### 同集群条目
- [[Compensation-mechanism]] — 补偿机制（核心概念）
- [[Endoreduplication-compensation]] — 内复制补偿
- [[Octoploid-KR-anomaly]] — 八倍体KR异常
- [[Genome-copy-number-hypothesis]] — 基因组拷贝数假说
- [[Cell-type-specific-scaling]] — 细胞类型特异性缩放
- [[Transcriptome-scaling]] — 转录组缩放
- [[Ploidy-sensing-mechanism]] — 倍性感知机制
- [[ERCC-spike-in]] — ERCC外源对照
- [[DOF5.8]] — DOF5.8转录因子

### 跨集群连接
- [[CRWN1]] — 核骨架蛋白（核大小/KR调控核心）
- [[MorphoGraphX]] — 形态测量软件（核/细胞体积测量）

## 参考文献

- Fankhauser, G. (1945). The effects of changes in chromosome number on amphibian development.
- Bennett, M. D. (1972). Nuclear DNA content and minimum generation time in herbaceous plants.
- Jovtchev, G., et al. (2006). Nuclear DNA content and nuclear and cell volume are positively correlated in Arabidopsis thaliana.
- Robinson, D. O., et al. (2018). Ploidy and Size at Multiple Scales in the Arabidopsis Sepal. Plant Cell, 30(10), 2308-2329.

---

**创建日期**: 2026-05-19
