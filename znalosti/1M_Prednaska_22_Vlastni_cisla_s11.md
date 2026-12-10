---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 11
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
## Poznámka 1.9

V případě symetrické matice můžeme nahradit vzorec (10) jednodušším vzorcem

$$
A = Q \cdot D \cdot Q^T, \tag{12}
$$

ve kterém místo inverzní matice vystupuje transponovaná matice $Q^T$. Matice $Q$ je tzv. ortogonální matice, která splňuje podmínku $Q^{-1} = Q^T$. Tuto matici zkonstruujeme takto:

(a) Má-li matice $A$ všechny vlastní hodnoty různé, tak sloupce matice $Q$ jsou tvořeny jednotkovými vlastními vektory matice $A$. Připomeňme, že je-li $u$ nenulový vektor, tak vektor $\dfrac{u}{\|u\|}$ vzniklý vydělením velikostí $\|u\|$ je jednotkový.

(b) Pokud je však některá vlastní hodnota matice $A$ vícenásobná, tak je konstrukce matice $Q$ složitější a tímto případem se nebudeme zabývat.

U diagonalizovatelné matice $A$ velmi snadno spočteme $k$-tou mocninu $A^k$. Ze vzorce (10) ihned plyne

## Věta 1.6

*Jestliže $A = P \cdot D \cdot P^{-1}$ je diagonalizovatelná matice, tak pro libovolné přirozené číslo $k$ platí*

$$
A^k = P \cdot D^k \cdot P^{-1}. \tag{13}
$$

*Je-li $A$ symetrická matice, tak*

$$
A^k = Q \cdot D^k \cdot Q^T, \tag{14}
$$

*kde $Q$ je matice z Poznámky 1.9.*

Vzorec (13) má širší platnost než pouze pro přirozené hodnoty $k$, jak ukazují Poznámky 1.10 a 1.11 níže.

## Poznámka 1.10

**Další způsob výpočtu inverzní matice.** Vzorec (13) platí také pro $k = -1$, kde matici $A^{-1}$ chápeme obvyklým způsobem jako inverzní matici k matici $A$, a podobně $D^{-1}$ je inverzní matice k $D$ (jedná se o diagonální matici, jejíž diagonální prvky tvoří převrácené hodnoty vlastních hodnot matice $A$). O tom, že matice $A^{-1} = P \cdot D^{-1} \cdot P^{-1}$ je skutečně inverzní k $A$, se snadno přesvědčíme ověřením vztahu $A \cdot A^{-1} = A^{-1} \cdot A = E$, kde za $A$ dosadíme (10).

## Poznámka 1.11

**Odmocnina matice.** Hodnoty $k$ ve vyjádření (13) můžeme dokonce uvažovat i jako necelá čísla. Připustíme-li volbu $k = \frac{1}{2}$, pak výraz $A^{1/2}$ chápeme jako odmocninu z čtvercové matice $A$, definovanou jako čtvercovou matici $B$ téhož řádu, pro niž platí $B^2 = A$. Je zřejmé, že jestliže $B$ je odmocnina z matice $A$, tak tuto vlastnost má i matice $(-B)$. Odmocnina z matice tedy není určena jednoznačně. Pokud má matice $A$ všechny vlastní hodnoty kladné, tak její odmocnina existuje a lze ji určit pomocí vzorců z předchozí věty, kde připustíme volbu $k = \frac{1}{2}$. Matice, jejíž všechny vlastní hodnoty jsou kladné, se nazývá *pozitivně definitní*. Poznamenejme, že odmocniny z matic mají aplikace v teorii řízení.

## Poznámka 1.12

**Shrnutí postupu pro výpočet mocniny $A^k$ matice $A$**

Pro jednoduchost budeme uvažovat pouze takové matice, které mají navzájem různé vlastní hodnoty.

(A) Určíme vlastní hodnoty a vlastní vektory matice $A$.

(B) Vytvoříme diagonální matici $D$, které má na diagonále vlastní hodnoty $A$.