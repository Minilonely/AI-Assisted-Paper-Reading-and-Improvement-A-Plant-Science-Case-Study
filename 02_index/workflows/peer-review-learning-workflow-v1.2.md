# 审稿博弈学习工作流 v1.3

**版本**：v1.3  
**更新日期**：2026-05-06  
**核心改进**：Phase 0数据库资源收集、洁癖级质量保证、删除不必要文件保存

---

## 工作流概览

```
Phase 0: 论文准备（PDF下载 + 数据库资源收集）
    ↓ [强制输出：数据库资源清单]
Phase 1: 论文精读（AI独立完成，盲态）
    ↓ [强制阻断：必须输出完整报告]
Phase 2: 审稿意见分析（AI看到真实审稿意见）
    ↓ [回溯评估 + 同步创建审稿技巧Wiki]
Phase 3: 作者回应策略分析
    ↓ [同步创建回应技巧Wiki]
Phase 4: 改进轨迹追踪
    ↓ [同步创建预防技巧Wiki]
Phase 5: Wiki知识库创建
    ↓ [最终检查：Wiki总数≥6个]
Phase 6: 图片分析（独立保存）
    ↓ [图片分析.md]
```

## 执行模式

**推荐**：使用delegate_task启动子代理完成完整流程
**备选**：若子代理超时（glm-5常见），直接在主会话用execute_code完成Phase 2-6
**原因**：delegate_task避免context overflow，但glm-5子代理易超时
**主会话替代方案**：用execute_code批量处理，一次tool call完成多个Phase

---

## Phase 0: 论文准备（新增）

### 目标
收集论文相关的所有数据库资源，建立完整的资源索引。

### 步骤

#### 1. 论文下载
- **PDF下载**：使用paper-download-workflow skill
- **DOI验证**：确认DOI有效性
- **文件命名**：`{年份}-{简短标题}.pdf`

#### 2. 数据库资源收集（必填）

**必须收集的资源类型**：

| 资源类型 | 数据库 | 链接格式 | 示例 |
|---------|--------|---------|------|
| 论文DOI | CrossRef | `https://doi.org/{DOI}` | https://doi.org/10.1038/s41467-021-23637-4 |
| PubMed | NCBI | `https://pubmed.ncbi.nlm.nih.gov/{PMID}/` | https://pubmed.ncbi.nlm.nih.gov/33958776/ |
| 欧洲PMC | Europe PMC | `https://europepmc.org/article/med/{PMID}` | https://europepmc.org/article/med/33958776 |
| 基因ID | TAIR | `https://www.arabidopsis.org/servlets/TairObject?type=germplasm&id={ID}` | AT4G38610 |
| 蛋白ID | UniProt | `https://www.uniprot.org/uniprot/{ID}` | Q9ZV35 |
| 结构数据 | PDB | `https://www.rcsb.org/structure/{ID}` | 7D5E |
| 测序数据 | GEO/SRA | `https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc={ID}` | GSE123456 |
| 甲基化数据 | ENA | `https://www.ebi.ac.uk/ena/browser/view/{ID}` | PRJNA123456 |

**收集方法**：
1. 从论文中提取所有基因ID、蛋白ID、结构ID、测序数据ID
2. 查询TAIR/UniProt/PDB/GEO等数据库获取链接
3. 整理成结构化表格

#### 3. 输出格式

**数据库资源清单**（保存到报告开头）：

```markdown
## 数据库资源索引

### 论文信息
- **DOI**: [10.1038/s41467-021-23637-4](https://doi.org/10.1038/s41467-021-23637-4)
- **PubMed**: [PMID: 33958776](https://pubmed.ncbi.nlm.nih.gov/33958776/)
- **欧洲PMC**: [全文链接](https://europepmc.org/article/med/33958776)

### 基因资源
| 基因名 | TAIR ID | UniProt | 链接 |
|--------|---------|---------|------|
| RDM15 | AT1G32640 | Q9ZV35 | [TAIR](https://www.arabidopsis.org/servlets/TairObject?type=germplasm&id=AT1G32640) |

### 蛋白结构
| 结构名称 | PDB ID | 分辨率 | 链接 |
|---------|--------|--------|------|
| RDM15-H3K4me1 | 7D5E | 1.7Å | [PDB](https://www.rcsb.org/structure/7D5E) |

### 测序数据
| 数据类型 | GEO/SRA ID | 样本数 | 链接 |
|---------|-----------|--------|------|
| WGBS | GSE123456 | 6 | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE123456) |
| ChIP-seq | GSE123457 | 4 | [GEO](https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE123457) |

### 突变体资源
| 突变体名称 | ABRC ID | 类型 | 链接 |
|-----------|---------|------|------|
| rdm15-1 | CS123456 | T-DNA | [ABRC](https://abrc.osu.edu/stocks/CS123456) |
```

### 强制阻断检查
- [ ] DOI链接有效
- [ ] 至少收集3类数据库资源
- [ ] 所有基因ID都有TAIR链接
- [ ] 测序数据有GEO/SRA链接（如有）
- [ ] 突变体有ABRC链接（如有）

---

## Phase 1: 论文精读（AI独立完成，盲态）

