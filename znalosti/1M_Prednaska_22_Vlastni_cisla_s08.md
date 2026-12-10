---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 8
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
Úpravou rozšířené matice

$$
\left(\begin{array}{ccc|c}
2 & -3 & 1 & 0\\
1 & -2 & 1 & 0\\
1 & -3 & 2 & 0
\end{array}\right)
$$

na schodovitý tvar dostaneme matici

$$
\left(\begin{array}{ccc|c}
2 & -3 & 1 & 0\\
0 & 1 & -1 & 0\\
0 & 0 & 0 & 0
\end{array}\right)
$$

jejíž hodnost je $h = 2$, což je menší než $n = 3$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na $n-h = 1$ parametru. Položíme-li $x_3 = t$, $t \in \mathbb{R}$, tak druhý řádek výše uvedené matice dává

$$
x_2 - t = 0 \Rightarrow x_2 = t, \quad t \in \mathbb{R}.
$$

Dosazením takto vypočtených neznámých $x_2$ a $x_3$ do první rovnice pak dostaneme

$$
2x_1 - 3t + t = 0 \Rightarrow x_1 = t.
$$

Dostali jsme tak nekonečně mnoho řešení

$$
(x_1, x_2, x_3) = (t, t, t) = t \cdot (1, 1, 1), \quad t \in \mathbb{R}.
$$

Vlastní vektory příslušné k vlastní hodnotě $\lambda_1 = 0$ jsou tedy všechny reálné násobky vektoru $(1, 1, 1)$.

Pro $\lambda_{2,3} = 1$ má soustava lineárních rovnic (6) tvar

$$
\left(\begin{array}{ccc}
1 & -3 & 1\\
1 & -3 & 1\\
1 & -3 & 1
\end{array}\right)\cdot
\left(\begin{array}{c}
x_1\\
x_2\\
x_3
\end{array}\right)=
\left(\begin{array}{c}
0\\
0\\
0
\end{array}\right).
$$

Úpravou rozšířené matice

$$
\left(\begin{array}{ccc|c}
1 & -3 & 1 & 0\\
1 & -3 & 1 & 0\\
1 & -3 & 1 & 0
\end{array}\right)
$$

na schodovitý tvar dostaneme matici

$$
\left(\begin{array}{ccc|c}
1 & -3 & 1 & 0\\
0 & 0 & 0 & 0\\
0 & 0 & 0 & 0
\end{array}\right)
$$

jejíž hodnost je $h = 1$, což je menší než $n = 3$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na $n - h = 2$ parametrech. Položíme-li $x_2 = r$, $x_3 = s$, $r, s \in \mathbb{R}$, tak první řádek výše uvedené matice dává

$$
x_1 - 3r + s = 0 \Rightarrow x_1 = 3r - s, \quad r, s \in \mathbb{R}.
$$

Dostali jsme tak nekonečně mnoho vlastních vektorů tvaru

$$
(x_1, x_2, x_3) = (3r - s, r, s) = r \cdot (3, 1, 0) + s \cdot (-1, 0, 1), \quad r, s \in \mathbb{R}.
$$