---
title: RDM15
aliases: [RNA-Directed DNA Methylation 15, AT4G31880]
created: 2026-05-02
tags: [entity, RdDM, histone-reader, Tudor-domain]
source: 2021-A-histone-H3K4me1-specific-binding-protein-NatComms
doi: 10.1038/s41467-021-23637-4
inlinks: 27
---

# RDM15

## 基本信息
- **基因ID**：AT4G31880
- **蛋白结构**：N端ARM重复（蛋白互作）+ C端Tudor结构域（组蛋白读取器）
- **分子量**：约100 kDa（872个氨基酸）
- **定位**：细胞核

## 分子功能

### 1. 组蛋白读取器
Tudor结构域特异性识别H3K4me1：
- **结合亲和力**：Kd = 1.47 μM（ITC测定）
- **特异性**：
  - H3K4me1: Kd = 1.47 μM（强结合）
  - H3K4me2: Kd = 30.9 μM（弱结合）
  - H3K4me3: Kd = 66.2 μM（极弱结合）
  - H3K4me0: 无结合
- **识别机制**：
  - 芳香笼（Trp616、Tyr623、Tyr641）容纳甲基基团
  - 氢键网络（Asp643、Asp645）与单甲基铵的两个质子形成氢键
  - RXKme1 motif识别：H3R2和H3K4me1形成"钳形"构象

### 2. RdDM组分
参与RNA导向的DNA甲基化：
- **与Pol V互作**：通过NRPE3B亚基
- **影响下游siRNA积累**：Pol V-dependent siRNA
- **影响Pol V转录活性**：IGN25/IGN27转录水平

## 生物学功能

### 转录基因沉默
- 维持RdDM靶位点的沉默状态
- 影响转座子和重复序列的沉默

### DNA甲基化
- 影响1354个RdDM靶位点的甲基化水平
- 主要影响CHH甲基化（RdDM特征）
- 94%的靶位点与nrpd1重叠

### siRNA积累
- 影响2808个siRNA簇的积累
- 主要影响Pol V-dependent下游siRNA
- 不影响Pol IV-only上游siRNA

## 表型特征

### rdm15突变体
- **ros1背景**：恢复pRD29A-LUC沉默
- **靶位点沉默释放**：AtGP1、MEA-ISR等
- **ROS1表达**：降低
- **DNA甲基化**：CG/CHG/CHH水平降低
- **siRNA**：下游siRNA减少

### 突变体等位基因
- **rdm15-1**：ros1-1背景，遗传筛选获得
- **rdm15-2**：Salk_013481，Col-0背景
- **rdm15-3**：Salk_024055，Col-0背景

## 审稿人关注点

### 1. H3K4me1结合与功能的因果关系
**问题**：H3K4me1结合是否真的对RDM15功能必需？
**验证**：四突变体（W616A/Y623A/D643A/D645A）无法回补rdm15表型
**结论**：H3K4me1结合对RDM15功能必需

### 2. 在RdDM通路中的具体作用
**问题**：RDM15如何影响Pol V功能？
**验证**：IGN25/IGN27转录水平降低，证明影响Pol V转录活性
**未解**：是否影响Pol V在染色质上的招募？

### 3. 特异性识别机制
**问题**：如何区分RdDM靶位点vs基因区的H3K4me1？
**未解**：文章未完全解决，需要进一步研究

## 关键实验方法

### 遗传学
- **ros1抑制子筛选**：鉴定rdm15-1
- **回补实验**：验证基因功能

### 基因组学
- **WGBS**：全基因组甲基化测序
- **siRNA-seq**：小RNA测序
- **ChIP-seq**：RDM15基因组定位

### 生化
- **IP-MS**：鉴定蛋白互作（NRPE3B）
- **ITC**：定量结合亲和力
- **肽阵列**：筛选组蛋白修饰特异性

### 结构生物学
- **X-ray晶体学**：1.7Å分辨率RDM15-H3K4me1复合物结构

## 关键文献

### 本文
- Niu et al. (2021) Nat Commun 12:3367 [10.1038/s41467-021-23637-4]

### 对比文献
- L3MBTL1: Min et al. (2007) Nature — 物理形状选择机制
- SDG8 CW domain: Hopp et al. (2020) Nat Commun — 物理形状选择机制
- SHH1: Law et al. (2013) Cell — H3K9me2读取器，Pol IV招募
- SUVH2/SUVH9: Johnson et al. (2014) PNAS — 甲基化DNA读取器，Pol V招募

## 未解决问题

1. **H3K4me1在RdDM靶位点的来源**：谁负责在转座子区域沉积H3K4me1？
2. **特异性识别**：RDM15如何区分RdDM靶位点vs基因区的H3K4me1？
3. **Pol V招募机制**：RDM15是否直接影响Pol V在染色质上的结合？
4. **其他功能**：RDM15在基因区的H3K4me1位点有什么功能？

## 交叉引用
- [[H3K4me1]]
- [[RdDM-pathway]]（RdDM通路）
- [[Tudor-domain]]（Tudor结构域）
- [[NRPE3B]]
- [[Chemical-Feature-Selection]]（化学特征选择机制）
- [[RdDM-Targeting-Mechanisms]]（RdDM靶向机制）


## 🔗 相关条目

**减数分裂调控:**

**交叉互换:**
- [[Crossover]]
- [[HEI10]]
- [[meiotic-crossover]]


---

## 相关链接

- [[rdm15-mutant]]

- [[Tudor-domain]]

- [[RdDM-Targeting-Mechanisms]]

- [[RdDM-pathway]]

- [[Physical-Shape-Selection]]

- [[Histone-Reader]]

- [[H3K4me1]]

- [[Chemical-Feature-Selection]]

## 相关条目
- [[WUS]]
