from django.db import models
from escolas_municipais.models import Escola 

class Professor(models.Model):
    nome = models.CharField(max_length=255)
    matricula = models.CharField(max_length=50)
    data_nascimento = models.DateField()
    email = models.EmailField(blank=True)
    escola = models.ForeignKey(Escola, on_delete=models.CASCADE)

    def __str__(self):
        return self.nome
