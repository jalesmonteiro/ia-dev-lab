# Instruções do Projeto

## Sobre o projeto
Projeto laboratório de desenvolvimento assistido por IA em Python, focado em boas práticas de engenharia de software e automação.

## Comandos
- `pytest` -> Executa a suíte de testes unitários.
- `python hello.py` -> Executa o script principal de teste.
- `black .` -> Formata o código conforme a PEP 8.

## Convenções de código
- Use Python 3.12+ com tipagem estática obrigatória (Type Hints).
- Docstrings no padrão Google Style.
- Nomes de funções e variáveis em snake_case.

## Regras por Escopo
- Arquivos dentro de `tests/`: devem usar nomes no padrão `test_*.py` e utilizar fixtures do `pytest`.
- Arquivos dentro de `src/`: não devem ter dependências circulares nem prints diretos no terminal.

## Não fazer
- Não utilize variáveis globais.
- Não crie funções sem testes unitários correspondentes.