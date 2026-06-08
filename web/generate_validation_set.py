#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
生成验证集
从训练数据中生成带有真实标签的验证集
"""

import os
import glob
import json
import numpy as np
from scapy.all import rdpcap, wrpcap
import warnings
warnings.filterwarnings('ignore')


def generate_validation_set(malicious_dir, normal_pcap, 
                            output_pcap='data/validation_traffic.pcap',
                            output_labels='data/validation_labels.json',
                            mal_packets_per_file=50,
                            max_mal_files=20,
                            normal_packets=1000):
    """
    生成验证集
    
    参数:
        malicious_dir: 恶意流量目录
        normal_pcap: 正常流量文件
        output_pcap: 输出的验证集pcap文件
        output_labels: 输出的标签文件（JSON格式）
        mal_packets_per_file: 每个恶意流量文件取多少个包
        max_mal_files: 最多使用多少个恶意流量文件
        normal_packets: 正常流量包数量
    """
    
    print("=" * 60)
    print("生成验证集")
    print("=" * 60)
    
    all_packets = []
    all_labels = []
    
    # 1. 读取恶意流量
    print(f"\n[1/3] 读取恶意流量...")
    malicious_files = glob.glob(os.path.join(malicious_dir, "*.pcap"))
    
    if len(malicious_files) == 0:
        print(f"错误: 在 {malicious_dir} 中没有找到pcap文件")
        return False
    
    print(f"找到 {len(malicious_files)} 个恶意流量文件")
    
    # 限制文件数量
    if len(malicious_files) > max_mal_files:
        malicious_files = malicious_files[:max_mal_files]
        print(f"限制使用前 {max_mal_files} 个文件")
    
    mal_count = 0
    for mal_file in malicious_files:
        try:
            packets = rdpcap(mal_file)
            # 从每个文件中取指定数量的包
            selected_packets = packets[:mal_packets_per_file]
            all_packets.extend(selected_packets)
            all_labels.extend([1] * len(selected_packets))  # 1表示恶意流量
            mal_count += len(selected_packets)
            print(f"  {os.path.basename(mal_file)}: {len(selected_packets)} 个包")
        except Exception as e:
            print(f"  读取 {mal_file} 失败: {e}")
    
    print(f"恶意流量总数: {mal_count} 个包")
    
    # 2. 读取正常流量
    print(f"\n[2/3] 读取正常流量...")
    if not os.path.exists(normal_pcap):
        print(f"错误: 正常流量文件不存在: {normal_pcap}")
        return False
    
    try:
        normal_packets_all = rdpcap(normal_pcap)
        # 取指定数量的正常流量包
        selected_normal = normal_packets_all[:normal_packets]
        all_packets.extend(selected_normal)
        all_labels.extend([0] * len(selected_normal))  # 0表示正常流量
        print(f"正常流量总数: {len(selected_normal)} 个包")
    except Exception as e:
        print(f"读取正常流量失败: {e}")
        return False
    
    # 3. 保存验证集
    print(f"\n[3/3] 保存验证集...")
    
    # 保存pcap文件
    try:
        wrpcap(output_pcap, all_packets)
        print(f"✓ 验证集pcap已保存: {output_pcap}")
        print(f"  总包数: {len(all_packets)}")
    except Exception as e:
        print(f"保存pcap文件失败: {e}")
        return False
    
    # 保存标签文件
    try:
        labels_data = {
            'total_packets': len(all_labels),
            'malicious_count': sum(all_labels),
            'normal_count': len(all_labels) - sum(all_labels),
            'labels': all_labels,
            'description': {
                '0': 'normal traffic',
                '1': 'malicious traffic'
            }
        }
        
        with open(output_labels, 'w', encoding='utf-8') as f:
            json.dump(labels_data, f, indent=2, ensure_ascii=False)
        
        print(f"✓ 标签文件已保存: {output_labels}")
        print(f"  恶意流量: {labels_data['malicious_count']} 个包")
        print(f"  正常流量: {labels_data['normal_count']} 个包")
    except Exception as e:
        print(f"保存标签文件失败: {e}")
        return False
    
    print("\n" + "=" * 60)
    print("验证集生成完成!")
    print("=" * 60)
    print(f"\n文件位置:")
    print(f"  验证集: {output_pcap}")
    print(f"  标签: {output_labels}")
    print(f"\n统计信息:")
    print(f"  总包数: {len(all_labels)}")
    print(f"  恶意流量: {labels_data['malicious_count']} ({labels_data['malicious_count']/len(all_labels)*100:.1f}%)")
    print(f"  正常流量: {labels_data['normal_count']} ({labels_data['normal_count']/len(all_labels)*100:.1f}%)")
    
    return True


if __name__ == "__main__":
    # 配置路径
    malicious_dir = "data/000-all"
    normal_pcap = "/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap"
    
    # 生成验证集
    success = generate_validation_set(
        malicious_dir=malicious_dir,
        normal_pcap=normal_pcap,
        output_pcap='data/validation_traffic.pcap',
        output_labels='data/validation_labels.json',
        mal_packets_per_file=50,  # 每个恶意文件取50个包
        max_mal_files=20,         # 最多使用20个恶意文件
        normal_packets=1000       # 1000个正常流量包
    )
    
    if success:
        print("\n✓ 验证集生成成功!")
    else:
        print("\n✗ 验证集生成失败!")
