---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 9
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
## Příklad 1.5.

Určete vlastní hodnoty a vlastní vektory matice

$$
A=\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}.
$$

<u>Řešení</u>: Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} 1-\lambda & 1 \\ 0 & 1-\lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává charakteristickou rovnici

$$
(1-\lambda)^2 = 0.
$$

Máme tedy jednu dvojnásobnou vlastní hodnotu $\lambda_{1,2} = 1$.

Nyní budeme počítat vlastní vektory pro výše uvedenou vlastní hodnotu. Pro $\lambda = 1$ má soustava lineárních rovnic (9) tvar

$$
\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

První rovnice dává

$$
0 \cdot x_1 + 1 \cdot x_2 = 0,
$$

takže $x_2 = 0$ a $x_1$ je libovolné. Dostali jsme tedy nekonečně mnoho řešení (vlastních vektorů) tvaru

$$
(x_1, x_2) = (t, 0), \quad t \in \mathbb{R}.
$$

## Příklad 1.6.

Určete vlastní hodnoty matice rotace zadané vzorcem (3) a proveďte geometrickou interpretaci výsledku.

<u>Řešení</u>: Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} \cos\alpha - \lambda & -\sin\alpha \\ \sin\alpha & \cos\alpha - \lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává charakteristickou rovnici

$$
\lambda^2 - 2\lambda\cos\alpha + 1 = 0.
$$

Použitím vzorečku (1) pro řešení kvadratické rovnice dostaneme řešení

$$
\lambda = \cos\alpha \pm \sqrt{\cos^2\alpha - 1}.
$$

Pro $\alpha \in (0,\pi)$ je výraz pod odmocninou $\cos^2\alpha - 1 = (\cos\alpha+1)(\cos\alpha-1)$ záporný. To znamená, že rotace o úhel $\alpha \in (0,\pi)$ má imaginární vlastní hodnoty

$$
\lambda = \cos\alpha \pm \sqrt{(-1)(1-\cos^2\alpha)} = \cos\alpha \pm \sqrt{i^2\sin^2\alpha} = \cos\alpha \pm i\cdot\sin\alpha.
$$

Pro $\alpha = 0$ dostaneme reálnou vlastní hodnotu $\lambda = 1$ a pro $\alpha = \pi$ dostaneme reálnou vlastní hodnotu $\lambda = -1$. <u>Geometrická interpretace výsledku</u>: Rotace o úhel $\alpha \in (0,\pi)$ změní směr vektoru a proto nemá reálné vlastní hodnoty. Rotace o úhel $\alpha = 0$ transformuje vektor na identický vektor, čemuž odpovídá vynásobení vektoru číslem $\lambda = 1$. Rotace o úhel $\alpha = \pi$ změní orientaci vektoru (tj. transformuje vektor na opačný), čemuž odpovídá vynásobení vektoru číslem $\lambda = -1$.