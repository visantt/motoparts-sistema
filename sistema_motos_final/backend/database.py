# -*- coding: utf-8 -*-
import sqlite3
import os

DB_PATH = os.path.join(os.path.dirname(__file__), 'motoparts.db')

def conectar():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def inicializar_banco():
    conn = conectar()
    c = conn.cursor()

    # Produtos
    c.execute('''CREATE TABLE IF NOT EXISTS produtos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        codigo TEXT DEFAULT '',
        codigo_barras TEXT DEFAULT '',
        descricao TEXT NOT NULL,
        grupo TEXT DEFAULT '',
        unidade TEXT DEFAULT 'UN',
        preco REAL DEFAULT 0,
        custo REAL DEFAULT 0,
        quantidade INTEGER DEFAULT 0,
        ultima_compra TEXT DEFAULT '',
        ultima_venda TEXT DEFAULT ''
    )''')

    # Mecanicos
    c.execute('''CREATE TABLE IF NOT EXISTS mecanicos (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        especialidade TEXT DEFAULT ''
    )''')

    # Vendas
    c.execute('''CREATE TABLE IF NOT EXISTS vendas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        mecanico_id INTEGER,
        pagamento TEXT DEFAULT 'dinheiro',
        desconto REAL DEFAULT 0,
        total REAL DEFAULT 0,
        anotacoes TEXT DEFAULT '',
        data TEXT DEFAULT (datetime('now','localtime'))
    )''')

    # Itens de venda
    c.execute('''CREATE TABLE IF NOT EXISTS itens_venda (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        venda_id INTEGER,
        produto_id INTEGER,
        descricao TEXT,
        quantidade INTEGER,
        preco_unit REAL,
        total REAL,
        FOREIGN KEY(venda_id) REFERENCES vendas(id)
    )''')

    # Notas fiscais de entrada
    c.execute('''CREATE TABLE IF NOT EXISTS notas_fiscais (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        numero TEXT,
        fornecedor TEXT,
        data TEXT,
        total REAL DEFAULT 0,
        qtd_itens INTEGER DEFAULT 0
    )''')

    # Itens das notas fiscais
    c.execute('''CREATE TABLE IF NOT EXISTS itens_nota (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nota_id INTEGER,
        produto_id INTEGER,
        quantidade INTEGER,
        custo REAL,
        total REAL,
        FOREIGN KEY(nota_id) REFERENCES notas_fiscais(id)
    )''')

    conn.commit()
    conn.close()
    print("Banco de dados inicializado com sucesso!")

if __name__ == '__main__':
    inicializar_banco()
