---
zdroj: 1M_Prednaska_02_MaticeDeterminanty_Vasik.pdf
strana: 5
druh: teorie
obtiznost: 0
tema: Matice Determinanty
---
(g) $|A \cdot B| = |A| \cdot |B|$ (tzv. Camlyova věta). [překlep v originálu?]

(h) Determinant trojúhelníkové matice = součinu prvků na hlavní diagonále.

*Umět dokázat u zkoušky:* (b), (c), (e)

## Příklad 2.16.

$$
\begin{vmatrix} 3 & 1 & 1 & -1 \\ 2 & 1 & 0 & 1 \\ 4 & 2 & -3 & 5 \\ 6 & 1 & -2 & 0 \end{vmatrix}
=
\left\{\begin{array}{c}
\text{1.řádek vynásobený 3} \\
\text{přičtu k 3.řádku,} \\
\text{1. řádek vynásobený 2} \\
\text{přičtu k 4. řádku}
\end{array}\right\}
=
\begin{vmatrix} 3 & 1 & \boxed{1} & -1 \\ 2 & 1 & 0 & 1 \\ 13 & 5 & 0 & 2 \\ 12 & 3 & 0 & -2 \end{vmatrix}
= 1 \cdot \begin{vmatrix} 2 & 1 & 1 \\ 13 & 5 & 2 \\ 12 & 3 & -2 \end{vmatrix}.
$$

$(-1)([\text{chybí v originálu}])$

## Poznámka 2.5.

Předchozí příklad ukazuje na obecnou metodu: řádky (sloupce) násobíme vhodnými čísly a přičítáme k jiným řádkům (sloupcům), abychom v něj. řádku (sloupci) dostali co nejvíce nul. Determinant pak rozvineme dle tohoto řádku.

## Definice 2.9.

Čtvercová matice $A$ se nazývá regulární, je-li $|A| \neq 0$. Je-li $|A| = 0$, tak se $A$ nazývá singulární.

## Definice 2.10.

Nechť $A$, $B$ jsou čtvercové matice řádu $n$. Řekneme, že $B$ je inverzní maticí k matici $A$, jestliže $A \cdot B = B \cdot A = E$. Značíme $B = A^{-1}$!

## Definice 2.11.

Analogie $x \cdot \frac{1}{x} = \frac{1}{x} \cdot x = 1$. Čili $x \cdot x^{-1} = x^{-1} \cdot x = 1$.

## Věta 2.6. (Vlastnosti inverzní matice)

1. K matici $A$ existuje inverzní matice $\Leftrightarrow$ $A$ je regulární, tj. $|A| \neq 0$.
2. $(A^{-1})^{-1} = A$
3. $(A \cdot B)^{-1} = B^{-1} \cdot A^{-1}$
4. $|A^{-1}| = |A|^{-1}$

## Poznámka 2.6.

Z (2) plyne, že k ověření toho, zda matice $B$ je inverzní maticí k $A$ stačí ověřit jednu z rovností $A \cdot B = E$, $B \cdot A = E$.

## Příklad 2.17.

Nechť $A \cdot B = E$. Dokážeme, že $B \cdot A = E$.

Cauchyova věta o determinantech dává $|A \cdot B| = |A| \cdot |B| = |E| = 1$, odkud $|A| \neq 0$, $|B| \neq 0$. Protože $|B| \neq 0$, tak existuje matice $C$ taková, že $B \cdot C = E$. Vynásobíme tuto rovnost zleva maticí $A$: $A \cdot (B \cdot C) = A \cdot E$; asociativní zákon dává $\underbrace{(A \cdot B)}_{E} \cdot C = A \Rightarrow C = A$.

## Věta 2.7. (Praktický výpočet inverzní matice pomocí determinantů)

Nechť $|A| \neq 0$. Sestavme matici

$$
A^* = \begin{pmatrix}
(-1)^{1+1}|A_{11}| & (-1)^{1+2}|A_{12}| & \dots & (-1)^{1+n}|A_{1n}| \\
(-1)^{2+1}|A_{21}| & (-1)^{2+2}|A_{22}| & \dots & (-1)^{2+n}|A_{2n}| \\
\vdots & & & \\
(-1)^{n+1}|A_{n1}| & (-1)^{n+2}|A_{n2}| & \dots & (-1)^{n+n}|A_{nn}|
\end{pmatrix}^T
$$

(tzv. adjungovaná matice)

Pak $A^{-1} = \frac{1}{|A|} \cdot A^*$.