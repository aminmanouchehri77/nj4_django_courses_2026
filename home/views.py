from django.shortcuts import render
from django.http import HttpResponse, JsonResponse


def credits(request):
    content="amin\nniki"
    return HttpResponse(content,content_type="text/plain")




def version(request):
    data = {"version": "1.0.0"}
    return JsonResponse(data)

def about(request):
    return HttpResponse('this is a about page',content_type="text/plain")


def home_view(request):
    return render(request,"home/home.html")
def home2_view(request):
    return render(request,"home/home2.html")