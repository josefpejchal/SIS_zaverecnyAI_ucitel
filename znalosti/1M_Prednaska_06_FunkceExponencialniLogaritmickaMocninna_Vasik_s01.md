---
zdroj: 1M_Prednaska_06_FunkceExponencialniLogaritmickaMocninna_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Funkce Exponencialni Logaritmicka Mocninna
---
# 6 Funkce exponenciální a logaritmická, obecná mocnina.

exponenciální funkce je funkce $f(x) = a^x$, $a \in \mathbb{R}$, $a > 0$, $X \in \mathbb{R}$. Jak se definuje?

(a) $x = n \in \mathbb{N}$: $a^n = \underbrace{a \cdot a \cdot a \cdot \ldots \cdot a}_{n}$

(b) $x = 0$: $a^0 = 1$

(c) $x = -n \in \mathbb{Z}$: $a^{-n} = \frac{1}{a^n}$

(d) $x = \frac{2}{q} \in \mathbb{Q}$: $a^{\frac{2}{q}} = \sqrt[q]{x^2}$

(e) Problém: $x \in \mathbb{R} \wedge x \notin Q$. Jak definovat $a^x$? Např. $a^\pi$, $a^{-\sqrt{2}}$, ...?

Platí: Pro libovolné $x \in \mathbb{R}$ existuje posloupnost $\{x_n\}$ racionálních čísel, $X_n \in Q$, $X_n(* * *)$. Pak existuje $\lim_{n \to \infty} a^{x_n} = \alpha \in \mathbb{R}$, $\alpha > 0$ nezávisí na volbě posloupnosti $X_n$. Definujeme pak $a^x = \alpha$.

$a = 1$, $a^x = 1 \ \forall x \in \mathbb{R}$

## Věta 6.1.
(vlastnosti exponenciální funkce). Nechť $a \in \mathbb{R}$, $a > 0$, $a \neq 1$. Exp. funkce $f(x) = a^x$ má tyto vlastnosti:

(1) graf $f(x) = a^x$; $f(x) = a^x$, $a > 1$; $f(x) = a^x$, $0 < a < 1$

(2) $\mathrm{D}f = \mathbb{R}$, $\mathrm{H}f = (0, \infty)$

(3) $x, y \in \mathbb{R}$: $a^x \cdot a^y = a^{x+y}$, $\frac{a^x}{a^y} = a^{x-y}$, $(a^x)^y = a^{xy}$

(4) $f$ je rostoucí pro $a > 1$, klesající pro $0 < a < 1$.

## Poznámka 6.1.
Speciální případ $f(x) = e^x$, $exp.(x)$, přirozená exponenciální funkce

## Definice 6.1.
Buď $a \in \mathbb{R}$, $a > 0$, $a \neq 1$. Inverzní funkce k $f(x) = a^x$ se nazývá logaritmická funkce o základu $a$, značí se $f(x) = \log_a x$.

## Poznámka 6.2.
Následující rovnosti jsou tedy ekvivalentní: $y = a^x \Leftrightarrow x = \log_a y$.

## Věta 6.2.
(Vlastnosti logaritmické funkce)

(1) graf $f(x) = \log_a x$; $y = \log_a x$, $a > 1$; $y = \log_a x$, $0 < a < 1$.

(2) $\mathrm{D}f = (0, \infty)$, $\mathrm{H}f = \mathbb{R}$

(3) $\log_a(x, y) = \log_a x + \log_a y$, $\log_a \frac{x}{y} = \log_a x - \log_a y$, $\log_a x^y = y \log_a x$

(4) $f$ rostoucí pro $a > 1$, klesající pro $0 < a < 1$

(5) $\log_b x = \frac{\log_a x}{\log_a b}$.

[překlep v originálu?] (u vzorce (3) je v originálu zapsáno $\log_a(x, y)$ místo $\log_a(xy)$)