#!/usr/bin/env python3
"""
审稿博弈学习 - 批量Wiki创建脚本
用途：为缺失Wiki的论文批量创建Wiki
"""

import os
import sys

# 配置
vault_path = "/mnt/c/Users/eric8/Documents/Obsidian Vault"
papers_dir = f"{vault_path}/05_output/peer-review-learning"

# 需要修复的论文列表
papers_to_fix = {
    "2021-A-histone-H3K4me1-specific-binding-protein": {
        "report_size": 49653,
        "wiki_count": 0,
        "needs_mutants": True,
        "key_entities": ["CMT2", "CMT3", "H3K4me1"],
        "key_concepts": ["DNA-methylation", "heterochromatin"],
        "mutants": ["cmt2", "cmt3", "cmt2-cmt3-double"]
    },
    "2021-MISSEN-lncRNA-parent-of-origin": {
        "report_size": 46636,
        "wiki_count": 0,
        "needs_mutants": True,
        "key_entities": ["MISSEN", "lncRNA"],
        "key_concepts": ["parent-of-origin", "imprinting"],
        "mutants": ["missen"]
    },
    "2022-Joint-control-meiotic-crossover": {
        "report_size": 40683,
        "wiki_count": 0,
        "needs_mutants": True,
        "key_entities": ["HEI10", "ZMM"],
        "key_concepts": ["meiotic-crossover", "crossover-hotspot"],
        "mutants": ["hei10", "zmm-mutants"]
    },
    "2022-Transcription-coupled-and-epigenome-encoded-mechanisms-direct-H3K4-methylation-NatComms": {
        "report_size": 41044,
        "wiki_count": 0,
        "needs_mutants": True,
        "key_entities": ["SDG26", "H3K4me"],
        "key_concepts": ["H3K4-methylation", "transcription-coupled"],
        "mutants": ["sdg26"]
    }
}

# Wiki模板
ENTITY_TEMPLATE = """---
title: {title}
aliases: [{aliases}]
created: 2026-05-09
tags: [entity, {tags}]
source: {source}
doi: {doi}
---

# {title}

## 基本信息

| 项目 | 内容 |
|------|------|
| 名称 | {title} |
| 类型 | {type} |
| 功能 | {function} |

## 在本研究中的作用

{role_in_study}

## 审稿人关注点

{reviewer_concerns}

## 对HLS1课题的启示

{hls1_insights}

## 交叉引用

{cross_refs}
"""

MUTANT_TEMPLATE = """---
title: {title}
aliases: [{aliases}]
created: 2026-05-09
tags: [mutant, {tags}]
source: {source}
doi: {doi}
---

# {title}

## 基本信息

| 项目 | 内容 |
|------|------|
| 基因名称 | {gene_name} |
| 突变类型 | {mutant_type} |
| 背景 | Col-0 |

## 表型特征

{phenotype}

## 关键实验数据

{key_data}

## 审稿人关注点

{reviewer_concerns}

## 对HLS1课题的启示

{hls1_insights}

## 交叉引用

{cross_refs}
"""

def create_wiki(paper_name, wiki_type, wiki_name, content):
    """创建Wiki文件"""
    wiki_dir = f"{papers_dir}/{paper_name}/{wiki_type}"
    os.makedirs(wiki_dir, exist_ok=True)
    
    wiki_path = f"{wiki_dir}/{wiki_name}.md"
    with open(wiki_path, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✓ 创建: {wiki_path}")
    return wiki_path

def batch_create_wikis(paper_name, paper_info):
    """批量创建一篇论文的Wiki"""
    print(f"\n=== 处理: {paper_name} ===")
    
    created_count = 0
    
    # 1. 创建实体Wiki
    for entity in paper_info.get("key_entities", []):
        content = ENTITY_TEMPLATE.format(
            title=entity,
            aliases=entity.lower(),
            tags="entity",
            source=paper_name,
            doi="待补充",
            type="蛋白/基因",
            function="待补充",
            role_in_study="待补充",
            reviewer_concerns="待补充",
            hls1_insights="待补充",
            cross_refs="待补充"
        )
        create_wiki(paper_name, "entities", entity, content)
        created_count += 1
    
    # 2. 创建概念Wiki
    for concept in paper_info.get("key_concepts", []):
        content = ENTITY_TEMPLATE.format(
            title=concept,
            aliases=concept.lower(),
            tags="concept",
            source=paper_name,
            doi="待补充",
            type="概念",
            function="待补充",
            role_in_study="待补充",
            reviewer_concerns="待补充",
            hls1_insights="待补充",
            cross_refs="待补充"
        )
        create_wiki(paper_name, "concepts", concept, content)
        created_count += 1
    
    # 3. 创建突变体Wiki
    if paper_info.get("needs_mutants"):
        for mutant in paper_info.get("mutants", []):
            content = MUTANT_TEMPLATE.format(
                title=f"{mutant}-mutant",
                aliases=f"{mutant}-KO",
                tags="mutant",
                source=paper_name,
                doi="待补充",
                gene_name=mutant.upper(),
                mutant_type="T-DNA/CRISPR",
                phenotype="待补充",
                key_data="待补充",
                reviewer_concerns="待补充",
                hls1_insights="待补充",
                cross_refs="待补充"
            )
            create_wiki(paper_name, "mutants", f"{mutant}-mutant", content)
            created_count += 1
    
    # 4. 创建审稿技巧Wiki（至少1个）
    content = ENTITY_TEMPLATE.format(
        title="How-To-Challenge-Mechanism-Validation",
        aliases="mechanism-validation-question",
        tags="reviewer-tactics",
        source=paper_name,
        doi="待补充",
        type="审稿技巧",
        function="如何质疑机制验证",
        role_in_study="待补充",
        reviewer_concerns="待补充",
        hls1_insights="待补充",
        cross_refs="待补充"
    )
    create_wiki(paper_name, "reviewer-tactics", "How-To-Challenge-Mechanism-Validation", content)
    created_count += 1
    
    # 5. 创建回应技巧Wiki（至少1个）
    content = ENTITY_TEMPLATE.format(
        title="How-To-Respond-Mechanism-Validation",
        aliases="respond-mechanism-validation",
        tags="response-tactics",
        source=paper_name,
        doi="待补充",
        type="回应技巧",
        function="如何回应机制验证质疑",
        role_in_study="待补充",
        reviewer_concerns="待补充",
        hls1_insights="待补充",
        cross_refs="待补充"
    )
    create_wiki(paper_name, "response-tactics", "How-To-Respond-Mechanism-Validation", content)
    created_count += 1
    
    print(f"✓ 创建Wiki总数: {created_count}")
    return created_count

def main():
    """主函数"""
    print("=== 审稿博弈学习 - 批量Wiki创建 ===")
    print(f"待修复论文数: {len(papers_to_fix)}")
    
    total_created = 0
    for paper_name, paper_info in papers_to_fix.items():
        created = batch_create_wikis(paper_name, paper_info)
        total_created += created
    
    print(f"\n=== 完成 ===")
    print(f"总创建Wiki数: {total_created}")
    print("\n⚠️ 注意：Wiki内容为模板，需要后续填充详细内容")

if __name__ == "__main__":
    main()
