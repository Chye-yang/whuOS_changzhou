# MLP实时恶意流量检测系统

## 功能说明

本系统实现了基于MLP神经网络的实时恶意流量检测功能，可以每秒对pcap文件进行检测并在前端实时显示检测结果。

## 文件说明

1. **mlp_detection.py** - MLP模型训练脚本
   - 训练MLP模型
   - 保存模型到 `model/mlp_model.pkl`

2. **realtime_detection.py** - 实时检测脚本
   - 加载训练好的模型
   - 每秒检测一批数据包
   - 提供检测结果供Django调用

3. **model/record.py** - Django后端接口
   - `/record_detection_stats/` - 返回实时检测数据
   - 自动启动检测线程

4. **static/record/js/record_detection.js** - 前端JS脚本
   - 每秒调用后端API获取检测数据
   - 更新页面显示

## 使用方法

### 1. 训练模型（已完成）

```bash
cd web
source /home/whuserver/anaconda3/bin/activate whu13
python mlp_detection.py
```

训练结果：
- 准确率：99.79%
- 模型保存位置：`model/mlp_model.pkl`

### 2. 启动Django服务器

```bash
cd web
source /home/whuserver/anaconda3/bin/activate whu13
python manage.py runserver 0.0.0.0:8000
```

### 3. 访问前端页面

打开浏览器访问：`http://your-server-ip:8000/0record.html`

页面会自动：
- 每秒调用后端API获取检测数据
- 显示检测用时（秒）
- 显示异常检测正确率（%）

### 4. （可选）独立运行实时检测

如果需要独立测试实时检测功能：

```bash
cd web
./start_realtime_detection.sh
```

或者：

```bash
cd web
source /home/whuserver/anaconda3/bin/activate whu13
python realtime_detection.py
```

## 检测数据说明

### 检测文件
- 默认检测文件：`data/mixed_traffic.pcap`
- 包含恶意流量和正常流量的混合数据

### 检测参数
- 批量大小：100个数据包/次
- 检测间隔：1秒
- 特征维度：14个特征

### 返回数据格式

```json
{
    "detection_time": 0.002,  // 检测用时（秒）
    "accuracy_rate": 99.79    // 异常检测正确率（%）
}
```

## 前端显示位置

在 `templates/record.html` 页面中：

1. **检测用时** - 显示在"信息汇总"区域的第二列
   - 元素ID: `randomNumber2`
   - 单位：秒

2. **异常检测正确率** - 显示在"信息汇总"区域的第三列
   - 元素ID: `randomNumber3`
   - 单位：%

## 技术架构

```
前端 (record.html + record_detection.js)
    ↓ 每秒请求
后端 API (/record_detection_stats/)
    ↓ 调用
实时检测模块 (realtime_detection.py)
    ↓ 使用
训练好的模型 (model/mlp_model.pkl)
    ↓ 检测
流量数据 (data/mixed_traffic.pcap)
```

## 注意事项

1. 确保模型文件存在：`model/mlp_model.pkl`
2. 确保检测文件存在：`data/mixed_traffic.pcap`
3. Django服务器启动后，检测线程会自动启动
4. 检测线程在后台运行，不会阻塞Django服务

## 故障排查

### 问题1：检测数据不更新
- 检查Django服务器是否正常运行
- 检查浏览器控制台是否有错误
- 检查后端日志是否有异常

### 问题2：模型加载失败
- 确认模型文件路径正确
- 重新训练模型：`python mlp_detection.py`

### 问题3：检测准确率为0
- 检查pcap文件是否存在
- 检查pcap文件是否可读
- 查看后端日志获取详细错误信息

## 性能指标

- 模型大小：297KB
- 检测速度：~0.002秒/批次（100个数据包）
- 准确率：99.79%
- 精确率：99.58%
- 召回率：100.00%
