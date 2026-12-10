---
zdroj: 1M_Prednaska_10_Posloupnosti_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Posloupnosti
---
(3) *Součin nulové a ohraničené posloupnosti je ohraničená posloupnost, tj. je-li* $\lim a_n = 0$, $\{\lim\}$ *je ohraničená, pak* $\lim(a_n \cdot \lim) = 0$ [překlep v originálu?]

## Příklad 10.3.

1. $\{n^2 + 2n - 5\} \to \infty$
2. $\lim \dfrac{2n}{n-1} = \lim \dfrac{2}{1-\frac{1}{n}} = 2$
3. $\lim \dfrac{n^2}{n+2} = \infty$
4. $\lim \dfrac{n^2+1}{n^3+5n-7} = 0$
5. $\lim \dfrac{1+(-1)^n}{2}$ neexistuje
6. $\lim \dfrac{n+(-1)^n}{n-(-1)^n} = 1$
7. $\lim 5^{\frac{1}{n}} = 1$

## Příklad 10.4.

Udělejte příklady posloupností, proněž $\lim a_n = \lim(\text{[chybí v originálu]}) = \infty$, ale $\lim(a_n(\text{[chybí v originálu]}))$.

(a) $+\infty$, (b) $-\infty$, (c) $a \in \mathbb{R}$, (d) neexistuje

## Příklad 10.5.

Udělejte příklady posloupností, pro něž $\lim a_n = 0$, $\lim(\text{[chybí v originálu]}) = \infty$, ale $\lim(a_n \cdot (\text{[chybí v originálu]}))$

(a) $+\infty$, (b) $0$, (c) $a \in \mathbb{R}$, (d) neexistuje

## Věta 10.2.

*(O 3 posloupnostech).* Buďte $\{a_n\}$, $\{\lim\}$, $\{c_n\}$ posloupnosti a nechť od jistého indexu $n_0$ počínaje platí $a_n \leq \lim \leq c_n$. Platí-li $\lim a_n = \lim c_n = a$, pak platí i $\lim(\text{[chybí v originálu]}) = a$.

## Příklad 10.6.

$\lim \dfrac{n^n}{n!}$

$$\frac{n^n}{n^{n-1}} < \frac{n^n}{n!} < n^n \Rightarrow \lim a_n = \infty$$

$n! = n \cdot (n-1) \cdot (n-2) \cdots 2 \cdot 1$

$n! < n \cdot n \cdot n \cdots n = n^{n-1}$

Tedy $n! < n^{n-1} \Rightarrow \dfrac{1}{n^{n-1}} < \dfrac{1}{n!}$

(Za D.ú.) $\lim \dfrac{2^n}{n!} = 0$

## Věta 10.3.

Platí: Posloupnost $\left\{\left(1+\frac{1}{n}\right)^n\right\}$ je konvergentní. Definujeme $e = \lim \left(1+\frac{1}{n}\right)^n$ (Eulerova konstanta, $e = 2,71828\ldots$). Jde o transcendentní číslo (není kořen žádné algebraické rovnice s celými koeficienty).

## Poznámka 10.3.

„Výpočet" limity na kalkulačce: dosadím $n = 10$, $n = 100$, $n = 1000, \ldots$