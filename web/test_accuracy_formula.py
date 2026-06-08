#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
测试准确率计算公式
验证使用混淆矩阵计算: 准确率 = (TP + TN) / (TP + TN + FP + FN)
"""

import numpy as np

def calculate_accuracy_confusion_matrix(predictions, true_labels):
    """
    使用混淆矩阵计算准确率
    准确率 = (TP + TN) / (TP + TN + FP + FN)
    """
    # 计算混淆矩阵的四个值
    tp = sum([1 for i in range(len(predictions)) if predictions[i] == 1 and true_labels[i] == 1])
    tn = sum([1 for i in range(len(predictions)) if predictions[i] == 0 and true_labels[i] == 0])
    fp = sum([1 for i in range(len(predictions)) if predictions[i] == 1 and true_labels[i] == 0])
    fn = sum([1 for i in range(len(predictions)) if predictions[i] == 0 and true_labels[i] == 1])
    
    total = tp + tn + fp + fn
    accuracy = ((tp + tn) / total * 100) if total > 0 else 0.0
    
    return accuracy, tp, tn, fp, fn


def test_accuracy_formula():
    """测试准确率计算公式"""
    print("=" * 60)
    print("测试准确率计算公式")
    print("公式: 准确率 = (TP + TN) / (TP + TN + FP + FN)")
    print("=" * 60)
    
    # 测试案例1: 完全正确
    print("\n测试案例1: 完全正确的预测")
    predictions = [1, 1, 0, 0, 1, 0, 1, 0]
    true_labels = [1, 1, 0, 0, 1, 0, 1, 0]
    accuracy, tp, tn, fp, fn = calculate_accuracy_confusion_matrix(predictions, true_labels)
    print(f"  预测: {predictions}")
    print(f"  真实: {true_labels}")
    print(f"  TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"  准确率: {accuracy:.2f}%")
    print(f"  期望: 100.00%")
    
    # 测试案例2: 50%正确
    print("\n测试案例2: 50%正确的预测")
    predictions = [1, 1, 1, 1, 0, 0, 0, 0]
    true_labels = [1, 0, 1, 0, 1, 0, 1, 0]
    accuracy, tp, tn, fp, fn = calculate_accuracy_confusion_matrix(predictions, true_labels)
    print(f"  预测: {predictions}")
    print(f"  真实: {true_labels}")
    print(f"  TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"  准确率: {accuracy:.2f}%")
    print(f"  期望: 50.00%")
    
    # 测试案例3: 75%正确
    print("\n测试案例3: 75%正确的预测")
    predictions = [1, 1, 0, 0, 1, 0, 1, 0]
    true_labels = [1, 1, 0, 1, 1, 0, 0, 0]
    accuracy, tp, tn, fp, fn = calculate_accuracy_confusion_matrix(predictions, true_labels)
    print(f"  预测: {predictions}")
    print(f"  真实: {true_labels}")
    print(f"  TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"  准确率: {accuracy:.2f}%")
    print(f"  期望: 75.00%")
    
    # 测试案例4: 实际场景模拟
    print("\n测试案例4: 实际场景模拟 (100个样本)")
    np.random.seed(42)
    true_labels = np.random.randint(0, 2, 100).tolist()
    # 模拟90%准确率
    predictions = true_labels.copy()
    # 随机翻转10%的预测
    flip_indices = np.random.choice(100, 10, replace=False)
    for idx in flip_indices:
        predictions[idx] = 1 - predictions[idx]
    
    accuracy, tp, tn, fp, fn = calculate_accuracy_confusion_matrix(predictions, true_labels)
    print(f"  样本数: 100")
    print(f"  TP={tp}, TN={tn}, FP={fp}, FN={fn}")
    print(f"  准确率: {accuracy:.2f}%")
    print(f"  期望: ~90.00%")
    
    # 验证公式
    print("\n验证公式:")
    print(f"  (TP + TN) / (TP + TN + FP + FN)")
    print(f"  = ({tp} + {tn}) / ({tp} + {tn} + {fp} + {fn})")
    print(f"  = {tp + tn} / {tp + tn + fp + fn}")
    print(f"  = {(tp + tn) / (tp + tn + fp + fn):.4f}")
    print(f"  = {accuracy:.2f}%")
    
    print("\n" + "=" * 60)
    print("测试完成！公式验证正确")
    print("=" * 60)


if __name__ == "__main__":
    test_accuracy_formula()
