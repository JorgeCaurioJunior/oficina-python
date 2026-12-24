"""Gera os cadernos da Oficina de Python em ../cadernos/.

Uso: python criar_cadernos.py   (precisa do pacote nbformat)
Para criar uma calculadora nova, acrescente uma lista de células em CADERNOS.
"""
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

SAIDA = Path(__file__).resolve().parent.parent / "cadernos"

MMC = [
    ("md", """# Calculadora de MMC

O **MMC** de dois números é o menor número, maior que zero, que aparece na tabuada dos dois.

**Como usar:** clique numa caixa de código e aperte **Shift + Enter**. Faça uma de cada vez, de cima para baixo.
Na primeira vez, o Python leva até meio minuto para ligar.
Se depois disso nada aparecer embaixo da caixa, aperte **Shift + Enter** nela de novo."""),
    ("md", """## 1. Olhe as tabuadas

Antes de rodar, tente achar de cabeça: qual é o primeiro número que aparece nas duas?"""),
    ("code", """a = 4
b = 6

print("Tabuada do", a)
for n in range(1, 11):
    print(a * n, end="  ")

print()
print("Tabuada do", b)
for n in range(1, 11):
    print(b * n, end="  ")"""),
    ("md", """## 2. Ensine o computador a procurar

O programa começa no maior dos dois números e vai pulando pela tabuada dele.
Ele para quando encontra um número que também está na tabuada do outro."""),
    ("code", """def mmc(a, b):
    maior = max(a, b)
    candidato = maior
    while candidato % a != 0 or candidato % b != 0:
        candidato = candidato + maior
    return candidato

print("O MMC de 4 e 6 é", mmc(4, 6))"""),
    ("md", """O sinal `%` dá o **resto** da divisão. Se o resto é zero, a divisão é exata, e o número está na tabuada."""),
    ("md", """## 3. A calculadora pronta

Rode a caixa, digite um número e aperte Enter. Depois digite o outro. Para fazer outra conta, rode de novo."""),
    ("code", """x = int(input("Primeiro número: "))
y = int(input("Segundo número: "))

if x > 0 and y > 0:
    print("O MMC de", x, "e", y, "é", mmc(x, y))
else:
    print("Use números inteiros maiores que zero.")"""),
    ("md", """## 4. Agora é com você

1. Faça no papel o MMC de 8 e 12. Depois confira na calculadora.
2. Uma luz pisca a cada 6 segundos, e outra pisca a cada 8 segundos. As duas piscaram juntas agora. Daqui a quantos segundos piscam juntas de novo?
3. Como você acharia o MMC de **três** números, como 4, 6 e 10, usando só a função `mmc`? Escreva sua ideia na caixa abaixo."""),
    ("code", """# Escreva seu código aqui
"""),
]

FRACAO = [
    ("md", """# Calculadora de fração

Esta calculadora soma duas frações e mostra o caminho da conta.

**Como usar:** clique numa caixa de código e aperte **Shift + Enter**. Faça uma de cada vez, de cima para baixo.
Na primeira vez, o Python leva até meio minuto para ligar.
Se depois disso nada aparecer embaixo da caixa, aperte **Shift + Enter** nela de novo."""),
    ("md", """## 1. As duas ferramentas

Para somar frações, precisamos de duas coisas:

- o **MMC**, para deixar os denominadores iguais;
- o **MDC**, o maior número que divide os dois, para simplificar no final."""),
    ("code", """def mmc(a, b):
    maior = max(a, b)
    candidato = maior
    while candidato % a != 0 or candidato % b != 0:
        candidato = candidato + maior
    return candidato

def mdc(a, b):
    for d in range(max(a, b), 0, -1):
        if a % d == 0 and b % d == 0:
            return d

print("MMC de 4 e 6:", mmc(4, 6))
print("MDC de 8 e 12:", mdc(8, 12))"""),
    ("md", """## 2. A soma, passo a passo

O exemplo é 1/6 + 3/10. Tente fazer no papel antes de rodar."""),
    ("code", """def somar(n1, d1, n2, d2):
    d = mmc(d1, d2)
    novo1 = n1 * (d // d1)
    novo2 = n2 * (d // d2)
    total = novo1 + novo2
    print("Denominador comum:", d)
    print(f"{n1}/{d1} = {novo1}/{d}")
    print(f"{n2}/{d2} = {novo2}/{d}")
    print(f"Soma: {novo1}/{d} + {novo2}/{d} = {total}/{d}")
    k = mdc(total, d)
    if k > 1:
        print(f"Simplificando por {k}: {total // k}/{d // k}")
    else:
        print("Essa fração já está na forma mais simples.")

somar(1, 6, 3, 10)"""),
    ("md", """## 3. A calculadora pronta

Rode a caixa e digite um número de cada vez, apertando Enter."""),
    ("code", """n1 = int(input("Numerador da primeira: "))
d1 = int(input("Denominador da primeira: "))
n2 = int(input("Numerador da segunda: "))
d2 = int(input("Denominador da segunda: "))

if n1 > 0 and d1 > 0 and n2 > 0 and d2 > 0:
    somar(n1, d1, n2, d2)
else:
    print("Use números inteiros maiores que zero.")"""),
    ("md", """## 4. Agora é com você

1. Faça no papel 1/2 + 1/3. Depois confira na calculadora.
2. Uma pessoa comeu 1/4 da pizza, e outra comeu 3/8. Que parte da pizza as duas comeram juntas? Que parte sobrou?
3. Copie a função `somar` para a caixa abaixo, mude o nome para `subtrair` e faça a calculadora resolver 3/4 - 1/6."""),
    ("code", """# Escreva seu código aqui
"""),
]

CADERNOS = {"mmc.ipynb": MMC, "fracao.ipynb": FRACAO}


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    for nome, celulas in CADERNOS.items():
        nb = new_notebook()
        nb.metadata["kernelspec"] = {
            "name": "python",
            "display_name": "Python (Pyodide)",
            "language": "python",
        }
        nb.metadata["language_info"] = {"name": "python"}
        for i, (tipo, texto) in enumerate(celulas):
            cel = new_markdown_cell(texto) if tipo == "md" else new_code_cell(texto)
            cel["id"] = f"c{i:02d}"
            nb.cells.append(cel)
        nbformat.validate(nb)
        nbformat.write(nb, SAIDA / nome)
        print("ok", nome)


if __name__ == "__main__":
    main()
