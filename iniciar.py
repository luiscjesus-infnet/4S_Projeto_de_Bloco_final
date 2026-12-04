"""
Sobe a API e o painel com um comando só.

Na primeira vez, baixa o modelo de linguagem (cerca de 3 GB) para a pasta modelos/.
Ctrl+C encerra os dois.

Rodar a partir da raiz do projeto, com o ambiente virtual ativo:
    python iniciar.py                # baixa o modelo, se faltar, e sobe tudo
    python iniciar.py --sem-modelo   # não baixa o modelo (para usar só o serviço externo do .env)
"""
import os
import subprocess
import sys
import time
import urllib.request
import webbrowser
from pathlib import Path

from src.config import carregar_env
from src.motor_llm import MODELO_PADRAO, pasta_do_modelo

BASE = Path(__file__).resolve().parent
URL_API = "http://127.0.0.1:8000/"
URL_PAINEL = "http://localhost:8501"


def modelo_no_disco(nome):
    return any(pasta_do_modelo(nome).glob("*.safetensors"))


def respondendo(url):
    try:
        with urllib.request.urlopen(url, timeout=2):
            return True
    except OSError:
        return False


def esperar(url, processo, segundos):
    limite = time.time() + segundos
    while time.time() < limite and processo.poll() is None:
        if respondendo(url):
            return True
        time.sleep(1)
    return False


def main():
    carregar_env()
    nome = os.environ.get("MODELO_LLM", MODELO_PADRAO)
    if "--sem-modelo" not in sys.argv and not modelo_no_disco(nome):
        print(f"Baixando o modelo {nome} (cerca de 3 GB, só na primeira vez)...")
        if subprocess.run([sys.executable, "-m", "src.baixar_modelo", nome], cwd=BASE).returncode != 0:
            print("Não consegui baixar o modelo. A API sobe assim mesmo e o assistente pode usar o serviço externo do .env.")

    processos = []
    try:
        print("Subindo a API (o modelo leva alguns segundos para carregar)...")
        api = subprocess.Popen([sys.executable, "-m", "uvicorn", "api.main:app"], cwd=BASE)
        processos.append(api)
        if not esperar(URL_API, api, 120):
            if api.poll() is not None:
                print("A API não subiu. Veja a mensagem acima (porta 8000 ocupada é a causa mais comum).")
                return
            print("A API ainda está carregando. Vou subir o painel assim mesmo.")

        print("Subindo o painel...")
        painel = subprocess.Popen(
            [sys.executable, "-m", "streamlit", "run", "app.py", "--server.headless", "true"], cwd=BASE
        )
        processos.append(painel)
        if esperar(URL_PAINEL, painel, 60):
            webbrowser.open(URL_PAINEL)
        print(f"\nPainel: {URL_PAINEL}  |  API: {URL_API}docs\nPara encerrar, aperte Ctrl+C.\n")
        painel.wait()
    except KeyboardInterrupt:
        pass
    finally:
        for processo in processos:
            if processo.poll() is None:
                processo.terminate()
        print("API e painel encerrados.")


if __name__ == "__main__":
    main()
