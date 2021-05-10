# -*- coding: utf-8 -*-
# 本代码仅供参考，请根据实际情况进行调整
import base64
import json
import wx_sdk


def get_image_content(path):
    with open(path, 'rb') as f:
        image = base64.b64encode(f.read())
        image = image.decode()

    '''
    # important metrics
    
    result: string, Accept or InvalidFaceAntifake
    score:float, liveness score
    threshold:float, threshold for face anti spoofing.If greater than threshold,then fake.
    isVaildPosture:boolean, check if the face angle in within a normal threshold
    '''
    return image


def test_jingdong(img):
    url = 'https://aiapi.jd.com/jdai/detectHacknessV1'
    params = {
        'isVisual': 'true',
        'appkey': '05f1c9317269cb9a420c1146083e602f',
        'secretkey': 'c55c3fdc9bcae19e8b47f0142c3e9217'
    }

    file_path = img
    b64_img = get_image_content(file_path)
    body = {"imgBase64Visual": b64_img, "imgBase64Nir": ""}
    bodyStr = json.dumps(body)

    response = wx_sdk.wx_post_req(url, params, bodyStr=bodyStr)
    content = response.json()

    if content['code'] == '10000':
        print("result:", content['result']['msg'])
        print("score:", content['result']['score'])
        print("threshold:", content['result']['threshold'])
        print("isValidPosture:", content['result']['faceItemsVisual'][0]['isValidPosture'])

    if content['result']['msg'] == 'Accept':
        passed = True
    else:
        passed = False

    result = {'score': content['result']['score'], 'passed': passed}
    return result


if __name__ == '__main__':
    img = ''
    test_jingdong(img)
