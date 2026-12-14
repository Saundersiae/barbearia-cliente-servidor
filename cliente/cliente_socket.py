import socket
import json


class ClienteSocket:

    def __init__(self, host, porta=5000):
        self.host = host
        self.porta = porta
        self.socket = None
        self.leitor = None

    # Conectar ao servidor
    def conectar(self):

        try:
            self.fechar()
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

    # Enviar pedido e receber resposta
    def enviar_pedido(self, pedido):

        if self.socket is None or self.leitor is None:
            raise ConnectionError(
                "Cliente não está conectado ao servidor."
            )

        try:

            # Transformar o pedido em JSON
            mensagem = json.dumps(pedido) + "\n"

            # Enviar mensagem ao servidor
            self.socket.sendall(
                mensagem.encode("utf-8")
            )

            # Receber resposta do servidor
            resposta = self.leitor.readline()

            if not resposta:
                self.fechar()

                raise ConnectionError(
                    "O servidor encerrou a conexão."
                )

            # Converter resposta JSON para dicionário
            return json.loads(resposta)

        except (OSError, json.JSONDecodeError) as erro:

            self.fechar()

            raise ConnectionError(
                f"Erro na comunicação com o servidor: {erro}"
            )
    # Fechar a conexão
    def fechar(self):

        if self.leitor is not None:

            try:
                self.leitor.close()
            except OSError:
                pass
            self.leitor = None

        if self.socket is not None:

            try:
                self.socket.close()
            except OSError:
                pass
            self.socket = None
     
