function setDate(time, tt, isAdd) {
    var date = getCurTime(time);//也可以直接透传如'2021-5-8'
    var d = new Date(date);
    var t_s = d.getTime(); //转化为时间戳毫秒数
    var newt = new Date(date); //定义一个新时间
    if (isAdd) {
        newt.setTime(t_s + tt * 1000); //设置新时间比旧时间多五秒
    } else {
        newt.setTime(t_s - tt * 1000); //设置新时间比旧时间少五秒
    }
    newt = new Date(newt)
    var h = newt.getHours();
    var m = newt.getMinutes();
    var s = newt.getSeconds();
    return zeroPad(h) + ':' + zeroPad(m) + ':' + zeroPad(s);
}

function getCurTime(time) {
    var myDate = new Date();
    var nowYear = myDate.getFullYear();
    var nowMonth = myDate.getMonth() + 1;
    var nowDay = myDate.getDate();
    return nowYear + '-' + nowMonth + '-' + nowDay + ' ' + time;
}

function zeroPad(n) {
    return n < 10 ? '0' + n : n;
}

record_speed_number = []








function record_speed() {
    $.ajax({
        url: "/record_speed/",
        type: "GET",
        success: function (list) {
            var myChart = echarts.init(document.getElementById('lpeftmidbot'));

            var XData = [];
            var date = new Date();
            var now = date.getHours().toString() + ':' + date.getMinutes().toString() + ':' + date.getSeconds().toString();
            var t_s = date.getTime();
            var newt = new Date();
            if (record_speed_number.length > 0) {
                record_speed_number.shift();
                $.each(list, function (i, n) {
                    XData.push(setDate(now, 3 * (list.length - i - 1), false));
                    if (i === (record_speed_number.length)) {
                        // 修改流速

                        record_speed_number.push(parseFloat(n)*4);  // 确保数据是浮点数 :
                    }
                });
            } else {
                $.each(list, function (i, n) {
                    XData.push(setDate(now, 3 * (list.length - i - 1), false));
                    // 修改流速
                    record_speed_number.push(parseFloat(n)*4);  // 确保数据是浮点数
                });
            }

            option = {
                color: ['#d2d17c', '#7fd7b1', '#5578cf', '#5ebbeb', '#d16ad8', '#00b7ee', '#81dabe', '#5fc5ce'],
                backgroundColor: 'rgba(1,202,217,.2)',
                grid: {
                    left: 20,
                    right: 30,
                    top: 0,
                    bottom: 20
                },
                legend: {
                    top: 5,
                    textStyle: {
                        fontSize: 10,
                        color: 'rgba(255,255,255,.6)'
                    }
                },
                grid: {
                    left: 20,
                    right: 30,
                    top: 40,
                    bottom: 10,
                    containLabel: true
                },
                toolbox: {
                    feature: {
                        saveAsImage: {}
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
                        lineStyle: {
                            color: 'rgba(255,255,255,.1)'
                        }
                    },
                    axisLabel: {
                        color: "rgba(255,255,255,.7)"
                    },
                    data: XData
                },
                // yAxis: {
                //     type: 'value',
                //     min: 2000,
                //     max: 2800,
                //     interval: 160,
                //     axisLine: {
                //         lineStyle: {
                //             color: 'rgba(255,255,255,.2)'
                //         }
                //     },
                //     name: 'Gbps',
                //     splitLine: {
                //         lineStyle: {
                //             color: 'rgba(255,255,255,.1)'
                //         }
                //     },
                //     axisLabel: {
                //         color: "rgba(255,255,255,.7)"
                //     },
                // },
                yAxis: {
                    type: 'value',
                    min: 2000,
                    max: 2800,
                    interval: 160,
                    axisLine: {
                        lineStyle: {
                            color: 'rgba(255,255,255,.2)'
                        }
                    },
                    name: 'Gbps',
                    splitLine: {
                        lineStyle: {
                            color: 'rgba(255,255,255,.1)'
                        }
                    },
                    axisLabel: {
                        color: "rgba(255,255,255,.7)",
                        formatter: function(value) {
                            return value.toString();  // 直接返回数字的字符串表示，不添加逗号
                        }
                    },
                },                
                series: [
                    {
                        type: 'line',
                        data: record_speed_number,
                        smooth: true,
                    }
                ]
            };
            myChart.setOption(option);
            window.addEventListener("resize", function () {
                myChart.resize();
            });
        }, error: function (XMLHttpRequest, textStatus, errorThrown) {
            console.log(XMLHttpRequest.status);
            console.log(XMLHttpRequest.readyState);
            console.log(textStatus);
        }
    })
}
// function record_speed() {
//     $.ajax({
//         url: "/record_speed/", //别忘了加双引号
//         type: "GET",
//         success: function (list) {
//             // 初始化《网络流量回放速率》
//             var XData = [];
//             // var YData = ['100','102','104','106','108'];
//             var date = new Date();
//             var now = date.getHours().toString() + ':' + date.getMinutes().toString() + ':' + date.getSeconds().toString();
//             var t_s = date.getTime();
//             var newt = new Date();
//             if (record_speed_number.length > 0) {
//                 record_speed_number.shift()
//                 $.each(list, function (i, n) {
//                     XData.push(setDate(now, 3 * (list.length - i - 1), false));
//                     if (i === (record_speed_number.length)) {
//                         record_speed_number.push(n)
//                     }
//                 });
//             } else {
//                 $.each(list, function (i, n) {
//                     XData.push(setDate(now, 3 * (list.length - i - 1), false));
//                     record_speed_number.push(n)
//                 });
//             }
//             var myChart = echarts.init(document.getElementById('lpeftmidbot'));
//             option = {
//                 tooltip: {
//                     trigger: 'axis'
//                 },
//                 backgroundColor: 'rgba(1,202,217,.2)',
//                 grid: {
//                     left: 50,
//                     right: 20,
//                     top: 45,
//                     bottom: 30
//                 },
//                 legend: {
//                     top: 5,
//                     textStyle: {
//                         fontSize: 10,
//                         color: 'rgba(255,255,255,.7)'
//                     },
//                 },
//                 toolbox: {
//                     show: false,
//                     feature: {
//                         mark: {show: true},
//                         dataView: {show: true, readOnly: false},
//                         magicType: {show: true, type: ['line', 'bar', 'stack', 'tiled']},
//                         restore: {show: true},
//                         saveAsImage: {show: true}
//                     }
//                 },
//                 calculable: true,
//                 xAxis: [
//                     {
//                         type: 'category',
//                         axisLine: {
//                             lineStyle: {
//                                 color: 'rgba(255,255,255,.2)'
//                             }
//                         },
//                         splitLine: {
//                             lineStyle: {
//                                 color: 'rgba(255,255,255,.1)'
//                             }
//                         },
//                         axisLabel: {
//                             type: 'category',
//                             axisTick: {show: false},
//                             boundaryGap: false,
//                             textStyle: {
//                                 color: '#ccc',
//                                 fontSize: '12'
//                             },
//                             lineStyle: {
//                                 color: '#2c3459',
//                             },
//                             rotate: 0,
//                         },

