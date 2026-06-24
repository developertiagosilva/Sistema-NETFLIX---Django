from django.urls import path

from .views import home, buscar_cliente, cadastrar_cliente

urlpatterns = [
    path("", home),

    path("buscar/", buscar_cliente),

    path("cadastro/", cadastrar_cliente),
]