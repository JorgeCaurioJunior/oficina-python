"""Gera os cadernos da Oficina de Python em ../cadernos/.

Uso: python criar_cadernos.py   (precisa do pacote nbformat)
Para criar uma calculadora nova, acrescente uma lista de células em CADERNOS
e o botão dela em ../index.html.

Quem já salvou um caderno no navegador continua vendo a versão própria.
Por isso, mudança grande sai com nome de arquivo novo.
"""
from pathlib import Path

import nbformat
from nbformat.v4 import new_code_cell, new_markdown_cell, new_notebook

SAIDA = Path(__file__).resolve().parent.parent / "cadernos"

# Abertura e fecho, iguais em todas as calculadoras.
ABERTURA = [
    ("md", """## Antes de começar

**Código** é uma lista de ordens que o computador obedece. As ordens desta página estão escritas numa língua chamada **Python**.

Aqui há dois tipos de caixa. As de **texto**, como esta, são para você ler. As de **código**, com fundo cinza, são para o computador. **Rodar** uma caixa é mandar o computador obedecer ao que está escrito nela.

| O que você quer fazer | Como se faz |
|:---|:---|
| Rodar uma caixa de código | Clique nela, segure **Shift** e aperte **Enter** |
| Mudar um número ou uma palavra | Clique no lugar, apague, escreva e rode de novo |
| Desfazer o que escreveu | Segure **Ctrl** e aperte **Z** |
| Salvar | Segure **Ctrl** e aperte **S** |
| Abrir em outro dia | No mesmo computador, entre no mesmo endereço e clique no mesmo botão |
| Baixar uma cópia | Clique em **File**, no alto da tela, e depois em **Download** |
| Voltar para a tela dos botões | Salve e clique na seta de voltar do navegador |
| Ter o código original de volta | Siga os passos que estão no fim desta página |

Se você clicar duas vezes num texto e ele ficar com cara diferente, aperte **Shift + Enter** nele. Ele volta ao normal."""),
    ("md", """## Primeiro teste

Rode a caixa abaixo: clique nela, segure **Shift** e aperte **Enter**.

Na primeira vez, o Python leva até meio minuto para ligar. Se depois disso nada aparecer embaixo da caixa, rode de novo."""),
    ("code", """print("Olá! O Python está ligado.")"""),
    ("md", """A ordem `print` quer dizer **mostre na tela**. O computador mostra o que está entre as aspas.

**Agora mude o programa:** troque a frase entre as aspas por outra, sem apagar as aspas, e rode de novo.

Olhe também os colchetes ao lado da caixa:

- `[ ]` a caixa ainda não rodou;
- `[*]` o Python está trabalhando ou esperando você digitar;
- `[1]` a caixa já rodou. O número conta quantas caixas você já rodou.

Daqui para baixo, rode as caixas **na ordem**, uma de cada vez. As de baixo precisam das de cima."""),
]

FECHO = [
    ("md", """## Se aparecer uma mensagem de erro

Você não estragou nada. O Python só está avisando que não entendeu uma ordem. Olhe a **última linha** da mensagem:

- `NameError`: o Python não conhece um nome. Talvez falte rodar uma caixa de cima, ou uma palavra esteja escrita errada.
- `SyntaxError`: falta ou sobra algum sinal, como aspas, parênteses ou dois-pontos.
- `IndentationError`: os espaços no começo de uma linha estão errados.
- `ValueError`: a calculadora pediu um número inteiro, e foi digitada outra coisa.

Arrume e rode de novo. Se a página travar, feche a aba e abra outra vez."""),
    ("md", """## Errei, salvei e quero o original de volta

Pode mexer sem medo, porque sempre dá para voltar ao começo:

1. Clique na seta de voltar do navegador, até chegar à tela dos botões.
2. Clique em **Meus arquivos**.
3. Ache esta calculadora na lista e marque o **quadradinho** ao lado do nome dela. Confira se só ela está marcada.
4. Clique no botão vermelho **Excluir**, que aparece no alto da lista, e confirme.
5. Volte para a tela dos botões e abra a calculadora de novo. Ela estará como no primeiro dia.

**Atenção:** isso apaga o que você escreveu nesta calculadora. Se quiser guardar, baixe uma cópia antes, em **File** e depois **Download**. As outras calculadoras continuam como estão."""),
    ("md", """## Ficou com dúvida?

Tente resolver nesta ordem:

1. Leia de novo, devagar, a parte em que você parou.
2. Confira se você rodou todas as caixas de cima, na ordem.
3. Se apareceu um erro, leia a última linha dele e procure o nome na lista de erros.
4. Mude **uma coisa só** de cada vez, rode e veja o que acontece.

Se ainda não der certo, chame quem está ensinando você e conte três coisas: o que você queria fazer, o que escreveu e o que apareceu na tela."""),
]

