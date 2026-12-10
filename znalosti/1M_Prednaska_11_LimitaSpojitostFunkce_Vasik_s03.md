---
zdroj: 1M_Prednaska_11_LimitaSpojitostFunkce_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Limita Spojitost Funkce
---
(5) $\lim_{x\to 0+}\arctan\left(\frac{1}{x}\right)$, $\lim_{x\to 0-}\arctan\left(\frac{1}{x}\right)$, $\lim_{x\to\infty}\log\left(\frac{x^2+x+3}{x^2-2}\right)^{x^2}$, $\lim_{x\to\infty}\left(\frac{x^2+3x+1}{2x^2-5x}\right)$,

$\lim_{x\to 0}\left(\frac{2+x}{3-x}\right)^{x}$, $\lim_{x\to\infty}\left(\frac{1}{x^2}\right)^{\frac{2x}{x+1}}$, $\lim_{x\to\infty}\left(\frac{x^2+2}{2x^2+1}\right)^{x^2}$, $\lim_{x\to 0}\left(\frac{3}{x^2+1}+\frac{x}{\sin x}\right)$.

## Poznámka 11.2

Pravidla:

$\infty+\infty=\infty$, $a+\infty=\infty$,

$\frac{a}{\infty}=0$, kde $a\neq\pm\infty$

$\frac{a}{*}=*\,*\,*\infty$, kde $a\neq 0$ [nečitelné]

## Definice 11.3

Řekneme, že funkce $f(x)$ je spojitá v bodě $X_0\in\mathbb{R} \iff \lim_{x\to x_0} f(x)=f(x_0)$

Není-li $f(x)$ spojitá v bodě $x_0$ a přitom je definována v nějakém ryzím okolí bodu $X_0$, pak mohou nastat tyto možnosti:

(a) $\lim_{x\to x_0} f(x)$ neexistuje

(b) $\lim_{x\to x_0} = a\neq f(x_0)$

## Poznámka 11.3

Polynom je funkce spojitá v každém bodě $\sin x$, $\cos x$, $a^x$, $\arctan x$, $\operatorname{arccotan}x$ jsou spojité v každém bodě.

(1. Weierstrassova věta). Nechť $f(x)$ je spojitá na $\langle a,b\rangle$. Pak $f$ je na tomto intervalu ohraničená.

(2. Weierstrassova věta). Nechť $f(x)$ je spojitá na $\langle a,b\rangle$. Pak $f$ nabývá na $\langle a,b\rangle$ své největší a nejmenší hodnoty.

## Věta 11.3

(1. Bolzanova). Nechť $f$ je spojitá na $\langle a,b\rangle$, $f(a)\cdot f(b)<0$. Pak existuje takové číslo $c\in(a,b)$, $f(c)=0$.

## Příklad 11.2

Metodou půlení intervalů řešte rovnici $e^x+x=0$, $x\in\langle -1,0\rangle$

(1) $a=-1$, $b=0$, $f(a)=-0,63$, $f(b)=1$, $x_1=\frac{-1+0}{2}=-0,5$, $f(-0,5)=0,1$

(2) $a=-1$, $b=-0,5$, $x_2=\frac{-1-0,5}{2}=-0,75$, $f(x_2)=-(***)$ [chybí v originálu]

(3) $a=-0,75$, $b=-0,5$, $x_3=\frac{-0,75-0,5}{2}=-0,625$, $f(x_3)=-(***)$ [chybí v originálu]

(4) $a=-0,625$, $b=-0,5$, $x_4=\ldots$

Metodou půlení intervalů lze řešit libovolnou rovnici $f(x)=0$, kde $f$ je spojitá funkce na $\langle a,b\rangle$, $f(a)\cdot f(b)<0$, s libovolnou přesností. Možnost řešení počítačem [chybí v originálu].

## Příklad 11.3

Aplikujte metodu půlení intervalů na rovnici $\ln x+x-3=0$, $x\in\langle 1,e\rangle$.

$f(1)=-2$, $f(e)=1+e-3=e-2\doteq 0{,}7>0$,

$x_1=1{,}859$, $\quad x_2=2{,}2887,\ldots$