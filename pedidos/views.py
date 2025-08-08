from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

def lista_pedidos(request):
    return HttpResponse ("pra que isso,cara?")
def lista_pedidos(request):
    return render(request, 'pedidos/lista_pedidos.html')

