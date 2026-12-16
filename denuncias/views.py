from django.shortcuts import render
from rest_framework import generics
from .models import Denuncia
from .serializers import DenunciaSerializer

def registrar_denuncia(request):
    protocolo_gerado = None
    if request.method == 'POST':
        anonima = request.POST.get('anonima') == 'on'
        nome = request.POST.get('nome', '')
        contato = request.POST.get('contato', '')
        perfil = request.POST.get('perfil', 'colaborador')
        categoria = request.POST.get('categoria', 'vazamento')
        descricao = request.POST.get('descricao', '')
        denuncia = Denuncia.objects.create(anonima=anonima, nome_denunciante_cifrado=None if anonima else nome, contato_cifrado=None if anonima else contato, perfil=perfil, categoria=categoria, descricao=descricao)
        protocolo_gerado = denuncia.protocolo
    return render(request, 'denuncias/index.html', {'protocolo': protocolo_gerado})

def consultar_protocolo(request):
    denuncia, erro = None, None
    protocolo = request.GET.get('protocolo', '').strip().upper()
    if protocolo:
        try:
            denuncia = Denuncia.objects.get(protocolo=protocolo)
        except Denuncia.DoesNotExist:
            erro = "Protocolo nºo encontrado. Verifique o código informado."
    return render(request, 'denuncias/consultar.html', {'denuncia': denuncia, 'erro': erro, 'protocolo_buscado': protocolo})

class DenunciaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Denuncia.objects.all().order_by('-criado_em')
    serializer_class = DenunciaSerializer
