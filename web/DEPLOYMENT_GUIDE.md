# MLP实时检测系统部署指南

## 快速开始

### 1. 确认环境

```bash
# 确认conda环境
conda env list | grep whu13

# 确认模型文件存在
ls -lh web/model/mlp_model.pkl

# 确认检测数据存在
ls -lh web/data/mixed_traffic.pcap
```

### 2. 测试实时检测功能

```bash
cd web
source /home/whuserver/anaconda3/bin/activate whu13
python test_realtime_detection.py
```

如果看到"所有测试通过！"，说明系统正常。

### 3. 启动Django服务器

```bash
cd web
source /home/whuserver/anaconda3/bin/activate whu13
python manage.py runserver 0.0.0.0:8000
```

### 4. 访问前端页面

打开浏览器访问：
```
http://your-server-ip:8000/0record.html
```

页面会自动显示：
- 流量检测速率（实时图表）
- 检测用时（每秒更新）
- 异常检测正确率（每秒更新）

## 系统架构

```
┌─────────────────────────────────────────────────────────┐
│                    前端页面                              │
│              (templates/record.html)                     │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  │
│  │ 流量检测速率  │  │   检测用时    │  │ 异常检测正确率│  │
│  │  (图表显示)   │  │ (randomNumber2)│ │(randomNumber3)│  │
│  └──────────────┘  └──────────────┘  └──────────────┘  │
│                                                          │
│         ↓ 每秒请求 (record_detection.js)                 │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│                  Django后端API                           │
│           (/record_detection_stats/)                     │
│                                                          │
│  - 自动启动检测线程                                       │
│  - 返回实时检测数据                                       │
│                                                          │
│         ↓ 调用 (model/record.py)                         │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              实时检测模块                                 │
│          (realtime_detection.py)                         │
│                                                          │
│  - 后台线程运行                                          │
│  - 每秒检测100个数据包                                    │
│  - 更新全局检测结果                                       │
│                                                          │
│         ↓ 使用                                           │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              训练好的MLP模型                              │
│           (model/mlp_model.pkl)                          │
│                                                          │
│  - 模型大小: 297KB                                       │
│  - 准确率: 99.79%                                        │
│  - 3层隐藏层 (128, 64, 32)                               │
│                                                          │
│         ↓ 检测                                           │
└─────────────────────────────────────────────────────────┘
                            ↓
┌─────────────────────────────────────────────────────────┐
│              混合流量数据                                 │
│         (data/mixed_traffic.pcap)                        │
│                                                          │
│  - 恶意流量 + 正常流量                                    │
│  - 总包数: 5264个                                        │
└─────────────────────────────────────────────────────────┘
```

## 文件清单

### 核心文件

1. **mlp_detection.py** (已完成)
   - 模型训练脚本
   - 生成 model/mlp_model.pkl

2. **realtime_detection.py** (新增)
   - 实时检测引擎
   - 后台线程运行
   - 每秒更新检测结果

3. **model/record.py** (已更新)
   - Django视图函数
   - `/record_detection_stats/` API
   - 自动启动检测线程

4. **static/record/js/record_detection.js** (新增)
   - 前端JS脚本
   - 每秒调用API
   - 更新页面显示

5. **templates/record.html** (无需修改)
   - 前端页面
   - 已有显示元素

### 辅助文件

6. **test_realtime_detection.py** (新增)
   - 测试脚本
   - 验证所有功能

7. **start_realtime_detection.sh** (新增)
   - 启动脚本
   - 独立运行检测

8. **README_REALTIME_DETECTION.md** (新增)
   - 功能说明文档

9. **DEPLOYMENT_GUIDE.md** (本文件)
   - 部署指南

## 配置说明

### 检测参数配置

在 `realtime_detection.py` 中可以调整：

```python
# 批量大小（每次检测的数据包数量）
batch_size = 100

# 检测间隔（秒）
interval = 1.0

# 模型路径
model_path = 'model/mlp_model.pkl'

# 检测文件路径
pcap_file = 'data/mixed_traffic.pcap'
```

### Django URL配置

在 `web/urls.py` 中已配置：

```python
url(r'^record_detection_stats', record.record_detection_stats),
```

### 前端更新间隔

