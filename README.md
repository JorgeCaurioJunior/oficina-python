# Oficina de Python

Calculadoras de matemática em Python que rodam direto no navegador, sem instalar nada e sem criar conta.

**Abrir:** https://jorgecauriojunior.github.io/oficina-python/

- **Quatro operações:** soma, subtração, multiplicação e divisão, com a divisão que deixa resto.
- **MMC:** compara as tabuadas e acha o menor múltiplo comum.
- **MDC:** compara os divisores e acha o maior que os dois números têm em comum.
- **Fração:** soma duas frações, mostra cada passo e simplifica.

## Pastas

- `index.html`: a tela de entrada.
- `cadernos/`: os cadernos das calculadoras (`.ipynb`).
- `python/`: a página montada com o [JupyterLite](https://jupyterlite.readthedocs.io/). É gerada pelo programa, não se edita à mão.
- `codigo/`: `criar_cadernos.py` escreve os cadernos, e `montar.py` remonta a pasta `python/`.

O Python para navegador é o [Pyodide](https://pyodide.org/), incluído aqui para a página não depender de outros servidores.
