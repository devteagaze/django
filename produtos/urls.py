from django.urls import path

from loja_api.urls import path
from . import views

urlpatterns = [
    path('', views.lista_produtos, name='lista_produtos'),
]