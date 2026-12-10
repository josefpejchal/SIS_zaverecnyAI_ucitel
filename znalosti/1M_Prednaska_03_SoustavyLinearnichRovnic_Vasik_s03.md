---
zdroj: 1M_Prednaska_03_SoustavyLinearnichRovnic_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Soustavy Linearnich Rovnic
---
Nyní popíšeme algoritmus pro výpočet hodnosti matice.

## Definice 3.6

Řekneme, že matice $A$ typu $(m/n)$ má schodovitý tvar, pokud $A = ()A_1 1 \neq 0,\ a_{ij_i} \neq 0,\ 2 \leq i \leq h,\ 1 \leq j_1 \leq j_2 \leq ... \leq j_h$ [překlep v originálu?]

## Definice 3.7

Řádkovými elementárními úpravami matice $A$ rozumíme:

1. Vynásobení něj. řádku nenulovým číslem
2. Přičtení k něj. řádku matice $A$ jiného řádku vynásobeného něj. číslem
3. Změnu pořadí řádků

## Věta 3.4

1. Každou matici lze pomocí konečného počtu elementárních úprav převést na schodovitý tvar.
2. Řádkové elementární úpravy nemění hodnost matice.
3. Hodnost matice je počet nenulových řádků schodovité matice, jež vznikne z $A$ elementárními úpravami.

## Příklad 3.6

Spočtěte hodnost matice.

(a)

$$
\begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 \end{pmatrix} \sim \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 \end{pmatrix} \sim \begin{pmatrix} 1 & 0 & 0 & 0 & 0 & 0 \\ 0 & 0 & 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & 1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 \end{pmatrix} \quad h(A) = 3
$$

(b)

$$
\begin{pmatrix} 2 & 4 & 6 & -8 & 0 \\ 3 & 7 & -2 & -1 & 5 \\ 10 & 22 & 8 & -18 & 10 \end{pmatrix} \sim \begin{pmatrix} 1 & 2 & 3 & -4 & 0 \\ 3 & 7 & -2 & -1 & 5 \\ 5 & 11 & 4 & -9 & 5 \end{pmatrix} \sim \begin{pmatrix} 1 & 2 & 3 & -4 & 0 \\ 0 & 1 & -11 & 11 & 5 \\ 0 & 1 & -11 & 11 & 5 \end{pmatrix} \quad h(A) = 2
$$

(c)

$$
\begin{pmatrix} 2 & 1 & 3 & -1 \\ 3 & -1 & 2 & 0 \\ 4 & -3 & 1 & 1 \\ 3 & 4 & 7 & -3 \end{pmatrix} \sim \begin{pmatrix} 2 & 1 & 3 & -1 \\ 0 & 5 & 5 & -3 \\ 0 & -5 & -5 & 3 \\ 0 & -5 & -5 & 3 \end{pmatrix} \quad h(A) = 2
$$

## Věta 3.5

1. $h(A) = h(A^T)$
2. Je-li $A$ čtvercová matice řádu $n$, pak $|A| \neq 0 \Leftrightarrow h(A) = n$

## Věta 3.6 (Frobenius)

Nechť $n$ je počet neznámých soustavy (1). Pak platí:

(a) Je-li $h(A) \neq h(\overline{A})$, pak soustava (1) nemá žádné řešení.

(b) Je-li $h(A) = h(\overline{A}) = n$ pak soustava (1) má jediné řešení.

(c) Je-li $h(A) = h(\overline{A}) < n$, pak soustava (1) má nekonečně mnoho řešení. [chybí v originálu]