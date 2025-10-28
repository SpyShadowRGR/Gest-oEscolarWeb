from django.contrib import admin
from .models import Financeiro

@admin.register(Financeiro)
class FinanceiroAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'valor', 'data_vencimento', 'pago')
    search_fields = ('aluno__nome',)
