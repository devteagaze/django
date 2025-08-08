from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse
from django.shortcuts import render

def lista_clientes(request):
    return HttpResponse ("pra que isso,cara?")
def lista_clientes(request):
    return render(request, 'clientes/lista_clientes.html')

