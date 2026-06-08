#!/bin/bash
# 恶意流量检测准确率测试启动脚本

echo "=========================================="
echo "恶意流量检测准确率测试"
echo "=========================================="
echo ""

# 检查Python是否安装
if ! command -v python3 &> /dev/null; then
    echo "[错误] 未找到 Python3，请先安装 Python3"
    exit 1
fi

# 检查依赖
echo "[*] 检查依赖包..."
python3 -c "import scapy; import numpy" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "[!] 缺少依赖包，正在安装..."
    pip3 install scapy numpy
fi

# 运行测试
echo ""
echo "[*] 开始运行准确率测试..."
echo ""
python3 accuracy_test.py

echo ""
echo "[+] 测试完成！"
echo "[+] 结果已保存到 test_results/ 目录"
