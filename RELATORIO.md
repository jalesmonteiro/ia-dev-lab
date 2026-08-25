4.2 Escreva primeiro um prompt fraco (uma frase genérica, sem contexto) e registre a resposta da IA.
Eu pedi "faça uma função de validação de email em python", eu já havia criado o arquivo src/validador.py que estava vazio, mas ele criou outro arquivo validation.py com uma validação por regex que, segundo ele mesmo, na docstrig diz não validar completamente pela RFC 5322.

"Nesse momento descobri o atalho para limpar conversa no copilot (começar uma nova conversa) ctr+l, pois a ia me recomendou usar esse comando para continuar a atividade em novo chat"

4.3 Reescreva o mesmo pedido como um prompt eficaz, aplicando os quatro elementos como: contexto (onde/o quê), exemplo de padrão a seguir, restrições claras, e forma de validar o resultado.
Prompt:
    **Contexto:** Estou trabalhando no arquivo @file:validador.py  deste projeto. Preciso de uma função para validação e sanitização de endereços de e-mail.

    **Exemplo:** A função deve seguir o padrão Google Docstrings, utilizar type hints estritos (`str -> bool`) e retornar `True` apenas para e-mails válidos segundo a RFC 5322 simplificada.

    **Restrições:** Não utilize bibliotecas externas (use apenas o módulo nativo `re`). A função deve ignorar espaços em branco nas extremidades e ser case-insensitive. Se o parâmetro de entrada for vazio ou `None`, deve retornar `False` sem lançar exceção não tratada.

    **Validação:** Crie também a suíte correspondente de testes unitários para o arquivo @file:test_validador.py  usando `pytest`, cobrindo casos válidos, domínios inválidos, ausência de `@` e valores nulos.

Desta fez um validador de email no arquivo certo, bem como o script de teste do validador. O validador foi feito com um conjunto de expressoes regulares e mais proxima da RFC 5322.

4.4 Compare as duas respostas geradas e anote, em 3 a 5 frases, as diferenças observadas na qualidade do código gerado.
O primeiro foi menos robusto e não levou em consideração a arquitetura já existente, o segundo já se integrou melhor a arquitetura e apresentou um resultado mais robusto.
Ajustei o script de teste para testar tbm o primeiro validador (do prompt fraco), enquanto o mais robusto passou nos seis casos teste, o mais fraco falhou em um (user@-example.com), comprovando a diferença de qualidade entre eles.

4.5 Registro o modelo que você usou. Repita com modelo de menor performance
Usei o GPT-5 mini com tempo de pouco tempo de pensamento (low thinking effot), ele já é um dos mais fracos dentre os disponíveis, então vou fazer o inverso, vou fazer agora com o de melhor performance entre os disponiveis, vou usar o claude sonnet 5 com tempo de processecamento no maximo.
Para ficar mais justo, vou retornar ao estado antes da geração de códigos com o modelo anterior, mas mantendo backup, apos executar os comando com o novo modelo os trago novamente para a pasta do projeto com o sufixo _gpt5mini

Resultado:
Já para o prompt mais simples "faça uma função de validação de email em python", o modelo leu os arquivos python e percebeu que os arquivos vazios já existiam e criou o codigo dentro dos respectivos arquivos, tanto o test_validador.py como o validador.py e também já executou o pytest e verificou que estava correto.

como os arquivos dessa vez já foram preenchidos, vou alterar o prompt seguinte para que ele faça a versão mais robusta em outros arquivos a fim de não misturar os códigos.

tive que parar a execução pois vi que dessa vez ele estava lendo os arquivos já usados inclusive o readme e relatorio. removi os codigos gerados pelo prompt fraco (depois recoloco em arquivos com sufixo _claude5_simples) e o conteudo do relatorio, mas deixei o do readme e reexecutei, mais uma vez ele leu outros arquivos alem do python, mas dessa vez não havia codigo nos scripts para misturar a resposta.

Resultado:
Claramente um resultado mais robusto e mais confiavel, no sentido de ter feito o que foi solicitado, a solução foi similar a robusta feita com o gpt5-mini no low, mas claramente feita de forma mais profissional, mais bem explicada e com metodos mais otimizados de execução. Interessante que o prompt de resultado também fez questão de explicitar que havia agido corretamente, disse ele ao final: "Segui as convenções do copilot-instructions.md: sem variáveis globais (regex é local à função), sem print, sem dependências externas (re nativo), nomes em snake_case e docstrings Google Style."