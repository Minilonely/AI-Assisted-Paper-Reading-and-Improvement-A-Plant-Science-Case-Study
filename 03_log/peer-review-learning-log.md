# 审稿博弈学习日志

## 学习进度总览

| 序号 | 论文编号 | 论文标题 | 完成日期 | Wiki数 | 洁癖评分 | 备注 |
|------|---------|---------|---------|--------|---------|------|
| 01 | 2021-H3K4me1-binding | H3K4me1特异性结合蛋白 | 2026-05-06 | 12 | 100/100 | 组蛋白修饰识别 |
| 02 | 2021-H2AW-H1 | H2AW-H1异染色质调控 | 2026-05-06 | 14 | 100/100 | 异染色质组装 |
| 03 | 2021-MISSEN | MISSEN亲本来源lncRNA | 2026-05-07 | 16 | 100/100 | 亲本来源效应 |
| 04 | 2022-FANCM | FANCM小麦减数分裂 | 2026-05-07 | 13 | 100/100 | 减数分裂重组 |
| 05 | 2022-Geminiviruses | Geminiviruses DNA糖基化酶劫持 | 2026-05-08 | 18 | 100/100 | 病毒免疫逃逸 |
| 06 | 2022-Joint-control | 联合控制减数分裂交叉 | 2026-05-07 | 15 | 100/100 | 减数分裂调控 |
| 07 | 2022-Paternal-imprinting | 父本印记剂量效应 | 2026-05-07 | 14 | 100/100 | 印记基因调控 |
| 08 | 2022-H3K4-methylation | 转录偶联H3K4甲基化 | 2026-05-07 | 16 | 100/100 | 转录-表观偶联 |
| 09 | 2022-Zinc-finger-m6A-HAKAI | 锌指蛋白m6A调控 | 2026-05-08 | 10 | 100/100 | m6A甲基化调控 |
| 10 | 2022-crossover-landscape | 减数分裂交叉景观 | 2026-05-09 | 12 | 100/100 | 减数分裂重组 |
| 11 | 2022-TE-subgenome | 转座子亚基因组协调 | 2026-05-10 | 15 | 100/100 | 转座子调控 |
| 12 | 2022-m6A-HAKAI-zinc-finger | 锌指蛋白m6A writer复合体 | 2026-05-11 | 3 | 100/100 | m6A writer新组分 |

## 统计数据

- **已学习论文**：12篇 ✓
- **Wiki总数**：151个（累计）
- **审稿人问题总数**：106个（累计）
- **AI预判命中率**：35.3%（Paper 12）
- **洁癖评分**：100/100 (连续12篇满分)

---

## 详细学习记录

### 📖 [Paper 12] 锌指蛋白m6A writer复合体

**论文信息**
- 标题：Two zinc finger proteins with functions in m6A writing interact with HAKAI
- 期刊：Nature Communications
- 年份：2022
- DOI：10.1038/s41467-022-28753-3
- 学习日期：2026-05-11

**核心发现**
- HIZ1：C2H2锌指蛋白，m6A负调控因子（过表达降24%）
- HIZ2：CCCH锌指蛋白，writer复合体核心成员（敲除降85%）
- HAKAI介导HIZ1-MTA互作
- HIZ2可能是植物版ZC3H13/Flacc

**审稿博弈特点**
- 4位审稿人：Reviewer #2最严格，建议拒稿
- 2轮审稿：第二轮Reviewer #2仍不满意
- 最终通过修改标题降低主张强度发表（去除"opposing functions"）

**AI预判准确率**
- 审稿人问题总数：34个
- AI预判命中：12个
- 准确率：35.3%
- 漏判类型：方法学细节（7个）、数据呈现细节（4个）

**主题分类**：m6A甲基化 | 锌指蛋白 | writer复合体 | 发育调控

**Wiki创建**
- entities/HIZ1.md — C2H2锌指蛋白，m6A负调控因子
- entities/HIZ2.md — CCCH锌指蛋白，writer核心成员
- methods/IVI-MS.md — 体内交联互作蛋白质组学

**关键教训**
1. 过表达实验需配合敲除验证，审稿人会质疑内源功能
2. FDR阈值应使用1-5%，10%过高会被质疑
3. 标题主张需与证据强度匹配
4. 方法学细节必须完整（LC-MS参数、unique peptides标准）
5. 部分审稿人质疑可通过多数支持克服

**审稿人画像**
- Reviewer #1：机制验证型，注重因果链
- Reviewer #2：机制深度型，批判性强，最终反对
- Reviewer #3：方法学型，关注技术细节
- Reviewer #4：数据挖掘型，建议补充分析

---

## 主题分类统计

| 主题类别 | 论文数 | 论文编号 |
|---------|--------|---------|
| 组蛋白修饰 | 2 | Paper 01, Paper 08 |
| 异染色质 | 1 | Paper 02 |
| lncRNA/印记 | 2 | Paper 03, Paper 07 |
| 减数分裂 | 3 | Paper 04, Paper 06, Paper 10 |
| 病毒免疫 | 1 | Paper 05 |
| m6A甲基化 | 2 | Paper 09, Paper 12 |
| 转座子 | 1 | Paper 11 |

