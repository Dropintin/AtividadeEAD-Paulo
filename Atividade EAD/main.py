import usuarios
import livros


def menu_principal():

    print("\n===== BookTrack - Biblioteca Pessoal =====")
    print("1. Gerenciar Usuários")
    print("2. Gerenciar Livros")
    print("3. Fazer Login")
    print("0. Sair")
    opcao = input("Escolha uma opção: ")
    return opcao


def menu_usuarios():

    print("\n--- Gerenciar Usuários ---")
    print("1. Cadastrar usuário")
    print("2. Editar usuário")
    print("3. Excluir usuário")
    print("4. Listar usuários")
    print("0. Voltar")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        nome = input("Nome: ")
        username = input("Username: ")
        senha = input("Senha: ")
        nascimento = input("Data de nascimento (DD/MM/AAAA): ")
        sucesso = usuarios.cadastrar_usuario(nome, username, senha, nascimento)
        print("Usuário cadastrado com sucesso!" if sucesso
              else "Erro: username já está em uso.")

    elif opcao == "2":
        username = input("Username do usuário a editar: ")
        print("Deixe em branco os campos que não deseja alterar.")
        novo_nome = input("Novo nome: ") or None
        nova_senha = input("Nova senha: ") or None
        novo_nascimento = input("Nova data de nascimento: ") or None
        sucesso = usuarios.editar_usuario(username, novo_nome, nova_senha, novo_nascimento)
        print("Usuário atualizado!" if sucesso else "Usuário não encontrado.")

    elif opcao == "3":
        username = input("Username do usuário a excluir: ")
        sucesso = usuarios.excluir_usuario(username)
        print("Usuário excluído!" if sucesso else "Usuário não encontrado.")

    elif opcao == "4":
        usuarios.exibir_usuarios()

    elif opcao == "0":
        return

    else:
        print("Opção inválida.")


def menu_livros():

    print("\n--- Gerenciar Livros ---")
    print("1. Cadastrar livro")
    print("2. Editar livro (status / progresso de leitura)")
    print("3. Remover livro")
    print("4. Listar livros")
    print("0. Voltar")
    opcao = input("Escolha uma opção: ")

    if opcao == "1":
        titulo = input("Título: ")
        autor = input("Autor: ")
        editora = input("Editora: ")
        edicao = input("Edição: ")
        ano = input("Ano: ")
        isbn = input("ISBN: ")
        print(f"Status possíveis: {', '.join(livros.STATUS_VALIDOS)}")
        status = input("Status: ")
        paginas_totais = input("Páginas totais: ")
        paginas_lidas = input("Páginas lidas: ")

        sucesso = livros.cadastrar_livro(
            titulo, autor, editora, edicao, ano, isbn,
            status, paginas_totais, paginas_lidas,
        )
        print("Livro cadastrado com sucesso!" if sucesso
              else "Erro: ISBN já cadastrado.")

    elif opcao == "2":
        isbn = input("ISBN do livro a editar: ")
        print("Deixe em branco os campos que não deseja alterar.")
        novo_status = input("Novo status: ") or None
        novas_paginas_lidas = input("Novo total de páginas lidas: ") or None
        sucesso = livros.editar_livro(isbn, novo_status, novas_paginas_lidas)
        print("Livro atualizado!" if sucesso else "Livro não encontrado.")

    elif opcao == "3":
        isbn = input("ISBN do livro a remover: ")
        sucesso = livros.remover_livro(isbn)
        print("Livro removido!" if sucesso else "Livro não encontrado.")

    elif opcao == "4":
        livros.exibir_livros()

    elif opcao == "0":
        return

    else:
        print("Opção inválida.")


def fazer_login():

    username = input("Username: ")
    senha = input("Senha: ")
    usuario = usuarios.login(username, senha)

    if usuario is not None:
        print(f"\nLogin realizado com sucesso! Bem-vindo(a), {usuario['nome']}.")
    else:
        print("\nUsername ou senha inválidos.")


def executar():

    while True:
        opcao = menu_principal()

        if opcao == "1":
            menu_usuarios()
        elif opcao == "2":
            menu_livros()
        elif opcao == "3":
            fazer_login()
        elif opcao == "0":
            print("Encerrando o BookTrack. Até logo!")
            break
        else:
            print("Opção inválida, tente novamente.")


if __name__ == "__main__":
    executar()
