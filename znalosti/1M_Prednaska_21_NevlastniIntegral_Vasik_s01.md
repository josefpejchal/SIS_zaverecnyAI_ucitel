---
zdroj: 1M_Prednaska_21_NevlastniIntegral_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Nevlastni Integral
---
# 21 Nevlastní integrál.

Jak definovat $\int_a^\infty f(x)\,\mathrm{d}x$? Jak definovat $\int_a^b f(x)\,\mathrm{d}x$ není-li $f$ ohraničená? [Obrázky]

## Definice 21.1.
Nechť $a \in \mathbb{R}$, $f$ je funkce definovaná na $\langle a, \infty)$ taková, že $\int_a^t f(x)\,\mathrm{d}x$ existuje pro libovolné $t \in \mathbb{R}$, $t > a$. Existuje-li vlastní limita $\lim_{t\to\infty} \int_a^t f(x)\,\mathrm{d}x$, tak řekneme, že [nevlastní integrál] $\int_a^\infty f(x)\,\mathrm{d}x$ [konverguje] a klademe $\int_a^\infty f(x)\,\mathrm{d}x = \lim_{t\to\infty} \int_a^t f(x)\,\mathrm{d}x$. V opačném případě říkáme, že $\int_a^\infty f(x)\,\mathrm{d}x$ [diverguje].

## Poznámka 21.1.
Analogicky definujeme nevlastní integrál $\int_{-\infty}^a f(x)\,\mathrm{d}x$.

## Definice 21.2.
Nechť $f$ je funkce definovaná na $(-\infty, \infty)$ taková, že $\int_c^d f(x)\,\mathrm{d}x$ existuje pro libovolné $c, d \in \mathbb{R}$. Řekneme, že nevlastní integrál $\int_{-\infty}^\infty f(x)\,dx$ konverguje, právě když pro nějaké $a \in \mathbb{R}$ konvergují oba nevlastní integrály $\int_a^\infty f(x)\,\mathrm{d}x$, $\int_{-\infty}^a f(x)\,\mathrm{d}x$ a klademe $\int_{-\infty}^\infty f(x)\,\mathrm{d}x = \int_{-\infty}^a f(x)\,\mathrm{d}x + \int_a^\infty f(x)\,\mathrm{d}x$. Přitom $\int_{-\infty}^\infty f(x)\,\mathrm{d}x$ nezávisí na volbě $a \in \mathbb{R}$.

## Věta 21.1.
Nechť $\int_a^\infty f(x)\,\mathrm{d}x$ konverguje a nechť existuje $\lim_{x\to\infty} f(x) = C \in \mathbb{R}^*$. Pak $C = 0$.

## Věta 21.2.
Konverguje-li $\int_a^\infty |f(x)|\,\mathrm{d}x$, pak konverguje i $\int_a^\infty f(x)\,\mathrm{d}x$.

## Definice 21.3.
Řekneme, že $\int_a^\infty f(x)\,\mathrm{d}x$ konverguje [absolutně], pokud konverguje $\int_a^\infty |f(x)|\,\mathrm{d}x$.

## Definice 21.4.
Nechť $a, b \in \mathbb{R}$, $a < b$ a nechť $f$ je funkce definovaná na $\langle a, b)$. Řekneme, že $b$ je [singulární bod] funkce $f$, právě když $f$ není ohraničená na $\langle a, b)$, avšak $\int_a^t f(x)\,\mathrm{d}x$ existuje pro libovolné $t \in \mathbb{R}$, $a \leq t < b$.

## Definice 21.5.
Nechť $f$ je funkce definovaná na $\langle a, b)$ a nechť $b$ je jejím singulárním bodem. Existuje-li vlastní limita $\lim_{t\to b-} \int_a^t f(x)\,\mathrm{d}x$, řekneme, že nevlastní integrál $\int_a^b f(x)\,\mathrm{d}x$ konverguje a klademe $\int_a^b f(x)\,\mathrm{d}x = \lim_{t\to b-} \int_a^t f(x)\,\mathrm{d}x$. V opačném případě říkáme, že nevlastní integrál $\int_a^b f(x)\,\mathrm{d}x$ divergujeme.