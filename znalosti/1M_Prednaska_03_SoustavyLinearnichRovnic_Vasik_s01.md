---
zdroj: 1M_Prednaska_03_SoustavyLinearnichRovnic_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Soustavy Linearnich Rovnic
---
# 3 Soustavy lineárních rovnic.

## Definice 3.1.

Systém rovnic

$$
\begin{aligned}
a_{11}x_1 + a_{12}x_2 + \dots + a_{1n}x_n &= b_1 \\
a_{21}x_1 + a_{22}x_2 + \dots + a_{2n}x_n &= b_2 \\
\vdots \\
a_{m1}x_1 + a_{m2}x_2 + \dots + a_{mn}x_n &= b_m
\end{aligned}
\tag{1}
$$

kde $m, n \in \mathbb{N}$, $a_{ij} \in \mathbb{R}$, $b_i \in \mathbb{R}$.

Nazýváme soustavu $m$ lineárních rovnic o $n$ neznámých. Prvky $a_{ij}$ nazýváme konstanty, prvky $b_j$ absolutní členy. Řešením soustavy (1) rozumíme každou soustavu $(\alpha_1, \dots, \alpha_n)$ reálných čísel takovou, že po dosazení $\alpha_i$ za $x_i$ budou splněny rovnice (1). Matici

$$
A = \begin{pmatrix} a_{11} & \dots & a_{1n} \\ \vdots & & \vdots \\ a_{m1} & \dots & a_{mn} \end{pmatrix}
$$

nazýváme maticí systému, vektor $x = (x_1, \dots, x_n)$ vektorem neznámých, vektor $b = (b_1, \dots, b_m)$ [chybí v originálu] vektorem stran, matici

$$
\overline{A} = \left(\begin{array}{ccc|c} a_{11} & \dots & a_{1n} & b_1 \\ \vdots & & \vdots & \vdots \\ a_{m1} & \dots & a_{mn} & b_m \end{array}\right)
$$

rozšířenou maticí.

## Poznámka 3.1.

Maticový zápis soustavy (1): $A \cdot x^T = b^T$

## Poznámka 3.2.

Příklad nelineární soustavy rovnic

## Věta 3.1. (Řešení soustavy rovnic pomocí inverzní matice)

Nechť $A \cdot x^T = b^T$ je soustava lineárních rovnic (1), kde $m = n$. Nechť $|A| \neq 0$. Pak $X^T = A^{-1} \cdot b^T$.

*Důkaz.* $A \cdot X^T = b^T$, vynásobíme celou rovnost zleva maticí $A^{-1}$. $\square$

## Věta 3.2. (Cramerovo pravidlo)

Nechť je dán systém rovnic (1), kde $m = n$, $|A| \neq 0$. Pak systém (1) má právě jedno řešení

$$
X_1 = \frac{|D_1|}{|A|}, \; x_2 = \frac{|D_2|}{|A|}, \; \dots, \; X_n = \frac{|D_n|}{|A|}
$$

kde $D_i$ je matice vzniklá z matice $A$ nahrazením $i$-tého sloupce sloupcem absolutních členů. [překlep v originálu?]

## Příklad 3.1.

$$
\begin{aligned}
x + 3y + z &= 5 \\
3x + 2y - 4z &= 8 \\
5y + 3z &= 1
\end{aligned}
$$

Pak

$$
A = \begin{pmatrix} 1 & 3 & 1 \\ 3 & 2 & -4 \\ 0 & 5 & 3 \end{pmatrix}, \quad D_1 = \begin{pmatrix} 5 & 3 & 1 \\ 8 & 2 & -4 \\ 1 & 5 & 3 \end{pmatrix}, \quad D_2 = \begin{pmatrix} 1 & 5 & 1 \\ 3 & 8 & -4 \\ 0 & 1 & 3 \end{pmatrix},
$$

$$
D_3 = \begin{pmatrix} 1 & 3 & 5 \\ 3 & 2 & 8 \\ 0 & 5 & 1 \end{pmatrix}.
$$

Spočteme $|A| = 14$, $|D_1| = 84$, $|D_2| = -14$, $|D_3| = 28$.

Pak $X = \frac{84}{14} = \underline{6}$, $y = -\frac{14}{14} = \underline{-1}$, $z = \frac{28}{14} = \underline{2}$.

Proveďte zkoušku dosazením.