OPERACOES = [
    ("md", """# Calculadora das quatro operações

Aqui o computador soma, subtrai, multiplica e divide. É a melhor calculadora para começar."""),
    *ABERTURA,
    ("md", """## 1. O Python faz contas

Antes de rodar, faça as quatro contas de cabeça."""),
    ("code", """print(7 + 5)
print(7 - 5)
print(7 * 5)
print(7 / 5)"""),
    ("md", """**Lendo o código:**

- `+` soma, e `-` subtrai.
- `*` multiplica. O asterisco fica na tecla do 8: segure **Shift** e aperte **8**.
- `/` divide.
- Sem aspas, o `print` faz a conta e mostra o resultado.

O Python usa **ponto** no lugar da vírgula. Por isso 1,4 aparece como `1.4`.

**Experimente:** troque a primeira linha por `print("7 + 5")`, com as aspas, e rode de novo. O que mudou?"""),
    ("md", """## 2. A divisão que sobra

São 17 balas para 5 crianças. Cada uma recebe a mesma quantidade, e nenhuma bala pode ser cortada. Quantas balas cada criança recebe? Quantas sobram?"""),
    ("code", """balas = 17
criancas = 5

print("Cada uma recebe", balas // criancas)
print("Sobram", balas % criancas)"""),
    ("md", """**Lendo o código:**

- `balas = 17` guarda o número 17 com o nome `balas`. O nome pode ser quase qualquer palavra, sem espaço no meio.
- `//` divide e fica só com a parte inteira.
- `%` dá o **resto**, que é o que sobra da divisão. Ele vai aparecer de novo nas calculadoras de MMC e de MDC.

**Confira a conta:** 3 balas para cada uma das 5 crianças são 15. Com as 2 que sobraram, são 17.

**Experimente:** troque 17 por 20 e rode de novo. Quantas sobram agora?"""),
    ("md", """## 3. A calculadora pronta

Rode a caixa. Ela faz três perguntas, uma de cada vez: o primeiro número, a operação e o segundo número. Responda cada uma e aperte **Enter**.

Na operação, digite só o sinal: `+`, `-`, `*` ou `/`.

Para fazer outra conta, rode a caixa de novo."""),
    ("code", """x = int(input("Primeiro número: "))
operacao = input("Operação (+ - * /): ")
y = int(input("Segundo número: "))

if operacao == "+":
    print(x, "+", y, "=", x + y)
elif operacao == "-":
    print(x, "-", y, "=", x - y)
elif operacao == "*":
    print(x, "*", y, "=", x * y)
elif operacao == "/" and y != 0:
    print(x, "/", y, "=", x / y)
elif operacao == "/":
    print("Não existe divisão por zero.")
else:
    print("Não conheço essa operação.")"""),
    ("md", """**Lendo o código:**

- `input` faz uma pergunta e espera você digitar.
- `int` transforma o que você digitou em número inteiro. A operação não tem `int`, porque é um sinal, e não um número.
- `if` quer dizer **se**. `elif` quer dizer **senão, se**. `else` quer dizer **senão**.
- Um sinal `=` guarda. Dois sinais `==` perguntam se é igual.
- `!=` quer dizer **diferente de**, e `and` quer dizer **e**.

O computador lê de cima para baixo e obedece só ao primeiro caso que for verdade.

Na divisão com `/`, o resultado sempre vem com ponto. Por isso 10 dividido por 2 aparece como `5.0`, que é o mesmo que 5."""),
    ("md", """## 4. Agora é com você

1. Faça no papel 348 + 275, 500 - 163, 24 × 15 e 144 ÷ 12. Depois confira na calculadora.
2. Quanto dá 2 + 3 × 4? E (2 + 3) × 4? Responda primeiro no papel. Depois escreva as duas contas na caixa abaixo, cada uma dentro de um `print`, e rode.
3. São 40 lápis para guardar em 6 caixas, com a mesma quantidade em cada uma. Escreva um programa que mostre quantos lápis vão em cada caixa e quantos sobram.

Terminou? Salve com **Ctrl + S**."""),
    ("code", """# Escreva seu código aqui
"""),
    *FECHO,
]

