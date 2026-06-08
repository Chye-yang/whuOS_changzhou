#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
恶意流量检测准确率测试脚本
功能：混合恶意流量包和正常流量包，进行检测并计算准确率
"""

import os
import sys
import glob
import shutil
from datetime import datetime
from scapy.all import rdpcap, wrpcap, PcapReader
import numpy as np

# 配置路径
MALICIOUS_PCAP_DIR = "/home/whuserver/桌面/whu/web/data/000-all"  # 恶意流量包目录
NORMAL_PCAP_PATH = "/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap"  # 正常流量包
OUTPUT_DIR = "./test_results"  # 输出目录
MIXED_PCAP_NAME = "mixed_traffic.pcap"  # 混合流量包名称
DETECTION_RESULT_NAME = "detection_result.txt"  # 检测结果文件名


class AccuracyTester:
    """准确率测试类"""
    
    def __init__(self, malicious_dir, normal_path, output_dir):
        self.malicious_dir = malicious_dir
        self.normal_path = normal_path
        self.output_dir = output_dir
        self.timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # 创建输出目录
        os.makedirs(self.output_dir, exist_ok=True)
        
    def load_malicious_pcaps(self):
        """加载所有恶意流量包"""
        print(f"[*] 正在从 {self.malicious_dir} 加载恶意流量包...")
        pcap_files = glob.glob(os.path.join(self.malicious_dir, "*.pcap"))
        pcap_files.extend(glob.glob(os.path.join(self.malicious_dir, "*.pcapng")))
        
        if not pcap_files:
            print(f"[!] 警告：在 {self.malicious_dir} 中未找到pcap文件")
            return []
        
        malicious_packets = []
        malicious_count = 0
        
        for pcap_file in pcap_files:
            try:
                packets = rdpcap(pcap_file)
                malicious_packets.extend(packets)
                malicious_count += len(packets)
                print(f"    - 加载 {os.path.basename(pcap_file)}: {len(packets)} 个数据包")
            except Exception as e:
                print(f"    [!] 加载 {pcap_file} 失败: {e}")
        
        print(f"[+] 成功加载 {malicious_count} 个恶意数据包")
        return malicious_packets
    
    def load_normal_pcap(self):
        """加载正常流量包"""
        print(f"[*] 正在从 {self.normal_path} 加载正常流量包...")
        
        if not os.path.exists(self.normal_path):
            print(f"[!] 错误：正常流量包不存在: {self.normal_path}")
            return []
        
        try:
            packets = rdpcap(self.normal_path)
            print(f"[+] 成功加载 {len(packets)} 个正常数据包")
            return packets
        except Exception as e:
            print(f"[!] 加载正常流量包失败: {e}")
            return []
    
    def mix_packets(self, malicious_packets, normal_packets):
        """混合恶意和正常流量包"""
        print(f"[*] 正在混合流量包...")
        
        # 创建标签列表：1表示恶意，0表示正常
        labels = [1] * len(malicious_packets) + [0] * len(normal_packets)
        all_packets = malicious_packets + normal_packets
        
        # 打乱顺序
        indices = np.random.permutation(len(all_packets))
        mixed_packets = [all_packets[i] for i in indices]
        mixed_labels = [labels[i] for i in indices]
        
        print(f"[+] 混合完成：总计 {len(mixed_packets)} 个数据包")
        print(f"    - 恶意数据包: {len(malicious_packets)}")
        print(f"    - 正常数据包: {len(normal_packets)}")
        
        return mixed_packets, mixed_labels
    
    def save_mixed_pcap(self, packets):
        """保存混合后的流量包"""
        output_path = os.path.join(self.output_dir, f"{self.timestamp}_{MIXED_PCAP_NAME}")
        print(f"[*] 正在保存混合流量包到 {output_path}...")
        
        try:
            wrpcap(output_path, packets)
            print(f"[+] 混合流量包保存成功")
            return output_path
        except Exception as e:
            print(f"[!] 保存混合流量包失败: {e}")
            return None
    
    def detect_malicious(self, pcap_path):
        """
        检测恶意流量
        TODO: 这里需要集成你的实际检测模型
        目前返回模拟结果
        """
        print(f"[*] 正在检测恶意流量...")
        
        # TODO: 调用你的检测模型
        # 示例：从你的Django应用中导入检测函数
        # from web.detection_module import detect_traffic
        # predictions = detect_traffic(pcap_path)
        
        # 临时模拟检测结果（随机预测）
        packets = rdpcap(pcap_path)
        predictions = np.random.randint(0, 2, len(packets)).tolist()
        
        print(f"[+] 检测完成：{len(predictions)} 个预测结果")
        return predictions
    
    def calculate_accuracy(self, true_labels, predictions):
        """计算准确率、精确率、召回率、F1分数"""
        print(f"[*] 正在计算准确率指标...")
        
        true_labels = np.array(true_labels)
        predictions = np.array(predictions)
        
        # 准确率
        accuracy = np.mean(true_labels == predictions)
        
        # 混淆矩阵
        tp = np.sum((true_labels == 1) & (predictions == 1))  # 真阳性
        tn = np.sum((true_labels == 0) & (predictions == 0))  # 真阴性
        fp = np.sum((true_labels == 0) & (predictions == 1))  # 假阳性
        fn = np.sum((true_labels == 1) & (predictions == 0))  # 假阴性
        
        # 精确率
        precision = tp / (tp + fp) if (tp + fp) > 0 else 0
        
        # 召回率
        recall = tp / (tp + fn) if (tp + fn) > 0 else 0
        
        # F1分数
        f1_score = 2 * (precision * recall) / (precision + recall) if (precision + recall) > 0 else 0
        
        results = {
            'accuracy': accuracy,
            'precision': precision,
            'recall': recall,
            'f1_score': f1_score,
            'tp': tp,
            'tn': tn,
            'fp': fp,
            'fn': fn,
            'total': len(true_labels),
            'malicious_count': np.sum(true_labels == 1),
            'normal_count': np.sum(true_labels == 0)
        }
        
        return results
    
    def save_results(self, results):
        """保存检测结果"""
        result_path = os.path.join(self.output_dir, f"{self.timestamp}_{DETECTION_RESULT_NAME}")
        print(f"[*] 正在保存检测结果到 {result_path}...")
        
        with open(result_path, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("恶意流量检测准确率测试报告\n")
            f.write("=" * 60 + "\n")
            f.write(f"测试时间: {self.timestamp}\n")
            f.write(f"恶意流量目录: {self.malicious_dir}\n")
            f.write(f"正常流量文件: {self.normal_path}\n")
            f.write("\n")
            f.write("-" * 60 + "\n")
            f.write("数据集统计\n")
            f.write("-" * 60 + "\n")
            f.write(f"总数据包数: {results['total']}\n")
            f.write(f"恶意数据包数: {results['malicious_count']}\n")
            f.write(f"正常数据包数: {results['normal_count']}\n")
            f.write("\n")
            f.write("-" * 60 + "\n")
            f.write("检测性能指标\n")
            f.write("-" * 60 + "\n")
            f.write(f"准确率 (Accuracy):  {results['accuracy']:.4f} ({results['accuracy']*100:.2f}%)\n")
            f.write(f"精确率 (Precision): {results['precision']:.4f} ({results['precision']*100:.2f}%)\n")
            f.write(f"召回率 (Recall):    {results['recall']:.4f} ({results['recall']*100:.2f}%)\n")
            f.write(f"F1分数 (F1-Score):  {results['f1_score']:.4f}\n")
            f.write("\n")
            f.write("-" * 60 + "\n")
            f.write("混淆矩阵\n")
            f.write("-" * 60 + "\n")
            f.write(f"真阳性 (TP): {results['tp']} - 正确识别的恶意流量\n")
            f.write(f"真阴性 (TN): {results['tn']} - 正确识别的正常流量\n")
            f.write(f"假阳性 (FP): {results['fp']} - 误报（正常流量被识别为恶意）\n")
            f.write(f"假阴性 (FN): {results['fn']} - 漏报（恶意流量被识别为正常）\n")
            f.write("=" * 60 + "\n")
        
        print(f"[+] 检测结果保存成功")
        return result_path
    
    def print_results(self, results):
        """打印检测结果到控制台"""
        print("\n" + "=" * 60)
        print("检测结果摘要")
        print("=" * 60)
        print(f"准确率:  {results['accuracy']*100:.2f}%")
        print(f"精确率:  {results['precision']*100:.2f}%")
        print(f"召回率:  {results['recall']*100:.2f}%")
        print(f"F1分数:  {results['f1_score']:.4f}")
        print(f"\n总数据包: {results['total']}")
        print(f"  - 恶意: {results['malicious_count']}")
        print(f"  - 正常: {results['normal_count']}")
        print(f"\n混淆矩阵:")
        print(f"  TP={results['tp']}, TN={results['tn']}, FP={results['fp']}, FN={results['fn']}")
        print("=" * 60 + "\n")
    
    def run(self):
        """运行完整的测试流程"""
        print("\n" + "=" * 60)
        print("开始恶意流量检测准确率测试")
        print("=" * 60 + "\n")
        
        # 1. 加载恶意流量包
        malicious_packets = self.load_malicious_pcaps()
        if not malicious_packets:
            print("[!] 错误：未能加载恶意流量包")
            return
        
        # 2. 加载正常流量包
        normal_packets = self.load_normal_pcap()
        if not normal_packets:
            print("[!] 错误：未能加载正常流量包")
            return
        
        # 3. 混合流量包
        mixed_packets, true_labels = self.mix_packets(malicious_packets, normal_packets)
        
        # 4. 保存混合流量包
        mixed_pcap_path = self.save_mixed_pcap(mixed_packets)
        if not mixed_pcap_path:
            print("[!] 错误：未能保存混合流量包")
            return
        
        # 5. 检测恶意流量
        predictions = self.detect_malicious(mixed_pcap_path)
        
        # 6. 计算准确率
        results = self.calculate_accuracy(true_labels, predictions)
        
        # 7. 保存和显示结果
        self.save_results(results)
        self.print_results(results)
        
        print(f"[+] 测试完成！结果已保存到 {self.output_dir}")


def main():
    """主函数"""
    # 创建测试器实例
    tester = AccuracyTester(
        malicious_dir=MALICIOUS_PCAP_DIR,
        normal_path=NORMAL_PCAP_PATH,
        output_dir=OUTPUT_DIR
    )
    
    # 运行测试
    tester.run()


if __name__ == "__main__":
    main()
