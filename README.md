# AI-Assisted Paper Reading and Improvement: A Plant Science Case Study

Addressing low literature reading efficiency, weak critical evaluation, and lack of targeted writing guidance in plant science, this project integrates open-access papers, peer reviews, and 10+ years of expert reading notes to build a multi-agent-based vertical knowledge base.

Pioneering the "Review Game Reading" paradigm, it learns full manuscript-review-response cycles to generate dynamic reviewer personas, enabling critical reading, innovation/limitation assessment, and NC-standard improvement suggestions to boost research productivity.

---

## 项目概述

本项目探索**AI辅助深度学习**的方法论，通过两个交叉进行的工作流构建结构化知识库：

1. **审稿博弈学习 (Review Game Reading)** - 从审稿意见反推写作技巧，学习审稿人如何发现问题、作者如何回应改进
2. **批判性精读 (Critical Reading)** - 提取根基数据与箭头数据，构建可验证的知识网络

## 目录结构

```
├── 00_raw/                    # 原始数据（审稿意见、论文PDF）
├── 01_wiki/                   # 知识库（359条目，100%串联）
│   ├── entities/              # 基因、蛋白、突变体
│   ├── concepts/              # 概念、机制
│   ├── tactics/               # 审稿策略、写作技巧
│   └── methodology/           # 实验方法
├── 02_index/                  # 索引与导航
├── 03_log/                    # 工作日志
├── 04_templates/              # 报告模板
├── 05_output/                 # 审稿博弈学习输出
│   └── peer-review-learning/  # 28篇学习报告（22-25KB/篇）
└── 06_critical-reading/       # 批判性精读输出
```

## 核心方法论

### 审稿博弈学习 (Review Game Reading)

**核心理念**：审稿意见是免费的写作指导

**工作流程**：
1. 收集已发表论文的审稿意见（公开的Review文件）
2. 分析审稿人关注点（创新性、数据质量、逻辑链条）
3. 学习作者回复策略（补充实验、修改表述、据理力争）
4. 提取可复用的写作技巧与审稿应对策略

**输出格式**：九章结构（22-25KB）
- 创新点分析
- 表型分析
- 根基数据（≥5个）
- 箭头数据（≥5个）
- 审稿博弈洞察
- 知识串联
- 写作手法
- 实验套路
- 总结与启示

### 批判性精读 (Critical Reading)

**核心理念**：区分"根基数据"与"箭头数据"

**数据类型**：
- **根基数据**：直接实验证据，支撑结论的基石
- **箭头数据**：逻辑推理链条，连接根基数据形成论证

**工作流程**：
1. 提取所有根基数据（标注实验方法、Figure来源）
2. 构建箭头数据（逻辑关系、推理路径）
3. 验证数据完整性（是否有断链）
4. 同步更新Wiki知识库

**核心铁律**：禁止凭空添加实验方法，每个根基数据必须在原文中验证

## 知识库统计

- **Wiki条目**：359个
- **知识网络**：27个
- **串联率**：100%
- **断链数**：0

### 条目分布
- entities（基因/蛋白/突变体）：59
- concepts（概念/机制）：70
- tactics（审稿策略/写作技巧）：97
- methodology（实验方法）：133

## 技术栈

- **AI Agent**：Hermes Agent（GLM-5.1主模型）
- **知识管理**：Obsidian + Markdown
- **工作流自动化**：Multi-agent协作
- **版本控制**：Git + GitHub

## 使用说明

### 阅读报告

审稿博弈学习报告位于 `05_output/peer-review-learning/`，每篇报告包含：
- 论文基本信息
- 审稿意见分析
- 作者回复策略
- 可复用技巧提取

### 查询知识库

Wiki知识库位于 `01_wiki/`，支持：
- 概念查询：`01_wiki/concepts/`
- 基因信息：`01_wiki/entities/`
- 审稿策略：`01_wiki/reviewer-tactics/`
- 实验方法：`01_wiki/methodology/`

### 索引导航

`01_wiki/INDEX.md` 提供全局索引，包含：
- 所有条目列表
- 知识网络可视化
- 断链检测

## 项目进展

- [x] 审稿博弈学习：28篇完成
- [x] Wiki知识库：359条目
- [ ] 批判性精读：进行中
- [ ] 方法论文档：待完善

## 参考价值

本项目对以下人群有参考价值：

1. **植物生物学研究者** - 结构化的领域知识库
2. **论文写作者** - 审稿应对策略与写作技巧
3. **AI辅助研究者** - Multi-agent工作流设计
4. **知识管理实践者** - 知识网络构建方法

## 许可证

本项目内容采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可证。

## 联系方式

如有问题或建议，欢迎通过GitHub Issues交流。

---

**Created**: 2026-05-20
**Last Updated**: 2026-05-20
