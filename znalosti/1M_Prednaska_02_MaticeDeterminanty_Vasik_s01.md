---
zdroj: 1M_Prednaska_02_MaticeDeterminanty_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Matice Determinanty
---
# 2 Matice a determinanty.

## Definice 2.1.
Maticí typu $m/n$ rozumíme obdélníkové schéma

$$
A=\begin{pmatrix}
A_{11} & A_{12} & \dots & A_{1n} \\
A_{21} & A_{22} & \dots & A_{2n} \\
\vdots & & & \\
A_{m1} & A_{m2} & \dots & A_{mn}
\end{pmatrix}
$$

$a_{ij}$ ... prvky matice A; $i$, $j$ ... indexy

Píšeme $A=(a_{ij})$ a říkáme, že matice $A$ typu $(m/n)$ má $m$ řádů a $n$ sloupců.

## Příklad 2.1.
$A=\begin{pmatrix} 5 & -3 & 1 \\ 1 & 2 & -5 \end{pmatrix}$ je matice typu 2/3. $\quad a_{21}=+1,\ a_{12}=-3$

## Definice 2.2.
(a) rovnosti matic: $A$, $B$ jsou téhož typu a $a_{ij}=b_{ij}$

(b) součtu matic $A$, $B$ téhož typu: $C=A+B$, $c_{ij}=a_{ij}+b_{ij}$

(c) součin čísla a matice: $B=c\cdot A$, $b_{ij}=c\cdot a_{ij}$

## Příklad 2.2.
$A=\begin{pmatrix} 1 & -3 & 2 \\ 0 & 4 & 1 \\ 1 & -1 & 0 \end{pmatrix}$, $B=\begin{pmatrix} 0 & 2 & -1 \\ 4 & -5 & 0 \\ 1 & -2 & 1 \end{pmatrix}$.

Vypočítejte $C=2A-5B=\begin{pmatrix} 2 & -16 & 9 \\ -20 & 33 & 2 \\ -3 & 8 & -5 \end{pmatrix}$

## Definice 2.3.
Nechť $A=(a_{ij})$ je matice typu $m/n$. **Transponovanou maticí** k matici rozumíme matici $A^T$ typu $n/m$, která má prvky $a_{ji}$.

## Příklad 2.3.
$A=\begin{pmatrix} 1 & -1 & 3 & 2 \\ 5 & 4 & 0 & 1 \end{pmatrix}$; $A^T=$?

## Definice 2.4.
Nechť $A=(a_{ij})$ je matice typu $m/n$, $B=(b_{ij})$ je typu $n/p$. Součinem $A\cdot B$ rozumíme matici $C$ typu $m/n$,

$$
c_{ij}=a_{i1}b_{1j}+a_{i2}b_{2j}+\dots+a_{in}b_{nj}
$$

<u>Podmínka:</u> počet sloupců matice $A$ = počet řádků matice $B$

## Příklad 2.4.
$A=\begin{pmatrix} 1 & 0 & 2 \\ -3 & 4 & -5 \end{pmatrix}$, $B=\begin{pmatrix} 6 & 2 & -1 & 8 & 5 \\ 0 & -1 & 3 & 7 & 9 \\ 4 & 5 & -6 & 0 & 1 \end{pmatrix}$,

$$
A\cdot B=\begin{pmatrix} 14 & 12 & -13 & 8 & 7 \\ -38 & -35 & 45 & 4 & 16 \end{pmatrix}
$$

Je [chybí v originálu], že součin $B\cdot A$ není definován.