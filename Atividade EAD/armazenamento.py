import csv
import os

PASTA_DADOS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dados")


def carregar_csv(nome_arquivo, cabecalho):

    caminho = os.path.join(PASTA_DADOS, nome_arquivo)

    if not os.path.exists(caminho):
        return []

    registros = []
    with open(caminho, mode="r", newline="", encoding="utf-8") as arquivo:
        leitor = csv.DictReader(arquivo)
        for linha in leitor:
            registros.append(linha)
    return registros


def salvar_csv(nome_arquivo, cabecalho, registros):

    os.makedirs(PASTA_DADOS, exist_ok=True)
    caminho = os.path.join(PASTA_DADOS, nome_arquivo)

    with open(caminho, mode="w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.DictWriter(arquivo, fieldnames=cabecalho)
        escritor.writeheader()
        for registro in registros:
            escritor.writerow(registro)
    return True
