from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

def lista_produtos(request):
    return HttpResponse ("pra que isso,cara?")
def lista_produtos(request):
    return render(request, 'produtos/lista_produtos.html')

