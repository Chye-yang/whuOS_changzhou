#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试实时检测功能
"""

import time
import sys

print("=" * 60)
print("测试MLP实时检测功能")
print("=" * 60)

# 测试1: 导入模块
print("\n[测试1] 导入模块...")
try:
    from realtime_detection import load_model, detect_pcap_batch, get_realtime_result
    print("✓ 模块导入成功")
except Exception as e:
    print(f"✗ 模块导入失败: {e}")
    sys.exit(1)

# 测试2: 加载模型
print("\n[测试2] 加载模型...")
try:
    model, scaler = load_model('model/mlp_model.pkl')
    if model is not None and scaler is not None:
        print("✓ 模型加载成功")
    else:
        print("✗ 模型加载失败")
        sys.exit(1)
except Exception as e:
    print(f"✗ 模型加载失败: {e}")
    sys.exit(1)

# 测试3: 检测pcap文件
print("\n[测试3] 检测pcap文件...")
try:
    pcap_file = 'data/mixed_traffic.pcap'
    accuracy, detection_time, next_index = detect_pcap_batch(
        model, scaler, pcap_file, batch_size=100, start_idx=0
    )
    print(f"✓ 检测成功")
    print(f"  准确率: {accuracy:.2f}%")
    print(f"  检测用时: {detection_time:.3f}秒")
    print(f"  下一个索引: {next_index}")
except Exception as e:
    print(f"✗ 检测失败: {e}")
    sys.exit(1)

# 测试4: 启动后台检测线程
print("\n[测试4] 启动后台检测线程...")
try:
    from realtime_detection import start_detection_thread
    thread = start_detection_thread(
        model_path='model/mlp_model.pkl',
        pcap_file='data/mixed_traffic.pcap',
        interval=1.0
    )
    print("✓ 检测线程已启动")
    
    # 等待几秒，让检测运行
    print("\n等待5秒，观察检测结果...")
    for i in range(5):
        time.sleep(1)
        result = get_realtime_result()
        print(f"  [{i+1}秒] 准确率: {result['accuracy_rate']:.2f}%, "
              f"检测用时: {result['detection_time']:.3f}秒, "
              f"流量: {result.get('traffic_size_mb', 0):.3f}MB ({result.get('packet_count', 0)}包), "
              f"运行状态: {result['is_running']}")
    
    print("✓ 后台检测正常运行")
    
except Exception as e:
    print(f"✗ 后台检测失败: {e}")
    sys.exit(1)

print("\n" + "=" * 60)
print("所有测试通过！")
print("=" * 60)
