"""Módulo de validação e sanitização de endereços de e-mail."""

import re


def validate_email(email: str) -> bool:
    """Valida e sanitiza um endereço de e-mail.

    Remove espaços em branco das extremidades e ignora diferenças entre
    maiúsculas e minúsculas antes de validar o formato do endereço
    segundo uma versão simplificada da RFC 5322 (``usuario@dominio.tld``).

    Args:
        email: Endereço de e-mail a ser validado. Ainda que o tipo
            declarado seja ``str``, valores ``None`` são tratados de
            forma segura em tempo de execução.

    Returns:
        bool: ``True`` se o endereço for um e-mail válido, ``False``
        caso contrário (incluindo entradas vazias, somente espaços ou
        ``None``).

    Examples:
        >>> validate_email("usuario@exemplo.com")
        True
        >>> validate_email("  Usuario@Exemplo.COM  ")
        True
        >>> validate_email("usuario@dominio")
        False
        >>> validate_email(None)
        False
    """
    if not email:
        return False

    sanitized_email = email.strip().lower()
    if not sanitized_email:
        return False

    padrao_rfc5322_simplificado = (
        r"[a-z0-9.!#$%&'*+/=?^_`{|}~-]+"
        r"@[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?"
        r"(?:\.[a-z0-9](?:[a-z0-9-]{0,61}[a-z0-9])?)+"
    )
    return re.fullmatch(padrao_rfc5322_simplificado, sanitized_email) is not None
