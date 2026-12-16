from rest_framework import serializers
from .models import Denuncia

class DenunciaSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    categoria_display = serializers.CharField(source='get_categoria_display', read_only=True)
    perfil_display = serializers.CharField(source='get_perfil_display', read_only=True)

    class Meta:
        model = Denuncia
        fields = ['protocolo', 'anonima', 'perfil', 'perfil_display', 'categoria', 'categoria_display', 'descricao', 'status', 'status_display', 'criado_em']
        read_only_fields = ['protocolo', 'status', 'criado_em']
