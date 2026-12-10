---
zdroj: 1M_Prednaska_03_SoustavyLinearnichRovnic_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Soustavy Linearnich Rovnic
---
# Příklad 3.2 (transcribed as heading per rules)

## Příklad 3.2.

Řešte výše uvedenou soustavu pomocí inverzní matice $A^{-1}$.

$$
\begin{aligned}
2x - 3y &= 4 \\
5x + 7y &= -9
\end{aligned}
$$

Vyjde $X = \frac{1}{29}$, $y = -\frac{38}{29}$.

[překlep v originálu?]

## Poznámka 3.3.

Cramerovo pravidlo je výhodné použít tehdy, když nepotřebujeme znát všechny neznámé, nebo pokud jsou koeficienty rovnice výrazy.

## Příklad 3.3.

$$
\begin{aligned}
x \cdot \tan\alpha + y &= \sin(\alpha+\beta) \\
x - y\tan\alpha &= \cos(\alpha+\beta)
\end{aligned}
$$

$$
|A| = \begin{vmatrix} \tan\alpha & 1 \\ 1 & -\tan\alpha \end{vmatrix} = -\tan^2\alpha - 1 = -\frac{\sin^2\alpha}{\cos^2\alpha} - 1 = \frac{-1}{\cos^2\alpha}
$$

$$
|D_1| = \begin{vmatrix} \sin(\alpha+\beta) & 1 \\ \cos(\alpha+\beta) & -\tan\alpha \end{vmatrix} = -\tan\alpha \cdot \sin(\alpha+\beta) - \cos(\alpha+\beta) =
$$

$$
= \frac{-\sin\alpha(\sin\alpha\cos\beta+\cos\alpha\sin\beta)-\cos\alpha(\cos\alpha\cos\beta-\sin\alpha\sin\beta)}{\cos\alpha} = \frac{-\sin^2\alpha\cos\beta-\cos^2\alpha\cos\beta}{\cos\alpha} = -\frac{\cos\beta}{\cos\alpha}
$$

Tedy

$$
x = \frac{|D_1|}{|A|} = \cos\alpha\cos\beta
$$

## Definice 3.2.

$n$-rozměrným vektorem rozumíme uspořádanou $n$-tici čísel.

$$
\vec{u} = (u_1, \dots, u_n)
$$

Sčítání vektorů: $\vec{v} = (v_1, \dots, v_n)$, $\vec{u} + \vec{v} = (u_1 + v_1, \dots, u_n + v_n)$

Násobení vektorů skalárem: $C \cdot \vec{u} = (C \cdot u_1, \dots, C \cdot u_n)$, $C \in \mathbb{R}$.

## Definice 3.3.

Nechť $\vec{u_1}, \dots, \vec{u_k}$ jsou vektory, $C_1, \dots, C_u \in \mathbb{R}$. Vektor $\vec{v} = C_1\vec{u_1} + \dots + C_u\vec{u_k}$ nazýváme lineární kombinací vektorů $\vec{u_1}, \dots, \vec{u_k}$.

[překlep v originálu?] (v definici je $C_u$ místo $C_k$)

## Příklad 3.4.

$\vec{u_1} = (3, -1, 4, 0)$, $\vec{u_2} = (0, 1, -1, 1)$, $\vec{u_3} = (1, 1, -1, 1)$, $C_1 = 1$, $C_2 = -1$, $C_3 = 5$.

Pak $\vec{v} = (C_1\vec{u_1} + C_2\vec{u_2} + C_3\vec{u_3} = (3, -1, 4, 0) + (0, -1, 1, -1) + (5, 5, -5, 5) = (8, 3, 0, 4)$

## Definice 3.4.

Řekneme, že k vektorům $\vec{u_1}, \dots, \vec{u_k}$ je lineárně závislých, pokud lze jeden z nich vyjádřit jako lineární kombinaci ostatních. V opačném případě se tyto vektory nazývají lineárně nezávislé.

[překlep v originálu?] (věta "je lineárně závislých" – v originále je "lineárně závislých")

## Příklad 3.5.

$\vec{u_1} = (2, -1, 3, 0)$, $\vec{u_2} = (1, 1, 1, 1)$, $\vec{u_3} = (4, 1, 5, 2)$.

Tyto vektory jsou lineárně závislé, neboť $\vec{u_3} = 1 \cdot \vec{u_1} + 2 \cdot \vec{u_2}$.

## Věta 3.3.

1. Obsahuje-li posloupnost $\vec{u_1}, \dots, \vec{u_k}$ dva stejné vektory, tak je lineárně závislá.
2. Je-li v posloupnosti $\vec{u_1}, \dots, \vec{u_k}$ jeden vektor násobkem druhého, tak je tato posloupnost lineárně závislá.
3. $\vec{u_1} = (1, 0, 0, \dots, 0)$, $\vec{u_2} = (0, 1, 0, \dots, 0)$, $\dots$, $\vec{u_n} = (0, 0, 0, \dots, 1)$ je lineárně nezávislá posloupnost vektorů.

## Poznámka 3.4.

Je-li $A$ matice typu $(m/n)$, tak její řádky jsou vlastně vektory. Těchto vektorů je $m$.

## Definice 3.5.

Hodností matice $A$ rozumíme maximální počet lineárně nezávislých řádků této matice. Značíme $h(A)$.