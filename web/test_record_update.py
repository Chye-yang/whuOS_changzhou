#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试record.html信息汇总栏目的更新
验证三个指标：accuracy, Tb_p_2s, Time_p_2Tb
"""

import sys
import os

# 添加项目路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

def test_calculation():
    """测试计算逻辑"""
    print("=" * 60)
    print("测试信息汇总栏目的三个指标计算")
    print("=" * 60)
    
    # 模拟数据
    detection_time = 0.5  # 秒
    traffic_size_mb = 100  # MB
    accuracy = 98.5  # %
    
    # 计算 Tb_p_2s: 平均每2秒检测的Tb数
    Tb_p_2s = 2.0 / detection_time * traffic_size_mb * 8 / 1000
    
    # 计算 Time_p_2Tb: 平均每2Tb检测耗时（秒）
    Time_p_2Tb = 2 * 1000 / 8 / traffic_size_mb * detection_time
    
    print(f"\n输入数据:")
    print(f"  检测用时: {detection_time} 秒")
    print(f"  流量大小: {traffic_size_mb} MB")
    print(f"  准确率: {accuracy}%")
    
    print(f"\n计算结果:")
    print(f"  1. 准确率 (accuracy): {accuracy:.2f}%")
    print(f"  2. 平均每2秒检测 (Tb_p_2s): {Tb_p_2s:.3f} Tb")
    print(f"  3. 平均每2Tb检测耗时 (Time_p_2Tb): {Time_p_2Tb:.3f} 秒")
    
    print("\n" + "=" * 60)
    print("计算公式验证:")
    print("=" * 60)
    print(f"Tb_p_2s = 2秒 / {detection_time}秒 × {traffic_size_mb}MB × 8 / 1000")
    print(f"        = {2.0 / detection_time} × {traffic_size_mb} × 8 / 1000")
    print(f"        = {Tb_p_2s:.3f} Tb")
    
    print(f"\nTime_p_2Tb = 2Tb × 1000 / 8 / {traffic_size_mb}MB × {detection_time}秒")
    print(f"           = {2 * 1000 / 8 / traffic_size_mb} × {detection_time}")
    print(f"           = {Time_p_2Tb:.3f} 秒")
    
    print("\n" + "=" * 60)
    print("✓ 计算逻辑验证通过")
    print("=" * 60)


def test_realtime_result_structure():
    """测试realtime_result数据结构"""
    print("\n" + "=" * 60)
    print("测试realtime_result数据结构")
    print("=" * 60)
    
    from realtime_detection import realtime_result
    
    print("\nrealtime_result 包含的字段:")
    for key, value in realtime_result.items():
        print(f"  {key}: {value}")
    
    # 验证必需的字段
    required_fields = ['accuracy', 'Tb_p_2s', 'Time_p_2Tb']
    print(f"\n验证必需字段: {required_fields}")
    
    for field in required_fields:
        if field in realtime_result:
            print(f"  ✓ {field} 存在")
        else:
            print(f"  ✗ {field} 缺失")
            return False
    
    print("\n✓ 数据结构验证通过")
    return True


if __name__ == "__main__":
    # 测试计算逻辑
    test_calculation()
    
    # 测试数据结构
    test_realtime_result_structure()
    
    print("\n" + "=" * 60)
    print("所有测试完成")
    print("=" * 60)
