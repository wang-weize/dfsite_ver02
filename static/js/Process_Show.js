// 柱状图模块（右侧）
(function () {
    // 1.实例化对象
    var myChart = echarts.init(document.querySelector(".chart"))
    var sam_data = [1,1,3,2,5,3,2]
    // 2.指定配置项和数据
    var option = {
        color: ["#43D4E8"],
        tooltip: {
            trigger: 'axis',
            axisPointer: { // 坐标轴指示器，坐标轴触发有效
                type: 'shadow' // 默认为直线，可选为：'line' | 'shadow'
            }
        },
        // 修改图表的大小
        grid: {
            left: '0%',
            top: "6%",
            right: '0%',
            bottom: '4%',
            containLabel: true
        },
        // x轴
        xAxis: [{
            type: 'category',
            data: [
                "pass?",
                "score",
                "数据3",
                "数据4",
                "数据5",
                "数据6",
                "数据7",
            ],
            axisTick: {
                alignWithLabel: true
            },
            // 修改刻度标签相关样式
            axisLabel: {
                color: "rgba(255, 255, 255, 0.6)",
                fontSize: "14",
                margin: 0, //刻度标签与轴线之间的距离
                interval: 0, //坐标轴刻度标签的显示间隔,0为强制显示所有
            },
            // 坐标轴的样式设置
            axisLine: {
                show: false,
            },
        }],
        yAxis: [{
            type: 'value',
            // 修改刻度标签相关样式
            axisLabel: {
                color: "rgba(255, 255, 255, 0.6)",
                fontSize: "14",
            },
            // 坐标轴的样式设置
            axisLine: {
                lineStyle: {
                    color: "rgba(255,255,255,.1)",
                    // y轴线条粗细
                    width: 2,
                }
            },
            // y轴分割线的样式设置(横向的线)
            splitLine: {
                lineStyle: {
                    color: "rgba(255,255,255,.1)",
                }
            }
        }],
        series: [{
            name: '数值',
            type: 'bar',
            // 柱形图的宽度
            barWidth: '40%',
            data: sam_data,
            itemStyle: {
                // 修改柱子的圆角
                barBorderRadius: 5,
            },
            label: {
                    normal: {
                        show: true,
                        fontSize: 12,
                        color: "#43D4E8",
                        // 在柱子外显示
                    position: "outside",
                    }
                }
        }]
    };
    // 3.把配置项给实例对象
    myChart.setOption(option);
    // 4.让图表跟随屏幕自动去缩放适应,window全局监听，只需要写一次
    window.addEventListener("resize", function () {
        myChart.resize();
    });
})();