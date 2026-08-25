"""Testes para o módulo de validação de dados."""

import pytest

from src.validador import validar_email


@pytest.fixture
def emails_validos() -> list[str]:
    """Endereços de e-mail com formato válido."""
    return [
        "usuario@dominio.com",
        "nome.sobrenome@empresa.com.br",
        "contato+teste@sub.dominio.org",
        "user_name123@dominio-teste.io",
    ]


@pytest.fixture
def emails_invalidos() -> list[str]:
    """Endereços de e-mail com formato inválido."""
    return [
        "",
        "usuario",
        "usuario@",
        "@dominio.com",
        "usuario@dominio",
        "usuario@@dominio.com",
        "usuario dominio@dominio.com",
    ]


def test_validar_email_com_enderecos_validos(emails_validos: list[str]) -> None:
    """Endereços bem formatados devem ser aceitos."""
    for email in emails_validos:
        assert validar_email(email) is True


def test_validar_email_com_enderecos_invalidos(emails_invalidos: list[str]) -> None:
    """Endereços mal formatados devem ser rejeitados."""
    for email in emails_invalidos:
        assert validar_email(email) is False


def test_validar_email_com_tipo_diferente_de_string() -> None:
    """Valores que não são string devem retornar False."""
    assert validar_email(123) is False  # type: ignore[arg-type]
