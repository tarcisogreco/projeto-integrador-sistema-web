# Como rodar (PowerShell)

Este arquivo contém instruções mínimas para executar o script de conveniência `run.ps1`, que cria/usa um venv, instala dependências e inicia a aplicação Streamlit (`app-poo.py`).

1) Abra o PowerShell e entre na pasta do projeto:

```powershell
cd "C:\Users\cibel\OneDrive\Documentos\Tarciso arquivos\vscode\projeto-integrador-sistema-web"
```

2) Execute o script:

```powershell
.\run.ps1
```

3) Se a política de execução do PowerShell bloquear scripts, rode temporariamente com:

```powershell
powershell -ExecutionPolicy Bypass -File .\run.ps1
```

Notas rápidas:
- O script cria `.venv` se necessário e instala pacotes listados em `requirements.txt`.
- O app baixa um CSV público do ONS e grava `dados.csv` em tempo de execução — não comite esse arquivo.
- Para executar manualmente sem o script, instale as dependências e rode `streamlit run app-poo.py`.
