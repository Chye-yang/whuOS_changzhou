#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
MLP恶意流量检测系统
"""

import os
import time
import glob
import numpy as np
import pandas as pd
from scapy.all import rdpcap, wrpcap, IP, TCP, UDP
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import joblib
import warnings
warnings.filterwarnings('ignore')

# 全局变量存储检测结果
detection_result = {
    'accuracy_rate': 0.0,
    'detection_time': 0.0
}

def extract_features_from_packet(packet):
    """从单个数据包提取特征"""
    features = {}
    
    try:
        # 基本特征
        features['packet_length'] = len(packet)
        features['has_ip'] = 1 if IP in packet else 0
        features['has_tcp'] = 1 if TCP in packet else 0
        features['has_udp'] = 1 if UDP in packet else 0
        
        # IP层特征
        if IP in packet:
            features['ip_len'] = packet[IP].len
            features['ip_ttl'] = packet[IP].ttl
            features['ip_proto'] = packet[IP].proto
        else:
            features['ip_len'] = 0
            features['ip_ttl'] = 0
            features['ip_proto'] = 0
        
        # TCP层特征
        if TCP in packet:
            features['tcp_sport'] = packet[TCP].sport
            features['tcp_dport'] = packet[TCP].dport
            features['tcp_flags'] = int(packet[TCP].flags)
            features['tcp_window'] = packet[TCP].window
        else:
            features['tcp_sport'] = 0
            features['tcp_dport'] = 0
            features['tcp_flags'] = 0
            features['tcp_window'] = 0
        
        # UDP层特征
        if UDP in packet:
            features['udp_sport'] = packet[UDP].sport
            features['udp_dport'] = packet[UDP].dport
            features['udp_len'] = packet[UDP].len
        else:
            features['udp_sport'] = 0
            features['udp_dport'] = 0
            features['udp_len'] = 0
            
    except Exception as e:
        # 如果提取失败，返回默认值
        for key in ['packet_length', 'has_ip', 'has_tcp', 'has_udp', 'ip_len', 
                    'ip_ttl', 'ip_proto', 'tcp_sport', 'tcp_dport', 'tcp_flags',
                    'tcp_window', 'udp_sport', 'udp_dport', 'udp_len']:
            if key not in features:
                features[key] = 0
    
    return features


def load_and_extract_features(pcap_file, label, max_packets=1000):
    """从pcap文件加载并提取特征"""
    print(f"正在处理: {pcap_file}")
    features_list = []
    labels_list = []
    
    try:
        packets = rdpcap(pcap_file)
        count = 0
        for packet in packets:
            if count >= max_packets:
                break
            features = extract_features_from_packet(packet)
            features_list.append(features)
            labels_list.append(label)
            count += 1
        print(f"  提取了 {count} 个数据包的特征")
    except Exception as e:
        print(f"  错误: {e}")
    
    return features_list, labels_list


def merge_pcap_files(malicious_dir, normal_pcap, output_file, max_files=50):
    """混合恶意流量和正常流量"""
    print("\n=== 开始混合流量 ===")
    
    # 获取所有恶意流量文件
    malicious_files = glob.glob(os.path.join(malicious_dir, "*.pcap"))
    print(f"找到 {len(malicious_files)} 个恶意流量文件")
    
    # 限制文件数量以加快处理速度
    if len(malicious_files) > max_files:
        malicious_files = malicious_files[:max_files]
        print(f"限制处理前 {max_files} 个文件")
    
    all_packets = []
    
    # 读取恶意流量
    for mal_file in malicious_files:
        try:
            packets = rdpcap(mal_file)
            all_packets.extend(packets[:100])  # 每个文件取100个包
        except Exception as e:
            print(f"读取 {mal_file} 失败: {e}")
    
    print(f"恶意流量包数量: {len(all_packets)}")
    
    # 读取正常流量
    try:
        normal_packets = rdpcap(normal_pcap)
        all_packets.extend(normal_packets[:len(all_packets)])  # 保持1:1比例
        print(f"正常流量包数量: {len(normal_packets[:len(all_packets)])}")
    except Exception as e:
        print(f"读取正常流量失败: {e}")
    
    # 保存混合流量
    print(f"总包数量: {len(all_packets)}")
    wrpcap(output_file, all_packets)
    print(f"混合流量已保存到: {output_file}")
    
    return len(malicious_files)


def prepare_dataset(malicious_dir, normal_pcap, max_mal_files=50, max_packets_per_file=200):
    """准备训练数据集"""
    print("\n=== 准备数据集 ===")
    
    all_features = []
    all_labels = []
    
    # 处理恶意流量
    malicious_files = glob.glob(os.path.join(malicious_dir, "*.pcap"))
    if len(malicious_files) > max_mal_files:
        malicious_files = malicious_files[:max_mal_files]
    
    print(f"处理 {len(malicious_files)} 个恶意流量文件...")
    for mal_file in malicious_files:
        features, labels = load_and_extract_features(mal_file, label=1, max_packets=max_packets_per_file)
        all_features.extend(features)
        all_labels.extend(labels)
    
    malicious_count = len(all_labels)
    print(f"恶意流量样本数: {malicious_count}")
    
    # 处理正常流量
    print(f"处理正常流量文件...")
    features, labels = load_and_extract_features(normal_pcap, label=0, max_packets=malicious_count)
    all_features.extend(features)
    all_labels.extend(labels)
    
    print(f"正常流量样本数: {len(labels)}")
    print(f"总样本数: {len(all_labels)}")
    
    # 转换为DataFrame
    df = pd.DataFrame(all_features)
    df['label'] = all_labels
    
    return df


def train_mlp_model(df, model_path='web/model/mlp_model.pkl'):
    """训练MLP模型"""
    print("\n=== 训练MLP模型 ===")
    
    # 分离特征和标签
    X = df.drop('label', axis=1)
    y = df['label']
    
    print(f"特征维度: {X.shape}")
    print(f"标签分布: 恶意={sum(y==1)}, 正常={sum(y==0)}")
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.3, random_state=42, stratify=y
    )
    
    # 特征标准化
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 创建MLP模型
    mlp = MLPClassifier(
        hidden_layer_sizes=(128, 64, 32),  # 3层隐藏层
        activation='relu',
        solver='adam',
        max_iter=300,
        random_state=42,
        verbose=True
    )
    
    # 训练模型
    print("开始训练...")
    start_time = time.time()
    mlp.fit(X_train_scaled, y_train)
    training_time = time.time() - start_time
    print(f"训练完成，用时: {training_time:.2f}秒")
    
    # 评估模型
    y_pred = mlp.predict(X_test_scaled)
    
    accuracy = accuracy_score(y_test, y_pred) * 100
    precision = precision_score(y_test, y_pred) * 100
    recall = recall_score(y_test, y_pred) * 100
    f1 = f1_score(y_test, y_pred) * 100
    
    print(f"\n模型性能:")
    print(f"  准确率: {accuracy:.2f}%")
    print(f"  精确率: {precision:.2f}%")
    print(f"  召回率: {recall:.2f}%")
    print(f"  F1分数: {f1:.2f}%")
    
    # 保存模型和标准化器
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump({'model': mlp, 'scaler': scaler}, model_path)
    print(f"\n模型已保存到: {model_path}")
    
    return mlp, scaler, accuracy, X_test_scaled, y_test


def detect_traffic(model, scaler, X_test, y_test):
    # todo

def main():
    """主函数"""
    print("=" * 60)
    print("MLP恶意流量检测系统")
    print("=" * 60)
    
    # 配置路径
    malicious_dir = "data/000-all"
    normal_pcap = "/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap"
    mixed_pcap = "data/mixed_traffic.pcap"
    model_path = "/home/whuserver/桌面/whu/web/model/mlp_trained.pkl"
    
    # 检查路径是否存在
    if not os.path.exists(malicious_dir):
        print(f"错误: 恶意流量目录不存在: {malicious_dir}")
        return
    
    if not os.path.exists(normal_pcap):
        print(f"错误: 正常流量文件不存在: {normal_pcap}")
        return
    
    # 步骤1: 混合流量
    merge_pcap_files(malicious_dir, normal_pcap, mixed_pcap, max_files=30)
    
    # 步骤2: 准备数据集
    df = prepare_dataset(malicious_dir, normal_pcap, max_mal_files=30, max_packets_per_file=150)
    
    # 步骤3: 训练模型
    mlp, scaler, train_accuracy, X_test, y_test = train_mlp_model(df, model_path)
    
    # 步骤4: 进行检测
    accuracy, detection_time = detect_traffic(mlp, scaler, X_test, y_test)
    
    print("\n" + "=" * 60)
    print("检测完成!")
    print(f"最终结果:")
    print(f"  异常检测准确率: {accuracy:.2f}%")
    print(f"  检测用时: {detection_time:.3f}毫秒")
    print("=" * 60)
    
    return accuracy, detection_time


def get_detection_result():
    """获取检测结果（供Django视图调用）"""
    return detection_result


if __name__ == "__main__":
    main()
