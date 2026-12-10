---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 5
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
Po vypočtení tohoto determinantu dostaneme charakteristickou rovnici

$$
(1-\lambda)(4-\lambda)-2\cdot 5=\lambda^2-5\lambda-6=0.
$$

Vyřešením této kvadratické rovnice dostaneme vlastní hodnoty $\lambda_1=6$ a $\lambda_2=-1$.

Nyní budeme počítat vlastní vektory pro jednotlivé vlastní hodnoty. Pro $\lambda_1=6$ má soustava lineárních rovnic (9) tvar

$$
\begin{pmatrix} -5 & 2 \\ 5 & -2 \end{pmatrix}\cdot\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}=\begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Úpravou rozšířené matice

$$
\left(\begin{array}{cc|c} -5 & 2 & 0 \\ 5 & -2 & 0 \end{array}\right)
$$

na schodovitý tvar dostaneme matici

$$
\left(\begin{array}{cc|c} -5 & 2 & 0 \\ 0 & 0 & 0 \end{array}\right)
$$

jejíž hodnost je $h=1$, což je menší než $n=2$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na jednom parametru (připomeňme, že počet parametrů je rozdíl $n-h=2-1=1$). Položíme-li $x_2=t$, $t\in\mathbb{R}$, tak první řádek výše uvedené matice dává

$$
-5x_1+2t=0 \Rightarrow x_1=\frac{2}{5}t, \quad t\in\mathbb{R}.
$$

Dostali jsme tak nekonečně mnoho řešení tvaru $(x_1,x_2)=\left(\frac{2}{5}t,t\right)=t\left(\frac{2}{5},1\right), t\in\mathbb{R}$. Vynásobením konstantou 5 dostaneme množinu řešení

$$
(x_1,x_2)=t(2,5), \quad t\in\mathbb{R},
$$

která už neobsahuje zlomky. Vlastní vektory příslušné k vlastní hodnotě $\lambda_1=6$ jsou tedy všechny reálné násobky vektoru $(2,5)$.

Pro $\lambda_2=-1$ má soustava lineárních rovnic (9) tvar

$$
\begin{pmatrix} 2 & 2 \\ 5 & 5 \end{pmatrix}\cdot\begin{pmatrix} x_1 \\ x_2 \end{pmatrix}=\begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Úpravou rozšířené matice

$$
\left(\begin{array}{cc|c} 2 & 2 & 0 \\ 5 & 5 & 0 \end{array}\right)
$$

na schodovitý tvar dostaneme matici

$$
\left(\begin{array}{cc|c} 1 & 1 & 0 \\ 0 & 0 & 0 \end{array}\right)
$$

jejíž hodnost je $h=1$, což je menší než $n=2$. Podle Frobeniovy věty má naše soustava nekonečně mnoho řešení, které jsou závislé na jednom parametru. Položíme-li $x_2=t$, $t\in\mathbb{R}$, tak první řádek výše uvedené matice dává

$$
x_1+t=0 \Rightarrow x_1=-t, \quad t\in\mathbb{R}.
$$