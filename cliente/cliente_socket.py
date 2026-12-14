
import socket
import json


class ClienteSocket:

    def __init__(self, host, porta=5000):
        self.host = host
        self.porta = porta
        self.socket = None
        self.leitor = None

    def conectar(self):
        try:
            self.socket = socket.socket(
                socket.AF_INET,
                socket.SOCK_STREAM
            )

            self.socket.connect((self.host, self.porta))

            self.leitor = self.socket.makefile(
                "r",
                encoding="utf-8"
            )

            print("Conectado ao servidor!")

        except OSError as erro:
            self.fechar()
            raise ConnectionError(
                f"Não foi possível conectar ao servidor: {erro}"
            )

    def enviar_pedido(self, pedido):
        if self.socket is None or self.leitor is None:
            raise ConnectionError("Cliente não está conectado.")

        mensagem = json.dumps(pedido) + "\n"

        self.socket.sendall(mensagem.encode("utf-8"))

        resposta = self.leitor.readline()

        if not resposta:
            self.fechar()
            raise ConnectionError("Servidor encerrou a conexão.")

        return json.loads(resposta)

    def fechar(self):
        if self.leitor:
            self.leitor.close()
            self.leitor = None

        if self.socket:
            self.socket.close()
            self.socket = None