//                         data: XData,
//                         axisPointer: {
//                             type: 'shadow'
//                         }
//                     }
//                 ],
//                 yAxis: [
//                     {
//                         type: 'value',
//                         min: 500,
//                         max: 700,
//                         interval: 20,
//                         axisLine: {
//                             lineStyle: {
//                                 color: 'rgba(255,255,255,.3)'
//                             }
//                         },
//                         name: 'Mbps',
//                         splitLine: {
//                             lineStyle: {
//                                 color: 'rgba(255,255,255,.01)'
//                             }
//                         }
//                     }

//                 ],
//                 series: [
//                     {
//                         type: 'line',
//                         smooth: true,
//                         itemStyle: {
//                             normal: {
//                                 color: '#f8e19a'
//                             }
//                         },
//                         data: record_speed_number
//                     }
//                 ]
//             };
//             myChart.setOption(option);
//             window.addEventListener("resize", function () {
//                 myChart.resize();
//             });
//         }, error: function (XMLHttpRequest, textStatus, errorThrown) {
//             // 状态码
//             console.log(XMLHttpRequest.status);
//             // 状态
//             console.log(XMLHttpRequest.readyState);
//             // 错误信息
//             console.log(textStatus);
//         }
//     })
// }

speed_ping_number = []

function speed_ping() {
    $.ajax({
        url: "/record_ping/", //别忘了加双引号
        type: "GET",
        success: function (list) {
            // 初始化回放队列数目
            var myChart = echarts.init(document.getElementById('prbottom_box1'));

            var XData = [];
            // var YData = ['100','102','104','106','108'];
            var date = new Date();
            var now = date.getHours().toString() + ':' + date.getMinutes().toString() + ':' + date.getSeconds().toString();
            var t_s = date.getTime();
            var newt = new Date();
            if (speed_ping_number.length > 0) {
                speed_ping_number.shift()
                $.each(list, function (i, n) {
                    XData.push(setDate(now, 3 * (list.length - i - 1), false));
                    if (i === (speed_ping_number.length)) {
                        speed_ping_number.push(parseFloat(n))
                    }
                });
            } else {
                $.each(list, function (i, n) {
                    XData.push(setDate(now, 3 * (list.length - i - 1), false));
                    speed_ping_number.push(parseFloat(n))
                });
            }

            option = {
                color: ['#d2d17c', '#7fd7b1', '#5578cf', '#5ebbeb', '#d16ad8', '#f8e19a', '#00b7ee', '#81dabe', '#5fc5ce'],
                backgroundColor: 'rgba(1,202,217,.2)',
                grid: {
                    left: 20,
                    right: 30,
                    top: 0,
                    bottom: 20
                },
                legend: {
                    top: 5,

                    textStyle: {
                        fontSize: 10,
                        color: 'rgba(255,255,255,.6)'
                    }
                },
                grid: {
                    left: 20,
                    right: 30,
                    top: 40,
                    bottom: 10,
                    containLabel: true
                },
                toolbox: {
                    feature: {
                        saveAsImage: {}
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
                        lineStyle: {
                            color: 'rgba(255,255,255,.1)'
                        }
                    },
                    axisLabel: {
                        color: "rgba(255,255,255,.7)"
                    },
                    data: XData
                },
                yAxis: {
                    type: 'value',
                    min: '90',
                    max: '100',
                    axisLine: {
                        lineStyle: {
                            color: 'rgba(255,255,255,.2)'
                        }
                    },
                    name: '%',
                    splitLine: {
                        lineStyle: {
                            color: 'rgba(255,255,255,.1)'
                        }
                    },
                    axisLabel: {
                        color: "rgba(255,255,255,.7)"
                    },
                },
                series: [
                    {
                        type: 'line',
                        data: speed_ping_number,
                        smooth: true,
                    }
                ]
            };
            myChart.setOption(option);

        }, error: function (XMLHttpRequest, textStatus, errorThrown) {
            // 状态码
            console.log(XMLHttpRequest.status);
            // 状态
            console.log(XMLHttpRequest.readyState);
            // 错误信息
            console.log(textStatus);
        }
    })
}

