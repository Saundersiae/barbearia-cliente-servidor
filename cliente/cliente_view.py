
import customtkinter as ctk
from tkinter import messagebox, ttk
from cliente_socket import ClienteSocket


class ClienteView(ctk.CTk):

    def __init__(self):
        super().__init__()

        # Conexão com o servidor
        self.cliente = ClienteSocket("127.0.0.1", 5000)

        self.title("Gerenciamento da Barbearia")
        self.geometry("900x850")

        ctk.set_appearance_mode("dark")

        # Conecta ao servidor
        try:
            self.cliente.conectar()
        except ConnectionError as erro:
            messagebox.showerror("Erro de conexão", str(erro))
            self.destroy()
            return

        self.criar_tela()
        self.listar_clientes()

        # Fecha a conexão ao fechar a janela
        self.protocol("WM_DELETE_WINDOW", self.fechar_conexao)

    def criar_tela(self):

        # Título
        titulo = ctk.CTkLabel(
            self,
            text="GERENCIAMENTO DA BARBEARIA",
            font=("Arial", 24, "bold")
        )
        titulo.pack(pady=20)

        # Campo nome
        self.nome = ctk.CTkEntry(
            self,
            placeholder_text="Nome do cliente",
            width=350
        )
        self.nome.pack(pady=10)

        # Campo telefone
        self.telefone = ctk.CTkEntry(
            self,
            placeholder_text="Telefone do cliente",
            width=350
        )
        self.telefone.pack(pady=10)

        # Seleção de serviço
        self.servico = ctk.CTkComboBox(
            self,
            values=[
                "1 - Corte Masculino",
                "2 - Barba",
                "3 - Corte e Barba",
                "4 - Sobrancelha"
            ],
            width=350
        )
        self.servico.set("1 - Corte Masculino")
        self.servico.pack(pady=10)

        # Botões
        botoes = ctk.CTkFrame(self)
        botoes.pack(pady=15)

        ctk.CTkButton(
            botoes,
            text="Cadastrar",
            command=self.cadastrar
        ).grid(row=0, column=0, padx=5, pady=5)

        ctk.CTkButton(
            botoes,
            text="Alterar",
            command=self.alterar
        ).grid(row=0, column=1, padx=5, pady=5)

        ctk.CTkButton(
            botoes,
            text="Excluir",
            command=self.excluir
        ).grid(row=0, column=2, padx=5, pady=5)

        ctk.CTkButton(
            botoes,
            text="Atualizar lista",
            command=self.listar_clientes
        ).grid(row=0, column=3, padx=5, pady=5)

        # Tabela de clientes
        self.tabela = ttk.Treeview(
            self,
            columns=("id", "nome", "telefone", "servico", "data"),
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
        self.tabela.column("data", width=150)

        self.tabela.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        # Preenche os campos ao selecionar um cliente
        self.tabela.bind(
            "<<TreeviewSelect>>",
            self.selecionar_cliente
        )

    def cadastrar(self):

        nome = self.nome.get().strip()
        telefone = self.telefone.get().strip()
        servico = self.servico.get().split(" - ")[0]

        if not nome or not telefone or not servico:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return

        try:
            pedido = {
                "acao": "criar",
                "dados": {
                    "nome": nome,
                    "telefone": telefone,
                    "servico": int(servico)
                }
            }

            resposta = self.cliente.enviar_pedido(pedido)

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
            messagebox.showerror("Erro", str(erro))

    def listar_clientes(self):

        try:
            resposta = self.cliente.enviar_pedido({
                "acao": "listar"
            })

            if resposta["status"] == "ok":

                # Limpa a tabela antes de atualizar
                for item in self.tabela.get_children():
                    self.tabela.delete(item)

                # Insere os clientes na tabela
                for cliente in resposta["dados"]:
                    self.tabela.insert(
                        "",
                        "end",
                        values=cliente[:5]
                    )

            else:
                messagebox.showwarning(
                    "Atenção",
                    resposta["mensagem"]
                )

        except Exception as erro:
            messagebox.showerror("Erro", str(erro))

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

        # Localiza o serviço pelo nome exibido na tabela
        servicos = {
            "Corte Masculino": "1 - Corte Masculino",
            "Barba": "2 - Barba",
            "Corte e Barba": "3 - Corte e Barba",
            "Sobrancelha": "4 - Sobrancelha"
        }

        self.servico.set(
            servicos.get(valores[3], "")
        )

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
        servico = self.servico.get().split(" - ")[0]

        if not nome or not telefone or not servico:
            messagebox.showwarning(
                "Atenção",
                "Preencha todos os campos."
            )
            return

        try:
            pedido = {
                "acao": "atualizar",
                "id": id_cliente,
                "dados": {
                    "nome": nome,
                    "telefone": telefone,
                    "servico": int(servico)
                }
            }

            resposta = self.cliente.enviar_pedido(pedido)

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
            messagebox.showerror("Erro", str(erro))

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
            f"Deseja realmente excluir o cliente {valores[1]}?"
        )

        if not confirmar:
            return

        try:
            pedido = {
                "acao": "excluir",
                "id": id_cliente
            }

            resposta = self.cliente.enviar_pedido(pedido)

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
            messagebox.showerror("Erro", str(erro))

    def limpar(self):

        self.nome.delete(0, "end")
        self.telefone.delete(0, "end")
        self.servico.set("1 - Corte Masculino")

        # Remove a seleção da tabela
        for item in self.tabela.selection():
            self.tabela.selection_remove(item)

    def fechar_conexao(self):

        self.cliente.fechar()
        self.destroy()


if __name__ == "__main__":
    app = ClienteView()
    app.mainloop()
