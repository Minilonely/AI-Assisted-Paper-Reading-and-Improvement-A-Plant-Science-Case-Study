inlinks: [[BCL7A]] [[BRM]] [[SWI-SNF-complex]] [[chromatin-remodeling]] [[MIR156]]

# BCL7B

## 定义

**BCL7B**（BCL-domain homolog 2, BDH2）是拟南芥SWI/SNF染色质重塑复合物的亚基，专门调控染色质重塑活性而不影响复合物组装和基因组定位。

## 基本信息

| 属性 | 值 |
|------|-----|
| 基因位点 | AT5G55210 |
| 蛋白长度 | 168个氨基酸 |
| 分子量 | ~19 kDa |
| 结构域 | BCL结构域 |
| 同源蛋白 | 哺乳动物BCL7A/B/C N端区域 |

## 功能

### 1. SWI/SNF复合物亚基

- **pan-SWI/SNF亚基**：存在于BAS、SAS、MAS三种亚复合物中
- **活性调控**：调控染色质重塑活性
- **偏好性**：更倾向于与BRM ATPase互作

### 2. 染色质重塑活性调控

BCL7B是首次被鉴定的"染色质重塑活性调控亚基"：

| 功能类型 | 是否参与 | 证据 |
|----------|----------|------|
| 复合物组装 | 否 | bcl7a bcl7b中BAS复合物正常组装 |
| 基因组定位 | 否 | bcl7a bcl7b中BRM定位正常 |
| 重塑活性 | 是 | bcl7a bcl7b中染色质可及性下降 |

### 3. 幼年期调控

通过调控MIR156A/C的染色质可及性维持植物幼年期。

## 与BCL7A的功能差异

| 特征 | BCL7A | BCL7B |
|------|-------|-------|
| 蛋白长度 | 238 aa | 168 aa |
| ATPase偏好 | SYD | BRM |
| 单突变表型 | 无明显 | 轻微早熟成年 |
| 肽段数（IP-MS） | - | 更高 |

### 互作偏好性

| ATPase | BCL7A肽段数 | BCL7B肽段数 |
|--------|-------------|-------------|
| BRM | 低 | 高 |
| SYD | 高 | 中 |
| MINU1 | 中 | 低 |

**意义**：
- BCL7A偏好调控SAS复合物
- BCL7B偏好调控BAS复合物

## 互作网络

### 与ATPase的互作

| ATPase | 互作强度 | BRM依赖性 |
|--------|----------|-----------|
| BRM | 高 | - |
| SYD | 中 | 不依赖BRM |
| MINU1 | 低 | 不依赖BRM |
| MINU2 | 低 | 不依赖BRM |

### 与SWI3亚基的互作

| 亚基 | 互作强度 | BRM依赖性 |
|------|----------|-----------|
| SWI3D | 高 | 不依赖BRM |
| SWI3A | 中 | 不依赖BRM |
| SWI3C | 中 | 依赖BRM |

### 与BAS亚基的互作

| 亚基 | 互作 | BRM依赖性 |
|------|------|-----------|
| BRIP2 | 是 | 依赖BRM |
| BRD1/2/13 | 是 | 依赖BRM |
| SWP73B | 是 | 部分依赖BRM |
| ARP4/7 | 是 | 部分依赖BRM |

## 突变体表型

### 单突变体（bcl7b）

- 轻微早熟成年表型
- 背毛提前产生（第9.4片叶）
- miR156轻微下降

### 双突变体（bcl7a bcl7b）

| 表型 | 描述 |
|------|------|
| 叶片形态 | 长宽比增加，成年型特征 |
| 背毛产生 | 提前（第7.1片叶 vs WT第11.2片叶） |
| miR156水平 | 显著下降 |
| SPL表达 | 上调 |
| 染色质可及性 | 全基因组下降 |

**功能冗余**：BCL7A和BCL7B功能冗余，但BCL7B作用更强。

## 表达模式

- **表达范围**：广泛表达
- **发育阶段**：整个生命周期
- **组织特异性**：无明显组织特异性

## 进化保守性

### 植物同源蛋白

- 拟南芥：BCL7A（BDH1）、BCL7B（BDH2）
- 其他植物：广泛存在BCL结构域蛋白

### 动物同源蛋白

- 人类：BCL7A、BCL7B、BCL7C
- 功能：SWI/SNF复合物亚基
- 临床相关性：在弥漫性大B细胞淋巴瘤中频繁突变

## 研究历史

| 时间 | 发现 | 参考文献 |
|------|------|----------|
| 2022 | 鉴定为拟南芥SWI/SNF亚基，命名为BDH2 | Hernández-García et al., Commun Biol |
| 2024 | 证明调控染色质重塑活性 | Lei et al., Nat Commun (Paper-37) |

## 命名争议

- **本文命名**：BCL7B
- **Hernández-García等人命名**：BDH2（BCL-domain homolog 2）
- **关系**：同一蛋白

## 相关条目

- [[BCL7A]]：功能冗余的同源蛋白
- [[BRM]]：BAS复合物催化核心
- [[SWI-SNF-complex]]：染色质重塑复合物
- [[MIR156]]：幼年期调控因子
- [[chromatin-remodeling]]：染色质重塑

## 参考文献

1. Lei Y, et al. (2024) BCL7A and BCL7B potentiate SWI/SNF-complex-mediated chromatin accessibility. Nature Communications 15:935.
2. Hernández-García J, et al. (2022) Comprehensive identification of SWI/SNF complex subunits underpins deep eukaryotic ancestry. Communications Biology 5:549.
