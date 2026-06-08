#!/bin/bash
# 生成验证集脚本

echo "================================"
echo "生成验证集"
echo "================================"

cd "$(dirname "$0")"

# 检查Python环境
if ! command -v python &> /dev/null; then
    echo "错误: 未找到Python"
    exit 1
fi

# 运行生成脚本
python generate_validation_set.py

echo ""
echo "================================"
echo "完成!"
echo "================================"
