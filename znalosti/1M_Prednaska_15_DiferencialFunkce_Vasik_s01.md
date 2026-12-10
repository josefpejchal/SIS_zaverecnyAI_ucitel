---
zdroj: 1M_Prednaska_15_DiferencialFunkce_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Diferencial Funkce
---
# 15 Diferenciál funkce.

## Definice 15.1.
Nechť funkce $f$ má derivaci v bodě $X_0$. <u>Diferenciálem $f$</u> v bodě $X_0$ při <u>přírůstku $h \in \mathbb{R}$</u> nazýváme číslo $\mathrm{d}f(x_0) = f'(x_0) \cdot h$.

$h$ ... přírůstek nezávisle proměnné $x$

$f(x_0 + h) - f(x_0)$ ... přírůstek funkce příslušný k přírůstku

$\mathrm{d}f(x_0) = f'(x_0) \cdot h \Rightarrow f'(x_0) = \dfrac{\mathrm{d}f(x_0)}{h} = \tan\alpha$

Tedy: <u>$\mathrm{d}f(x_0)$ je přírůstek funkce naměřený na tečně.</u>

## Poznámka 15.1.
$\mathrm{d}f(x_0)$ závisí na dvou proměnných: na $x_0$ a na přírůstku $h$.

## Příklad 15.1.
$f(x) = x$, $f'(x) = 1$, tedy $\mathrm{d}x = h$

## Poznámka 15.2.
Protože $\mathrm{d}x = h$, tak máme vzorec

$\boxed{\mathrm{d}f(x) = f'(x) \cdot h}$ neboli $\boxed{\mathrm{d}f(x) = f'(x)\mathrm{d}x}$

## Příklad 15.2.
Vypočtěte diferenciál funkce $f$ (v některých případech je, v některých není zadáno $i$ $x_0$ a (\*\*\*))

(a) $f(x) = \sin x$, $\mathrm{d}f(x) = \cos x\,\mathrm{d}x$

(b) $f(x) = x \sin 2x$, $\mathrm{d}f(x) = (\sin 2x + 2x\cos 2x)\mathrm{d}x$

(c) $f(x) = x^2 + x + 1$, $x_0 = 2$, $\mathrm{d}x = 0{,}1$

$\mathrm{d}f(x) = (2x + 1)\mathrm{d}x$, dosadíme $x_0 = 2$, $\mathrm{d}x = 0{,}1 \Rightarrow \mathrm{d}f(2) = 0{,}5$

(d) $f(x) = x^3$, $x_0 = 4$

$\mathrm{d}f(x) = 3x^2\mathrm{d}x$, $\mathrm{d}f(4) = 3 \cdot 16\,\mathrm{d}x = 48\,\mathrm{d}x$

(\*\*\*) [chybí v originálu]

## Poznámka 15.3.
(1) $\mathrm{d}f(x) = f'(x)\mathrm{d}x \Rightarrow f'(x) = \dfrac{\mathrm{d}f(x)}{\mathrm{d}x}$ neboli $y' = \dfrac{\mathrm{d}y}{\mathrm{d}x}$ ... jiné označení derivace

(2) Platí: $\lim_{h \to 0} \dfrac{f(x_0+h)-f(x_0)}{\mathrm{d}f(x_0)} = 1$ takže pro $h$ malé máme $f(x_0+h)-f(x_0) \doteq \mathrm{d}f(x_0)$, což lze použít k přibližným výpočtům.