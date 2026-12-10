---
zdroj: 1M_Nereseny_13_DiferencialTayloruvPolynom_Doupovec.pdf
strana: 2
druh: neresene
obtiznost: 2
tema: Diferencial Tayloruv Polynom
---
# Diferenciál a Taylorův polynom - příklady

kde $R(x) = \frac{x^{n+1}}{(n+1)!}e^{\xi}$, $\xi \in \langle 0,1\rangle$. Zbývá určit počet členů $n$. Nerovnost $R(1) < \frac{1}{1000}$ vede k nerovnosti $\frac{e^{\xi}}{(n+1)!} < \frac{1}{1000}$. Protože $\xi < 1$, tak $e^{\xi} < e < 3$. Nerovnosti $\frac{3}{(n+1)!} < \frac{1}{1000}$ vyhovuje číslo $n = 6$. Máme tedy

$$
e \approx 1 + \frac{1}{1!} + \frac{1}{2!} + \frac{1}{3!} + \frac{1}{4!} + \frac{1}{5!} + \frac{1}{6!}.
$$

## Příklad 8

Vypočtěte hodnotu $\sqrt[4]{83}$ s přesností $10^{-6}$.

*Nápověda:*

$$
\sqrt[4]{83} = \sqrt[4]{81 + 2} = 3\left(1 + \frac{2}{81}\right)^{\frac{1}{4}}
$$

takže použijeme Taylorův polynom funkce $f(x) = (1 + x)^{s}$. Analogicky jako v předchozím příkladě odhadneme zbytek a vyjde nám, že stačí vzít první čtyři členy Taylorova polynomu

$$
(1 + x)^{s} \approx 1 + sx + \frac{s(s-1)}{2!}x^2 + \frac{s(s-1)(s-2)}{3!}x^3.
$$

Dosazením $x = \frac{2}{81}$, $s = \frac{1}{4}$ vyjde 3.01835.