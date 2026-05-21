---
Name: llm-wiki-schema
Version: 1.0
Created: 2026-04-22
Based-On: https://gist.github.com/karpathy/442a6bf555914893e9891c11519de94f
---

# 🧠 LLM Wiki Schema for Hermes

> 本文件定义 LLM Wiki 的操作规则、目录结构和维护流程

---

## 📁 Directory Structure

```
Obsidian Vault/
├── 00_raw/           # 原始源文件（不可变）
│   ├── papers/       # PDF 论文
│   ├── articles/     # 网页文章
│   └── assets/       # 图片、数据文件
├── 01_wiki/          # Wiki 页面（LLM 维护）
├── 02_index/         # index.md（内容目录）
├── 03_log/           # log.md（操作日志）
├── 04_templates/     # 页面模板
└── 05_output/        # 分析报告、临时输出
```

---

## 🎯 Core Operations

### 1. INGEST（摄入新源）

**触发条件**：用户添加新文件到 `00_raw/`

**执行流程**：
1. **读取源文件**：
   - PDF → 用 pymupdf 提取 Abstract, Intro, Discussion
   - Article → 直接读取 markdown
   - Image → 用 vision_analyze 描述内容

2. **讨论关键发现**：
   - 与用户确认核心 Claim
   - 识别 Root Data 和 Arrow Data
   - 确定叙事原型（拼图、跨界、颠覆、新工具、新组分、机制深挖）

3. **更新 Wiki 页面**：
   - 为新实体创建页面（基因、蛋白、技术）
   - 为新概念创建页面（机制、通路）
   - 更新现有页面的交叉引用
   - 标记矛盾或补充关系

4. **更新 Index**：
   - 在 `02_index/index.md` 添加新条目
   - 更新统计信息
   - 更新 cross-reference 图

5. **追加 Log**：
   - 在 `03_log/log.md` 添加时间戳条目
   - 记录所有变更的页面列表

**输出格式**：
```
## [YYYY-MM-DD] ingest | Source Title

**Source**: `00_raw/...`
**Pages Updated**:
- [[Page1]] - NEW/updated
- [[Page2]] - added cross-ref

**Key Findings**:
- Finding 1
- Finding 2
```

---

### 2. QUERY（查询）

**触发条件**：用户提问

**执行流程**：
1. **搜索相关页面**：
   - 先读 `02_index/index.md` 定位
   - 用 search_files 在 01_wiki/ 中搜索关键词
   - 读取相关页面内容

2. **合成答案**：
   - 基于多个页面综合回答
   - 引用来源页面：`[[PageName]]`
   - 标注置信度（强证据/弱证据/推测）

3. **回填有价值答案**：
   - 如果答案有长期价值，创建新页面
   - 例如：比较分析、连接发现、深度解读

**输出格式**：
```markdown
基于 [[Page1]], [[Page2]], [[Page3]] 的综合分析：

[答案内容]

**Sources**: [[Page1]], [[Page2]]
**Confidence**: High (direct experimental evidence)
```

---

### 3. LINT（健康检查）

**触发条件**：用户请求或定期执行

**检查项目**：
1. **矛盾检测**：
   - 不同页面声称矛盾的事实
   - 例如：Page A 说 "X 促进 Y"，Page B 说 "X 抑制 Y"

2. **过时声明**：
   - 被 newer source 推翻的 claim
   - 标记为 `⚠️ Outdated`

3. **孤立页面**：
   - 没有入链的页面
   - 考虑删除或添加交叉引用

4. **缺失页面**：
   - 被引用但未创建的页面
   - 创建 stub 或标记为 `🚧 TODO`

5. **数据缺口**：
   - 提出可补充的新问题
   - 建议需要查找的新源

**输出格式**：
```markdown
## Lint Report [YYYY-MM-DD]

### ⚠️ Contradictions
- [[PageA]] vs [[PageB]]: [具体矛盾]

### 🕰️ Outdated Claims
- [[PageC]]: "..." (superseded by [[NewSource]])

### 🏝️ Orphan Pages
- [[PageD]]: no inbound links

### 🚧 Missing Pages
- [[ConceptX]]: referenced but not created

### 💡 Suggested Questions
- [ ] Question 1
- [ ] Question 2
```

---

## 📝 Page Templates

