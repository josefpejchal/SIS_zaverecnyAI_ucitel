---
zdroj: 1M_Prednaska_18_NeurcityIntegral_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Neurcity Integral
---
# 18 Neurčitý integrál.

## Definice 18.1
Nechť $f$, $F$ jsou funkce definované na intervalu $\jmath$. Řekneme, že funkce $F$ je na $\jmath$ primitivní funkcí k funkci $f$ právě když na $\jmath$ platí $F'(x) = f(x)$.

## Poznámka 18.1
primitivní funkce = neurčitý integrál, označení $F(x) = \int f(x)\mathrm{d}x$.
Tedy:

$F(x)$ je primitivní funkce k $f(x)$ $\Leftrightarrow$ $f'(x) = f(x)$ [překlep v originálu?] $\Leftrightarrow$ $F(x) = \int f(x)\mathrm{d}x$, $\quad \left(\int f(x)\mathrm{d}x\right)' = f(x)$

## Příklad 18.1
$\frac{x^3}{3}$ je primitivní k $x^2$ na $(-\infty, \infty)$, tj. $\int x^2\mathrm{d}x = \frac{x^3}{3}$ neboť $\left(\frac{x^3}{3}\right)' = x^2$

$\ln x$ je primitivní k $\dfrac{1}{x}$ na $(0,\infty)$

$\ln(-x)$ je primitivní k $\dfrac{1}{x}$ na $(-\infty, 0)$

$\Bigg\}$ $\ln(x)$ je primitivní k $\frac{1}{x}$ na $(-\infty,0)\cup(0,\infty)$
tj. $\int \frac{1}{x}\mathrm{d}x = \ln|x|$

## Věta 18.1
*Je-li $f(x)$ spojitá na $\jmath$, tak k ní existuje primitivní funkce na $\jmath$.*

## Věta 18.2
*Nechť $F(x)$ je primitivní k $f(x)$ na $\jmath$. Pak pro libovolné funkce $C \in \mathbb{R}$ je také funkce $F(x) + C$ primitivní k $f(x)$ na $\jmath$.*

## Důsledek 18.1
$F'(x) = f(x), \qquad [F(x) + C]' = f(x)$ na $\jmath$

## Poznámka 18.2
Píšeme $\int' f(x)\mathrm{d}x = F(x) + C$, $\quad C$...intehrační konstanta [překlep v originálu?]

## Příklad 18.2
Zpětným derivováním odvoďte následující vzorce:

## Věta 18.3

(1) $\displaystyle\int x^a\mathrm{d}x = \frac{x^{a+1}}{a+1},\ a\in\mathbb{R},\ a\neq -1$

(2) $\displaystyle\int \frac{1}{x}\,\mathrm{d}x = \ln|x|$

(3) $\displaystyle\int e^x\mathrm{d}x = e^x$

(4) $\displaystyle\int a^x\mathrm{d}x = \frac{a^x}{\ln a},\ a\in\mathbb{R},\ a>0,\ a\neq 1$

(5) $\displaystyle\int \cos x\mathrm{d}x = \sin x$

(6) $\displaystyle\int \sin x\mathrm{d}x = -\cos x$

(7) $\displaystyle\int \frac{\mathrm{d}x}{\cos^2 x} = \tan x$

(8) $\displaystyle\int \frac{\mathrm{d}x}{(**)} = -\cot x$ 

(9) $\displaystyle\int \frac{\mathrm{d}x}{\sqrt{1-x^2}} = \arcsin x\ (= -\arccos x)$

(10) $\displaystyle\int \frac{\mathrm{d}x}{1+x^2} = \arctan x\ (= -\mathrm{arccotan}\,x)$

(11) $\displaystyle\int \frac{\mathrm{d}x}{\sqrt{x^2+C}} = \ln|x+\sqrt{x^2+C}|,\ C\in\mathbb{R},\ C\neq 0$

(12) $\displaystyle\int \frac{f'(x)}{f(x)}\mathrm{d}x = \ln|f(x)|$

(13) $\displaystyle\int \frac{\mathrm{d}x}{x^2+a^2} = \frac{1}{a}\arctan\frac{x}{a}$

(14) $\displaystyle\int \frac{\mathrm{d}x}{\sqrt{a^2-x^2}} = \arcsin\frac{x}{a}$

## Věta 18.4
$\int [K_1 f_1(x) + K_2 f_2(x) + \dots + K_n f_n(x)]\mathrm{d}x = K_1\int f_1(x)\mathrm{d}x + K_2\int f_2(x)\mathrm{d}x + \dots + K_n\int f_n(x)\mathrm{d}x$

57