inlinks: 3

# RNA Polymerase V（Pol V）

## 定义

RNA polymerase V（Pol V）是植物特有的核DNA依赖性RNA聚合酶，参与RNA指导的DNA甲基化（RdDM）通路，负责产生支架RNA（scaffold RNA）用于招募AGO4和DNA甲基化机器。

## 发现历史

- **2009年**: 首次被鉴定为植物特异RNA聚合酶（Ream et al., Mol Cell）
- **2009年**: 确认其在RdDM通路中的作用（Wierzbicki et al., Genes Dev）
- **2023年**: 首次解析Pol V转录延伸复合体结构（Zhang et al., Nat Comms，本文）

## 分子组成

### 亚基组成（拟南芥）

| 亚基 | AGI编号 | Pol II同源 | Pol IV同源 | Pol V特异性 |
|------|---------|------------|------------|-------------|
| NRPE1 | AT2G40030 | NRPB1 | NRPD1 | ✓（最大亚基） |
| NRPE(D)2 | AT3G23780 | NRPB2 | NRPD2 | 共享 |
| NRPE(B/D)3 | AT2G15430 | NRPB3 | NRPD3 | 共享 |
| NRPE(D)4 | AT4G15950 | NRPB4 | NRPD4 | 共享 |
| NRPE5 | AT3G57080 | NRPB5 | NRPD5 | ✓（拟南芥特异） |
| NRPE7 | AT4G14660 | NRPB7 | NRPD7 | ✓ |
| 其他亚基 | - | 共享 | 共享 | - |

**关键特征**:
- 12个亚基组成
- 3个Pol V特异亚基：NRPE1、NRPE5、NRPE7
- 与Pol IV共享2个亚基：NRPE(D)2、NRPE(D)4

## 结构特征

### 整体结构（基于2023年cryo-EM结构）

- **整体构象**: 与Pol II相似，但clamp和lobe向外旋转 → DNA主裂隙开放
- **活性中心**: 保留RNA延伸和DNA移位能力
- **Bridge helix**: 直构象（vs Pol IV弯曲构象）→ 更高NTP掺入效率
- **Trigger loop**: 短于Pol II → 失去NTP三磷酸接触残基 → 更低催化活性

### 关键结构基序

| 结构基序 | Pol V特征 | 功能意义 |
|----------|-----------|----------|
| Bridge helix | 直构象（Pol II-like） | 高NTP掺入效率 |
| Trigger loop | 短于Pol II | 低催化活性 |
| Rudder loop | 无序 | 可能影响RNA-DNA杂交链稳定性 |
| Lid loop | 无序 | 可能影响RNA释放 |
| Clamp | 开放构象 | 不与Pol II转录因子互作 |

## 催化活性

### 转录特征

- **RNA延伸速率**: 低于Pol II
- **转录保真度**: 高于Pol II
- **RNA延伸能力**: 弱于Pol II（短trigger loop）
- **转录暂停**: 频繁暂停（开放clamp构象）

### 功能意义

- **慢延伸速率**: 为AGO4招募创造时间窗口
- **高保真度**: 确保AGO4-siRNA与Pol V转录本精确配对
- **频繁暂停**: 协调转录与DNA甲基化

## 生物学功能

### RdDM通路中的角色

```
Pol IV → siRNA产生 → AGO4装载
                    ↓
Pol V → 支架RNA产生 → AGO4招募 → DRM2招募 → DNA甲基化
```

### 关键互作因子

| 因子 | 功能 | 互作方式 |
|------|------|----------|
| KTF1/SPT5L | 转录延伸因子 | KOW5结合RNA出口通道 |
| AGO4 | siRNA效应子 | GW重复作为AGO hook |
| DRM2 | DNA甲基转移酶 | 通过AGO4招募 |
| DDR复合体 | 转录起始因子 | 招募Pol V至靶位点 |

### 基因组靶向

- **主要靶点**: 转座子、DNA重复序列
- **次要靶点**: 基因间区
- **新发现**: 广泛转录监视基因组（Böhmdorfer et al. 2022）

## 研究争议

### NRPE5亚基身份

**争议**: 质谱检测到NRPE5c，但多个实验室报道NRPE5a为主

**解决**: 2023年结构论文重新分析质谱，发现NRPE5a和NRPE5c均存在，修正模型使用NRPE5a

### Pol V转录起始机制

**未解问题**: DDR复合体如何帮助Pol V解旋基因组DNA并起始RNA合成？

### Pol V-AGO4互作细节

**未解问题**: AGO4如何精确识别Pol V转录本？GW重复如何协调招募？

## 关键文献

1. **Ream et al. (2009) Mol Cell**: Pol V首次鉴定
2. **Wierzbicki et al. (2009) Genes Dev**: Pol V在RdDM中的作用
3. **Lahmy et al. (2016) Genes Dev**: GW重复作为AGO hook
4. **Zhang et al. (2023) Nat Comms**: Pol V TEC结构（本文）
5. **Wang et al. (2023) Genes Dev**: AGO4酶促反应机制

## 与其他聚合酶比较

| 特征 | Pol II | Pol IV | Pol V |
|------|--------|--------|-------|
| 功能 | mRNA合成 | siRNA前体合成 | 支架RNA合成 |
| 转录速率 | 快 | 慢 | 中等 |
| 保真度 | 标准 | 高 | 高 |
| 转录因子 | TFIIS等 | RDR2 | KTF1 |
| 基因组靶向 | 基因区 | 转座子 | 转座子+广泛 |

## 知识网络

- [[RdDM-pathway]] - Pol V参与的通路
- [[KTF1]] - Pol V转录延伸因子
- [[AGO4]] - Pol V招募的效应子
- [[RNA-polymerase-IV]] - 与Pol V共享亚基

---

**创建时间**: 2026-05-11
**来源论文**: Paper-13（Zhang et al. 2023 Nat Comms）

## 相关条目

- [[RdDM-pathway]]
- [[RNA-polymerase-IV]]
- [[AGO4]]
- [[KTF1]]

