"""Funções de validação de dados de entrada."""

import re


def validar_email(email: str) -> bool:
    """Valida se uma string corresponde a um formato de e-mail válido.

    Args:
        email: Endereço de e-mail a ser validado.

    Returns:
        True se o e-mail possui um formato válido, False caso contrário.
    """
    if not isinstance(email, str):
        return False

    padrao = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9-]+(\.[a-zA-Z0-9-]+)*\.[a-zA-Z]{2,}$"
    return bool(re.fullmatch(padrao, email.strip()))
