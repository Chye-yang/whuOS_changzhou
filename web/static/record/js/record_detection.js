// 实时MLP检测数据获取和显示（使用 mlp_trained.pkl 模型）
// 模型路径: /home/whuserver/桌面/whu/web/model/mlp_trained.pkl
// 全局变量存储实时检测数据
let mlpDetectionData = {
    detection_time: 0.0,
    accuracy_rate: 0.0,
    traffic_size_mb: 0.0,
    Tb_p_2s:0.0,
    Time_p_2Tb:0.0
};

// 存储准确率历史数据用于折线图（最多保存5个数据点）
let accuracyHistory = [];

// ECharts实例（避免重复初始化）
let accuracyChart = null;

// 获取实时检测数据（使用验证集）
function fetchMLPDetectionStats() {
    $.ajax({
        url: "/record_detection_stats/",
        type: "GET",
        success: function(data) {
            mlpDetectionData.detection_time = parseFloat(data.detection_time);
            mlpDetectionData.accuracy_rate = parseFloat(data.accuracy_rate);
            mlpDetectionData.Tb_p_2s = parseFloat(data.Tb_p_2s);
            mlpDetectionData.Time_p_2Tb = parseFloat(data.Time_p_2Tb);
            
            
            // 在控制台打印检测结果
            var timestamp = new Date().toLocaleTimeString('zh-CN', { hour12: false });
            console.log(`[${timestamp}] mlp_trained.pkl 检测 - 检测用时: ${mlpDetectionData.detection_time.toFixed(3)}秒, 准确率: ${mlpDetectionData.accuracy_rate.toFixed(2)}%`);
            
            // 更新页面显示
            updateMLPDetectionDisplay();
        },
        error: function(xhr, status, error) {
            console.error("获取检测数据失败:", error);
            // 如果请求失败，不更新数据，保持上一次的值
        }
    });
}

// 更新页面显示
function updateMLPDetectionDisplay() {
    // 更新平均检测速率 (randomNumber1) - 使用 Tb_p_2s 数据
    let speedElement = document.getElementById('randomNumber1');
    if (speedElement) {
        speedElement.innerText = mlpDetectionData.Tb_p_2s.toFixed(3);
    }
    
    // 更新检测用时 (randomNumber2)
    let detectionTimeElement = document.getElementById('randomNumber2');
    if (detectionTimeElement) {
        detectionTimeElement.innerText = mlpDetectionData.Time_p_2Tb.toFixed(3);
        // detectionTimeElement.innerText = (2.0 / mlpDetectionData.detection_time * mlpDetectionData.traffic_size_mb * 8 /1000).toFixed(3);

    }
    // Tb_p_2s= 2.0 / detection_time * traffic_size_mb * 8 / 1000
    
    // 更新异常检测正确率 (randomNumber3)
    let accuracyElement = document.getElementById('randomNumber3');
    if (accuracyElement) {
        accuracyElement.innerText = mlpDetectionData.accuracy_rate.toFixed(2);
    }
    
    // 更新准确率历史数据（只在有新数据时添加）
    if (mlpDetectionData.accuracy_rate > 0) {
        accuracyHistory.push(mlpDetectionData.accuracy_rate);
        
        // 保持最近5个数据点
        if (accuracyHistory.length > 5) {
            accuracyHistory.shift();
        }
        
        // 更新折线图
        updateAccuracyChart();
    }
}

