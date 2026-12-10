---
zdroj: 1M_Prednaska_02_MaticeDeterminanty_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Matice Determinanty
---
# Permutace a determinant

## Definice 2.6.

Nechť $(p_1, ..., p_n)$ je nějaká permutace čísel $1, 2, ..., n$. Řekneme, že čísla $p_i$, $p_j$, kde $i < j$, tvoří v této permutaci **inverzi**, je-li $p_i > p_j$. Má-li permutace $(p_1, ..., p_n)$ lichý počet inverzí, potom o ní říkáme, že je [chybí v originálu].

## Příklad 2.8.

Určete počet inverzí v permutaci $(6, 4, 3, 5, 1, 2)$ a rozhodněte, zda je tato permutace sudá nebo lichá.

*Řeš.:*
$$
\begin{pmatrix} 1 & 2 & 3 & 4 & 5 & 6 \\ 6 & 4 & 3 & 5 & 1 & 2 \end{pmatrix}
$$
Inverze: $(6, 4), (6, 3), (6, 5), (6, 1), (6, 2), (4, 3), (4, 1), (4, 2), (3, 1), (3, 2), (5, 1), (5, 2)$

Počet inverzí je 12, permutace je sudá.

## Příklad 2.9.

Napište všechny permutace prvků $(1, 2, 3)$ a rozhodněte, která je sudá a která je lichá.

*Řeš.:* počet permutací je $3! = 6$

$(1, 2, 3)$...sudá, $(1, 3, 2)$...lichá, $(2, 1, 3)$...lichá, $(2, 3, 1)$...sudá, $(3, 2, 1)$...lichá, $(3, 1, 2)$...sudá

## Definice 2.7.

Nechť
$$
A = \begin{pmatrix} A_{11} & A_{12} & \dots & A_{1n} \\ A_{21} & A_{22} & \dots & A_{2n} \\ \vdots & & & \\ A_{31} & A_{32} & \dots & A_{3n} \end{pmatrix}
$$
je čtvercová matice řádu $n$. [překlep v originálu?]

Nechť $(p_1, ..., p_n)$ je libovolná permutace čísel $(1, ..., n)$. Utvořme součin $a_{1p_1}a_{2p_2}...a_{np_n}$ a vynásobme jej číslem $(-1)$, je-li tato permutace lichá. Je-li sudá, tak ponecháme součin beze změny. Součet všech takovýchto součinů $(n!)$ se nazývá **determinantem** matice $A$, značíme $|A|$ nebo $\det(A)$.

## Poznámka 2.2.

Determinant matice $A$ je tedy součet $n!$ součinů, kde v každém součinu se vyskytuje prvek z každého řádku a každého sloupce právě jednou a kde znaménko je závislé na pořadí sloupcových indexů (tj. druhých).

## Příklad 2.10.

Odvoďte vzorec pro výpočet determinantu matice 2. řádu
$$
A = \begin{pmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{pmatrix}
$$
Permutace čísel $1, 2$ jsou: $(1, 2)$...sudá, $(2, 1)$...lichá.

Tedy $|A| = a_{11}a_{22} - a_{12}a_{21}$

## Příklad 2.11.

Odvoďte
$$
\begin{vmatrix} a_{11} & a_{12} & a_{13} \\ a_{21} & a_{22} & a_{23} \\ a_{31} & a_{32} & a_{33} \end{vmatrix} = a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-[\text{chybí v originálu}]
$$

## Poznámka 2.3.

Sarusovo pravidlo pro výpočet determinantu $|A|$ pro $n = 1$, $n = 2$, $n = 3$.

## Příklad 2.12.

$$
|-5| = -5
$$

$$
\begin{vmatrix} 3 & 2 \\ 5 & 4 \end{vmatrix} = 2, \qquad \begin{vmatrix} \sqrt{a} & -1 \\ a & \sqrt{a} \end{vmatrix} = 2a, \qquad \begin{vmatrix} \sin x & \cos x \\ -\cos x & \sin x \end{vmatrix} = 1, \qquad \begin{vmatrix} \cos x & \sin x \\ \sin x & \cos x \end{vmatrix} = \cos 2x
$$

$$
\begin{vmatrix} 3 & -2 & 4 \\ -1 & 5 & 3 \\ 2 & -4 & -3 \end{vmatrix} = -45 - 12 + 16 - 40 + 6 + 36 = -39
$$

$$
\begin{vmatrix} a & 1 & a \\ -1 & a & 1 \\ a & -1 & a \end{vmatrix} = 4a
$$