#!/bin/bash
# 启动实时MLP检测脚本

cd "$(dirname "$0")"

# 激活conda环境
source /home/whuserver/anaconda3/bin/activate whu13

# 运行实时检测
echo "启动实时MLP恶意流量检测..."
python realtime_detection.py
