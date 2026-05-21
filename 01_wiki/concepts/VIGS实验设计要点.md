inlinks: 13

# VIGS实验设计要点

## 概述
病毒诱导的基因沉默(VIGS)是植物功能基因组学的重要工具，但实验设计不当常引发审稿质疑。

---

## VIGS原理简介

VIGS利用植物RNAi机制，通过携带目标基因片段的病毒载体诱导序列特异性基因沉默。

**常用载体**: TRV (Tobacco rattle virus)

---

## 审稿常见质疑

### 质疑1: TRV本身的影响
**审稿人观点**: "TRV可能影响宿主生理状态"

**本论文案例**:
- Reviewer #1引用Diezma-Navas et al. 2019
- TRV感染可上调ROS1表达

**预防措施**:
- 必须包含TRV-free对照
- 检测TRV对目标通路的影响
- 使用空载体对照(如pCambia1300)

---

### 质疑2: 敲降特异性
**审稿人观点**: "片段可能沉默多个基因"

**本论文案例**:
- NbROS1L与NbROS1序列高度相似
- 无法设计特异性片段

**预防措施**:
- 使用VIGS工具预测脱靶
- 展示序列比对
- 提供sRNA预测结果
- 验证敲降特异性(RT-qPCR)

---

### 质疑3: 敲降效率
**审稿人观点**: "未验证敲降效果"

**预防措施**:
- RT-qPCR验证敲降效率
- 至少50%以上敲降
- 检测多个时间点

---

### 质疑4: 方法细节缺失
**审稿人观点**: "方法描述不足以重复"

**本论文案例**:
- Reviewer #3要求补充VIGS细节

**必需信息**:
- 农杆菌OD值
- 接种时间点
- 样品采集时间
- 共接种方式

---

## 完整VIGS实验设计

### 对照组设置

| 对照类型 | 用途 | 必需性 |
|---------|------|--------|
| TRV-free | 排除TRV影响 | ★★★★★ |
| TRV-GUS/Empty | 空载体对照 | ★★★★★ |
| TRV-目标基因 | 实验组 | ★★★★★ |
| 未接种 | 基线对照 | ★★★★☆ |

### 实验流程

```
Day 0: 农杆菌培养
Day 1-2: 扩大培养
Day 3: 准备接种液(OD=0.2-1.0)
Day 3: 接种VIGS载体
Day 10: 验证敲降效率
Day 10+: 接种病毒/处理
Day 15+: 表型分析
```

---

## 片段设计要点

### 长度
- 推荐: 200-500 bp
- 过短: 效率低
- 过长: 脱靶风险高

### 特异性
- BLAST验证特异性
- 避免保守区域
- 使用VIGS设计工具

**常用工具**:
- Sol Genomics VIGS Tool
- si-Fi软件

### 本论文策略
- 融合3个片段(NbROS1, NbDML3, NbDML4)
- 提高敲降效率
- 但特异性降低

---

## 数据展示要求

### 必需数据
1. 敲降效率验证(RT-qPCR)
2. 表型照片
3. 分子表型(qPCR/Southern blot)
4. 统计分析

### 推荐数据
1. 时间进程
2. 剂量效应
3. 多个独立株系

---

## 审稿回应模板

### TRV影响质疑
> 我们感谢审稿人的建议。我们已添加TRV-free对照(pCambia1300)，结果显示TRV-GUS与pCambia1300处理的植株表型一致，表明TRV本身不影响实验结果。

### 特异性质疑
> 我们使用Sol Genomics VIGS工具预测了片段的特异性。由于NbROS1L与NbROS1序列相似性达XX%，无法设计完全特异性的片段。我们已在文中说明这一限制。

### 方法细节补充
> VIGS实验详细方法已补充: 农杆菌培养至OD600=0.8，重悬至OD600=0.2，接种至8叶期植株。10天后验证敲降效率，随后接种病毒。

---

## 常见错误

1. **缺少TRV-free对照** - 最常见问题
2. **未验证敲降效率** - 必需数据
3. **方法描述不完整** - 影响可重复性
4. **忽视脱靶效应** - 特异性问题

---

## 本论文经验总结

### 成功之处
- 多片段融合提高效率
- 完整的表型分析
- 及时补充对照

### 改进空间
- 投稿前添加TRV-free对照
- 提前验证特异性限制
- 方法描述更详细

---

**创建时间**: 2026-05-07
**关联论文**: Geminiviruses-DNA-glycosylases (Nat Comms 2022)


## 🔗 相关条目

**实验方法策略链:**
- [[Chemical-Feature-Selection]]
- [[dap-seq]]
- [[methodology-challenge]]
- [[VIGS-control-checklist]]
- [[supplementary-experiments-strategy]]
- [[new-experiment]]
- [[literature-benchmarking]]
- [[方法透明性策略]]
- [[method-controls-verification]]
- [[VIGS-control-checklist]]


---

## 相关链接

- [[dap-seq]]

- [[Chemical-Feature-Selection]]

## 相关条目

- [[new-experiment]]
- [[方法透明性策略]]
- [[dap-seq]]
- [[supplementary-experiments-strategy]]
- [[VIGS-control-checklist]]

