# encoding:utf-8

import requests
import urllib
from urllib import parse
import base64
import json
import numpy as np
import os
import time
import random
from threading import Thread

def get_image_content(path):
    with open(path, 'rb') as f:
        image = base64.b64encode(f.read())
        image = image.decode()
    return image

def image_liveness(path):
    request_url = "https://aip.baidubce.com/rest/2.0/face/v3/faceverify"
    url_con = get_image_content(path)
    params = {"image": url_con, "image_type": "BASE64", "face_field": "spoofing"}
    access_token = '24.e2e84a34177e885a5c44a7e4adff414c.2592000.1620111659.282335-23608290'
    request_url = request_url + "?access_token=" + access_token
    headers = {'content-type': 'application/json'}
    params = json.dumps([params])
    response = requests.post(request_url, data=params, headers=headers)
    if response:
        content = response.json()
        return content
    time.sleep(0.6)

# thre_liveness = 0.3
# thre_spoofing = 0.00048

def main_baidu(image):
    img = image # fill in the file of image
    content = image_liveness(img)

    print(content)
    if content['error_msg'] == 'SUCCESS':
        score = content["result"]["face_liveness"]
        baidu_result = {'score':score}
        # print("spoof:",content["result"]["face_list"][0]["spoofing"])
        # with open("out_baidu_silence_"+method+".txt","a+") as f:
        #     f.write(word+":"+file + "\n")
        #     f.write("score:"+str(content["result"]["face_liveness"]) +"\n")
        #     f.write("spoof:"+str(content["result"]["face_list"][0]["spoofing"]) +"\n")
        # f.close()
    else:
        print('pass')

    return baidu_result

if __name__ == '__main__':
    image = ''
    main_baidu(image)

'''
    # important metrics
    score: float, face liveness score
    spoof: double, face anti spoofing score 
'''