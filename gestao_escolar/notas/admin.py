from django.contrib import admin
from .models import Notas

@admin.register(Notas)
class NotasAdmin(admin.ModelAdmin):
    list_display = ('aluno', 'turma', 'disciplina', 'professor', 'nota', 'data')
    search_fields = ('aluno__nome', 'disciplina')
