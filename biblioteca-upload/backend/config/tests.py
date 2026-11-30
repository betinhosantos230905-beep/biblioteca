from datetime import date

from django.test import TestCase
from rest_framework import status
from rest_framework.test import APIClient

from emprestimos.models import Emprestimo
from leitores.models import Leitor
from livros.models import Livro


class BibliotecaAPITests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.leitor = Leitor.objects.create(
            nome="Maria Souza",
            email="maria@example.com",
            senha="senha-armazenada",
        )
        self.livro = Livro.objects.create(
            titulo="Dom Casmurro",
            autor="Machado de Assis",
            genero="FICCAO",
            ano_publicacao=1899,
        )

    def test_livros_crud_e_404_customizado(self):
        resposta = self.client.post(
            "/api/livros/",
            {
                "titulo": "Clean Code",
                "autor": "Robert C. Martin",
                "genero": "TECNICO",
                "ano_publicacao": 2008,
            },
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertIn("id", resposta.data)

        resposta = self.client.get("/api/livros/99999/")
        self.assertEqual(resposta.status_code, status.HTTP_404_NOT_FOUND)
        self.assertEqual(resposta.data, {"detail": "Livro não encontrado."})

    def test_livro_rejeita_ano_invalido_e_put_incompleto(self):
        resposta = self.client.patch(
            f"/api/livros/{self.livro.id}/",
            {"ano_publicacao": 1400},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            str(resposta.data["ano_publicacao"][0]),
            "Ano de publicação inválido.",
        )

        resposta = self.client.put(
            f"/api/livros/{self.livro.id}/",
            {"titulo": "Incompleto"},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_senha_e_write_only_e_email_e_unico(self):
        resposta = self.client.post(
            "/api/leitores/",
            {
                "nome": "João Lima",
                "email": "joao@example.com",
                "senha": "segredo123",
            },
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_201_CREATED)
        self.assertNotIn("senha", resposta.data)

        resposta = self.client.get(f"/api/leitores/{resposta.data['id']}/")
        self.assertNotIn("senha", resposta.data)

        resposta = self.client.post(
            "/api/leitores/",
            {
                "nome": "Outro João",
                "email": "joao@example.com",
                "senha": "outra-senha",
            },
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)

    def test_emprestimo_exibe_nomes_e_valida_datas_no_patch(self):
        emprestimo = Emprestimo.objects.create(
            data_emprestimo=date(2026, 11, 30),
            data_devolucao=date(2026, 12, 14),
            leitor=self.leitor,
            livro=self.livro,
        )
        resposta = self.client.get(f"/api/emprestimos/{emprestimo.id}/")
        self.assertEqual(resposta.data["leitor_nome"], "Maria Souza")
        self.assertEqual(resposta.data["livro_titulo"], "Dom Casmurro")

        resposta = self.client.patch(
            f"/api/emprestimos/{emprestimo.id}/",
            {"data_emprestimo": "2026-12-20"},
            format="json",
        )
        self.assertEqual(resposta.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertEqual(
            str(resposta.data["data_devolucao"][0]),
            "A data de devolução precisa ser depois da data do empréstimo.",
        )

    def test_filtro_e_rota_de_ativos(self):
        Emprestimo.objects.create(
            data_emprestimo=date(2026, 11, 1),
            data_devolucao=date(2026, 11, 15),
            status="DEVOLVIDO",
            leitor=self.leitor,
            livro=self.livro,
        )
        Emprestimo.objects.create(
            data_emprestimo=date(2026, 11, 20),
            data_devolucao=date(2026, 12, 4),
            leitor=self.leitor,
            livro=self.livro,
        )

        resposta = self.client.get("/api/emprestimos/?status=devolvido")
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["status"], "DEVOLVIDO")

        resposta = self.client.get("/api/emprestimos/ativos/")
        self.assertEqual(len(resposta.data), 1)
        self.assertEqual(resposta.data[0]["status"], "EMPRESTADO")
