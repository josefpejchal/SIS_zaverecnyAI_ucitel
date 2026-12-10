---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 15
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
Pro druhou vlastní hodnotu $\lambda_2 = 4$ vypočteme analogicky množinu vlastních vektorů

$$(x_1, x_2) = (t, -2t) = t(1, -2), \quad t \in \mathbb{R}.$$

**Ad (B) Určení diagonální matice $D$:**

Diagonální matice $D$ sestavená z vlastních hodnot je

$$D = \begin{pmatrix} 49 & 0 \\ 0 & 4 \end{pmatrix},$$

takže její druhá odmocnina je rovna

$$D^{\frac{1}{2}} = \begin{pmatrix} 7 & 0 \\ 0 & 2 \end{pmatrix}.$$

**Ad (C) Vytvoření matice $P$:**

Podle bodu (A), vlastní hodnotě $\lambda_1 = 49$ odpovídá množina vlastních vektorů tvaru $t \cdot (2, 1), t \in \mathbb{R}$ a vlastní hodnotě $\lambda_2 = 4$ odpovídá množina vlastních vektorů tvaru $t \cdot (1, -2), t \in \mathbb{R}$. Pro vytvoření matice $P$ vybereme vektory $(2, 1)$ a $(1, -2)$, takže

$$P = \begin{pmatrix} 2 & 1 \\ 1 & -2 \end{pmatrix}.$$

Ještě spočteme inverzní matici (vlastní výpočet zde neuvádíme)

$$P^{-1} = \frac{1}{5} \cdot \begin{pmatrix} 2 & 1 \\ 1 & -2 \end{pmatrix}.$$

**Ad (D) Výpočet podle vzorce (13) pro $k = \frac{1}{2}$:**

Dosadíme do vzorce $A^{\frac{1}{2}} = P \cdot D^{\frac{1}{2}} \cdot P^{-1}$:

$$P \cdot D^{\frac{1}{2}} = \begin{pmatrix} 14 & 2 \\ 7 & -4 \end{pmatrix},$$

$$A^{\frac{1}{2}} = P \cdot D^{\frac{1}{2}} \cdot P^{-1} = \begin{pmatrix} 6 & 2 \\ 2 & 3 \end{pmatrix}.$$

Násobením $A^{\frac{1}{2}} \cdot A^{\frac{1}{2}} = A$ snadno ověříme, že naše řešení je správně.

# 1.6 Závěrečné poznámky

## Poznámka 1.13.

Dá se ukázat, že matice z Příkladu 1.5 není diagonalizovatelná. Přitom tato matice je regulární, takže existují regulární nediagonalizovatelné matice. Na druhou stranu, existují také příklady singulárních matic, které jsou diagonalizovatelné.

Pro vlastní hodnoty mocniny matice ještě platí

## Věta 1.7.

*Jestliže matice $A$ má vlastní hodnotu $\lambda$, tak $k$-tá mocnina $A^k$ má vlastní hodnotu $\lambda^k$. Přitom platí, že vlastní vektory matice $A$ odpovídající vlastní hodnotě $\lambda$ jsou stejné, jako vlastní vektory matice $A^k$ odpovídající vlastní hodnotě $\lambda^k$.*