// 更新异常检测正确率折线图（使用验证集数据）
function updateAccuracyChart() {
    if (!accuracyChart) {
        console.warn("图表未初始化，跳过更新");
        return;
    }
    
    // 如果没有数据，显示空图表
    if (accuracyHistory.length === 0) {
        var emptyOption = {
            backgroundColor: 'rgba(1,202,217,.2)',
            title: {
                text: '异常检测正确率 (验证集)',
                subtext: '等待数据...',
                left: 'center',
                top: 'center',
                textStyle: {
                    fontSize: 14,
                    color: 'rgba(255,255,255,.8)'
                },
                subtextStyle: {
                    fontSize: 12,
                    color: 'rgba(255,255,255,.6)'
                }
            }
        };
        accuracyChart.setOption(emptyOption, true);
        return;
    }
    
    // 生成时间标签
    var XData = [];
    var date = new Date();
    var now = date.getHours().toString() + ':' + date.getMinutes().toString() + ':' + date.getSeconds().toString();
    
    for (var i = 0; i < accuracyHistory.length; i++) {
        XData.push(setDate(now, 3 * (accuracyHistory.length - i - 1), false));
    }
    
    // 动态计算Y轴范围
    var minAccuracy = Math.min(...accuracyHistory);
    var maxAccuracy = Math.max(...accuracyHistory);
    var yMin = Math.max(0, Math.floor(minAccuracy - 5));
    var yMax = Math.min(100, Math.ceil(maxAccuracy + 5));
    
    // 如果数据范围太小，设置默认范围
    if (yMax - yMin < 10) {
        yMin = Math.max(0, yMin - 5);
        yMax = Math.min(100, yMax + 5);
    }
    
    // 如果准确率接近100%，调整范围
    if (minAccuracy > 95) {
        yMin = 90;
        yMax = 100;
    }
    
    var option = {
        color: ['#00b7ee'],
        backgroundColor: 'rgba(1,202,217,.2)',
        title: {
            text: '异常检测正确率 (验证集)',
            left: 'center',
            top: 5,
            textStyle: {
                fontSize: 12,
                color: 'rgba(255,255,255,.8)'
            }
        },
        grid: {
            left: 50,
            right: 30,
            top: 40,
            bottom: 30,
            containLabel: true
        },
        tooltip: {
            trigger: 'axis',
            backgroundColor: 'rgba(0,0,0,0.7)',
            borderColor: '#00b7ee',
            borderWidth: 1,
            textStyle: {
                color: '#fff'
            },
            formatter: function(params) {
                if (params && params.length > 0) {
                    return params[0].name + '<br/>' + 
                           '准确率: ' + params[0].value.toFixed(2) + '%';
                }
                return '';
            }
        },
        xAxis: {
            type: 'category',
            boundaryGap: false,
            axisLine: {
                lineStyle: {
                    color: 'rgba(255,255,255,.2)'
                }
            },
            splitLine: {
                show: false
            },
            axisLabel: {
                color: "rgba(255,255,255,.7)",
                fontSize: 10
            },
            data: XData
        },
        yAxis: {
            type: 'value',
            min: yMin,
            max: yMax,
            axisLine: {
                lineStyle: {
                    color: 'rgba(255,255,255,.2)'
                }
            },
            name: '%',
            nameTextStyle: {
                color: 'rgba(255,255,255,.7)'
            },
            splitLine: {
                lineStyle: {
                    color: 'rgba(255,255,255,.1)'
                }
            },
            axisLabel: {
                color: "rgba(255,255,255,.7)",
                fontSize: 10
            }
        },
        series: [
            {
                name: '准确率',
                type: 'line',
                data: accuracyHistory,
                smooth: true,
                symbol: 'circle',
                symbolSize: 6,
                lineStyle: {
                    width: 2,
                    color: '#00b7ee'
                },
                itemStyle: {
                    color: '#00b7ee'
                },
                areaStyle: {
                    color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
                        offset: 0,
                        color: 'rgba(0, 183, 238, 0.3)'
                    }, {
                        offset: 1,
                        color: 'rgba(0, 183, 238, 0.05)'
                    }])
                }
            }
        ]
    };
    
    accuracyChart.setOption(option, true);
}

// 初始化图表（在DOM加载完成后立即初始化，避免冲突）
function initAccuracyChart() {
    if (!accuracyChart) {
        var chartDom = document.getElementById('prbottom_box1');
        if (chartDom) {
            accuracyChart = echarts.init(chartDom);
            console.log("✓ 异常检测正确率图表初始化成功");
            
            // 添加窗口大小改变监听
            window.addEventListener("resize", function () {
                if (accuracyChart) {
                    accuracyChart.resize();
                }
            });
            
            // 显示初始空图表
            updateAccuracyChart();
        } else {
            console.error("✗ 找不到图表容器 prbottom_box1");
        }
    }
}

// 启动实时检测数据获取
function startMLPDetection() {
    console.log("============================================");
    console.log("启动MLP实时检测（使用 mlp_trained.pkl 模型）");
    console.log("模型路径: /home/whuserver/桌面/whu/web/model/mlp_trained.pkl");
    console.log("============================================");
    
    // 清空历史数据
    accuracyHistory = [];
    
    // 初始化图表
    initAccuracyChart();
    
    // 立即获取一次数据
    fetchMLPDetectionStats();
    
    // 每秒获取一次实时检测数据
    setInterval(fetchMLPDetectionStats, 1000);
}

// 页面加载完成后启动
$(document).ready(function() {
    // 延迟100ms启动，确保DOM完全加载
    setTimeout(startMLPDetection, 100);
});
