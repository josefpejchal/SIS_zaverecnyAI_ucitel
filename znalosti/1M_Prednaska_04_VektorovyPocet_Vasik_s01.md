---
zdroj: 1M_Prednaska_04_VektorovyPocet_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Vektorovy Pocet
---
# 4 Vektorový počet a analytická geometrie.

## Definice 4.1.

$n$-rozměrným eukleidovským prostorem $En$ rozumíme množinu bodů $[x_1, ..., x_n]$, $X_i \in \mathbb{R}$, přičemž pro každé dva body $A = [a_1, ..., a_n]$, $B = [b_1, ..., b_n]$ definujeme jejich vzdálenost $d(A, B) := \sqrt{(a_1 - b_1)^2 + ... + (a_n - b_n)^2}$

$E_1$...přímka, $A = [a_1]$, $B = [b_1]$, $d(A, B) = |a_1 - b_1|$

$E_2$...rovina, $A = [a_1, a_2]$, $B = [b_1, b_2]$

$E_3$, $E_4$; FLATLAND

Nechť $A = [a_1, ..., a_n]$, $B = [b_1, ..., b_n]$. (Algebraickým) vektorem určeným body $A, B$ rozumíme $n$-tici $\vec{u} = \overrightarrow{AB} = (b_1 - a_1, ..., b_n - a_n)$. (\*\*\*) $\vec{u} = \overrightarrow{AB} = B - A$.

## Příklad 4.1.

$A = [1, 1]$, $B = [2, 2]$, $\overrightarrow{AB} = (1, 1)$
$C = [4, 4]$, $D = [5, 5]$, $\overrightarrow{CD} = (1, 1)$

Tedy jeden a tentýž algebraický vektor může být určen různými dvojicemi bodů.

Pro $n = 2$, $n = 3$ vektor někdy definujeme jako množinu všech souhlasně orientovaných úseček stejné délky. Přitom orientovanou úsečkou $\overrightarrow{AB}$ rozumíme uspořádanou dvojici bodů $A$, $B$, kde první bod $A$ nazýváme počáteční a 2. bod $B$ koncový. Je-li $\vec{u} = \overrightarrow{AB}$, tak úsečku $\overrightarrow{AB}$ nazýváme umístěním vektoru $\vec{u}$. Daný geometrický vektor má nekonečně mnoho umístění lišících se posunutím v daném směru.

Souřadnicemi geom. vektoru $\vec{u}$ rozumíme souřadnice libovolného jeho umístění $\overrightarrow{AB}$.

## Příklad 4.2.

Souřadnice geom. vektoru nezávicí na volbě jeho umístění-dokažte. Nechť $\vec{u} = (u_1, ..., u_n)$, $\vec{v} = (v_1, ..., v_n)$, $C \in \mathbb{R}$. Definujeme:

1. součet vektorů $\vec{u} + \vec{v} = (u_1 + v_1, ..., u_n + v_n)$
2. součin čísla a vektoru $c \cdot \vec{u} = (cu_1, ..., cu_n)$
3. nulový vektor $\vec{o} = (0, ..., 0)$
4. opačný vektor $-\vec{u} = (-1) \cdot \vec{u}$
5. skalární součin vektorů $\vec{u} \cdot \vec{v} = u_1v_1 + ... + u_nv_n$
6. velikost vektoru $|\vec{u}| = \sqrt{\vec{u} \cdot \vec{u}} = \sqrt{u_1^2 + ... + u_n^2}$
7. [chybí v originálu]

## Definice 4.2.

Bázovými vektory v $E_3$ rozumíme jednotkové vektory $\vec{i} = (1, 0, 0)$, $\vec{j} = (0, 1, 0)$, $\vec{h} = (0, 0, 1)$. Každý vektor $\vec{u} = (u_1, u_2, u_3)$ lze pak vyjádřit jako jejich lineární kombinaci $\vec{u} = u_1 \vec{i} + u_2 \vec{j} + u_3 \vec{h}$.

## Věta 4.1.

Pro úhel $\varphi$ dvou nenulových vektorů $\vec{u}$, $\vec{v}$ platí $\cos \varphi = \dfrac{\vec{u} \cdot \vec{v}}{|\vec{u}| \cdot |\vec{v}|}$.