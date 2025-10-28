from django.db import models
from alunos.models import Aluno
from escolas_municipais.models import Escola 

class Financeiro(models.Model):
    aluno = models.ForeignKey(Aluno, on_delete=models.CASCADE)
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    data_vencimento = models.DateField()
    pago = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.aluno.nome} - {'Pago' if self.pago else 'Pendente'}"