### Entity Page (实体页面)

```markdown
---
Type: Entity
Tags: #gene #protein #technology
Created: YYYY-MM-DD
Updated: YYYY-MM-DD
Sources: [[Source1]], [[Source2]]
---

# Entity Name

## 核心定义
[一句话定义]

## 功能与机制
[详细描述]

## 检测/验证方法
- 方法 1
- 方法 2

## 相关实体
- [[RelatedEntity1]]
- [[RelatedEntity2]]

## 研究历史
- [时间线]

## 待解决问题
- [ ] Question 1
```

### Concept Page (概念页面)

```markdown
---
Type: Concept
Tags: #mechanism #pathway
Created: YYYY-MM-DD
Updated: YYYY-MM-DD
---

# Concept Name

## 定义
[概念定义]

## 核心要素
- 要素 1
- 要素 2

## 相关概念
- [[Concept1]] → 关系描述
- [[Concept2]] → 关系描述

## 实验证据
| Finding | Source | Strength |
|---------|--------|----------|
| ... | [[Source]] | Strong/Weak |

## 常见误区
- 误区 1：...

## 开放问题
- [ ] Question 1
```

---

## 🔗 Cross-Reference Rules

### 双向链接
- 使用 `[[PageName]]` 格式
- 自动在 Obsidian 中生成反向链接

### 关系类型
- `[[A]] → activates → [[B]]`
- `[[A]] → inhibits → [[B]]`
- `[[A]] → component-of → [[B]]`
- `[[A]] → contradicts → [[B]]`
- `[[A]] → extends → [[B]]`

### 矛盾标记
```markdown
⚠️ **Contradiction**: [[PageA]] claims X, but [[PageB]] shows NOT X.
Resolution: [解释或标记为待解决]
```

---

## 🤖 Integration with Hermes Multi-Agent

### Agent Roles in LLM Wiki

| Agent | Role in Wiki |
|-------|--------------|
| **EiC** | 决定摄入优先级，识别 Root/Arrow Data |
| **Agent 1 (NC Auditor)** | 提取论文核心 Claim，创建实体页面 |
| **Agent 2 (Review Hacker)** | 分析审稿攻击，更新概念页面的"常见误区" |
| **Agent 3 (Strategist)** | 总结代偿策略，更新"证据强度"评估 |

### Workflow Integration

```
User adds paper.pdf to 00_raw/papers/
    ↓
EiC: 识别创新点和 Root/Arrow Data
    ↓
Agent 1: 提取核心内容 → 创建/更新 wiki 页面
    ↓
Agent 2: 分析审稿意见 → 更新"常见误区"和"攻击模式"
    ↓
Agent 3: 总结策略 → 更新"证据代偿"和"防御策略"
    ↓
Update index.md + log.md
```

---

## 📊 Quality Metrics

### Wiki Health Score

```
Health = (Pages with sources / Total pages) × 100
       + (Pages with cross-refs / Total pages) × 50
       - (Orphan pages × 10)
       - (Contradictions × 20)
```

### Target Metrics
- Health Score > 80
- Orphan Pages < 5%
- Contradictions resolved within 7 days
- All entities have at least 1 source

---

## 🛠️ Tools & Tips

### Obsidian Plugins
- **Graph View**: 可视化知识网络
- **Dataview**: 查询 frontmatter 生成动态表格
- **Web Clipper**: 快速摄入网页文章
- **Marp**: 从 wiki 生成幻灯片

### CLI Tools
- `qmd`: 本地 markdown 搜索引擎（hybrid BM25/vector）
- `grep "^## \[" log.md | tail -5`: 查看最近 5 条日志

### Image Handling
1. 用 Obsidian Web Clipper 摄入文章
2. 按 Ctrl+Shift+D 下载图片到本地
3. LLM 先读文本，再按需查看图片

---

## 🧬 Evolution Protocol

### Schema 更新规则
- 当发现新的页面类型需求 → 添加新模板
- 当发现新的关系类型 → 更新 Cross-Reference Rules
- 当发现新的检查项 → 更新 LINT 流程

### 记录变更
每次更新 schema 后，在 log.md 添加：
```
## [YYYY-MM-DD] schema-update | Description

**Changes**:
- Change 1
- Change 2

**Reason**: [为什么需要这个变更]
```
