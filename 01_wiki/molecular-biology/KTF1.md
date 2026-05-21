inlinks: 6

# KTF1（KOW domain-containing transcription factor 1）

## 定义

KTF1（KOW domain-containing transcription factor 1），又称SPT5L（SUPPRESSOR OF TY INSERTION 5-LIKE），是Pol V特异的转录延伸因子，参与RNA指导的DNA甲基化（RdDM）通路。

## 发现历史

- **2009年**: 独立鉴定为RdDM组分（Bies-Etheve et al., PNAS; He et al., Cell）
- **2009年**: 发现dms3/ktf1突变体中Pol V转录本水平升高（Bies-Etheve et al.）
- **2016年**: 确认GW重复作为AGO hook（Lahmy et al., Genes Dev）
- **2023年**: 解析KTF1-KOW5与Pol V互作结构（Zhang et al., Nat Comms，本文）

## 分子结构

### 结构域组成

| 结构域 | 残基位置 | 功能 |
|--------|----------|------|
| NGN | N端 | 与聚合酶clamp互作（Pol V中未观察到） |
| KOW1 | 中部 | 功能未知 |
| KOW4 | 中部 | 功能未知（实际为两个串联KOW） |
| KOW5 | 中部 | 与Pol V RNA出口通道互作 |
| C端GW重复 | C端 | AGO hook，招募AGO4 |

### 关键结构特征

**KOW5结构域**:
- 3.0 Å分辨率cryo-EM结构
- 结合Pol V RNA出口通道附近
- 与NRPE(D)2、NRPE(A/B/C/D)12互作
- Pol V特异性互作残基：K639、H644、R627等

**C端GW重复**:
- 44个GW/WG基序（762aa区域）
- 作为AGO hook招募AGO4
- 与NRPE1 C端GW重复功能冗余

## 生物学功能

### 转录延伸因子角色

**与SPT5的关系**:
- SPT5是Pol II/III通用延伸因子
- KTF1是Pol V特异延伸因子
- 两者结构相似但功能分化

**关键差异**:
- SPT5在拟南芥中缺失SQ残基 → 无法与Pol V互作
- KTF1有Pol V特异性互作残基 → 选择性结合Pol V

### AGO4招募平台

**工作模型**:
```
Pol V转录 → KTF1-KOW5位于RNA出口通道
         → KTF1 C端GW重复指向新生RNA
         → AGO4通过GW重复被招募
         → AGO4-siRNA与Pol V转录本配对
         → DRM2被招募进行DNA甲基化
```

**遗传证据**:
- ktf1突变体：DNA甲基化缺陷
- GW重复突变：AGO4招募受损
- ktf1 nrpe1双突变：GW重复功能冗余

## 结构-功能关系

### KTF1-KOW5与Pol V互作

**互作界面**（基于2023年结构）:

| KTF1残基 | Pol V残基 | 相互作用类型 |
|----------|-----------|--------------|
| K639 | S855 (NRPE(D)2) | H键（2.96 Å） |
| H644 | N853 (NRPE(D)2) | H键（3.39 Å） |
| R627 | S841 (NRPE(D)2) | H键（3.38 Å） |
| S642 | Q47 (NRPE(A/B/C/D)12) | H键（2.91 Å） |
| R615 | Q47 (NRPE(A/B/C/D)12) | H键（3.30 Å） |

**特异性决定因素**:
- KTF1有Pol V特异性残基
- SPT5缺失关键残基（拟南芥）
- 物种差异（SQ缺失仅见于Brassicaceae）

### NGN结构域缺失观察

**结构观察**: KTF1 NGN结构域在Pol V TEC结构中未观察到

**可能原因**:
- Pol V开放clamp构象 → NGN无法与coiled-coil互作
- NGN结构域柔性 → 无序
- 需要其他因子稳定

## 研究争议

### KTF1/SPT4异源二聚体

**争议**: KTF1是否与SPT4形成稳定二聚体？

**证据**:
- 共表达实验显示两者共纯化
- SEC验证显示等摩尔比例洗脱
- 但结构中未观察到SPT4

**审稿质疑**: R1-Q6-Q7要求补充直接互作证据

**作者回应**: 补充SEC实验确认二聚体

### KTF1与Pol IV互作

**争议**: KTF1-KOW5是否也能结合Pol IV？

**分析**:
- Pol IV与Pol V共享NRPD(E)2、NRPE(B/D)3、NRPE(A/B/C/D)12
- 理论上KTF1-KOW5可结合Pol IV
- 但缺乏实验证据

**审稿质疑**: R1-Q17询问Pol IV-KTF1互作可能性

**作者回应**: 无法得出明确结论，需进一步研究

### 物种特异性

**争议**: 拟南芥Pol V-KTF1界面是否在其他植物中保守？

**问题**: SPT5 SQ缺失仅见于Brassicaceae（3/14物种）

**可能情况**:
- 其他植物中SPT5可能结合Pol V
- KTF1-Pol V界面可能非保守
- 需要跨物种比较研究

## 关键文献

1. **Bies-Etheve et al. (2009) PNAS**: KTF1作为RdDM组分
2. **He et al. (2009) Cell**: KTF1作为AGO4结合蛋白
3. **Lahmy et al. (2016) Genes Dev**: GW重复作为AGO hook
4. **Zhang et al. (2023) Nat Comms**: KTF1-KOW5结构（本文）

## 知识网络

- [[RNA-polymerase-V]] - KTF1的互作聚合酶
- [[RdDM-pathway]] - KTF1参与的通路
- [[AGO4]] - KTF1招募的效应子
- [[SPT5]] - KTF1的同源蛋白

---

**创建时间**: 2026-05-11
**来源论文**: Paper-13（Zhang et al. 2023 Nat Comms）

## 相关条目

- [[RNA-polymerase-V]]
- [[RdDM-pathway]]
- [[AGO4]]
- [[SPT5]]

