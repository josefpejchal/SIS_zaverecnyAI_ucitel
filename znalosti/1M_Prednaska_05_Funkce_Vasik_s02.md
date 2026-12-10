---
zdroj: 1M_Prednaska_05_Funkce_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Funkce
---
## Příklad 5.3.

Rozhodněte o sudosti (lichosti) funkcí:

(1) $f(x) = 2x^2 + 17$ (2) $f(x) = \dfrac{5x}{|x|}$ (3) $f(x) = \ln \dfrac{1+x}{1-x}$ (4) $f(x) = 2^x$

Sudé funkce: $x^{2n}$, $|x|$, $\cos x$, ...
Liché funkce: $x^{2n+1}$, $\sin x$ ...

## Definice 5.3.

Nechť $f \in \mathbb{R}$, $p > 0$. Řekneme, že funkce $f$ je periodická s periodou $p$ právě když $x \in \mathrm{D}f \Rightarrow x + f \in \mathrm{D}f \wedge f(x+p) = f(x)$ [překlep v originálu?]

## Příklad 5.4.

$\sin x$, $\cos x$

## Definice 5.4.

Řekneme, že $f$ je rostoucí na intervalu $\mathcal{J}$ právě když platí:
$\mathcal{J} \subseteq \mathrm{D}f$ a pro $x_1, x_2 \in \mathcal{J}$, $x_1 < x_2 \Rightarrow f(x_1) < f(x_2)$.

Analogicky definujeme funkce klesající, nerostoucí, neklesající.

## Příklad 5.5.

(1) $f(x) = x^2$ rost. na $\langle 0, \infty)$, kles. na $(-\infty, 0\rangle$

$f(x) = [4]$ neklesající na $(-\infty, \infty)$ [překlep v originálu?]

## Definice 5.5.

Budiž $f, \varphi$ funkce a nechť $H\varphi \subseteq \mathrm{D}f$. Pak funkce $F(x) = f[\varphi(x)]$ se nazývá složení funkce s vnitřní složkou $\varphi$ a vnější složkou $f$.

## Příklad 5.6.

(1)

$$\varphi(x) = x^2, \ \mathrm{H}f = \langle 0, \infty)$$
$$f(u) = \sin u, \ \mathrm{D}f = \mathbb{R}$$
$$f[\varphi(x)] = \sin x^2$$

(2)

$$\varphi(x) = -x^2, \ \mathrm{H}f = (-\infty, 0\rangle$$
$$f(u) = \sqrt{u}, \ \mathrm{D}f = \langle 0, \infty)$$
$$f[\varphi(x)] = \sqrt{-x^2}, \text{ není definována}$$

## Příklad 5.7.

Najděte $f\{f[f(x)]\}$, je-li $f(x) = \dfrac{1}{1-x}$.

## Poznámka 5.3.

Proces skládání lze opakovat a vytvářet tak funkce vícenásobně [chybí v originálu]. Např. $f(x) = \left(\log \sqrt{\sin x}\right)^2$, nejvnitřnější složka je $\sin x$, dále $\sqrt{x}$, $\log x$, $x^2$.

## Definice 5.6.

Funkce $f$ se nazývá prostá platí-li $x_1, x_2 \in \mathrm{D}f$, $x_1 \neq x_2 \Rightarrow f(x_1) \neq f(x_2)$.

$y = x^2$ není prostá. Graf prosté funkce: rovnoběžky s osou $x$ jej protínají nejvýše v jednom bodě.

## Definice 5.7.

Nechť je dána prostá funkce $f: \mathbb{R} \to \mathbb{R}$. Funkce $g: \mathbb{R} \to \mathbb{R}$ se nazývá inverzní funkcí k funkci $f$ právě když platí:

$$\boxed{y = f(x) \Leftrightarrow x = g(y)}$$

Inverzní gunkci $g$ značíme $f^{-1}\left(\neq \dfrac{1}{f}\right)$ [překlep v originálu?]