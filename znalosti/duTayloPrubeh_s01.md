---
zdroj: duTayloPrubeh.pdf
strana: 1
druh: reseny
obtiznost: 1
tema: Taylo Prubeh
---
# 1M domácí úkol Tylorův polynom a průběh funkce

## Příklad 1

**1.** Napište Taylorův polynom stupně $n = 4$ v bodě $x_0 = 0$ pro funkci

$$
f(x) = e^{-x^2}.
$$

Výsledek použijte k odhadu čísla $1/e$.

**Řešení.** Derivace jsou

$$
\begin{aligned}
f' &= -2\,x e^{-x^2}, \\
f'' &= 2\,e^{-x^2}\left(2\,x^2-1\right), \\
f''' &= -4\,x e^{-x^2}\left(2\,x^2-3\right), \\
f'''' &= 4\,e^{-x^2}\left(4\,x^4-12\,x^2+3\right).
\end{aligned}
$$

a v bodě $x_0 = 0$ tedy $0, -2, 0, 12$ a polynom $T(x) = 1 - x^2 + \frac{x^4}{2}$. $1/e = f(1) \approx T(1) = 1/2$. Nic moc odhad, chce to víc členů.

## Příklad 2

**2.** Vyšetřete průběh funkce $f(x) = \frac{2x}{x^2+1}$.

**Řešení.** $f' = -2\,\frac{(x-1)(x+1)}{(x^2+1)^2}$ SB: $x = \pm 1$, $f'' = 4\,\frac{x(x^2-3)}{(x^2+1)^3}$ IB: $x = 0$, $x = \pm\sqrt{3}$. ABS není, ASS: $a = \lim_{x\to\infty} \frac{2}{x^2+1} = 0$, $b = \lim_{x\to\infty} \frac{2x}{x^2+1} = 0$, tj. $y = 0$.

[Obrázek: Graf funkce $f(x) = \frac{2x}{x^2+1}$ na intervalu $\langle -20, 20 \rangle$ na ose $x$ a přibližně $\langle -1, 1 \rangle$ na ose $y$. Funkce je lichá, roste do maxima $1$ v bodě $x=1$, dále klesá k ose $x$ a pro $x\to\pm\infty$ se blíží $0$; minimum $-1$ je v bodě $x=-1$.]