record_speed();
setInterval(record_speed, 3000);

speed_ping();
setInterval(speed_ping, 3000);


// 异常检测正确率数据存储
accuracy_data = {
    accuracy: 0,
    precision: 0,
    recall: 0,
    f1_score: 0
};

/**
 * 获取异常检测正确率数据
 * 数据来源：/home/whuserver/桌面/whu/web/model/accuracy.py
 * 该函数模拟从accuracy.py获取检测准确率指标
 */
function getAccuracyData() {
    $.ajax({
        url: "/get_accuracy_data/",  // 后端API接口，用于读取accuracy.py的数据
        type: "GET",
        success: function (data) {
            // 更新全局数据
            accuracy_data.accuracy = parseFloat(data.accuracy) || 0;
            accuracy_data.precision = parseFloat(data.precision) || 0;
            accuracy_data.recall = parseFloat(data.recall) || 0;
            accuracy_data.f1_score = parseFloat(data.f1_score) || 0;
            
            // 渲染图表
            renderAccuracyChart();
        },
        error: function (XMLHttpRequest, textStatus, errorThrown) {
            console.log("获取准确率数据失败");
            console.log("状态码:", XMLHttpRequest.status);
            console.log("错误信息:", textStatus);
        }
    });
}

/**
 * 渲染异常检测正确率图表
 * 显示准确率、精确率、召回率、F1分数等指标
 */
