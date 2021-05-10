// 柱状图模块1（左侧第一行）
(function () {
    // 1.实例化对象
    var myChart = echarts.init(document.querySelector(".chart1"))
    //var data1 = [{{ a.faceswap|safe }}, {{ a.dflab|safe }}, {{a.fsw_gen}}, {{a.lipsync}}, {{a.alae}}, 89];
    var data2 = [95, 95, 95, 95, 95, 95];
    // 2.指定配置项和数据
    var option = {
        color: ["#43D4E8", "#F6A64A"],
        // title: {
        //     text: '该API抗攻击手段的成功率',
        //     subtext: '数据来自我们的数据库'
        // },
        tooltip: {
            trigger: 'axis',
            axisPointer: {
                type: 'shadow',
            },
            formatter: '{b0}<br/>{a0}:{c0}%<br/>{a1}:{c1}%',
        },
        // 图例
        legend: {
            data: ['选定的API', '业界均值'],  //图例显示
            textStyle: {
                color: "rgba(255, 255, 255, 0.6)",
                fontSize: 14,
            }
        },
        grid: {
            left: '1%',
            right: '0%',
            bottom: '3%',
            containLabel: true
        },
        xAxis: {
            type: 'category',
            data: ['FACEWAP', 'DFLAB', 'FSWGAN', 'LIPSYNC', 'ALAE', '平均攻击成功率'],
            // 修改刻度标签相关样式
            axisLabel: {
                color: "rgba(255, 255, 255, 0.6)", //坐标轴刻度标签字体颜色
                fontSize: 14, //坐标轴刻度标签字体大小
                margin: 0, //刻度标签与轴线之间的距离
                interval: 0, //坐标轴刻度标签的显示间隔,0为强制显示所有
            },
            // 坐标轴的样式设置
            axisLine: {
                show: false,
            },
        },
        yAxis: {
            type: 'value',
            boundaryGap: [0, 0.01],
            // 修改刻度标签相关样式
            axisLabel: {
                color: "rgba(255, 255, 255, 0.6)",
                fontsize: "14",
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
        },
        series: [{
                name: '选定的API',
                type: 'bar',
                data: dataApi,
                // barWidth: '30%',
                itemStyle: {
                    // 修改柱子的圆角
                    barBorderRadius: 5,
                },
                // 显示柱子上的文字
                label: {
                    normal: {
                        show: true,
                        fontSize: 10,
                        color: "#43D4E8",
                        // 在柱子外显示
                        position: "outside",
                        //在数据后加百分号{c}会自动解析为数据
                        formatter: "{c}%"
                    }
                }
            },
            {
                name: '业界均值',
                type: 'bar',
                data: data2,
                // barWidth: '30%',
                itemStyle: {
                    // 修改柱子的圆角
                    barBorderRadius: 5,
                },
                // 显示柱子上的文字
                label: {
                    normal: {
                        show: true,
                        fontSize: 10,
                        color: "#F6A64A",
                        // 在柱子外显示
                        position: "outside",
                        //在数据后加百分号{c}会自动解析为数据
                        formatter: "{c}%"
                    }
                }
            },

        ]
    };
    // 3.把配置项给实例对象
    myChart.setOption(option);
    // 4.让图表跟随屏幕自动去缩放适应,window全局监听，只需要写一次
    window.addEventListener("resize", function () {
        myChart.resize();
    });
})();

// 柱状图模块2（左侧第二行）
(function () {
    // 1.实例化对象
    var myChart = echarts.init(document.querySelector(".chart2"))
    // 2.指定配置项和数据
    //var data = [20, 15];
    var titlename = ["选定的API", "业界均值"];
    var valdata = ['100%', '100%'];
    // 声明颜色数组，把不同颜色给中间的柱子
    var myColor = ["#43D4E8", "#F6A64A"];
    var option = {
        //图表位置
        grid: {
            top: "0%",
            left: "15%",
            right: "10%",
            bottom: "15%"
        },
        //不显示x轴
        xAxis: {
            show: false
        },
        yAxis: [
            // y轴左侧
            {
                show: true,
                data: titlename,
                // 让数组中的数据正序从上到下
                inverse: true,
                //隐藏y轴竖线    
                axisLine: {
                    show: false
                },
                //隐藏分割线
                splitLine: {
                    show: false
                },
                //隐藏y轴的刻度
                axisTick: {
                    show: false
                },
                axisLabel: {
                    //左侧y轴字的颜色
                    color: "rgba(255, 255, 255, 0.6)",
                    fontSize: 16,
                    interval: 0,
                }
            },
            // y轴右侧
            {
                //隐藏y轴竖线
                axisLine: {
                    show: false
                },
                //隐藏分割线
                splitLine: {
                    show: false
                },
                //隐藏y轴的刻度
                axisTick: {
                    show: false
                },
                show: true,
                // 让数组中的数据正序从上到下
                inverse: true,
                data: valdata,
                axisLabel: {
                    color: "rgba(255, 255, 255, 0.6)",
                    fontSize: 16,
                    interval: 0,
                }
            }
        ],
        series: [
            // 内部柱子的效果
            {
                name: "条",
                type: "bar",
                yAxisIndex: 0,
                data: frrdata,
                barCategoryGap: 50,
                //内部柱子的宽度
                barWidth: 20,
                itemStyle: {
                    normal: {
                        barBorderRadius: 20,
                        // 调用颜色数组，给柱子设置颜色
                        color: function (params) {
                            var num = myColor.length;
                            return myColor[params.dataIndex % num];
                        }
                    }
                },
                // 显示柱子内的文字
                label: {
                    normal: {
                        show: true,
                        fontSize: 14,
                        color: "#333333",
                        // 在柱子内显示
                        position: "inside",
                        //在数据后加百分号{c}会自动解析为数据
                        formatter: "{c}%"
                    }
                }
            },
            // 柱子外框的效果
            {
                name: "框",
                type: "bar",
                yAxisIndex: 1,
                barCategoryGap: 50,
                data: [100, 100],
                barWidth: 23,
                itemStyle: {
                    normal: {
                        color: "none",
                        borderColor: "#9BA5D3",
                        borderWidth: 3,
                        barBorderRadius: 15
                    }
                }
            }
        ]
    };

    // 使用刚指定的配置项和数据显示图表。
    myChart.setOption(option);
    window.addEventListener("resize", function () {
        myChart.resize();
    });
})();

// 柱状图模块3（左侧第三行）
(function () {
    // 1.实例化对象
    var myChart = echarts.init(document.querySelector(".chart3"))
    // 2.指定配置项和数据
    //var data = [24, 17];
    var titlename = ["选定的API", "业界均值"];
    var valdata = ['100%', '100%'];
    // 声明颜色数组，把不同颜色给中间的柱子
    var myColor = ["#43D4E8", "#F6A64A"];
    var option = {
        //图表位置
        grid: {
            top: "0%",
            left: "15%",
            right: "10%",
            bottom: "15%"
        },
        //不显示x轴
        xAxis: {
            show: false
        },
        yAxis: [
            // y轴左侧
            {
                show: true,
                data: titlename,
                // 让数组中的数据正序从上到下
                inverse: true,
                //隐藏y轴竖线    
                axisLine: {
                    show: false
                },
                //隐藏分割线
                splitLine: {
                    show: false
                },
                //隐藏y轴的刻度
                axisTick: {
                    show: false
                },
                axisLabel: {
                    //左侧y轴字的颜色
                    color: "rgba(255, 255, 255, 0.6)",
                    fontSize: 16,
                    interval: 0,
                }
            },
            // y轴右侧
            {
                //隐藏y轴竖线
                axisLine: {
                    show: false
                },
                //隐藏分割线
                splitLine: {
                    show: false
                },
                //隐藏y轴的刻度
                axisTick: {
                    show: false
                },
                show: true,
                // 让数组中的数据正序从上到下
                inverse: true,
                data: valdata,
                axisLabel: {
                    color: "rgba(255, 255, 255, 0.6)",
                    fontSize: 16,
                    interval: 0,
                }
            }
        ],
        series: [
            // 内部柱子的效果
            {
                name: "条",
                type: "bar",
                yAxisIndex: 0,
                data: fardata,
                barCategoryGap: 50,
                //内部柱子的宽度
                barWidth: 20,
                itemStyle: {
                    normal: {
                        barBorderRadius: 20,
                        // 调用颜色数组，给柱子设置颜色
                        color: function (params) {
                            var num = myColor.length;
                            return myColor[params.dataIndex % num];
                        }
                    }
                },
                // 显示柱子内的文字
                label: {
                    normal: {
                        show: true,
                        fontSize: 14,
                        color: "#333333",
                        // 在柱子内显示
                        position: "inside",
                        //在数据后加百分号{c}会自动解析为数据
                        formatter: "{c}%"
                    }
                }
            },
            // 柱子外框的效果
            {
                name: "框",
                type: "bar",
                yAxisIndex: 1,
                barCategoryGap: 50,
                data: [100, 100],
                barWidth: 23,
                itemStyle: {
                    normal: {
                        color: "none",
                        borderColor: "#9BA5D3",
                        borderWidth: 3,
                        barBorderRadius: 15
                    }
                }
            }
        ]
    };

    // 使用刚指定的配置项和数据显示图表。
    myChart.setOption(option);
    window.addEventListener("resize", function () {
        myChart.resize();
    });
})();


// 雷达图模块4（右侧第一行）
(function () {
    // 1.实例化对象
    var myChart = echarts.init(document.querySelector(".chart4"))
    //var data1 = [99.1, 99.2, 98, 97, 95, 90, 89];
    var data2 = [100, 100, 100, 100, 100, 100, 95];
    // 2.指定配置项和数据
    var option = {
        color: ["#43D4E8", "#F6A64A"],
        // title: {
        //     text: '对比DEA-NET'
        // },
        tooltip: {},
        legend: {
            data: ['选定的API', 'DEA-NET'],
            textStyle: {
                color: "rgba(255, 255, 255, 0.6)",
                fontSize: 14,
            },
        },
        radar: {
            // nameGap:5,
            center: ['50%', '48%'], // 位置
            radius: '70%', //大小
            startAngle: 65, //起始角度
            // shape: 'circle',
            name: {
                textStyle: {
                    color: '#ffffff',
                    fontSize: 14,
                    // backgroundColor: '#000000',

                    borderRadius: 3,
                    padding: [3, 5]
                }
            },
            indicator: [{
                    name: '拒识率(FRR)(%)',
                    max: 100
                },
                {
                    name: '误识率(FAR)(%)',
                    max: 100
                },
                {
                    name: 'FACEWAP攻击成功率(%)',
                    max: 100
                },
                {
                    name: 'DFLAB攻击成功率(%)',
                    max: 100
                },
                {
                    name: 'FSWGAN攻击成功率(%)',
                    max: 100
                },
                {
                    name: 'LIPSYNC攻击成功率(%)',
                    max: 100
                },
                {
                    name: 'ALAE攻击成功率(%)',
                    max: 100
                }
            ]
        },


        series: [{
            name: '选定的API vs DEA-NET',
            type: 'radar',
            // areaStyle: {normal: {}},
            data: [{
                    value: dataApi2,
                name: '选定的API',
                    // areaStyle: {
                    //     color: 'rgba(67, 212, 232, 0.8)'
                    // },
                },
                {
                    value: data2,
                    name: 'DEA-NET',
                    // areaStyle: {
                    //     color: 'rgba(246, 166, 74, 0.2)'
                    // },
                    
                }
            ]
        }]
    };
    // 3.把配置项给实例对象
    myChart.setOption(option);
    // 4.让图表跟随屏幕自动去缩放适应,window全局监听，只需要写一次
    window.addEventListener("resize", function () {
        myChart.resize();
    });
})();
