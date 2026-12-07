# Atividade 2 – Meu primeiro servidor Flask (GET e POST)

Programação Web III – UESB/UAB – 2026.2
Aluno: SILVIO APARECIDO REGO SILVA

Aplicação Flask do **Hotel Pet** que:
- lê o parâmetro `nome` por **GET** e exibe uma saudação, a data/hora do servidor e a lista de serviços;
- recebe um formulário de contato por **POST** em `/contato`, com validação e saída escapada.

## Estrutura

```
atividade2/
├── app.py                  # servidor Flask (rotas / e /contato)
├── requirements.txt        # dependências
├── README.md
├── respostas_parte_D.md    # análise HTTP e questões conceituais
├── image.png               # captura da aba Rede (F12) usada na Parte D
└── templates/
    ├── base.html           # layout comum
    ├── index.html          # saudação, data/hora, serviços e formulário
    ├── contato_ok.html     # confirmação do envio
    └── metodo_invalido.html  # aviso para acesso por método diferente de POST
```

## Ambiente utilizado

- Python: Python 3.14.7
- Flask: Flask 3.1.3
- Sistema: Windows, VS Code (terminal integrado)

## Como executar

```bash
# 1. Entrar na pasta do projeto
cd atividade2

# 2. Criar e ativar o ambiente virtual
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux/macOS

# 3. Instalar as dependências
python -m pip install -r requirements.txt

# 4. Iniciar o servidor
python app.py
# ou: flask --app app run --debug
```

O servidor sobe em **http://127.0.0.1:5000** (porta padrão do Flask).
Para usar a porta 8000 citada no enunciado: `flask --app app run --debug --port 8000`.

## Como testar

| Teste | URL / ação | Resultado esperado |
|---|---|---|
| Sem parâmetro | `http://127.0.0.1:5000/` | "Olá, Visitante!" |
| Com nome | `http://127.0.0.1:5000/?nome=Ana` | "Olá, Ana!" |
| Caracteres especiais | `http://127.0.0.1:5000/?nome=<script>alert('oi')</script>` | o texto aparece literalmente na tela; o script **não** é executado |
| Envio válido | preencher os 3 campos e enviar | página de confirmação (status 200) |
| Campos vazios / e-mail inválido | enviar com dados faltando ou `ana@` | mensagens de erro no formulário (status 400) |
| Acesso direto | abrir `http://127.0.0.1:5000/contato` | página "Acesso não permitido" (status 405), sem erro do Python |

## Decisões de segurança

- O parâmetro `nome` e os dados do formulário são exibidos com `{{ }}` do Jinja2, que tem **autoescape** ativo para arquivos `.html`; o filtro `|safe` não é usado.
- A validação é feita **no servidor** (campos obrigatórios e formato do e-mail com expressão regular).
- A rota `/contato` declara explicitamente os métodos aceitos e verifica `request.method`; outros métodos recebem uma página amigável com status 405.

## Evidências

As capturas de tela de todos os testes e as respostas completas da Parte D estão no documento da atividade (Word/PDF) entregue junto com este ZIP.
