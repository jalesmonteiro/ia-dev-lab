from __future__ import annotations

import re
from typing import Optional


def validar_email(email: str) -> bool:
	"""Valida e sanitiza um endereço de e-mail.

	Esta função aplica uma validação simplificada compatível com RFC 5322
	para endereços de e-mail comuns. Ela remove espaços em branco nas
	extremidades, é case-insensitive e não utiliza bibliotecas externas.

	Args:
		email: O endereço de e-mail a ser validado.

	Returns:
		True se o e-mail for considerado válido; caso contrário False.

	Notes:
		- Se `email` for `None` ou uma string vazia (após strip), retorna False.
		- A validação é deliberadamente permissiva no nome local, mas exige
		  um domínio com labels alfanuméricos separados por pontos e TLD
		  com ao menos duas letras.
	"""
	try:
		if email is None:
			return False
		# Remover espaços nas extremidades
		value = email.strip()
		if not value:
			return False

		# Regex simplificada inspirada em RFC 5322 (não completa)
		local_part = r"[A-Za-z0-9!#$%&'*+/=?^_`{|}~.-]+"
		label = r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?"
		domain = rf"(?:{label}\.)+[A-Za-z]{{2,}}"
		pattern = rf"^{local_part}@{domain}$"

		return re.match(pattern, value, flags=re.IGNORECASE) is not None
	except Exception:
		return False
