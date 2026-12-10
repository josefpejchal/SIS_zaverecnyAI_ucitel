---
zdroj: 1M_Prednaska_01_MatematickaLogika_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Matematicka Logika
---
# Operace s množinami

## Věta 1.1

(b) následující výroky jsou ekvivalentní: $(A \Leftrightarrow B)$, $(A' \Rightarrow B) \wedge (B \Rightarrow A)$. [překlep v originálu?]

## Poznámka 1.1

$A \Rightarrow B$ implikace; $A$ se nazývá postačující podmínka pro $B$, $B$ nutná podmínka pro $A$.

## Poznámka 1.2

$0 \Rightarrow A$ je vždy pravdivý. Tedy z nepravdy odvodíme cokoli. Např. „Je-li $1 + 1 = 3$, pak všichni studenti sedící zde dostanou za 1" je pravdivý výrok.

Identifikátory $*$ specifikujeme údaj o počtu obektů

obecný $\forall x \dots$ pro každé $x$ platí

existenční $\exists x \dots$ existuje alespoň jedno $X \dots$

## Příklad 1.4

Zápočet je nutnou podmínkou pro [chybí v originálu]

Množina je soubor určitých objektů shrnutých v jeden celek. Jednotlivé objekty nazýváme prvky množiny.

$X \in M$, $x \notin M$, $\emptyset$

Množina může být určena

(a) výčtem prvků $M = \{a, b, c\}$, $N = \{a_1, a_2, \dots\}$ nekonečná $(*)$.

(b) vlastnosti $M = \{x \in \mathbb{R}, \ x > 5\}$.

Číselné množiny: $\mathbb{N}$, $\mathbb{Z}$, $\mathbb{Q}$, $\mathbb{R}$, $\mathbb{I}$, $\mathbb{C}$

# Důkazy v Matematice

Matematické věty mají zpravidla tvar implikací nebo ekvivalencí:

(a) $A \Rightarrow B$ $\quad$ $A$...předpoklad, $B$...tvrzení věty (závěr).

(b) $A \Leftrightarrow B$ $\quad$ nutné 2 kroky důkazu: $A \Rightarrow B$, $B \Rightarrow A$...viz věta 1.1..

**4 hlavní typy důkazů:**

(1) přímý důkaz: $A \Rightarrow B$

$A \Rightarrow A_1$, $A_1 \Rightarrow A_2, \dots, A_{n-1} \Rightarrow A_n$, $A_n \Rightarrow B$ (řetězec implikací).

(2) nepřímý důkaz: místo $A \Rightarrow B$ dokazujme $B' \Rightarrow A'$ (viz věta 1).

(3) důkaz sporem: Předpokládáme platnost $A \wedge B'$.

V řetězci implikací dojdeme ke sporu (najdeme výrok, který logicky popírá předpoklad nebo nějaký známý výrok).

(4) matematická indukce: Chceme dokázat platnost $V$ pro libovolné $n = 1, 2, \dots$, tj. $(\forall n)\ V(n)$.

(a) $V(1)$.

(b) $V(K) \Rightarrow V(K+1)$.