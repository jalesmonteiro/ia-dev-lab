# 1. Escolha do Ambiente de Desenvolvimento Assistido por IA (IDE + Assistente)

* **Status:** Aceito
* **Data:** 2026-08-25
* **Autores:** Jales

## Contexto
Para a realização das atividades do curso de Desenvolvimento de Software com IA, é necessário selecionar um ecossistema de ferramentas que ofereça assistência de código baseada em modelos de linguagem avançados (LLMs), suporte à injeção de contexto corporativo/de projeto e suporte ao protocolo MCP no ambiente Windows 10.

## Decisão
Decidimos utilizar a combinação do **Visual Studio Code (VS Code)** associado à extensão **GitHub Copilot** (incluindo o GitHub Copilot Chat).

As razões principais foram:
1. Suporte nativo à injeção de diretrizes de contexto via `.github/copilot-instructions.md`.
2. Integração fluida no fluxo Git/GitHub (mensagens automáticas de commit, suporte a PRs).
3. Capacidade de alternância de modelos no chat (ex.: GPT-5 mini e Claude Sonnet 5) diretamente na interface do editor.
4. Extensibilidade para suporte ao Model Context Protocol (MCP).

## Consequências
* **Positivas:** Redução de fricção no desenvolvimento, sugestões inline precisas e aderência imediata aos padrões definidos no repositório.
* **Negativas / Mitigações:** O Copilot utiliza por padrão o arquivo `.github/copilot-instructions.md` em vez do `CLAUDE.md`. Para mitigar isso e manter a conformidade com o checklist de avaliação, foi mantido o arquivo espelho (`AGENTS.md`) na raiz do repositório.
