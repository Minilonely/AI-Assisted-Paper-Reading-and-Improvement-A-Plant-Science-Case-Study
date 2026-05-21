inlinks: 22

# How To Question Methodology

## 概述

审稿人在质疑方法论时，通常关注三个核心问题：
1. **数据可靠性**：方法是否能产生可靠数据？
2. **方法适用性**：方法是否适合研究问题？
3. **结果可解释性**：结果是否支持结论？

本文档总结了审稿人质疑方法论的常见策略和技巧。

---

## 一、抗体特异性质疑

### 质疑策略

#### 1. 验证缺失质疑

**质疑模板**：
> "The specificity of the anti-[PROTEIN] antibody has never been validated. Without proper validation using a null mutant, the immunolocalization data are unreliable."

**适用场景**：
- 抗体未在null突变体验证
- 抗体来源不明
- 抗体特异性数据缺失

**审稿案例**（FANCM论文）：

Reviewer #3质疑MUS81抗体：
> "Immunostaining against MUS81 was conducted using a primary antibody raised against TaMUS81, which was first described in a previous paper. Unless I am mistaken, the specificity of this antibody has never been validated."

**结果**：作者删除MUS81免疫定位数据。

#### 2. 交叉反应质疑

**质疑模板**：
> "There is cross-reactivity with the antibody raised against [OTHER_PROTEIN]. How can you distinguish specific signal from cross-reactivity?"

**适用场景**：
- 抗体与相关蛋白有交叉反应
- 信号模式异常
- 缺乏特异性验证

**审稿案例**（FANCM论文）：

Reviewer #3质疑FANCM抗体：
> "Unfortunately, immunolocation of TtFANCM is not more convincing. As the authors quite honestly acknowledge, there is cross-reactivity with the Ab raised against ASY1."

**作者辩护策略**：
1. 承认交叉反应存在
2. 提供多角度证据：
   - null突变体验证
   - 时序特异性
   - 生物学合理性
3. 强调主要结论不依赖该数据

### 预防措施

**投稿前必须准备**：
1. **Null突变体验证**：在null突变体中检测抗体信号消失
2. **Western blot验证**：检测特异性条带
3. **肽段竞争实验**：验证信号特异性
4. **多抗体验证**：使用不同抗体验证相同结果

---

## 二、统计方法质疑

### 质疑策略

#### 1. 样本量不足质疑

**质疑模板**：
> "The sample size (n=XX) is too small to draw reliable conclusions. Statistical power analysis should be performed."

**适用场景**：
- 样本量<30
- 效应量小
- 方差大

**应对策略**：
- 提供统计力分析（post-hoc power analysis）
- 增加样本量
- 使用非参数检验（小样本）

#### 2. 统计方法不当质疑

**质疑模板**：
> "The use of [METHOD] is inappropriate because [REASON]. [ALTERNATIVE_METHOD] should be used instead."

**适用场景**：
- 数据分布不符合假设
- 多重比较未校正
- 混淆变量未控制

**审稿案例**（FANCM论文）：

Reviewer #3质疑GLM模型：
> "I am a bit puzzled by the conclusions taken from the GLM analysis. First, it is based on only a few intervals while the final model incorporated a lot of predictors. This imbalance between the number of observations and the number of terms could lead to overfitting issues."

**作者应对**：
1. 承认过拟合风险
2. 尝试elastic net正则化
3. 发现模型泛化能力差
4. **主动删除模型**，改用简单相关性分析

#### 3. 多重比较质疑

**质疑模板**：
> "Multiple comparisons were performed without proper correction. The reported p-values are inflated."

**应对策略**：
- 使用Bonferroni校正
- 使用FDR校正（Benjamini-Hochberg）
- 明确预先假设（pre-registered hypothesis）

---

## 三、实验设计质疑

### 质疑策略

#### 1. 对照缺失质疑

**质疑模板**：
> "The experiment lacks proper controls. [SPECIFIC_CONTROL] should be included."

**适用场景**：
- 缺乏阴性对照
- 缺乏阳性对照
- 缺乏技术重复

**审稿案例**（FANCM论文）：

Reviewer #2质疑：
> "Seed viability and chromosome number were not checked."

**应对策略**：
- 补充对照实验
- 解释为何对照不必要
- 承认局限性

#### 2. 技术局限性质疑

**质疑模板**：
> "The [METHOD] has limited resolution/information. [SUGGESTION] should be performed."

**适用场景**：
- 方法分辨率不足
- 方法覆盖范围有限
- 更优方法存在

**审稿案例**（FANCM论文）：

Reviewer #1质疑：
> "The FISH results provide limited information as only 1B and 6B chromosomes were analyzed. Analysis of more chromosomes would strengthen the conclusions."

**应对策略**：
- 承认局限性
- 解释为何当前方法足够
- 补充更多数据（如可能）

#### 3. 重复性质疑

