from django.contrib import admin
from .models import Denuncia, TrilhaAuditoria

@admin.register(Denuncia)
class DenunciaAdmin(admin.ModelAdmin):
    list_display = ('protocolo', 'categoria', 'perfil', 'anonima', 'status', 'criado_em')
    list_filter = ('status', 'categoria', 'anonima', 'perfil')
    search_fields = ('protocolo', 'descricao')
    readonly_fields = ('protocolo', 'anonima', 'nome_denunciante_cifrado', 'contato_cifrado', 'perfil', 'categoria', 'descricao', 'criado_em')

    def change_view(self, request, object_id, form_url='', extra_context=None):
        denuncia = self.get_object(request, object_id)
        if denuncia and request.method == 'GET':
            TrilhaAuditoria.objects.create(denuncia=denuncia, usuario=request.user, acao=f"Visualizou os detalhes da denºncia {denuncia.protocolo}")
        return super().change_view(request, object_id, form_url, extra_context)

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        if change:
            TrilhaAuditoria.objects.create(denuncia=obj, usuario=request.user, acao=f"Atualizou status da denºncia {obj.protocolo} para '{obj.get_status_display()}'")

@admin.register(TrilhaAuditoria)
class TrilhaAuditoriaAdmin(admin.ModelAdmin):
    list_display = ('data_hora', 'usuario', 'denuncia', 'acao')
    list_filter = ('usuario', 'data_hora')
    readonly_fields = ('denuncia', 'usuario', 'acao', 'data_hora')
    def has_add_permission(self, request): return False
    def has_delete_permission(self, request, obj=None): return False
