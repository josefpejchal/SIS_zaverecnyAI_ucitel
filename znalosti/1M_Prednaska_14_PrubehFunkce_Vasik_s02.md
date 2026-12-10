---
zdroj: 1M_Prednaska_14_PrubehFunkce_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Prubeh Funkce
---
# Příklady a definice (derivace, extrémy, konvexnost)

## Příklad 14.2.

Kus drátu délky $a > 0$ rozdělte na 2 části, z nichž první se ohne do tvaru čtverce a druhá do tvaru kruhu. Kde je třeba provést řez, aby součet obsahů čtverce a kruhu byl nejmenší?

$$a = 4x + 2\pi r \Rightarrow r = \frac{a-4x}{2\pi}$$

$$P = x^2 + \pi r^2 = x^2 + \pi\left(\frac{a-4x}{2\pi}\right)^2 = x^2 + \frac{(a-4x)^2}{4\pi}. \qquad \text{Hledáme minima } P(x)$$

$$P'(x) = 2x + \frac{1}{4\pi} \cdot 2(a - 4x) \cdot (-4) = \frac{2\pi x - 2a + 8x}{\pi} = 0, \; x = \frac{2a}{8+2\pi} = \frac{a}{4+\pi}$$

$$P'' = 2 + \frac{8}{\pi} > 0 \dots \text{jde vskutku o minimum.}$$

## Příklad 14.3.

Bazén má tvar kvádru a objemu $200\ m^3$. Délka má být 4-násobkem šířky a $1\ m^2$ základny je 2 krát levnější než $1\ m^2$ stěny. Jaké musí být rozměry, aby byla stavba co nejlevnější?

$$200 = 4x^2y \Rightarrow \boxed{y = \frac{50}{x^2}}$$

$$P_z = 4x^2, \; P_s = 2xy + 8xy = 10xy = \frac{500}{x}$$

Cena $C = 4x^2 + 2 \cdot \frac{500}{x} = 4x^2 + \frac{100}{x}$. Hledáme minima $C(x)$:

$$C'(x) = 8x - \frac{100}{x^2} = 0 \Rightarrow \underline{x = 5}, \; \underline{y = 20}, \; \underline{z = 2}$$

$$C''(x) = 8 + \frac{200}{x^3} > 0 \text{ pro } x = 5 \text{ jde vskutku o minimum.}$$

## Příklad 14.4.

Dva splavné kanály, které jsou na sebe kolmé, mají šířku $4\ m$ a $6\ m$. Vypočtěte, jaké nejdelší [chybí v originálu] lze splavit těmito kanály?

$$[L = 14{,}04\,m]$$

## Definice 14.3.

Funkce $f$ je konvexní na intervalu $\mathcal{J} \subseteq D f$ právě když pro každé tři body $A = [X_1, f(x_1)]$, $B = [X_2, f(x_2)]$, $C = [X_3, f(x_3)]$, $X_1 < X_2 < X_3$ bod $B$ leží po přímkou $AC$. Obdobně definujeme funkce konkávní na $\mathcal{J}$.

## Definice 14.4.

Nechť $f$ je spojitá v bodě $X_0 \in \mathbb{R}$ a má zde vlastní nebo nevlastní derivaci. Řekneme, že bod $X_0$ je implexním funkce $f \Leftrightarrow$ existuje levé ryzí okolí $L(x_0)$ a pravé ryzí okolí $P(x_0)$ bodu $X_0$ tak, že na $L(x_0)$ je $f(x)$ konvexní a na $P(x_0)$ konkávní nebo naopak.

## Věta 14.3.

1. $f''(x) > 0$ na $\mathcal{J}$ ($f''(x) < 0$ na $\mathcal{J}$) $\Rightarrow$ $f$ je konvexní (konkávní) na $\mathcal{J}$

2. Nechť $f$ má v bodě $X_0$ implexní bod, nechť existuje $f''(x_0)$. Pak $f''(x_0) = 0$

3. $f''(x_0) = 0$, $f'''(x_0) \neq 0 \Rightarrow X_0$ je implexní bod.

## Poznámka 14.2.

$f$ může mít implexní body pouze v bodech v nichž $f''(x) = 0$ nebo v nichž neexistuje $f''$.

## Věta 14.4.

Nechť $f'(x_0) = 0$, $f''(x_0) = 0, \dots, f^{(n-1)}(x_0) = 0$, $f^{(n)}(x_0) \neq 0$, $n \geq 3$. Pak platí:

1. Je-li $n$ sudé, má $f$ v bodě $X_0$ ostrý lokální extrém, a to maximum pro $f^{(n)}(x_0) < 0$, minimum pro $f^{(n)}(x_0) > 0$.

2. Je-li $n$ liché, nemá $f$ v bodě $X_0$ extrém.

## Příklad 14.5.

Vypočtěte monotónnost, extrémy, konvexnost, konkávnost: