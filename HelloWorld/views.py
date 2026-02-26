from django.http import HttpResponse
from django.shortcuts import render
 
def index(request):
    return HttpResponse("请访问 测试 路径")
def runoob(request):
    context = {}
    context['hello'] = 'Hello runoob !'
    return render(request, 'runoob.html', context)
