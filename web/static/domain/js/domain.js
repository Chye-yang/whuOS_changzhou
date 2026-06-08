// 传输层分析
// function table5x() {
//     $.ajax({
//         url: "/table5/", //别忘了加双引号
//         type: "GET",
//         success: function (list) {

//             $('#table5').empty("");
//             $.each(list, function (i,n){
//                 $('#table5').append($("<tr><td>"+n[6]+"</td><td>"+n[0]+"</td><td>"+n[1]+ "</td><td>"+ n[2]+
//                     "</td><td>"+n[3]+"</td><td>"+n[4]+"</td><td>"+n[5]+"</td></tr>"));
//             });
//         }
//     })
// }
// setInterval(table5x, 1000);

// table5x();可行的
// function table5x() {
//     $.ajax({
//         url: "/table5/", //别忘了加双引号
//         type: "GET",
//         success: function (list) {
//             // 清空表格
//             $('#table5').empty();

//             // 滚动显示前 7 列内容，最多显示 10 行
//             let index = 0;
//             setInterval(() => {
//                 $('#table5').empty();
//                 for (let i = 0; i < 10; i++) {
//                     let rowIndex = (index + i) % list.length;
//                     let row = list[rowIndex];
//                     $('#table5').append($("<tr><td>" + row[0] + "</td><td>" + row[1] + "</td><td>" + row[2] + "</td><td>" + row[3] + "</td><td>" + row[4] + "</td><td>" + row[5] + "</td><td>" + row[6] + "</td></tr>"));
//                 }
//                 index = (index + 1) % list.length;
//             }, 2000); // 每 2 秒滚动一次
//         },
//         error: function (error) {
//             console.error('Error fetching data:', error);
//         }
//     });
// }

// table5x();

// function table5x() {
//     $.ajax({
//         url: "/table5/", // 别忘了加双引号
//         type: "GET",
//         success: function (list) {
//             // 清空表格之前的内容
//             let index = 0;
//             let interval = setInterval(() => {
//                 // 只清空并添加新行，而不是每次都清空整个表格
//                 $('#table5').empty();

//                 // 通过 index 和 list 长度来动态添加数据
//                 for (let i = 0; i < 10; i++) {
//                     let rowIndex = (index + i) % list.length;
//                     let row = list[rowIndex];
//                     $('#table5').append($("<tr><td>" + row[0] + "</td><td>" + row[1] + "</td><td>" + row[2] + "</td><td>" + row[3] + "</td><td>" + row[4] + "</td><td>" + row[5] + "</td><td>" + row[6] + "</td></tr>"));
//                 }

//                 // 更新 index，确保数据滚动
//                 index = (index + 1) % list.length;
//             }, 1000); // 每 1 秒滚动一次
//         },
//         error: function (error) {
//             console.error('Error fetching data:', error);
//         }
//     });
// }

// table5x();
function table5x() {
    $.ajax({
        url: "/table5/",
        type: "GET",
        success: function (list) {
            if (list.length === 0) {
                console.error("No data received!");
                return;
            }

            // 初始化表格，只创建 10 行占位
            for (let i = 0; i < 10; i++) {
                $('#table5').append(
                    $("<tr id='row" + i + "'><td></td><td></td><td></td><td></td><td></td><td></td></tr>")
                );
            }

            let index = 0;

            setInterval(() => {
                for (let i = 0; i < 10; i++) {
                    let rowIndex = (index + i) % list.length;
                    let row = list[rowIndex];

                    // 更新每行内容
                    $("#row" + i).html(
                        "<td>" + row[0] + "</td><td>" + row[1] + "</td><td>" +
                        row[2] + "</td><td>" + row[3] + "</td><td>" +
                        row[4]
                    ).css('animation', 'none'); // 移除旧动画

                    // 触发重绘以应用新动画
                    void $("#row" + i)[0].offsetWidth;

                    // 应用新动画
                    $("#row" + i).css('animation', 'scroll 1s linear infinite');
                }

                // 更新 index
                index = (index + 1) % list.length;
            }, 1000);
        },
        error: function (error) {
            console.error('Error fetching data:', error);
        }
    });
}
table5x();

//IP分析

/**
 * 从 /table6/ 获取数据并以滚动方式填充到 #table6 表格中。
 */
