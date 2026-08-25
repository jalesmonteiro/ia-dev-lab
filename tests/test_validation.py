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

    def test_rejeita_caracteres_unicode(self) -> None:
        """E-mails com caracteres Unicode não ASCII devem ser rejeitados."""
        exemplos = ["usuário@exemplo.com", "用户@例子.公司"]
        for email in exemplos:
            assert validate_email(email) is False

    def test_aceita_caracteres_especiais_no_local(self) -> None:
        """Local-part com caracteres especiais permitidos deve ser aceito."""
        email = "user!#$%&'*+/=?^_`{|}~-@exemplo.com"
        assert validate_email(email) is True

    def test_rejeita_espacos_embutidos(self) -> None:
        """E-mails com espaços dentro do endereço devem ser rejeitados."""
        exemplos = ["us er@ex.com", "user@ex ample.com", " user @ex.com"]
        for email in exemplos:
            assert validate_email(email) is False

    def test_aceita_local_muito_longo(self) -> None:
        """Local-part além de 64 caracteres (não validado pela implementação atual).

        Verifica que a função aceita locais muito longos porque não aplica
        o limite de 64 caracteres por padrão.
        """
        local_longo = "a" * 100
        email = f"{local_longo}@exemplo.com"
        assert validate_email(email) is True

    def test_rejeita_underscore_no_dominio(self) -> None:
        """Underscore em labels de domínio deve ser considerado inválido."""
        assert validate_email("usuario@sub_domain.com") is False

    def test_rejeita_dominio_termina_com_hifen(self) -> None:
        """Labels de domínio que terminam com '-' são inválidos."""
        assert validate_email("usuario@dominio-.com") is False

    def test_rejeita_local_entre_aspas(self) -> None:
        """Local entre aspas (forma válida na RFC) não é suportado pela regex simples."""
        assert validate_email('"quoted"@exemplo.com') is False
