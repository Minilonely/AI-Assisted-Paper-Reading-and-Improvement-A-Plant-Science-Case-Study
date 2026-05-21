# Wiki全局检查和串联报告

## 执行时间
2025-05-19

## 统计汇总

| 指标 | 数量 |
|------|------|
| Wiki总数 | 339 |
| 孤立Wiki | 17个 |
| 断链数量 | 178个 |
| 已有交叉链接 | 2474对 |
| 本次新增交叉链接 | 17对 |
| 已更新入链统计 | 339个 |

## 孤立Wiki列表

以下Wiki没有任何报告或其他Wiki引用：

1. [[Chromatin-Structure-Transition]]
2. [[Cyc1B]]
3. [[FLC]]
4. [[FLC-cold-nucleosome-response-tactics]]
5. [[FLC-cold-nucleosome-reviewer-tactics]]
6. [[How-To-Request-Method-Upgrade]]
7. [[INDEX]]
8. [[MNase-targeted-sequencing]]
9. [[NuA3-H3K14-reviewer-tactics]]
10. [[Nucleosome-Positioning-Plus1]]
11. [[Response-In-Vivo-Rescue]]
12. [[Response-Method-Upgrade]]
13. [[Response-Triple-Evidence]]
14. [[VRN1]]
15. [[WAG2]]
16. [[hormone-integration-node]]
17. [[异源GRN重建系统]]

## 断链问题

检测到178个断链，涉及100个不存在的Wiki条目。主要问题：

1. **路径格式问题**: 部分链接使用了带路径的格式（如`[[cell-biology/xxx]]`），但实际Wiki名称不包含路径
2. **概念条目缺失**: 如`scRNA-seq-cell-atlas`、`bCA-b型碳酸酐酶`等概念条目尚未创建
3. **实体条目缺失**: 如`CBC`、`CBP20`、`AGO6`等实体条目缺失

## 来源追溯问题

检测到5个Wiki的source字段指向不存在的Paper目录：

- StkyC-domain: Paper-28 (目录不存在)
- Domain-Swap: Paper-28 (目录不存在)
- snmCT-seq: Paper-28 (目录不存在)
- MBD-proteins: Paper-28 (目录不存在)
- Vegetative-Nucleus: Paper-28 (目录不存在)

## 本次新增交叉链接

已为以下Wiki对建立交叉链接：

1. [[How-To-Request-Nascent-RNA-Evidence]] ↔ [[PIFs]]
2. [[Biotin-switch-assay]] ↔ [[Meiotic-crossover]]
3. [[Ks-distribution]] ↔ [[NuA3-H3K14-reviewer-tactics]]
4. [[Apical-Hook-Development]] ↔ [[βC1-virulence-factor]]
5. [[IVI-MS]] ↔ [[MYC2]]
6. [[2D-3D-growth-transition]] ↔ [[Response-Triple-Evidence-Strategy]]
7. [[H3K4甲基化调控机制]] ↔ [[HLS1]]
8. [[EIN3]] ↔ [[GLMM-model-design-specification]]
9. [[supplementary-experiments-strategy]] ↔ [[如何质疑统计模型]]
10. [[RDM15]] ↔ [[WUS]]
11. [[HAT-Substrate-Recognition-Mechanism]] ↔ [[如何设计减数分裂研究]]
12. [[ChIP-seq实验设计规范]] ↔ [[Domain-Swap]]
13. [[DME-DNA-glycosylase]] ↔ [[GLMM-model-design-specification]]
14. [[Response-Method-Upgrade]] ↔ [[method-controls-verification]]
15. [[Chromatin-Structure-Transition]] ↔ [[如何预防抗体特异性问题]]
16. [[H3K4-methylation]] ↔ [[RDM15]]
17. [[FLC-cold-nucleosome-reviewer-tactics]] ↔ [[Response-Method-Upgrade]]

## 入链统计Top 10

| 排名 | Wiki条目 | 入链数 |
|------|----------|--------|
| 1 | [[DNA-methylation]] | 39 |
| 2 | [[HEI10]] | 36 |
| 3 | [[EIN3]] | 35 |
| 4 | [[AGO4]] | 34 |
| 5 | [[VIGS-control-checklist]] | 32 |
| 6 | [[RdDM-pathway]] | 32 |
| 7 | [[imprinting]] | 32 |
| 8 | [[Class-I-Crossover]] | 31 |
| 9 | [[H3K4me1]] | 30 |
| 10 | [[NO-signaling-in-SAM]] | 29 |

## 建议后续行动

1. **处理孤立Wiki**: 为17个孤立Wiki在相关报告中添加引用
2. **修复断链**: 创建缺失的概念/实体条目或修正链接
3. **修复来源问题**: 检查Paper-28目录或更新source字段
4. **继续串联**: 还有约4000+对建议的交叉链接待建立

---

*报告由Wiki维护机器人生成*
