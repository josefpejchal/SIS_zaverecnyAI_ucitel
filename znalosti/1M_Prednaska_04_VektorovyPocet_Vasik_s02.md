---
zdroj: 1M_Prednaska_04_VektorovyPocet_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Vektorovy Pocet
---
Ve skriptech.

**Důsledek 4.1.** $\vec{u}\cdot\vec{v}=0 \leftrightarrow \vec{u}\perp\vec{v}$

## Příklad 4.3.

$A=[-1,2,3]$, $B=[1,1,1]$, $C=[0,0,a]$. Určete $a$ tak, aby $\overrightarrow{AB}\perp\overrightarrow{AC}$. $[a=5]$

## Definice 4.3.

Vektorovým součinem vektorů $\vec{u}=(u_1,u_2,u_3)$, $\vec{v}=(v_1,v_2,v_3)$ rozumíme vektor $\vec{u}\times\vec{v}=$

$$
\vec{u}\times\vec{v}=\begin{vmatrix}
\vec{i} & \vec{j} & \vec{h} \\
u_1 & u_2 & u_3 \\
v_1 & v_2 & v_3
\end{vmatrix}.
$$

## Věta 4.2. (Vlastnosti vektorového součinu)

1. Vektorový součin $\vec{u}\times\vec{v}$ je vektor kolmý na oba vektory $\vec{u}$, $\vec{v}$.
2. $|\vec{u}\times\vec{v}|=|\vec{u}|\cdot|\vec{v}|\cdot\sin\varphi$, kde $\varphi$ je úhel vektorů $\vec{u}$, $\vec{v}$.
3. $\vec{u}\times\vec{v}=\vec{o}\leftrightarrow$ vektory $\vec{u}$, $\vec{v}$ jsou kolineární.
4. $|\vec{u}\times\vec{v}|$ je obsah rovnoběžníku o stranách $|\vec{u}|$, $|\vec{v}|$.

## Příklad 4.4.

Určete vektor $\vec{e}$ kolmý k vektorům $\vec{a}=(2,3,-1)$, $\vec{b}=(1,-2,3)$. $[\vec{e}=(7,-7,-7)]$

## Příklad 4.5.

Určete vzdálenost bodu $M=[2,-1,3]$ od přímky $AB$, kde $A=[-1,-2,1]$, $B=[2,*,*]$ [překlep v originálu?]

Řeš.: Vektory $\overrightarrow{AB}$ a $\overrightarrow{AM}$ doplníme na rovnoběžník $ABDM$. Podle předchozí věty je jeho plocha $P=|\overrightarrow{AB}\times\overrightarrow{AM}|$, na druhé straně, $\mathbb{P}=|\overrightarrow{AB}|\cdot v$. Odtud

$$
v=\frac{|\overrightarrow{AB}\times\overrightarrow{AM}|}{|\overrightarrow{AB}|}.
$$

Vyjde $\overrightarrow{AB}=(3,4,5)$, $\overrightarrow{AM}=(3,1,2)$, $\overrightarrow{AB}\times\overrightarrow{AM}=(3,9,-9)$, $P=|\overrightarrow{AB}\times\overrightarrow{AM}|=\sqrt{171}$, $|\overrightarrow{AB}|=\sqrt{50}$, $v=\frac{3}{10}\sqrt{38}$.

## Příklad 4.6.

Odvoďte vzorec pro obsah $\triangle ABC$ [chybí v originálu]

## Definice 4.4.

Smíšeným součinem vektorů $\vec{u}$, $\vec{v}$, $\vec{w}$ v $E_3$ rozumíme číslo $\vec{u}\cdot(\vec{v}\times\vec{w})$.

## Věta 4.3. (Vlastnosti smíšeného součinu)

1. $\vec{u}\cdot(\vec{v}\times\vec{w})=\begin{vmatrix} u_1 & u_2 & u_3 \\ v_1 & v_2 & v_3 \\ w_1 & w_2 & w_3 \end{vmatrix}$
2. $\vec{u}\cdot(\vec{v}\times\vec{w})=0 \Leftrightarrow \vec{u}$, $\vec{v}$, $\vec{w}$ jsou komplanární.
3. $|\vec{u}\cdot(\vec{v}\times\vec{w})|$ udává objem rovnoběžnostěnu, jehož 3 hrany jsou určeny vektory $\vec{u}$, $\vec{v}$, $\vec{w}$.
4. Objem 4-stěnu určeného vektory $\vec{u}=\overrightarrow{AB}$, $\vec{v}=\overrightarrow{AC}$, $\vec{w}=\overrightarrow{AD}$ je $\frac{1}{6}|\vec{u}\cdot(\vec{v}\times\vec{w})|$.

## Příklad 4.7.

Určete objem rovnoběžnostěnu sestrojeného z vektorů $(1,-3,1)$, $(2,1,-3)$, $(1,2,1)$. [25]