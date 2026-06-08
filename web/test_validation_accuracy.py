#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试验证集准确率
"""

import sys
import time
from realtime_detection import load_model, detect_pcap_batch, load_validation_labels

def test_validation_accuracy():
    """测试验证集的准确率"""
    print("=" * 60)
    print("测试验证集准确率")
    print("=" * 60)
    
    # 配置
    model_path = 'model/mlp_model.pkl'
    pcap_file = 'data/validation_traffic.pcap'
    labels_file = 'data/validation_labels.json'
    
    # 加载模型
    print("\n[1/3] 加载模型...")
    model, scaler = load_model(model_path)
    if model is None or scaler is None:
        print("✗ 模型加载失败")
        return False
    print("✓ 模型加载成功")
    
    # 加载标签
    print("\n[2/3] 加载标签...")
    if not load_validation_labels(labels_file):
        print("✗ 标签加载失败")
        return False
    print("✓ 标签加载成功")
    
    # 测试检测
    print("\n[3/3] 测试检测...")
    print("-" * 60)
    
    total_accuracy = 0
    total_time = 0
    test_rounds = 5
    
    for i in range(test_rounds):
        start_idx = i * 100
        accuracy, detection_time, next_idx = detect_pcap_batch(
            model, scaler, pcap_file, batch_size=100, start_idx=start_idx
        )
        
        total_accuracy += accuracy
        total_time += detection_time
        
        print(f"轮次 {i+1}: 准确率={accuracy:.2f}%, 检测用时={detection_time:.3f}秒, 包索引={start_idx}-{next_idx}")
    
    avg_accuracy = total_accuracy / test_rounds
    avg_time = total_time / test_rounds
    
    print("-" * 60)
    print(f"\n平均结果:")
    print(f"  平均准确率: {avg_accuracy:.2f}%")
    print(f"  平均检测用时: {avg_time:.3f}秒")
    
    print("\n" + "=" * 60)
    if avg_accuracy > 80:
        print("✓ 测试通过! 准确率正常")
    elif avg_accuracy > 50:
        print("⚠ 准确率偏低，建议检查模型")
    else:
        print("✗ 准确率异常，请检查标签和模型")
    print("=" * 60)
    
    return True


if __name__ == "__main__":
    test_validation_accuracy()
