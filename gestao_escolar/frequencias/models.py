from django.db import models
from alunos.models import Aluno
from turmas.models import Turma
from escolas_municipais.models import Escola 

class Frequencia(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    turma = models.ForeignKey(Turma, on_delete=models.CASCADE)
    presente = models.BooleanField(default=True)
    data = models.DateField()

    def __str__(self):
        return f"{self.aluno.nome} - {'Presente' if self.presente else 'Faltou'}"