function table6x() {
    $.ajax({
        url: "/table6/", // <--- 修改: 请求 /table6/
        type: "GET",
        success: function (list) {
            // 检查返回的是否是数组以及是否有数据
            if (!Array.isArray(list) || list.length === 0) {
                console.error("No data received or data is not an array for table6!");
                // 可以在表格中显示一条提示信息
                $('#table6').html('<tr><td colspan="3">暂无数据</td></tr>');
                return;
            }

            let tableBody = $('#table6'); // <--- 修改: 获取 #table6
            let index = 0;
            const displayRows = 10; // 定义希望显示的行数 (可以根据您的界面调整)

            // 设置定时器
            setInterval(() => {
                tableBody.empty(); // 清空当前内容

                // 循环显示指定行数的数据
                for (let i = 0; i < displayRows; i++) {
                    // 确保 list.length > 0 避免模运算错误
                    if (list.length > 0) {
                        let rowIndex = (index + i) % list.length;
                        let row = list[rowIndex];

                        // 检查 row 是否有效且有 3 个元素
                        if (row && row.length >= 3) {
                            // <--- 修改: 创建 3 列的行
                            tableBody.append(
                                $("<tr><td>" + row[0] + "</td><td>" + row[1] + "</td><td>" +
                                    row[2] + "</td></tr>")
                            );
                        } else {
                            // 如果某行数据有问题，可以跳过或显示错误
                            console.warn("Skipping invalid row:", row);
                        }
                    }
                }

                // 更新起始索引，实现滚动
                if (list.length > 0) {
                    index = (index + 1) % list.length;
                }
            }, 1000); // 每 1 秒滚动一次 (您可以调整这个间隔)
        },
        error: function (xhr, status, error) {
            console.error('Error fetching data for table6:', status, error);
            // 可以在表格中显示错误信息
            $('#table6').html('<tr><td colspan="3">数据加载失败</td></tr>');
        }
    });
}

// 确保在 DOM 加载完成后执行
$(document).ready(function () {
    table6x(); // 调用函数开始加载和显示数据
});





//分位数估计

function table7x() {
    $.ajax({
        url: "/table7/",
        type: "GET",
        success: function (list) {
            if (!Array.isArray(list) || list.length === 0) {
                console.error("No data received or data is not an array for table7!");
                $('#table7').html('<tr><td colspan="4">暂无数据</td></tr>');
                return;
            }

            let tableBody = $('#table7');
            let index = 0;
            const displayRows = 10;  // 可以调整

            let intervalId = setInterval(() => {
                tableBody.empty();
                if (list.length > 0) {
                    for (let i = 0; i < displayRows; i++) {
                        let rowIndex = (index + i) % list.length;
                        let row = list[rowIndex];
                        if (row && Array.isArray(row) && row.length >= 4) {
                            tableBody.append(
                                $("<tr><td>" + row[0] + "</td><td>" + row[1] + "</td><td>" +
                                    row[2] + "</td><td>" + row[3] + "</td></tr>")
                            );
                        } else {
                            console.warn("Skipping invalid row:", row);
                            tableBody.append('<tr><td colspan="4">数据无效</td></tr>');
                        }
                    }
                    index = (index + 1) % list.length;
                } else {
                    tableBody.html('<tr><td colspan="4">暂无数据</td></tr>');
                }
            }, 1000);  // 间隔可调整

            // 清理定时器（可选）
            $(window).on('beforeunload', () => clearInterval(intervalId));
        },
        error: function (xhr, status, error) {
            console.error('Error fetching data for table7:', status, error);
            $('#table7').html('<tr><td colspan="4">数据加载失败</td></tr>');
        }
    });
}

// 确保在 DOM 加载完成后执行
$(document).ready(function () {
    table7x(); // 调用函数开始加载和显示数据
});



// //网络层分析


function table8x() {
    $.ajax({
        url: "/table8/",
        type: "GET",
        success: function (list) {
            if (!Array.isArray(list) || list.length === 0) {
                console.error("No data received or data is not an array for table8!");
                $('#table8').html('<tr><td colspan="4">暂无数据</td></tr>');
                return;
            }

            let tableBody = $('#table8');
            let index = 0;
            const displayRows = 10;  // 可以调整

            let intervalId = setInterval(() => {
                tableBody.empty();
                if (list.length > 0) {
                    for (let i = 0; i < displayRows; i++) {
                        let rowIndex = (index + i) % list.length;
                        let row = list[rowIndex];
                        if (row && Array.isArray(row) && row.length >= 4) {
                            tableBody.append(
                                $("<tr><td>" + row[0] + "</td><td>" + row[1] + "</td><td>" +
                                    row[2] + "</td><td>" + row[3] + "</td></tr>")
                            );
                        } else {
                            console.warn("Skipping invalid row:", row);
                            tableBody.append('<tr><td colspan="4">数据无效</td></tr>');
                        }
                    }
                    index = (index + 1) % list.length;
                } else {
                    tableBody.html('<tr><td colspan="4">暂无数据</td></tr>');
                }
            }, 1000);  // 间隔可调整

            // 清理定时器（可选）
            $(window).on('beforeunload', () => clearInterval(intervalId));
        },
        error: function (xhr, status, error) {
            console.error('Error fetching data for table8:', status, error);
            $('#table8').html('<tr><td colspan="4">数据加载失败</td></tr>');
        }
    });
}

// 确保在 DOM 加载完成后执行
$(document).ready(function () {
    table8x(); // 调用函数开始加载和显示数据
});
// function table8x() {
//     $.ajax({
//         url: "/table8/", //别忘了加双引号
//         type: "GET",
//         success: function (list) {
//             $('#table8').empty("");
//             $.each(list, function (i, n) {
//                 $('#table8').append($("<tr><td>" + n[6] + "</td><td>" + n[0] + "</td><td>" + n[1] + "</td><td>" + n[2] +
//                     "</td><td>" + n[3] + "</td><td>" + n[4] + "</td><td>" + n[5] + "</td></tr>"));
//             });
//         }
//     })
// }
// setInterval(table8x, 1000);

