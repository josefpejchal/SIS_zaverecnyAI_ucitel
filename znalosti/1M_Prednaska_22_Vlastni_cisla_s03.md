---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
# 1.4 Výpočet vlastních hodnot a vlastních vektorů matice

Je-li $E$ jednotková matice typu $n/n$ a $x$ je $n$-rozměrný sloupcový vektor, tak platí $E \cdot x = x$. Rovnici (4) tedy můžeme zapsat ve tvaru

$$
A \cdot x = \lambda \cdot E \cdot x.
$$

Po převedení na levou stranu a vytknutí vektoru $x$ dostaneme

$$
(A - \lambda E) \cdot x = o, \tag{5}
$$

kde $o$ je nulový $n$-rozměrný sloupcový vektor. Rozepsáním (5) dostaneme následující soustavu lineárních rovnic pro $n$ neznámých $x_1, \dots, x_n$

$$
\begin{pmatrix}
a_{11} - \lambda & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} - \lambda & \cdots & a_{2n} \\
\vdots & \vdots & \vdots & \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn} - \lambda
\end{pmatrix}
\cdot
\begin{pmatrix}
x_1 \\
x_2 \\
\vdots \\
x_n
\end{pmatrix}
=
\begin{pmatrix}
0 \\
0 \\
\vdots \\
0
\end{pmatrix}.
\tag{6}
$$

Je zřejmé, že nulový vektor $x_1 = 0, \dots, x_n = 0$ je řešením této soustavy. Podle Frobeniovy věty tato soustava má další nenulové řešení (dokonce nekonečně mnoho řešení), pokud hodnost matice soustavy $(A - \lambda E)$ je menší než $n$. Avšak hodnost čtvercové matice typu $n/n$ je menší než $n$ právě když determinant této matice je roven nule. Odvodili jsme tedy, že soustava lineárních rovnic (6) má nenulové řešení právě když $\det(A - \lambda E) = 0$, tj.

$$
\begin{vmatrix}
a_{11} - \lambda & a_{12} & \cdots & a_{1n} \\
a_{21} & a_{22} - \lambda & \cdots & a_{2n} \\
\vdots & \vdots & \vdots & \vdots \\
a_{n1} & a_{n2} & \cdots & a_{nn} - \lambda
\end{vmatrix}
= 0. \tag{7}
$$

V nejjednodušším případě $n = 2$ má rovnice (7) tvar

$$
\begin{vmatrix}
a_{11} - \lambda & a_{12} \\
a_{21} & a_{22} - \lambda
\end{vmatrix}
= 0, \tag{8}
$$

což po vyčíslení determinantu dává kvadratickou rovnici pro neznámou $\lambda$

$$
(a_{11} - \lambda)(a_{22} - \lambda) - a_{12}a_{21} = \lambda^2 - (a_{11} + a_{22})\lambda + a_{11}a_{22} - a_{12}a_{21} = 0.
$$

## Definice 1.2

Rovnice (7) se nazývá *charakteristická rovnice* matice $A$.

Odvodili jsme tedy

## Věta 1.1

*Vlastní hodnoty čtvercové matice $A$ jsou právě řešením její charakteristické rovnice (7).*

## Poznámka 1.1

Pro $n = 2$ je charakteristická rovnice kvadratickou rovnicí (8), takže čtvercová matice má právě dvě vlastní hodnoty. Pro dvojnásobný kořen kvadratické rovnice tyto dvě vlastní hodnoty splývají a matice má dvojnásobnou vlastní hodnotu, viz Příklad 1.3 níže.