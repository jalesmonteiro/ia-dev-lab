# Comparativo de Engenharia de Prompt e Análise de Modelos

**Atividade:** Prática Assíncrona — Desenvolvimento de Software com IA  
**Funcionalidade Avaliada:** Módulo de validação e sanitização de endereços de e-mail em Python.

---

## 1. Prompt Fraco (Abordagem Genérica)

### 1.1 Prompt Utilizado
```text
faça uma função de validação de email em python
```

### 1.2 Comportamento da IA e Limitações
* **Desalinhamento com o Workspace:** Embora o arquivo `src/validador.py` já existisse (vazio), o assistente criou um novo arquivo arbitrário (`validation.py`).
* **Implementação Mínima:** A função implementou apenas o essencial para funcionar sob casos triviais, utilizando uma expressão regular ingênua. A própria docstring gerada admitia que o código não garantia conformidade com a especificação RFC 5322.
* **Ausência de Testes:** Não foram gerados testes automatizados ou validações de casos de borda.

---

## 2. Prompt Eficaz (Abordagem Estruturada)

### 2.1 Prompt Utilizado (4 Pilares)
```markdown
**Contexto:** Estou trabalhando no arquivo @file:validador.py deste projeto. Preciso de uma função para validação e sanitização de endereços de e-mail.

**Exemplo:** A função deve seguir o padrão Google Docstrings, utilizar type hints estritos (`str -> bool`) e retornar `True` apenas para e-mails válidos segundo a RFC 5322 simplificada.

**Restrições:** Não utilize bibliotecas externas (use apenas o módulo nativo `re`). A função deve ignorar espaços em branco nas extremidades e ser case-insensitive. Se o parâmetro de entrada for vazio ou `None`, deve retornar `False` sem lançar exceção não tratada.

**Validação:** Crie também a suíte correspondente de testes unitários para o arquivo @file:test_validador.py usando `pytest`, cobrindo casos válidos, domínios inválidos, ausência de `@` e valores nulos.
```

### 2.2 Comportamento da IA e Ganhos Técnicos
* **Aderência Arquitetural:** O código foi inserido diretamente no arquivo de destino (`src/validador.py`) e a suíte de testes em `tests/test_validador.py`.
* **Tratamento de Exceções e Tipagem:** O código incluiu sanitização de strings (`.strip()`), conversão para minúsculas e checagem defensiva de tipos contra valores nulos (`None`) ou vazios.
* **Conformidade de Engenharia:** Docstrings completas no padrão Google Style, sem uso de variáveis globais e sem dependências externas desnecessárias.

---

## 3. Comparativo de Qualidade e Validação Cruzada

A diferença entre as abordagens é direta: enquanto o prompt fraco entrega o mínimo viável genérico, o prompt estruturado direciona a capacidade analítica da IA para atingir requisitos arquiteturais e de negócio bem definidos. 

Para comprovar a disparidade na prática, a suíte de testes do `pytest` criada pelo prompt eficaz foi executada contra a função gerada pelo prompt fraco:

* **Função do Prompt Estruturado:** Aprovada em **6 de 6 testes** unitários (100% de cobertura nos casos de sucesso, nulos, ausência de `@` e domínios inválidos).
* **Função do Prompt Fraco:** **Falhou** no caso de borda `user@-example.com`, aceitando um hífen na posição inicial do domínio devido à fragilidade da regex simples.

---

## 4. Avaliação de Modelos e Tempo de Raciocínio (*Thinking Effort*)

O experimento comparou o comportamento de dois perfis de modelos:
1. **GPT-5 mini** com tempo reduzido de processamento (*low thinking effort*).
2. **Claude Sonnet 5** configurado com esforço máximo de raciocínio (*high thinking effort*).

### Análise Prática e Analogia com o Ciclo de Desenvolvimento
* **Capacidade do Modelo (Sênior vs. Júnior):** Modelos mais avançados comportam-se como programadores experientes. Diante de um comando simples como *"crie uma função para somar dois números"*, um sênior não criará uma arquitetura complexa desnecessária; porém, se for especificado que os números são científicos com mais de 40 casas decimais exigindo precisão absoluta sem ponto flutuante, ele desenhará a estrutura exata necessária. O Claude Sonnet 5 demonstrou essa capacidade ao inspecionar proativamente o repositório, respeitar os arquivos preexistentes e aderir às regras de `.github/copilot-instructions.md` sem necessidade de lembretes manuais.
* **Tempo de Raciocínio (Deadline da Tarefa):** O esforço de pensamento (*thinking effort*) atua de forma similar ao prazo de entrega de uma tarefa de engenharia. Com pouco tempo disponível (*low thinking*), o modelo foca em responder rapidamente com uma solução direta; com maior tempo de computação alocado, a IA consegue simular a árvore de execução, planejar a estrutura dos dados, antecipar casos de borda e validar os testes antes de emitir a resposta final.