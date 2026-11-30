from rest_framework import serializers

from .models import Emprestimo


class EmprestimoSerializer(serializers.ModelSerializer):
    leitor_nome = serializers.CharField(source="leitor.nome", read_only=True)
    livro_titulo = serializers.CharField(source="livro.titulo", read_only=True)

    class Meta:
        model = Emprestimo
        fields = (
            "id",
            "data_emprestimo",
            "data_devolucao",
            "status",
            "leitor",
            "leitor_nome",
            "livro",
            "livro_titulo",
        )
        read_only_fields = ("id", "leitor_nome", "livro_titulo")

    def validate(self, attrs):
        data_emprestimo = attrs.get(
            "data_emprestimo",
            getattr(self.instance, "data_emprestimo", None),
        )
        data_devolucao = attrs.get(
            "data_devolucao",
            getattr(self.instance, "data_devolucao", None),
        )

        if (
            data_emprestimo is not None
            and data_devolucao is not None
            and data_devolucao <= data_emprestimo
        ):
            raise serializers.ValidationError(
                {
                    "data_devolucao": (
                        "A data de devolução precisa ser depois da data do empréstimo."
                    )
                }
            )
        return attrs