MMC = [
    ("md", """# Calculadora de MMC

MMC quer dizer **mínimo múltiplo comum**. É o menor número, maior que zero, que aparece na tabuada de dois números."""),
    *ABERTURA,
    ("md", """## 1. Olhe as tabuadas

Leia a caixa abaixo antes de rodar e tente achar de cabeça: qual é o primeiro número que aparece nas duas tabuadas?"""),
    ("code", """a = 4
b = 6

print("Tabuada do", a)
for n in range(1, 11):
    print(a * n, end="  ")

print()
print("Tabuada do", b)
for n in range(1, 11):
    print(b * n, end="  ")"""),
    ("md", """**Lendo o código:**

- `a = 4` guarda o número 4 com o nome `a`.
- `for n in range(1, 11):` repete a ordem de baixo com `n` valendo 1, depois 2, e assim até 10. O 11 fica de fora.
- `a * n` é `a` vezes `n`. No Python, o sinal de vezes é o asterisco.
- `end="  "` faz o próximo número sair na mesma linha.

**Experimente:** troque `a = 4` por `a = 5` e rode de novo. O que mudou?"""),
    ("md", """## 2. Ensine o computador a procurar

O programa começa no maior dos dois números e vai pulando pela tabuada dele. Ele para quando encontra um número que também está na tabuada do outro."""),
    ("code", """def mmc(a, b):
    maior = max(a, b)
    candidato = maior
    while candidato % a != 0 or candidato % b != 0:
        candidato = candidato + maior
    return candidato

print("O MMC de 4 e 6 é", mmc(4, 6))"""),
    ("md", """**Lendo o código:**

- `def mmc(a, b):` ensina uma ordem nova ao Python. O nome dela é `mmc`.
- `max(a, b)` escolhe o maior dos dois números.
- `%` dá o **resto** da divisão. Se o resto é zero, a divisão é exata, e o número está na tabuada.
- `!=` quer dizer **diferente de**, e `or` quer dizer **ou**.
- `while` quer dizer **enquanto**: enquanto sobrar resto em alguma das divisões, tente o próximo da tabuada.
- `return` entrega a resposta.

**Siga com o dedo:** para 4 e 6, o candidato começa em 6. A divisão 6 ÷ 4 deixa resto 2, então ele pula para 12. Em 12, as duas divisões são exatas, e ele para."""),
    ("md", """## 3. A calculadora pronta

Rode a caixa. Vai aparecer um espaço para escrever: digite um número e aperte **Enter**. Depois digite o outro.

Para fazer outra conta, rode a caixa de novo."""),
    ("code", """x = int(input("Primeiro número: "))
y = int(input("Segundo número: "))

if x > 0 and y > 0:
    print("O MMC de", x, "e", y, "é", mmc(x, y))
else:
    print("Use números inteiros maiores que zero.")"""),
    ("md", """**Lendo o código:**

- `input` faz uma pergunta e espera você digitar.
- `int` transforma o que você digitou em número inteiro.
- `if` quer dizer **se**, `and` quer dizer **e**, e `else` quer dizer **senão**."""),
    ("md", """## 4. Agora é com você

1. Faça no papel o MMC de 8 e 12. Depois confira na calculadora.
2. Uma luz pisca a cada 6 segundos, e outra pisca a cada 8 segundos. As duas piscaram juntas agora. Daqui a quantos segundos piscam juntas de novo?
3. Como você acharia o MMC de **três** números, como 4, 6 e 10, usando só a ordem `mmc`? Escreva sua ideia na caixa abaixo e rode.

Terminou? Salve com **Ctrl + S**."""),
    ("code", """# Escreva seu código aqui
"""),
    *FECHO,
]

