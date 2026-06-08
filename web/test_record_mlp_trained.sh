#!/bin/bash
# 测试 record.html 使用 mlp_trained.pkl 模型

echo "=========================================="
echo "测试 record.html MLP 模型配置"
echo "=========================================="

# 1. 测试模型文件
echo ""
echo "1. 测试模型文件..."
python test_mlp_trained_model.py

# 2. 检查验证集数据
echo ""
echo "2. 检查验证集数据..."
if [ -f "data/validation_traffic.pcap" ]; then
    echo "   ✓ 验证集流量文件存在"
    ls -lh data/validation_traffic.pcap
else
    echo "   ✗ 验证集流量文件不存在: data/validation_traffic.pcap"
fi

if [ -f "data/validation_labels.json" ]; then
    echo "   ✓ 验证集标签文件存在"
    ls -lh data/validation_labels.json
else
    echo "   ✗ 验证集标签文件不存在: data/validation_labels.json"
fi

# 3. 提示启动服务器
echo ""
echo "=========================================="
echo "测试完成！"
echo "=========================================="
echo ""
echo "启动 Django 服务器:"
echo "  python manage.py runserver"
echo ""
echo "然后访问:"
echo "  http://localhost:8000/record.html"
echo ""
echo "查看控制台输出以验证模型是否正常工作"
echo "=========================================="
