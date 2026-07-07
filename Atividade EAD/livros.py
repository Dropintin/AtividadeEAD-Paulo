import armazenamento

ARQUIVO_LIVROS = "livros.csv"
CABECALHO_LIVROS = [
    "titulo", "autor", "editora", "edicao", "ano",
    "isbn", "status", "paginas_totais", "paginas_lidas",
]

STATUS_VALIDOS = ["Não iniciado", "Lendo", "Concluído", "Pausado"]


def carregar_livros():

    return armazenamento.carregar_csv(ARQUIVO_LIVROS, CABECALHO_LIVROS)


def salvar_livros(livros):
 
    return armazenamento.salvar_csv(ARQUIVO_LIVROS, CABECALHO_LIVROS, livros)


def buscar_livro_por_isbn(livros, isbn):
    
    for livro in livros:
        if livro["isbn"] == isbn:
            return livro
    return None


def cadastrar_livro(titulo, autor, editora, edicao, ano, isbn, status,
                     paginas_totais, paginas_lidas):
   
    livros = carregar_livros()

    if buscar_livro_por_isbn(livros, isbn) is not None:
        return False

    novo_livro = {
        "titulo": titulo,
        "autor": autor,
        "editora": editora,
        "edicao": edicao,
        "ano": ano,
        "isbn": isbn,
        "status": status,
        "paginas_totais": paginas_totais,
        "paginas_lidas": paginas_lidas,
    }
    livros.append(novo_livro)
    salvar_livros(livros)
    return True


def editar_livro(isbn, novo_status=None, novas_paginas_lidas=None):

    livros = carregar_livros()
    livro = buscar_livro_por_isbn(livros, isbn)

    if livro is None:
        return False

    if novo_status:
        livro["status"] = novo_status
    if novas_paginas_lidas is not None:
        livro["paginas_lidas"] = novas_paginas_lidas

    salvar_livros(livros)
    return True


def remover_livro(isbn):

    livros = carregar_livros()
    livro = buscar_livro_por_isbn(livros, isbn)

    if livro is None:
        return False

    livros.remove(livro)
    salvar_livros(livros)
    return True


def exibir_livros():

    livros = carregar_livros()

    if not livros:
        print("\nNenhum livro cadastrado.")
        return

    print("\n--- Livros cadastrados ---")
    for livro in livros:
        total = int(livro["paginas_totais"])
        lidas = int(livro["paginas_lidas"])
        percentual = (lidas / total * 100) if total > 0 else 0

        print(f"Título: {livro['titulo']}")
        print(f"Autor: {livro['autor']}")
        print(f"Editora: {livro['editora']} | Edição: {livro['edicao']} | Ano: {livro['ano']}")
        print(f"ISBN: {livro['isbn']}")
        print(f"Status: {livro['status']}")
        print(f"Progresso: {lidas}/{total} páginas ({percentual:.1f}%)")
        print("-" * 30)
