#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
准确率测试配置文件
可以根据需要修改这些参数
"""

# ==================== 路径配置 ====================
# 恶意流量包目录
MALICIOUS_PCAP_DIR = "/home/whuserver/桌面/whu/web/data/000-all"

# 正常流量包路径
NORMAL_PCAP_PATH = "/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap"

# 输出目录
OUTPUT_DIR = "./test_results"

# ==================== 文件命名配置 ====================
# 混合流量包名称
MIXED_PCAP_NAME = "mixed_traffic.pcap"

# 检测结果文件名
DETECTION_RESULT_NAME = "detection_result.txt"

# ==================== 检测模型配置 ====================
# 模型路径（如果需要）
MODEL_PATH = "./model"

# 是否使用GPU
USE_GPU = False

# 批处理大小
BATCH_SIZE = 32

# ==================== 其他配置 ====================
# 随机种子（用于可重复性）
RANDOM_SEED = 42

# 是否打印详细日志
VERBOSE = True
