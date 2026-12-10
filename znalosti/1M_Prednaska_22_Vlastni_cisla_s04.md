---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
## Poznámka 1.2.

Pro obecné $n$ je charakteristická rovnice (7) polynom stupně $n$, viz (2). V kapitole o polynomech později uvidíme, že polynom stupně $n$ má právě $n$ kořenů, přičemž některé z kořenů se mohou opakovat (hovoříme pak o vícenásobných kořenech). Můžeme tedy konstatovat, že čtvercová matice typu $n/n$ má právě $n$ vlastních hodnot, z nichž některé mohou být vícenásobné, viz Poznámka 1.6 níže.

Vlastní vektory odpovídající jednotlivým vlastním hodnotám pak vypočteme vyřešením soustavy lineárních rovnic (6), kam nejdříve dosadíme příslušnou vlastní hodnotu $\lambda$. Pro $n = 2$ pak má soustava lineárních rovnic (6) tvar

$$
\begin{pmatrix} a_{11} - \lambda & a_{12} \\ a_{21} & a_{22} - \lambda \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}. \tag{9}
$$

Zřejmě platí

## Věta 1.2.

*Libovolný násobek vlastního vektoru matice $A$ je rovněž vlastním vektorem matice $A$.*

## Poznámka 1.3.

Dle předchozí věty, vlastních vektorů příslušných k dané vlastní hodnotě $\lambda$ je nekonečně mnoho.

## Poznámka 1.4.

Protože kvadratická rovnice může mít jak reálné, tak i komplexní kořeny, tak čtvercová matice druhého řádu může mít reálné i komplexní vlastní hodnoty. Totéž platí obecně pro čtvercové matice řádu $n$, které mohou mít reálné i komplexní vlastní hodnoty. Pro symetrické matice jsou však všechny vlastní hodnoty reálné, jak plyne z následující věty:

## Věta 1.3.

*Je-li reálná matice $A$ symetrická, tak všechny její vlastní hodnoty jsou reálné a vlastní vektory odpovídající různým vlastním hodnotám jsou navzájem ortogonální.*

## Poznámka 1.5. Postup pro určení vlastních hodnot a vlastních vektorů.

(A) Určení charakteristické rovnice: vypočteme determinant (7), který položíme roven nule. Pro $n = 2$ budeme počítat determinant druhého řádu (8), takže v tomto případě je charakteristická rovnice kvadratickou rovnicí pro $\lambda$.

(B) Určení vlastních hodnot: najdeme řešení charakteristické rovnice z bodu (A).

(C) Určení vlastních vektorů: Pro každou vlastní hodnotu $\lambda$ řešíme soustavu lineárních rovnic (6). Pro $n = 2$ budeme řešit soustavu (9) dvou lineárních rovnic o dvou neznámých. Každá tato soustava lineárních rovnic má nekonečně mnoho řešení, takže vlastních vektorů příslušných k dané vlastní hodnotě $\lambda$ je nekonečně mnoho.

## Příklad 1.1.

Určete charakteristickou rovnici, vlastní hodnoty a vlastní vektory matice

$$
A = \begin{pmatrix} 1 & 2 \\ 5 & 4 \end{pmatrix}.
$$

Řešení: Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} 1 - \lambda & 2 \\ 5 & 4 - \lambda \end{vmatrix} = 0.
$$