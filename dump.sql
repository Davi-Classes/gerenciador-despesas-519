CREATE DATABASE gerenciador_financeiro;

USE gerenciador_financeiro;

CREATE TABLE despesas (
	id INTEGER PRIMARY KEY AUTO_INCREMENT,
    nome VARCHAR(100) NOT NULL,
    valor DECIMAL(10, 2) NOT NULL,
    descricao VARCHAR(1000),
    data_pagamento DATE NOT NULL,
    data_criacao DATETIME NOT NULL DEFAULT NOW()
);