function renderAccuracyChart() {
    var myChart = echarts.init(document.getElementById('accuracy_chart'));
    
    var option = {
        title: {
            text: '异常检测正确率',
            left: 'center',
            textStyle: {
                color: 'rgba(255,255,255,.9)',
                fontSize: 16
            }
        },
        backgroundColor: 'rgba(1,202,217,.2)',
        tooltip: {
            trigger: 'axis',
            axisPointer: {
                type: 'shadow'
            },
            formatter: function(params) {
                var param = params[0];
                return param.name + '<br/>' + 
                       param.seriesName + ': ' + 
                       (param.value * 100).toFixed(2) + '%';
            }
        },
        grid: {
            left: 50,
            right: 30,
            top: 60,
            bottom: 30,
            containLabel: true
        },
        xAxis: {
            type: 'category',
            data: ['准确率\n(Accuracy)', '精确率\n(Precision)', '召回率\n(Recall)', 'F1分数\n(F1-Score)'],
            axisLine: {
                lineStyle: {
                    color: 'rgba(255,255,255,.3)'
                }
            },
            axisLabel: {
                color: 'rgba(255,255,255,.7)',
                fontSize: 11,
                interval: 0
            }
        },
        yAxis: {
            type: 'value',
            min: 0,
            max: 1,
            interval: 0.2,
            axisLine: {
                lineStyle: {
                    color: 'rgba(255,255,255,.3)'
                }
            },
            splitLine: {
                lineStyle: {
                    color: 'rgba(255,255,255,.1)'
                }
            },
            axisLabel: {
                color: 'rgba(255,255,255,.7)',
                formatter: function(value) {
                    return (value * 100).toFixed(0) + '%';
                }
            }
        },
        series: [
            {
                name: '检测指标',
                type: 'bar',
                data: [
                    accuracy_data.accuracy,
                    accuracy_data.precision,
                    accuracy_data.recall,
                    accuracy_data.f1_score
                ],
                itemStyle: {
                    color: function(params) {
                        var colorList = ['#5470c6', '#91cc75', '#fac858', '#ee6666'];
                        return colorList[params.dataIndex];
                    }
                },
                label: {
                    show: true,
                    position: 'top',
                    color: 'rgba(255,255,255,.9)',
                    formatter: function(params) {
                        return (params.value * 100).toFixed(2) + '%';
                    }
                }
            }
        ]
    };
    
    myChart.setOption(option);
    
    // 响应式调整
    window.addEventListener("resize", function () {
        myChart.resize();
    });
}

/**
 * 渲染异常检测正确率仪表盘（另一种展示方式）
 * 使用仪表盘形式展示准确率
 */
function renderAccuracyGauge() {
    var myChart = echarts.init(document.getElementById('accuracy_gauge'));
    
    var option = {
        backgroundColor: 'rgba(1,202,217,.2)',
        series: [
            {
                type: 'gauge',
                startAngle: 180,
                endAngle: 0,
                min: 0,
                max: 100,
                splitNumber: 10,
                axisLine: {
                    lineStyle: {
                        width: 6,
                        color: [
                            [0.3, '#fd666d'],
                            [0.7, '#37a2da'],
                            [1, '#67e0e3']
                        ]
                    }
                },
                pointer: {
                    icon: 'path://M12.8,0.7l12,40.1H0.7L12.8,0.7z',
                    length: '12%',
                    width: 20,
                    offsetCenter: [0, '-60%'],
                    itemStyle: {
                        color: 'auto'
                    }
                },
                axisTick: {
                    length: 12,
                    lineStyle: {
                        color: 'auto',
                        width: 2
                    }
                },
                splitLine: {
                    length: 20,
                    lineStyle: {
                        color: 'auto',
                        width: 5
                    }
                },
                axisLabel: {
                    color: 'rgba(255,255,255,.7)',
                    fontSize: 12,
                    distance: -60,
                    formatter: function (value) {
                        return value + '%';
                    }
                },
                title: {
                    offsetCenter: [0, '-20%'],
                    fontSize: 16,
                    color: 'rgba(255,255,255,.9)'
                },
                detail: {
                    fontSize: 30,
                    offsetCenter: [0, '0%'],
                    valueAnimation: true,
                    formatter: function (value) {
                        return value.toFixed(2) + '%';
                    },
                    color: 'rgba(255,255,255,.9)'
                },
                data: [
                    {
                        value: accuracy_data.accuracy * 100,
                        name: '检测准确率'
                    }
                ]
            }
        ]
    };
    
    myChart.setOption(option);
    
    // 响应式调整
    window.addEventListener("resize", function () {
        myChart.resize();
    });
}

