---
zdroj: 1M_Prednaska_02_MaticeDeterminanty_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Matice Determinanty
---
## Příklad 2.5

$A = \begin{pmatrix} 5 & 2 & -3 \end{pmatrix}$, $B = \begin{pmatrix} 2 \\ -1 \\ 4 \end{pmatrix}$; $A \cdot B = \begin{pmatrix} -4 \end{pmatrix}$,

$$B \cdot A = \begin{pmatrix} 10 & 4 & -6 \\ -5 & -2 & 3 \\ 20 & 8 & -12 \end{pmatrix}$$

Tedy násobení matic není obecně komutativní, tj. $A \cdot B \neq B \cdot A$

## Příklad 2.6

Matematickou indukcí dokažte, že pro $A = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$, $n \in \mathbb{N}$ platí

$$A^n = \begin{pmatrix} 1 & n \\ 0 & 1 \end{pmatrix}$$

**Speciální matice**

nulová $0$, jednotková $E$
čtvercová, obdélníková, řádkový vektor, sloupcový vektor
symetrická $A = A^T$, antisymetrická $A = -A^T$
diagonální, horní(dolní) trojúhelníková.

## Věta 2.1 (vlastnosti součtu matic)

(1) $A + B = B + A$
(2) $A + 0 = 0 + A = A$
(3) $A + (-A) = (-A) + A = 0$
(4) $A + (B + C) = (A + b) + C$ [překlep v originálu?]

## Věta 2.2 (vlastnosti součinu matic)

(1) $A \cdot E = E \cdot A = A$
(2) $A \cdot 0 = 0 \cdot A = 0$
(3) $A \cdot (B + C) = A \cdot B + A \cdot C$
(4) $(A \cdot B)^T = B^T \cdot A^T$

## Poznámka 2.1

Násobení matic není obecně komutativní, tj. neplatí obecně $A \cdot B = B \cdot A$. Dále, z rovnosti $A \cdot B = 0$ obecně neplyne, že $A = 0$ nebo $B = 0$.

## Příklad 2.7

Nechť $A = \begin{pmatrix} \cos\varphi & \sin\varphi \\ -\sin\varphi & \cos\varphi \end{pmatrix}$, $B = \begin{pmatrix} \cos\varphi & \sin\varphi \\ \sin\varphi & -\cos\varphi \end{pmatrix}$

Pro které $\varphi$ platí $A \cdot B = B \cdot A$? $[\varphi = k\pi, \; k \in \mathbb{Z}]$.

## Definice 2.5

Permutací $n$ prvků rozumíme každou uspořádanou $n$-tici utvořenou z těchto prvků.

## Věta 2.3

Počet permutací z $n$ prvků je $n!$