from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import SimpleRouter

from emprestimos.views import EmprestimoViewSet
from leitores.views import LeitorViewSet
from livros.views import livro_detalhe, livros_lista


router = SimpleRouter()
router.register("leitores", LeitorViewSet, basename="leitor")
router.register("emprestimos", EmprestimoViewSet, basename="emprestimo")

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/livros/", livros_lista, name="livros-lista"),
    path("api/livros/<int:pk>/", livro_detalhe, name="livro-detalhe"),
    path("api/", include(router.urls)),
]

