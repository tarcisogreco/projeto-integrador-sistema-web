## Copilot / Agentes: Orientações Rápidas para este repositório

Objetivo curto: este repositório contém um app Streamlit em Python que analisa o balanço de energia do ONS (arquivo CSV público) e gera tabelas e gráficos. As instruções abaixo permitem que um agente AI entenda rapidamente a arquitetura, pontos de entrada e convenções do projeto.

- Arquivo principal: `app-poo.py` — único aplicativo web; responsabilidades:
  - baixar e cachear o CSV remoto (função `carregar_dados()`);
  - transformar e tipar colunas (pandas);
  - expor UI via Streamlit (seleção de subsistema, tabelas e 3 tipos de gráficos);
  - classes relevantes: `GraficosEnergia` (visualizações) e `BalancoEnergiaApp` (lógica da app).

- Fonte de dados: URL embutida em `carregar_dados()`:
  `https://ons-aws-prod-opendata.s3.amazonaws.com/dataset/balanco_energia_subsistema_ho/BALANCO_ENERGIA_SUBSISTEMA_2023.csv`
  - A função grava `dados.csv` no diretório de trabalho local. Não comitar esse arquivo — é um artefato runtime.
  - A função usa `requests.get(...)` e valida `response.status_code == 200`.

- Como executar localmente (Windows PowerShell):
  - Instalar dependências mínimas: `streamlit`, `pandas`, `matplotlib`, `requests`.
  - Comando de execução: `streamlit run app-poo.py` (abrirá a UI localmente).

- Padrões e convenções do projeto:
  - Variáveis e comentários em português; mantenha mensagens em pt-br ao editar UI.
  - Unidades: todas as somas e exibições usam MWh; formatação numérica com `{:,.2f}`.
  - Estrutura simples: app monolítica em um arquivo. Para tarefas maiores, prefira extrair módulos (`data.py`, `ui.py`, `plots.py`).

- Pontos importantes para alterações e PRs:
  - Modificações de dados: atualize `carregar_dados()` quando mudar URL/sep/colunas.
  - UI: textos e rótulos estão em `app-poo.py`; preserve `@st.cache_data` em funções de leitura para evitar downloads repetidos.
  - Nunca commit `dados.csv` gerado pelo `carregar_dados()`.

- Integrações externas e riscos:
  - Dependência externa principal: ONS S3 (CSV público). Pode falhar (timeout, 403). Tratamento atual: exibe `st.error`.
  - Dependências PyPI: `streamlit`, `pandas`, `matplotlib`, `requests`.

- Exemplos rápidos de padrões detectados no código:
  - Mapeamento de siglas: `self.siglas_subsistema = {'NE': 'Nordeste', ...}` usado no `selectbox` com `format_func`.
  - Conversão de tipos: colunas numéricas convertidas via `pd.to_numeric(..., errors='coerce')` e `pd.to_datetime(...)`.

Se precisar mesclar estas instruções com um arquivo existente, preserve qualquer conteúdo de política/legal já presente e acrescente/atualize as seções acima. Peça-me para ajustar o tom (mais técnico ou mais resumido) ou para incluir instruções de CI/requirements/arquivo de exemplo `requirements.txt`.

---
Se quiser, eu posso também:
- gerar um `requirements.txt` mínimo;
- adicionar uma nota no `README.md` com o comando de execução;
- refatorar `app-poo.py` em módulos (pequena proposta de PR).
