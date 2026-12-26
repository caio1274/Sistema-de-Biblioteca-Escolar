from funcoes_principais import *
from funcoes_secundarias import *



def main():
    while True:
        criar_banco()
        sleep(0.5)
        mostra_menu()
        opc = input("digite uma opção: ")

        match opc:
            case "1":
                if not cadastra_livro():
                    exibir("Não foi possível cadastrar o livro",Erro())
            case "2":
               if not listar_livros():
                    exibir("Não foi possível lista os livros",Erro())
            case "3":
                if not buscar_livro():
                    exibir("Não foi possível buscar o livro",Erro())
            case "4":
                if not atualizar_livro():
                    exibir("Não foi possível atualizar o livro",Erro())
            case "5":
                if not excluir():
                    exibir("Não foi possível excluir o livro", Erro())
            case "6":
                if not registra_emprestismo():
                    exibir("Não foi possível registrar o emprétismo",Erro())
            case "7":
                if not listar_emprestimos():
                    exibir("Não foi possível listar o emprétismo", Erro())
            case "8":
                if not registrar_devolucao():
                    exibir("Não foi possível registrar a devolução", Erro())
            case "0":
                exibir("Saindo do sistema",Aviso())
                break
            case _:
                exibir(f"Opção '{opc}' inválida digite de 0 a 8",Erro())
        sleep(1)


if __name__ == "__main__":
    main()


