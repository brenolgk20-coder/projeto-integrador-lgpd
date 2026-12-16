import base64
import uuid
from django.db import models
from django.contrib.auth.models import User

def ofuscar_dado(valor):
    if not valor:
        return None
    texto_salgado = f"LGPD-SIGILO::{valor.strip()}"
    return base64.b64encode(texto_salgado.encode('utf-8')).decode('utf-8')

class Denuncia(models.Model):
    PERFIL_CHOICES = [('colaborador', 'Colaborador'), ('parceiro', 'Parceiro'), ('terceiro', 'Terceiro')]
    CATEGORIA_CHOICES = [('vazamento', 'Incidente de Vazamento de Dados'), ('pratica_inadequada', 'Prática Inadequada de Segurança'), ('atividade_suspeita', 'Atividade Suspeita')]
    STATUS_CHOICES = [('recebida', 'Recebida'), ('em_analise', 'Em Anºlise pelo DPO'), ('concluida', 'Concluída')]

    protocolo = models.CharField(max_length=12, unique=True, editable=False)
    anonima = models.BooleanField(default=True)
    nome_denunciante_cifrado = models.CharField(max_length=255, blank=True, null=True)
    contato_cifrado = models.CharField(max_length=255, blank=True, null=True)
    perfil = models.CharField(max_length=20, choices=PERFIL_CHOICES, default='colaborador')
    categoria = models.CharField(max_length=30, choices=CATEGORIA_CHOICES, default='vazamento')
    descricao = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='recebida')
    criado_em = models.DateTimeField(auto_now_add=True)

    def save(self, *args, **kwargs):
        if not self.protocolo:
            self.protocolo = uuid.uuid4().hex[:10].upper()
        if self.anonima:
            self.nome_denunciante_cifrado = None
            self.contato_cifrado = None
        else:
            if self.nome_denunciante_cifrado and not self.nome_denunciante_cifrado.startswith('TEdQRC'):
                self.nome_denunciante_cifrado = ofuscar_dado(self.nome_denunciante_cifrado)
            if self.contato_cifrado and not self.contato_cifrado.startswith('TEdQRC'):
                self.contato_cifrado = ofuscar_dado(self.contato_cifrado)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Protocolo {self.protocolo} - {self.get_status_display()}"

class TrilhaAuditoria(models.Model):
    denuncia = models.ForeignKey(Denuncia, on_delete=models.CASCADE, related_name='auditorias')
    usuario = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    acao = models.CharField(max_length=200)
    data_hora = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Trilha de Auditoria'
        verbose_name_plural = 'Trilhas de Auditoria'
        ordering = ['-data_hora']

    def __str__(self):
        return f"{self.data_hora:%d/%m/%Y %H:%M} | {self.usuario} | {self.acao}"
