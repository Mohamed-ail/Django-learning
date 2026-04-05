from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    # Vue avec template HTML
    return render(request, 'TP1/dashboard.html')

def about(request):
    # Vue renvoyant du texte brut
    return HttpResponse("À propos de nous")
def catalogue(request):
    return render(request, 'TP1/catalogue.html')
