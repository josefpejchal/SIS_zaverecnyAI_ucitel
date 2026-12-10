---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
# 1.3 Motivace a definice vlastních hodnot a vlastních vektorů

Nechť $A$ je čtvercová matice typu $n/n$ a $x$ je $n$-rozměrný sloupcový vektor, který můžeme interpretovat jako matici typu $n/1$, takže je definován součin matic

$$
A \cdot x = \begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \vdots & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix}.
$$

Výsledkem toho součinu je matice typu $n/1$, neboli sloupcový vektor. Přitom součin matice $A$ s vektorem $x$ má v řadě případů geometrickou interpretaci. Je-li např.

$$
A = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix} \tag{3}
$$

tzv. matice rotace a $x$ dvojrozměrný vektor, tak součin

$$
A \cdot x = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} x_1 \cos\alpha - x_2 \sin\alpha \\ x_1 \sin\alpha + x_2 \cos\alpha \end{pmatrix}
$$

je opět dvojrozměrný vektor, který svírá s původním vektorem $x$ úhel $\alpha$ (ověřte si to sami výpočtem úhlu vektorů $x$ a $A \cdot x$).

Nás však bude zajímat, za jakých podmínek bude pro zadanou matici $A$ vektor $x$ rovnoběžný s vektorem $A\cdot x$. Je zřejmé, že dva vektory $x$ a $A\cdot x$ jsou rovnoběžné, když je jeden nenulovým násobkem druhého, neboli existuje číslo $\lambda$ takové, že $A\cdot x = \lambda\cdot x$. Pro zadanou matici $A$ tedy hledáme takový vektor $x$ a takové číslo $\lambda$, aby platilo

$$
A \cdot x = \lambda \cdot x, \tag{4}
$$

$$
\begin{pmatrix} a_{11} & a_{12} & \cdots & a_{1n} \\ a_{21} & a_{22} & \cdots & a_{2n} \\ \vdots & \vdots & \vdots & \vdots \\ a_{n1} & a_{n2} & \cdots & a_{nn} \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix} = \lambda \cdot \begin{pmatrix} x_1 \\ x_2 \\ \vdots \\ x_n \end{pmatrix}.
$$

To nás vede k následující definici

## Definice 1.1.

Nechť $A$ je čtvercová matice typu $n/n$. Číslo $\lambda$ splňující rovnici (4) se nazývá *vlastní hodnota* (nebo též *vlastní číslo*) matice $A$ a vektor $x$ se nazývá *vlastní vektor* matice $A$ příslušný k vlastní hodnotě $\lambda$.

Později uvidíme, že i když je matice $A$ reálná, tak její vlastní hodnoty i vlastní vektory mohou být komplexní (viz např. Příklad 1.2).

Je-li však $\lambda$ reálné číslo, tak máme následující geometrickou interpretaci vlastních vektorů: Vlastní vektor matice $A$ je takový vektor $x$, jehož směr se po vynásobení maticí $A$ nezmění: může se změnit pouze jeho velikost a orientace, což lze interpretovat jako násobení nenulovým skalárem $\lambda$.