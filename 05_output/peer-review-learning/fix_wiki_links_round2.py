#!/usr/bin/env python3
"""
Wiki断链修复脚本 - 第二轮
修复大小写不匹配和其他格式问题
"""

import os
import re
from pathlib import Path

WIKI_DIR = Path("/mnt/c/Users/eric8/Documents/Obsidian Vault/01_wiki")

# 链接大小写修正映射
CASE_CORRECTIONS = {
    # 已修复: Stochastic-Gene-Expression -> stochastic-gene-expression
    "DR5-Reporter": "DR5-reporter",
    "Cyc1B-GUS-Reporter": "Cyc1B-GUS-reporter",
}

# 需要创建的重定向文件
REDIRECTS = {
    # 如果有需要创建重定向的条目
}

def fix_case_in_file(file_path):
    """修复文件中的链接大小写"""
    content = file_path.read_text(encoding='utf-8')
    original = content
    changed = False
    
    for wrong, correct in CASE_CORRECTIONS.items():
        pattern = f'[[{wrong}]]'
        replacement = f'[[{correct}]]'
        if pattern in content:
            content = content.replace(pattern, replacement)
            changed = True
    
    if changed:
        file_path.write_text(content, encoding='utf-8')
        return True
    return False

def scan_all_files():
    """扫描所有Wiki文件"""
    fixed_count = 0
    
    for subdir in ['cell-biology', 'concepts', 'entities', 'methodology', 'methods', 
                   'molecular-biology', 'mutants', 'prevention-tactics', 'response-tactics', 
                   'reviewer-tactics']:
        dir_path = WIKI_DIR / subdir
        if dir_path.exists():
            for file_path in dir_path.glob('*.md'):
                if fix_case_in_file(file_path):
                    fixed_count += 1
                    print(f"Fixed case: {file_path.name}")
    
    # 修复根目录下的md文件
    for file_path in WIKI_DIR.glob('*.md'):
        if fix_case_in_file(file_path):
            fixed_count += 1
            print(f"Fixed case: {file_path.name}")
    
    return fixed_count

def main():
    print("=" * 60)
    print("Wiki断链修复脚本 - 第二轮")
    print("=" * 60)
    
    print("\n修复链接大小写问题...")
    fixed = scan_all_files()
    print(f"\n修复了 {fixed} 个文件中的链接大小写")
    
    print("\n完成!")

if __name__ == "__main__":
    main()
