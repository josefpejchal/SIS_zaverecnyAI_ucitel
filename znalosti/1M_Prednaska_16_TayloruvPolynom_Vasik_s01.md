---
zdroj: 1M_Prednaska_16_TayloruvPolynom_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Tayloruv Polynom
---
# 16 Diferenciál funkce a Taylorův polynom.

## A. Diferenciál funkce

Pojem diferenciálu funkce $y = f(x)$ v bodě $a$ lze nejnázorněji vysvětlit pomocí obrázku 16.1. Jde o přírůstek funkční hodnoty na tečně. To vlastně znamená, že funkce je v okolí bodu $a$ aproximována tečnou a k přibližnému stanovení hodnoty v bodě "blízko" bodu $a$ nám stačí určit hodnotu na tečně.

## Definice 16.1.

Nechť funkce $y = f(x)$ má v bodě $a$ spojitou derivaci (tj. existuje $f'(a)$). Diferenciálem funkce $f(x)$ v bodě $a$ při přírůstku $h \in \mathbb{R}$ nazýváme číslo
$$\mathrm{d}f(a)(h) = f'(a)h.$$

## Poznámka 16.1.

Z obrázku 16.1 je zřejmé, že platí
$$\tan \alpha = f'(a) = \frac{\mathrm{d}f(a)}{h} \Rightarrow \mathrm{d}f(a)(h) = f'(a)h.$$

## Poznámka 16.2.

$\Delta f(a)$ je <u>diference funkce</u> $f(x)$ mezi body $a$ a $a+h$, tj. přírůstek funkčí hodnoty.

## Poznámka 16.3.

$h$ je přírůstek proměnné $x$, který bývá zvykem značit $h = x - a = \mathrm{d}x$.

## Definice 16.2.

Nechť funkce $y = f(x)$ má v bodě $a$ spojité derivace až do řádu $n$ včetně (tj. existují $f'(a)$, $f''(a)$, ..., $f^{(n)}(a)$). Diferenciálem řádu $n$ funkce $f(x)$ v bodě $a$ při přírůstku $h \in \mathbb{R}$ nazýváme číslo $\mathrm{d}^n f(a)(h) = f^{(n)}(a)h^n$.

## Poznámka 16.4.

Diferenciály (i vyšších řádů) bývá na základě Poznámky 16.4 zvykem značit
$$\mathrm{d}f(a)(h) = f'(a)h = f'(a)\mathrm{d}x = f'(a)(x-a).$$

## Poznámka 16.5.

Pokud pro výpočet funkční hodnoty v bodě $a + h$ použijeme diferenciál, dopustíme se určité chyby
$$R(h) = |\Delta f(a) - \mathrm{d}f(a)(h)| \quad \text{a platí} \quad \lim_{h\to 0} \frac{R(h)}{h} = 0.$$

## Příklad 16.1.

Pomocí diferenciálu spočtěte přibližně $\arctan 0,97$.

Řeš.: Zvolíme vhodnou funkci $f(x)$ a vhodný bod $a$, ve kterém se snadno počítá funkční hodnota a je dostatečně blízko bodu $0,97$. Uvažujme tedy $f(x) = \arctan x$ a $a = 1$. Vypočteme si přírůstek $h = x - a = 0,97 - 1 = -0,03$.

Chceme tedy spočítat $f(0,97)$.

Vypočteme nejprve diferenciál $\mathrm{d}f(1)(-0,03)$ pomocí vztahu (16.1) následovně
$$f'(x) = \frac{1}{1+x^2},$$
$$f'(1) = \frac{1}{2},$$
$$\mathrm{d}f(1)(-0,03) = \frac{1}{2}(-0,03).$$

Nyní stačí jen přičíst funkční hodnotu v bodě $a = 1$ a získáme
$$f(0,97) \doteq f(1) + \mathrm{d}f(1)(-0,03) = \frac{\pi}{4} - \frac{0,03}{2} \doteq 0,77$$

## Příklad 16.2.

Vypočtěte diferenciál funkce $f(x) = \sin x$.

Řeš.: Vzhledem k tomu, že nebyl zadán ani bod $a$, ani přírůstek $h$, bude výpočet naprosto obecný
$$f'(x) = \cos x,$$
$$\mathrm{d}f(x) = f'(x)\mathrm{d}x = \cos x\,\mathrm{d}x.$$