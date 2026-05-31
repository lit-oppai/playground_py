'''
Author: zhanghengxin zhanghengxinwork@gmail.com
Date: 2025-07-13 15:25:03
LastEditors: zhanghengxinwork@gmail.com
LastEditTime: 2025-07-13 15:27:25
FilePath: /playground_py/tryit.py
Description: 

Copyright (c) 2025 by Author, All Rights Reserved.
'''
import itertools

# IUPAC编码规则
iupac_dict = {
    'n': ['A', 'C', 'G', 'T'],
    't': ['T'],
    'G': ['G'],
    'C': ['C'],
    'a': ['A'],
    'c': ['C'],
    'd': ['A', 'G', 'T'],
    'b': ['C', 'G', 'T'],
    'g': ['G'],
    'n': ['A', 'C', 'G', 'T'],
    'a': ['A'],
    'a': ['A'],
}

# 输入序列
sequence = "ntnGCacdnndngnbaannn"

# 获取所有位置的可能碱基
sequences = [iupac_dict[char] for char in sequence]

# 计算所有的组合
all_combinations = list(itertools.product(*sequences))

# 打印所有组合
# 将组合保存到文件中
with open('combinations.txt', 'w', encoding='utf-8') as f:
    for i, combo in enumerate(all_combinations, 1):
        f.write('>motif{}\n'.format(i))
        f.write(''.join(combo) + '\n')

print("所有组合已保存到 combinations.txt 文件中，共 {} 个组合".format(len(all_combinations)))