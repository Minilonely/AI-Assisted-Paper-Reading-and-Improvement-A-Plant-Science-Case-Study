# 审稿人问题Wiki设计

## 目录结构

```
01_wiki/
├── entities/           # 蛋白、基因、复合体
├── concepts/           # 机制、通路、概念
├── methods/            # 实验技术
├── reviewer-concerns/  # 审稿人常见问题 (新增)
├── response-strategies/ # 回复策略 (新增)
└── templates/          # 写作模板
```

## 审稿人问题Wiki模板

文件：`01_wiki/reviewer-concerns/[问题类型].md`

```markdown
# [问题类型名称]

## 问题特征

- **典型话术**：审稿人常用表达方式
- **攻击强度**：Fatal / Major / Minor
- **出现频率**：基于59篇NatComms统计

## 问题本质

审稿人为什么问这个问题？核心关切是什么？

## 常见触发场景

1. 场景A：[什么情况下会被问]
2. 场景B：[什么情况下会被问]

## 回复策略

### 策略1：[策略名称]
- 适用条件：[什么情况下用]
- 回复模板：[示例]
- 成功案例：[[论文链接]]

### 策略2：[策略名称]
...

## 相关论文

- [[论文1]]：被问此问题的案例
- [[论文2]]：成功回复的案例

## Cross-References

- 相关概念：[[concepts/XXX]]
- 相关回复策略：[[response-strategies/YYY]]
```

## 回复策略Wiki模板

文件：`01_wiki/response-strategies/[策略名称].md`

```markdown
# [策略名称]

## 策略本质

一句话概括这个策略的核心思想

## 适用场景

- 问题类型：[[reviewer-concerns/XXX]]
- 触发条件：[什么情况下适用]

## 回复模板

```
[标准回复模板，带占位符]
```

## 成功案例

| 论文 | 审稿人问题 | 回复要点 | 结果 |
|-----|----------|---------|-----|
| [[论文A]] | [问题] | [要点] | Accept |
| [[论文B]] | [问题] | [要点] | Minor Rev |

## 注意事项

- [常见陷阱]
- [边界条件]

## Cross-References

- 相关问题：[[reviewer-concerns/XXX]]
- 相关概念：[[concepts/YYY]]
```

## 基于NatComms 59篇统计的问题分类

| 问题类型 | 提及率 | 建议Wiki文件 |
|---------|-------|-------------|
| 图表质量 | 257% | `reviewer-concerns/figure-quality.md` |
| 统计分析 | 173.5% | `reviewer-concerns/statistical-analysis.md` |
| 表述问题 | 151% | `reviewer-concerns/text-clarity.md` |
| 方法描述 | 129% | `reviewer-concerns/method-description.md` |
| 机制深度 | 122% | `reviewer-concerns/mechanism-depth.md` |
| 对照组 | 112% | `reviewer-concerns/control-completeness.md` |
| 可复现性 | 108% | `reviewer-concerns/reproducibility.md` |
| 创新性 | 94% | `reviewer-concerns/novelty.md` |
| 回补实验 | 76% | `reviewer-concerns/complementation.md` |

## 核心回复策略

| 策略名称 | 适用问题 | 建议Wiki文件 |
|---------|---------|-------------|
| 立即修正 | 概念混淆、术语错误 | `response-strategies/immediate-correction.md` |
| 数据反驳 | 实验要求（已有数据足够） | `response-strategies/data-rebuttal.md` |
| 承认局限 | 方法缺陷可接受 | `response-strategies/acknowledge-limitation.md` |
| 范围限定 | 超出研究范围 | `response-strategies/scope-limitation.md` |
| 未来工作 | 有价值但非必需 | `response-strategies/future-work.md` |
