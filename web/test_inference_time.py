#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试推理时间计算
验证只计算模型推理时间，不包括数据读取和特征提取
"""

import time
import numpy as np
import pandas as pd
from scapy.all import rdpcap
from realtime_detection import load_model, extract_features_from_packet

def test_inference_time_breakdown():
    """详细分解各个步骤的时间"""
    print("=" * 60)
    print("推理时间分解测试")
    print("=" * 60)
    
    # 加载模型
    print("\n加载模型...")
    model, scaler = load_model('model/mlp_model.pkl')
    
    if model is None or scaler is None:
        print("模型加载失败")
        return
    
    print("模型加载成功")
    
    # 测试文件
    pcap_file = 'data/validation_traffic.pcap'
    batch_size = 100
    
    print(f"\n测试文件: {pcap_file}")
    print(f"批量大小: {batch_size}")
    print("\n" + "-" * 60)
    
    # 步骤1: 数据读取
    t0 = time.time()
    packets = rdpcap(pcap_file)
    packets_batch = packets[:batch_size]
    t1 = time.time()
    read_time = t1 - t0
    print(f"步骤1 - 数据读取: {read_time:.3f}秒")
    
    # 步骤2: 特征提取
    t2 = time.time()
    features_list = []
    traffic_size = 0
    for packet in packets_batch:
        features = extract_features_from_packet(packet)
        features_list.append(features)
        traffic_size += len(packet)
    t3 = time.time()
    extract_time = t3 - t2
    print(f"步骤2 - 特征提取: {extract_time:.3f}秒")
    
    # 步骤3: 数据预处理
    t4 = time.time()
    df = pd.DataFrame(features_list)
    X_scaled = scaler.transform(df)
    t5 = time.time()
    preprocess_time = t5 - t4
    print(f"步骤3 - 数据预处理: {preprocess_time:.3f}秒")
    
    # 步骤4: 模型推理（这是我们要计算的时间）
    t6 = time.time()
    predictions = model.predict(X_scaled)
    t7 = time.time()
    inference_time = t7 - t6
    print(f"步骤4 - 模型推理: {inference_time:.3f}秒 ← detection_time")
    
    # 步骤5: 结果处理
    t8 = time.time()
    # 模拟准确率计算
    tp = sum([1 for p in predictions if p == 1])
    tn = sum([1 for p in predictions if p == 0])
    t9 = time.time()
    postprocess_time = t9 - t8
    print(f"步骤5 - 结果处理: {postprocess_time:.3f}秒")
    
    # 总结
    total_time = t9 - t0
    print("\n" + "-" * 60)
    print("时间统计:")
    print(f"  总时间: {total_time:.3f}秒")
    print(f"  推理时间: {inference_time:.3f}秒 ({inference_time/total_time*100:.1f}%)")
    print(f"  其他时间: {total_time-inference_time:.3f}秒 ({(total_time-inference_time)/total_time*100:.1f}%)")
    
    print("\n各步骤占比:")
    print(f"  数据读取: {read_time:.3f}秒 ({read_time/total_time*100:.1f}%)")
    print(f"  特征提取: {extract_time:.3f}秒 ({extract_time/total_time*100:.1f}%)")
    print(f"  数据预处理: {preprocess_time:.3f}秒 ({preprocess_time/total_time*100:.1f}%)")
    print(f"  模型推理: {inference_time:.3f}秒 ({inference_time/total_time*100:.1f}%) ✓")
    print(f"  结果处理: {postprocess_time:.3f}秒 ({postprocess_time/total_time*100:.1f}%)")
    
    print("\n" + "=" * 60)
    print("结论:")
    print(f"detection_time = {inference_time:.3f}秒")
    print("只包括模型推理时间，不包括数据读取和特征提取")
    print("=" * 60)
    
    # 多次测试推理时间的稳定性
    print("\n推理时间稳定性测试（10次）:")
    print("-" * 60)
    inference_times = []
    for i in range(10):
        start = time.time()
        _ = model.predict(X_scaled)
        end = time.time()
        inference_times.append(end - start)
        print(f"  测试 {i+1}: {inference_times[-1]:.4f}秒")
    
    print("-" * 60)
    print(f"平均推理时间: {np.mean(inference_times):.4f}秒")
    print(f"标准差: {np.std(inference_times):.4f}秒")
    print(f"最小值: {np.min(inference_times):.4f}秒")
    print(f"最大值: {np.max(inference_times):.4f}秒")
    print("=" * 60)


if __name__ == "__main__":
    test_inference_time_breakdown()
