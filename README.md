# Sistema de Gerenciamento de Barbearia
## Arquitetura Cliente-Servidor com Python e Sockets

## Integrantes do grupo

- Sofia Ferreira dos Santos
- Iasmin Felix Monteiro
- Aminny Ribeiro de Castro
- Pedro Fernando Rosendo Benevides

---

## Sobre o projeto

Sistema de gerenciamento de clientes de uma barbearia, desenvolvido em Python utilizando a arquitetura cliente-servidor.

O cliente possui uma interface gráfica desenvolvida com CustomTkinter, permitindo cadastrar, listar, alterar e excluir clientes.

A comunicação entre cliente e servidor é realizada por meio de Sockets TCP, utilizando mensagens no formato JSON. O servidor recebe as solicitações, processa as operações e realiza a comunicação com o banco de dados MySQL, onde as informações são armazenadas.

## Objetivo

Desenvolver um sistema cliente-servidor utilizando Python e Sockets TCP, integrando uma interface gráfica ao banco de dados MySQL para realizar operações CRUD.

## Tecnologias utilizadas

- Python
- CustomTkinter
- Socket TCP
- JSON
- MySQL
- MySQL Connector
- Git e GitHub

## Funcionalidades

- Cadastrar clientes: permite registrar novos clientes, informando nome, telefone e serviço desejado.
- Listar clientes: apresenta os clientes cadastrados em uma tabela.
- Alterar clientes: permite modificar as informações de um cliente selecionado.
- Excluir clientes: permite remover clientes cadastrados, mediante confirmação.
- Selecionar serviços: disponibiliza opções de serviços oferecidos pela barbearia.

## Arquitetura do sistema

O projeto utiliza a arquitetura cliente-servidor, dividida em duas partes:

### Cliente

Responsável pela interface gráfica e pela interação com o usuário. Envia as solicitações ao servidor utilizando Sockets TCP e recebe as respostas no formato JSON.

### Servidor

Responsável por receber e processar as solicitações enviadas pelo cliente, executar as operações do CRUD e acessar o banco de dados MySQL.

### Banco de dados

Responsável por armazenar as informações dos clientes e os serviços cadastrados.

## Comunicação

A comunicação entre cliente e servidor utiliza o protocolo TCP, com mensagens no formato JSON.

As solicitações são enviadas por meio de ações que representam as operações do CRUD:

- `criar`
- `listar`
- `atualizar`
- `excluir`

O servidor processa cada solicitação e retorna uma resposta informando o resultado da operação.

## Banco de dados

O sistema utiliza o MySQL para armazenar os dados.

As principais tabelas utilizadas são:

- **clientes:** armazena as informações dos clientes.
- **servicos:** armazena os serviços disponíveis na barbearia.

## Organização do projeto

O projeto está organizado em arquivos responsáveis pelas diferentes funcionalidades do sistema:

- `interface.py`: interface gráfica do cliente.
- `cliente_socket.py`: comunicação entre cliente e servidor.
- `servidor.py`: processamento das solicitações recebidas.
- `Banco.py`: conexão e operações com o banco de dados MySQL.

## Objetivo final

O projeto tem como finalidade aplicar na prática os conhecimentos de programação em Python, comunicação em rede utilizando Sockets TCP, manipulação de dados em JSON e integração com banco de dados MySQL, desenvolvendo um sistema funcional de gerenciamento de clientes para uma barbearia.
