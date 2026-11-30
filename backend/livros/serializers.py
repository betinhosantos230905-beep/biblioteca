from rest_framework import serializers

from .models import Livro


class LivroSerializer(serializers.ModelSerializer):
    class Meta:
        model = Livro
        fields = ("id", "titulo", "autor", "genero", "ano_publicacao")
        read_only_fields = ("id",)

    def validate_ano_publicacao(self, value):
        if not 1450 <= value <= 2026:
            raise serializers.ValidationError("Ano de publicação inválido.")
        return value

