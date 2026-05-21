---
Type: Workflow
Name: 论文审计+审稿意见整合流程
Version: 1.0
Created: 2026-04-22
---

# 🔄 论文审计 + 审稿意见整合工作流

> 将 Agent 1 盲态审计、Agent 2 审稿分析、Agent 3 策略合成整合为完整的"审稿意见与回复条例"

---

## 📥 输入文件

| 文件类型     | 存放位置              | 命名规范                                   |
| -------- | ----------------- | -------------------------------------- |
| 论文 PDF   | `00_raw/papers/`  | `YYYY-Topic-Journal.pdf`               |
| 审稿意见 PDF | `00_raw/reviews/` | `YYYY-Topic-Journal_PeerReview.pdf`    |
| 作者回复 PDF | `00_raw/reviews/` | `YYYY-Topic-Journal_Response.pdf` (可选) |

---

## 🚀 执行流程

### Phase 1: 论文审计 (Agent 1)

**触发条件**：论文 PDF 放入 `00_raw/papers/`

**执行命令**：
```bash
HERMES_PROFILE=agent1-nc-auditor hermes chat -q "请审计 00_raw/papers/YYYY-Topic-Journal.pdf，输出审计报告到 00_raw/ 和 wiki 页面到 01_wiki/"
```

**输出**：
- `00_raw/YYYY-Topic-Journal.md` (审计报告)
- `01_wiki/Entity1.md`, `01_wiki/Concept1.md` (wiki 页面)

**关键内容**：
- 核心 Claim 分析
- Root Data 识别
- Arrow Data 识别
- 潜在问题预判

---

### Phase 2: 审稿意见分析 (Agent 2)

**触发条件**：审稿意见 PDF 放入 `00_raw/reviews/`

**执行命令**：
```bash
HERMES_PROFILE=agent2-review-hacker hermes chat -q "请分析审稿意见 00_raw/reviews/YYYY-Topic-Journal_PeerReview.pdf，提取审稿人攻击模式，输出到 05_output/"
```

**输出**：
- `05_output/YYYY-Topic-Journal_attack-analysis.md`

**关键内容**：
- 审稿人画像
- 攻击点分类 (Fatal/Major/Minor)
- 攻击模式识别
- 火力分布统计

---

### Phase 3: 策略合成 (Agent 3)

**触发条件**：Phase 1 和 Phase 2 完成

**执行命令**：
```bash
HERMES_PROFILE=agent3-top-journal-strategist hermes chat -q "请综合分析 00_raw/YYYY-Topic-Journal.md 和 05_output/YYYY-Topic-Journal_attack-analysis.md，输出审稿意见与回复条例"
```

**输出**：
- `05_output/YYYY-Topic-Journal_review-response.md`

**关键内容**：
- Agent 1 预判 vs Agent 2 真实攻击对比
- 回复优先级矩阵
- 详细回复策略
- 审稿人关注重点总结
- 可迁移启发

---

### Phase 4: Wiki 更新 (LLM Wiki)

**触发条件**：Phase 3 完成

**执行命令**：
```bash
HERMES_PROFILE=llm-wiki hermes chat -q "请将审稿意见与回复条例整合到 wiki，更新相关实体和概念页面"
```

**更新内容**：
- 实体页面：添加"审稿人关注点"章节
- 概念页面：添加"常见误区"和"攻击模式"
- 创建新页面：`YYYY-Topic-Journal_review-lessons.md`

---

## 📊 对比分析表

每次整合后，必须生成以下对比表：

### Agent 1 预判 vs Agent 2 真实攻击

| 维度 | Agent 1 (盲态预判) | Agent 2 (真实攻击) | Agent 3 (综合判断) |
|------|-------------------|-------------------|-------------------|
| **致命漏洞** | [预判内容] | [实际攻击] | [命中/漏判/过度预判] |
| **机制验证** | [预判内容] | [实际攻击] | [审稿人容忍度分析] |
| **概念精确性** | [预判内容] | [实际攻击] | [是否漏判] |
| **方法局限** | [预判内容] | [实际攻击] | [是否过度预判] |

### 典型模式识别

| 模式 | 本次案例 | 频率统计 |
|------|----------|----------|
| Agent 1 过度预判机制验证 | [具体案例] | [累计 X 次] |
| Agent 1 漏判概念混淆 | [具体案例] | [累计 X 次] |
| 审稿人容忍遗传数据代偿 | [具体案例] | [累计 X 次] |

---

## 📝 输出文件结构

