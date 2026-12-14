import socket
import json
import Banco


# Enviar resposta para o cliente
def enviar(conn, mensagem):
    texto = json.dumps(mensagem) + "\n"
    conn.sendall(texto.encode("utf-8"))


# Processar os pedidos recebidos
def processar_pedido(pedido):

    if not isinstance(pedido, dict):
        return {
            "status": "erro",
            "mensagem": "Pedido inválido."
        }

    acao = pedido.get("acao")

    try:

        if acao == "listar":

            lista = Banco.listar_clientes()

            return {
                "status": "ok",
                "dados": lista
            }

        elif acao == "criar":

            dados = pedido.get("dados", {})

            if not isinstance(dados, dict):
                return {
                    "status": "erro",
                    "mensagem": "Dados inválidos."
                }

            nome = dados.get("nome", "").strip()
            telefone = dados.get("telefone", "").strip()
            servico = dados.get("servico")

            if not nome or not telefone or servico is None:
                return {
                    "status": "erro",
                    "mensagem": "Preencha nome, telefone e serviço."
                }

            Banco.criar_cliente(nome, telefone, servico)

            return {
                "status": "ok",
                "mensagem": "Cliente cadastrado com sucesso!"
            }

        elif acao == "atualizar":

            id_cliente = pedido.get("id")
            dados = pedido.get("dados", {})

            if not isinstance(dados, dict):
                return {
                    "status": "erro",
                    "mensagem": "Dados inválidos."
                }

            nome = dados.get("nome", "").strip()
            telefone = dados.get("telefone", "").strip()
            servico = dados.get("servico")

            if not id_cliente or not nome or not telefone or servico is None:
                return {
                    "status": "erro",
                    "mensagem": "Preencha todos os campos para atualizar."
                }

            linhas = Banco.atualizar_cliente(
                id_cliente, nome, telefone, servico
            )

            if linhas == 0:
                return {
                    "status": "erro",
                    "mensagem": f"Cliente {id_cliente} não encontrado."
                }

            return {
                "status": "ok",
                "mensagem": "Cliente atualizado com sucesso!"
            }

        elif acao == "excluir":

            id_cliente = pedido.get("id")

            if not id_cliente:
                return {
                    "status": "erro",
                    "mensagem": "Informe o ID do cliente."
                }

            linhas = Banco.excluir_cliente(id_cliente)

            if linhas == 0:
                return {
                    "status": "erro",
                    "mensagem": f"Cliente {id_cliente} não encontrado."
                }

            return {
                "status": "ok",
                "mensagem": "Cliente excluído com sucesso!"
            }

        else:

            return {
                "status": "erro",
                "mensagem": "Ação inválida."
            }

    except Exception as erro:

        return {
            "status": "erro",
            "mensagem": f"Erro no servidor: {str(erro)}"
        }


# Criar servidor
servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

servidor.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

servidor.bind(("0.0.0.0", 5000))

servidor.listen(5)

print("=== SERVIDOR DA BARBEARIA INICIADO ===")
print("Aguardando conexão na porta 5000...")


# Aguardar conexões dos clientes
while True:

    conn, endereco = servidor.accept()

    print(f"\nCliente conectado: {endereco}")

    leitor = conn.makefile("r", encoding="utf-8")

    try:

        while True:

            linha = leitor.readline()

            if not linha:
                break

            try:

                pedido = json.loads(linha)

                print("Pedido recebido:", pedido)

                if isinstance(pedido, dict) and pedido.get("acao") == "sair":

                    enviar(conn, {
                        "status": "ok",
                        "mensagem": "Conexão encerrada."
                    })

                    break

                resposta = processar_pedido(pedido)

                enviar(conn, resposta)

            except json.JSONDecodeError:

                enviar(conn, {
                    "status": "erro",
                    "mensagem": "Formato JSON inválido."
                })

    except OSError as erro:

        print("Erro na conexão:", erro)

    finally:

        leitor.close()
        conn.close()

        print(f"Cliente desconectado: {endereco}")