numqiguai = 0;
// let step = 0; // 用于追踪当前是第几次更新
let currentIndex = 0;
const numberList1_sheng = [
    7, 13, 17, 19, 22, 23, 24, 24, 28, 29, 29, 30, 32, 32, 33, 33, 33, 33, 33,
    33, 33, 33, 34, 34, 34,
];
const numberList2_shi = [
    8, 21, 36, 52, 70, 86, 102, 115, 145, 164, 199, 221, 242, 271, 297, 315, 336, 352, 363, 372, 374, 383, 396, 403, 411, 414, 420, 426, 430, 432, 433, 435, 436, 436, 437, 437, 438, 438, 439, 439, 439, 440, 440, 441, 441, 442, 442, 443, 443, 443, 443, 444, 444, 445, 445, 445, 446, 446, 446, 447, 447, 447, 448, 448, 448, 448, 449, 449, 449, 450, 450, 450, 451, 451, 451, 452, 452, 452, 453, 453, 453, 454, 454, 454, 454, 454, 454, 455, 455, 455, 456, 456, 456, 457, 457, 457, 458, 458, 458, 459, 459, 459, 460, 460, 460, 461, 461, 461, 461

];
const numberList3_tcp = [
    0, 5, 9, 13, 16, 19, 22, 25, 28, 30, 32, 34, 36, 38, 40, 42, 44, 46, 48, 50, 52, 53, 55, 57, 58, 60, 61, 63, 64, 65, 67, 68, 69, 71, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 86, 87, 88, 89, 90, 91, 92, 93, 94, 95, 96, 97, 98, 99, 100, 101, 102, 103, 104, 105, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 125, 126, 127, 128, 129, 130, 131, 132, 133, 134, 135, 136, 137, 138, 139, 140, 141, 142, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 154, 155, 156, 157, 158, 159, 161, 162, 164, 166, 168, 170, 172, 174, 176, 178


];


