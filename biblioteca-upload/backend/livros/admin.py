from django.contrib import admin

from .models import Livro


@admin.register(Livro)
class LivroAdmin(admin.ModelAdmin):
    list_display = ("titulo", "autor", "genero", "ano_publicacao")
    list_filter = ("genero",)
    search_fields = ("titulo", "autor")

