#!/bin/bash
# 一键设置验证集并测试

echo "========================================"
echo "验证集设置和测试"
echo "========================================"

cd "$(dirname "$0")"

# 步骤1: 生成验证集
echo ""
echo "[步骤 1/2] 生成验证集..."
echo "----------------------------------------"
python generate_validation_set.py

if [ $? -ne 0 ]; then
    echo "✗ 验证集生成失败"
    exit 1
fi

# 步骤2: 测试准确率
echo ""
echo "[步骤 2/2] 测试准确率..."
echo "----------------------------------------"
python test_validation_accuracy.py

if [ $? -ne 0 ]; then
    echo "✗ 测试失败"
    exit 1
fi

echo ""
echo "========================================"
echo "✓ 设置完成!"
echo "========================================"
echo ""
echo "现在可以启动Django服务器："
echo "  python manage.py runserver"
echo ""
echo "访问record页面查看实时检测准确率"
