---
zdroj: 1M_Prednaska_03_SoustavyLinearnichRovnic_Vasik.pdf
strana: 7
druh: teorie
obtiznost: 0
tema: Soustavy Linearnich Rovnic
---
## Poznámka 3.7. Výpočet inverzní matice eliminační metodou

Řešíme maticovou rovnici $A \cdot A^{-1} = E$, kde hledáme matici $A^{-1}$. Matice $E$ má $n$ sloupců $\Rightarrow$ jde vlastně o $n$ soustav lin. rovnic se stejnou maticí $A \cdot a$ s $n$ pravými stranami, které jsou tvarovány sloupci matice $E$. Abychom nemuseli psát $n$ soustav, tak píšeme "rozšířenou matici" $(A|E)$. Po eliminaci dostaneme $(E|A^{-1})$.

## Příklad 3.9.

$$A = \begin{pmatrix} 1 & 3 & 3 \\ 3 & 10 & 8 \\ 3 & 8 & 11 \end{pmatrix}$$

$$\left(\begin{array}{ccc|ccc} 1 & 3 & 3 & 1 & 0 & 0 \\ 3 & 10 & 8 & 0 & 1 & 0 \\ 3 & 8 & 11 & 0 & 0 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|ccc} 1 & 3 & 3 & 1 & 0 & 0 \\ 0 & 1 & -1 & -3 & 1 & 0 \\ 0 & -1 & 2 & -3 & 0 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|ccc} 1 & 3 & 3 & 1 & 0 & 0 \\ 0 & 1 & -1 & -3 & 1 & 0 \\ 0 & 0 & 1 & -6 & 1 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|ccc} 1 & 3 & 0 & 19 & -3 & -3 \\ 0 & 1 & 0 & -9 & 2 & 1 \\ 0 & 0 & 1 & -6 & 1 & 1 \end{array}\right) \sim \left(\begin{array}{ccc|ccc} 1 & 0 & 0 & 46 & -9 & -6 \\ 0 & 1 & 0 & -9 & 2 & 1 \\ 0 & 0 & 1 & -6 & 1 & 1 \end{array}\right),$$

$A^{-1} = (* * *)$ [chybí v originálu]