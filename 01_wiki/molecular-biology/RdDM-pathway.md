inlinks: 32

# RdDM Pathway（RNA-directed DNA Methylation）

## 定义

RNA-directed DNA methylation（RdDM）是植物特有的de novo DNA甲基化通路，通过小RNA（siRNA）指导DNA甲基转移酶在特定基因组位点进行DNA甲基化，主要参与转座子沉默、基因组稳定性维持和基因印记。

## 发现历史

- **2000年**: 首次发现病毒siRNA可指导DNA甲基化（Wassenegger et al.）
- **2006年**: 鉴定Pol IV和Pol V参与RdDM（Herr et al., Onodera et al.）
- **2009年**: 完整RdDM通路组分鉴定（多个实验室）
- **2016年**: AGO4-DNA互作证据（Lahmy et al.）
- **2023年**: Pol V TEC结构解析（Zhang et al.，本文）

## 通路组分

### 核心组分

| 组分 | 功能 | AGI编号 |
|------|------|---------|
| Pol IV | siRNA前体转录 | NRPD1, NRPD2等 |
| RDR2 | RNA依赖的RNA聚合酶 | AT4G11130 |
| DCL3 | Dicer-like蛋白，切割siRNA | AT3G43920 |
| AGO4 | Argonaute蛋白，结合siRNA | AT2G27040 |
| Pol V | 支架RNA转录 | NRPE1, NRPE2等 |
| KTF1 | Pol V延伸因子 | AT1G07090 |
| DRM2 | DNA甲基转移酶 | AT5G15380 |

### 辅助因子

| 因子 | 功能 |
|------|------|
| DDR复合体（DMS3/DRD1/RDM1） | Pol V转录起始 |
| SUVH2/9 | 甲基化DNA结合，招募DDR |
| IDN2 | 双链RNA结合 |
| DMS11 | IDN2互作因子 |

## 通路机制

### 两阶段模型

```
阶段1：siRNA产生
Pol IV → 转录siRNA前体 → RDR2 → 双链RNA → DCL3 → 24-nt siRNA → AGO4装载

阶段2：DNA甲基化
Pol V → 转录支架RNA → KTF1延伸 → AGO4招募（通过GW重复）
      → siRNA-支架RNA配对 → DRM2招募 → DNA甲基化
```

### 关键分子事件

**siRNA产生**:
1. Pol IV转录单链RNA
2. RDR2合成互补链形成双链RNA
3. DCL3切割产生24-nt siRNA双链体
4. AGO4装载siRNA（保留引导链）

**DNA甲基化**:
1. Pol V在靶位点转录支架RNA
2. KTF1协助延伸，GW重复指向新生RNA
3. AGO4-siRNA与支架RNA配对
4. DRM2被招募至靶位点
5. DRM2催化CG、CHG、CHH甲基化

## 分子机制细节

### Pol V转录延伸机制（基于2023年结构）

**结构特征**:
- 开放clamp构象 → 慢延伸速率
- 短trigger loop → 低催化活性
- KTF1-KOW5位于RNA出口通道

**功能意义**:
- 慢延伸为AGO4招募创造时间窗口
- 高保真度确保siRNA-支架RNA精确配对
- 频繁暂停协调转录与甲基化

### AGO4招募机制

**GW重复作为AGO hook**:
- KTF1 C端：44个GW/WG基序
- NRPE1 C端：17个GW/WG基序
- 两者功能冗余

**AGO4酶促反应**（Wang et al. 2023）:
1. siRNA双链体装载
2. 过客链消除
3. 靶RNA切割
4. 切割产物保留

### DRM2招募与激活

**未解问题**:
- DRM2如何被招募至Pol V复合体？
- AGO4如何激活DRM2？
- 甲基化如何精确发生在靶位点？

## 生物学功能

### 转座子沉默

- RdDM主要靶点是转座子和DNA重复序列
- 甲基化抑制转座子转录和转座
- 维持基因组稳定性

### 基因印记

- RdDM参与内胚乳印记基因调控
- 父方表达基因（PEG）和母方表达基因（MEG）
- 印记缺陷导致种子发育异常

### 其他功能

- 免疫响应（病原菌防御）
- 管状分子分化
- 有性发育
- 非生物胁迫响应

## 研究争议

### Pol V转录起始机制

**未解问题**: DDR复合体如何帮助Pol V解旋基因组DNA？

**假说**:
- DRD1（染色质重塑因子）解旋DNA
- DMS3桥接Pol V与染色质
- RDM1结合甲基化DNA

### 支架RNA功能

**争议**: 支架RNA是否仅作为AGO4招募平台？

**新发现**:
- Pol V广泛转录监视基因组（Böhmdorfer et al. 2022）
- 支架RNA可能有其他功能

### AGO4-siRNA配对机制

**未解问题**: AGO4-siRNA如何精确识别Pol V转录本？

**假说**:
- 序列互补配对
- 染色质环境辅助
- 其他因子协助

## 关键文献

1. **Wassenegger et al. (2000)**: RdDM首次发现
2. **Herr et al. (2005), Onodera et al. (2005)**: Pol IV/V鉴定
3. **Wierzbicki et al. (2009)**: Pol V支架RNA功能
4. **Lahmy et al. (2016) Genes Dev**: GW重复作为AGO hook
5. **Wang et al. (2023) Genes Dev**: AGO4酶促反应机制
6. **Zhang et al. (2023) Nat Comms**: Pol V TEC结构（本文）

## 知识网络

- [[RNA-polymerase-V]] - RdDM核心聚合酶
- [[KTF1]] - Pol V延伸因子
- [[AGO4]] - siRNA效应子
- [[DNA-methylation]] - RdDM的表观遗传修饰
- [[Transposon-silencing]] - RdDM的主要功能

---

**创建时间**: 2026-05-11
**来源论文**: Paper-13（Zhang et al. 2023 Nat Comms）


---

## 相关链接

- [[Heterochromatin-Formation]] — Heterochromatin-Formation相关概念

## 相关条目

- [[Heterochromatin-Formation]]
- [[Transposon-silencing]]
- [[AGO4]]
- [[DNA-methylation]]
- [[KTF1]]

