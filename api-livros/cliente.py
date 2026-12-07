import requests

url = "http://127.0.0.1:5000/api/livros"


def listar_livros() -> None:
    resposta = requests.get(url)
    print("\nStatus:", resposta.status_code)

    if resposta.status_code == 200:
        livros = resposta.json()
        for livro in livros:
            autor = livro.get("autor", "Não informado")
            print(f"{livro['id']} | {livro['titulo']} - {autor}")
    else:
        print(resposta.text)


def deletar_livro(id: int) -> None:
    resposta = requests.delete(f"{url}/{id}")
    print("Status:", resposta.status_code)

    if resposta.status_code == 204:
        print("Livro excluído com sucesso")
    else:
        print(resposta.text)


# listar antes do novo cadastro
print("\nLivros antes do novo cadastro:")
listar_livros()

# Cadastrar um novo livro
print("\nCadastrando um novo livro:")
novo_livro = {"titulo": "Capitaes da Areia", "autor": "Jorge Amado"}

resposta = requests.post("http://127.0.0.1:5000/api/livros", json=novo_livro)
print(resposta.status_code)
print(resposta.json())

# listar de livros atualizada
print("Listangem de livros atualizada:")
listar_livros()

# Testes do DELETE (fora da função, na margem esquerda)
print("\nExcluindo o livro 1:")
deletar_livro(1)

print("\nTentando excluir o livro 999:")
deletar_livro(999)

print("\nListagem depois da exclusao:")
listar_livros()
