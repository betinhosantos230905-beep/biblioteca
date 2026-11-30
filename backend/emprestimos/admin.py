from django.contrib import admin

from .models import Emprestimo


@admin.register(Emprestimo)
class EmprestimoAdmin(admin.ModelAdmin):
    list_display = (
        "livro",
        "leitor",
        "data_emprestimo",
        "data_devolucao",
        "status",
    )
    list_filter = ("status",)
    search_fields = ("livro__titulo", "leitor__nome")