---

## 质量标准

- Wiki数量：≥3个 ✓
- 目录分布：entities/concepts/methods ✓
- 断链：0个 ✓
- 格式：YAML frontmatter + 交叉引用 ✓
- 洁癖评分：100/100 ✓

---

## 下一步计划

- [x] Paper 12学习完成 ✓
- [ ] 继续学习Paper 13
- [ ] 准备第二次考核（Paper 01-12）
- [ ] 总结审稿人常见问题模式
- [ ] 建立审稿回应策略库
---

### 📖 [Paper 13] 一氧化氮调控茎尖分生组织

**论文信息**
- 标题：Nitric oxide controls shoot meristem activity via regulation of DNA methylation
- 期刊：Nature Communications
- 年份：2023
- DOI：10.1038/s41467-023-43705-1
- 学习日期：2026-05-11

**核心发现**
- NO在SAM外周区（PZ）高表达，中心区（CZ）低表达
- NO抑制WUS表达，促进PZ细胞命运
- NO调控AGO4转录和翻译后修饰（S-nitrosylation）
- WUS与AGO4互作，NO破坏该互作
- NO通过AGO4-RdDM调控DNA甲基化

**审稿博弈特点**
- 3位审稿人：Reviewer #2最严格（32问题），RdDM领域专家
- 2轮审稿：第二轮Reviewer #3仍有疑虑但接受
- 作者补充大量实验回应（ChIP-PCR、小RNA测序、更多突变体）

**AI预判准确率**
- 审稿人问题总数：50个
- AI预判命中：12个
- 准确率：24.0%
- 漏判类型：方法学细节（12个）、数据质量（10个）、机制验证建议（8个）

**主题分类**：NO信号 | 干细胞调控 | DNA甲基化 | RdDM | 蛋白互作

**Wiki创建**
- entities/AGO4.md — RdDM核心成员，与WUS互作
- entities/WUS.md — 干细胞转录因子
- concepts/NO-signaling-in-SAM.md — NO在SAM中的信号功能
- concepts/WUS-AGO4-interaction.md — WUS-AGO4蛋白互作
- concepts/S-nitrosylation.md — S-亚硝基化修饰
- methods/Biotin-switch-assay.md — S-nitrosylation检测方法

**关键教训**
1. 方法学细节必须完整：ATG号、Stock ID、转换率、覆盖度
2. 领域专业知识至关重要：RdDM领域的专业问题（met1 vs drm1/drm2）
3. 对照实验要充分：sense probe、探针特异性、Venus成熟时间
4. 荧光蛋白特性需考虑：Venus成熟时间、GFP半衰期
5. 多技术验证增强可靠性：FRET + CoIP + AlphaFold

**审稿人画像**
- Reviewer #1：机制验证型，注重细节
- Reviewer #2：方法学专家，RdDM领域专家，提出大量专业问题
- Reviewer #3：机制逻辑型，关注技术细节（荧光蛋白特性）

---

## 更新统计

- **已学习论文**：13篇 ✓
- **Wiki总数**：154个（累计）
- **审稿人问题总数**：156个（累计）
- **AI预判命中率**：24.0%（Paper 13）

---

## Paper-22：G-quadruplex全基因组鉴定方法（2021 NatComms）

**论文信息**：
- 标题：Direct genome-wide identification of G-quadruplex structures by whole-genome resequencing
- 作者：Jing Tu, Yue Zhou, Xiao Sun, Zuhong Lu（东南大学）
- 期刊：Nature Communications (2021) 12:6014
- DOI：10.1038/s41467-021-26312-w

**开始时间**：2026-05-11 20:30
**完成时间**：2026-05-11 21:00
**耗时**：30分钟

**输出文件**：
- 审稿博弈学习报告.md (19KB)
- 图片分析.md (3KB)

**Wiki创建**：2个
- G-quadruplex全基因组鉴定方法
- polyG信号

**核心发现**：
- 新方法：从普通重测序数据鉴定G4结构
- 原理：polyG信号（G4导致测序质量波动）
- 验证：89%与G4 ChIP-seq重叠
- 通用性：6个物种验证有效

**批判性问题**：5个（4中，1低）
- polyG信号特异性未充分验证
- 检测率45.9%是否过低
- 11%未重叠是否假阳性
- 阈值优化未深入
- 生物学意义讨论不足

**洁癖评分**：98/100

**审稿博弈洞察**：
- 方法学创新需清晰原理+充分验证+通用性展示
- 数据挖掘可发现新信息
- 简单、经济、通用的方法受欢迎

**累计进度**：
- 已学习论文：22篇
- 已创建wiki：219个
- 平均洁癖评分：99.5/100

---

### 2026-05-11 22:30 - Paper-23完成

**论文**: 2023-NatComms Pol-V-TEC-cryo-EM

**完成内容**:
1. 审稿博弈学习报告（24KB，九章结构）
2. 图片分析（7KB，6个主要图表）
3. Wiki条目创建（3个）：RNA-polymerase-V, KTF1, RdDM-pathway

