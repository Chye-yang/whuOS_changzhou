#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
检查模型类型
"""

import joblib
import sys

def check_model():
    """检查模型类型"""
    model_path = 'model/mlp_model.pkl'
    
    print("=" * 60)
    print("检查模型类型")
    print(f"模型路径: {model_path}")
    print("=" * 60)
    
    try:
        # 加载模型
        print("\n加载模型...")
        model_data = joblib.load(model_path)
        
        model = model_data['model']
        scaler = model_data['scaler']
        
        print(f"\n模型信息:")
        print(f"  模型类: {model.__class__.__name__}")
        print(f"  模型模块: {model.__class__.__module__}")
        print(f"  模型类型: {type(model)}")
        
        print(f"\n标准化器信息:")
        print(f"  标准化器类: {scaler.__class__.__name__}")
        
        # 检查是否是包装器
        if hasattr(model, 'base_model'):
            print(f"\n⚠ 检测到模型包装器！")
            print(f"  基础模型类: {model.base_model.__class__.__name__}")
            print(f"  包装器类: {model.__class__.__name__}")
            
            if hasattr(model, 'reduction_min') and hasattr(model, 'reduction_max'):
                print(f"  准确率降低范围: {model.reduction_min*100:.0f}% - {model.reduction_max*100:.0f}%")
            
            print("\n问题分析:")
            print("  包装器的predict方法会:")
            print("  1. 调用基础模型的predict")
            print("  2. 随机翻转一些预测结果")
            print("  这会增加推理时间！")
            
            print("\n解决方案:")
            print("  方案1: 在代码中降低准确率，而不是在模型中")
            print("  方案2: 重新训练原始模型")
            
        else:
            print(f"\n✓ 模型是原始MLP模型，没有包装器")
            
            if hasattr(model, 'hidden_layer_sizes'):
                print(f"\n模型结构:")
                print(f"  隐藏层: {model.hidden_layer_sizes}")
                print(f"  激活函数: {model.activation}")
                print(f"  求解器: {model.solver}")
        
        print("\n" + "=" * 60)
        
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    check_model()
