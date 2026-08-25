import re
from typing import Pattern

_EMAIL_RE: Pattern[str] = re.compile(
    r"^[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}$"
)


def validate_email(email: str) -> bool:
    """Valida um endereço de e-mail simples.

    Usa uma expressão regular permissiva que cobre a maioria dos endereços
    válidos comuns (alfanuméricos, pontos, hífens, sinais +). Não implementa
    validação completa segundo RFC 5322, mas é adequada para validações
    de formulário e casos de uso gerais.

    Args:
        email: O endereço de e-mail a validar.

    Returns:
        True se o e-mail parecer válido, False caso contrário.
    """
    if not isinstance(email, str):
        return False
    return bool(_EMAIL_RE.match(email))
