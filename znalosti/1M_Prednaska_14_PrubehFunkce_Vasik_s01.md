---
zdroj: 1M_Prednaska_14_PrubehFunkce_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Prubeh Funkce
---
# 14 Vyšetřování extrémů, monotónnosti a průběh funkce.

## Definice 14.1.

Řekneme, že funkce $f$ má v bodě $X_0 \in \mathbb{R}$ **lokální maximum** (minimum), právě když existuje také ryzí okolí $\mathbb{O}(x_0)$ bodu $X_0$ že platí $\mathbb{O}(x_0) \subseteq \operatorname{D}f \wedge (x \in \mathbb{O}(x_0) \Rightarrow f(x) \in f(\text{ }) \cdot (f(x) \geq f(x_0))$

Ostré lokální maximum (minimum): $f(x) < f(x_0)$ $\quad (f(x) > f(x_0))$.

Lokální extrémy: lokální maxima a minima

## Věta 14.1.

(a) $f'(x) > 0 \quad (f'(x) < 0)$ na $\mathcal{J} \Rightarrow f$ je rostoucí (klesající) na $\mathcal{J}$

(b) Nechť $f$ má v bodě $X_0 \in \mathbb{R}$ lokální extrém, nechť existuje $f'(x_0)$. Pak $f'(x_0) = 0$. Body v nichž $f'(x_0) = 0$ se nazývají **stacionární body**.

(c) $f'(x_0) = 0,\ f''(x_0) > 0 \Rightarrow X_0$ je bodem ostrého lok. minima
$f'(x_0) = 0,\ f''(x_0) < 0 \Rightarrow X_0$ je bodem ostrého lok. maxima

(d) Nechť $f$ je spojitá v bodě $X_0 \in \mathbb{R}$, nechť existuje levé ryzí okolí $L(x_0)$ a pravé ryzí okolí $P(x_0)$ tak, že $f$ je rostoucí na $L(x_0)$ a klesající na $P(x_0)$. Pak $f$ má v $X_0$ ostré lok. maximum.

**Poznámka 14.1.** Funkce může mít lokální extrémy pouze ve stacionárních bodech nebo v bodech kde neexistuje derivace. Př.: $f(x) = |x| = x_0 = 0$.

Stacionární bod nemusí být bodem extrémní funkce. Př.: $f(x) = x^3$, $x_0 = 0$.

Vyšetřete monotónnost a lokální extrémy funkce $f(x) = \sqrt[3]{(x^4-1)^2}$.

$f(x)$ klesající pro $x \in (-\infty, -1) \cup (0, 1)$, $f(x)$ rostoucí pro $x \in (-1, 0) \cup (1, \infty)$

ostré lok. minimum: $x = -1$, $x = 1$, $f(-1) = f(1) = 0$

ostré lok. maximum: $x = 0$, $f(0) = 1$.

## Definice 14.2.

Nechť $f$ je funkce, $M \subseteq \operatorname{D}f$. Jestliže exituje bod $X_0 \in M$ tak, že $(\forall x \in M)(f(x) \leq f(x_0))$ (nebo $f(x) \geq f(x_0)$) tak říkáme, že funkce $f$ má v bodě $X_0$ **absolutní maxima** (minima) na množině $M$.

## Věta 14.2.

Nechť $f$ je spojitá funkce na $\langle a, b \rangle$. Pak $f$ nabývá na $\langle a, b \rangle$ svých absolutních extrémů. A to buď v bodech lokálních extrémů, nebo v krajních bodech intervalu $\langle a, b \rangle$.

[Obrázek: graf spojité funkce na intervalu $\langle a, b \rangle$ (popis nebyl v originále podrobně čitelný)]

## Příklad 14.1.

Určete absolutní extrémy funkce $f(x) = x^2 - 2x + 5$, $x \in \langle -2, 4 \rangle$

$f'(x) = 2x - 2 = 0 \Rightarrow X_0 = 1 \ldots$ stac. bod

$f(1) = 4$, $f(-2) = 13$, $f(4) = 13$

abs. maximum: v bodě $x = -2$, $x = 4$, $f(x) = 13$

abs. minimum: $x = 1$, $f(1) = 4$

Dám vám příklad- jsem dobrý člověk.