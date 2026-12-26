from abc import ABC, abstractmethod
from rich import print

class Mensagem(ABC):

    @abstractmethod
    def exibir(self,msg):
        pass

class Erro(Mensagem):
    def exibir(self,msg):
        return f"[red][ERRO] {msg}.[/]"

class Aviso(Mensagem):
    def exibir(self,msg):
        return f"[yellow][AVISO] {msg}.[/]"

class Sucesso(Mensagem):
    def exibir(self,msg):
        return f"[green][SUCESSO] {msg}.[/]"

def exibir(msg,tipo):
    try:
        print(tipo.exibir(msg))
    except:
        print("´[red][ERRO] Não foi posivel exibir a mensagem.")
