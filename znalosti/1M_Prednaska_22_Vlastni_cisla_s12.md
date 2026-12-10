---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 12
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
(C) Vytvoříme matici $P$, jejíž sloupce jsou tvořeny vlastními vektory matice $A$.
(D) $k$-tou mocninu $A^k$ pak vypočteme podle vzorce (13).
(E) Je-li matice $A$ symetrická, tak můžeme vypočítat $A^k$ podle vzorce (14), kde sloupce matice $Q$ jsou tvořeny jednotkovými vlastními vektory matice $A$.

## Příklad 1.7.

Vypočtěte $k$-tou mocninu $A^k$ symetrické matice

$$
A=\begin{pmatrix} 6 & 2 \\ 2 & 3 \end{pmatrix}.
$$

Výpočet proveďte podle vzorce (13) a také podle vzorce (14).

*Řešení:*

**Ad (A)** Určení vlastních hodnot a vlastních vektorů:

Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} 6-\lambda & 2 \\ 2 & 3-\lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává charakteristickou rovnici

$$
\lambda^2 - 9\lambda + 14 = 0.
$$

Vyřešením této kvadratické rovnice dostaneme vlastní hodnoty $\lambda_1 = 2$ a $\lambda_2 = 7$.

Nyní budeme počítat vlastní vektory pro jednotlivé vlastní hodnoty. Pro $\lambda_1 = 2$ má soustava lineárních rovnic (9) tvar

$$
\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Úpravou rozšířené matice

$$
\left(\begin{array}{cc|c} 4 & 2 & 0 \\ 2 & 1 & 0 \end{array}\right)
$$

na schodovitý tvar dostaneme matici

$$
\left(\begin{array}{cc|c} 2 & 1 & 0 \\ 0 & 0 & 0 \end{array}\right),
$$

jejíž hodnost je $h = 1$, což je menší než $n = 2$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na jednom parametru. Položíme-li $x_2 = t$, $t \in \mathbb{R}$, tak první řádek výše uvedené matice dává

$$
2x_1 + t = 0 \Rightarrow x_1 = -\frac{1}{2}t, \quad t \in \mathbb{R}.
$$

Dostali jsme tak nekonečně mnoho řešení tvaru $(x_1, x_2) = \left(-\frac{1}{2}t, t\right) = t\left(-\frac{1}{2}, 1\right)$, $t \in \mathbb{R}$. Aby souřadnice vektoru nebyly zlomky, tak vynásobením konstantou $(-2)$ dostaneme množinu vlastních vektorů tvaru

$$
(x_1, x_2) = t(1, -2), \quad t \in \mathbb{R}.
$$

Pro druhou vlastní hodnotu $\lambda_2 = 7$ vypočteme analogicky množinu vlastních vektorů

$$
(x_1, x_2) = (2t, t) = t(2, 1), \quad t \in \mathbb{R}.
$$