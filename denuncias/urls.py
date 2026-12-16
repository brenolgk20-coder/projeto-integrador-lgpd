from django.urls import path
from . import views

urlpatterns = [
    path('', views.registrar_denuncia, name='registrar_denuncia'),
    path('consultar/', views.consultar_protocolo, name='consultar_protocolo'),
    path('api/denuncias/', views.DenunciaListCreateAPIView.as_view(), name='api_denuncias'),
]
