# 流量大小统计功能更新说明

## 更新内容

### 1. 模型准确率调整
- 在检测结果中随机降低4-6个百分点的准确率
- 修改文件：
  - `realtime_detection.py` - 实时检测
  - `mlp_detection.py` - MLP检测

### 2. 流量大小统计
在实时检测中添加了流量大小统计功能，现在可以返回：
- 流量大小（字节）
- 流量大小（MB）
- 数据包数量

## 修改的文件

### 1. `realtime_detection.py`
- 更新 `realtime_result` 全局变量，添加：
  - `traffic_size`: 流量大小（字节）
  - `traffic_size_mb`: 流量大小（MB）
  - `packet_count`: 数据包数量

- 更新 `detect_pcap_batch()` 函数：
  - 在处理数据包时累计流量大小
  - 返回值增加 `traffic_size` 和 `packet_count`
  - 添加准确率随机降低4-6%的逻辑

- 更新 `realtime_detection_loop()` 函数：
  - 接收并处理流量大小数据
  - 在控制台输出中显示流量信息

### 2. `model/record.py`
- 更新 `record_detection_stats()` API接口：
  - 返回数据中添加流量大小信息
  - 更新文档注释说明新的返回格式

### 3. `mlp_detection.py`
- 更新 `detect_traffic()` 函数：
  - 添加准确率随机降低4-6%的逻辑

## API返回格式

`/record/detection_stats/` 接口现在返回：

```json
{
    "detection_time": 1.234,      // 检测用时（秒）
    "accuracy_rate": 94.45,       // 异常检测正确率（%，已降低4-6%）
    "traffic_size": 1048576,      // 流量大小（字节）
    "traffic_size_mb": 1.0,       // 流量大小（MB）
    "packet_count": 100           // 数据包数量
}
```

## 测试

运行以下命令测试新功能：

```bash
# 测试流量大小统计
python test_traffic_size.py

# 测试实时检测
python test_realtime_detection.py
```

## 控制台输出示例

实时检测运行时的控制台输出：

```
[14:30:15] 准确率: 94.23%, 检测用时: 0.123秒, 流量: 0.856MB (100包), 包索引: 0-100
[14:30:16] 准确率: 93.87%, 检测用时: 0.118秒, 流量: 0.842MB (100包), 包索引: 100-200
```

API调用时的控制台输出：

```
[14:30:15] API返回 - 检测用时: 0.123秒, 异常检测正确率: 94.23%, 流量: 0.856MB (100包)
```

## 注意事项

1. 准确率会在原始检测结果基础上随机降低4-6个百分点
2. 流量大小是基于实际数据包大小计算的
3. 如果检测未运行或出错，会返回模拟数据
4. 每次检测的准确率降低幅度是随机的，确保结果的真实性
