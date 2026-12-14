import socket
import json
import Banco

def enviar(conn, mensagem):
    texto = json.dumps(mensagem) + "\n"
    conn.sendall(texto.encode("utf-8"))


def processar_pedido(pedido):
    acao = pedido.get("acao")

    try:
        if acao == "listar":
            lista = Banco.listar_clientes()
            return {"status": "ok", "dados": lista}

        elif acao == "criar":
            dados = pedido.get("dados", {})
            nome = dados.get("nome", "").strip()
            telefone = dados.get("telefone", "").strip()
            servico = dados.get("servico")

            if not nome or not telefone or not servico:
                return {"status": "erro", "mensagem": "Preencha nome, telefone e serviço."}

            Banco.criar_cliente(nome, telefone, servico)
            return {"status": "ok", "mensagem": "Cliente cadastrado com sucesso!"}

        elif acao == "atualizar":
            id_cliente = pedido.get("id")
            dados = pedido.get("dados", {})
            nome = dados.get("nome", "").strip()
            telefone = dados.get("telefone", "").strip()
            servico = dados.get("servico")

            if not nome or not telefone or not servico:
                return {"status": "erro", "mensagem": "Preencha todos os campos para atualizar."}

            linhas = Banco.atualizar_cliente(id_cliente, nome, telefone, servico)
            if linhas == 0:
                return {"status": "erro", "mensagem": f"Cliente {id_cliente} não encontrado."}
            return {"status": "ok", "mensagem": "Cliente atualizado com sucesso!"}

        elif acao == "excluir":
            id_cliente = pedido.get("id")
            linhas = Banco.excluir_cliente(id_cliente)
            if linhas == 0:
                return {"status": "erro", "mensagem": f"Cliente {id_cliente} não encontrado."}
            return {"status": "ok", "mensagem": "Cliente excluído com sucesso!"}

        else:
            return {"status": "erro", "mensagem": "Ação inválida."}

    except Exception as erro:
        return {"status": "erro", "mensagem": f"Erro no servidor: {str(erro)}"}

servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
servidor.bind(("0.0.0.0", 5000))
servidor.listen(1)

print("=== SERVIDOR DA BARBEARIA INICIADO ===")
print("escutando na porta 5000... aguardando conexão do cliente")

while True:
    conn, endereco = servidor.accept()
    print(f"\n[+] Cliente conectado: {endereco}")
    leitor = conn.makefile("r", encoding="utf-8")

    while True:
        try:
            linha = leitor.readline()
            if not linha:  
                break

            pedido = json.loads(linha)
            print("Pedido recebido:", pedido)

            if pedido.get("acao") == "sair":
                break

            resposta = processar_pedido(pedido)
            enviar(conn, resposta)

        except json.JSONDecodeError:
            enviar(conn, {"status": "erro", "mensagem": "Formato JSON inválido."})
        except Exception as erro:
            print("Erro na conexão:", erro)
            break

    print(f"[-] Cliente {endereco} desconectado.")
    conn.close()
