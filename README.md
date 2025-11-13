# projeto-integrador-sistema-web
projeto integrador-sistema web analise balanco de energia
O sistema web desenvolvido em linguagem Python demonstra a viabilidade da utilização de ferramentas de programação para a análise de dados do setor elétrico brasileiro. A leitura e processamento dos dados disponibilizados pelo ONS, em conjunto com a geração de gráficos informativos, facilitam a visualização e interpretação da composição da matriz energética e do balanço energético em diferentes subsistemas do SIN. Conforme demonstrado na análise dos resultados, aplicação web apresentada neste artigo pode servir como base para o desenvolvimento de análises mais complexas e aprofundadas, contribuindo para o estudo e o planejamento do setor elétrico nacional. 

## Como executar (Windows PowerShell)

1. Abra o PowerShell e entre na pasta do projeto:

```powershell
cd "C:\Users\cibel\OneDrive\Documentos\Tarciso arquivos\vscode\projeto-integrador-sistema-web"
```

2. (Opcional) Crie e ative um ambiente virtual Python e instale dependências:

```powershell
C:/Users/cibel/AppData/Local/Microsoft/WindowsApps/python3.12.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
C:/Users/cibel/AppData/Local/Microsoft/WindowsApps/python3.12.exe -m pip install -r .\requirements.txt
```

3. Rodar a aplicação Streamlit:

```powershell
streamlit run app-poo.py
# ou, se streamlit não estiver no PATH:
C:/Users/cibel/AppData/Local/Microsoft/WindowsApps/python3.12.exe -m streamlit run "app-poo.py"
```

Observações:
- O script `app-poo.py` baixa um CSV público do ONS e grava `dados.csv` no diretório do projeto em tempo de execução — não comite esse arquivo.
- Se desejar desabilitar o envio de telemetria do Streamlit, crie `%USERPROFILE%/.streamlit/config.toml` com:

```toml
[browser]
gatherUsageStats = false
```