/**
 * 渲染混淆矩阵热力图
 * 展示TP、TN、FP、FN的分布情况
 */
function renderConfusionMatrix(tp, tn, fp, fn) {
    var myChart = echarts.init(document.getElementById('confusion_matrix'));
    
    var option = {
        title: {
            text: '混淆矩阵',
            left: 'center',
            textStyle: {
                color: 'rgba(255,255,255,.9)',
                fontSize: 16
            }
        },
        backgroundColor: 'rgba(1,202,217,.2)',
        tooltip: {
            position: 'top',
            formatter: function(params) {
                return '实际: ' + params.data[1] + '<br/>' +
                       '预测: ' + params.data[0] + '<br/>' +
                       '数量: ' + params.data[2];
            }
        },
        grid: {
            left: 80,
            right: 30,
            top: 60,
            bottom: 60
        },
        xAxis: {
            type: 'category',
            data: ['预测为正常', '预测为恶意'],
            splitArea: {
                show: true
            },
            axisLabel: {
                color: 'rgba(255,255,255,.7)'
            }
        },
        yAxis: {
            type: 'category',
            data: ['实际为正常', '实际为恶意'],
            splitArea: {
                show: true
            },
            axisLabel: {
                color: 'rgba(255,255,255,.7)'
            }
        },
        visualMap: {
            min: 0,
            max: Math.max(tp, tn, fp, fn),
            calculable: true,
            orient: 'horizontal',
            left: 'center',
            bottom: 10,
            textStyle: {
                color: 'rgba(255,255,255,.7)'
            },
            inRange: {
                color: ['#313695', '#4575b4', '#74add1', '#abd9e9', '#e0f3f8', '#ffffbf', '#fee090', '#fdae61', '#f46d43', '#d73027', '#a50026']
            }
        },
        series: [
            {
                name: '混淆矩阵',
                type: 'heatmap',
                data: [
                    [0, 0, tn],  // 真阴性：预测正常，实际正常
                    [1, 0, fp],  // 假阳性：预测恶意，实际正常
                    [0, 1, fn],  // 假阴性：预测正常，实际恶意
                    [1, 1, tp]   // 真阳性：预测恶意，实际恶意
                ],
                label: {
                    show: true,
                    color: 'rgba(255,255,255,.9)',
                    fontSize: 14,
                    formatter: function(params) {
                        var labels = ['TN', 'FP', 'FN', 'TP'];
                        var index = params.data[0] + params.data[1] * 2;
                        return labels[index] + '\n' + params.data[2];
                    }
                },
                emphasis: {
                    itemStyle: {
                        shadowBlur: 10,
                        shadowColor: 'rgba(0, 0, 0, 0.5)'
                    }
                }
            }
        ]
    };
    
    myChart.setOption(option);
    
    // 响应式调整
    window.addEventListener("resize", function () {
        myChart.resize();
    });
}

/**
 * 获取检测用时和正确率数据
 * 对应后端接口：/accuracy_metrics/
 * 数据来源：/home/whuserver/桌面/whu/web/model/accuracy.py 中的 accuracy_metrics 函数
 * 
 * 返回数据格式：
 * {
 *     "time": 0.1234,           // 检测运行时间（秒）
 *     "accuracy": 95.50,        // 正确率（百分比）
 *     "precision": 93.20,       // 精确率（百分比）
 *     "recall": 97.80,          // 召回率（百分比）
 *     "f1_score": 95.40,        // F1分数
 *     "model_info": {...},      // 模型信息
 *     "details": {...},         // 详细统计
 *     "formula": {...},         // 计算公式
 *     "calculation": {...}      // 计算过程
 * }
 */
