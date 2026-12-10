---
zdroj: 1M_Prednaska_14_PrubehFunkce_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Prubeh Funkce
---
## Příklad 14.7.

$f(x) = \dfrac{2x}{x^2+1}$

$\operatorname{D}f = \mathbb{R};\ f : (* * *)$

$f'(x) = \dfrac{-2(x+1)(x-1)}{(x^2+1)^2},\ f' : (* * *),\ f(-1) = -1,\ f(* * *) = 1$

$f''(x) = \dfrac{4x\left(x+\sqrt{3}\right)\left(x-\sqrt{3}\right)}{(x^2+1)^2},\ f'' : (* * *)$

asymptoty bez směrnice neexistují

$$
\left.\begin{aligned}
a &= \lim_{x\to\infty} \frac{2}{x^2+1} = 0, \qquad b = \lim_{x\to\infty} \left(\frac{2x}{x^2+1} - x\right) = 0 \\
&\text{Pro } x \to -\infty \text{ totéž}
\end{aligned}\right\} \text{ } y = 0 \text{ je asymptota pro } x \to \infty \text{ i pro } x \to -\infty
$$

$$
\boxed{\log_a x = y} \Leftrightarrow \boxed{x = a^y}
$$

$$
\begin{aligned}
a &= \lim_{x\to 0} \frac{\ln(x-1)}{x^2-x} = \left[\frac{\infty}{\infty}\right] = \lim_{x\to 0} \frac{\frac{1}{x-1}}{2x-1} = (* * *) \quad \text{[překlep v originálu?]} \\
b &= \lim_{x\to\infty} \frac{\ln(x-1)}{x-1} = \left[\frac{\infty}{\infty}\right] = 0
\end{aligned}
$$

## Příklad 14.8.

$f(x) = \dfrac{\ln(x-1)}{x-1}$

$\operatorname{D}f = (1,\infty),\ f : (* * *)$

$f' = \dfrac{1-\ln(x-1)}{(x-1)^2},\ f' : (* * *)$

$f'' = \dfrac{2\ln(x-1)-3}{(x-1)^3},\ f : (* * *)$

as. bez směrnice: $x = 1$, as. se směrnicí: $y = 0$ pro $x \to \infty$. Pro $x \to -\infty$ as. neexistuje.

## Příklad 14.9.

$f(x) = x + 2\operatorname{arccotan} x$

$\operatorname{D}f = \mathbb{R}$. Už bylo dříve spočteno $f'(x) = \dfrac{(x+1)(x-1)}{x^2+1}$

$f''(x) = \dfrac{4x}{(x^2+1)^2}$

$f(-1) = \dfrac{3}{2}\pi - 1,\ f(1) = \dfrac{\pi}{2} + 1,\ f(0) = \pi$

as. bez směrnice neexistují

$$
\left.\begin{aligned}
\lim_{x\to\infty} \frac{f(x)}{x} &= \lim_{x\to\infty} \left(1 + \frac{2\operatorname{arccotan} x}{x}\right) = 1 \\
\lim_{x\to\infty} \big(f(x) - ax\big) &= \lim_{x\to\infty} 2\operatorname{arccotan} x = 0
\end{aligned}\right\} \text{ } y = x \text{ je asymptota pro } x \to \infty
$$

$$
\left.\begin{aligned}
\lim_{x\to-\infty} \frac{f(x)}{x} &= 1 \\
\lim_{x\to-\infty} \big(f(x) - ax\big) &= \lim_{x\to-\infty} 2\operatorname{arccotan} x = 2\pi
\end{aligned}\right\} \text{ } y = x + 2\pi \text{ je asymptota pro } x \to -\infty
$$