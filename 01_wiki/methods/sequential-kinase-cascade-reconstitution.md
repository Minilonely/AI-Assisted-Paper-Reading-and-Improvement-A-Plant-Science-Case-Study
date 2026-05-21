---
title: Sequential Kinase Cascade Reconstitution Method (顺序激酶级联重建法)
aliases: [sequential kinase assay, 激酶级联分析]
created: 2026-05-14
tags: [method, biochemistry, phosphorylation, kinase]
source: 2026-science-raf-kinase
doi: 10.1126/science.adx9533
inlinks: 1
---

# Sequential Kinase Cascade Reconstitution Method (顺序激酶级联重建法)

## 基本定义

**定义**: 通过分步预孵育和激酶去除来确定多组分激酶级联中磷酸化顺序的体外生化方法。

## 操作流程

以C5-Raf→C7-Raf→AHA1为例：

**实验A**（验证C5→C7→AHA1）:
1. 将C5-Raf + C7-Raf + ATP预孵育（Step 1）
2. 移除C5-Raf（如通过His-tag pull-down或抗体）
3. 加入AHA1底物 + ATP（Step 2）
4. 检测AHA1磷酸化 → 有信号 ✓

**实验B**（验证C7不能→C5→AHA1）:
1. 将C5-Raf + C7-Raf + ATP预孵育（Step 1）
2. 移除C7-Raf
3. 加入AHA1底物 + ATP（Step 2）
4. 检测AHA1磷酸化 → 无信号（只有A1+3有信号，说明C5不能直接磷酸化AHA1）

**激酶dead对照**：
- C5-Raf(K234N) + C7-Raf(WT) + AHA1 → 无信号（C5不能磷酸化C7）
- C5-Raf(WT) + C7-Raf(D253A) + AHA1 → 有信号（C5仍能磷酸化C7dead，但C7dead不能继续磷酸化AHA1）
- 关键：C5磷酸化C7dead→C7dead无法作用于AHA1→证明C7才是直接激酶

## 注意事项
- 需要每个激酶的kinase-dead突变体
- 移除步骤的效率直接影响结论可靠性
- 标签选择需考虑不影响激酶活性

## 交叉引用
- [[C5-C7-Raf-heterocomplex|C5-C7 Raf异源复合体]]
- [[methods/phosphomimetic-rescue|磷酸模拟回补实验]]

## 参考文献
1. Takase et al. (2026) Science 392:6799. DOI: 10.1126/science.adx9533

## 相关条目

- [[C5-C7-Raf-heterocomplex]]
- [[methods/phosphomimetic-rescue]]

