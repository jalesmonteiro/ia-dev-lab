# Relatório Final: Configuração de Ambiente e Engenharia de Prompt com IA

[Repositório no GitHub](https://github.com/jalesmonteiro/ia-dev-lab/tree/feature/more-test-cases)

**Aluno:** Jales Anderson de Assis Monteiro  
**Disciplina:** Desenvolvimento de Software com IA — PPgTI / IMD / UFRN  
**Professor:** Prof. Dr. Jean Mário Moreira de Lima  

---

### 1. Ferramentas Configuradas e Justificativa
Foi configurado o ambiente utilizando o **Visual Studio Code** integrado ao assistente **GitHub Copilot** no sistema operacional Windows 10. A escolha se deu pela produtividade oferecida pela integração nativa no editor, suporte flexível a múltiplos modelos de linguagem (incluindo GPT-5 mini e Claude 3.7/Sonnet) e compatibilidade com injeção automática de contexto de repositório via `.github/copilot-instructions.md` e extensão do protocolo MCP.

### 2. Trecho Mais Útil do Arquivo de Contexto (`AGENTS.md` / `copilot-instructions.md`)
O bloco de regras por escopo e convenções estritas de engenharia:

```markdown
## Regras por Escopo e Convenções
- Use Python 3.12+ com tipagem estática obrigatória (Type Hints).
- Docstrings exclusivamente no padrão Google Style.
- Arquivos em `tests/`: devem seguir o padrão `test_*.py` e fixtures do `pytest`.
- Não utilizar bibliotecas externas sem declaração prévia e evitar variáveis globais.
```

**Justificativa:** Este trecho garantiu que o assistente gerasse códigos modulares, tipados e com testes compatíveis com o ecossistema do projeto sem necessidade de instruções repetitivas a cada novo prompt.

### 3. Síntese do Comparativo entre Prompt Fraco e Prompt Eficaz
No prompt genérico (*"faça uma função de validação de email em python"*), o modelo desconsiderou a estrutura de diretórios existente, criou arquivos redundantes e utilizou uma expressão regular frágil que falhou no caso de borda `user@-example.com` durante os testes unitários. 

Ao aplicar a estrutura de **Prompt Eficaz** (Contexto, Exemplo, Restrições e Critério de Validação), o assistente inseriu a lógica diretamente em `src/validador.py`, respeitou as convenções de escopo e gerou testes em `tests/test_validador.py` com 100% de cobertura e aprovação no `pytest`.

### 4. Um obstáculo enfrentado durante a atividade e como você (ou tentou) resolveu
Não tive nehuma dificuldade quanto ao uso de documentos, estruturação de prompt, alteração de modelo, uso de MCP, vez ou outro eu desenvolvo projetos com documentos de especificações detalhando os projetos. A dificuldade foi no github, na hora de colocar o código lá com outra branch, ficava dando erro no vscode, mas depois de algumas tentativas não sucedidas eu reiniciei o vscode, ai funcionou, devia ser algum erro com o serviço da extensão do git.

### 5. Experimento de Engenharia de Prompt, Comparativo de Modelos e Gestão de Contexto

#### 5.1 Obstáculo Enfrentado e Solução Aplicada (Gestão de Contexto)
* **Obstáculo:** Poluição de contexto entre iterações e leitura excessiva de arquivos pelo modelo com processamento estendido (Claude Sonnet), que tentava modificar scripts já gerados anteriormente ou carregar rascunhos de documentação.
* **Solução:** Isolamento de escopo versionando os artefatos com sufixos identificadores (`_gpt5mini` e `_claude5_simples`) e uso sistemático do atalho `Ctrl + L` no Copilot Chat para limpar a sessão e garantir independência nos testes de benchmark.

---

#### 5.2 Prompt Fraco e Resposta Inicial
* **Prompt Utilizado:** `"faça uma função de validação de email em python"`
* **Comportamento da IA:** Embora o arquivo `src/validador.py` já existisse na estrutura (vazio), o assistente ignorou o arquivo existente e gerou um novo arquivo chamado `validation.py`. A validação adotou uma expressão regular ingênua que, segundo a própria docstring produzida pelo modelo, não garantia conformidade total com a RFC 5322.
* **Ajuste de Fluxo:** Utilizou-se o atalho `Ctrl + L` para limpar a conversa e reiniciar o contexto antes da próxima etapa.

---

#### 5.3 Prompt Eficaz
* **Prompt Estruturado Aplicado:**
```markdown
**Contexto:** Estou trabalhando no arquivo @file:validador.py deste projeto. Preciso de uma função para validação e sanitização de endereços de e-mail.

**Exemplo:** A função deve seguir o padrão Google Docstrings, utilizar type hints estritos (`str -> bool`) e retornar `True` apenas para e-mails válidos segundo a RFC 5322 simplificada.

**Restrições:** Não utilize bibliotecas externas (use apenas o módulo nativo `re`). A função deve ignorar espaços em branco nas extremidades e ser case-insensitive. Se o parâmetro de entrada for vazio ou `None`, deve retornar `False` sem lançar exceção não tratada.

**Validação:** Crie também a suíte correspondente de testes unitários para o arquivo @file:test_validador.py usando `pytest`, cobrindo casos válidos, domínios inválidos, ausência de `@` e valores nulos.
```
* **Comportamento da IA:** A função foi implementada diretamente em `src/validador.py` e os testes foram estruturados em `tests/test_validador.py`. A validação utilizou um conjunto refinado de expressões regulares com maior rigor e conformidade à RFC 5322.

---

#### 5.4 Comparação de Qualidade e Validação Cruzada
O código gerado a partir do prompt fraco apresentou menor robustez e desconsiderou a arquitetura do projeto, criando arquivos desnecessários. Por outro lado, o prompt eficaz garantiu alinhamento à arquitetura, tipagem estática rigorosa e tratamento seguro contra entradas nulas ou com espaços irregulares.

Ao unificar a suíte de testes do `pytest` para avaliar ambas as soluções sob os mesmos critérios:
* **Função do Prompt Estruturado:** Aprovada em **6 de 6 testes** (100% de sucesso).
* **Função do Prompt Fraco:** **Falhou** no caso de borda `user@-example.com`, comprovando a superioridade das restrições e exemplos explícitos.

---

#### 5.5 Registro e Comparativo Entre Modelos
* **Modelos Avaliados:** **GPT-5 mini** (baixo esforço de raciocínio / *low thinking effort*) e **Claude Sonnet 5** (máximo esforço de processamento/raciocínio). Os artefatos do primeiro modelo foram preservados com o sufixo `_gpt5mini` para isolamento de escopo.
* **Comportamento no Prompt Simples:** Mesmo com o comando genérico, o modelo avançado inspecionou o workspace, detectou os arquivos vazios `validador.py` e `test_validador.py`, inseriu o código nos locais corretos e executou o `pytest` de forma autônoma.
* **Comportamento no Prompt Eficaz:** O modelo avançado executou uma leitura ampla das regras do projeto. O código gerado apresentou alto nível técnico e a IA confirmou explicitamente o cumprimento das diretrizes do `.github/copilot-instructions.md` (sem variáveis globais, regex local, sem prints desnecessários e docstrings no padrão Google Style).

---

### 6. Integração com Servidor MCP (Tool Calling)

* **Status da Conexão:** Operacional via arquivo `.mcp.json` na raiz do projeto.
* **Prompt Executado:** *"Liste os arquivos alterados no último commit e os arquivos presentes na raiz do projeto, inclusive os dentro de pastas."*
* **Retorno Estruturado via Servidor MCP:**

```text
ia-dev-lab/
├── .github/
│   └── copilot-instructions.md
├── .gitignore
├── .mcp.json
├── AGENTS.md
├── README.md
├── RELATORIO.md
├── hello.py
├── docs/
│   ├── adr/
│   │   └── 0001-escolha-da-ferramenta-de-ia.md
│   └── prompts-comparacao.md
├── src/
│   ├── __init__.py
│   ├── validador_claude5_simples.py
│   ├── validador_gpt5mini.py
│   ├── validation.py
│   └── validation_gpt5mini.py
└── tests/
    ├── __init__.py
    ├── test_validador_claude5_simples.py
    ├── test_validador_gpt5mini.py
    └── test_validation.py
```