# Parte D – Análise e questões conceituais

## 12. Análise da requisição nas ferramentas do desenvolvedor

Procedimento: abri a página http://127.0.0.1:5000/, pressionei F12, abri a aba Rede (Network), preenchi o formulário com dados válidos e cliquei em Enviar. Na lista, selecionei a requisição `contato` e consultei a aba Cabeçalhos.

| Item | Valor observado |
|---|---|
| URL da solicitação | http://127.0.0.1:5000/contato |
| Método da solicitação | **POST** |
| Código de status | **200 OK** |
| Content-Type da resposta | text/html; charset=utf-8 |
| Server | Werkzeug/3.1.9 Python/3.14.7 |

![Aba Rede do navegador: requisição contato com método POST e status 200 OK](image.png)

Observação: em envios com dados ausentes ou inválidos, o servidor responde **400 Bad Request**; ao acessar `/contato` diretamente pela barra de endereço (GET), responde **405 Method Not Allowed**.

## 13. Questões

**(a) Qual a diferença entre GET e POST?**

GET é usado para pedir ou consultar informações, e os dados vão na própria URL. Na atividade, usei GET ao acessar `?nome=Ana`: o nome aparece na barra de endereço e o Flask lê com `request.args`. POST é usado para enviar dados ao servidor, e eles vão no corpo da requisição, não na URL. Usei POST no formulário de contato: depois do envio, a barra mostra só `/contato`, sem o nome e o e-mail, e o F12 confirma o método POST. No Flask, esses dados são lidos com `request.form`. Por deixar os dados visíveis, o GET não deve ser usado para informações sensíveis, como senhas.

**(b) Onde o Python é executado?**

O Python é executado no servidor. Quando o navegador faz uma requisição, o Flask executa a função da rota no servidor (o terminal onde rodei `python app.py`): lê os parâmetros, pega a data/hora e monta o HTML com o template. O navegador recebe só o HTML pronto e não sabe executar Python. Isso aparece no código-fonte da página, onde não existe nenhuma linha de Python, só o resultado dela. O cabeçalho `Server: Werkzeug/3.1.9 Python/3.14.7`, no F12, também mostra que a resposta foi gerada pelo servidor Python.

**(c) Por que escapar a saída é importante?**

Escapar a saída é importante porque o usuário pode digitar código malicioso no lugar de um nome. Eu testei isso acessando `?nome=<script>alert('oi')</script>`: a página mostrou o texto na tela e nenhum alerta apareceu. No código-fonte, os símbolos `<` e `>` foram trocados por `&lt;` e `&gt;`. Sem esse escape, o navegador executaria o script, e um atacante poderia usar isso para roubar dados de quem abrisse o link. Esse tipo de ataque se chama XSS.

> As capturas de todos os testes estão no documento da atividade (Word/PDF).
