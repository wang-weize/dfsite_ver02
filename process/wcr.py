# -*- coding: utf-8 -*-
"""
 *静默活体检测WebAPI接口调用示例接口文档(必看):https://doc.xfyun.cn/rest_api/%E9%9D%99%E9%BB%98%E6%B4%BB%E4%BD%93%E6%A3%80%E6%B5%8B.html
 *上传人脸视频要求:支持mp4, .avi, .flv, .wmv, .mov, .rm格式视频，建议上传MP4格式,视频长度不小于3s,视频大小不应超过16M
 *(Very Important)创建完webapi应用添加合成服务之后一定要设置ip白名单，找到控制台--我的应用--设置ip白名单，如何设置参考：http://bbs.xfyun.cn/forum.php?mod=viewthread&tid=41891
 *错误码链接：https://www.xfyun.cn/document/error-code (code返回错误码时必看)
 *@author iflytek
"""

import requests
import time
import hashlib
import base64
import json
import random
import os


# from urllib import parse
# 静默活体检测webapi接口地址
URL = "http://api.xfyun.cn/v1/service/v1/image_identify/silent_detection"
# 应用ID (必须为webapi类型应用，并开通静默活体检测服务，参考帖子如何创建一个webapi应用：http://bbs.xfyun.cn/forum.php?mod=viewthread&tid=36481)
APPID = "603e1eb4"
# 接口密钥(webapi类型应用开通静默活体检测服务后，控制台--我的应用---静默活体检测---相应服务的apikey)
API_KEY = "eae28e40e2e3864106b18defd85d0f78"


def getHeader():
    #   获取当前时间戳
    curTime = str(int(time.time()))
    #   默认不返回base64编码后的图片文件流
    param = {"get_image": False}
    param = json.dumps(param)

    paramBase64 = base64.b64encode(param.encode('utf-8'))

    m2 = hashlib.md5()
    str1 = API_KEY + curTime + str(paramBase64, 'utf-8')

    m2.update(str1.encode('utf-8'))
    checkSum = m2.hexdigest()
    #   组装http请求头
    header = {
        'X-CurTime': curTime,
        'X-Param': paramBase64,
        'X-Appid': APPID,
        'X-CheckSum': checkSum,
        'Content-Type': 'application/x-www-form-urlencoded; charset=utf-8',
    }
    return header


def test_wcr(img):
    file_path = img  # path of video file
    with open(file_path, 'rb') as f:
        f1 = f.read()

    f1_base64 = str(base64.b64encode(f1), 'utf-8')

    data = {
        'file': f1_base64
    }

    # headers=getHeader(language, location)
    r = requests.post(URL, data=data, headers=getHeader())
    result = str(r.content, 'utf-8')
    #  错误码链接：https://www.xfyun.cn/document/error-code (code返回错误码时必看)
    result_dict = json.loads(result)
    print(result_dict)
    print("passed:",result_dict["data"]["passed"])
    print("liveness_score:",result_dict["data"]["liveness_score"])

    wcr_result = {'passed':result_dict["data"]["passed"], 'score':result_dict["data"]["liveness_score"]}

    '''
        #important metrics
        passed:boolean, check if passed the livness detection 
        score:float, liveness score
    '''
    return wcr_result

if __name__ == '__main__':
    img = ''
    test_wcr(img)

