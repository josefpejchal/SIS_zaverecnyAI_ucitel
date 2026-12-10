---
zdroj: 1M_Prednaska_19_SubstitucniMetoda_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Substitucni Metoda
---
(2) $Q(x)$ rozložíme na součin

$$Q(x) = (x - \alpha_1)^{K_1}(x - \alpha_2)^{K_2}\dots(x - \alpha_m)^{K_m}, \quad \alpha_i \in \mathbb{R}$$

(3) Každému faktoru $(x - \alpha)^K$ přiřadíme $k$ parciálních zlomků tvaru [překlep v originálu?]

$$\frac{a_1}{x - \alpha} + \frac{a_2}{(x - \alpha)^2} + \dots + \frac{a_K}{(x - \alpha)^K}$$

s neurčitými koeficienty $a_1, a_2, \dots, a_K \in \mathbb{R}$.

(4) Vypočteme hodnoty $a_1, a_2, \dots, a_K$.

(5) $$\int \frac{a}{(x - \alpha)^n}\,\mathrm{d}x = \left| \begin{array}{l} x - \alpha = t \\ \mathrm{d}x = \mathrm{d}t \end{array} \right| \quad \text{spočteme substitucí.}$$

## Poznámka 19.3.

Někdy je výhodné používat i parciálních zlomků tvaru $\int \frac{a}{(bx - c)^m}\,\mathrm{d}x$. Zavedeme substituci $bx - c = t$.

## Příklad 19.2.

(1) $$\int \frac{x^4 + 6x^2 + x - 2}{x^4 - 2x^3}\,\mathrm{d}x$$

$(x^4 + 6x^2 + x - 2) = (x^4 - 2x^3) = 1$, zb. $2x^3 + 6x^2 + x - 2$. [překlep v originálu?] Tedy

$$\frac{x^4 + 6x^2 + x - 2}{x^4 - 2x^3} = 1 + \frac{2x^3 + 6x^2 + x - 2}{x^4 - 2x^3}$$

$$\frac{2x^3 + 6x^2 + x - 2}{x^3(x - 2)} = \frac{a}{x} + \frac{b}{x^2} + \frac{c}{x^3} + \frac{d}{x - 2}$$

$$2x^3 + 6x^2 + x - 2 = ax^2(x - 2) + bx(x - 2) + c(x - 2) + dx^3$$

$$\begin{aligned} x = 0: &\quad -2 = -2c \Rightarrow c = 1 \\ x = 2: &\quad 40 = 8d \Rightarrow d = 5 \end{aligned}$$

dosazování reálných kořenů jmenovatele

$$\begin{aligned} x^3: &\quad 2 = a + d, \quad 2 = a + 5 \Rightarrow a = -3 \\ x^2: &\quad 6 = -2a + b, \quad 6 = 6 + b \Rightarrow b = 0 \end{aligned}$$

porovnávání koeficientů v mocnin $x$

Tedy: $$\frac{2x^3 + 6x^2 + x - 2}{x^3(x - 2)} = \frac{-3}{x} + \frac{0}{x^2} + \frac{1}{x^3} + \frac{5}{x - 2}$$

$$I = \int \left[1 - \frac{3}{x} + x^{-3} + \frac{5}{x - 2}\right]\mathrm{d}x = \underline{x - 3\ln|x| - \frac{1}{2x^2} + 5\ln|x - 2| + c}$$

(2) $$\int \frac{x\,\mathrm{d}x}{(x - 1)(x + 1)^2}$$

$$\frac{x}{(x - 1)(x + 1)^2} = \frac{a}{x - 1} + \frac{b}{x + 1} + \frac{c}{(x + 1)^2}$$

$$x = a(x^2 + 2x + 1) + b(x^2 - 1) + c(x - 1)$$

$$\begin{aligned} x = 1: &\quad 1 = 4a \Rightarrow a = \frac{1}{4} \\ x = -1: &\quad -1 = -2c \Rightarrow c = \frac{1}{2} \\ x^0: &\quad 0 = a - b - c, \quad 0 = \frac{1}{4} - b - \frac{1}{2}, \quad b = -\frac{1}{4} \end{aligned}$$

Tedy: $$\int \frac{x}{(x - 1)(x + 1)^2}\,\mathrm{d}x = \int \left[\frac{\frac{1}{4}}{x - 1} + \frac{-\frac{1}{4}}{x + 1} + \frac{\frac{1}{2}}{(x - 1)^2}\right]\mathrm{d}x = \underline{\frac{1}{4}\ln|x - 1| - \frac{1}{4}\ln|x + 1| - \frac{1}{2(x + 1)} + \text{[chybí v originálu]}}$$

(3) $\int \frac{5}{(2x - 3)^7}\,\mathrm{d}x$: jde o integraci parciálního zlomku.

$$I = \left| \begin{array}{l} 2x - 3 = t \\ 2\,\mathrm{d}x = \mathrm{d}t, \quad \mathrm{d}x = \frac{1}{2}\mathrm{d}t \end{array} \right| = \frac{5}{2}\int t^{-7}\,\mathrm{d}t = \frac{5}{2}\cdot\frac{t^{-6}}{-6} = \underline{-\frac{5}{12}\cdot\frac{1}{(2x - 3)^6} + c}$$