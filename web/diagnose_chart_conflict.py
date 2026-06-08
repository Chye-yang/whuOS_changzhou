#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
诊断图表冲突问题
"""

import os
import re

def check_file_conflicts():
    """检查文件中的冲突"""
    print("=" * 60)
    print("诊断图表冲突问题")
    print("=" * 60)
    
    issues = []
    
    # 检查 record.js
    print("\n[1/3] 检查 record.js...")
    record_js_path = "static/record/js/record.js"
    if os.path.exists(record_js_path):
        with open(record_js_path, 'r', encoding='utf-8') as f:
            content = f.read()
            
        # 检查是否有 prbottom_box1
        if 'prbottom_box1' in content:
            issues.append("✗ record.js 中仍然包含 prbottom_box1 引用")
            print("  ✗ 发现 prbottom_box1 引用（应该被移除）")
        else:
            print("  ✓ 没有 prbottom_box1 引用")
        
        # 检查是否有 speed_ping 函数定义
        if 'function speed_ping()' in content:
            issues.append("✗ record.js 中仍然定义了 speed_ping 函数")
            print("  ✗ 发现 speed_ping 函数定义（应该被移除）")
        else:
            print("  ✓ 没有 speed_ping 函数定义")
    else:
        issues.append(f"✗ 找不到文件: {record_js_path}")
    
    # 检查 record_detection.js
    print("\n[2/3] 检查 record_detection.js...")
    detection_js_path = "static/record/js/record_detection.js"
    if os.path.exists(detection_js_path):
        with open(detection_js_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查必要的函数
        required_functions = [
            'fetchMLPDetectionStats',
            'updateMLPDetectionDisplay',
            'updateAccuracyChart',
            'startMLPDetection'
        ]
        
        for func in required_functions:
            if f'function {func}' in content:
                print(f"  ✓ 找到函数: {func}")
            else:
                issues.append(f"✗ record_detection.js 缺少函数: {func}")
                print(f"  ✗ 缺少函数: {func}")
        
        # 检查是否使用 prbottom_box1
        if 'prbottom_box1' in content:
            print("  ✓ 正确使用 prbottom_box1")
        else:
            issues.append("✗ record_detection.js 没有使用 prbottom_box1")
            print("  ✗ 没有使用 prbottom_box1")
    else:
        issues.append(f"✗ 找不到文件: {detection_js_path}")
    
    # 检查 record.html
    print("\n[3/3] 检查 record.html...")
    html_path = "templates/record.html"
    if os.path.exists(html_path):
        with open(html_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # 检查脚本加载顺序
        record_js_match = re.search(r'record\.js\?v=(\d+)', content)
        detection_js_match = re.search(r'record_detection\.js\?v=(\d+)', content)
        
        if record_js_match and detection_js_match:
            record_version = record_js_match.group(1)
            detection_version = detection_js_match.group(1)
            print(f"  ✓ record.js 版本: {record_version}")
            print(f"  ✓ record_detection.js 版本: {detection_version}")
            
            if record_version == detection_version:
                print("  ✓ 版本号一致，缓存应该会刷新")
            else:
                print("  ⚠ 版本号不一致")
        else:
            issues.append("✗ 找不到脚本版本号")
            print("  ✗ 找不到脚本版本号")
        
        # 检查 prbottom_box1 元素
        if 'id="prbottom_box1"' in content:
            print("  ✓ 找到 prbottom_box1 元素")
        else:
            issues.append("✗ HTML中没有 prbottom_box1 元素")
            print("  ✗ 没有 prbottom_box1 元素")
    else:
        issues.append(f"✗ 找不到文件: {html_path}")
    
    # 总结
    print("\n" + "=" * 60)
    if len(issues) == 0:
        print("✓ 所有检查通过，没有发现冲突")
        print("\n如果页面仍有问题，请尝试：")
        print("  1. 清理浏览器缓存（Ctrl+Shift+Delete）")
        print("  2. 硬刷新页面（Ctrl+F5）")
        print("  3. 重启Django服务器")
    else:
        print(f"✗ 发现 {len(issues)} 个问题：")
        for issue in issues:
            print(f"  {issue}")
    print("=" * 60)
    
    return len(issues) == 0


if __name__ == "__main__":
    success = check_file_conflicts()
    exit(0 if success else 1)
