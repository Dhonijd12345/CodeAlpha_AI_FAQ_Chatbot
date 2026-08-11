Set-Location $PSScriptRoot
. .\.venv\Scripts\Activate.ps1
python -m streamlit run app.py --server.headless true --server.port 8501
