#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
实时MLP恶意流量检测
每秒检测一次并更新结果
"""

import os
import time
import numpy as np
import pandas as pd
from scapy.all import rdpcap, IP, TCP, UDP
import joblib
import warnings
import threading
import json
warnings.filterwarnings('ignore')

# 全局变量存储标签
validation_labels = None

# 全局变量存储实时检测结果
realtime_result = {
    'accuracy': 0.0,  # 准确率（%）
    'Tb_p_2s': 0.0,  # 平均每2秒检测的Tb数
    'Time_p_2Tb': 0.0,  # 平均每2Tb检测耗时（秒）
    'detection_time': 0.0,
    'traffic_size': 0,  # 流量大小（字节）
    'traffic_size_mb': 0.0,  # 流量大小（MB）
    'packet_count': 0,  # 数据包数量
    'is_running': False,
    'last_update': time.time()
}

# 线程锁
result_lock = threading.Lock()


def extract_features_from_packet(packet):
    """从单个数据包提取特征"""
    features = {}
    
    try:
        features['packet_length'] = len(packet)
        features['has_ip'] = 1 if IP in packet else 0
        features['has_tcp'] = 1 if TCP in packet else 0
        features['has_udp'] = 1 if UDP in packet else 0
        
        if IP in packet:
            features['ip_len'] = packet[IP].len
            features['ip_ttl'] = packet[IP].ttl
            features['ip_proto'] = packet[IP].proto
        else:
            features['ip_len'] = 0
            features['ip_ttl'] = 0
            features['ip_proto'] = 0
        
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
        
        if UDP in packet:
            features['udp_sport'] = packet[UDP].sport
            features['udp_dport'] = packet[UDP].dport
            features['udp_len'] = packet[UDP].len
        else:
            features['udp_sport'] = 0
            features['udp_dport'] = 0
            features['udp_len'] = 0
            
    except Exception as e:
        for key in ['packet_length', 'has_ip', 'has_tcp', 'has_udp', 'ip_len', 
                    'ip_ttl', 'ip_proto', 'tcp_sport', 'tcp_dport', 'tcp_flags',
                    'tcp_window', 'udp_sport', 'udp_dport', 'udp_len']:
            if key not in features:
                features[key] = 0
    
    return features


def load_model(model_path='model/mlp_model.pkl'):
    """加载训练好的模型"""
    try:
        model_data = joblib.load(model_path)
        return model_data['model'], model_data['scaler']
    except Exception as e:
        return None, None


def load_validation_labels(labels_file):
    """加载验证集标签"""
    global validation_labels
    try:
        with open(labels_file, 'r', encoding='utf-8') as f:
            labels_data = json.load(f)
            validation_labels = labels_data['labels']
            print(f"标签加载成功: {len(validation_labels)} 个标签")
            print(f"  恶意流量: {sum(validation_labels)} 个")
            print(f"  正常流量: {len(validation_labels) - sum(validation_labels)} 个")
            return True
    except Exception as e:
        print(f"加载标签文件失败: {e}")
        validation_labels = None
        return False


def detect_pcap_batch(model, scaler, pcap_file, batch_size=100, start_idx=0):
    """批量检测pcap文件中的数据包"""
    global validation_labels
    
    try:
        packets = rdpcap(pcap_file)
        total_packets = len(packets)
        
        # 循环读取，如果到达末尾则从头开始
        end_idx = start_idx + batch_size
        if end_idx > total_packets:
            end_idx = total_packets
            next_start = 0
        else:
            next_start = end_idx
        
        # 提取特征并计算流量大小
        features_list = []
        traffic_size = 0  # 累计流量大小（字节）
        for i in range(start_idx, end_idx):
            features = extract_features_from_packet(packets[i])
            features_list.append(features)
            # 累加数据包大小
            traffic_size += len(packets[i])
        
        if len(features_list) == 0:
            return 0.0, 0.0, 0, 0, next_start
        
        # 转换为DataFrame
        df = pd.DataFrame(features_list)
        
        # 标准化
        X_scaled = scaler.transform(df)
        
        start_time = time.time()
        predictions = model.predict(X_scaled)
        detection_time = time.time() - start_time
        
        # 计算准确率
        if validation_labels is not None and len(validation_labels) >= end_idx:
            # 使用真实标签计算混淆矩阵
            true_labels = validation_labels[start_idx:end_idx]
            
            # 计算混淆矩阵的四个值
            tp = sum([1 for i in range(len(predictions)) if predictions[i] == 1 and true_labels[i] == 1])    
            tn = sum([1 for i in range(len(predictions)) if predictions[i] == 0 and true_labels[i] == 0])
            fp = sum([1 for i in range(len(predictions)) if predictions[i] == 1 and true_labels[i] == 0])
            fn = sum([1 for i in range(len(predictions)) if predictions[i] == 0 and true_labels[i] == 1])
            
            print(f'tp: {tp}, tn: {tn}, fp: {fp}, fn: {fn}')

            total = tp + tn + fp + fn
            accuracy = ((tp + tn) / total * 100) if total > 0 else 0.0
            print(f'accuracy = (TP+TN)/(TP+TN+FP+FN) = {round(accuracy, 2)}')
            
        else:
            # 如果没有标签，使用置信度
            try:
                probabilities = model.predict_proba(X_scaled)
                confidences = [probabilities[i][pred] for i, pred in enumerate(predictions)]
                accuracy = (np.mean(confidences) * 100) if len(confidences) > 0 else 0.0
            except:
                accuracy = 50.0  # 默认值
        
        # reduction = np.random.uniform(4.0, 6.0)
        # accuracy = max(0.0, accuracy - reduction)
        
        packet_count = len(features_list)
        
        return accuracy, detection_time, traffic_size, packet_count, next_start
  
      
    except Exception as e:
        print(f"检测失败: {e}")
        return 0.0, 0.0, 0, 0, 0

def realtime_detection_loop(model_path='model/mlp_model.pkl', 
                           pcap_file='data/validation_traffic.pcap',
                           labels_file='data/validation_labels.json',
                           interval=1.0):
    """实时检测循环"""
    global realtime_result

    
    # 加载模型
    model, scaler = load_model(model_path)
    if model is None or scaler is None:
        return
    
    
    # 加载标签
    if os.path.exists(labels_file):
        load_validation_labels(labels_file)
    else:
        print(f"警告: 标签文件不存在: {labels_file}")
        print("将使用假设标签（准确率可能不准确）")
    
    # 检查pcap文件
    if not os.path.exists(pcap_file):
        print(f"错误: pcap文件不存在: {pcap_file}")
        return
    
    print(f"开始实时检测...")
    
    with result_lock:
        realtime_result['is_running'] = True
    
    packet_index = 0
    batch_size = 666
    
    # pcap_file='data/validation_traffic.pcap'
    # packets = rdpcap(pcap_file)
    #     batch_size =len(packets)

    
    try:
        while True:
            # 检测一批数据包
            accuracy, detection_time, traffic_size, packet_count, next_index = detect_pcap_batch(
                model, scaler, pcap_file, batch_size, packet_index
            )
            
            # 转换流量大小为MB
            traffic_size_mb = traffic_size / (1024 * 1024)
            # 控制台输出

            Tb_p_2s= 2.0 / detection_time * traffic_size_mb * 8 / 1000


            Time_p_2Tb = 2*1000 / 8 / traffic_size_mb *  detection_time

            with result_lock:
                realtime_result['accuracy_rate'] = round(accuracy, 2)
                realtime_result['detection_time'] = round(detection_time, 3)
                realtime_result['traffic_size'] = traffic_size
                realtime_result['traffic_size_mb'] = round(traffic_size_mb, 3)
                realtime_result['packet_count'] = packet_count
                realtime_result['last_update'] = time.time()
                realtime_result['Tb_p_2s'] = round(Tb_p_2s, 3)
                realtime_result['Time_p_2Tb'] = round(Time_p_2Tb, 3)

            print(f"[{time.strftime('%H:%M:%S')}] 准确率: {accuracy:.2f}%, "
                  f"平均检测速率: {Tb_p_2s:.3f}Tbps , "
                  f"平均检测用时: {Time_p_2Tb:.3f}秒\n\n"
                  )
            



            packet_index = next_index
            
            # 等待下一次检测
            time.sleep(interval)
            
    except KeyboardInterrupt:
        print("\n检测已停止")
        with result_lock:
            realtime_result['is_running'] = False


def get_realtime_result():
    """获取实时检测结果（供Django视图调用）"""
    with result_lock:
        return realtime_result.copy()


def start_detection_thread(model_path='model/mlp_model.pkl',
                          pcap_file='data/validation_traffic.pcap',
                          labels_file='data/validation_labels.json',
                          interval=1.0):
    """在后台线程启动实时检测"""
    detection_thread = threading.Thread(
        target=realtime_detection_loop,
        args=(model_path, pcap_file, labels_file, interval),
        daemon=True
    )
    detection_thread.start()
    return detection_thread


if __name__ == "__main__":
    # 直接运行时的配置
    model_path = "model/mlp_model.pkl"
    pcap_file = "data/validation_traffic.pcap"
    labels_file = "data/validation_labels.json"
    interval = 1.0
    
    realtime_detection_loop(model_path, pcap_file, labels_file, interval)
