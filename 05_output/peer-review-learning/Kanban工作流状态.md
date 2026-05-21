# 📋 Kanban 工作流状态报告

**最后更新**: 2026-05-12  
**状态**: ✓ 就绪

---

## 🚀 系统状态

### Gateway
- ✓ Gateway 运行中
- 用途：Kanban 任务调度和执行

### Kanban 数据库
- ✓ 数据库正常
- 总任务：8 个
- 已完成：0 个
- 进行中：0 个
- 待处理：0 个

### 监控脚本
- ✓ 监控脚本运行中
- 日志大小：21KB
- 用途：自动处理卡死任务、unblock、reclaim

---

## 👥 Profile 配置

| Profile | 状态 | 用途 |
|---------|------|------|
| orchestrator | ✓ config + SOUL | 任务分解、编排 |
| researcher | ✓ config + SOUL | Phase 0-1（数据库+精读） |
| specialist | ✓ config + SOUL | 图片分析（T1.1） |
| analyst | ✓ config + SOUL | Phase 2-4（审稿+回应+改进） |
| writer | ✓ config + SOUL | Phase 5（Wiki创建） |
| reviewer | ✓ config + SOUL | Phase 6（质量检查） |

**重要配置**：
- 所有 profile 使用 **glm-5** provider（zai）
- 所有 profile 包含 **kanban_complete** 协议指令

---

## 📚 Skill 配置

### peer-review-kanban
- 位置：`~/.hermes/skills/research/peer-review-kanban/`
- 大小：29KB
- 状态：✓ 完整

**包含内容**：
- SKILL.md（工作流说明）
- references/（参考文档）
- scripts/（监控脚本）
- templates/（任务模板）

---

## 🔄 Kanban 工作流

### 任务图（Paper 10 示例）

```
T0: 数据库资源收集
    ↓
T1: 论文精读（Phase 0-1）
    ├─ T1.1: 图片分析（并行）
    ↓
T2: 审稿意见分析（Phase 2）
    ↓
T3: 作者回应分析（Phase 3）
    ↓
T4: 改进轨迹分析（Phase 4）
    ↓
T5: Wiki 创建（Phase 5）
    ↓
T6: 洁癖级质量检查（Phase 6）
```

### 任务依赖
- T1.1 依赖 T0（parents: [T0]）
- T2 依赖 T1（parents: [T1]）
- T3 依赖 T2（parents: [T2]）
- T4 依赖 T3（parents: [T3]）
- T5 依赖 T4（parents: [T4]）
- T6 依赖 T5（parents: [T5]）

---

## 🎯 质量标准（洁癖级）

### 报告质量
- 大小：≥37KB
- 结构：完整 6 个 Phase
- Wiki 链接：≥6 个
- 图片超链接：根基数据 + 箭头数据表格

### Wiki 质量
- 数量：≥6 个
- 分布：≥3 个目录
- 断链：0
- 双向链接：每个条目至少 2 个

### 洁癖检查清单（T6）
1. 报告大小 ≥37KB
2. Wiki 数量 ≥6 个
3. Wiki 分布 ≥3 个目录
4. 断链 = 0
5. 图片超链接正确
6. 无原始行号
7. 无占位符
8. 根基数据表格完整
9. 箭头数据表格完整
10. Wiki 双向链接完整

---

## 📁 文件位置

### 输出目录
- **审稿博弈学习**：`/mnt/c/Users/eric8/Documents/Obsidian Vault/05_output/peer-review-learning/`
- **Wiki 知识库**：`/mnt/c/Users/eric8/Documents/Obsidian Vault/01_wiki/`

### 论文目录结构
```
Paper-XX-论文标题/
├── 审稿博弈学习报告.md  （主报告，≥37KB）
└── 图片分析.md          （图片深度分析）
```

### Wiki 目录结构
```
01_wiki/
├── entities/              （基因、蛋白）
├── concepts/              （生物学概念）
├── reviewer-tactics/      （审稿策略）
├── response-tactics/      （回应策略）
└── prevention-tactics/    （预防措施）
```

---

## 🔧 常用命令

### Kanban 管理
```bash
# 创建任务
hermes kanban create "任务标题"

# 查看任务
hermes kanban list

# 查看任务详情
hermes kanban show <task_id>

# 更新任务
hermes kanban update <task_id> --status completed

# 删除任务
hermes kanban delete <task_id>
```

### Gateway 管理
```bash
# 启动 Gateway
hermes gateway start

# 停止 Gateway
hermes gateway stop

# 查看 Gateway 状态
hermes gateway status
```

### 监控脚本
```bash
# 查看监控日志
tail -f ~/.hermes/logs/kanban-monitor.log

# 手动启动监控
~/.hermes/scripts/kanban-monitor.sh
```

---

## 📊 已完成工作

### 审稿博弈学习
- 论文数量：**35 篇**（15篇≥30KB，12篇10-30KB，8篇<10KB待完善）
- 总报告大小：**1.2MB**
- 总图片分析大小：**150KB**

### Wiki 知识库
- 总条目：**240 个**
- 串联率：**100%**
- 断链：**0**
- 平均链接/条目：**7.5**

### 知识网络
- 网络数量：**35 个**
- 覆盖率：**100%**

---

## 🎯 下一步工作

### 选项 1：继续学习新论文
- 使用 Kanban 工作流
- 自动依赖管理
- 洁癖级质量保证

### 选项 2：其他任务
- Wiki 知识串联优化
- 考试系统 v2
- 其他

---

## ⚠️ 注意事项

1. **Profile 必须使用 glm-5 provider**
   - gemini 网络不可达
   - 必须在 config.yaml 中指定 provider: zai

2. **SOUL.md 必须包含 kanban_complete**
   - 否则任务会卡死
   - 协议违规会导致任务无法完成

3. **监控脚本自动处理卡死任务**
   - 每 30 秒检查一次
   - 自动 unblock 和 reclaim

4. **洁癖级质量检查**
   - T6 任务强制执行 10 项检查
   - 不达标会提示补充

---

**维护者**: Hermes Agent  
**创建日期**: 2026-05-10
