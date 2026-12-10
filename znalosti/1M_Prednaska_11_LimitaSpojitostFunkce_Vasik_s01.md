---
zdroj: 1M_Prednaska_11_LimitaSpojitostFunkce_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Limita Spojitost Funkce
---
# 11 Limita a spojitost funkce.

Pro $x$ blízké bodu $0$ je $f(x)$ [chybí v originálu]. Pro $x$ blízké $0$, $x \neq 0$ je $g(x)$ blízké [chybí v originálu]. Tedy $f(x)$ a $g(x)$ mají stejné chování v okolí bodu $0 \Rightarrow \lim_{x\to 0} f(x) = 0 = \lim_{x\to 0} g(x)$. Limita funkce popisuje chování této funkce v okolí něj. "podezřelého bodu". Funkce $f(x)$ většinou v tomto bodě není definována, nebo se funkční hodnota počítá obtížně.

## Definice 11.1.

| | |
|---|---|
| $\underline{\delta\text{- okolí bodu } X_0}$ | je otevřený interval $(x_0 - \delta, x_0 + \delta)\ldots\mathbb{O}(x_0)$ |
| $\underline{\text{Okolím bodu } \infty}$ | je každý interval $(a, \infty)$ $a \in \mathbb{R}\ldots\mathbb{O}(\infty)$ |
| Okolím bodu $-\infty$ | je každý interval $(-\infty, a)$, $a \in \mathbb{R}\ldots\mathbb{O}(-\infty)$ |
| Ryzí okolí bodu $X_0$ | je množina $\mathbb{O}(x_0) - \{x_0\}$ |
| Pravé (levé) okolí bodu $X_0$ | je $\langle x_0, x_0 + \delta)$, resp. $(x_0 - \delta, x_0\rangle$ |
| Pravé (levé) ryzí okolí bodu $X_0$ | je $(x_0, x_0 + \delta)$, resp. $(x_0 - \delta, x_0)$ |

## Definice 11.2.

Řekneme, že funkce $f(x)$ má v bodě $X_0 \in \mathbb{R}^*$ limitu $a \in \mathbb{R}^*$, $\lim_{x\to x_0} f(x) = a$ právě když $\forall$ okolí $\mathbb{O}(a)$ bodu $a$ existuje ryzí okolí $\mathbb{O}(x_0)$ bodu $X_0$ tak, že $\forall x \in \mathbb{O}(x_0) \Rightarrow f(x) \in \mathbb{O}(***)$ [chybí v originálu].

$\lim_{x\to x_0+} f(x)$: ryzí okolí $\mathbb{O}(x_0)$ nahradíme pravým ryzím okolím $O(***)$ [chybí v originálu].

$\lim_{x\to x_0-} f(x)$: ryzí okolí $\mathbb{O}(x_0)$ nahradíme levým ryzím okolím $O(***)$ [chybí v originálu].

## Poznámka 11.1.

(1) $X_0 \in \mathbb{R}$, $X_0 \neq \pm\infty$, $\lim_{x\to x_0} f(x) =$

(a) $a \in \mathbb{R}$

(b) $\pm\infty$

(c) neexistuje

(2) V definici limity se vyskytuje ryzí okolí bodu $X_0$, neboli nepožadujeme, aby $f(x)$ byla definována v bodě $X_0$. Tedy $X_0$ nemusí být prvkem $\mathrm{D}f$, $f(x)$ však musí být definována na nějakém ryzím okolí bodu $X_0$.

## Věta 11.1.

(a) *Libovolná funkce má v libovolném bodě nejvýše jednu limitu.*

(b) *Nechť $\lim_{x\to x_0} f(x) = 0$ a nechť $g(x)$ je ohraničená na nějakém ryzím okolí bodu $X_0$. Pak $\lim_{x\to x_0} (f(x)\cdot g(x)) = 0$.*