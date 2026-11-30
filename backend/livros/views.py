from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response

from .models import Livro
from .serializers import LivroSerializer


def _livro_ou_resposta_404(pk):
    try:
        return Livro.objects.get(pk=pk), None
    except Livro.DoesNotExist:
        return None, Response(
            {"detail": "Livro não encontrado."},
            status=status.HTTP_404_NOT_FOUND,
        )


@api_view(["GET", "POST"])
def livros_lista(request):
    if request.method == "GET":
        livros = Livro.objects.all().order_by("id")
        return Response(LivroSerializer(livros, many=True).data)

    serializer = LivroSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET", "PUT", "PATCH", "DELETE"])
def livro_detalhe(request, pk):
    livro, erro = _livro_ou_resposta_404(pk)
    if erro:
        return erro

    if request.method == "GET":
        return Response(LivroSerializer(livro).data)

    if request.method == "DELETE":
        livro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)

    serializer = LivroSerializer(
        livro,
        data=request.data,
        partial=request.method == "PATCH",
    )
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

