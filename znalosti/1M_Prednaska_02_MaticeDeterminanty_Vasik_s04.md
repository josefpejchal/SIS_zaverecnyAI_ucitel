---
zdroj: 1M_Prednaska_02_MaticeDeterminanty_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Matice Determinanty
---
# Determinanty

## Příklad 2.13.
Řešte rovnici

$$\begin{vmatrix} x-2 & 4 \\ x+4 & 1 \end{vmatrix} = 0 \qquad [x=-6]$$

## Definice 2.8.
Nechť $A=(a_{ij})$ je čtvercová matice řádu $n$. Označíme $A_{kl}$ čtvercovou maticí stupně $(n-1)$ vzniklou z $A$ vynecháním $k$-tého řádu a $l$-tého stupně.

## Příklad 2.14.

$$A=\begin{pmatrix} 0 & 3 & 2 & 1 \\ 4 & -1 & 5 & 3 \\ 3 & 1 & -3 & 5 \\ 7 & 8 & 1 & 0 \end{pmatrix}$$

$$A_{13}=\begin{pmatrix} 4 & -1 & 3 \\ 3 & 1 & 5 \\ 7 & 8 & 0 \end{pmatrix}, \quad A_{32}=\begin{pmatrix} 0 & 2 & 1 \\ 4 & 5 & 3 \\ 7 & 1 & 0 \end{pmatrix}$$

## Věta 2.4. (Výpočet determinantu rozvojem dle k-tého řádku)
Nechť

$$A=\begin{pmatrix} A_{11} & A_{12} & \dots & A_{1n} \\ \vdots & & & \\ A_{k1} & A_{k2} & \dots & A_{kn} \\ \vdots & & & \\ A_{n1} & A_{n2} & \dots & A_{nn} \end{pmatrix}$$

je čtvercová matice řádu $n$.

Pak $|A| = a_{k1}\cdot |A_{k1}|\cdot(-1)^{k+1} + a_{k2}\cdot |A_{k2}|\cdot(-1)^{k+2} + \dots + a_{kn}\cdot |A_{kn}|\cdot(-1)^{k+n}$

## Příklad 2.15.

$$A=\begin{pmatrix} 1 & 2 & -1 & 3 \\ -2 & 0 & 0 & 2 \\ -1 & 1 & 0 & 4 \\ 2 & 3 & 0 & -1 \end{pmatrix}$$

(a) dle 2. řádku:

$$|A| = (-2)\cdot\begin{vmatrix} 2 & -1 & 3 \\ 1 & 0 & 4 \\ 3 & 0 & -1 \end{vmatrix}\cdot(-1)^{2+1} + 2\cdot\begin{vmatrix} 1 & 2 & -1 \\ -1 & 1 & 0 \\ 2 & 3 & 0 \end{vmatrix}\cdot(-1)^{2+4} = 2\cdot(-13) + 2\cdot 5 = \underline{-16}$$

(b) dle 3. sloupce:

$$|A| = (-1)\cdot\begin{vmatrix} -2 & 0 & 2 \\ -1 & 1 & 4 \\ 2 & 3 & -1 \end{vmatrix} = -16$$

## Poznámka 2.4.
V praxi počítáme determinant rozvojem dle toho řádku sloupce, kde je nejvíce nul.

## Věta 2.5. (Vlastnosti determinantů)

(a) $|A| = |A^T|$ neboli transponováním se hodnota determinantu nemění.

(b) Nechť v matici $A$ jsou 2 řádky stejné. Pak $|A| = 0$.

(c) Nechť matice $B$ vznikne z matice $A$ vynásobením nej. řádku číslem $C$. Pak $|B| = C\cdot|A|$

(d) Determinant matice se nezmění, přičteme-li k nějakému jejímu řádku násobek jiného řádku.

(e) Výměnou dvou řádků se změní znaménko determinantu matice.

(f) Vlastnosti (b), (c), (d), (e) platí i pro sloupce.