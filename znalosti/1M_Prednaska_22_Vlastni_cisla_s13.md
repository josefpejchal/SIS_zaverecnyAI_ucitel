---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 13
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
## Ad (B) Určení diagonální matice $D$:

Diagonální matice $D$ sestavená z vlastních hodnot je

$$
D = \begin{pmatrix} 2 & 0 \\ 0 & 7 \end{pmatrix},
$$

takže její $k$-tá mocnina je rovna

$$
D^k = \begin{pmatrix} 2^k & 0 \\ 0 & 7^k \end{pmatrix}.
$$

## Ad (C) Vytvoření matice $P$:

Podle bodu (A), vlastní hodnotě $\lambda_1 = 2$ odpovídá množina vlastních vektorů tvaru $t \cdot (-1, 2), t \in \mathbb{R}$ a vlastní hodnotě $\lambda_2 = 7$ odpovídá množina vlastních vektorů tvaru $t \cdot (2, 1), t \in \mathbb{R}$. Pro vytvoření matice $P$ vybereme vektory $(-1, 2)$ a $(2, 1)$, takže

$$
P = \begin{pmatrix} 1 & 2 \\ -2 & 1 \end{pmatrix}.
$$

Ještě spočteme inverzní matici (vlastní výpočet zde neuvádíme)

$$
P^{-1} = \frac{1}{5} \cdot \begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}.
$$

## Ad (D) Výpočet podle vzorce (13):

Dosadíme do vzorce $A^k = P \cdot D^k \cdot P^{-1}$:

$$
P \cdot D^k = \begin{pmatrix} 2^k & 2 \cdot 7^k \\ -2 \cdot 2^k & 7^k \end{pmatrix},
$$

$$
A^k = P \cdot D^k \cdot P^{-1} = \frac{1}{5} \begin{pmatrix} 2^k + 4 \cdot 7^k & -2 \cdot 2^k + 2 \cdot 7^k \\ -2 \cdot 2^k + 2 \cdot 7^k & 4 \cdot 2^k + 7^k \end{pmatrix}.
$$

## Ad (E) Výpočet podle vzorce (14):

Pro sestavení matice $Q$ ze vzorce (14) potřebujeme vybrat jednotkové vlastní vektory odpovídající jednotlivým vlastním hodnotám. Protože velikost obou vlastních vektorů $(1, -2)$ a $(2, 1)$ z bodu (C) je rovna $\sqrt{5}$, tak vlastní hodnotě $\lambda_1 = 2$ odpovídá jednotkový vektor $\frac{1}{\sqrt{5}} \cdot (1, -2)$ a vlastní hodnotě $\lambda_2 = 7$ odpovídá jednotkový vektor $\frac{1}{\sqrt{5}} \cdot (2, 1)$. Matice $Q$ ze vzorce (14) je pak rovna

$$
Q = \frac{1}{\sqrt{5}} \cdot \begin{pmatrix} 1 & 2 \\ -2 & 1 \end{pmatrix}
$$

a její transponovaná matice je

$$
Q^T = \frac{1}{\sqrt{5}} \cdot \begin{pmatrix} 1 & -2 \\ 2 & 1 \end{pmatrix}.
$$

Nakonec dosadíme takto vypočtené matice do vzorce (14):

$$
Q \cdot D^k = \frac{1}{\sqrt{5}} \cdot \begin{pmatrix} 2^k & 2 \cdot 7^k \\ -2 \cdot 2^k & 7^k \end{pmatrix},
$$

$$
A^k = Q \cdot D^k \cdot Q^T = \frac{1}{5} \begin{pmatrix} 2^k + 4 \cdot 7^k & -2 \cdot 2^k + 2 \cdot 7^k \\ -2 \cdot 2^k + 2 \cdot 7^k & 4 \cdot 2^k + 7^k \end{pmatrix}. \tag{15}
$$

Dostali jsme tak stejný výsledek jako v bodě (D). Tento výsledek snadno ověříme pro $k = 1$: dosazením vyjde, že $A^1 = A$.