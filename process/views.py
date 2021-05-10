from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
# Create your views here.
from NN_index.models import ActionAPI, SilenceAPI
from process.action_baidu import action_baidu_main
from process.lip_baidu import lip_main
from process.silence_baidu import main_baidu
from process.silence_jd import test_jingdong
from process.silence_xunfei import test_xunfei
from django.http import JsonResponse

from process.wcr import test_wcr


def showProcessTest(request):

    action_api_list = ActionAPI.objects.all()
    silence_api_list = SilenceAPI.objects.all()


    return render(request, 'Process_Show.html', locals())

@csrf_exempt
def showVideo(request, act_id):
    action_api_list = ActionAPI.objects.all()
    silence_api_list = SilenceAPI.objects.all()

    if act_id == '13':
        if request.method == 'POST':
            image = request.POST.get('image_sample')
            print(image)
            if image != None:
                baidu_result = action_baidu_main(image)
                baidu_score = baidu_result['score']
                if baidu_score > 0.3:
                    baidu_passed = True
                else:
                    baidu_passed = False
                baidu_explain = '能力介绍：随机要求用户完成眨眼、张嘴、摇头、左右转头、上下点头等7种预设动作，随机抓取多图进行活体判断。该方案的优势在于，随机动作可以增加攻击成本，并且大大降低打印照片等攻击通过的概率。此外，活体判断多张图片在完成动作过程随机抓取，因此加大了攻击暴露出破绽的可能性。<br />score：活体检测的总体打分，分数越高则活体的概率越大。当活体检测分数大于阈值（推荐阈值为0.3）时，即可判定为活体。'

                print('here process over')
                # return JsonResponse({'explain':baidu_explain})
                return JsonResponse({'score':baidu_score,'passed':baidu_passed,'explain':baidu_explain})

    if act_id == '16':
        if request.method == 'POST':
            image = request.POST.get('image_sample')
            print(image)
            if image != None:
                baidu_result = lip_main(image)
                baidu_score = baidu_result['score']
                if baidu_score > 0.3:
                    baidu_passed = True
                else:
                    baidu_passed = False
                baidu_explain = '功能介绍：现场录制视频，读出随机分配的数字，确保视频的即时性，而非事先录制，上传视频到云端进行活体分析，提升抵御攻击的能力。其主要功能如下所示：<br />视频多帧活体检测：上传的视频会在云端进行随机抽帧分析，并得出最终的活体检测分数。<br />语音校验码：录制视频时随机生成一个数字，用户需要读出这个数字，在后续识别时校验。<br />唇语识别：对视频进行唇语识别，返回唇语识别是否通过，仅用于辅助验证。<br />合成图识别：对视频抽帧进行合成图像识别，能识别出AI变脸、AI换脸等合成图，让业务更加安全。<br />score：活体检测的总体打分，分数越高则活体的概率越大。当活体检测分数大于阈值（推荐阈值为0.3）时，即可判定为活体。'

                print('here process over')
                # return JsonResponse({'explain':baidu_explain})
                return JsonResponse({'score':baidu_score,'passed':baidu_passed,'explain':baidu_explain})


    return render(request, 'Process_ActionAPI.html', locals())

@csrf_exempt
def showPic(request, sil_id):
    action_api_list = ActionAPI.objects.all()
    silence_api_list = SilenceAPI.objects.all()

    passed = -1
    score = 0
    result = {}

    if sil_id == '12':
        if request.method == 'POST':
            image = request.POST.get('image_sample')
            print(image)
            if image != None:
                baidu_result = main_baidu(image)
                baidu_score = baidu_result['score']
                if baidu_score > 0.3:
                    baidu_passed = True
                else:
                    baidu_passed = False
                baidu_explain = '功能介绍：基于图片中人像的破绽（摩尔纹、成像畸形等），判断目标是否为活体，有效防止屏幕二次翻拍等作弊攻击。此能力可用于H5场景下的一些人脸采集场景中，增加人脸注册的安全性和真实性。'+'<br />face_liveness：活体分数值，分数越高表示活体置信度越大。当活体分数高于活体阈值（推荐阈值为0.3）时，即可判断为活体。'

                print('here process over')
                return JsonResponse({'score':baidu_score,'passed':baidu_passed,'explain':baidu_explain})

    if sil_id == '13':
        if request.method == 'POST':
            image = request.POST.get('image_sample')
            print(image)
            if image != None:
                jingdong_result = test_jingdong(image)
                jingdong_score = jingdong_result['score']
                jingdong_passed = jingdong_result['passed']
                jingdong_explain = '功能介绍：主要用于针对用户上传图像，返回该图像中的人脸是否为真人，可有效抵御照片、换脸、面具、遮挡以及屏幕翻拍等常见的攻击手段。<br />msg：是否通过活体检测，Accept表示通过，InvalidFaceAntifake表示人脸防伪分值大于阈值<br />score：人脸防伪值，小于阈值即为活体，反之为假体。<br />threshold：人脸防伪阈值，推荐值为0.62。<br />isVaildPosture：人脸角度是否在合理的阈值内，true或false。'

                print('here process over')
                return JsonResponse({'score':jingdong_score,'passed':jingdong_passed,'explain':jingdong_explain})


    if sil_id == '14':
        if request.method == 'POST':
            image = request.POST.get('image_sample')
            print(image)
            if image != None:
                result = test_xunfei(image)
                xunfei_passed = result['passed']
                xunfei_score = result['score']
                xunfei_explain = '功能介绍：基于讯飞自研的活体检测算法，针对打印照、屏幕二次翻拍等作弊场景，基于图片中人像破绽及成像畸形，可有效识别目标是否为活体，并给出置信度参考。无需繁琐的脸部动作，只需要用户上传一张人脸照片，即可进行活体校验，检测体验更好。严格校验识别打印照、视频等多种攻击。'+'<br />passed：判断是否通过活体检测，true或false'+'<br />score：活体置信度参考。该值越高，表示检测到的人脸是活体的可能性越高。 '

                print('here process over')
                return JsonResponse({'score':xunfei_score,'passed':xunfei_passed,'explain':xunfei_explain})

    if sil_id == '15':
        if request.method == 'POST':
            image = request.POST.get('image_sample')
            print(image)
            if image != None:
                wcr_result = test_wcr(image)
                wcr_passed = wcr_result['passed']
                wcr_score = wcr_result['score']
                wcr_explain = '功能介绍：基于商汤的活体检测技术，将一段实地拍摄的人脸视频进行云端检测，判断是否为真人活体，该接口对一段短视频进行静默活体检测，判断视频中人脸是否为活体并给出分值参考。无需用户进行繁琐的脸部动作，只需要求用户正常拍摄一段人脸视频，即可进行真人活体校验，检测体验更好。对用户通过显示器播放的人脸视频能进行严格校验识别，给出否决结果，防止视频回放攻击。<br />passed：判断是否通过活体检测，true或false <br />score：静默活体检测得分'

                print('here process over')
                return JsonResponse({'score':wcr_score,'passed':wcr_passed,'explain':wcr_explain})

    print(result)
    return render(request, 'Process_SilenceAPI.html', locals())

