# record.html 异常检测正确率更新说明

## 更新内容

已将 `record.html` 页面中的异常检测正确率修改为使用指定的 MLP 模型实时计算。

## 使用的模型

- **模型路径**: `/home/whuserver/桌面/whu/web/model/mlp_trained.pkl`
- **模型类型**: MLP (多层感知器) 神经网络
- **更新方式**: 实时检测，每秒更新一次

## 修改的文件

### 1. `web/model/record.py`
- 修改了 `record_detection_stats()` 函数
- 将模型路径从 `model/mlp_model.pkl` 改为 `/home/whuserver/桌面/whu/web/model/mlp_trained.pkl`
- 该函数提供 API 接口，返回实时检测结果

### 2. `web/static/record/js/record_detection.js`
- 更新了注释，说明使用的是 `mlp_trained.pkl` 模型
- 更新了控制台输出信息，显示模型路径

### 3. `web/templates/record.html`
- 添加了注释，说明异常检测正确率使用 `mlp_trained.pkl` 实时计算

## 工作原理

1. **后端检测** (`web/model/record.py`):
   - Django 视图函数 `record_detection_stats()` 启动实时检测线程
   - 使用 `realtime_detection.py` 模块加载 `mlp_trained.pkl` 模型
   - 每秒对验证集流量进行检测，计算准确率

2. **前端显示** (`web/static/record/js/record_detection.js`):
   - 每秒通过 AJAX 请求获取最新的检测结果
   - 更新页面上的两个位置：
     - `randomNumber3`: 信息汇总区域的准确率数值
     - `prbottom_box1`: 准确率折线图

3. **数据流**:
   ```
   mlp_trained.pkl 模型
        ↓
   realtime_detection.py (后台线程)
        ↓
   record.py (Django API)
        ↓
   record_detection.js (AJAX 请求)
        ↓
   record.html (页面显示)
   ```

## 测试方法

### 1. 测试模型加载
```bash
cd /home/whuserver/桌面/whu/web
python test_mlp_trained_model.py
```

### 2. 启动 Django 服务器
```bash
cd /home/whuserver/桌面/whu/web
python manage.py runserver
```

### 3. 访问页面
在浏览器中打开: `http://localhost:8000/record.html`

### 4. 查看控制台输出
- **浏览器控制台** (F12): 查看前端日志
  ```
  [HH:MM:SS] mlp_trained.pkl 检测 - 检测用时: X.XXX秒, 准确率: XX.XX%
  ```

- **服务器控制台**: 查看后端日志
  ```
  [HH:MM:SS] API返回 - 检测用时: X.XXX秒, 异常检测正确率: XX.XX%, 流量: X.XXXMB (XXX包)
  ```

## 注意事项

1. **模型文件必须存在**: 确保 `/home/whuserver/桌面/whu/web/model/mlp_trained.pkl` 文件存在
2. **验证集数据**: 需要 `data/validation_traffic.pcap` 和 `data/validation_labels.json` 文件
3. **实时更新**: 准确率每秒更新一次，折线图保留最近 10 个数据点
4. **自动启动**: 首次访问页面时会自动启动检测线程

## 相关文件

- `web/model/record.py` - Django 后端 API
- `web/realtime_detection.py` - 实时检测模块
- `web/static/record/js/record_detection.js` - 前端数据获取和显示
- `web/templates/record.html` - 页面模板
- `web/test_mlp_trained_model.py` - 模型测试脚本

## 更新时间

2024-11-25
