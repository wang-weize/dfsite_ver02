from django.shortcuts import render, redirect

# Create your views here.
from NN_index.models import ActionAPI, SilenceAPI


def home(request):
    action_api_list = ActionAPI.objects.all()
    silence_api_list = SilenceAPI.objects.all()

    return render(request, 'Home_Page.html', locals())

def showApiTest(request):
    if request.method == 'POST':
        a_id = request.POST.get('api_name')
        print(a_id)

    a = ActionAPI.objects.get(id=a_id)
    score = -(a.frr + (a.fswgan + a.alae + a.dflab + a.faceswap + a.lipsync) / 5)


    return render(request, 'ActionAPI_Test_Result.html', locals())

def showNetworkTest(request):
    if request.method == 'POST':
        a_id = request.POST.get('defense_name')

    a = SilenceAPI.objects.get(id=a_id)
    score = -(a.frr + (a.fsw_gan + a.alae + a.dflab + a.faceswap + a.lipsync) / 5)

    return render(request, 'SilenceAPI_Test_Result.html', locals())

def showSomeApiTest(request):
    action_api_list = ActionAPI.objects.all()
    silence_api_list = SilenceAPI.objects.all()

    return render(request, 'Home_Page.html', locals())
