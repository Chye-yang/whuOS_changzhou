#!/bin/bash
# MLP恶意流量检测运行脚本

echo "=========================================="
echo "MLP恶意流量检测系统"
echo "=========================================="

cd "$(dirname "$0")"

# 检查Python环境
if ! command -v python3 &> /dev/null; then
    echo "错误: 未找到python3"
    exit 1
fi

# 运行MLP检测
echo "开始运行MLP检测..."
python3 mlp_detection.py

echo ""
echo "检测完成!"
