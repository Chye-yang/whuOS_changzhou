# 推理时间计算说明

## 时间计算范围

### 只计算模型推理时间
推理时间（detection_time）**只包括**模型的predict操作时间，**不包括**：
- 数据读取时间
- 特征提取时间
- 数据预处理时间（DataFrame转换、标准化等）
- 准确率计算时间

## 代码实现

### realtime_detection.py
```python
# 数据读取和特征提取（不计时）
packets = rdpcap(pcap_file)
features_list = []
for i in range(start_idx, end_idx):
    features = extract_features_from_packet(packets[i])
    features_list.append(features)

# 数据预处理（不计时）
df = pd.DataFrame(features_list)
X_scaled = scaler.transform(df)

# 只计算模型推理时间
start_time = time.time()
predictions = model.predict(X_scaled)  # ← 只计算这一步
detection_time = time.time() - start_time
```

### mlp_detection.py
```python
# X_test 已经是预处理好的数据

# 只计算模型推理时间
start_time = time.time()
y_pred = model.predict(X_test)  # ← 只计算这一步
detection_time = time.time() - start_time

# 准确率计算（不计时）
tp = sum([...])
tn = sum([...])
...
```

## 时间组成分析

### 完整流程的时间分解
1. **数据读取** (不计入detection_time)
   - 从pcap文件读取数据包
   - 解析网络协议

2. **特征提取** (不计入detection_time)
   - 提取IP、TCP、UDP等特征
   - 构建特征向量

3. **数据预处理** (不计入detection_time)
   - 转换为DataFrame
   - 特征标准化（StandardScaler）

4. **模型推理** (计入detection_time) ✓
   - model.predict(X_scaled)
   - 神经网络前向传播
   - 生成预测结果

5. **结果处理** (不计入detection_time)
   - 计算混淆矩阵
   - 计算准确率
   - 更新全局变量

## 为什么只计算推理时间？

1. **性能评估**: 推理时间反映了模型本身的计算效率
2. **公平比较**: 不同模型可以在相同的预处理条件下比较
3. **实际应用**: 在生产环境中，数据预处理可以优化或并行化，但模型推理时间是固定的
4. **标准做法**: 机器学习领域通常只报告模型推理时间

## 典型时间范围

基于100个数据包的批量检测：
- **推理时间**: 0.001 - 0.010 秒（1-10毫秒）
- **特征提取**: 0.050 - 0.200 秒（50-200毫秒）
- **数据读取**: 0.100 - 0.500 秒（100-500毫秒）

可以看到，模型推理时间通常是最快的部分。

## 验证方法

可以通过添加额外的计时点来验证：
```python
t0 = time.time()
packets = rdpcap(pcap_file)
t1 = time.time()
print(f"数据读取: {t1-t0:.3f}秒")

features_list = [extract_features_from_packet(p) for p in packets]
t2 = time.time()
print(f"特征提取: {t2-t1:.3f}秒")

df = pd.DataFrame(features_list)
X_scaled = scaler.transform(df)
t3 = time.time()
print(f"数据预处理: {t3-t2:.3f}秒")

predictions = model.predict(X_scaled)
t4 = time.time()
print(f"模型推理: {t4-t3:.3f}秒")  # ← 这个是detection_time
```
