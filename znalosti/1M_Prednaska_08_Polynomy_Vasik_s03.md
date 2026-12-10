---
zdroj: 1M_Prednaska_08_Polynomy_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Polynomy
---
(f) $x^8 - 16$

## Poznámka 8.7.

Z rozkladu [chybí v originálu] plyne: Vydělením polynomu $P(x)$ polynomem $(x - \alpha)$ získáme polynom $Q(x)$, jehož stupeň je o 1 menší než $P(x)$, tj. $P(x) : (x - \alpha) = Q(x)$,

$$P(x) = (x - \alpha)Q(x), \quad st\,Q(x) = st(P(x)) - 1.$$

Je-li $\alpha \in \mathbb{C}$ imaginární kořen, tak $Q(x)$ má komplexní koeficienty.

## Příklad 8.7.

Určete kořeny $P(x) = x^5 - 4x^4 + x^3 - 4x^2$ a rozložte polynom na součin.

**Řeš.:** $P(x) = x^2(x^3 - 4x^2 + x - 4)$, $x_{1,2} = 0$ ...(dvojnásobný kořen)

$x^3 - 4x^2 + x - 4$: kandidáti $\pm 1$, $\pm 2$, $\pm 4$

$x_3 = 4$; snížíme stupeň vydělením: $(x^3 - 4x^2 + x - 1) : (x - 4) = x^2 + 1$ [překlep v originálu?]

$x^2 + 1$: $x_4 = i$, $x_5 = -i$.

Rozklad v $\mathbb{C}$: $P(x) = x^2(x - 4)(x + i)(x - i)$

Rozklad v $\mathbb{R}$: $P(x) = x^2(x - 4)(x^2 + 1)$