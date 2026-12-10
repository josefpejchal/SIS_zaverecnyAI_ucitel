---
zdroj: 1M_Prednaska_08_Polynomy_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Polynomy
---
# 8 Polynomy.

## Definice 8.1.
Polynom je funkce tvaru $P(x) = a_nX^n + a_{n-1}X^{n-1} + \dots + a_1x + a_0$, $a_n \neq 0$.
$n$ … stupeň polynomu, $a_i \in \mathbb{R}$ … koeficienty.

## Příklad 8.1.

| | | |
|---|---|---|
| 0. stupně | $P(x) = a_0$, $a_0 \neq 0$ | … lineární polynomy. Grafem je přímka |
| 1. stupně | $P(x) = a_1x + a_0$, $a_1 \neq 0$ | … lineární polynomy. Grafem je přímka |
| 2. stupně | $P(x) = a_2x^2 + a_1x + a_0 + a_0$, $a_2 \neq 0$ | … kvadratické [překlep v originálu?] |
| 3. stupně | | … (\*\*\*) [chybí v originálu] |

## Poznámka 8.1.
Komplexní číslo $\alpha = a + b\,i$, $i^2 = -1$, tj. $i = \sqrt{-1}$; $\alpha = a - b\,i$ … komplexně sdružené.

## Definice 8.2.
Číslo $\alpha$ (reálné nebo komplexní) se nazývá kořenem polynomu $P(x) \Leftrightarrow P(\alpha) = 0$. Říkáme též, že $\alpha$ je řešením algebraické rovnice $P(x) = 0$.

## Příklad 8.2.

$x^2 + x - 2$ má kořeny $\alpha_1 = 1$, $\alpha_2 = -2$

$x^4 - 1$ má kořeny $1, -1, i, -i$

## Poznámka 8.2. (Hledání kořenů polynomů)

(a)

$n = 0, 1, 2$ … jednoduché

$n = 3$ … Cartanovy vzorce, podobně $n = 4$

$n > 4$ … neexistuje vzorec

(b) Odhad racionálních a celočíselných kořenů $P(x) = A_nX^2 + \dots + A_0$, $A_i \in \mathbb{Z}$ :
- Každý celočíselný kořen dělí číslo $A_o$
- Každý racionální kořen $\alpha = \frac{p}{q}$ (\*\*\*) $p/A_0$, $q/A_0$. [chybí v originálu]

## Věta 8.1. (Základní věta algebry)
Každý polynom stupně $n \geq 1$ má alespoň jeden kořen.

## Věta 8.2. (O rozkladu polynomu na kořenové faktory)
Ke každému polynomu $P(x)$ stupně $n \geq 1$ existuje $n$ čísel $\alpha_1, \dots, \alpha_n \in \mathbb{C}$ tak, že $P(x) = a_n(x - \alpha_1)(x - \alpha_2)\dots(x - \alpha_n)$.

## Poznámka 8.3.
Je zřejmé, že všechna čísla $\alpha_i$ jsou kořeny polynomu $P(x)$.

## Poznámka 8.4.
V rozkladu (\*\*\*) se mohou některé členy $(X - \alpha_i)$ opakovat vícekrát. Pokud se v tomto rozkladu vyskytuje člen $(x-\alpha)$ právě $k$-krát, tak říkáme, že $\alpha$ je $K$-násobným kořenem polynomu $P(x)$.