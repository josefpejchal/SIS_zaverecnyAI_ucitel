---
zdroj: 1M_Prednaska_02_MaticeDeterminanty_Vasik.pdf
strana: 6
druh: teorie
obtiznost: 0
tema: Matice Determinanty
---
## Příklad 2.18.

$$A=\begin{pmatrix} 2 & 5 & 7 \\ 6 & 3 & 4 \\ 5 & -2 & -3 \end{pmatrix}$$

$$|A_{11}|=\begin{vmatrix} 3 & 4 \\ -2 & -3 \end{vmatrix}=-1, \quad |A_{12}|=\begin{vmatrix} 6 & 4 \\ 5 & -3 \end{vmatrix}=-38, \quad |A_{13}|=\begin{vmatrix} 6 & 3 \\ 5 & -2 \end{vmatrix}=-2 \text{ [překlep v originálu?]}$$

$$|A_{21}|=\begin{vmatrix} 5 & 7 \\ -2 & -3 \end{vmatrix}=-1, \quad |A_{22}|=\begin{vmatrix} 2 & 7 \\ 5 & -3 \end{vmatrix}=-41, \quad |A_{23}|=\begin{vmatrix} 2 & 5 \\ 5 & -2 \end{vmatrix}=-29$$

$$|A_{31}|=\begin{vmatrix} 5 & 7 \\ 3 & 4 \end{vmatrix}=-1, \quad |A_{32}|=\begin{vmatrix} 2 & 7 \\ 6 & 4 \end{vmatrix}=-34, \quad |A_{33}|=\begin{vmatrix} 2 & 5 \\ 6 & 3 \end{vmatrix}=-24$$

$$A_{*}=\begin{pmatrix} -1 & 38 & -27 \\ 1 & -41 & 29 \\ -1 & 34 & -24 \end{pmatrix}^{T}=\begin{pmatrix} -1 & 1 & -1 \\ 38 & -41 & 34 \\ -27 & 29 & -24 \end{pmatrix}, \quad |A|=-1, \quad A^{-1}=\begin{pmatrix} 1 & -1 & 1 \\ -38 & 41 & -34 \\ 27 & -29 & 24 \end{pmatrix}$$

## Příklad 2.19.

Proveďte zkoušku násobením [chybí v originálu] $A \cdot A^{-1} = A^{-1} \cdot A = E$.

Spočítejte dále $(A^{-1})^{-1}$.

## Příklad 2.20.

$$A=\begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix}, \quad |A|=1, \quad A^{-1}=\begin{pmatrix} \cos\alpha & \sin\alpha \\ -\sin\alpha & \cos\alpha \end{pmatrix}$$

## Příklad 2.21.

Řešte rovnici $X \cdot \begin{pmatrix} 3 & 2 \\ 1 & 3 \end{pmatrix} = \begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}$, kde $X$ je matice.

Řeš.: $A=\begin{pmatrix} 3 & 2 \\ 1 & 3 \end{pmatrix}$, $A^{-1}=\begin{pmatrix} 3/7 & -2/7 \\ -1/7 & 3/7 \end{pmatrix}$, $X=\begin{pmatrix} 1 & 1 \\ 1 & 2 \end{pmatrix}\cdot A^{-1}=\begin{pmatrix} 2/7 & 1/7 \\ 1/7 & 4/7 \end{pmatrix}$

## Příklad 2.22.

Dokažte, že k matici $A=\begin{pmatrix} 1 & 2 & 1 \\ 1 & -1 & 2 \\ 3 & 3 & 4 \end{pmatrix}$ neexistuje invertní matice.

Řeš.: $|A|=0$.

## Příklad 2.23.

$$A=\begin{pmatrix} a & b \\ c & d \end{pmatrix}, \quad A^{-1}=\frac{1}{ad-bc}\begin{pmatrix} d & -b \\ -c & a \end{pmatrix}$$