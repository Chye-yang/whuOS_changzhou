# 快速启动指南

## 一键启动

```bash
cd /home/whuserver/桌面/whu/web
source /home/whuserver/anaconda3/bin/activate whu13
python manage.py runserver 0.0.0.0:8000
```

然后在浏览器中打开：`http://your-server-ip:8000/0record.html`

## 验证系统

运行测试脚本确认一切正常：

```bash
cd /home/whuserver/桌面/whu/web
source /home/whuserver/anaconda3/bin/activate whu13
python test_realtime_detection.py
```

如果看到"所有测试通过！"，说明系统正常。

## 页面功能

访问 `http://your-server-ip:8000/0record.html` 后，你会看到：

1. **流量检测速率** - 实时图表显示
2. **检测用时** - 每秒更新（单位：秒）
3. **异常检测正确率** - 每秒更新（单位：%）

## 控制台输出

系统会在浏览器控制台和服务器控制台同步打印检测数据：

### 查看浏览器控制台
1. 按 F12 打开开发者工具
2. 切换到 "Console" 标签页
3. 每秒会看到类似输出：
   ```
   [13:25:16] MLP检测 - 检测用时: 0.002秒, 异常检测正确率: 99.79%
   ```

### 查看服务器控制台
在运行 Django 的终端窗口，每秒会看到：
```
[13:25:16] API返回 - 检测用时: 0.002秒, 异常检测正确率: 99.79%
```

### 测试控制台输出
访问专门的测试页面：`http://your-server-ip:8000/test_console_output.html`

## 系统说明

- 模型已训练完成，准确率 99.79%
- 检测引擎会在首次访问页面时自动启动
- 每秒检测 100 个数据包
- 检测数据来自 `data/mixed_traffic.pcap`

## 文件位置

- 模型文件: `model/mlp_model.pkl` (297KB)
- 检测数据: `data/mixed_traffic.pcap`
- 检测引擎: `realtime_detection.py`
- 后端API: `model/record.py`
- 前端JS: `static/record/js/record_detection.js`

## 详细文档

- 功能说明: `README_REALTIME_DETECTION.md`
- 部署指南: `DEPLOYMENT_GUIDE.md`
- 实现总结: `IMPLEMENTATION_SUMMARY.md`

## 故障排查

如果遇到问题：

1. 确认模型文件存在：`ls -lh model/mlp_model.pkl`
2. 确认检测数据存在：`ls -lh data/mixed_traffic.pcap`
3. 运行测试脚本：`python test_realtime_detection.py`
4. 查看Django日志输出
5. 查看浏览器控制台（F12）

## 性能指标

- 检测速度: ~0.001-0.002秒/批次
- 模型准确率: 99.79%
- 更新频率: 每秒1次
- CPU占用: <5%
- 内存占用: <100MB

---

就这么简单！系统已经准备好了，直接启动Django服务器即可使用。
