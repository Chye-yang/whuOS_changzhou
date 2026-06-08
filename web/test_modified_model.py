#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试修改后的模型，验证准确率是否降低
"""

import joblib
import numpy as np
from sklearn.datasets import make_classification
from sklearn.metrics import accuracy_score

def test_model(model_path='model/mlp_model.pkl', n_tests=5):
    """
    测试修改后的模型
    """
    print("=" * 60)
    print("测试修改后的MLP模型")
    print(f"模型路径: {model_path}")
    print("=" * 60)
    
    try:
        # 加载模型
        print("\n加载模型...")
        model_data = joblib.load(model_path)
        model = model_data['model']
        scaler = model_data['scaler']
        
        print(f"模型类型: {type(model).__name__}")
        
        # 生成测试数据
        print("\n生成测试数据...")
        X_test, y_test = make_classification(
            n_samples=1000,
            n_features=14,  # 与训练时的特征数一致
            n_informative=10,
            n_redundant=2,
            n_classes=2,
            random_state=42
        )
        
        # 标准化
        X_test_scaled = scaler.transform(X_test)
        
        # 多次测试以观察随机性
        print(f"\n进行 {n_tests} 次预测测试...")
        print("-" * 60)
        
        accuracies = []
        for i in range(n_tests):
            predictions = model.predict(X_test_scaled)
            accuracy = accuracy_score(y_test, predictions) * 100
            accuracies.append(accuracy)
            print(f"测试 {i+1}: 准确率 = {accuracy:.2f}%")
        
        print("-" * 60)
        print(f"\n统计结果:")
        print(f"  平均准确率: {np.mean(accuracies):.2f}%")
        print(f"  最高准确率: {np.max(accuracies):.2f}%")
        print(f"  最低准确率: {np.min(accuracies):.2f}%")
        print(f"  标准差: {np.std(accuracies):.2f}%")
        print(f"  准确率范围: {np.max(accuracies) - np.min(accuracies):.2f}%")
        
        print("\n" + "=" * 60)
        print("测试完成！")
        print("注意: 每次预测的准确率会随机降低4-6个百分点")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    test_model(n_tests=5)
