# 🏍️ MotoParts — Sistema de Gestão para Oficinas

O **MotoParts** é uma solução full-stack moderna e leve, desenvolvida para simplificar a gestão de stock e as operações de venda (PDV) em oficinas de motociclos. O sistema integra o controlo de inventário, registo de serviços por mecânico e entrada de mercadorias via notas fiscais.

## 🌟 Funcionalidades Principais

- **📦 Gestão de Stock:** Controlo total de peças com campos para código de barras, grupos, unidades, custo médio e preço de venda.
- **💰 Ponto de Venda (PDV):** Interface ágil com busca inteligente de produtos, aplicação de descontos e suporte a atalhos de teclado (F2 para finalizar).
- **🔧 Controlo de Mecânicos:** Registo de profissionais com cálculo automático de comissão (10%) sobre as vendas e serviços realizados.
- **🧾 Entrada de Notas Fiscais:** Lançamento de compras que atualiza automaticamente o saldo do stock e o histórico de custos dos produtos.
- **📊 Dashboard de Relatórios:** Visualização de faturamento, ticket médio, produtos mais vendidos e análise de stock crítico (reposição).

## 🛠️ Tecnologias Utilizadas

- **Frontend:** HTML5, [Tailwind CSS](https://tailwindcss.com/) (Interface responsiva), [Lucide Icons](https://lucide.dev/).
- **Backend:** [Python 3](https://www.python.org/) com [Flask](https://flask.palletsprojects.com/) (API REST).
- **Base de Dados:** [SQLite3](https://www.sqlite.org/) (Rápido, portátil e sem necessidade de configuração de servidor externo).

## 📂 Estrutura do Projeto

```text
sistema_motos_final/
├── backend/
│   ├── app.py          # Rotas da API e lógica de negócio
│   ├── database.py     # Configuração e esquemas do SQLite
│   └── requirements.txt
└── frontend/
    └── index.html      # Interface Single Page Application (SPA)
