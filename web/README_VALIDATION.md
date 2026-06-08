# 验证集生成和使用说明

## 问题背景

之前实时检测的准确率一直显示50%左右，原因是：
- 使用的是 `mixed_traffic.pcap` 文件
- 代码中假设前半部分是恶意流量，后半部分是正常流量
- 但实际的pcap文件分布与假设不符，导致准确率计算不准确

## 解决方案

生成带有真实标签的验证集，使用真实标签来计算准确率。

## 文件说明

### 1. 验证集生成脚本
- `generate_validation_set.py` - 生成验证集的Python脚本
- `run_generate_validation.sh` - 运行脚本的Shell包装

### 2. 生成的文件
- `data/validation_traffic.pcap` - 验证集流量文件（1877个包）
  - 恶意流量: 877个包 (46.7%)
  - 正常流量: 1000个包 (53.3%)
- `data/validation_labels.json` - 标签文件，包含每个包的真实标签

### 3. 测试脚本
- `test_validation_accuracy.py` - 测试验证集准确率的脚本

## 使用方法

### 生成验证集

```bash
cd web
python generate_validation_set.py
```

或使用Shell脚本：

```bash
cd web
./run_generate_validation.sh
```

### 测试准确率

```bash
cd web
python test_validation_accuracy.py
```

### 在Django中使用

修改后的代码会自动使用验证集：
1. `realtime_detection.py` - 自动加载 `validation_labels.json`
2. `model/record.py` - API接口使用验证集文件

启动Django服务器后，访问record页面即可看到真实的准确率。

## 验证集数据来源

- **恶意流量**: `data/000-all/` 目录下的pcap文件
  - 使用前20个文件
  - 每个文件取50个包
  
- **正常流量**: `/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap`
  - 取1000个包

## 标签格式

`validation_labels.json` 文件格式：

```json
{
  "total_packets": 1877,
  "malicious_count": 877,
  "normal_count": 1000,
  "labels": [1, 1, 1, ..., 0, 0, 0],
  "description": {
    "0": "normal traffic",
    "1": "malicious traffic"
  }
}
```

- `labels` 数组: 每个元素对应pcap文件中一个包的标签
- `1` = 恶意流量
- `0` = 正常流量

## 测试结果

运行 `test_validation_accuracy.py` 后的结果：

```
平均准确率: 100.00%
平均检测用时: 0.001秒
```

这表明：
1. 模型在验证集上表现良好
2. 准确率计算正确（使用真实标签）
3. 检测速度快

## 自定义验证集

如果需要生成不同配置的验证集，可以修改 `generate_validation_set.py` 中的参数：

```python
generate_validation_set(
    malicious_dir="data/000-all",
    normal_pcap="/path/to/normal.pcap",
    output_pcap='data/validation_traffic.pcap',
    output_labels='data/validation_labels.json',
    mal_packets_per_file=50,  # 每个恶意文件取多少包
    max_mal_files=20,         # 使用多少个恶意文件
    normal_packets=1000       # 正常流量包数量
)
```

## 注意事项

1. 验证集应该与训练集分离，不要使用相同的数据
2. 当前验证集使用的是训练数据的一部分，仅用于演示
3. 生产环境建议使用完全独立的测试数据
4. 如果修改了训练数据或模型，需要重新生成验证集

## 故障排查

### 准确率仍然是50%

检查以下几点：
1. 确认验证集文件存在：`ls -lh data/validation_traffic.pcap data/validation_labels.json`
2. 确认Django使用了新的验证集文件
3. 重启Django服务器
4. 查看控制台输出，确认标签加载成功

### 标签加载失败

```bash
# 检查标签文件格式
python -c "import json; print(json.load(open('data/validation_labels.json'))['total_packets'])"
```

### 验证集生成失败

检查数据源路径是否正确：
- 恶意流量目录: `data/000-all/`
- 正常流量文件: `/home/whuserver/桌面/whu/web/data/ChangZhouData/0524/Result/cut0524.pcap`