```
05_output/YYYY-Topic-Journal/
├── 01-attack-analysis.md          # Agent 2 输出
├── 02-review-response.md          # Agent 3 输出 (主文件)
├── 03-comparison-table.md         # 对比分析表
└── 04-lessons-learned.md          # 可迁移启发

01_wiki/
├── Entity1.md                     # 更新：添加审稿人关注点
├── Concept1.md                    # 更新：添加常见误区
└── YYYY-Topic-Journal_lessons.md  # 新建：本次案例总结
```

---

## 🎯 核心价值

### 1. 预判校准

通过对比 Agent 1 预判和 Agent 2 真实攻击，持续校准预判模型：

```
预判准确率 = (命中数 + 正确排除数) / 总预判数

目标：
- 致命漏洞预判准确率 > 80%
- 漏判率 < 20%
- 过度预判率 < 30%
```

### 2. 攻击模式库

积累可复用的攻击模板：

```markdown
## 攻击模板：概念混淆

**触发条件**：作者使用术语 A，但数据实际支持的是术语 B

**攻击话术**：
> "The statement 'XXX' is clearly incorrect. [Concept A] and [Concept B] are fundamentally different."

**应对策略**：
- 立即修正，不争辩
- 全文搜索替换
- 在回复中明确承认错误

**案例**：
- HEI10 paper: "gametes" → "transmitted chromatid"
```

### 3. 回复策略库

积累可复用的回复策略：

```markdown
## 回复策略：用数据反驳实验要求

**适用场景**：审稿人要求补充实验，但已有数据可以反驳

**策略**：
1. 引用已有数据说明问题已解决
2. 论证新实验不会改变结论
3. 提供替代方案或未来方向

**案例**：
- HEI10 paper: Reviewer #2 要求 mus81 实验，作者用 MLH1 数据反驳成功
```

---

## 🔄 迭代优化

### 每次整合后

1. **更新对比表**：记录 Agent 1 预判准确性
2. **更新攻击模式库**：发现新攻击模式时添加
3. **更新回复策略库**：发现新回复策略时添加
4. **更新 Agent 1 SOUL.md**：根据漏判/过度预判调整

### 定期复盘 (每 10 篇论文)

1. **统计预判准确率**
2. **识别系统性偏差**：
   - Agent 1 是否总是过度预判某类问题？
   - Agent 1 是否总是漏判某类问题？
3. **调整 Agent 1 审计重点**
4. **更新 multi-agent-paper-auditor skill**

---

## 🛠️ 工具集成

### 自动化脚本

```bash
# 一键执行完整流程
#!/bin/bash
PAPER=$1
YEAR=$(echo $PAPER | cut -d'-' -f1)
TOPIC=$(echo $PAPER | cut -d'-' -f2)

# Phase 1
HERMES_PROFILE=agent1-nc-auditor hermes chat -q "审计 00_raw/papers/$PAPER"

# Phase 2
HERMES_PROFILE=agent2-review-hacker hermes chat -q "分析 00_raw/reviews/${YEAR}-${TOPIC}*_PeerReview.pdf"

# Phase 3
HERMES_PROFILE=agent3-top-journal-strategist hermes chat -q "合成策略 00_raw/${YEAR}-${TOPIC}*.md 05_output/${YEAR}-${TOPIC}*.md"

# Phase 4
HERMES_PROFILE=llm-wiki hermes chat -q "更新 wiki"
```

---

## 📚 示例输出

### 审稿意见与回复条例 (节选)

```markdown
## 🔴 F1: 概念混淆 - "gametes" vs "transmitted chromatid"

**审稿人原话**：
> "The statement 'HEI10 influences gametes' is clearly incorrect. 
> Gametes and transmitted chromatids are fundamentally different concepts."

**攻击类型**：方法论狙击手 (致命)

**Agent 1 预判状态**：❌ 漏判 (Agent 1 关注机制验证，未发现概念问题)

**回复策略**：
- **策略类型**：立即修正，不争辩
- **具体回复**：
  ```
  We thank the reviewer for pointing out this terminology error. 
  We have corrected "gametes" to "transmitted chromatids" throughout 
  the manuscript (lines X, Y, Z). We apologize for this oversight.
  ```
- **需要补充的实验**：无
- **预期结果**：审稿人满意，撤回致命攻击

**教训**：
- Agent 1 需要加强术语精确性审查
- 概念混淆是致命攻击，优先级高于机制验证
```

---

## 🎓 学习目标

通过这个整合流程，你将获得：

1. **预判能力**：提前识别论文的致命漏洞
2. **攻击模式识别**：快速识别审稿人的攻击类型
3. **回复策略库**：积累可复用的回复模板
4. **证据代偿直觉**：知道什么瑕疵可以被容忍，什么不能
5. **系统性改进**：通过对比分析持续优化预判模型