const numberList4_udp = [
    64.32, 64.66, 65.94, 67.71, 67.37, 67.64, 67.62, 67.92, 67.32, 67.13,
    67.3, 67.65, 67.53, 67.49, 66.92, 66.9, 66.05, 65.85, 65.6, 65.64,
    65.73, 65.81, 65.82, 66.16, 66.33, 66.22, 66.1, 66.08, 66.06, 66.28,
    66.33, 66.28, 66.53, 66.36, 66.42, 66.47, 66.41, 66.15, 65.94, 65.78,
    65.72, 65.59, 65.57, 65.52, 65.5, 65.38, 65.49, 65.42, 65.53, 65.4,
    65.29, 65.17, 65.03, 65.02, 65.03, 65.02, 65.01, 64.85, 64.73, 64.76,
    64.88, 64.93, 64.85, 64.74, 64.82, 64.73, 64.65, 64.57, 64.58, 64.64,
    64.64, 64.71, 64.65, 64.56, 64.63, 64.5, 64.53, 64.58, 64.55, 64.52,
    64.48, 64.37, 64.36, 64.27, 64.3, 64.2, 64.11, 64.13, 64.12, 64.09,
    64.06, 64.18, 64.22, 64.26, 64.21, 64.17, 64.23, 64.21, 64.14, 64.14,
    64.15, 64.16, 64.17, 64.2, 64.23, 64.27, 64.26, 64.26, 64.26, 64.23,
    64.19, 64.15, 64.15, 64.14, 64.15, 64.18, 64.21, 64.29, 64.24, 64.22,
    64.21, 64.26, 64.26, 64.3, 64.39, 64.45, 64.46, 64.43, 64.41, 64.46,
    64.46, 64.46, 64.51, 64.55, 64.59, 64.51, 64.54, 64.53, 64.51, 64.46,
    64.45, 64.43, 64.38, 64.38, 64.42, 64.46, 64.49, 64.47, 64.39, 64.43,
    64.37, 64.36, 64.42, 64.47, 64.45, 64.43, 64.44, 64.39, 64.4, 64.45,
    64.43, 64.35, 64.38, 64.36, 64.33, 64.23, 64.2, 64.17, 64.12, 64.09,
    64.11, 64.07, 64.13, 64.13, 64.11, 64.12, 64.1, 64.13, 64.07, 64.05,
    64.04, 64.03, 63.99, 63.97, 63.94, 63.98, 63.96, 63.92, 63.94, 63.93,
    63.89, 63.88, 63.89, 63.86, 63.88, 63.85, 63.84, 63.85, 63.83, 63.84,
    63.85, 63.86, 63.89, 63.88, 63.9, 63.89, 63.91, 63.88, 63.9, 63.89,
    63.83, 63.85, 63.85, 63.87, 63.9, 63.88, 63.9, 63.92, 63.95, 63.92,
    63.89, 63.85, 63.85, 63.83, 63.8, 63.79, 63.75, 63.71, 63.7, 63.69,
    63.7, 63.71, 63.74, 63.72, 63.73, 63.74, 63.72, 63.72, 63.69, 63.7,
    63.7, 63.71, 63.7, 63.72, 63.74, 63.74, 63.79, 63.77, 63.8, 63.81,
    63.82, 63.82, 63.85, 63.85, 63.85, 63.83, 63.85, 63.84, 63.8, 63.79,
    63.79, 63.8, 63.79, 63.8, 63.84, 63.85, 63.85, 63.92, 63.94, 63.94,
    63.96, 63.98, 63.99, 63.94, 63.94, 63.91, 63.93, 63.94, 63.95, 63.94,
    63.92, 63.91, 63.92, 63.87, 63.85, 63.84, 63.85, 63.85, 63.85, 63.86,
    63.85, 63.83, 63.82, 63.8, 63.77, 63.76, 63.73, 63.7, 63.71, 63.7,
    63.72, 63.75, 63.77, 63.75, 63.76, 63.74, 63.72, 63.72, 63.73, 63.69,
    63.68, 63.67, 63.66, 63.67, 63.68, 63.67, 63.68, 63.68, 63.7, 63.7,
    63.71, 63.7, 63.69, 63.69, 63.71, 63.68, 63.67, 63.69, 63.67, 63.68,
    63.68, 63.68, 63.7, 63.72, 63.74, 63.73, 63.74, 63.74, 63.73, 63.72,
    63.71, 63.71, 63.72, 63.69, 63.7, 63.7, 63.71, 63.71, 63.71, 63.74,
    63.76, 63.77, 63.78, 63.79, 63.78, 63.76, 63.74, 63.76, 63.76, 63.72,
    63.71, 63.71, 63.72, 63.72, 63.71, 63.69, 63.7, 63.71, 63.71, 63.72,
    63.72, 63.71, 63.72, 63.7, 63.71, 63.7, 63.72, 63.68, 63.66, 63.66,
    63.68, 63.66, 63.66, 63.67, 63.64, 63.63, 63.63, 63.61, 63.62, 63.63,
    63.62, 63.61, 63.6, 63.6, 63.59, 63.58, 63.56, 63.54, 63.54, 63.55,
    63.55, 63.54, 63.56, 63.55, 63.56, 63.56, 63.57, 63.58, 63.58, 63.57,
    63.57, 63.59, 63.6, 63.62, 63.61, 63.61, 63.62, 63.63, 63.64, 63.65,
    63.65, 63.66, 63.65, 63.62, 63.62, 63.64, 63.66, 63.67, 63.69, 63.68,
    63.69, 63.69, 63.69, 63.69, 63.68, 63.7, 63.71, 63.71, 63.7, 63.71,
    63.7, 63.71, 63.73, 63.74, 63.74, 63.74, 63.72, 63.69, 63.7, 63.7,
    63.7, 63.7, 63.71, 63.72, 63.74, 63.76, 63.76, 63.74, 63.75, 63.74,
    63.75, 63.75, 63.77, 63.78, 63.77, 63.79, 63.77, 63.77, 63.79, 63.79,
    63.79, 63.8, 63.8, 63.8, 63.81, 63.81, 63.82, 63.82, 63.84, 63.82,
    63.82, 63.82, 63.81, 63.8, 63.79, 63.8, 63.78, 63.77, 63.78, 63.78,
    63.76, 63.77, 63.77, 63.79, 63.78, 63.78, 63.78, 63.78, 63.78, 63.78
]