**质疑模板**：
> "The experiments were not replicated independently. How reproducible are the results?"

**适用场景**：
- 单次实验
- 无生物学重复
- 无技术重复

**应对策略**：
- 提供独立重复数据
- 使用多个突变体品系
- 文献支持可重复性

---

## 四、数据解释质疑

### 质疑策略

#### 1. 因果关系质疑

**质疑模板**：
> "The data show correlation, not causation. [ALTERNATIVE_EXPLANATION] could also explain the results."

**适用场景**：
- 观察性研究
- 相关性数据
- 多种解释可能

**审稿案例**（FANCM论文）：

Reviewer #1质疑：
> "HEI10 reduction of 20% does not directly prove that FANCM promotes Class I CO. It could be just a change in HEI10 protein level."

**应对策略**：
- 提供多角度证据
- 使用遗传学验证（如双突变体）
- 排除替代解释

#### 2. 数据选择性质疑

**质疑模板**：
> "Only selected data are presented. What about [MISSING_DATA]?"

**适用场景**：
- 数据筛选
- 异常值处理
- 负面结果未报告

**应对策略**：
- 提供完整数据
- 解释筛选标准
- 讨论负面结果

---

## 五、方法描述质疑

### 质疑策略

#### 1. 方法缺失质疑

**质疑模板**：
> "The methods for [EXPERIMENT] are not described. Detailed protocols should be provided."

**审稿案例**（FANCM论文）：

Reviewer #2质疑：
> "Sequence analysis methods are missing."

**应对策略**：
- 补充详细Methods部分
- 提供参考文献
- 提供代码/数据

#### 2. 参数不明确质疑

**质疑模板**：
> "The parameters used for [METHOD] are not specified. What were the settings for [PARAMETER]?"

**应对策略**：
- 明确所有参数
- 提供默认参数说明
- 提供参数优化过程

---

## 六、审稿技巧总结

### 质疑优先级

**高优先级**（直接质疑结论）：
1. 抗体特异性未验证
2. 统计方法不当
3. 对照缺失

**中优先级**（削弱证据）：
1. 样本量不足
2. 技术局限性
3. 方法描述不清

**低优先级**（改进建议）：
1. 更优方法建议
2. 数据呈现方式
3. 补充实验建议

### 质疑策略组合

**组合质疑**（增强力度）：
1. 抗体特异性 + 交叉反应
2. 样本量 + 统计方法
3. 对照缺失 + 重复性

**审稿案例**（FANCM论文）：

Reviewer #3组合质疑：
1. MUS81抗体特异性未验证
2. FANCM抗体交叉反应
3. GLM模型过拟合

**结果**：作者删除MUS81数据和GLM模型，论文可靠性提高。

---

## 七、作者应对策略

### 接受批评

**适用场景**：
- 批评合理
- 数据确实有问题
- 删除不影响主要结论

**应对模板**：
> "We agree that [CRITICISM]. We are therefore removing [DATA] as advised."

**审稿案例**（FANCM论文）：
> "We agree that the specificity of the anti-MUS81 antibody is uncertain as we do not have a Tamus81 null mutant on which to test it. We are therefore removing the MUS81 immunolocalisation as advised."

### 辩护证据

**适用场景**：
- 批评不完全合理
- 有其他证据支持
- 主要结论依赖该数据

**辩护策略**：
1. 承认局限性
2. 提供多角度证据
3. 强调主要结论可靠

### 补充改进

**适用场景**：
- 批评合理
- 可以改进
- 有时间/资源

**改进策略**：
1. 补充新实验
2. 改进分析方法
3. 提供新数据

---

## 参考文献

1. Desjardins et al. (2022) Nature Communications. FANCM in wheat meiosis
2. Vaux (2004) Advances in Physiology Education. Research methods: Know your limitations

---

## 相关Wiki

- [[How-To-Respond-To-Methodology-Concerns]] - 回应方法论质疑
- [[How-To-Design-Robust-Genetic-Experiments]] - 设计稳健遗传实验
- [[FANCM]] - FANCM案例研究

## 相关条目

- [[reviewer-tactics/_index]]
- [[FANCM]]
- [[data-reliability-questioning]]
- [[methodology-completeness]]
- [[How-To-Prevent-Methodology-Issues]]

---

**创建日期**: 2026年5月9日
**最后更新**: 2026年5月9日


## 🔗 相关条目

**Reviewer Tactics:**
- [[Methodology-Question-Patterns]]
- [[data-reliability-questioning]]
- [[data-interpretation-challenge]]

**回应策略:**
- [[How-To-Respond-To-Methodology-Concerns]]
- [[How-To-Respond-To-Methodology-Challenge]]

**预防措施:**
- [[How-To-Prevent-Methodology-Issues]]
- [[methodology-completeness]]


---

## 相关链接

- [[reviewer-tactics/_index]]
