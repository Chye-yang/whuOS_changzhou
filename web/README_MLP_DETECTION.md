# MLP恶意流量检测系统

## 功能说明

本系统使用多层感知机(MLP)神经网络进行恶意流量检测，主要功能包括：

1. **流量混合**: 将恶意流量和背景流量混合
2. **特征提取**: 从pcap包中提取网络流量特征
3. **模型训练**: 使用MLP神经网络训练检测模型
4. **流量检测**: 对混合流量进行检测并输出结果

## 数据源

- **恶意流量**: `web/data/000-all/` 目录下的所有pcap文件
- **背景流量**: `/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap`

## 使用方法

### 方法1: 直接运行Python脚本

```bash
cd web
python3 mlp_detection.py
```

### 方法2: 使用Shell脚本

```bash
cd web
./run_mlp_detection.sh
```

## 输出结果

检测完成后，系统会输出以下信息：

- **异常检测准确率** (accuracy_rate): 模型检测的准确率百分比
- **检测用时** (detection_time): 检测所花费的时间（秒）

这些结果会被存储在全局变量中，可以通过Django接口 `record_detection_stats` 获取。

## 模型结构

MLP模型配置：
- 输入层: 14个特征
- 隐藏层: 3层 (128, 64, 32 神经元)
- 激活函数: ReLU
- 优化器: Adam
- 最大迭代次数: 300

## 提取的特征

从每个数据包提取以下14个特征：

1. packet_length - 数据包长度
2. has_ip - 是否包含IP层
3. has_tcp - 是否包含TCP层
4. has_udp - 是否包含UDP层
5. ip_len - IP包长度
6. ip_ttl - IP生存时间
7. ip_proto - IP协议类型
8. tcp_sport - TCP源端口
9. tcp_dport - TCP目标端口
10. tcp_flags - TCP标志位
11. tcp_window - TCP窗口大小
12. udp_sport - UDP源端口
13. udp_dport - UDP目标端口
14. udp_len - UDP包长度

## 文件说明

- `mlp_detection.py` - MLP检测主程序
- `run_mlp_detection.sh` - 运行脚本
- `model/mlp_model.pkl` - 训练好的模型文件（运行后生成）
- `data/mixed_traffic.pcap` - 混合流量文件（运行后生成）

## 依赖库

```
numpy
pandas
scikit-learn
scapy
joblib
```

## 注意事项

1. 首次运行需要较长时间进行数据处理和模型训练
2. 确保有足够的磁盘空间存储混合流量文件
3. 建议在服务器环境下运行以获得更好的性能
4. 模型训练完成后会自动保存，下次可以直接加载使用

## 与Django集成

检测结果会自动更新到 `model/record.py` 的 `record_detection_stats` 接口中，前端可以通过该接口获取实时的检测数据。
