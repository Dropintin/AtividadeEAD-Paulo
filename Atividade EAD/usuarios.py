import armazenamento

ARQUIVO_USUARIOS = "usuarios.csv"
CABECALHO_USUARIOS = ["nome", "username", "senha", "nascimento"]


def carregar_usuarios():
    return armazenamento.carregar_csv(ARQUIVO_USUARIOS, CABECALHO_USUARIOS)


def salvar_usuarios(usuarios):
    return armazenamento.salvar_csv(ARQUIVO_USUARIOS, CABECALHO_USUARIOS, usuarios)


def buscar_usuario_por_username(usuarios, username):
    for usuario in usuarios:
        if usuario["username"] == username:
            return usuario
    return None


def cadastrar_usuario(nome, username, senha, nascimento):
    usuarios = carregar_usuarios()

    if buscar_usuario_por_username(usuarios, username) is not None:
        return False

    novo_usuario = {
        "nome": nome,
        "username": username,
        "senha": senha,
        "nascimento": nascimento,
    }
    usuarios.append(novo_usuario)
    salvar_usuarios(usuarios)
    return True


def editar_usuario(username, novo_nome=None, nova_senha=None, novo_nascimento=None):
    usuarios = carregar_usuarios()
    usuario = buscar_usuario_por_username(usuarios, username)

    if usuario is None:
        return False

    if novo_nome:
        usuario["nome"] = novo_nome
    if nova_senha:
        usuario["senha"] = nova_senha
    if novo_nascimento:
        usuario["nascimento"] = novo_nascimento

    salvar_usuarios(usuarios)
    return True


def excluir_usuario(username):
    usuarios = carregar_usuarios()
    usuario = buscar_usuario_por_username(usuarios, username)

    if usuario is None:
        return False

    usuarios.remove(usuario)
    salvar_usuarios(usuarios)
    return True


def login(username, senha):
    usuarios = carregar_usuarios()
    usuario = buscar_usuario_por_username(usuarios, username)

    if usuario is not None and usuario["senha"] == senha:
        return usuario
    return None


def exibir_usuarios():

    usuarios = carregar_usuarios()

    if not usuarios:
        print("\nNenhum usuário cadastrado.")
        return

    print("\n--- Usuários cadastrados ---")
    for usuario in usuarios:
        print(f"Nome: {usuario['nome']}")
        print(f"Username: {usuario['username']}")
        print(f"Nascimento: {usuario['nascimento']}")
        print("-" * 30)
