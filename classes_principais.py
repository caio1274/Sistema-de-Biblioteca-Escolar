import peewee

db = peewee.SqliteDatabase("biblioteca")

class Livros(peewee.Model):
    titulo = peewee.CharField(40)
    autor = peewee.CharField(40)
    quantidade = peewee.IntegerField()

    class Meta:
        database = db

class Emprestrimo(peewee.Model):
    nome = peewee.CharField(40)
    id_livro = peewee.ForeignKeyField(Livros,backref ='empretismos', on_delete = 'RESTRICT')
    data_emprestimo = peewee.DateField()
    data_devolucao = peewee.DateField(null = True)
    status = peewee.CharField(10)

    class Meta:
        database = db
