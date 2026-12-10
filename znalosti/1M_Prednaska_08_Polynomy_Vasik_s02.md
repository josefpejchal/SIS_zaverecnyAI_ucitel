---
zdroj: 1M_Prednaska_08_Polynomy_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Polynomy
---
## Příklad 8.3.

$$P(x) = x^2 - 2x + 1 = (x-1)^2, \qquad X_{1,2} = 1$$

$$P(x) = x^4 - x^3 = x^3(x-1), \qquad X_{1,2,3} = \emptyset, \; x_4 = 1$$

**Důsledek 8.1.** *Polynom stupně $n$ má právě $n$ kořenů, jestliže přitom $K$-násobný kořen.*

## Věta 8.3.

*Má-li polynom $P(x)$ komplexní kořen $\alpha$, pak má i komplexně sdružený kořen $\overline{\alpha}$, přičemž násobnosti obou těchto kořenů jsou stejné.*

## Příklad 8.4.

Určete polynom nejnižšího stupně, znáte-li jeho kořeny $x = 0\ldots$trojnásobný, $x = 2$, $x = \pm i$

$$P(x) = x^3(x-2)(x+1)(x-1) = (x^4 - 2x^3)(x^2 + 1) = x^6 - 2x^5 + x^4 - 2x^3$$

[překlep v originálu?] (V součinu má být $(x+1)(x-1) = x^2 - 1$, zatímco je uvedeno $x^2 + 1$; rozvinutí $x^6 - 2x^5 + x^4 - 2x^3$ odpovídá faktoru $x^2 + 1$.)

## Poznámka 8.5.

Kvadratický trojčlen $x^2 + px + q$, $D = p^2 - 4q \ldots$ diskriminant

(a) $D \geq 0$: $x^2 + px + q = 0$ má reálné kořeny $\alpha_1$, $\alpha_2$, takže $x^2 + px + q = (x - \alpha_1)(x \, [\text{chybí v originálu}])$

(b) $D < 0$: $x^2 + px + q = 0$ nemá reálné kořeny, nelze rozložit na součin v $\mathbb{R}$. Tedy trojčlen s $D < 0$ má dva komplexní kořeny $\alpha$, $\overline{\alpha}$.

## Příklad 8.5.

| | |
|---|---|
| $x^2 + 1$ | nemá reálné kořeny, nelze rozložit na součin v $\mathbb{R}$, v $\mathbb{C}$ ano |
| $x^2 + x + 1$ | nemá reálné kořeny, nelze rozložit na součin v $\mathbb{R}$, v $\mathbb{C}$ ano |
| $x^2 - 3x + 2$: | $x_1 = 2$, $x_2 = 1$, $x^2 - 3x + 2 = (x-2)(x-1)$ je rozklad v $\mathbb{R}$ |

## Poznámka 8.6.

Přestože polynom se záporným diskriminantem $D < 0$ má dva imaginární kořeny $\alpha, \overline{\alpha} \in \mathbb{C}$ tak platí: Dvojici imaginárních kořenů $\alpha, \overline{\alpha}$ v rozkladu $(\ast\ast\ast)$ odpovídá kvadratický trojčlen $x^2 + px + q$ se záporným diskriminantem.

## Věta 8.4. (O rozkladu polynomu v $\mathbb{R}$).

*Nechť $\alpha_1, \ldots, \alpha_u \in \mathbb{R}$ jsou všechny reálné kořeny polynomu $P(x)$, přičemž násobnost $\alpha_i$ je $h_i$. Pak*

$$P(x) = (x-\alpha_1)^{K_1} \ldots (x-\alpha_u)^{K_u} [x^2 + p_1 x + q_1]^{l_1} \ldots [x^2 + p_0 x + q_0]^{l_0}$$

*kde $x^2 + p_j x + q_j$ jsou nerozložitelné kvadratické trojčleny se záporným diskriminantem, které odpovídají komplexním kořenům $P(x)$. Dále,*

$$K_1 + \ldots + K_u + 2(l_1 + \ldots + l_0) = n.$$

## Příklad 8.6.

Rozložte na součin v $\mathbb{R}$:

(a) $x^4 - 1 = (x^2 + 1)(x^2 - 1) = (x+1)(x-1)(x^2+1)$

(b) $16x^4 - 9 = \left(2x - \sqrt{3}\right)\left(2x + \sqrt{3}\right)\left(4x^2 + 3\right)$

(c) $x^2 + 2x + 5$: nelze dále rozložit

(d) $x^3 + 1 = (x+1)(x^2 - x + 1)$

(e) $x^4 + 1 - \left(x^4 + 2x^2 + 1\right) - 2x^2 - \left(x^2 + 1 - \sqrt{2}x\right)\left(x^2 + 1 + \sqrt{2}x\right)$