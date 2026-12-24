"""Remonta a pasta ../python (a página em si) a partir dos cadernos.

Preparo, uma vez só:
    py -3.13 -m venv venv
    venv/Scripts/python -m pip install jupyterlite-core==0.9.0 jupyterlite-pyodide-kernel==0.9.0 \
        jupyter-server jupyterlab_server jupyterlab-language-pack-pt-BR nbformat

Uso, com o Python desse ambiente:
    python montar.py

A pasta base/ guarda as configurações e uma cópia do Pyodide (Python para navegador),
para a página não depender de servidores de fora, que a rede da escola pode bloquear.
"""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parent
BASE = AQUI / "base"
DESTINO = RAIZ / "python"


def main():
    if not (BASE / "static" / "pyodide" / "pyodide.mjs").exists():
        sys.exit("Falta base/static/pyodide. Copie de ../python/static/pyodide.")
    subprocess.run([sys.executable, str(AQUI / "criar_cadernos.py")], check=True)
    with tempfile.TemporaryDirectory() as tmp:
        origem, saida = Path(tmp) / "src", Path(tmp) / "out"
        shutil.copytree(BASE, origem)
        subprocess.run(
            [sys.executable, "-m", "jupyterlite_core.app", "build",
             "--contents", str(RAIZ / "cadernos"), "--output-dir", str(saida),
             "--apps", "notebooks", "--apps", "tree",
             "--no-sourcemaps", "--no-unused-shared-packages"],
            cwd=origem, check=True, stdout=subprocess.DEVNULL,
        )
        if DESTINO.exists():
            shutil.rmtree(DESTINO)
        shutil.copytree(saida, DESTINO)
    print("pronto:", DESTINO)


if __name__ == "__main__":
    main()
