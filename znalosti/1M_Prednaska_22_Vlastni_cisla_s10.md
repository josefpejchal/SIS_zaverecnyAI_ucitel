---
zdroj: 1M_Prednaska_22_Vlastni_cisla.pdf
strana: 10
druh: teorie
obtiznost: 0
tema: Vlastni cisla
---
# 1.5 Aplikace: diagonalizace a výpočet mocniny matice

Připomeňme nejdříve, že diagonální matice $D$ může mít nenulové prvky pouze na hlavní diagonále, tj.

$$
D = \begin{pmatrix} a_{11} & 0 & \cdots & 0 \\ 0 & a_{22} & \cdots & 0 \\ \vdots & \vdots & \vdots & \vdots \\ 0 & 0 & \cdots & a_{nn} \end{pmatrix}.
$$

Přitom s diagonálními maticemi se velmi snadno pracuje. Snadno ověříme, že vlastní hodnoty diagonální matice jsou právě prvky $a_{11}, \ldots, a_{nn}$ ležící na hlavní diagonále a že $k$-tá mocnina diagonální matice je rovna

$$
D^k = \begin{pmatrix} (a_{11})^k & 0 & \cdots & 0 \\ 0 & (a_{22})^k & \cdots & 0 \\ \vdots & \vdots & \vdots & \vdots \\ 0 & 0 & \cdots & (a_{nn})^k \end{pmatrix}.
$$

Pokud se nám podaří převést matici $A$ na diagonální matici $D$, tak můžeme některé výpočty s maticí $A$ převést na jednodušší výpočty s diagonální maticí $D$. To nás vede k následující definici:

## Definice 1.3.

Matice $A$ se nazývá *diagonalizovatelná*, pokud existuje regulární matice $P$ taková, že platí

$$
A = P \cdot D \cdot P^{-1}. \tag{10}
$$

Procesu nalezení diagonální matice $D$ a regulární matice $P$ se říká *diagonalizace matice $A$*.

V tomto případě také říkáme, že matice $A$ je *podobná diagonální matici $D$*.

## Poznámka 1.7.

Ze vztahu (10) také plyne vyjádření diagonální matice $D$ pomocí matice $A$:

$$
D = P^{-1} \cdot A \cdot P. \tag{11}
$$

Převod matice na diagonální tvar lze provádět také pomocí řádkových elementárních úprav a výše uvedený vztah je pak za určitých předpokladů maticovým vyjádřením těchto úprav. Připomeňme, že s převodem matice na diagonální tvar jsme se setkali např. při výpočtu inverzní matice. V tomto případě jsme pomocí řádkových elementárních úprav převáděli „rozšířenou" matici $(A|E)$ na matici $(E|A^{-1})$.

Bez důkazu uvedeme následující dvě věty:

## Věta 1.4.

*Každá čtvercová matice mající navzájem různé vlastní hodnoty je diagonalizovatelná. Příslušná diagonální matice $D$ má na hlavní diagonále vlastní hodnoty matice $A$ (v libovolném pořadí) a matice $P$ ze vzorce (10) má sloupce vytvořené z vlastních vektorů matice $A$ odpovídajícím jednotlivým vlastním hodnotám.*

## Věta 1.5.

*Každá symetrická matice je diagonalizovatelná.*

## Poznámka 1.8.

Přitom prvky matic $P$ a $D$ z Věty 1.4 mohou být obecně komplexní čísla (reálná nebo imaginární). Je-li však matice $A$ symetrická, tak prvky matic $P$ a $D$ jsou výhradně reálná čísla.