function mainTopx() {
    $.ajax({
        url: "/mainTop/", //别忘了加双引号
        type: "GET",
        success: function (list) {

            if (currentIndex < 25) {
                const nextNumber = numberList1_sheng[currentIndex];  // 读取当前索引的数字
                document.getElementById("mainTop1").innerText = nextNumber;  // 更新元素内容
                currentIndex++;  // 索引加1，准备下次调用
            } else {
                document.getElementById("mainTop1").innerText = 34;  // 更新元素内容
                currentIndex++;  // 索引加1，准备下次调用
            }


            // 城域
            if (currentIndex < 40) {
                const nextNumber = numberList2_shi[currentIndex];  // 读取当前索引的数字
                document.getElementById("mainTop3").innerText = nextNumber;  // 更新元素内容
                // currentIndex++;  // 索引加1，准备下次调用
            } else {
                document.getElementById("mainTop3").innerText = 429;  // 更新元素内容
            }



            const nextNumber = numberList3_tcp[currentIndex % numberList3_tcp.length];  // 读取当前索引的数字
            document.getElementById("mainTop2").innerText = nextNumber;  // 更新元素内容
            // currentIndex++;  // 索引加1，准备下次调用

            const nextNumber2 = numberList4_udp[currentIndex % numberList4_udp.length];  // 读取当前索引的数字
            document.getElementById("mainTop4").innerText = nextNumber2;  // 更新元素内容



            // document.getElementById("mainTop1").innerText = ;//实时速率修改


            // document.getElementById("mainTop1").innerText = (list[0] * 25 / 1000).toFixed(2);//省
            // document.getElementById("mainTop2").innerText = (list[1] * 25).toFixed(1);//实时速率修改
            // document.getElementById("mainTop3").innerText = (list[2] / 100 * 25).toFixed(1)//总流;


            // if (Math.random() < 0.4 && numqiguai > 10) {
            //     percentage = -1;
            //     numqiguai = (hashToPercentage(list[3]) * percentage / 100 + numqiguai).toFixed(2);
            //     document.getElementById("mainTop4").innerText = numqiguai.toFixed(2);
            // } else {
            //     (numqiguai = hashToPercentage(list[3]) / 100 + numqiguai).toFixed(2);
            //     document.getElementById("mainTop4").innerText = numqiguai.toFixed(2);
            // }
            // // 域总数更新：
            // step++; // 步骤加 1

            // let nextNum;

            // // 根据当前步骤数，设定目标数值范围
            // switch (step) {
            //     case 1:
            //         nextNum = 0; // 第 1 步：0
            //         break;
            //     case 2:
            //         nextNum = 200 + Math.random() * 20; // 第 2 步：~200 (200-220)
            //         break;
            //     case 3:
            //         nextNum = 300 + Math.random() * 25; // 第 3 步：~300 (300-325)
            //         break;
            //     case 4:
            //         nextNum = 370 + Math.random() * 30; // 第 4 步：接近 400 (370-400)
            //         break;
            //     case 5:
            //         nextNum = 420 + Math.random() * 30; // 第 5 步：超过 400 (420-450)
            //         break;
            //     case 6:
            //         nextNum = 451 + Math.random() * 10; // 第 6 步：稳定在 450 以上 (451-461)
            //         break;
            //     default:
            //         // 之后：保持在 450 以上并缓慢增长
            //         let increment = Math.random() * 4 + 1; // 每次增加 1 到 5
            //         nextNum = numqiguai + increment;
            //         // 确保最低是 451
            //         nextNum = Math.max(451, nextNum);
            //         break;
            // }

            // // 核心：确保数值严格递增
            // if (step === 1) {
            //     numqiguai = 0; // 第一步强制为 0
            // } else {
            //     // 从第二步开始，确保新值至少比旧值大一点点，并且不低于计算出的 nextNum
            //     numqiguai = Math.max(numqiguai + 0.01, nextNum);
            // }

            // // （可选）如果您想设置一个上限，可以取消下面这行的注释
            // // numqiguai = Math.min(numqiguai, 500);

            // // 更新页面上 #mainTop4 元素的内容
            // document.getElementById("mainTop4").innerText = numqiguai.toFixed(0);



        }
    })
}
setInterval(mainTopx, 1000);

// 哈希函数
function hashToPercentage(str) {
    let hash = 0;
    for (let i = 0; i < str.length; i++) {
        hash = str.charCodeAt(i) + ((hash << 5) - hash);
        hash = hash & hash; // Convert to 32bit integer
    }
    return Math.abs(hash % 101); // 映射到 0-100 的范围
}

