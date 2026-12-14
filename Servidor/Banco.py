import mysql.connector


def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="senha123",
        database="barbearia"
    )


def listar_clientes():
    db = conectar()
    cursor = db.cursor()
    sql = """
        SELECT c.id, c.nome, c.telefone, s.nome, c.data_cadastro
        FROM clientes c
        LEFT JOIN servicos s ON c.servicos_id = s.id
        ORDER BY c.id
    """
    cursor.execute(sql)
    resultado = cursor.fetchall()
    cursor.close()
    db.close()

    lista = []
    for linha in resultado:
        lista.append([linha[0], linha[1], linha[2], linha[3], str(linha[4])])
    return lista


def criar_cliente(nome, telefone, servico_id):
    db = conectar()
    cursor = db.cursor()
    sql = "INSERT INTO clientes (nome, telefone, servicos_id) VALUES (%s, %s, %s)"
    cursor.execute(sql, (nome, telefone, servico_id))
    db.commit()
    cursor.close()
    db.close()


def atualizar_cliente(id_cliente, nome, telefone, servico_id):
    db = conectar()
    cursor = db.cursor()
    sql = "UPDATE clientes SET nome = %s, telefone = %s, servicos_id = %s WHERE id = %s"
    cursor.execute(sql, (nome, telefone, servico_id, id_cliente))
    db.commit()
    linhas_afetadas = cursor.rowcount
    cursor.close()
    db.close()
    return linhas_afetadas


def excluir_cliente(id_cliente):
    db = conectar()
    cursor = db.cursor()
    sql = "DELETE FROM clientes WHERE id = %s"
    cursor.execute(sql, (id_cliente,))
    db.commit()
    linhas_afetadas = cursor.rowcount
    cursor.close()
    db.close()
    return linhas_afetadas
