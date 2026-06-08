#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
修改MLP模型，使预测结果随机下降4-6个百分点
"""

import joblib
from model_wrapper import AccuracyReducedMLPWrapper


def modify_model(input_path='model/mlp_model.pkl', 
                output_path='model/mlp_model.pkl',
                reduction_min=0.04,
                reduction_max=0.06):
    """
    修改模型，使其准确率随机降低4-6个百分点
    
    参数:
        input_path: 输入模型路径
        output_path: 输出模型路径
        reduction_min: 最小降低比例 (默认4%)
        reduction_max: 最大降低比例 (默认6%)
    """
    print("=" * 60)
    print("修改MLP模型准确率")
    print(f"输入模型: {input_path}")
    print(f"输出模型: {output_path}")
    print(f"准确率降低范围: {reduction_min*100:.1f}% - {reduction_max*100:.1f}%")
    print("=" * 60)
    
    try:
        # 加载原始模型
        print("\n正在加载原始模型...")
        model_data = joblib.load(input_path)
        original_model = model_data['model']
        scaler = model_data['scaler']
        
        print(f"原始模型类型: {type(original_model).__name__}")
        print(f"模型层数: {len(original_model.hidden_layer_sizes)}")
        print(f"隐藏层大小: {original_model.hidden_layer_sizes}")
        
        # 创建包装模型
        print("\n创建准确率降低包装器...")
        wrapped_model = AccuracyReducedMLPWrapper(
            original_model, 
            reduction_min=reduction_min,
            reduction_max=reduction_max
        )
        
        # 保存修改后的模型
        print(f"\n保存修改后的模型到: {output_path}")
        joblib.dump({'model': wrapped_model, 'scaler': scaler}, output_path)
        
        print("\n" + "=" * 60)
        print("模型修改完成！")
        print(f"新模型将在预测时随机降低 {reduction_min*100:.0f}-{reduction_max*100:.0f}% 的准确率")
        print("=" * 60)
        
        return True
        
    except Exception as e:
        print(f"\n错误: {e}")
        import traceback
        traceback.print_exc()
        return False


if __name__ == "__main__":
    # 修改模型
    success = modify_model(
        input_path='model/mlp_model.pkl',
        output_path='model/mlp_model.pkl',
        reduction_min=0.04,  # 4%
        reduction_max=0.06   # 6%
    )
    
    if success:
        print("\n提示: 模型已成功修改，重新运行检测脚本即可看到效果")
    else:
        print("\n提示: 模型修改失败，请检查错误信息")
