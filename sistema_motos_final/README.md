# 🏍️ MotoParts — Sistema de Gestão

## 📁 Estrutura do Projeto

```
sistema_motos_final/
├── backend/
│   ├── app.py          ← Servidor Flask (API)
│   ├── database.py     ← Banco de dados SQLite
│   └── requirements.txt
└── frontend/
    └── index.html      ← Interface do sistema
```

---

## 🚀 PASSO A PASSO PARA LIGAR O SISTEMA

### 1. Copie a pasta `sistema_motos_final` para seu computador

Coloque em: `C:\Users\vivi\Downloads\sistema_motos_final`

---

### 2. Abra o terminal na pasta RAIZ do projeto

```powershell
cd C:\Users\vivi\Downloads\sistema_motos_final
```

---

### 3. Crie o ambiente virtual (apenas na primeira vez)

```powershell
python -m venv venv
```

---

### 4. Ative o ambiente virtual

```powershell
venv\Scripts\activate
```

O terminal vai mostrar `(venv)` no início.

---

### 5. Instale as dependências (apenas na primeira vez)

```powershell
pip install -r backend\requirements.txt
```

---

### 6. Inicie o servidor

```powershell
cd backend
python app.py
```

Você verá:
```
Banco de dados inicializado com sucesso!
 * Running on http://127.0.0.1:5000
```

---

### 7. Abra o sistema no navegador

Abra o arquivo `frontend\index.html` no navegador:

```powershell
start ..\frontend\index.html
```

Ou navegue até a pasta `frontend` e dê duplo clique em `index.html`.

---

## 🔁 USO DO DIA A DIA

```powershell
cd C:\Users\vivi\Downloads\sistema_motos_final
venv\Scripts\activate
cd backend
python app.py
```

Depois abra o `frontend\index.html` no navegador.

> ⚠️ Mantenha o terminal com o servidor aberto enquanto usa o sistema!

---

## ✅ FUNCIONALIDADES DISPONÍVEIS

| Tela | Funcionalidades |
|------|----------------|
| **Estoque** | Cadastrar, editar, excluir, buscar peças. Todos os campos: código, barras, descrição, grupo, unidade, custo, preço, quantidade |
| **PDV** | Busca com autocomplete, adicionar itens, desconto, mecânico responsável, tipo de pagamento, anotações, baixa automática no estoque |
| **Mecânicos** | Cadastrar, remover, ver comissões automáticas (10%) e histórico de vendas |
| **Notas Fiscais** | Lançar nota de entrada, atualiza estoque automaticamente, histórico de notas |
| **Relatórios** | Faturamento, total de vendas, produtos críticos, mais vendidos, comissão por mecânico |

---

## 🗄️ BANCO DE DADOS

O banco `motoparts.db` é criado automaticamente dentro da pasta `backend/` na primeira vez que você rodar o servidor. Não apague esse arquivo — ele contém todos os seus dados!
