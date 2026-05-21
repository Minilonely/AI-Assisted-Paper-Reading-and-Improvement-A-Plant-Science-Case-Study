# LLM Wiki 集成配置

本文件记录 LLM Wiki 系统与 Hermes multi-agent 系统的集成状态。

## 📁 路径配置

| 组件 | 路径 |
|------|------|
| **Obsidian Vault** | `/mnt/c/Users/eric8/Documents/Obsidian Vault/` |
| **Raw Sources** | `00_raw/` |
| **Wiki Pages** | `01_wiki/` |
| **Index** | `02_index/index.md` |
| **Log** | `03_log/log.md` |
| **Templates** | `04_templates/` |
| **Output** | `05_output/` |

## 🤖 Agent 集成

| Profile | 职责 | Wiki 操作 |
|---------|------|----------|
| `llm-wiki` | Wiki 管理员 | INGEST, QUERY, LINT |
| `eic` | 主编 | 识别 Root/Arrow Data |
| `agent1-nc-auditor` | 盲态审计 | 提取 Claim → 创建实体页 |
| `agent2-review-hacker` | 审稿分析 | 更新"常见误区" |
| `agent3-top-journal-strategist` | 策略合成 | 更新"证据代偿" |

## 📊 当前状态

- **Wiki Pages**: 26 (已迁移)
- **Sources Ingested**: 3
- **Last Ingest**: 2026-04-20
- **Last Lint**: 2026-04-22

## 🔗 与现有系统集成

### Multi-Agent Paper Auditor 集成

```
论文审计流程:
User adds paper.pdf → 00_raw/papers/
    ↓
EiC: 识别创新点 + Root/Arrow Data
    ↓
Agent 1: 提取核心内容 → 写入 00_raw/ (audit report)
                    → 写入 01_wiki/ (entity/concept pages)
    ↓
Agent 2: 分析审稿 → 写入 05_output/ (attack analysis)
                → 更新 01_wiki/ (pitfalls)
    ↓
Agent 3: 合成策略 → 写入 05_output/ (strategy)
                → 更新 01_wiki/ (trade-offs)
    ↓
LLM Wiki: 更新 index.md + log.md
```

### 目录映射

| Multi-Agent 输出 | LLM Wiki 对应 |
|-----------------|---------------|
| `00_raw/` | Raw Sources (audit reports) |
| `01_wiki/` | Wiki Pages (entities, concepts) |
| `05_output/` | Query Results (analyses) |

## 🚀 使用方式

### 启动 LLM Wiki
```bash
HERMES_PROFILE=llm-wiki hermes chat
```

### 摄入新论文
```
User: 请摄入 00_raw/papers/new-paper.pdf
```

### 查询 Wiki
```
User: MSH2 在 crossover 调控中起什么作用？
```

### 健康检查
```
User: 检查 wiki 健康状况
```

## 📝 待办事项

- [ ] 配置 Hermes config.yaml 中的 wiki.path
- [ ] 测试完整的 ingest 流程
- [ ] 运行第一次 lint 检查
- [ ] 设置 Obsidian Web Clipper
- [ ] 考虑安装 qmd 搜索工具
