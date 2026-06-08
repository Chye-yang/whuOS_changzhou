#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试 mlp_trained.pkl 模型是否可以正常加载和使用
"""

import os
import joblib

def test_model_loading():
    """测试模型加载"""
    model_path = '/home/whuserver/桌面/whu/web/model/mlp_trained.pkl'
    
    print("=" * 60)
    print("测试 mlp_trained.pkl 模型")
    print("=" * 60)
    
    # 检查文件是否存在
    print(f"\n1. 检查模型文件是否存在...")
    if os.path.exists(model_path):
        print(f"   ✓ 模型文件存在: {model_path}")
        file_size = os.path.getsize(model_path)
        print(f"   文件大小: {file_size / 1024:.2f} KB")
    else:
        print(f"   ✗ 模型文件不存在: {model_path}")
        return False
    
    # 尝试加载模型
    print(f"\n2. 尝试加载模型...")
    try:
        model_data = joblib.load(model_path)
        print(f"   ✓ 模型加载成功")
        
        # 检查模型结构
        if isinstance(model_data, dict):
            print(f"   模型数据类型: 字典")
            print(f"   包含的键: {list(model_data.keys())}")
            
            if 'model' in model_data:
                model = model_data['model']
                print(f"   模型类型: {type(model).__name__}")
                
                # 检查是否是 MLP 模型
                if hasattr(model, 'hidden_layer_sizes'):
                    print(f"   隐藏层结构: {model.hidden_layer_sizes}")
                if hasattr(model, 'n_layers_'):
                    print(f"   层数: {model.n_layers_}")
                if hasattr(model, 'n_iter_'):
                    print(f"   训练迭代次数: {model.n_iter_}")
            
            if 'scaler' in model_data:
                scaler = model_data['scaler']
                print(f"   标准化器类型: {type(scaler).__name__}")
        else:
            print(f"   模型数据类型: {type(model_data).__name__}")
        
        print(f"\n✓ 模型测试通过！")
        print(f"  该模型可以在 record.html 中使用")
        return True
        
    except Exception as e:
        print(f"   ✗ 模型加载失败: {e}")
        return False

if __name__ == "__main__":
    test_model_loading()
