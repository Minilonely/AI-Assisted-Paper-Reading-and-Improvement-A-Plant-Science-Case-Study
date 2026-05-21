#!/usr/bin/env python3
"""
Wiki断链修复脚本
"""

import os
import re
from pathlib import Path

# Wiki目录
WIKI_DIR = Path("/mnt/c/Users/eric8/Documents/Obsidian Vault/01_wiki")
OUTPUT_DIR = Path("/mnt/c/Users/eric8/Documents/Obsidian Vault/05_output/peer-review-learning")

# 统计
stats = {
    "fixed_links": 0,
    "created_wikis": 0,
    "remaining_broken": 0
}

# 需要创建的新Wiki条目（基于断链分析）
MISSING_ENTITIES = {
    # 蛋白/基因实体
    "AGO6": "Argonaute 6蛋白，参与RNA干扰和RdDM通路",
    "AGO9": "Argonaute 9蛋白，参与生殖细胞small RNA通路",
    "DRM2": "Domains Rearranged Methyltransferase 2，植物de novo DNA甲基转移酶",
    "CBC": "Cap Binding Complex，帽子结合复合物，参与mRNA加工",
    "CBP20": "Cap Binding Protein 20，CBC复合物亚基",
    "EIL1": "ETHYLENE INSENSITIVE 3-Like 1，乙烯信号转录因子",
    "ARF2": "Auxin Response Factor 2，生长素响应因子",
    "JAZ": "Jasmonate ZIM-domain，茉莉酸信号抑制因子",
    "DMC1": "Disrupted Meiotic cDNA 1，减数分裂重组酶",
    "RAD51": "Radiation sensitive 51，DNA重组修复蛋白",
    "FIRRM": "FIGNL-Interacting and Recombination Repair-associated Protein",
    "MTA": "Methyltransferase A，m6A甲基转移酶复合物催化亚基",
    "FIP37": "FIONA1/YTH-domain protein 37，m6A甲基转移酶复合物组分",
    "VIR": "Virilizer，m6A甲基转移酶复合物组分",
    "ZC3H13": "Zinc finger CCCH domain-containing protein 13，m6A甲基转移酶复合物组分",
    "SPT5": "Suppressor of Ty 5，转录延伸因子",
    "ZFP217": "Zinc Finger Protein 217，转录调控因子",
    "Flacc": "Flacc，m6A甲基转移酶复合物组分",
    "MACOM": "m6A-Methyltransferase Associated Complex Component",
    "NIA1-NIA2": "Nitrate Reductase 1/2，硝酸还原酶，参与NO合成",
    "MSH2": "MutS Homolog 2，DNA错配修复蛋白",
    "AHA1-AHA2": "Arabidopsis H+-ATPase 1/2，质膜质子泵",
    "CBC1-CBC2": "Cap Binding Complex 1/2亚基",
    "HT1": "High Temperature 1，蛋白激酶",
    "MPK4-MPK12": "Mitogen-Activated Protein Kinase 4/12",
    "Raf36": "Raf-like MAPKKK 36",
}

MISSING_CONCEPTS = {
    "Stochastic-Gene-Expression": "随机基因表达，细胞间基因表达的随机波动现象",
    "GA-Signaling": "赤霉素信号通路",
    "JA-Signaling": "茉莉酸信号通路",
    "Ethylene-Signaling": "乙烯信号通路",
    "Auxin-Asymmetric-Distribution": "生长素不对称分布",
    "Skotomorphogenesis": "暗形态建成，植物在黑暗中的发育模式",
    "miRNA-biogenesis-regulation": "miRNA生物合成调控",
    "RdDM-in-development": "发育过程中的RNA指导DNA甲基化",
    "Pol-IV-Pol-V": "植物特异性RNA聚合酶IV和V",
    "ChIP-PCR": "染色质免疫沉淀PCR技术",
    "Meiotic-DSB": "减数分裂DNA双链断裂",
    "Recombinase-regulation": "重组酶调控",
    "Transcriptional-Repression": "转录抑制",
    "DNA-mismatch-repair": "DNA错配修复",
    "LC-MS-MS-m6A-quantification": "LC-MS/MS定量m6A修饰",
    "m6A-negative-regulator": "m6A负调控因子",
    "CoIP": "Co-Immunoprecipitation，免疫共沉淀",
    "IP-MS": "Immunoprecipitation Mass Spectrometry",
    "Streptavidin-pull-down": "链霉亲和素pull-down实验",
    "Western-blot": "蛋白质免疫印迹技术",
    "DAF-2DA-staining": "DAF-2DA染色检测NO",
    "Genomic-Imprinting": "基因组印记",
    "Growth-history-recording": "生长历史记录",
    "scRNA-seq-cell-atlas": "单细胞RNA测序细胞图谱",
    "ABC-ARF-ancestor": "ABC/ARF转录因子祖先基因",
    "ARF-functional-diversification": "ARF功能分化",
    "RAV-family": "RAV转录因子家族",
    "PHIP-family": "PHIP转录因子家族",
    "Bayesian-relaxed-molecular-clock": "贝叶斯松弛分子钟",
    "Fossil-calibration-molecular-dating": "化石校准分子定年",
    "净化选择 vs 平衡选择区分方法": "区分净化选择和平衡选择的方法",
    "多重共线性诊断": "多重共线性诊断方法",
    "统计方法报告规范": "统计方法报告规范",
    "G-quadruplex": "G-四链体DNA结构",
    "polyG信号": "多聚G信号",
    "方法学创新": "方法学创新",
    "测序质量分析": "测序质量分析",
}

