# -*- coding: utf-8 -*-
from flask import Flask, request, jsonify
from flask_cors import CORS
from database import conectar, inicializar_banco
from datetime import datetime

app = Flask(__name__)
CORS(app)

# ─── PRODUTOS ────────────────────────────────────────────────────────────────

@app.route('/produtos', methods=['GET'])
def listar_produtos():
    conn = conectar()
    rows = conn.execute("SELECT * FROM produtos ORDER BY descricao").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/produtos', methods=['POST'])
def criar_produto():
    d = request.json
    conn = conectar()
    conn.execute(
        "INSERT INTO produtos (codigo, codigo_barras, descricao, grupo, unidade, preco, custo, quantidade) VALUES (?,?,?,?,?,?,?,?)",
        (d.get('codigo',''), d.get('codigo_barras',''), d['descricao'], d.get('grupo',''), d.get('unidade','UN'), d.get('preco',0), d.get('custo',0), d.get('quantidade',0))
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"}), 201

@app.route('/produtos/<int:id>', methods=['PUT'])
def atualizar_produto(id):
    d = request.json
    conn = conectar()
    conn.execute(
        "UPDATE produtos SET codigo=?, codigo_barras=?, descricao=?, grupo=?, unidade=?, preco=?, custo=?, quantidade=? WHERE id=?",
        (d.get('codigo',''), d.get('codigo_barras',''), d['descricao'], d.get('grupo',''), d.get('unidade','UN'), d.get('preco',0), d.get('custo',0), d.get('quantidade',0), id)
    )
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

@app.route('/produtos/<int:id>', methods=['DELETE'])
def excluir_produto(id):
    conn = conectar()
    conn.execute("DELETE FROM produtos WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

# ─── MECÂNICOS ────────────────────────────────────────────────────────────────

@app.route('/mecanicos', methods=['GET'])
def listar_mecanicos():
    conn = conectar()
    rows = conn.execute("SELECT * FROM mecanicos ORDER BY nome").fetchall()
    conn.close()
    return jsonify([dict(r) for r in rows])

@app.route('/mecanicos', methods=['POST'])
def criar_mecanico():
    d = request.json
    conn = conectar()
    conn.execute("INSERT INTO mecanicos (nome, especialidade) VALUES (?,?)", (d['nome'], d.get('especialidade','')))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"}), 201

@app.route('/mecanicos/<int:id>', methods=['DELETE'])
def excluir_mecanico(id):
    conn = conectar()
    conn.execute("DELETE FROM mecanicos WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return jsonify({"status": "ok"})

# ─── VENDAS ───────────────────────────────────────────────────────────────────

@app.route('/vendas', methods=['GET'])
def listar_vendas():
    conn = conectar()
    vendas = [dict(r) for r in conn.execute("SELECT * FROM vendas ORDER BY data DESC").fetchall()]
    for v in vendas:
        itens = conn.execute("SELECT * FROM itens_venda WHERE venda_id=?", (v['id'],)).fetchall()
        v['itens'] = [dict(i) for i in itens]
    conn.close()
    return jsonify(vendas)

@app.route('/vendas', methods=['POST'])
def criar_venda():
    d = request.json
    conn = conectar()
    cur = conn.cursor()

    # Inserir venda
    cur.execute(
        "INSERT INTO vendas (mecanico_id, pagamento, desconto, total, anotacoes, data) VALUES (?,?,?,?,?,?)",
        (d.get('mecanico_id'), d.get('pagamento','dinheiro'), d.get('desconto',0), d.get('total',0), d.get('anotacoes',''), datetime.now().strftime('%d/%m/%Y %H:%M'))
    )
    venda_id = cur.lastrowid

    # Inserir itens e baixar estoque
    for item in d.get('itens', []):
        total_item = item['preco'] * item['qtd']
        cur.execute(
            "INSERT INTO itens_venda (venda_id, produto_id, descricao, quantidade, preco_unit, total) VALUES (?,?,?,?,?,?)",
            (venda_id, item['id'], item['descricao'], item['qtd'], item['preco'], total_item)
        )
        # Baixar estoque
        cur.execute("UPDATE produtos SET quantidade = quantidade - ?, ultima_venda=? WHERE id=?",
                    (item['qtd'], datetime.now().strftime('%d/%m/%Y'), item['id']))

    conn.commit()
    conn.close()
    return jsonify({"status": "ok", "venda_id": venda_id}), 201

# ─── NOTAS FISCAIS ────────────────────────────────────────────────────────────

@app.route('/notas', methods=['GET'])
def listar_notas():
    conn = conectar()
    notas = [dict(r) for r in conn.execute("SELECT * FROM notas_fiscais ORDER BY id DESC").fetchall()]
    conn.close()
    return jsonify(notas)

@app.route('/notas', methods=['POST'])
def criar_nota():
    d = request.json
    conn = conectar()
    cur = conn.cursor()

    qtd_itens = len(d.get('itens', []))

    cur.execute(
        "INSERT INTO notas_fiscais (numero, fornecedor, data, total, qtd_itens) VALUES (?,?,?,?,?)",
        (d['numero'], d['fornecedor'], d['data'], d.get('total', 0), qtd_itens)
    )
    nota_id = cur.lastrowid

    for item in d.get('itens', []):
        total_item = item['quantidade'] * item['custo']
        cur.execute(
            "INSERT INTO itens_nota (nota_id, produto_id, quantidade, custo, total) VALUES (?,?,?,?,?)",
            (nota_id, item['produto_id'], item['quantidade'], item['custo'], total_item)
        )
        # Entrada no estoque + atualizar custo + data ultima compra
        cur.execute(
            "UPDATE produtos SET quantidade = quantidade + ?, custo=?, ultima_compra=? WHERE id=?",
            (item['quantidade'], item['custo'], d['data'], item['produto_id'])
        )

    conn.commit()
    conn.close()
    return jsonify({"status": "ok", "nota_id": nota_id}), 201

# ─── RELATÓRIOS ───────────────────────────────────────────────────────────────

@app.route('/relatorios', methods=['GET'])
def relatorios():
    conn = conectar()

    # Faturamento total
    fat = conn.execute("SELECT COALESCE(SUM(total),0) as total FROM vendas").fetchone()['total']
    qtd_vendas = conn.execute("SELECT COUNT(*) as c FROM vendas").fetchone()['c']
    qtd_produtos = conn.execute("SELECT COUNT(*) as c FROM produtos").fetchone()['c']

    # Mais vendidos
    mais_vendidos = [dict(r) for r in conn.execute(
        "SELECT descricao, SUM(quantidade) as total_qtd FROM itens_venda GROUP BY descricao ORDER BY total_qtd DESC LIMIT 10"
    ).fetchall()]

    # Vendas por mecanico
    por_mecanico = [dict(r) for r in conn.execute(
        "SELECT m.nome, COUNT(v.id) as qtd_vendas, COALESCE(SUM(v.total),0) as total FROM mecanicos m LEFT JOIN vendas v ON v.mecanico_id = m.id GROUP BY m.id"
    ).fetchall()]

    conn.close()
    return jsonify({
        "faturamento": fat,
        "qtd_vendas": qtd_vendas,
        "qtd_produtos": qtd_produtos,
        "mais_vendidos": mais_vendidos,
        "por_mecanico": por_mecanico
    })

# ─── MAIN ─────────────────────────────────────────────────────────────────────

if __name__ == '__main__':
    inicializar_banco()
    app.run(debug=True, port=5000)
