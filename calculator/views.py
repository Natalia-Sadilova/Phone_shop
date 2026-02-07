from django.shortcuts import render
from django.http import HttpResponse

DATA = ['omlet', 'pasta']

def omlete(request):
    servings = int(request.GET.get('servings', 1))
    context = {
        'omlet':{
            "servings": servings,
            "eggs": 8,
            "milk": 0.1,
            "salt": 0.5,
        }
    }
    return render(request, "omlete.html", context) 

def pasta(request):
    servings = request.GET.get('servings', 1)
    context = {
        'pasta':{
            "servings": servings,
            "pasta": 100,
            "chees": 50,
            "tomato": 200,
            "salt": 1.5,
        }
    }
    return render(request, "pasta.html", context) 
