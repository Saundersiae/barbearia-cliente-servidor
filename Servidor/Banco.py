import mysql.connector


# Conectar ao banco de dados
def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="senha",
        database="barbearia"
    )


# Listar clientes cadastrados
def listar_clientes():
    db = conectar()
    cursor = db.cursor()

    try:
        sql = """
            SELECT c.id, c.nome, c.telefone, s.nome, c.data_cadastro
            FROM clientes c
            LEFT JOIN servicos s ON c.servicos_id = s.id
            ORDER BY c.id
        """

        cursor.execute(sql)
        resultado = cursor.fetchall()

        lista = []

        for linha in resultado:
            lista.append([
                linha[0],
                linha[1],
                linha[2],
                linha[3],
                str(linha[4])
            ])

        return lista

    finally:
        cursor.close()
        db.close()


# Cadastrar cliente
def criar_cliente(nome, telefone, servico_id):
    db = conectar()
    cursor = db.cursor()

    try:
        sql = """
            INSERT INTO clientes (nome, telefone, servicos_id)
            VALUES (%s, %s, %s)
        """

        cursor.execute(sql, (nome, telefone, servico_id))
        db.commit()

    finally:
        cursor.close()
        db.close()


# Atualizar cliente
def atualizar_cliente(id_cliente, nome, telefone, servico_id):
    db = conectar()
    cursor = db.cursor()

    try:
        # Verificar se o cliente existe
        cursor.execute(
            "SELECT id FROM clientes WHERE id = %s",
            (id_cliente,)
        )

        cliente = cursor.fetchone()

        if cliente is None:
            return 0

        sql = """
            UPDATE clientes
            SET nome = %s, telefone = %s, servicos_id = %s
            WHERE id = %s
        """

        cursor.execute(
            sql,
            (nome, telefone, servico_id, id_cliente)
        )

        db.commit()

        return 1

    finally:
        cursor.close()
        db.close()


# Excluir cliente
def excluir_cliente(id_cliente):
    db = conectar()
    cursor = db.cursor()

    try:
        sql = "DELETE FROM clientes WHERE id = %s"

        cursor.execute(sql, (id_cliente,))
        db.commit()

        return cursor.rowcount

    finally:
        cursor.close()
        db.close()
