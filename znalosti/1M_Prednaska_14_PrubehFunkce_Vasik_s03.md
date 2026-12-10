---
zdroj: 1M_Prednaska_14_PrubehFunkce_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Prubeh Funkce
---
# Příklad 14.5 (vyšetřování průběhu funkce)

Ve scanu jsou jednotlivé příklady bez nadpisu "Příklad 14.5"; níže přepisuji text stránky v pořadí.

(1) $f(x) = \dfrac{2x}{x^2+1}$

$\operatorname{D}f = \mathbb{R}, \quad f'(x) = \dfrac{-2(x+1)(x-1)}{(x^2+1)^2} \qquad f' : (***), \quad f''(x) = 4\dfrac{x\left(x+\sqrt{3}\right)(x-\sqrt{3})}{(x^2+1)^3}$

(2) $f(x) = x + 2\operatorname{arccotan} x$

$\operatorname{D}f = \mathbb{R}, \quad f'(x) = \dfrac{(x+1)(x-1)}{x^2+1}, \quad f' : (***), \quad f''(x) = \dfrac{4x}{(x^2+1)^2}, \quad f'' : (***)$

(1) $f(x) = xe^{-\frac{x^2}{2}}$

$\operatorname{D}f = \mathbb{R}, \quad f'(x) = e^{-\frac{x^2}{2}}(1-x)(1+x), \quad f : (***), \quad f''(x) = -xe^{-\frac{x^2}{2}}\left(\sqrt{3}+x\right)\left(\sqrt{3}-x\right)$

## Definice 14.5.

Přímka $x = x_0$ se nazývá asymptotou funkce $f$ bez směrnice právě když tato funkce má v bodě $X_0$ nevlastní limitu zprava nebo zleva. Asymptoty bez směrnice jsou kolmé na osu $x$. Nemají směrnici, neboť $\tan\frac{\pi}{2}$ není definován.

## Poznámka 14.3.

Kandidáti na asymptoty bez směrnice: Hraniční body $\operatorname{D}f$.

## Definice 14.6.

Buď $p$ přímka v rovině nerovnoběžná s osou $y$, nechť $d(x)$ značí vzdálenost bodu $[x, f(x)]$ od přímky $p$. Řekneme, že přímka $p$ je asymptotou se směrnicí funkce $f$ právě když platí $\lim_{x\to\infty} d(x) = 0$ nebo $\lim_{x\to-\infty} d(x) = 0$. Lib. funkce může mít nejvýše 2 asymptoty se směrnicí (pro $x \to \infty$, $x \to -\infty$) a nekonečně mnoho asymptot bez směrnice viz $y = \tan x$.

## Věta 14.5.

Přímka $y = ax + b$ je asymptotou se směrnicí funkce $f \Leftrightarrow \lim_{x\to\pm\infty} \dfrac{f(x)}{x} = a,\ \lim_{x\to\pm\infty} (f(x) - ax) = b$

## Příklad 14.6.

Určete asymptoty funkce

$f(x) = \dfrac{3}{2x-1} - \dfrac{2x-1}{3}, \quad \operatorname{D}f = \mathbb{R} - \{\tfrac{1}{2}\}$. Krajním bodem $\operatorname{D}f$ je $X_0 = \tfrac{1}{2}$.

as. bez směrnice: $\underline{x = \tfrac{1}{2}}$

as. se směrnicí: $a = \lim_{x\to\infty} \dfrac{\frac{3}{2x-1} - \frac{2x-1}{3}}{x} = \dfrac{9-(2x-1)^2}{3x(2x-1)} = \dfrac{9-4x^2+4x-1}{6x^2-3x} = -\dfrac{4}{6} = -\dfrac{2}{3}$

$b = \lim_{x\to\infty} \left[\dfrac{3}{2x-1} - \dfrac{2x-1}{3} + \dfrac{2}{3}x\right] = \lim_{x\to\infty} \dfrac{9-(2x-1)^2+2x(2x-1)}{3(2x-1)} = \lim_{x\to\infty} \dfrac{9-4x^2+4x-1+4x^2-2x}{6x^2-3} = \dfrac{1}{3}$

$y = -\dfrac{2}{3}x + \dfrac{1}{3}$. Pro $x \to -\infty$ by vyšla stejná asymptota

asymptoty bez směr.: Krajní body $\operatorname{D}f$ jsou $-\frac{1}{e}$ a $0$.

$\lim_{x\to-\frac{1}{e}-} x\ln\left(e + \frac{1}{x}\right) = \left(-\frac{1}{e}\right)\cdot\ln 0 = \left(-\frac{1}{e}\right)\cdot(-\infty) = \infty \Rightarrow \underline{x = -\frac{1}{e}}$ je asymptota bez směrnice. [chybí v originálu]

[překlep v originálu?]

## Postup při vyšetřování průběhu funkce

(1) Určíme $\operatorname{D}f$, nulové body funkce $f$ a intervaly, na nichž je $f > 0$ a $f < 0$

(2) $f'$ monotónnost, extrémy

(3) $f''$, konvexnost, konkávnost, implexní body

(4) asymptoty