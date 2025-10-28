from django.db import models
from alunos.models import Aluno
from turmas.models import Turma
from professores.models import Professor
from escolas_municipais.models import Escola 

class Notas(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    disciplina = models.CharField(max_length=100)
    professor = models.ForeignKey(Professor, on_delete=models.CASCADE)
    nota = models.DecimalField(max_digits=5, decimal_places=2)
    data = models.DateField()

    def __str__(self):
        return f"{self.aluno.nome} - {self.nota}"
