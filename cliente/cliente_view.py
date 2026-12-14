import customtkinter as ctk
from tkinter import messagebox, ttk
from cliente_socket import ClienteSocket


class ClienteView(ctk.CTk):

    def __init__(self):

        super().__init__()

        self.title("Gerenciamento da Barbearia")
        self.geometry("950x800")

        ctk.set_appearance_mode("dark")

        self.cliente = None

        self.criar_tela()

        self.protocol(
            "WM_DELETE_WINDOW",
            self.fechar_conexao
        )

    # Criar interface
    def criar_tela(self):

        titulo = ctk.CTkLabel(
            self,
            text="GERENCIAMENTO DA BARBEARIA",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=15)

        # Área de conexão
        conexao = ctk.CTkFrame(self)
        conexao.pack(pady=10)

        self.ip = ctk.CTkEntry(
            conexao,
            placeholder_text="IP do servidor",
            width=200
        )
        self.ip.insert(0, "127.0.0.1")
        self.ip.grid(row=0, column=0, padx=5, pady=10)

        self.porta = ctk.CTkEntry(
            conexao,
            placeholder_text="Porta",
            width=100
        )
        self.porta.insert(0, "5000")
        self.porta.grid(row=0, column=1, padx=5)

        ctk.CTkButton(
            conexao,
            text="Conectar",
            command=self.conectar
        ).grid(row=0, column=2, padx=5)

        self.status = ctk.CTkLabel(
            self,
            text="Status: Desconectado"
        )
        self.status.pack(pady=5)

        # Campos do cliente
        formulario = ctk.CTkFrame(self)
        formulario.pack(pady=10)

        self.nome = ctk.CTkEntry(
            formulario,
            placeholder_text="Nome do cliente",
            width=350
        )
        self.nome.pack(pady=8)

        self.telefone = ctk.CTkEntry(
            formulario,
            placeholder_text="Telefone do cliente",
            width=350
        )
        self.telefone.pack(pady=8)

        self.servico = ctk.CTkComboBox(
            formulario,
            values=[
                "1 - Corte Masculino",
                "2 - Barba",
                "3 - Corte e Barba",
                "4 - Sobrancelha"
            ],
            width=350
        )
        self.servico.set("1 - Corte Masculino")
        self.servico.pack(pady=8)

        # Botões do CRUD
        botoes = ctk.CTkFrame(self)
        botoes.pack(pady=10)

        ctk.CTkButton(
            botoes,
            text="Cadastrar",
            command=self.cadastrar
        ).grid(row=0, column=0, padx=5, pady=5)

        ctk.CTkButton(
            botoes,
            text="Listar",
            command=self.listar_clientes
        ).grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkButton(
            botoes,
            text="Atualizar",
            command=self.alterar
        ).grid(row=0, column=2, padx=5, pady=5)

        ctk.CTkButton(
            botoes,
            text="Excluir",
            command=self.excluir
        ).grid(row=0, column=3, padx=5, pady=5)

        # Tabela de clientes
        tabela_frame = ctk.CTkFrame(self)
        tabela_frame.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=10
        )

        self.tabela = ttk.Treeview(
            tabela_frame,
            columns=(
                "id",
                "nome",
                "telefone",
                "servico",
                "data"
            ),
            show="headings"
        )

        self.tabela.heading("id", text="ID")
        self.tabela.heading("nome", text="Nome")
        self.tabela.heading("telefone", text="Telefone")
        self.tabela.heading("servico", text="Serviço")
        self.tabela.heading("data", text="Data de cadastro")

        self.tabela.column("id", width=50, anchor="center")
        self.tabela.column("nome", width=180)
        self.tabela.column("telefone", width=130)
        self.tabela.column("servico", width=180)
        self.tabela.column("data", width=180)

        self.tabela.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

        self.tabela.bind(
            "<<TreeviewSelect>>",
            self.selecionar_cliente
        )

        # Área de mensagens
        ctk.CTkLabel(
            self,
            text="Mensagens do sistema",
            font=("Arial", 14, "bold")
        ).pack(pady=5)

        self.mensagens = ctk.CTkTextbox(
            self,
            height=80,
            width=850
        )
        self.mensagens.pack(padx=20, pady=5)

    # Mostrar mensagens na interface
    def mostrar_mensagem(self, mensagem):

        self.mensagens.insert(
            "end",
            mensagem + "\n"
        )

        self.mensagens.see("end")

    # Conectar ao servidor
    def conectar(self):

        try:

            host = self.ip.get().strip()
            porta = int(self.porta.get())

            if not host:
                raise ValueError("Informe o IP do servidor.")

            if not 1 <= porta <= 65535:
                raise ValueError("Porta inválida.")

            if self.cliente:
                self.cliente.fechar()

            self.cliente = ClienteSocket(host, porta)

            self.cliente.conectar()

            self.status.configure(
                text="Status: Conectado"
            )

            self.mostrar_mensagem(
                "Conexão realizada com sucesso!"
            )

            messagebox.showinfo(
                "Conexão",
                "Conectado ao servidor!"
            )

            self.listar_clientes()

        except Exception as erro:

            if self.cliente:
                self.cliente.fechar()

            self.cliente = None

            self.status.configure(
                text="Status: Desconectado"
            )

            self.mostrar_mensagem(
                f"Erro de conexão: {erro}"
            )

            messagebox.showerror(
                "Erro de conexão",
                str(erro)
            )

    # Enviar pedido ao servidor
    def enviar(self, pedido):

        if not self.cliente:
            raise ConnectionError(
                "Conecte-se ao servidor primeiro."
            )

        try:

            return self.cliente.enviar_pedido(pedido)

        except Exception:

            self.cliente.fechar()
            self.cliente = None

            self.status.configure(
                text="Status: Desconectado"
            )

            raise

    # Obter ID do serviço selecionado
    def obter_servico(self):

        try:
            servico = int(
                self.servico.get().split(" - ")[0]
            )

            if servico not in [1, 2, 3, 4]:
                raise ValueError

            return servico

        except ValueError:
            raise ValueError("Selecione um serviço válido.")

    # Cadastrar cliente
    def cadastrar(self):

        nome = self.nome.get().strip()
        telefone = self.telefone.get().strip()

        if not nome or not telefone:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return

        try:

            servico = self.obter_servico()

            pedido = {
                "acao": "criar",
                "dados": {
                    "nome": nome,
                    "telefone": telefone,
                    "servico": servico
                }
            }

            resposta = self.enviar(pedido)

            self.mostrar_mensagem(
                resposta.get("mensagem", "Resposta recebida.")
            )

            if resposta["status"] == "ok":

                messagebox.showinfo(
                    "Sucesso",
                    resposta["mensagem"]
                )

                self.limpar()
                self.listar_clientes()

            else:

                messagebox.showwarning(
                    "Atenção",
                    resposta["mensagem"]
                )

        except Exception as erro:

            self.mostrar_mensagem(str(erro))

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    # Listar clientes
    def listar_clientes(self):

        try:

            resposta = self.enviar({
                "acao": "listar"
            })

            if resposta["status"] == "ok":

                for item in self.tabela.get_children():
                    self.tabela.delete(item)

                for cliente in resposta["dados"]:

                    self.tabela.insert(
                        "",
                        "end",
                        values=cliente[:5]
                    )

                self.mostrar_mensagem(
                    "Lista de clientes atualizada."
                )

            else:

                self.mostrar_mensagem(
                    resposta["mensagem"]
                )

                messagebox.showwarning(
                    "Atenção",
                    resposta["mensagem"]
                )

        except Exception as erro:

            self.mostrar_mensagem(str(erro))

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    # Selecionar cliente na tabela
    def selecionar_cliente(self, evento):

        selecionado = self.tabela.selection()

        if not selecionado:
            return

        valores = self.tabela.item(
            selecionado[0],
            "values"
        )

        self.nome.delete(0, "end")
        self.nome.insert(0, valores[1])

        self.telefone.delete(0, "end")
        self.telefone.insert(0, valores[2])

        servicos = {
            "Corte Masculino": "1 - Corte Masculino",
            "Barba": "2 - Barba",
            "Corte e Barba": "3 - Corte e Barba",
            "Sobrancelha": "4 - Sobrancelha"
        }

        self.servico.set(
            servicos.get(
                valores[3],
                "1 - Corte Masculino"
            )
        )

    # Alterar cliente
    def alterar(self):

        selecionado = self.tabela.selection()

        if not selecionado:
            messagebox.showwarning(
                "Atenção",
                "Selecione um cliente na tabela."
            )
            return

        valores = self.tabela.item(
            selecionado[0],
            "values"
        )

        id_cliente = int(valores[0])

        nome = self.nome.get().strip()
        telefone = self.telefone.get().strip()

        if not nome or not telefone:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return

        try:

            servico = self.obter_servico()

            pedido = {
                "acao": "atualizar",
                "id": id_cliente,
                "dados": {
                    "nome": nome,
                    "telefone": telefone,
                    "servico": servico
                }
            }

            resposta = self.enviar(pedido)

            self.mostrar_mensagem(
                resposta.get("mensagem", "Resposta recebida.")
            )

            if resposta["status"] == "ok":

                messagebox.showinfo(
                    "Sucesso",
                    resposta["mensagem"]
                )

                self.limpar()
                self.listar_clientes()

            else:

                messagebox.showwarning(
                    "Atenção",
                    resposta["mensagem"]
                )

        except Exception as erro:

            self.mostrar_mensagem(str(erro))

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    # Excluir cliente
    def excluir(self):

        selecionado = self.tabela.selection()

        if not selecionado:
            messagebox.showwarning(
                "Atenção",
                "Selecione um cliente na tabela."
            )
            return

        valores = self.tabela.item(
            selecionado[0],
            "values"
        )

        id_cliente = int(valores[0])

        confirmar = messagebox.askyesno(
            "Confirmar exclusão",
            f"Deseja excluir o cliente {valores[1]}?"
        )

        if not confirmar:
            return

        try:

            resposta = self.enviar({
                "acao": "excluir",
                "id": id_cliente
            })

            self.mostrar_mensagem(
                resposta.get("mensagem", "Resposta recebida.")
            )

            if resposta["status"] == "ok":

                messagebox.showinfo(
                    "Sucesso",
                    resposta["mensagem"]
                )

                self.limpar()
                self.listar_clientes()

            else:

                messagebox.showwarning(
                    "Atenção",
                    resposta["mensagem"]
                )

        except Exception as erro:

            self.mostrar_mensagem(str(erro))

            messagebox.showerror(
                "Erro",
                str(erro)
            )

    # Limpar campos
    def limpar(self):

        self.nome.delete(0, "end")
        self.telefone.delete(0, "end")

        self.servico.set(
            "1 - Corte Masculino"
        )

        for item in self.tabela.selection():
            self.tabela.selection_remove(item)

    # Fechar conexão
    def fechar_conexao(self):

        if self.cliente:
            self.cliente.fechar()

        self.destroy()


if __name__ == "__main__":

    app = ClienteView()
    app.mainloop()
