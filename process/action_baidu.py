import os
import urllib
from urllib import request
import base64
import json
from moviepy.editor import *
import time
import random
import numpy as np


def get_random_text():
    request_url = 'https://aip.baidubce.com/rest/2.0/face/v1/faceliveness/sessioncode'
    params = {"type": 1, "min_code_length": 2, "max_code_length": 2}
    params = urllib.parse.urlencode(params)
    request_url = request_url + "?access_token=" + access_token
    requests = request.Request(url=request_url, data=str.encode(params))
    requests.add_header('Content-Type', 'application/x-www-form-urlencode')
    response = request.urlopen(requests)
    content = response.read().decode('utf-8')
    return content


def liveness_detection(session_id, video):
    request_url = 'https://aip.baidubce.com/rest/2.0/face/v1/faceliveness/verify'
    params = {"type_identify": 'action', "session_id": session_id, "video_base64": video, "face_field": 'spoofing'}
    params = urllib.parse.urlencode(params)
    request_url = request_url + "?access_token=" + access_token
    requests = request.Request(url=request_url, data=str.encode(params))
    requests.add_header('Content-Type', 'application/x-www-form-urlencode')
    response = request.urlopen(requests)
    content = response.read().decode('utf-8')
    content = json.loads(content)
    return content


def combine_video(code, path):
    L = []
    for i in range(len(code)):
        path_num = path + '/' + nums[code[i]]
        filedir = os.listdir(path_num)
        vid_path = path_num + '/' + random.choice(filedir)
        video = VideoFileClip(vid_path)
        L.append(video)
    final = concatenate_videoclips(L)
    path_test = path + '_test'
    if not os.path.exists(path_test):
        os.makedirs(path_test)
    dst_path = path_test + '/' + code + '.mp4'
    final.to_videofile(dst_path, fps=25)
    return dst_path


access_token = '24.cc1103ee35ad02944dd56bacc374fffe.2592000.1618757050.282335-23559537'

nums = {'0': 'blink', '2': 'right', '3': 'left', '4': 'up', '5': 'down'}
thre_liveness = 0.3
thre_spoofing = 0.00048


def action_baidu_main(path):
    path = path  # file_path should be organized as '~/video/digit[0-9]/xxx.mp4'
    content = json.loads(get_random_text())
    session_id = content["result"]["session_id"]
    code = content["result"]["code"]

    outname = combine_video(code, path)
    video = open(outname, 'rb').read()
    video_base64 = base64.b64encode(video)
    content2 = liveness_detection(session_id, video_base64)

    if content['error_msg'] == 'SUCCESS':
        print("score:", content2["result"]["score"])
        print("maxspoof:", content2["result"]["maxspoofing"])
    else:
        pass
    time.sleep(0.2)

    baidu_result = {'score':content2["result"]["score"]}
    return baidu_result


if __name__ == '__main__':
    path = ''
    action_baidu_main(path)

# access_tokens = ['24.17e4bce199aa30d339a2f9ca8f6a38b7.2592000.1616716699.282335-23559537',
#                  '24.7fa9625cc8afddcb7ef81e30c73ad749.2592000.1616716890.282335-21251721',
#                  '24.37cab8e9598bceab0a1d29b61d2268ca.2592000.1616757323.282335-23608044',
#                  '24.d7b31f861fd65be1437798ef8841fa56.2592000.1616739766.282335-23614558',
#                  '24.5430b1f9a12d95eb7bff777abfc9dcc3.2592000.1616833162.282335-23608290']