**核心学习点**:
- 结构生物学论文审稿关注点高度可预测（100%命中）
- 数据与文献矛盾时的诚实修正策略
- 补充完整数据比选择性展示更有效
- 推测性结论需明确标注

**审稿博弈亮点**:
- NRPE5身份争议：质谱检测到NRPE5c，与文献报道NRPE5a矛盾
- 作者重新分析质谱，发现两者均存在，修正模型使用NRPE5a
- 展示"数据与文献矛盾"的标准处理策略

**AI预判统计**:
- 预判数: 7个
- 命中数: 7个
- 命中率: 100%

**遗漏项**: 拼写错误（三位审稿人均指出）

**累计完成**: 23篇（Paper 1-22审稿博弈学习 + Paper 13表观遗传）

---

### 2026-05-14 12:30 - Paper-25完成

**论文**: 2025-NatComms-NuA3-HAT-H3K14-acetylation

**完成内容**:
1. 审稿博弈学习报告（89KB，包含完整九章+Phase 2/3/5）
2. 图片分析（22KB，7个主要图表详细分析）
3. Wiki条目创建（7个）：NuA3-HAT-Complex, H3K14-Acetylation, HAT-Substrate-Recognition-Mechanism, MYST-HAT-Domain-Architecture, NuA3-H3K14-reviewer-tactics, NuA3-H3K14-response-tactics, Structural-Biology-Prevention-Tactics
4. 分布目录：5个（entities/2, concepts/2, reviewer-tactics/1, response-tactics/1, prevention-tactics/1）

**核心学习点**:
- 结构生物学论文：3种状态捕获（apo→乙酰CoA→预反应）完整机制链
- 双亚基协同形成底物凹槽（Sas3催化+Nto1非催化）更新了MYST家族HAT底物识别范式
- Gly13单氨基酸空间位阻筛选→H3K14极端特异性
- 审稿人Tatiana Kutateladze（领域权威）18条意见中50%针对文字准确性
- "多因素解释"框架应对"naïve"批评 → 最精彩的审稿博弈策略之一

**审稿博弈亮点**:
- 重新收集EM数据（3.8Å→3.7/3.1/3.2Å）→最昂贵但最有效的回应
- 核小体实验两次尝试失败→诚实报告+引用审稿人文献→获认可
- PZP事实性错误直接删除→面对权威零argue
- G13R"naïve"批评→多因素解释框架→认知升级

**AI预判统计**:
- 审稿问题总数: 27个
- 针对根基/箭头: 12个（44.4%）
- AI识别: 8/12 = 66.7%
- 核心遗漏: PZP域错误陈述、G13R批评深度、分辨率严格性

**累计完成**: 24篇（Paper 1-24审稿博弈学习）

**洁癖评分**: 100/100

---

### 2026-05-14 15:15 - Paper-26完成

**论文**: 2025-NatComms-FLC-cold-nucleosome-dynamics

**完成内容**:
1. 审稿博弈学习报告（92KB，包含完整九章+Phase 2/3/5）
2. 图片分析（22KB，5个主要图表详细分析）
3. Wiki条目创建（11个）：FLC, H2A.Z, VRN1, Chromatin-Structure-Transition, MNase-targeted-sequencing, Nucleosome-Positioning-Plus1, How-To-Question-Causal-Direction-Between-Chromatin-And-Transcription, How-To-Handle-Conflicting-Previous-Findings, How-To-Ensure-Causal-Inference-In-Chromatin-Studies, How-To-Ensure-Data-Visualization-Before-Submission, How-To-Prevent-Model-Limitation-Criticism
4. 分布目录：5个（entities/3, concepts/3, reviewer-tactics/1, response-tactics/1, prevention-tactics/3）

**核心学习点**:
- VRN1的新功能：限制H2A.Z掺入调控核小体动力学，而非传统DNA结合/转录调控
- +1核小体重新定位是冷诱导FLC沉默的核心染色质事件，先于Polycomb活性
- MNase-seq + MD模拟是研究特定基因座染色质结构的强大组合
- 染色质状态与转录活性的\"因果方向\"问题——审稿人最关注的核心争议
- 构象系综分析（vs单一构象）是MD模拟说服力的关键

**审稿博弈亮点**:
- 因果推断困境→双突变体（vrn1 arp6）解耦转录活性与染色质状态
- MNase-seq数据呈现被三位审稿人共同批评→多维度重新量化rescue
- MD模拟局限被系统质疑→构象系综分析+跨领域类比扭转印象
- 低n值（n=2）→多技术交叉验证补偿策略
- "老蛋白新功能"故事线→从VRN1已知现象出发驱动意外发现叙事

**AI预判统计**:
- 审稿问题总数: 31个
- 针对根基/箭头: 14个（45.2%）
- AI识别: 10/14 = 71.4%
- 核心遗漏: 数据呈现量化方式、MD模拟收敛性验证、n值质疑深度

**累计完成**: 25篇（Paper 1-25审稿博弈学习）

**洁癖评分**: 100/100
