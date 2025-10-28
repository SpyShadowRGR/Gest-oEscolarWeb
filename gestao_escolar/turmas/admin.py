from django.contrib import admin
from .models import Turma

@admin.register(Turma)
class TurmaAdmin(admin.ModelAdmin):
    list_display = ('classe', 'ano', 'periodo', 'escola')
    search_fields = ('classe',)
