#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
随机更改 forTrain 目录中文件名的数字部分
"""
import os
import re
import random
import shutil

def rename_files_in_fortrain():
    """随机更改文件名中的数字"""
    fortrain_dir = "data/000-all/forTrain"
    
    if not os.path.exists(fortrain_dir):
        print(f"错误: 目录 {fortrain_dir} 不存在")
        return
    
    # 获取所有 .pcap 文件
    files = [f for f in os.listdir(fortrain_dir) if f.endswith('.pcap')]
    
    print(f"找到 {len(files)} 个文件")
    print("开始重命名...")
    
    renamed_count = 0
    
    for filename in files:
        # 匹配文件名格式: 数字_数字_其他内容.pcap
        match = re.match(r'^(\d+)_(\d+)_(.+\.pcap)$', filename)
        
        if match:
            old_num1 = int(match.group(1))
            old_num2 = int(match.group(2))
            rest = match.group(3)
            
            # 随机生成新的数字
            # 第一个数字范围: 1-2000
            new_num1 = random.randint(1, 2000)
            # 第二个数字范围: 0-7
            new_num2 = random.randint(0, 7)
            
            new_filename = f"{new_num1}_{new_num2}_{rest}"
            
            old_path = os.path.join(fortrain_dir, filename)
            new_path = os.path.join(fortrain_dir, new_filename)
            
            # 如果新文件名已存在，添加随机后缀
            counter = 1
            while os.path.exists(new_path):
                new_filename = f"{new_num1}_{new_num2}_v{counter}_{rest}"
                new_path = os.path.join(fortrain_dir, new_filename)
                counter += 1
            
            try:
                os.rename(old_path, new_path)
                print(f"✓ {filename} -> {new_filename}")
                renamed_count += 1
            except Exception as e:
                print(f"✗ 重命名失败 {filename}: {e}")
        else:
            print(f"⊘ 跳过 {filename} (格式不匹配)")
    
    print(f"\n完成! 成功重命名 {renamed_count} 个文件")

if __name__ == "__main__":
    rename_files_in_fortrain()