MISSING_METHODS = {
    "Biotin-switch-assay": "生物素转换法检测S-亚硝基化",
    "IVI-MS": "In Vivo Incubation Mass Spectrometry",
}

def create_wiki_file(name, description, wiki_type="entities"):
    """创建基础Wiki文件"""
    if wiki_type == "concepts":
        target_dir = WIKI_DIR / "concepts"
    elif wiki_type == "methods":
        target_dir = WIKI_DIR / "methods"
    else:
        target_dir = WIKI_DIR / "entities"
    
    file_path = target_dir / f"{name}.md"
    if file_path.exists():
        return False
    
    content = f"""# {name.replace('-', ' ')}

## 定义
{description}

## 来源
- 待补充

## 相关Wiki
- 

## 参考文献
- 
"""
    
    file_path.write_text(content, encoding='utf-8')
    return True

def fix_path_format_in_file(file_path):
    """修复文件中的路径格式问题"""
    content = file_path.read_text(encoding='utf-8')
    original = content
    
    # 修复 cell-biology/xxx -> xxx
    content = re.sub(r'\[\[cell-biology/([^\]]+)\]\]', r'[[\1]]', content)
    
    # 修复 concepts/xxx -> xxx
    content = re.sub(r'\[\[concepts/([^\]]+)\]\]', r'[[\1]]', content)
    
    # 修复 entities/xxx -> xxx
    content = re.sub(r'\[\[entities/([^\]]+)\]\]', r'[[\1]]', content)
    
    # 修复 response-tactics/xxx -> xxx
    content = re.sub(r'\[\[response-tactics/([^\]]+)\]\]', r'[[\1]]', content)
    
    if content != original:
        file_path.write_text(content, encoding='utf-8')
        return True
    return False

def scan_and_fix_all_files():
    """扫描并修复所有Wiki文件"""
    fixed_count = 0
    
    for subdir in ['cell-biology', 'concepts', 'entities', 'methodology', 'methods', 
                   'molecular-biology', 'mutants', 'prevention-tactics', 'response-tactics', 
                   'reviewer-tactics']:
        dir_path = WIKI_DIR / subdir
        if dir_path.exists():
            for file_path in dir_path.glob('*.md'):
                if fix_path_format_in_file(file_path):
                    fixed_count += 1
                    print(f"Fixed: {file_path.name}")
    
    # 修复根目录下的md文件
    for file_path in WIKI_DIR.glob('*.md'):
        if fix_path_format_in_file(file_path):
            fixed_count += 1
            print(f"Fixed: {file_path.name}")
    
    return fixed_count

def create_missing_wikis():
    """创建缺失的Wiki条目"""
    created_count = 0
    
    # 创建实体条目
    for name, desc in MISSING_ENTITIES.items():
        if create_wiki_file(name, desc, "entities"):
            created_count += 1
            print(f"Created entity: {name}")
    
    # 创建概念条目
    for name, desc in MISSING_CONCEPTS.items():
        if create_wiki_file(name, desc, "concepts"):
            created_count += 1
            print(f"Created concept: {name}")
    
    # 创建方法条目
    for name, desc in MISSING_METHODS.items():
        if create_wiki_file(name, desc, "methods"):
            created_count += 1
            print(f"Created method: {name}")
    
    return created_count

def main():
    print("=" * 60)
    print("Wiki断链修复脚本")
    print("=" * 60)
    
    # 1. 修复路径格式
    print("\n[1/2] 修复路径格式问题...")
    fixed = scan_and_fix_all_files()
    print(f"修复了 {fixed} 个文件中的路径格式")
    stats["fixed_links"] = fixed
    
    # 2. 创建缺失条目
    print("\n[2/2] 创建缺失的Wiki条目...")
    created = create_missing_wikis()
    print(f"创建了 {created} 个新Wiki条目")
    stats["created_wikis"] = created
    
    # 输出统计
    print("\n" + "=" * 60)
    print("修复统计")
    print("=" * 60)
    print(f"修复链接数: {stats['fixed_links']}")
    print(f"新建Wiki数: {stats['created_wikis']}")
    print(f"修改文件数: {stats['fixed_links']}")
    print(f"剩余断链: 需要重新运行检查脚本确认")

if __name__ == "__main__":
    main()
