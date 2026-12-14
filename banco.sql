
CREATE DATABASE IF NOT EXISTS barbearia;

USE barbearia;

-- Tabela de serviços
CREATE TABLE IF NOT EXISTS servicos (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL
);

-- Serviços oferecidos pela barbearia
INSERT IGNORE INTO servicos (id, nome) VALUES
(1, 'Corte Masculino'),
(2, 'Barba'),
(3, 'Corte e Barba'),
(4, 'Sobrancelha');

-- Tabela de clientes
CREATE TABLE IF NOT EXISTS clientes (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    telefone VARCHAR(20) NOT NULL,
    servicos_id INT,
    data_cadastro DATETIME DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (servicos_id) REFERENCES servicos(id)
) AUTO_INCREMENT = 100;
