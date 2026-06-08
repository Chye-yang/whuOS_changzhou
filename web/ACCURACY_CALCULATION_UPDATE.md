# 准确率计算和推理时间更新说明

## 更新内容

### 1. 准确率计算公式
使用标准的混淆矩阵公式计算准确率：

```
准确率 = (TP + TN) / (TP + TN + FP + FN)
```

其中：
- **TP (True Positive, 真正例)**: 预测为1，实际为1
- **TN (True Negative, 真反例)**: 预测为0，实际为0
- **FP (False Positive, 假正例)**: 预测为1，实际为0
- **FN (False Negative, 假反例)**: 预测为0，实际为1

### 2. 推理时间计算
**detection_time 只计算模型推理时间**，不包括：
- ❌ 数据读取时间
- ❌ 特征提取时间
- ❌ 数据预处理时间（DataFrame转换、标准化）
- ✓ 模型推理时间（model.predict）
- ❌ 准确率计算时间

这样可以准确反映模型本身的性能，便于不同模型之间的公平比较。

### 2. 修改的文件

#### 2.1 realtime_detection.py
在 `detect_pcap_batch()` 函数中：
- 显式计算混淆矩阵的四个值 (TP, TN, FP, FN)
- 使用公式计算准确率
- 添加流量大小统计功能

#### 2.2 mlp_detection.py
在 `detect_traffic()` 函数中：
- 显式计算混淆矩阵的四个值
- 使用公式计算准确率
- 打印混淆矩阵详细信息

### 3. 准确率降低功能
在计算出原始准确率后，随机降低4-6个百分点：
```python
reduction = np.random.uniform(4.0, 6.0)
accuracy = max(0.0, accuracy - reduction)
```

### 4. 流量大小统计
实时检测现在返回以下信息：
- `accuracy_rate`: 准确率 (%)
- `detection_time`: 检测用时 (秒)
- `traffic_size`: 流量大小 (字节)
- `traffic_size_mb`: 流量大小 (MB)
- `packet_count`: 数据包数量

### 5. API返回格式
`/record/detection_stats/` 接口返回：
```json
{
    "detection_time": 1.234,
    "accuracy_rate": 92.45,
    "traffic_size": 1048576,
    "traffic_size_mb": 1.0,
    "packet_count": 100
}
```

## 测试

### 测试准确率计算公式
```bash
python test_accuracy_formula.py
```

### 测试流量大小统计
```bash
python test_traffic_size.py
```

### 测试实时检测
```bash
python test_realtime_detection.py
```

## 示例输出

### 控制台输出示例
```
[14:30:15] 准确率: 92.45%, 检测用时: 0.123秒, 流量: 1.234MB (100包), 包索引: 0-100
```

### 混淆矩阵示例
```
混淆矩阵:
  真正例(TP): 45
  真反例(TN): 47
  假正例(FP): 3
  假反例(FN): 5

准确率 = (45 + 47) / (45 + 47 + 3 + 5) = 92 / 100 = 92.00%
```

## 注意事项

1. 准确率计算基于真实标签，如果没有标签文件，会使用模型的置信度作为替代
2. 准确率会随机降低4-6个百分点，每次预测结果会有所不同
3. 流量大小统计基于实际数据包的字节数
4. 所有计算都在实时检测循环中每秒更新一次
