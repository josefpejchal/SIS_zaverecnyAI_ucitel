---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 6
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
Dostali jsme tak nekonečně mnoho řešení tvaru

$$
(x_1, x_2) = (-t, t) = t(-1, 1), \quad t \in \mathbb{R}.
$$

Vlastní vektory příslušné k vlastní hodnotě $\lambda_2 = -1$ jsou tedy všechny reálné násobky vektoru $(-1, 1)$.

## Příklad 1.2

Určete vlastní hodnoty a vlastní vektory matice

$$
A = \begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}.
$$

**Řešení**: Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} -\lambda & 1 \\ -1 & -\lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává charakteristickou rovnici

$$
\lambda^2 + 1 = 0.
$$

Vyřešením této kvadratické rovnice dostaneme vlastní hodnoty $\lambda_1 = \sqrt{-1} = i$ a $\lambda_2 = -\sqrt{-1} = -i$.

Nyní budeme počítat vlastní vektory pro jednotlivé vlastní hodnoty. Pro $\lambda_1 = i$ má soustava lineárních rovnic (9) tvar

$$
\begin{pmatrix} -i & 1 \\ -1 & -i \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Úpravou rozšířené matice

$$
\left(\begin{array}{cc|c} -i & 1 & 0 \\ -1 & -i & 0 \end{array}\right)
$$

na schodovitý tvar (druhý řádek vynásobíme hodnotou $i$ a k tomu přičteme první řádek) dostaneme matici [překlep v originálu?]

$$
\left(\begin{array}{cc|c} -i & 1 & 0 \\ 0 & 0 & 0 \end{array}\right)
$$

jejíž hodnost je $h = 1$, což je menší než $n = 2$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na $n - h = 2 - 1 = 1$ parametru. První řádek výše uvedené matice dává

$$
-i \cdot x_1 + x_2 = 0 \Rightarrow x_2 = i \cdot x_1.
$$

Pokud položíme $x_1 = t \in \mathbb{C}$ jako parametr, tak dostaneme nekonečně mnoho řešení (tj. vlastních vektorů) tvaru

$$
(x_1, x_2) = (t, i \cdot t) = t(1, i), \quad t \in \mathbb{C}.
$$

Pro $\lambda_2 = -i$ analogicky spočteme nekonečně mnoho vlastních vektorů tvaru

$$
(x_1, x_2) = t(1, -i), \quad t \in \mathbb{C}.
$$

Matice $A$ je tedy příkladem reálné matice, která má komplexní vlastní hodnoty i komplexní vlastní vektory.