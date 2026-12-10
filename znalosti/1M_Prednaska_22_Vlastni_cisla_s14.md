---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 14
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
## Příklad 1.8

Určete odmocninu matice $A$ ze zadání Příkladu 1.7.

*Řešení:*

Protože všechny vlastní hodnoty matice $A$ jsou kladné, tak podle Poznámky 1.11 její odmocnina existuje. Pak stačí dosadit hodnotu $k = \frac{1}{2}$ do matice vypočtené ve vzorci (15) a vyjde

$$
\sqrt{A} = A^{\frac{1}{2}} = \frac{1}{5} \begin{pmatrix} \sqrt{2} + 4 \cdot \sqrt{7} & -2 \cdot \sqrt{2} + 2 \cdot \sqrt{7} \\ -2 \cdot \sqrt{2} + 2 \cdot \sqrt{7} & 4 \cdot \sqrt{2} + \sqrt{7} \end{pmatrix}.
$$

## Příklad 1.9

Vypočtěte odmocninu matice

$$
A = \begin{pmatrix} 40 & 18 \\ 18 & 13 \end{pmatrix}.
$$

Výpočet proveďte podle vzorce (13) pro $k = \frac{1}{2}$.

*Řešení:*

**Ad (A)** Určení vlastních hodnot a vlastních vektorů:

Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} 40 - \lambda & 18 \\ 18 & 13 - \lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává charakteristickou rovnici

$$
\lambda^2 - 53\lambda + 196 = 0.
$$

Vyřešením této kvadratické rovnice dostaneme vlastní hodnoty $\lambda_1 = 49$ a $\lambda_2 = 4$. Obě tyto vlastní hodnoty jsou kladné, takže druhá odmocnina naší matice existuje.

Nyní budeme počítat vlastní vektory pro jednotlivé vlastní hodnoty. Pro $\lambda_1 = 49$ má soustava lineárních rovnic (9) tvar

$$
\begin{pmatrix} -9 & 18 \\ 18 & -36 \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Úpravou rozšířené matice

$$
\left(\begin{array}{cc|c} -9 & 18 & 0 \\ 18 & -36 & 0 \end{array}\right)
$$

na schodovitý tvar dostaneme matici

$$
\left(\begin{array}{cc|c} 1 & -2 & 0 \\ 0 & 0 & 0 \end{array}\right)
$$

jejíž hodnost je $h = 1$, což je menší než $n = 2$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na jednom parametru. Položíme-li $x_2 = t$, $t \in \mathbb{R}$, tak první řádek výše uvedené matice dává

$$
x_1 - 2t = 0 \Rightarrow x_1 = 2t, \quad t \in \mathbb{R}.
$$

Dostali jsme tak nekonečně mnoho řešení (vlastních vektorů) tvaru

$$
(x_1, x_2) = (2t, t) = t(2, 1), \quad t \in \mathbb{R}.
$$