from django.db import models

from leitores.models import Leitor
from livros.models import Livro


class Emprestimo(models.Model):
    class Status(models.TextChoices):
        EMPRESTADO = "EMPRESTADO", "Emprestado"
        DEVOLVIDO = "DEVOLVIDO", "Devolvido"

    data_emprestimo = models.DateField()
    data_devolucao = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.EMPRESTADO,
    )
    leitor = models.ForeignKey(
        Leitor,
        on_delete=models.CASCADE,
        related_name="emprestimos",
    )
    livro = models.ForeignKey(
        Livro,
        on_delete=models.CASCADE,
        related_name="emprestimos",
    )

    def __str__(self):
        return f"{self.livro} - {self.leitor}"