function getDetectionMetrics() {
    $.ajax({
        url: "/accuracy_metrics/",  // 后端API接口
        type: "GET",
        dataType: "json",
        timeout: 30000,  // 30秒超时
        success: function (data) {
            console.log("=== 检测指标数据接收成功 ===");
            console.log("检测用时:", data.time, "秒");
            console.log("正确率:", data.accuracy, "%");
            console.log("精确率:", data.precision, "%");
            console.log("召回率:", data.recall, "%");
            console.log("F1分数:", data.f1_score);
            console.log("模型信息:", data.model_info);
            console.log("详细统计:", data.details);
            console.log("==============================");
            
            // 更新全局数据（转换为0-1之间的小数）
            accuracy_data.accuracy = data.accuracy / 100;
            accuracy_data.precision = data.precision / 100;
            accuracy_data.recall = data.recall / 100;
            accuracy_data.f1_score = data.f1_score / 100;
            
            // 存储检测用时
            if (typeof window.detection_time === 'undefined') {
                window.detection_time = data.time;
            }
            
            // 存储详细信息
            if (typeof window.detection_details === 'undefined') {
                window.detection_details = data.details;
            }
            
            // 渲染图表
            renderAccuracyChart();
            renderAccuracyGauge();
            
            // 如果有混淆矩阵数据，渲染混淆矩阵
            if (data.details && data.details.tp !== undefined) {
                renderConfusionMatrix(
                    data.details.tp,
                    data.details.tn,
                    data.details.fp,
                    data.details.fn
                );
            }
            
            // 显示检测用时和正确率到页面
            displayMetricsOnPage(data);
        },
        error: function (XMLHttpRequest, textStatus, errorThrown) {
            console.error("=== 获取检测指标失败 ===");
            console.error("状态码:", XMLHttpRequest.status);
            console.error("状态:", XMLHttpRequest.readyState);
            console.error("错误类型:", textStatus);
            console.error("错误信息:", errorThrown);
            console.error("========================");
            
            // 显示错误提示
            if (typeof showErrorMessage === 'function') {
                showErrorMessage("无法获取检测指标数据，请检查后端服务");
            }
        }
    });
}

/**
 * 在页面上显示检测指标
 * 将检测用时和正确率显示在指定的DOM元素中
 */
function displayMetricsOnPage(data) {
    // 显示检测用时
    var timeElement = document.getElementById('detection_time');
    if (timeElement) {
        timeElement.textContent = data.time.toFixed(4) + ' 秒';
    }
    
    // 显示正确率
    var accuracyElement = document.getElementById('detection_accuracy');
    if (accuracyElement) {
        accuracyElement.textContent = data.accuracy.toFixed(2) + '%';
    }
    
    // 显示精确率
    var precisionElement = document.getElementById('detection_precision');
    if (precisionElement) {
        precisionElement.textContent = data.precision.toFixed(2) + '%';
    }
    
    // 显示召回率
    var recallElement = document.getElementById('detection_recall');
    if (recallElement) {
        recallElement.textContent = data.recall.toFixed(2) + '%';
    }
    
    // 显示F1分数
    var f1Element = document.getElementById('detection_f1');
    if (f1Element) {
        f1Element.textContent = data.f1_score.toFixed(2);
    }
    
    // 显示模型信息
    var modelNameElement = document.getElementById('model_name');
    if (modelNameElement && data.model_info) {
        modelNameElement.textContent = data.model_info.name;
    }
    
    // 显示详细统计
    if (data.details) {
        var tpElement = document.getElementById('tp_count');
        var tnElement = document.getElementById('tn_count');
        var fpElement = document.getElementById('fp_count');
        var fnElement = document.getElementById('fn_count');
        
        if (tpElement) tpElement.textContent = data.details.tp;
        if (tnElement) tnElement.textContent = data.details.tn;
        if (fpElement) fpElement.textContent = data.details.fp;
        if (fnElement) fnElement.textContent = data.details.fn;
    }
}

/**
 * 创建检测指标实时监控面板
 * 在页面上动态创建一个显示检测指标的面板
 */
