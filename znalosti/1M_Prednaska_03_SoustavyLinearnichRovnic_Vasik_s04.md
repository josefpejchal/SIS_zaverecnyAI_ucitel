---
zdroj: 1M_Prednaska_03_SoustavyLinearnichRovnic_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Soustavy Linearnich Rovnic
---
# Příklad 3.7.

$$
\begin{array}{rcl}
x + 3y + z &=& 5 \\
y + z &=& 1 \\
-2z &=& -4
\end{array}
\qquad
\begin{array}{rcl}
z &=& 2 \\
y &=& -1 \\
x &=& 6
\end{array}
\quad \text{(zpětný chod Gaussovy eliminace)}
$$

1. Přímý chod Gaussovy eliminace
2. Diskuse o počtu řešení
3. Zpětný chod Gaussovy eliminace

**Praktický postup výpočtu**

1. Rozšířenou matici $\overline{A}$ systému (1) převedeme pomocí elementárních úprav na schodovitý tvar. Tím zjistíme $h(A)$, $h(\overline{A})$ a dle předchozí věty i počet řešení.... přímý chod Gaussovy eliminace.
2. Pro $h(A) \neq h(\overline{A})$ řešení neexistuje a výpočet je u konce.
3. Pro $h(A) = h(\overline{A}) = n$ existuje jediné řešení: aplikujeme zpětný chod $(* * *)$
4. Je-li $h(A) = h(\overline{A}) = k < n$, tak napíšeme systém rovnic odpovídajících výsledné schodovité matici. Vlevo ponecháme takových $K$ neznámých, aby determinant sestavený z koeficientů v těchto neznámých byl $\neq 0$. Ostatní neznámé převedeme na pravou stranu. Neznámé stojící vlevo pak spočítáme zpětným chodem $(* * *)$ nebo Cramerovým pravidlem. Neznámé, které jsme převedli doprava, jsou libovolné parametry.

**Poznámka 3.5.** Úprava matice na schodovitý tvar
K vynulování čísel pod nenulovým číslem $a_{ij}$ použijeme pouze číslo $a_{ij}$.
Nepřehazovat sloupce.

## Příklad 3.8.

(a)

$$
\begin{aligned}
x + 3y + z &= 5 \\
3x + 2y - 4z &= 8 \\
5y + 3z &= 1
\end{aligned}
$$

$$
\left(\begin{array}{ccc|c} 1 & 3 & 1 & 5 \\ 3 & 2 & -4 & 8 \\ 0 & 5 & 3 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|c} 1 & 3 & 1 & 5 \\ 0 & -7 & -7 & -7 \\ 0 & 5 & 3 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|c} 1 & 3 & 1 & 5 \\ 0 & 1 & 1 & 1 \\ 0 & 5 & 3 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|c} 1 & 3 & 1 & 5 \\ 0 & 1 & 1 & 1 \\ 0 & 0 & -2 & -4 \end{array}\right)
$$

$h(A) = h(\overline{A}) = 3, \quad \underline{z = 2, \; y = -1, \; x = 6}$

(b)

$$
\begin{aligned}
x - y &= 2 \\
-x + y &= 1
\end{aligned}
$$