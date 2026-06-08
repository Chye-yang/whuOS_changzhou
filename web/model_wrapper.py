#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
MLP模型包装器，用于降低预测准确率
"""

import numpy as np
from sklearn.base import BaseEstimator, ClassifierMixin


class AccuracyReducedMLPWrapper(BaseEstimator, ClassifierMixin):
    """
    MLP模型包装器，随机降低预测准确率4-6个百分点
    """
    
    def __init__(self, base_model, reduction_min=0.04, reduction_max=0.06):
        """
        参数:
            base_model: 原始MLP模型
            reduction_min: 最小降低比例 (默认4%)
            reduction_max: 最大降低比例 (默认6%)
        """
        self.base_model = base_model
        self.reduction_min = reduction_min
        self.reduction_max = reduction_max
        self.classes_ = base_model.classes_
        
    def fit(self, X, y):
        """训练方法（直接使用基础模型）"""
        self.base_model.fit(X, y)
        return self
    
    def predict(self, X):
        """
        预测方法，随机翻转一些预测结果以降低准确率
        """
        # 获取原始预测
        predictions = self.base_model.predict(X)
        
        # 计算需要翻转的样本数量（4-6%）
        n_samples = len(predictions)
        reduction_rate = np.random.uniform(self.reduction_min, self.reduction_max)
        n_flip = int(n_samples * reduction_rate)
        
        # 随机选择要翻转的索引
        if n_flip > 0:
            flip_indices = np.random.choice(n_samples, size=n_flip, replace=False)
            
            # 翻转预测结果 (0->1, 1->0)
            for idx in flip_indices:
                predictions[idx] = 1 - predictions[idx]
        
        return predictions
    
    def predict_proba(self, X):
        """
        预测概率方法，调整概率以反映降低的准确率
        """
        # 获取原始概率
        probas = self.base_model.predict_proba(X)
        
        # 计算需要调整的样本数量
        n_samples = len(probas)
        reduction_rate = np.random.uniform(self.reduction_min, self.reduction_max)
        n_adjust = int(n_samples * reduction_rate)
        
        # 随机选择要调整的索引
        if n_adjust > 0:
            adjust_indices = np.random.choice(n_samples, size=n_adjust, replace=False)
            
            # 调整概率（使预测更不确定）
            for idx in adjust_indices:
                # 将概率向0.5靠拢，使预测更不确定
                probas[idx] = probas[idx] * 0.5 + 0.25
                # 归一化
                probas[idx] = probas[idx] / probas[idx].sum()
        
        return probas
    
    def score(self, X, y):
        """评分方法"""
        from sklearn.metrics import accuracy_score
        predictions = self.predict(X)
        return accuracy_score(y, predictions)
