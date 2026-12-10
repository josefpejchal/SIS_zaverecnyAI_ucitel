---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
# 1 Vlastní hodnoty a vlastní vektory

## 1.1 Připomenutí komplexních čísel

Připomeňme ze střední školy, že komplexní číslo je výraz tvaru

$$
z = a + b \cdot i,
$$

kde $a \in \mathbb{R}$ je reálná část komplexního čísla $z$, $b \in \mathbb{R}$ je imaginární část čísla $z$ a $i$ je tzv. ryze imaginární jednotka s vlastností

$$
i^2 = -1, \quad \text{tj.} \quad i = \sqrt{-1}.
$$

Komplexní čísla se v matematice zavedla hlavně proto, abychom mohli odmocňovat záporná čísla. Například

$$
\sqrt{-5} = \sqrt{5 \cdot (-1)} = \sqrt{5 \cdot i^2} = \sqrt{5} \cdot i
$$

Protože každé reálné číslo $x \in \mathbb{R}$ můžeme vyjádřit jako komplexní číslo s nulovou imaginární částí

$$
x = x + 0 \cdot i,
$$

tak množina $\mathbb{R}$ reálných čísel je podmnožinou množiny $\mathbb{C}$ komplexních čísel.

## 1.2 Kvadratická rovnice

Připomeňme dále ze střední školy, že řešení kvadratické rovnice

$$
ax^2 + bx + c = 0
$$

vypočteme pomocí vzorečku

$$
x_{1,2} = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}, \tag{1}
$$

kde výraz pod odmocninou $D = b^2 - 4ac$ se nazývá *diskriminant* kvadratické rovnice. Říkáme též, že $x_1$ a $x_2$ jsou *kořeny* kvadratického polynomu

$$
P_2(x) = ax^2 + bx + c.
$$

Jestliže $D > 0$, tak kvadratický polynom má dva reálné kořeny, pro $D = 0$ tyto kořeny splývají (říkáme, že kvadratický polynom má dvojnásobný reálný kořen) a pro $D < 0$ má kvadratický polynom dva komplexní kořeny.

Použitím vzorečku (1) najdeme kořeny následujících kvadratických polynomů:

$$
x^2 + 4x - 5 \quad \text{má kořeny} \quad x_1 = 1, \quad x_2 = -5,
$$

$$
x^2 + x + 1 \quad \text{má kořeny} \quad x_1 = -\frac{1}{2} + \frac{3}{2}i, \quad x_2 = -\frac{1}{2} - \frac{3}{2}i.
$$

Později budeme probírat polynomy stupně $n$ tvaru

$$
P_n(x) = a_n x^n + a_{n-1} x^{n-1} + \dots + a_1 x + a_0. \tag{2}
$$

Speciálním případem je lineární polynom $P_1(x) = ax + b$ (pro $n = 1$), kvadratický polynom $P_2(x)$ uvedený výše, kubický polynom (pro $n = 3$) atd.