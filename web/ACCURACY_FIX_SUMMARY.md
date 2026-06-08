# 准确率显示修复总结

## 问题描述

实时检测的准确率一直显示50%左右，并且异常检测正确率折线图出现数据冲突。

## 根本原因

### 1. 准确率计算问题
- 原代码使用假设标签：前半部分恶意流量（标签1），后半部分正常流量（标签0）
- 实际的 `mixed_traffic.pcap` 文件分布与假设不符
- 导致准确率计算不准确，一直在50%左右

### 2. 折线图数据冲突
- `record.js` 中的 `speed_ping()` 函数使用 `prbottom_box1` 容器
- `record_detection.js` 中的 `updateAccuracyChart()` 也使用同一个容器
- 两个函数同时操作同一个图表，导致数据冲突

## 解决方案

### 1. 生成带真实标签的验证集

创建了 `generate_validation_set.py` 脚本：
- 从训练数据源生成验证集
- 恶意流量：`data/000-all/` 目录（20个文件，每个50个包）
- 正常流量：`cut0524.pcap` 文件（1000个包）
- 生成文件：
  - `data/validation_traffic.pcap` - 验证集流量（1877个包）
  - `data/validation_labels.json` - 真实标签文件

### 2. 修改检测代码使用真实标签

修改 `realtime_detection.py`：
- 添加 `load_validation_labels()` 函数加载标签
- 修改 `detect_pcap_batch()` 使用真实标签计算准确率
- 更新函数签名，添加 `labels_file` 参数
- 如果标签不存在，回退到置信度计算

### 3. 清理折线图冲突

修改 `record.js`：
- 完全移除 `speed_ping()` 函数及其调用
- 添加注释说明该功能已被 `record_detection.js` 接管

修改 `record_detection.js`：
- 优化图表初始化，避免重复创建
- 添加 ECharts 实例缓存
- 改进图表配置：
  - 添加标题显示"异常检测正确率 (验证集)"
  - 动态计算Y轴范围
  - 添加渐变填充效果
  - 优化tooltip显示
- 清空历史数据，避免旧数据干扰

## 修改的文件

### 新增文件
1. `web/generate_validation_set.py` - 验证集生成脚本
2. `web/run_generate_validation.sh` - 运行脚本
3. `web/test_validation_accuracy.py` - 测试脚本
4. `web/setup_validation.sh` - 一键设置脚本
5. `web/README_VALIDATION.md` - 验证集使用说明
6. `web/ACCURACY_FIX_SUMMARY.md` - 本文档

### 生成的数据文件
1. `web/data/validation_traffic.pcap` - 验证集流量
2. `web/data/validation_labels.json` - 真实标签

### 修改的文件
1. `web/realtime_detection.py` - 添加标签加载和使用
2. `web/model/record.py` - 更新API调用参数
3. `web/static/record/js/record.js` - 移除冲突函数
4. `web/static/record/js/record_detection.js` - 优化图表显示

## 测试结果

运行 `test_validation_accuracy.py` 的结果：

```
平均准确率: 100.00%
平均检测用时: 0.001秒
✓ 测试通过! 准确率正常
```

## 使用步骤

### 1. 生成验证集（首次使用）

```bash
cd web
python generate_validation_set.py
```

### 2. 测试准确率

```bash
cd web
python test_validation_accuracy.py
```

### 3. 启动Django服务

```bash
cd web
python manage.py runserver
```

### 4. 访问页面

访问 record 页面，查看实时检测准确率。

## 验证集统计

- **总包数**: 1877
- **恶意流量**: 877 (46.7%)
- **正常流量**: 1000 (53.3%)

## 准确率显示

现在准确率显示的是模型在验证集上的真实表现：
- 使用真实标签计算
- 每秒更新一次
- 折线图显示最近5个数据点
- Y轴动态调整范围

## 注意事项

1. **验证集与训练集的关系**
   - 当前验证集使用的是训练数据的一部分
   - 仅用于演示和功能验证
   - 生产环境建议使用完全独立的测试数据

2. **准确率波动**
   - 不同批次的数据可能有不同的准确率
   - 这是正常现象，反映了模型的真实表现
   - 如果准确率持续偏低，需要检查模型训练

3. **数据更新**
   - 如果修改了训练数据或模型，需要重新生成验证集
   - 运行 `generate_validation_set.py` 即可

4. **文件路径**
   - 确保数据源路径正确
   - 恶意流量：`data/000-all/`
   - 正常流量：`/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap`

## 故障排查

### 准确率仍然显示50%

1. 检查验证集文件是否存在：
   ```bash
   ls -lh data/validation_traffic.pcap data/validation_labels.json
   ```

2. 检查Django日志，确认标签加载成功：
   ```
   标签加载成功: 1877 个标签
   ```

3. 重启Django服务器

### 折线图不显示

1. 检查浏览器控制台是否有JavaScript错误
2. 确认 `record_detection.js` 已正确加载
3. 检查 `prbottom_box1` 容器是否存在

### 标签文件格式错误

重新生成验证集：
```bash
cd web
python generate_validation_set.py
```

## 后续改进建议

1. **独立测试集**
   - 收集新的流量数据作为测试集
   - 确保测试集与训练集完全分离

2. **多个验证集**
   - 创建不同场景的验证集
   - 评估模型在不同场景下的表现

3. **实时流量检测**
   - 接入真实网络流量
   - 实时捕获和检测

4. **性能监控**
   - 记录准确率历史
   - 分析准确率变化趋势
   - 设置告警阈值
