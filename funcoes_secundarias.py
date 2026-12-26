from rich.table import Table
from rich.console import Console
from time import sleep
from datetime import date
from classes_sescundarias import *


def mostra_menu():
    print("\n===== BIBLIOTECA ESCOLAR =====\n")
    print("1 - Cadastrar livro")
    print("2 - Listar livros")
    print("3 - Buscar livros")
    print("4 - Atualizar livro")
    print("5 - Excluir livro")
    print("6 - Registrar empréstimo")
    print("7 - Listar empréstimos")
    print("8 - Registrar devolução")
    print("0 - Sair")
    sleep(1)


def criar_tabelas(titulo, colunas, linhas,tam = 70):
    console = Console()
    tabela = Table(title = titulo, width = tam )

    for coluna in colunas:
        tabela.add_column(str(coluna))

    for row in linhas:
        tabela.add_row(*[str(item) for item in row])

    console.print(tabela)

def verificar_numero(num):
    try:
        return int(num)
    except :
        exibir(f"O valor {num} não é um número.",Erro())
        return False

def data():
    data_emprestimo = date.today()
    data_emprestimo = data_emprestimo.strftime("%Y-%m-%d")
    return data_emprestimo

def cofimacao(msg):
    while True:
        resp = input(f"{msg}").upper().strip()[0]
        if resp in "SN":
            break
    if resp == "S":
        return True
    return False

def convesao(list1: list | tuple):
    if type(list1) == tuple:
        lista = [list1]
    else:
        lista = list1
    return lista