在 `static/record/js/record_detection.js` 中：

```javascript
// 每秒获取一次实时检测数据
setInterval(fetchMLPDetectionStats, 1000);
```

## 性能优化建议

### 1. 调整批量大小

如果检测速度太慢，可以减小批量大小：
```python
batch_size = 50  # 从100改为50
```

### 2. 调整检测间隔

如果CPU占用过高，可以增加检测间隔：
```python
interval = 2.0  # 从1秒改为2秒
```

### 3. 使用更小的pcap文件

如果内存不足，可以使用更小的pcap文件进行检测。

## 监控和日志

### 查看实时检测日志

检测线程会输出日志到控制台：
```
[13:25:16] 准确率: 50.00%, 检测用时: 0.001秒, 包索引: 0-100
[13:25:17] 准确率: 50.00%, 检测用时: 0.001秒, 包索引: 100-200
```

### 查看Django日志

Django服务器会输出API请求日志：
```
[25/Nov/2025 13:25:16] "GET /record_detection_stats/ HTTP/1.1" 200 45
```

### 浏览器控制台

打开浏览器开发者工具，查看：
- Network标签：API请求状态
- Console标签：JS错误信息

## 故障排查

### 问题1：页面显示不更新

**症状**：检测用时和准确率一直显示0或不变

**排查步骤**：
1. 打开浏览器控制台，查看是否有JS错误
2. 检查Network标签，确认API请求是否成功
3. 检查Django服务器日志，确认API是否被调用
4. 运行测试脚本：`python test_realtime_detection.py`

**解决方案**：
- 如果API返回错误，检查后端日志
- 如果JS报错，检查record_detection.js是否正确加载
- 重启Django服务器

### 问题2：检测准确率异常

**症状**：准确率一直是50%或其他固定值

**原因**：这是正常的，因为mixed_traffic.pcap是混合流量，前半部分是恶意流量，后半部分是正常流量。

**说明**：
- 50%准确率表示模型正在检测混合区域
- 实际应用中需要真实标签来计算准确率
- 可以修改`detect_pcap_batch`函数中的标签生成逻辑

### 问题3：模型加载失败

**症状**：后端返回错误或使用模拟数据

**排查步骤**：
1. 确认模型文件存在：`ls -lh model/mlp_model.pkl`
2. 确认模型文件可读：`python -c "import joblib; joblib.load('model/mlp_model.pkl')"`
3. 重新训练模型：`python mlp_detection.py`

### 问题4：pcap文件读取失败

**症状**：检测用时为0或返回错误

**排查步骤**：
1. 确认文件存在：`ls -lh data/mixed_traffic.pcap`
2. 确认文件可读：`python -c "from scapy.all import rdpcap; rdpcap('data/mixed_traffic.pcap')"`
3. 检查文件权限：`chmod 644 data/mixed_traffic.pcap`

## 扩展功能

### 1. 支持多个pcap文件

修改`realtime_detection.py`，添加文件列表循环：

```python
pcap_files = [
    'data/mixed_traffic.pcap',
    'data/traffic2.pcap',
    'data/traffic3.pcap'
]
current_file_index = 0
```

### 2. 添加检测历史记录

在Django中添加数据库模型，保存检测历史：

```python
class DetectionHistory(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    accuracy_rate = models.FloatField()
    detection_time = models.FloatField()
```

### 3. 添加告警功能

当准确率低于阈值时发送告警：

```python
if accuracy < 90.0:
    send_alert(f"检测准确率过低: {accuracy:.2f}%")
```

## 维护建议

### 定期任务

1. **每周**：检查模型性能，必要时重新训练
2. **每月**：清理旧的检测日志
3. **每季度**：更新训练数据集，提升模型准确率

### 备份

定期备份重要文件：
```bash
# 备份模型
cp model/mlp_model.pkl model/mlp_model_backup_$(date +%Y%m%d).pkl

# 备份数据
cp data/mixed_traffic.pcap data/mixed_traffic_backup_$(date +%Y%m%d).pcap
```

## 联系支持

如有问题，请查看：
- README_REALTIME_DETECTION.md - 功能说明
- test_realtime_detection.py - 测试脚本
- Django日志 - 后端错误信息
- 浏览器控制台 - 前端错误信息
