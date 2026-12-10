---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 7
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
# Charakteristická rovnice, vlastní hodnoty a vlastní vektory

## Příklad 1.3.

Určete charakteristickou rovnici, vlastní hodnoty a vlastní vektory jednotkové matice

$$
E=\begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix}.
$$

Řešení: Charakteristická rovnice (8) má v našem případě tvar

$$
\begin{vmatrix} 1-\lambda & 0 \\ 0 & 1-\lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává charakteristickou rovnici

$$
(1-\lambda)^2 = 0,
$$

Vyřešením této kvadratické rovnice dostaneme jednu dvojnásobnou vlastní hodnotu $\lambda_{1,2}=1$. Nyní budeme počítat vlastní vektory pro $\lambda=1$. Soustava lineárních rovnic (9) má v tomto případě tvar

$$
\begin{pmatrix} 0 & 0 \\ 0 & 0 \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Tuto soustavu rovnic splňuje každý nenulový vektor $(x_1, x_2)$, takže každý nenulový vektor je vlastním vektorem jednotkové matice $E$.

## Poznámka 1.6.

Naprosto analogicky, jednotková matice $E$ obecného řádu $n$ má charakteristickou rovnici

$$
(1-\lambda)^n = 0,
$$

které odpovídá $n$-násobná vlastní hodnota $\lambda_{1,\dots,n}=1$.

## Příklad 1.4.

Určete charakteristickou rovnici, vlastní hodnoty a vlastní vektory matice

$$
A=\begin{pmatrix} 2 & -3 & 1 \\ 1 & -2 & 1 \\ 1 & -3 & 2 \end{pmatrix}.
$$

Řešení: Charakteristická rovnice (7) má v našem případě tvar

$$
\begin{vmatrix} 2-\lambda & -3 & 1 \\ 1 & -2-\lambda & 1 \\ 1 & -3 & 2-\lambda \end{vmatrix} = 0.
$$

Výpočet tohoto determinantu pak dává po úpravě charakteristickou rovnici

$$
-\lambda(\lambda-1)^2 = 0.
$$

Jedná se sice o kubickou rovnici, ale v našem případě najdeme řešení snadno, protože součin dvou čísel je roven nule právě když aspoň jedno z nich je rovno nule. To dává následující vlastní hodnoty: $\lambda_1=0$ a $\lambda_{2,3}=1$.

Nyní budeme počítat vlastní vektory pro jednotlivé vlastní hodnoty. Pro $\lambda_1=0$ má soustava lineárních rovnic (6) tvar

$$
\begin{pmatrix} 2 & -3 & 1 \\ 1 & -2 & 1 \\ 1 & -3 & 2 \end{pmatrix} \cdot \begin{pmatrix} x_1 \\ x_2 \\ x_3 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}.
$$