MDC = [
    ("md", """# Calculadora de MDC

MDC quer dizer **máximo divisor comum**. É o maior número que divide dois números sem deixar resto."""),
    *ABERTURA,
    ("md", """## 1. Olhe os divisores

**Divisor** de um número é quem divide esse número sem deixar resto. O 3 é divisor de 12, porque 12 ÷ 3 dá 4 e não sobra nada. O 5 não é, porque sobram 2.

Não confunda com **múltiplo**. Os múltiplos de 12 estão na tabuada dele: 12, 24, 36 e assim por diante, sem fim. Os divisores de 12 são poucos, e nenhum passa de 12.

Antes de rodar, tente achar de cabeça: qual é o maior número que divide 12 e também divide 18?"""),
    ("code", """a = 12
b = 18

print("Divisores de", a)
for n in range(1, a + 1):
    if a % n == 0:
        print(n, end="  ")

print()
print("Divisores de", b)
for n in range(1, b + 1):
    if b % n == 0:
        print(n, end="  ")"""),
    ("md", """**Lendo o código:**

- `a = 12` guarda o número 12 com o nome `a`.
- `for n in range(1, a + 1):` testa os números um por um, de 1 até `a`.
- `a % n` dá o **resto** da divisão de `a` por `n`.
- `if a % n == 0:` quer dizer **se o resto for igual a zero**. Só nesse caso o número aparece na tela.
- Um sinal `=` guarda. Dois sinais `==` perguntam se é igual.

**Experimente:** troque `a = 12` por `a = 7` e rode de novo. Quantos divisores o 7 tem?"""),
    ("md", """## 2. Ensine o computador a procurar

O MDC não pode ser maior que o menor dos dois números. Por isso o programa começa nele e vai descendo de 1 em 1. Ele para no primeiro número que divide os dois."""),
    ("code", """def mdc(a, b):
    candidato = min(a, b)
    while a % candidato != 0 or b % candidato != 0:
        candidato = candidato - 1
    return candidato

print("O MDC de 12 e 18 é", mdc(12, 18))"""),
    ("md", """**Lendo o código:**

- `def mdc(a, b):` ensina uma ordem nova ao Python. O nome dela é `mdc`.
- `min(a, b)` escolhe o menor dos dois números.
- `!=` quer dizer **diferente de**, e `or` quer dizer **ou**.
- `while` quer dizer **enquanto**: enquanto sobrar resto em alguma das divisões, desça 1 e tente de novo.
- `return` entrega a resposta.

**Siga com o dedo:** para 12 e 18, o candidato começa em 12. A divisão 18 ÷ 12 deixa resto 6, então ele desce para 11, 10, 9, 8 e 7. Nenhum serve. Em 6, as duas divisões são exatas, e ele para."""),
    ("md", """## 3. A calculadora pronta

Rode a caixa. Vai aparecer um espaço para escrever: digite um número e aperte **Enter**. Depois digite o outro.

Para fazer outra conta, rode a caixa de novo."""),
    ("code", """x = int(input("Primeiro número: "))
y = int(input("Segundo número: "))

if x > 0 and y > 0:
    print("O MDC de", x, "e", y, "é", mdc(x, y))
else:
    print("Use números inteiros maiores que zero.")"""),
    ("md", """**Lendo o código:**

- `input` faz uma pergunta e espera você digitar.
- `int` transforma o que você digitou em número inteiro.
- `if` quer dizer **se**, `and` quer dizer **e**, e `else` quer dizer **senão**."""),
    ("md", """## 4. Agora é com você

1. Faça no papel o MDC de 20 e 30. Depois confira na calculadora.
2. Você tem uma fita de 24 cm e outra de 36 cm. Quer cortar as duas em pedaços do mesmo tamanho, sem sobrar nada. Qual é o maior tamanho que cada pedaço pode ter?
3. Ache dois números maiores que 5 que tenham MDC igual a 1. Escreva na caixa abaixo uma ordem `print` que mostre o MDC deles e rode.

Terminou? Salve com **Ctrl + S**."""),
    ("code", """# Escreva seu código aqui
"""),
    *FECHO,
]

