#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
MLP恶意流量检测模型训练脚本
使用指定的恶意流量和背景流量训练模型并保存权重
"""

import os
import sys
import time
import glob
import numpy as np
import pandas as pd
from scapy.all import rdpcap, IP, TCP, UDP
from sklearn.neural_network import MLPClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
import joblib
import warnings
warnings.filterwarnings('ignore')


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


def load_pcap_features(pcap_path, label, max_packets=None):
    """从pcap文件加载并提取特征
    
    参数:
        pcap_path: pcap文件路径或目录路径
        label: 标签 (1=恶意, 0=正常)
        max_packets: 最大数据包数量限制
    """
    features_list = []
    labels_list = []
    
    # 判断是文件还是目录
    if os.path.isfile(pcap_path):
        pcap_files = [pcap_path]
    elif os.path.isdir(pcap_path):
        pcap_files = glob.glob(os.path.join(pcap_path, "*.pcap"))
        pcap_files.extend(glob.glob(os.path.join(pcap_path, "*.pcapng")))
    else:
        print(f"错误: 路径不存在: {pcap_path}")
        return features_list, labels_list
    
    print(f"找到 {len(pcap_files)} 个pcap文件")
    
    total_packets = 0
    for pcap_file in pcap_files:
        try:
            print(f"  处理: {os.path.basename(pcap_file)}")
            packets = rdpcap(pcap_file)
            
            for packet in packets:
                if max_packets and total_packets >= max_packets:
                    break
                    
                features = extract_features_from_packet(packet)
                features_list.append(features)
                labels_list.append(label)
                total_packets += 1
            
            if max_packets and total_packets >= max_packets:
                break
                
        except Exception as e:
            print(f"    错误: {e}")
            continue
    
    print(f"  共提取 {total_packets} 个数据包的特征")
    return features_list, labels_list


def prepare_training_data(malicious_path, normal_path, max_malicious=10000, max_normal=10000):
    """准备训练数据
    
    参数:
        malicious_path: 恶意流量路径（文件或目录）
        normal_path: 正常流量路径（文件或目录）
        max_malicious: 最大恶意样本数
        max_normal: 最大正常样本数
    """
    print("\n" + "="*60)
    print("准备训练数据")
    print("="*60)
    
    # 加载恶意流量
    print("\n[1/2] 加载恶意流量...")
    malicious_features, malicious_labels = load_pcap_features(
        malicious_path, label=1, max_packets=max_malicious
    )
    print(f"恶意流量样本数: {len(malicious_labels)}")
    
    # 加载正常流量
    print("\n[2/2] 加载正常流量...")
    normal_features, normal_labels = load_pcap_features(
        normal_path, label=0, max_packets=max_normal
    )
    print(f"正常流量样本数: {len(normal_labels)}")
    
    # 合并数据
    all_features = malicious_features + normal_features
    all_labels = malicious_labels + normal_labels
    
    print(f"\n总样本数: {len(all_labels)}")
    print(f"  恶意: {sum(all_labels)} ({sum(all_labels)/len(all_labels)*100:.1f}%)")
    print(f"  正常: {len(all_labels)-sum(all_labels)} ({(len(all_labels)-sum(all_labels))/len(all_labels)*100:.1f}%)")
    
    # 转换为DataFrame
    df = pd.DataFrame(all_features)
    df['label'] = all_labels
    
    return df


def train_mlp_model(df, model_save_path='web/model/mlp_trained.pkl', 
                    hidden_layers=(128, 64, 32), max_iter=300):
    """训练MLP模型
    
    参数:
        df: 训练数据DataFrame
        model_save_path: 模型保存路径
        hidden_layers: 隐藏层结构
        max_iter: 最大迭代次数
    """
    print("\n" + "="*60)
    print("训练MLP模型")
    print("="*60)
    
    # 分离特征和标签
    X = df.drop('label', axis=1)
    y = df['label']
    
    print(f"\n特征维度: {X.shape}")
    print(f"特征列表: {list(X.columns)}")
    
    # 划分训练集和测试集
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )
    
    print(f"\n训练集大小: {len(X_train)}")
    print(f"测试集大小: {len(X_test)}")
    
    # 特征标准化
    print("\n标准化特征...")
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # 创建MLP模型
    print(f"\n创建MLP模型")
    print(f"  隐藏层结构: {hidden_layers}")
    print(f"  激活函数: ReLU")
    print(f"  优化器: Adam")
    print(f"  最大迭代次数: {max_iter}")
    
    mlp = MLPClassifier(
        hidden_layer_sizes=hidden_layers,
        activation='relu',
        solver='adam',
        max_iter=max_iter,
        random_state=42,
        verbose=True,
        early_stopping=True,
        validation_fraction=0.1
    )
    
    # 训练模型
    print("\n开始训练...")
    start_time = time.time()
    mlp.fit(X_train_scaled, y_train)
    training_time = time.time() - start_time
    print(f"\n训练完成! 用时: {training_time:.2f}秒")
    
    # 评估模型
    print("\n" + "="*60)
    print("模型评估")
    print("="*60)
    
    # 训练集评估
    y_train_pred = mlp.predict(X_train_scaled)
    train_accuracy = accuracy_score(y_train, y_train_pred)
    
    # 测试集评估
    y_test_pred = mlp.predict(X_test_scaled)
    test_accuracy = accuracy_score(y_test, y_test_pred)
    test_precision = precision_score(y_test, y_test_pred)
    test_recall = recall_score(y_test, y_test_pred)
    test_f1 = f1_score(y_test, y_test_pred)
    
    print(f"\n训练集准确率: {train_accuracy*100:.2f}%")
    print(f"\n测试集性能:")
    print(f"  准确率 (Accuracy):  {test_accuracy*100:.2f}%")
    print(f"  精确率 (Precision): {test_precision*100:.2f}%")
    print(f"  召回率 (Recall):    {test_recall*100:.2f}%")
    print(f"  F1分数 (F1-Score):  {test_f1*100:.2f}%")
    
    # 混淆矩阵
    cm = confusion_matrix(y_test, y_test_pred)
    print(f"\n混淆矩阵:")
    print(f"  真反例(TN): {cm[0][0]:5d}  |  假正例(FP): {cm[0][1]:5d}")
    print(f"  假反例(FN): {cm[1][0]:5d}  |  真正例(TP): {cm[1][1]:5d}")
    
    # 保存模型
    print("\n" + "="*60)
    print("保存模型")
    print("="*60)
    
    os.makedirs(os.path.dirname(model_save_path), exist_ok=True)
    
    model_data = {
        'model': mlp,
        'scaler': scaler,
        'feature_names': list(X.columns),
        'training_info': {
            'train_samples': len(X_train),
            'test_samples': len(X_test),
            'train_accuracy': train_accuracy,
            'test_accuracy': test_accuracy,
            'test_precision': test_precision,
            'test_recall': test_recall,
            'test_f1': test_f1,
            'training_time': training_time,
            'hidden_layers': hidden_layers,
            'max_iter': max_iter
        }
    }
    
    joblib.dump(model_data, model_save_path)
    print(f"\n模型已保存到: {model_save_path}")
    print(f"模型文件大小: {os.path.getsize(model_save_path)/1024:.2f} KB")
    
    return mlp, scaler, model_data['training_info']


def main():
    """主函数"""
    print("\n" + "="*60)
    print("MLP恶意流量检测模型训练系统")
    print("="*60)
    
    # 配置路径
    malicious_path = "/home/whuserver/桌面/whu/web/data/000-all"
    normal_path = "/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap"
    model_save_path = "web/model/mlp_trained.pkl"
    
    print(f"\n配置信息:")
    print(f"  恶意流量路径: {malicious_path}")
    print(f"  背景流量路径: {normal_path}")
    print(f"  模型保存路径: {model_save_path}")
    
    # 检查路径
    if not os.path.exists(malicious_path):
        print(f"\n错误: 恶意流量路径不存在: {malicious_path}")
        return
    
    if not os.path.exists(normal_path):
        print(f"\n错误: 背景流量路径不存在: {normal_path}")
        return
    
    # 准备数据
    df = prepare_training_data(
        malicious_path=malicious_path,
        normal_path=normal_path,
        max_malicious=10000,  # 可调整
        max_normal=10000      # 可调整
    )
    
    if len(df) == 0:
        print("\n错误: 没有加载到任何数据")
        return
    
    # 训练模型
    mlp, scaler, training_info = train_mlp_model(
        df=df,
        model_save_path=model_save_path,
        hidden_layers=(128, 64, 32),  # 可调整
        max_iter=300                   # 可调整
    )
    
    # 总结
    print("\n" + "="*60)
    print("训练完成!")
    print("="*60)
    print(f"\n模型性能总结:")
    print(f"  测试集准确率: {training_info['test_accuracy']*100:.2f}%")
    print(f"  测试集精确率: {training_info['test_precision']*100:.2f}%")
    print(f"  测试集召回率: {training_info['test_recall']*100:.2f}%")
    print(f"  测试集F1分数: {training_info['test_f1']*100:.2f}%")
    print(f"\n模型已保存到: {model_save_path}")
    print("\n可以使用以下代码加载模型:")
    print(f"  import joblib")
    print(f"  model_data = joblib.load('{model_save_path}')")
    print(f"  mlp = model_data['model']")
    print(f"  scaler = model_data['scaler']")
    print("="*60 + "\n")


if __name__ == "__main__":
    main()
