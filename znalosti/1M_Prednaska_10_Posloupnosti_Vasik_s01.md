---
zdroj: 1M_Prednaska_10_Posloupnosti_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Posloupnosti
---
# 10 Posloupnosti.

## Příklad 10.1.

Řešte nerovnici $|x-5|<3$.

$|a_n-a|<\mathbb{E} \Rightarrow a_n \in (a-\mathbb{E}, a+\mathbb{E})$

ad. I. $x \in (-\infty, 5\rangle$: $\quad -(x-5)<3,\ -x+5<3,\ x>2$

ad. II. $x \in (5, \infty)$: $\quad x-5<3,\ x<8$

**Poznámka 10.1.** Nerovnice $|x-a|<b$ má řešení $x \in (b-a, b+a)$

## Definice 10.1.

Posloupností rozumíme takovou funkci, pro niž platí $\mathrm{D}f=\mathbb{N}$. Tedy $f:\mathbb{N}\to\mathbb{R}$, $f(n)=a_n$, značíme $f_n$...člen posloupnosti $\{a_n\}$.

## Příklad 10.2.

$\{\frac{1}{n}\},\ \{n^2\},\ \{(-1)^{n-1}\},\ \{(1+\frac{1}{n})^n\}$.

**Poznámka 10.2.** U posloupností $\{a_n\}$ umíme najít 6. člen dosazením $n=6$, obecně umíme najít $n$-tý člen dosazením libovolného konečného $n$. Jediný problém: chování posloupnosti pro $n \to \infty$...limita posloupnosti.

## Definice 10.2.

Řekneme, že posloupnost $\{a_n\}$ má limitu $a \in \mathbb{R}$ a píšeme $\lim_{n\to\infty} a_n = a$, $a_n \to a$ právě když ke každému $\mathbb{E} \in \mathbb{R}$, $\mathbb{E} > 0$ existuje index $n_0 \in \mathbb{N}$, že pro $n \geq n_0$ platí $|a_n-a|<\mathbb{E}$. Posloupnost, která má limita $a \in \mathbb{R}$ se nazývá konvergentní. Podmínka $|a_n-a|<\mathbb{E}$ znamená, že $a_n \in (a-\mathbb{E}, a+\mathbb{E})$. Tedy členy posloupnosti ležící od jistého indexu $n_0$ v pásu $(a-\mathbb{E}, a+\mathbb{E})$. Na příklad vlevo je $n_0=3$. Čím je $\mathbb{E}$ menší, tím je $n_0$ větší.

## Definice 10.3.

Řekneme, že posloupnost $\{a_n\}$ má nevlastní limitu $\infty$, $\lim a_n = \infty$ právě když $\forall h \in \mathbb{R}$ existuje $n_0 \in \mathbb{N}$ že pro $n \geq n_0$ platí $a_n > h$. Podobně definujeme nevlastní limitu $-\infty$ ($a_n < h$).

Posloupnost $a_n$

$\lim a_n = a \in \mathbb{R}$...konvergentní

$\lim a_n = \pm\infty$...disvergentní (konverguje $k \pm \infty$)

$\lim a_n$ neexistuje...oscilující

**Příklady** (Důležité umět!)

(a) $\{\frac{1}{n}\},\ \{1+\frac{1}{n}\},\ \left\{\frac{(-1)^n}{n}\right\}$

(b) $\{n\},\ \{-n\},\ \{n^2\},\ \{(\frac{n}{2})\}$

(c) $\{(-1)^{n-1}\}$

## Věta 10.1.

(1) Libovolná posloupnost má nejvýše jednu limitu.

(2) Každá konvergentní posloupnost je ohraničená.