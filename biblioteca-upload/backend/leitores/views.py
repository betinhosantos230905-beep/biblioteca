from rest_framework.viewsets import ModelViewSet

from .models import Leitor
from .serializers import LeitorSerializer


class LeitorViewSet(ModelViewSet):
    queryset = Leitor.objects.all().order_by("id")
    serializer_class = LeitorSerializer