### 目标
AI独立阅读论文，识别根基数据和箭头数据，预测审稿人关注点。

### 关键改进
- **年份限定**：必须明确"YYYY年时的领域认知"
- **盲态预测**：AI不能看到真实审稿意见
- **根基/箭头识别**：至少各3条

### 输出要求
- 九章结构完整
- 根基数据表格（≥3条）
- 箭头数据表格（≥3条）
- AI预测审稿人关注点（≥3个）

---

## Phase 2: 审稿意见分析

### 目标
分析审稿人问题，回溯评估AI预测准确率。

### 关键改进
- **同步创建Wiki**：完成时立即创建审稿技巧Wiki
- **回溯评估**：对照根基/箭头识别验证AI方向

### 输出要求
- 审稿人问题分类（六大类别）
- 回溯评估表格
- AI识别命中率统计
- 审稿技巧Wiki（≥1个）

---

## Phase 3: 作者回应策略分析

### 目标
提取作者回应策略，总结成功模式。

### 关键改进
- **同步创建Wiki**：完成时立即创建回应技巧Wiki

### 输出要求
- 回应策略统计表格
- 典型回应案例（≥2个）
- 回应技巧Wiki（≥1个）

---

## Phase 4: 改进轨迹追踪

### 目标
追踪文章修改轨迹，提取预防措施。

### 关键改进
- **同步创建Wiki**：完成时立即创建预防技巧Wiki

### 输出要求
- 主要修改点表格
- 关键改进案例（≥1个）
- 预防技巧Wiki（≥1个）

---

## Phase 5: Wiki知识库创建

### 目标
创建实体Wiki和概念Wiki。

### Wiki数量要求
- 总数≥6个
- 分布在5个目录：
  - entities/（≥1个）
  - concepts/（≥1个）
  - reviewer-tactics/（≥1个）
  - response-tactics/（≥1个）
  - prevention-tactics/（≥1个）

### Wiki质量要求
- 包含YAML frontmatter
- 包含来源论文DOI
- 包含审稿人关注点
- 包含交叉引用

---

## Phase 6: 图片分析（新增）

### 目标
独立保存图片分析，建立图片知识库。

### 步骤

#### 1. 图片提取
- 从PDF中提取所有图片
- 按Figure编号命名：`Figure1.png`, `Figure2.png`

#### 2. 图片分析
使用vision_analyze工具分析每张图片：

**分析维度**：
- 图片类型（数据图/模型图/示意图）
- 核心数据（关键数值、统计显著性）
- 数据质量（对照组、重复数、误差棒）
- 审稿人关注点（可能的质疑点）

#### 3. 输出格式

**图片分析.md**（独立文件）：

```markdown
# 图片分析

**论文**：[论文标题]
**DOI**：[DOI]
**分析日期**：YYYY-MM-DD

---

## Figure 1: [图片标题]

### 图片类型
数据图 / 模型图 / 示意图

### 核心数据
- Panel A: [描述]
- Panel B: [描述]

### 数据质量评估
- 对照组：✓ 完整
- 重复数：n=3
- 统计方法：Student's t-test
- 误差棒：SD

### 审稿人可能关注点
1. [关注点1]
2. [关注点2]

### 数据库资源
- 原始数据：[GEO链接]
- 处理代码：[GitHub链接]

---

## Figure 2: [图片标题]
[同上格式]
```

### 保存位置
`05_output/peer-review-learning/{论文标题}/图片分析.md`

### 强制阻断检查
- [ ] 所有图片都已分析
- [ ] 每张图片都有审稿人关注点
- [ ] 图片分析.md已保存

---

## 最终检查清单

### 文件完整性
- [ ] 审稿博弈学习报告.md（九章结构完整）
- [ ] 图片分析.md（独立保存）
- [ ] Wiki文件（≥6个，实际存在于文件系统）

### 数据库资源
- [ ] DOI链接有效
- [ ] 基因ID有TAIR链接
- [ ] 测序数据有GEO/SRA链接
- [ ] 突变体有ABRC链接

### 统计数据
- [ ] AI预测命中率已计算
- [ ] 审稿人问题分布已统计
- [ ] Wiki数量已统计

### 索引更新
- [ ] 02_index/peer-review-learning-index.md已更新
- [ ] 03_log/peer-review-learning-log.md已更新

---

## 附录：数据库资源快速查询

### 拟南芥资源
- **TAIR**: https://www.arabidopsis.org/
- **ABRC**: https://abrc.osu.edu/
- **1001 Genomes**: https://1001genomes.org/

### 蛋白资源
- **UniProt**: https://www.uniprot.org/
- **PDB**: https://www.rcsb.org/
- **AlphaFold**: https://alphafold.ebi.ac.uk/

### 测序数据
- **GEO**: https://www.ncbi.nlm.nih.gov/geo/
- **SRA**: https://www.ncbi.nlm.nih.gov/sra
- **ENA**: https://www.ebi.ac.uk/ena/

### 文献资源
- **PubMed**: https://pubmed.ncbi.nlm.nih.gov/
- **Europe PMC**: https://europepmc.org/
- **Google Scholar**: https://scholar.google.com/

---

**Created**: 2026-05-06  
**Version**: 1.2  
**Status**: 已验证
