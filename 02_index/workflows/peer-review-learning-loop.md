# 审稿博弈学习自动循环 v1.0

## 循环配置

**数据源**: `/mnt/d/Review bot/藏经阁/审稿训练/审稿训练数据集/机制发现型/表观遗传与染色质`
**总论文数**: 59篇
**已学习**: 2篇（RDM15、H2A.W）
**待学习**: 57篇

## 循环流程

```
┌─────────────────────────────────────────┐
│  Phase 0: 选取下一篇论文                │
│  - 从目录顺序读取                       │
│  - 检查主论文 + 审稿意见完整性          │
│  - 跳过已学习论文                       │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│  Phase 1-4: 审稿博弈学习                │
│  - 调用 peer-review-learning-workflow   │
│  - 生成学习报告 + 图片分析              │
│  - 创建Wiki条目                         │
└─────────────────────────────────────────┘
           ↓
┌─────────────────────────────────────────┐
│  Phase 5: 洁癖清理                      │
│  - Wiki链接完整性检查                   │
│  - 创建缺失概念Wiki                     │
│  - 修复断链                             │
│  - 更新索引和日志                       │
└─────────────────────────────────────────┘
           ↓
      [自动继续下一篇]
```

## 论文队列（前10篇）

| 序号 | 年份 | 论文标题 | 状态 |
|------|------|----------|------|
| 1 | 2021 | RDM15 H3K4me1 reader | ✓ 已学习 |
| 2 | 2021 | H2A.W and H1 heterochromatin | ✓ 已学习 |
| 3 | 2021 | MISSEN lncRNA印记 | ⏳ 待学习 |
| 4 | 2022 | FANCM meiosis crossover | 待学习 |
| 5 | 2022 | Geminivirus DNA methylation | 待学习 |
| 6 | 2022 | HEI10 dosage crossover | 待学习 |
| 7 | 2022 | Paternal imprinting maize | 待学习 |
| 8 | 2022 | Crossover landscape | 待学习 |
| 9 | 2022 | H3K4 methylation mechanisms | 待学习 |
| 10 | 2022 | TE heterozygosity | 待学习 |

## 自动化要点

### 1. 论文选取逻辑
```python
def get_next_paper():
    # 读取已完成列表
    completed = read_log("03_log/peer-review-learning-log.md")
    
    # 遍历目录，找第一篇未学习的
    for paper in paper_list:
        if paper not in completed:
            return paper
```

### 2. 洁癖清理检查项
- [ ] Wiki链接完整性（0断链）
- [ ] 概念Wiki创建（缺失→创建）
- [ ] 索引更新（新增论文+Wiki）
- [ ] 日志更新（学习记录）
- [ ] 文件完整性（报告+图片分析）

### 3. 循环控制
- **全自动模式**: 无需用户确认，自动处理N篇
- **错误处理**: 单篇失败→记录错误→继续下一篇
- **进度保存**: 每篇完成后立即更新日志

## 下一步行动

**当前**: 第3篇 - MISSEN lncRNA印记
**论文**: `2021-The-parent-of-origin-lncRNAMISSENregulates-rice-endosperm-development-NatComms.pdf`
**审稿**: `2021-The-parent-of-origin-lncRNAMISSENregulates-rice-endosperm-development-NatComms_PeerReview.pdf`

启动命令：
```
开始审稿博弈学习第3篇
```
