---
zdroj: 1M_Prednaska_20_UrcityIntegral_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Urcity Integral
---
# 20 Určitý integrál.

Základní úloha integrálního počtu:
Pro danou spojitou a nezápornou funkci $f$ na $\langle a, b\rangle$ nalézti plošný obsah jejího podgrafu.

Postup:
Interval $\langle a, b\rangle$ rozdělíme: $a = x_0 < x_1 < \dots < x_m = b$. V každém intervalu vybereme číslo $\xi \in \langle x_{i-1}, x_i\rangle$ a podgraf funkce $f$ nahradíme obdélníky o podstavě $x_{i-(***)}$ a o výšce $f(\xi)$. Zvětšováním počtu dělících bodů a zmenšováním velikosti intervalů dosáhneme přesnějšího vyjádření daného obsahu.

Postup matematicky:
$D = \{a = x_0,\ x_1, \dots, x_m = b\}$...dělení intervalu $\langle a, b\rangle$

$V = \{\xi_1,\ \xi_2, \dots,\ \xi_m;\ \xi_i \in \langle x_{i-1},\ x_i\rangle\}$...

$$\int (f, D, V) = \sum_{i=1}^{m} f(\xi)(x_i - x_{i-1})\dots\text{integrální součet (= plocha polygonu).}$$

$\|D\|$...maximum z délek dělících intervalů

## Věta 20.1.
Nechť $f$ je spojitá nezáporná funkce na $\langle a, b\rangle$, $D_n$ libovolná posloupnost dělení intervalu $\langle a, b\rangle$ taková, že $\lim_{n\to\infty} \|Dn\| = 0$, $V_n$ libovolná posloupnost výběrů reprezentantů. Pak existuje limita $k = \lim_{n\to\infty} \int(f, D_n, V_n)$ a tato limita nezávisí na volbě posloupností $D_n$ a $V_n$.

## Definice 20.1.
Číslo $K$ z předchozí věty nazýváme Riemannovým integrálem funkce $f$ na $\langle a, b\rangle$, značíme $K = \int_a^b f(x)\,\mathrm{d}x$.

## Věta 20.2. (Leibniz-newtonova formule).
Nechť $f$ je spojitá na $\langle a, b\rangle$, $F(x) = \int f(x)(***)$ primitivní funkce k $f$. Pak platí $\int_a^b f(x)\,\mathrm{d}x = F(b) - F(u)$ [překlep v originálu?]

[chybí v originálu]

## Příklad 20.1.
$\int_{-1}^{2} (x^2 + x)\,\mathrm{d}x = \left[\frac{x^3}{3} + \frac{x^2}{2}\right]_{-1}^{2} = \left(\frac{8}{3} + \frac{4}{3}\right) - \left(-\frac{1}{3} + \frac{1}{2}\right) = \frac{9}{2}$

$\int_0^{\frac{\pi}{2}} \cos x\,\mathrm{d}x = [\sin x]_0^{\frac{\pi}{2}} = \sin\frac{\pi}{2} - \sin 0 = 1$

## Poznámka 20.1.
Postup při výpočtu určitého integrálu $\int_a^b f(x)\,\mathrm{d}x$.

(1) Spočteme neurčitý integrál $F(x) = \int f(x)\,\mathrm{d}x$

(2) Dosadíme meze do $F(x)$ a odečteme, tj. $\int_a^b f(x)\,\mathrm{d}x = F(b) - f(a) = [f(x)]_a^b$

## Věta 20.3.
Nechť $a < c < b$. Pak $\int_a^b f(x)\,\mathrm{d}x = \int_a^c f(x)\,\mathrm{d}x + \int_c^b f(x)\,\mathrm{d}x$

## Poznámka 20.2.
Klademe $\int_b^a f(x)\,\mathrm{d}x = -\int_a^b f(x)\,\mathrm{d}x$. Tedy přehozením mezí změníme znaménko.