"""Testes unitários para o módulo de validação de e-mails."""

from typing import Optional

import pytest

from src.validation import validate_email


@pytest.fixture
def emails_validos() -> list[str]:
    """Retorna endereços de e-mail válidos para os testes."""
    return [
        "usuario@exemplo.com",
        "usuario.nome@exemplo.com.br",
        "usuario+tag@exemplo.co",
        "USUARIO@EXEMPLO.COM",
        "  usuario@exemplo.com  ",
        "usuario_nome@sub.dominio.com",
        "u123@dominio123.com",
    ]


@pytest.fixture
def emails_dominio_invalido() -> list[str]:
    """Retorna e-mails com domínios inválidos para os testes."""
    return [
        "usuario@dominio",
        "usuario@.com",
        "usuario@dominio.",
        "usuario@-dominio.com",
        "usuario@dominio,com",
        "usuario@",
    ]


@pytest.fixture
def emails_sem_arroba() -> list[str]:
    """Retorna e-mails sem o caractere ``@`` para os testes."""
    return [
        "usuarioexemplo.com",
        "usuario.exemplo.com",
        "apenas-texto",
    ]


@pytest.fixture
def valores_nulos_ou_vazios() -> list[Optional[str]]:
    """Retorna valores nulos, vazios ou compostos só por espaços."""
    return [None, "", "   ", "\t\n"]


class TestValidateEmail:
    """Agrupa os testes da função ``validate_email``."""

    def test_aceita_emails_validos(self, emails_validos: list[str]) -> None:
        """Deve retornar True para endereços de e-mail bem formados."""
        for email in emails_validos:
            assert validate_email(email) is True

    def test_rejeita_dominios_invalidos(
        self, emails_dominio_invalido: list[str]
    ) -> None:
        """Deve retornar False quando o domínio do e-mail é inválido."""
        for email in emails_dominio_invalido:
            assert validate_email(email) is False

    def test_rejeita_ausencia_de_arroba(self, emails_sem_arroba: list[str]) -> None:
        """Deve retornar False quando o e-mail não possui o caractere @."""
        for email in emails_sem_arroba:
            assert validate_email(email) is False

    def test_rejeita_valores_nulos_ou_vazios(
        self, valores_nulos_ou_vazios: list[Optional[str]]
    ) -> None:
        """Deve retornar False para valores None, vazios ou só com espaços."""
        for valor in valores_nulos_ou_vazios:
            assert validate_email(valor) is False  # type: ignore[arg-type]

    def test_none_nao_lanca_excecao(self) -> None:
        """Garante que a função não lança exceção ao receber None."""
        try:
            resultado = validate_email(None)  # type: ignore[arg-type]
        except Exception as exc:  # pragma: no cover - falha explícita do teste
            pytest.fail(f"validate_email(None) lançou exceção inesperada: {exc}")
        assert resultado is False
