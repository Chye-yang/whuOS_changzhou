#!/bin/bash
# 清理浏览器缓存和Django缓存

echo "========================================"
echo "清理缓存"
echo "========================================"

cd "$(dirname "$0")"

# 清理Python缓存
echo ""
echo "[1/2] 清理Python缓存..."
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -type f -name "*.pyc" -delete 2>/dev/null
echo "✓ Python缓存已清理"

# 提示清理浏览器缓存
echo ""
echo "[2/2] 浏览器缓存清理提示"
echo "----------------------------------------"
echo "请在浏览器中按以下方式清理缓存："
echo ""
echo "Chrome/Edge:"
echo "  1. 按 Ctrl+Shift+Delete"
echo "  2. 选择'缓存的图片和文件'"
echo "  3. 点击'清除数据'"
echo ""
echo "或者使用硬刷新："
echo "  - Windows: Ctrl+F5 或 Ctrl+Shift+R"
echo "  - Mac: Cmd+Shift+R"
echo ""
echo "========================================"
echo "✓ 完成!"
echo "========================================"
