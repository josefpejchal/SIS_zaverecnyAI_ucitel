---
zdroj: 1M_Prednaska_03_SoustavyLinearnichRovnic_Vasik.pdf
strana: 6
druh: teorie
obtiznost: 0
tema: Soustavy Linearnich Rovnic
---
Parametry mohou být $x_3$, $x_4$, neboť matice sestavená z koeficientů u $X_1$, $X_2$ není [chybí v originálu]. Zvolíme tedy za parametry $X_4$, $X_2$ :  $\underline{X_4 = p}$, $\underline{X_2 = q}$ Soustava bude mít tvar:

$$
\left(\begin{array}{ccccc|c}
2 & -3 & 5 & 7 & 1 \\
4 & -6 & 2 & 3 & 2 \\
2 & -3 & -11 & -15 & 1
\end{array}\right)
\sim
\left(\begin{array}{ccccc|c}
2 & -3 & 5 & 7 & 1 \\
0 & 0 & -8 & -11 & 0 \\
0 & 0 & 16 & 22 & 0
\end{array}\right)
\sim
\left(\begin{array}{ccccc|c}
2 & -3 & 5 & 7 & 1 \\
0 & 0 & -8 & -11 & 0 \\
0 & 0 & 0 & 0 & 0
\end{array}\right)
$$

$h(A) = h(\overline{A}) = 2,\ n = 4 \Rightarrow 2$ volné neznámé.

$$
\begin{aligned}
2x_1 + 5x_3 &= 1 - 7p + 3q \\
-8x_3 &= 11p
\end{aligned}
\quad \text{odtud} \quad
\underline{x_3 = -\frac{11}{8}p,}\quad \underline{x_1 = \frac{1}{2} + \frac{3}{2}q - \frac{3}{14}p}
$$

[překlep v originálu?] (ve výpočtu by koeficient u $p$ měl být $-\frac{1}{16}$, nikoli $-\frac{3}{14}$)

(g)

$$
\begin{aligned}
5X_1 + 6X_2 - 2X_3 + 7X_4 + 4X_5 &= 0 \\
2X_1 + 3X_2 - X_3 + 4X_4 + 2X_5 &= 0 \\
7X_1 + 9X_2 - 3X_3 + 5X_4 + 6X_5 &= 0 \\
5X_1 + 9X_2 - 3X_3 + X_4 + 6X_5 &= 0
\end{aligned}
$$

$$
\left(\begin{array}{ccccc|c}
5 & 6 & -2 & 7 & 4 & 0 \\
2 & 3 & -1 & 4 & 2 & 0 \\
7 & 9 & -3 & 5 & 6 & 0 \\
5 & 9 & -3 & 1 & 6 & 0
\end{array}\right)
\sim
\left(\begin{array}{ccccc|c}
5 & 6 & -2 & 7 & 4 & 0 \\
0 & -3 & 1 & -6 & -2 & 0 \\
0 & -3 & 1 & 24 & -2 & 0 \\
0 & 3 & -1 & -6 & 2 & 0
\end{array}\right)
\sim
\left(\begin{array}{ccccc|c}
5 & 6 & -2 & 7 & 4 & 0 \\
0 & -3 & 1 & -6 & -2 & 0 \\
0 & 0 & 0 & 30 & 0 & 0 \\
0 & 0 & 0 & -12 & 0 & 0
\end{array}\right)
\sim
\left(\begin{array}{ccccc|c}
5 & 6 & -2 & 7 & 4 & 0 \\
0 & -3 & 1 & -6 & -2 & 0 \\
0 & 0 & 0 & 1 & 0 & 0 \\
0 & 0 & 0 & 0 & 0 & 0
\end{array}\right)
$$

$h(A) = h(\overline{A}) = 3,\ n = 5$, 2 parametry: nemohou být $X_5$, Parametry nemohou být ani $x_5$, $x_1$

$\underline{x_5 = p}$, $\underline{x_3 = q}$:

$$
\begin{aligned}
5X_1 + 6X_2 + 7X_4 &= 2q - 4p \\
-3X_2 - 6X_4 &= -q + 2p \\
X_4 &= 0
\end{aligned}
\Rightarrow \underline{x_4 = 0},\ \underline{x_2 = \frac{g - 2p}{3}},\ \underline{x_1 = 0}
$$

[překlep v originálu?] (ve výpočtu má být $\frac{q-2p}{3}$, nikoli $g$)

## Poznámka 3.6

Pozor na sloupcové úpravy: raději nepoužíváme, abychom nemuseli měnit pořadí neznámých.

Geometrická interpretace soustavy 2 rovnic o 2 neznámých:

$$
\begin{aligned}
ax + by &= c \\
dx + ey &= f
\end{aligned}
$$

2 přímky v $E_2$ mohou mít tyto polohy:

(a) protínat se v 1 bodě...1 řešení

(b) být rovnoběžné...........$\emptyset$ řešení

(c) splývat........................$\infty$ řešení