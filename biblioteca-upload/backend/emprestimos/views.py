from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import ModelViewSet

from .models import Emprestimo
from .serializers import EmprestimoSerializer


class EmprestimoViewSet(ModelViewSet):
    serializer_class = EmprestimoSerializer

    def get_queryset(self):
        queryset = Emprestimo.objects.select_related("leitor", "livro").order_by("id")
        status_param = self.request.query_params.get("status")
        if status_param:
            queryset = queryset.filter(status__iexact=status_param)
        return queryset

    @action(detail=False, methods=["get"])
    def ativos(self, request):
        queryset = self.get_queryset().filter(status=Emprestimo.Status.EMPRESTADO)
        serializer = self.get_serializer(queryset, many=True)
        return Response(serializer.data)

