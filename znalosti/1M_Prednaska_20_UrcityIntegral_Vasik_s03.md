---
zdroj: 1M_Prednaska_20_UrcityIntegral_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Urcity Integral
---
# Poznámka 20.4 and following content

## Poznámka 20.4.

Numerický výpočet určitého integrálu

$$\int_a^b f(x)\,dx$$, kde $\int f(x)\,dx$ je vyšší funkce nebo výpočet neurčitého integrálu je obtížný problém.

Např.: $\int_{-1}^{1} e^{-x^2}\,dx$, $\int e^{-x^2}\,dx$ je vyšší funkce

numerická metoda: např.: obdélníkové pravidlo

Diskretizace(???): $a = x_0 < x_1 < \dots < x_n = b$

V každém intervalu $\langle x_{i-1}, x_i \rangle$ vybereme $\xi_i$ a podgraf funkce $f$ nahradíme polygonem sestrojeným z obdélníků o podstavách $(x_i - x_{i-1})$ a výškách $f(\xi_i)$. Pro dostatečně velké $n$ dosáhneme požadované přesnosti.

Realizace na počítači.

Podobně tzv. lochoběžníkové pravidlo, paravolické (simpsonovo)

## Poznámka 20.5.

Věty o střední hodnotě

(a) La GRANGEOVA ( o střední hodnotě diferenciálního počtu)

Nechť $f$ je spojitá funkce na $\langle a, b \rangle$ taková, že $f$ má vlastní derivaci v každém bodě intervalu $(a, b)$. Pak existuje takové číslo $c \in (a, b)$, že $f'(c) = \frac{f(b)-f(a)}{b-a}$. Tedy existuje alespoň jeden vnitřní bod $c \in (a, b)$, v němž je tečna $t$ rovnoběžná se sečnou $s$ určenou body $[a, f(a)]$, $[b, f(b)]$.

(b) věta o střední hodnotě integrálního počtu

Nechť $f$ je spojitá na $\langle a, b \rangle$. Pak existuje $c \in \langle a, b \rangle$, že $\int_a^b f(x)\,dx = f(c) \cdot (b-a)$

## Poznámka 20.6.

Metoda Monte Carlo (výpočet $\int_a^b f(x)\,dx$) [chybí v originálu]

$P = \int_a^b f(x)\,dx$...vyšrafovaná plocha podgrafu funkce $f$. Podgraf (vyšrafovanou plochu) vložíme do obdélníku o stranách $r, s$. Jeho plochu známe, $\overline{P} = r \cdot s$

generátorem náhodných čísel generujeme souřadnice $x$, $y$ bodů.

$m$...počet bodů, které padnou do vyšrafované oblasti

$n$...celkový počet bodů, které padnou do obdélníku $r \cdot s$.

Pak $\frac{P}{\overline{P}} = \frac{m}{n} \Rightarrow P = \frac{m}{n} \cdot \overline{P}$.

Tedy
$$\boxed{\int_a^b f(x)\,dx \approx \frac{m}{n} \cdot (r \cdot s)}$$

## Příklad 20.3.

Vypočtěte obsah množiny omezené křivkou $f(x) = \sin x,\ x \in \langle 0, \pi \rangle$ a přímkou $y = \frac{1}{2}$.

Výpočet průsečíků:

$\sin x = \frac{1}{2}$