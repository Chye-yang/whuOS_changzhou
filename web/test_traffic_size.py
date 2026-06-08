#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试流量大小统计功能
"""

import time
from realtime_detection import load_model, detect_pcap_batch

def test_traffic_size():
    """测试流量大小统计"""
    print("=" * 60)
    print("测试流量大小统计功能")
    print("=" * 60)
    
    # 加载模型
    print("\n加载模型...")
    model, scaler = load_model('model/mlp_model.pkl')
    
    if model is None or scaler is None:
        print("模型加载失败")
        return
    
    print("模型加载成功")
    
    # 测试检测
    pcap_file = 'data/validation_traffic.pcap'
    print(f"\n检测文件: {pcap_file}")
    
    print("\n进行3次检测测试...")
    print("-" * 60)
    
    for i in range(3):
        accuracy, detection_time, traffic_size, packet_count, next_idx = detect_pcap_batch(
            model, scaler, pcap_file, batch_size=100, start_idx=i*100
        )
        
        traffic_size_kb = traffic_size / 1024
        traffic_size_mb = traffic_size / (1024 * 1024)
        
        print(f"\n测试 {i+1}:")
        print(f"  准确率: {accuracy:.2f}%")
        print(f"  检测用时: {detection_time:.3f}秒")
        print(f"  数据包数量: {packet_count} 个")
        print(f"  流量大小: {traffic_size} 字节")
        print(f"  流量大小: {traffic_size_kb:.2f} KB")
        print(f"  流量大小: {traffic_size_mb:.3f} MB")
        print(f"  平均包大小: {traffic_size/packet_count:.0f} 字节/包" if packet_count > 0 else "  平均包大小: N/A")
    
    print("\n" + "=" * 60)
    print("测试完成！")
    print("=" * 60)


if __name__ == "__main__":
    test_traffic_size()
