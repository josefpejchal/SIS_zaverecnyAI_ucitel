---
zdroj: 1M_Prednaska_01_MatematickaLogika_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Matematicka Logika
---
## Příklad 1.5.

Dokažte nepřímým důkazem: $\forall n \in \mathbb{N}:\ n^2$ sudé $\Rightarrow$ $n$ sudé

*Řeš.:* Budeme dokazovat:

$$(n \text{ sudé})' \Rightarrow (n^2 \text{ sudé}) \text{ tj.}$$

$$n \text{ liché} \Rightarrow n^2 \text{ liché}$$

$n$ liché $\Rightarrow n = 2m+1 \Rightarrow n^2 = 4m^2+4m+1 = 2\underbrace{(2m^2+2m)}_{K}+1 = 2K+1 \Rightarrow n^2$ liché

## Příklad 1.6.

Dokažte matematickou indukcí $1+2+3+\dots+n = \frac{n}{2}(n+1)$

$V(1):\ 1 = \frac{1}{2}(1+1)$ platí

$V(K):\ 1+2+\dots+K = \frac{K}{2}(k+1)$

$1+2+\dots+K+(K+1) = \frac{K}{2}(K+1)+(K+1) = (K+1)\left[\frac{K}{2}+1\right] = \frac{K+1}{2}(K+Z)$ [překlep v originálu?]

## Příklad 1.7.

Dokažte přímým důkazem $\forall n \in N:\ 2/n \Rightarrow 2/n^2$

*Důkaz.* $2/n \Rightarrow \left(\frac{1}{3}m+2\right)\ n = 2m \Rightarrow n^2 = 4m^2 \Rightarrow n^2 = 2 \cdot \underbrace{2m^2}_{K} \Rightarrow 2/n^2.$ [překlep v originálu?] $\square$

## Příklad 1.8.

Dokažte, že číslo $\sqrt{2}$ není racionální.

*Řeš.:* Předpokládejme, že $\sqrt{2}$ je racionální číslo a dojdeme ke sporu.

Tedy $\sqrt{2} = \frac{2}{g}$, kde $p, q$ jsou nesoudělná čísla [překlep v originálu?]

$2 = \frac{2^2}{g^2} \Rightarrow \boxed{2g^2 = p^2} \Rightarrow p^2$ je sudé $\Rightarrow$ $p$ je sudé

tedy $p = 2K$.

$$\begin{aligned} \text{Tedy} \quad & 2g^2 = (2K)^2 \\ & 2g^2 = 4K^2 \Rightarrow g^2 = 2K^2 \Rightarrow g^2 \text{ je sudé, } g \text{ je sudé.} \end{aligned}$$

Tedy jsme ukázali, že $\sqrt{2} = \frac{2}{g}$, kde $p$, $g$ jsou sudá čísla. Ale to je spor s tím, že $p$ a $g$ mají být nesoudělná.

## Věta 1.1.

*(Euklides)* Existuje nekonečně mnoho prvočísel.

*Důkaz.* Předpokládejme, že $p_1, \dots, p_n$ jsou všechna prvočísla a uvažujme číslo

$$p = p_1 \cdot p_2 \cdots \cdot p_n + 1$$

. Pak $p$ není prvočíslo, neboť není mezi $p_1, \dots, p_n$. Tedy $p$ musí mít prvočíselný dělitel, např. $p_i$. Pak $p_i \mid p$ a $p_i \mid (p_1 \cdots p_n) \Rightarrow p_i \mid \underbrace{(p - p_1 \cdots p_n)}_{1}$

Tedy $p_i \mid 1$, spor. $\square$