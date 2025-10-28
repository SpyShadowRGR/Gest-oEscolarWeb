from django.db import models
from escolas_municipais.models import Escola 

class Turma(models.Model):
    classe = models.CharField(max_length=50)
    ano = models.IntegerField()
    periodo = models.CharField(max_length=20)
    escola = models.ForeignKey(Escola, on_delete=models.CASCADE)

    def __str__(self):
        return f"{self.classe} - {self.ano} ({self.periodo})"
