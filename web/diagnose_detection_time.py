#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
诊断检测用时问题
"""

import time
import numpy as np
import pandas as pd
from scapy.all import rdpcap
from realtime_detection import load_model, extract_features_from_packet

def diagnose_detection_time():
    """诊断检测用时"""
    print("=" * 60)
    print("诊断检测用时问题")
    print("=" * 60)
    
    # 加载模型
    print("\n加载模型...")
    model, scaler = load_model('model/mlp_model.pkl')
    
    if model is None or scaler is None:
        print("模型加载失败")
        return
    
    print("模型加载成功")
    print(f"模型类型: {type(model).__name__}")
    
    # 测试文件
    pcap_file = 'data/validation_traffic.pcap'
    batch_size = 100
    
    print(f"\n测试文件: {pcap_file}")
    print(f"批量大小: {batch_size}")
    
    # 完整流程计时
    print("\n" + "=" * 60)
    print("完整流程计时分析")
    print("=" * 60)
    
    total_start = time.time()
    
    # 1. 读取数据
    t1 = time.time()
    packets = rdpcap(pcap_file)
    packets_batch = packets[:batch_size]
    t2 = time.time()
    print(f"\n1. 读取数据: {(t2-t1)*1000:.2f} ms ({t2-t1:.3f} 秒)")
    
    # 2. 特征提取
    t3 = time.time()
    features_list = []
    for packet in packets_batch:
        features = extract_features_from_packet(packet)
        features_list.append(features)
    t4 = time.time()
    print(f"2. 特征提取: {(t4-t3)*1000:.2f} ms ({t4-t3:.3f} 秒)")
    
    # 3. DataFrame转换
    t5 = time.time()
    df = pd.DataFrame(features_list)
    t6 = time.time()
    print(f"3. DataFrame转换: {(t6-t5)*1000:.2f} ms ({t6-t5:.3f} 秒)")
    
    # 4. 标准化
    t7 = time.time()
    X_scaled = scaler.transform(df)
    t8 = time.time()
    print(f"4. 标准化: {(t8-t7)*1000:.2f} ms ({t8-t7:.3f} 秒)")
    
    # 5. 模型推理（这是detection_time）
    t9 = time.time()
    predictions = model.predict(X_scaled)
    t10 = time.time()
    inference_time = t10 - t9
    print(f"5. 模型推理: {inference_time*1000:.2f} ms ({inference_time:.3f} 秒) ← detection_time")
    
    total_end = time.time()
    total_time = total_end - total_start
    
    print(f"\n总时间: {total_time*1000:.2f} ms ({total_time:.3f} 秒)")
    
    # 多次测试推理时间
    print("\n" + "=" * 60)
    print("推理时间稳定性测试（20次）")
    print("=" * 60)
    
    inference_times = []
    for i in range(20):
        start = time.time()
        _ = model.predict(X_scaled)
        end = time.time()
        inference_times.append((end - start) * 1000)  # 转换为毫秒
    
    print(f"\n推理时间统计（毫秒）:")
    print(f"  平均: {np.mean(inference_times):.2f} ms")
    print(f"  中位数: {np.median(inference_times):.2f} ms")
    print(f"  最小: {np.min(inference_times):.2f} ms")
    print(f"  最大: {np.max(inference_times):.2f} ms")
    print(f"  标准差: {np.std(inference_times):.2f} ms")
    
    print(f"\n前10次推理时间:")
    for i in range(10):
        print(f"  测试 {i+1}: {inference_times[i]:.2f} ms")
    
    # 检查是否是模型包装器的问题
    print("\n" + "=" * 60)
    print("检查模型类型")
    print("=" * 60)
    print(f"模型类: {model.__class__.__name__}")
    print(f"模型模块: {model.__class__.__module__}")
    
    if hasattr(model, 'base_model'):
        print(f"检测到包装器！")
        print(f"基础模型类: {model.base_model.__class__.__name__}")
        
        # 测试基础模型的推理时间
        print("\n测试基础模型推理时间:")
        base_times = []
        for i in range(10):
            start = time.time()
            _ = model.base_model.predict(X_scaled)
            end = time.time()
            base_times.append((end - start) * 1000)
        
        print(f"  基础模型平均推理时间: {np.mean(base_times):.2f} ms")
        print(f"  包装器平均推理时间: {np.mean(inference_times):.2f} ms")
        print(f"  包装器额外开销: {np.mean(inference_times) - np.mean(base_times):.2f} ms")
    
    print("\n" + "=" * 60)
    print("诊断结论")
    print("=" * 60)
    
    avg_inference_ms = np.mean(inference_times)
    
    if avg_inference_ms < 10:
        print(f"✓ 推理时间正常: {avg_inference_ms:.2f} ms")
    elif avg_inference_ms < 100:
        print(f"⚠ 推理时间偏慢: {avg_inference_ms:.2f} ms")
    else:
        print(f"✗ 推理时间异常: {avg_inference_ms:.2f} ms")
    
    if avg_inference_ms > 1000:
        print("\n可能的问题:")
        print("  1. 模型包装器增加了额外开销")
        print("  2. 模型文件损坏或不兼容")
        print("  3. 系统资源不足")
        print("\n建议:")
        print("  1. 检查是否使用了AccuracyReducedMLPWrapper")
        print("  2. 重新训练并保存原始模型")
        print("  3. 检查系统CPU和内存使用情况")
    
    print("=" * 60)


if __name__ == "__main__":
    diagnose_detection_time()
