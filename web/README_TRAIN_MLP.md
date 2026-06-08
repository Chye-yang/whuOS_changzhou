# MLP恶意流量检测模型训练指南

## 概述

本训练系统用于训练MLP（多层感知器）神经网络模型，用于恶意流量检测。

## 数据路径配置

训练脚本使用以下数据路径：

- **恶意流量**: `/home/whuserver/桌面/whu/web/data/000-all`
- **背景流量**: `/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap`
- **模型保存**: `web/model/mlp_trained.pkl`

## 快速开始

### 方法1: 使用Shell脚本（推荐）

```bash
cd web
./run_train_mlp.sh
```

### 方法2: 直接运行Python脚本

```bash
cd web
python train_mlp_model.py
```

## 模型配置

### 默认参数

- **隐藏层结构**: (128, 64, 32) - 三层隐藏层
- **激活函数**: ReLU
- **优化器**: Adam
- **最大迭代次数**: 300
- **最大恶意样本数**: 10,000
- **最大正常样本数**: 10,000

### 自定义参数

编辑 `train_mlp_model.py` 中的以下部分：

```python
# 在 main() 函数中修改数据量
df = prepare_training_data(
    malicious_path=malicious_path,
    normal_path=normal_path,
    max_malicious=10000,  # 修改这里
    max_normal=10000      # 修改这里
)

# 修改模型结构
mlp, scaler, training_info = train_mlp_model(
    df=df,
    model_save_path=model_save_path,
    hidden_layers=(128, 64, 32),  # 修改这里
    max_iter=300                   # 修改这里
)
```

## 训练流程

1. **数据加载**: 从指定路径加载恶意流量和正常流量
2. **特征提取**: 提取14个网络流量特征
3. **数据预处理**: 标准化特征，划分训练集和测试集（8:2）
4. **模型训练**: 使用MLP神经网络训练
5. **模型评估**: 计算准确率、精确率、召回率、F1分数
6. **模型保存**: 保存模型权重和标准化器

## 提取的特征

训练系统从每个数据包提取以下14个特征：

1. `packet_length` - 数据包长度
2. `has_ip` - 是否包含IP层
3. `has_tcp` - 是否包含TCP层
4. `has_udp` - 是否包含UDP层
5. `ip_len` - IP包长度
6. `ip_ttl` - IP生存时间
7. `ip_proto` - IP协议类型
8. `tcp_sport` - TCP源端口
9. `tcp_dport` - TCP目标端口
10. `tcp_flags` - TCP标志位
11. `tcp_window` - TCP窗口大小
12. `udp_sport` - UDP源端口
13. `udp_dport` - UDP目标端口
14. `udp_len` - UDP包长度

## 输出结果

训练完成后会显示：

- 训练集和测试集大小
- 训练时间
- 模型性能指标（准确率、精确率、召回率、F1分数）
- 混淆矩阵
- 模型保存路径

## 加载训练好的模型

```python
import joblib

# 加载模型
model_data = joblib.load('web/model/mlp_trained.pkl')

# 获取模型和标准化器
mlp = model_data['model']
scaler = model_data['scaler']
feature_names = model_data['feature_names']
training_info = model_data['training_info']

# 查看训练信息
print(f"测试集准确率: {training_info['test_accuracy']*100:.2f}%")
print(f"训练样本数: {training_info['train_samples']}")
print(f"测试样本数: {training_info['test_samples']}")

# 使用模型进行预测
# X_new 是新的特征数据
X_new_scaled = scaler.transform(X_new)
predictions = mlp.predict(X_new_scaled)
```

## 注意事项

1. **内存使用**: 加载大量pcap文件可能占用较多内存，可通过调整 `max_malicious` 和 `max_normal` 参数控制
2. **训练时间**: 取决于数据量和模型复杂度，通常需要几分钟到几十分钟
3. **数据平衡**: 系统会自动平衡恶意和正常样本的比例
4. **路径检查**: 训练前会自动检查数据路径是否存在

## 故障排除

### 问题1: 路径不存在

```
错误: 恶意流量路径不存在
```

**解决方案**: 检查并修改 `train_mlp_model.py` 中的路径配置

### 问题2: 内存不足

```
MemoryError
```

**解决方案**: 减少 `max_malicious` 和 `max_normal` 参数值

### 问题3: 依赖包缺失

```
ModuleNotFoundError: No module named 'xxx'
```

**解决方案**: 安装依赖包

```bash
pip install scikit-learn scapy pandas numpy joblib
```

## 性能优化建议

1. **增加训练数据**: 提高 `max_malicious` 和 `max_normal` 值
2. **调整网络结构**: 尝试不同的 `hidden_layers` 配置
3. **增加迭代次数**: 提高 `max_iter` 值
4. **特征工程**: 在 `extract_features_from_packet()` 中添加更多特征

## 相关文件

- `train_mlp_model.py` - 训练脚本
- `run_train_mlp.sh` - 运行脚本
- `mlp_detection.py` - 检测脚本
- `model_wrapper.py` - 模型包装器
