from classes_principais import *
from funcoes_secundarias import *
import os

c1 = ['ID','Título','Autor', 'Qtd']
c2 = ["ID","nome_aluno","id_livro","data_emprestimo","data_devolucao","status"]
c3 = ["ID","nome_aluno","livro","data_emprestimo","data_devolucao","status"]

def buscar_return(nome):
    n = verificar_numero(input("Digite um id: "))
    livros1 = Livros.get_by_id(n)
    livros = convesao((livros1, livros1.titulo, livros1.autor, livros1.quantidade))

    if not livros:
        exibir("Nenhum livro encotrado", Aviso())
    criar_tabelas(nome, c1, livros)
    return livros1

def criar_banco():
    try:
        existe = os.path.exists("biblioteca")

        if not existe:
            with db.connection_context():
                db.create_tables([Livros,Emprestrimo])
                exibir("Banco criado com sucesso!",Sucesso())
    except Exception as erro:
        exibir(f"Ao tentar criar o banco de dados {erro}",Erro())

def cadastra_livro():
    try:
        with db.connection_context():
            titulo = input("Qual o titulo do  livro: ")
            autor = input("Qual o nome do autor: ")
            qtd = verificar_numero(input("Digite a quantidade: "))

            if qtd == 0:
                exibir("A quantidade deve ser um número valido e maior que zero",Erro())
                return False
            if cofimacao("Deseja adicinar o livro? [S/N]: "):
                nova,status = Livros.get_or_create(titulo = titulo, autor = autor, quantidade = qtd)
                if status:
                    exibir("Livro adicionado",Sucesso())
                    return True
                else:
                    return False
            else:
                exibir("Ação cancelada",Aviso())
                return True
    except:
        return False

def listar_livros():
    try:
        with db.connection_context():
            livros1 = Livros.select()

            if not livros1:
                exibir("Nenhum livro encotrado",Aviso())
                return True
            livros = []

            for l in livros1:
                livros.append(convesao([l,l.titulo,l.autor,l.quantidade]))
            criar_tabelas("Listagem",c1,livros)
            return True
    except:
        return False

def buscar_livro():
    try:
        buscar_return("Buscar")
        return True
    except:
        return False

def atualizar_livro():
    try:
        listar_livros()
        with db.connection_context():
            livros1 = buscar_return("Atualizar")

            if cofimacao("Deseja autualizar esse livro? [S/N] "):
                exibir("Caso não queira altera dados é so não colocar dados",Aviso())
                ntitulo = input("Novo titulo? ")
                nautor = input("Qual o autor? ")
                nqtd = input("Qual a quantidade? ")
                if not ntitulo:
                    ntitulo = livros1.titulo
                if not nautor:
                    nautor = livros1.autor
                if not nqtd:
                    nqtd = livros1.quantidade
                else:
                    nqtd = verificar_numero(nqtd)
                    if nqtd == 0:
                        exibir("Valor não será alterado",Aviso())
                        nqtd = livros1.quantidade
                if cofimacao("Deseja continuar? [S/N] "):
                    livros1.titulo = ntitulo
                    livros1.autor = nautor
                    livros1.quantidade = nqtd
                    livros1.save()
                    exibir("Livro atualizado com sucesso!",Sucesso())
                    return True
                else:
                    exibir("Ação cancelada",Aviso())
                    return True
    except:
        return False

def excluir():
    try:
        listar_livros()
        with db.connection_context():
            livros1 = buscar_return("Excluir")

            if cofimacao("Deseja continuar? [S/N] "):
                livros1.delete_instance()
                exibir("Dados deletados com sucesso!",Sucesso())
                return True
            else:
                exibir("Ação cancelada", Aviso())
                return True
    except:
        return False

def registra_emprestismo():
    try:
        with db.connection_context():
            qtd = verificar_numero(input("Quantos livros desseja? "))
            if qtd is False or qtd <= 0:
                exibir("A quantidade deve ser maior que zero", Aviso())
                return False
            nome = input("Qual seu nome? ")

            for n in range(0,qtd):
                status = False
                listar_livros()
                livro = buscar_return("Buscar Livro")
                id_livro = livro
                hoje = data()
                status1 = "Pendente"
                if cofimacao(f"Deseja continuar com a solicitação do livro {livro.titulo}? [S/N] "):
                    if livro.quantidade <= 0:
                        exibir("Livro indisponível", Aviso())
                        continue
                    empretismo,status = Emprestrimo.get_or_create(nome = nome, id_livro = id_livro, data_emprestimo = hoje, data_devolucao = None, status = status1)
                if qtd == 0:
                    return False
                if status:
                    livro.quantidade -= 1
                    livro.save()
                    exibir("Emeprestimo(s) realizado com sucesso", Sucesso())
                else:
                    exibir("A solicitação foi cancelada",Aviso())
                    return True
                return True
    except:
            return False

def listar_emprestimos():
    try:
        with db.connection_context():
            emprestimos1 = Emprestrimo.select()

            if not emprestimos1:
                exibir("Nenhum emprestimo encotrado", Aviso())
                return True
            emprestimos = []

            for e in emprestimos1:
                emprestimos.append(convesao([e,e.nome, e.id_livro,e.data_emprestimo,e.data_devolucao,e.status]))
            criar_tabelas("Listagem", c2, emprestimos)
            return True
    except:
        return False

def registrar_devolucao():
    try:
        junto = Emprestrimo.select(Emprestrimo, Livros).join(Livros).where(Emprestrimo.status == "Pendente")
        lista = []
        with db.connection_context():
            for e in junto:
                lista.append(convesao([e,e.nome,e.id_livro.titulo,e.data_emprestimo,e.data_devolucao,e.status]))
            criar_tabelas("Devolução",c3,lista,120)
            n = verificar_numero(input("ID: "))
            try:
                j = Emprestrimo.get_by_id(n)
            except Emprestrimo.DoesNotExist:
                exibir("Nenhum empréstimo encontrado", Aviso())
                return False
            if j.status == "Pendente":
                ju = convesao((j,j.nome,j.id_livro.titulo,j.data_emprestimo,j.data_devolucao,j.status))
                criar_tabelas("Devoulução",c3,ju,120)

                if cofimacao("Deseja devolver o livro? [S/N] "):
                    j.data_devolucao = data()
                    j.status = "Devolvido"
                    livro = j.id_livro
                    livro.quantidade += 1
                    j.save()
                    livro.save()
                    exibir("Devolução realizada",Sucesso())
                    return True
            else:
                exibir("O emprestimo já foi devolvido anteroimente",Aviso())
                return False
    except:
        return False