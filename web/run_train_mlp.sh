#!/bin/bash
# MLP模型训练脚本

echo "=========================================="
echo "MLP恶意流量检测模型训练"
echo "=========================================="
echo ""

# 切换到web目录
cd "$(dirname "$0")"

# 激活虚拟环境（如果存在）
if [ -d "venv" ]; then
    echo "激活虚拟环境..."
    source venv/bin/activate
fi

# 运行训练脚本
echo "开始训练模型..."
echo ""
python train_mlp_model.py

echo ""
echo "训练完成!"