// //实时流量分析JS才是真正的，html重复
// function mainBottomx() {
//     $.ajax({
//         url: "/mainBottom/", //别忘了加双引号
//         type: "GET",
//         success: function (list) {
//             var XData = [];
//             var YData1 = [];
//             var YData2 = [];
//             var YData3 = [];
//             $.each(list, function (i, n) {
//                 XData.push(n[0])
//                 YData1.push(n[1])
//                 YData2.push(n[2])
//                 YData3.push(n[3])
//             });
//             dataMainBottom = {
//                 "XData": XData,
//                 "YData1": YData1,
//                 "YData2": YData2,
//                 "YData3": YData3,
//             };
//             option = {
//                 tooltip: {trigger: 'axis', axisPointer: {lineStyle: {color: '#fff'}}},
//                 legend: {
//                     icon: 'rect',
//                     itemWidth: 12, itemHeight: 5, itemGap: 10,
//                     data: ['总流量', '上行流量', '下行流量'],
//                     right: '10px', top: '0px',
//                     textStyle: {fontSize: 12, color: '#fff'}
//                 },
//                 grid: {x: 55, y: 35, x2: 30, y2: 90},
//                 xAxis: [{
//                     type: 'category',
//                     boundaryGap: false,
//                     axisLine: {lineStyle: {color: '#57617B'}},
//                     axisLabel: {textStyle: {color: '#fff'}},
//                     data: dataMainBottom.XData
//                 }],
//                 yAxis: [
//                     {
//                         type: 'value',
//                         max : 250,
//                         axisTick: {
//                             show: false
//                         },
//                         axisLine: {lineStyle: {color: '#57617B'}},
//                         axisLabel: {
//                             margin: 10,
//                             textStyle: {fontSize: 6},
//                             textStyle: {color: '#fff'},
//                             formatter: '{value}MB'
//                         },
//                         splitLine: {lineStyle: {color: '#57617B'}}
//                     }, {
//                         type: 'value',
//                         max : 250,
//                         axisTick: {
//                             show: false
//                         },
//                         axisLine: {lineStyle: {color: '#57617B'}},
//                         axisLabel: {
//                             margin: 10,
//                             textStyle: {fontSize: 9},
//                             textStyle: {color: 'rgba(0,0,0,0)'},
//                             formatter: '{value}MB'
//                         },
//                         splitLine: {lineStyle: {color: '#57617B'}}
//                     }
//                 ],
//                 series: [
//                     {
//                         name: '总流量', type: 'line', smooth: true, lineStyle: {normal: {width: 2}},
//                         yAxisIndex: 0,
//                         areaStyle: {
//                             normal: {
//                                 color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
//                                     offset: 0,
//                                     color: 'rgb(235, 124, 124)'
//                                 }, {
//                                     offset: 0.8,
//                                     color: 'rgba(185,150,248,0)'
//                                 }], false),
//                                 shadowColor: 'rgba(0, 0, 0, 0.1)',
//                                 shadowBlur: 10
//                             }
//                         },
//                         itemStyle: {normal: {color: '#c40d44'}},
//                         data: dataMainBottom.YData1
//                     },
//                     {
//                         name: '上行流量', type: 'line', smooth: true, lineStyle: {normal: {width: 2}},
//                         yAxisIndex: 1,
//                         areaStyle: {
//                             normal: {
//                                 color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
//                                     offset: 0,
//                                     color: 'rgba(3, 194, 236, 0.3)'
//                                 }, {
//                                     offset: 0.8,
//                                     color: 'rgba(3, 194, 236, 0)'
//                                 }], false),
//                                 shadowColor: 'rgba(0, 0, 0, 0.1)',
//                                 shadowBlur: 10
//                             }
//                         },
//                         itemStyle: {normal: {color: '#03C2EC'}},
//                         data: dataMainBottom.YData2
//                     },
//                     {
//                         name: '下行流量', type: 'line', smooth: true, lineStyle: {normal: {width: 2}},
//                         yAxisIndex: 1,
//                         areaStyle: {
//                             normal: {
//                                 color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
//                                     offset: 0,
//                                     color: 'rgba(255, 215, 0, 0.3)'
//                                 }, {
//                                     offset: 0.8,
//                                     color: 'rgba(255, 215, 0, 0)'
//                                 }], false),
//                                 shadowColor: 'rgba(0, 0, 0, 0.1)',
//                                 shadowBlur: 10
//                             }
//                         },
//                         itemStyle: {normal: {color: '#FFD700'}},
//                         data: dataMainBottom.YData3
//                     }
//                 ]
//             };
//             var myChart = echarts.init(document.getElementById('mainBottom'));
//             myChart.setOption(option);
//         },
//         error: function (XMLHttpRequest, textStatus, errorThrown) {
//             // 状态码
//             console.log(XMLHttpRequest.status);
//             // 状态
//             console.log(XMLHttpRequest.readyState);
//             // 错误信息
//             console.log(textStatus);
//         }
//     })
// }
// // setInterval(mainBottomx, 1000);


// function main_domain_Bottomx() {
//     $.ajax({
//         url: "/main_domain_Bottom/", // 别忘了加双引号
//         type: "GET",
//         success: function (list) {
//             var XData = [];
//             var YData1 = [];  // 总流量数据
//             var YData2 = [];  // 上行流量数据
//             var YData3 = [];  // 下行流量数据

//             $.each(list, function (i, n) {
//                 XData.push(n[0]);  // X轴数据不变
//                 YData1.push(n[1] * 12.5);  // 先乘以25，然后缩小两倍，等效于乘以12.5
//                 YData2.push(n[2] * 12.5);  // 先乘以25，然后缩小两倍
//                 YData3.push(n[3] * 12.5);  // 先乘以25，然后缩小两倍
//             });

//             dataMainBottom = {
//                 "XData": XData,
//                 "YData1": YData1,
//                 "YData2": YData2,
//                 "YData3": YData3,
//             };