function createMetricsPanel() {
    var panelHTML = `
        <div id="metrics_panel" style="background: rgba(1,202,217,.2); padding: 15px; border-radius: 5px; color: #fff; margin: 10px 0;">
            <h3 style="margin: 0 0 10px 0; color: rgba(255,255,255,.9);">异常检测性能指标</h3>
            <div style="display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px;">
                <div>
                    <span style="color: rgba(255,255,255,.7);">检测用时：</span>
                    <span id="detection_time" style="color: #67e0e3; font-weight: bold;">-- 秒</span>
                </div>
                <div>
                    <span style="color: rgba(255,255,255,.7);">正确率：</span>
                    <span id="detection_accuracy" style="color: #67e0e3; font-weight: bold;">--%</span>
                </div>
                <div>
                    <span style="color: rgba(255,255,255,.7);">精确率：</span>
                    <span id="detection_precision" style="color: #91cc75; font-weight: bold;">--%</span>
                </div>
                <div>
                    <span style="color: rgba(255,255,255,.7);">召回率：</span>
                    <span id="detection_recall" style="color: #fac858; font-weight: bold;">--%</span>
                </div>
                <div>
                    <span style="color: rgba(255,255,255,.7);">F1分数：</span>
                    <span id="detection_f1" style="color: #ee6666; font-weight: bold;">--</span>
                </div>
                <div>
                    <span style="color: rgba(255,255,255,.7);">模型：</span>
                    <span id="model_name" style="color: #5470c6; font-weight: bold;">--</span>
                </div>
            </div>
            <div style="margin-top: 10px; font-size: 12px; color: rgba(255,255,255,.6);">
                混淆矩阵：
                TP=<span id="tp_count">--</span> 
                TN=<span id="tn_count">--</span> 
                FP=<span id="fp_count">--</span> 
                FN=<span id="fn_count">--</span>
            </div>
        </div>
    `;
    
    // 将面板插入到页面中（需要根据实际页面结构调整插入位置）
    var container = document.getElementById('metrics_container');
    if (container) {
        container.innerHTML = panelHTML;
    }
}

// 初始化异常检测正确率显示
// 取消下面的注释即可启动自动更新
// getDetectionMetrics();
// setInterval(getDetectionMetrics, 30000);  // 每30秒更新一次

/*
使用说明：
1. 在HTML中添加对应的容器元素：
   <div id="metrics_container"></div>  <!-- 指标面板容器 -->
   <div id="accuracy_chart" style="width: 100%; height: 400px;"></div>  <!-- 柱状图 -->
   <div id="accuracy_gauge" style="width: 100%; height: 400px;"></div>  <!-- 仪表盘 -->
   <div id="confusion_matrix" style="width: 100%; height: 400px;"></div>  <!-- 混淆矩阵 -->

2. 后端需要提供API接口 /accuracy_metrics/
   该接口已在 /home/whuserver/桌面/whu/web/model/accuracy.py 中实现
   函数名：accuracy_metrics(request)

3. 返回数据格式（来自accuracy.py）：
   {
       "time": 0.1234,           // 检测运行时间（秒）
       "accuracy": 95.50,        // 正确率（百分比）
       "precision": 93.20,       // 精确率（百分比）
       "recall": 97.80,          // 召回率（百分比）
       "f1_score": 95.40,        // F1分数
       "model_info": {           // 模型信息
           "name": "LSTM-AnomalyDetector",
           "architecture": "...",
           "input_shape": "...",
           "threshold": 0.5
       },
       "details": {              // 详细统计
           "tp": 29,             // 真阳性
           "tn": 66,             // 真阴性
           "fp": 4,              // 假阳性
           "fn": 1,              // 假阴性
           "total": 100,
           "correct": 95,
           "anomaly_count": 30,
           "normal_count": 70
       },
       "formula": {...},         // 计算公式
       "calculation": {...}      // 计算过程
   }

4. 启动方式：
   方式1：取消上面两行注释，自动定时更新
   方式2：手动调用 getDetectionMetrics() 函数
   方式3：在页面加载时调用 createMetricsPanel() 创建面板，然后调用 getDetectionMetrics()

5. 需要在Django的urls.py中配置路由：
   path('accuracy_metrics/', accuracy_metrics, name='accuracy_metrics')
*/