FRACAO = [
    ("md", """# Calculadora de fração

Esta calculadora soma duas frações e mostra o caminho da conta. Ela usa o MMC e o MDC, então vale fazer as outras duas calculadoras antes."""),
    *ABERTURA,
    ("md", """## 1. As duas ferramentas

Para somar frações, precisamos de duas coisas:

- o **MMC**, para deixar os denominadores iguais;
- o **MDC**, para simplificar no final.

A caixa abaixo ensina as duas ao Python."""),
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
    ("md", """**Lendo o código:**

- `def` ensina uma ordem nova ao Python. Aqui são duas: `mmc` e `mdc`.
- `%` dá o **resto** da divisão. Resto zero quer dizer divisão exata.
- `while` repete **enquanto** ainda não deu certo.
- `for d in range(max(a, b), 0, -1):` testa os números de trás para a frente, do maior até o 1.
- `return` entrega a resposta."""),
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
    ("md", """**Lendo o código:**

- `n1` e `d1` são o numerador (em cima) e o denominador (embaixo) da primeira fração. `n2` e `d2` são os da segunda.
- `*` é vezes, e `//` é a divisão que dá número inteiro.
- `print(f"...")` mostra a frase e troca o que está entre chaves `{ }` pelo valor de verdade.

**Siga com o dedo:** o MMC de 6 e 10 é 30. Como 30 ÷ 6 dá 5, a fração 1/6 vira 5/30. Como 30 ÷ 10 dá 3, a fração 3/10 vira 9/30. A soma é 14/30. Dividindo em cima e embaixo por 2, fica 7/15.

**Experimente:** troque os números da última linha e rode de novo."""),
    ("md", """## 3. A calculadora pronta

Rode a caixa. Vai aparecer um espaço para escrever: digite um número e aperte **Enter**. São quatro números, um de cada vez.

Para fazer outra conta, rode a caixa de novo."""),
    ("code", """n1 = int(input("Numerador da primeira: "))
d1 = int(input("Denominador da primeira: "))
n2 = int(input("Numerador da segunda: "))
d2 = int(input("Denominador da segunda: "))

if n1 > 0 and d1 > 0 and n2 > 0 and d2 > 0:
    somar(n1, d1, n2, d2)
else:
    print("Use números inteiros maiores que zero.")"""),
    ("md", """**Lendo o código:**

- `input` faz uma pergunta e espera você digitar.
- `int` transforma o que você digitou em número inteiro.
- `if` quer dizer **se**, `and` quer dizer **e**, e `else` quer dizer **senão**."""),
    ("md", """## 4. Agora é com você

1. Faça no papel 1/2 + 1/3. Depois confira na calculadora.
2. Uma pessoa comeu 1/4 da pizza, e outra comeu 3/8. Que parte da pizza as duas comeram juntas? Que parte sobrou?
3. Copie a ordem `somar` para a caixa abaixo, mude o nome para `subtrair` e faça a calculadora resolver 3/4 - 1/6. Para copiar, marque o texto com o mouse e aperte **Ctrl + C**. Para colar, aperte **Ctrl + V**.

Terminou? Salve com **Ctrl + S**."""),
    ("code", """# Escreva seu código aqui
"""),
    *FECHO,
]

CADERNOS = {
    "calculadora_operacoes.ipynb": OPERACOES,
    "calculadora_mmc.ipynb": MMC,
    "calculadora_mdc.ipynb": MDC,
    "calculadora_fracao.ipynb": FRACAO,
}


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