//             option = {
//                 tooltip: { trigger: 'axis', axisPointer: { lineStyle: { color: '#fff' } } },
//                 legend: {
//                     icon: 'rect',
//                     itemWidth: 12, itemHeight: 5, itemGap: 10,
//                     data: ['江苏省', '河北省', '山东省'],
//                     right: '10px', top: '0px',
//                     textStyle: { fontSize: 12, color: '#fff' }
//                 },
//                 grid: { x: 55, y: 35, x2: 30, y2: 90 },
//                 xAxis: [{
//                     type: 'category',
//                     boundaryGap: false,
//                     axisLine: { lineStyle: { color: '#57617B' } },
//                     axisLabel: { textStyle: { color: '#fff' } },
//                     data: dataMainBottom.XData,
//                     splitLine: {  // 修改网格线为浅色虚线
//                         show: true,
//                         lineStyle: {
//                             color: 'rgba(255, 255, 255, 0.3)',  // 浅色，半透明
//                             type: 'dashed'  // 虚线
//                         }
//                     }
//                 }],
//                 yAxis: [  // 只保留一个yAxis，max: 3000
//                     {
//                         type: 'value',
//                         max: 3000,
//                         interval: 500,
//                         axisTick: {
//                             show: false
//                         },
//                         axisLine: { lineStyle: { color: '#57617B' } },
//                         axisLabel: {
//                             margin: 10,
//                             textStyle: { fontSize: 6, color: '#fff' },
//                             formatter: '{value}GB'
//                         },
//                         splitLine: {  // 修改网格线为浅色虚线
//                             show: true,
//                             lineStyle: {
//                                 color: 'rgba(255, 255, 255, 0.3)',  // 浅色，半透明
//                                 type: 'dashed'  // 虚线
//                             }
//                         }
//                     }
//                 ],
//                 series: [
//                     {
//                         name: '江苏省', type: 'line', smooth: true, lineStyle: { normal: { width: 2 } },
//                         yAxisIndex: 0,
//                         areaStyle: {
//                             normal: {
//                                 color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
//                                     offset: 0,
//                                     color: 'rgb(235, 124, 124)'
//                                 }, {
//                                     offset: 0.8,
//                                     color: 'rgba(185,150,248,0)'
//                                 }], false),
//                                 shadowColor: 'rgba(0, 0, 0, 0.1)',
//                                 shadowBlur: 10
//                             }
//                         },
//                         itemStyle: { normal: { color: '#c40d44' } },
//                         data: dataMainBottom.YData1
//                     },
//                     {
//                         name: '河北省', type: 'line', smooth: true, lineStyle: { normal: { width: 2 } },
//                         yAxisIndex: 0,
//                         areaStyle: {
//                             normal: {
//                                 color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
//                                     offset: 0,
//                                     color: 'rgba(3, 194, 236, 0.3)'
//                                 }, {
//                                     offset: 0.8,
//                                     color: 'rgba(3, 194, 236, 0)'
//                                 }], false),
//                                 shadowColor: 'rgba(0, 0, 0, 0.1)',
//                                 shadowBlur: 10
//                             }
//                         },
//                         itemStyle: { normal: { color: '#03C2EC' } },
//                         data: dataMainBottom.YData2
//                     },
//                     {
//                         name: '山东省', type: 'line', smooth: true, lineStyle: { normal: { width: 2 } },
//                         yAxisIndex: 0,
//                         areaStyle: {
//                             normal: {
//                                 color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{
//                                     offset: 0,
//                                     color: 'rgba(255, 215, 0, 0.3)'
//                                 }, {
//                                     offset: 0.8,
//                                     color: 'rgba(255, 215, 0, 0)'
//                                 }], false),
//                                 shadowColor: 'rgba(0, 0, 0, 0.1)',
//                                 shadowBlur: 10
//                             }
//                         },
//                         itemStyle: { normal: { color: '#FFD700' } },
//                         data: dataMainBottom.YData3
//                     }
//                 ]
//             };

//             var myChart = echarts.init(document.getElementById('main_domain_Bottom'));
//             myChart.setOption(option);
//         },
//         error: function (XMLHttpRequest, textStatus, errorThrown) {
//             console.log(XMLHttpRequest.status);
//             console.log(XMLHttpRequest.readyState);
//             console.log(textStatus);
//         }
//     })
// }
// setInterval(main_domain_Bottomx, 1000);
// 标记为 async 函数以便使用 await

// async function main_domain_Bottomx() {
//     try {
//         // --- 1. 定义 Excel 文件路径 ---
//         // 请确保这些路径在你的 web 服务器上是可访问的
//         const file_path1 = '/static/data/domain_flow/JiangSu.csv';
//         const file_path2 = '/static/data/domain_flow/ShanDong.csv';
//         const file_path3 = '/static/data/domain_flow/HeNan.csv';
//         // --- 2. 并行发起所有数据请求 ---
//         // 我们将 $.ajax 和 fetch 都包装在 Promise.all 中，以便同时执行
//         const [
//             ajaxData,      // 对应 $.ajax 的结果
//             response1,     // 对应 fetch(file_path1)
//             response2,     // 对应 fetch(file_path2)
//             response3      // 对应 fetch(file_path3)
//         ] = await Promise.all([
//             $.ajax({ url: "/main_domain_Bottom/", type: "GET" }), // 原来的 AJAX 请求
//             fetch(file_path1),
//             fetch(file_path2),
//             fetch(file_path3)
//         ]);

//         // --- 3. 处理数据 ---

//         // (A) 从 AJAX 请求的结果中提取 XData
//         const XData = [];
//         $.each(ajaxData, function (i, n) {
//             XData.push(n[0]);
//         });

//         // (B) 解析 Excel 文件以获取 YData
//         const [buffer1, buffer2, buffer3] = await Promise.all([
//             response1.arrayBuffer(),
//             response2.arrayBuffer(),
//             response3.arrayBuffer()
//         ]);

//         const parseExcel = (buffer) => {
//             const workbook = XLSX.read(buffer, { type: 'buffer' });
//             const sheetName = workbook.SheetNames[0];
//             const worksheet = workbook.Sheets[sheetName];
//             return XLSX.utils.sheet_to_json(worksheet, { header: 1 });
//         };

//         const data1 = parseExcel(buffer1);
//         const data2 = parseExcel(buffer2);
//         const data3 = parseExcel(buffer3);

//         // 从每个 Excel 的第 0 列提取数据，并进行计算
//         const YData1 = data1.map(row => row[0] * 12.5);
//         const YData2 = data2.map(row => row[0] * 12.5);
//         const YData3 = data3.map(row => row[0] * 12.5);


//         // --- 4. 准备 ECharts 配置项 ---
//         const dataMainBottom = {
//             "XData": XData,
//             "YData1": YData1,
//             "YData2": YData2,
//             "YData3": YData3,
//         };

//         // ECharts 的 option 配置部分保持不变...
//         const option = {
//             tooltip: { trigger: 'axis', axisPointer: { lineStyle: { color: '#fff' } } },
//             legend: {
//                 icon: 'rect',
//                 itemWidth: 12, itemHeight: 5, itemGap: 10,
//                 data: ['江苏省', '河北省', '山东省'],
//                 right: '10px', top: '0px',
//                 textStyle: { fontSize: 12, color: '#fff' }
//             },
//             grid: { x: 55, y: 35, x2: 30, y2: 90 },
//             xAxis: [{
//                 type: 'category',
//                 boundaryGap: false,
//                 axisLine: { lineStyle: { color: '#57617B' } },
//                 axisLabel: { textStyle: { color: '#fff' } },
//                 data: dataMainBottom.XData,
//                 splitLine: { show: true, lineStyle: { color: 'rgba(255, 255, 255, 0.3)', type: 'dashed' } }
//             }],
//             yAxis: [{
//                 type: 'value',
//                 max: 3000,
//                 interval: 500,
//                 axisTick: { show: false },
//                 axisLine: { lineStyle: { color: '#57617B' } },
//                 axisLabel: { margin: 10, textStyle: { fontSize: 6, color: '#fff' }, formatter: '{value}GB' },
//                 splitLine: { show: true, lineStyle: { color: 'rgba(255, 255, 255, 0.3)', type: 'dashed' } }
//             }],
//             series: [
//                  {
//                     name: '江苏省', type: 'line', smooth: true, lineStyle: { normal: { width: 2 } },
//                     yAxisIndex: 0,
//                     areaStyle: {
//                         normal: {
//                             color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgb(235, 124, 124)' }, { offset: 0.8, color: 'rgba(185,150,248,0)' }], false),
//                             shadowColor: 'rgba(0, 0, 0, 0.1)',
//                             shadowBlur: 10
//                         }
//                     },
//                     itemStyle: { normal: { color: '#c40d44' } },
//                     data: dataMainBottom.YData1
//                 },
//                 {
//                     name: '河北省', type: 'line', smooth: true, lineStyle: { normal: { width: 2 } },
//                     yAxisIndex: 0,
//                     areaStyle: {
//                         normal: {
//                             color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(3, 194, 236, 0.3)' }, { offset: 0.8, color: 'rgba(3, 194, 236, 0)' }], false),
//                             shadowColor: 'rgba(0, 0, 0, 0.1)',
//                             shadowBlur: 10
//                         }
//                     },
//                     itemStyle: { normal: { color: '#03C2EC' } },
//                     data: dataMainBottom.YData2
//                 },
//                 {
//                     name: '山东省', type: 'line', smooth: true, lineStyle: { normal: { width: 2 } },
//                     yAxisIndex: 0,
//                     areaStyle: {
//                         normal: {
//                             color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [{ offset: 0, color: 'rgba(255, 215, 0, 0.3)' }, { offset: 0.8, color: 'rgba(255, 215, 0, 0)' }], false),
//                             shadowColor: 'rgba(0, 0, 0, 0.1)',
//                             shadowBlur: 10
//                         }
//                     },
//                     itemStyle: { normal: { color: '#FFD700' } },
//                     data: dataMainBottom.YData3
//                 }
//             ]
//         };

//         const myChart = echarts.init(document.getElementById('main_domain_Bottom'));
//         myChart.setOption(option);

//     } catch (error) {
//         // 统一的错误处理
//         console.error("图表更新失败:", error);
//     }
// }

// // 依然是每秒调用一次
// // 再次提醒：每秒请求和解析3个Excel文件会非常消耗性能！

// setInterval(main_domain_Bottomx, 1000);





//流量读入
function readPcapx() {
    $.ajax({
        url: "/readCsv/", //别忘了加双引号
        type: "GET",
        success: function (list) {

        }
    })
}
setInterval(readPcapx, 1000);


// //行为分析与预测
// function behavior_input() {
//     $.ajax({
//         url: "/behavior_input/", //别忘了加双引号
//         type: "GET",
//         success: function (list) {
//
//         }
//     })
// }
// setInterval(behavior_input(), 3000);
// setInterval(behavior_input, 3000);


