---
zdroj: 1M_Prednaska_12_DerivaceFunkce_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Derivace Funkce
---
# 12 Derivace funkce.

(***) úloha dif. počtu: K dané křivce o rovnici $y = f(x)$ sestrojte v daném bodě $A = [x_0, f(x_0)]$ tečnu.
$B = [x, f(x)]$, $AB$...sečna, $y = kx + q$, $k = \tan\varphi$...směrnice

$k_{AB} = \frac{f(x)-f(x_0)}{x-x_0}$ ; tečna...limitní poloha sečen pro $x \to x_0$
směrnice tečny...limitní poloha směrnice sečen pro $x \to x_0$

$$k_t = \lim_{x\to x_0} \frac{f(x)-x(x_0)}{x-x_0}$$ [překlep v originálu?]

## Definice 12.1

Nechť $f$ je vlastní funkce, $x_0 \in \mathbb{R}$. Existuje-li vlastní limita $\lim_{x\to x_0} \frac{f(x)-f(x_0)}{x-x_0}$, nazýváme tuto limitu derivací funkce $f$ v bodě $X_0$ a značíme ji $f'(x_0)$. Neexistuje-li tato limita, řekneme, že funkce $f$ nemá v bodě $x_0$ derivaci.
Derivace zprava: $f'_+(x) = \lim_{x\to x_0^+} \frac{f(x)-f(x_0)}{x-x_0}$, derivace zleva: $f'_-(x_0) = \lim_{x\to x_{0-}} \frac{f(x)-f(x_0)}{x-x_0}$.

## Definice 12.2

Nechť $M \subseteq \mathrm{D}f$ je množina těch bodů, v nichž má $f$ derivaci. Pak funkce $X_0(***)f!(x_0)$ pro $X_0 \in M$ se nazývá derivací funkce $f(x)$ a značí se $f'(x)$.

## Věta 12.1

(a) Funkce $f(x)$ má v bodě $X_0 \in \mathbb{R}$ derivaci $\Leftrightarrow$ $f$ má v $X_0$ derivaci zprava i zleva a platí $f'_+(x_0) = f'_-(x_0)$

(b) Má-li funkce $f$ v bodě $X_0$ derivaci, pak je v tomto bodě spojitá. Opačné tvrzení k (b) neplatí, jak ukazuje následující.

## Příklad 12.1

$f(x) = |x|$, $X_0 = 0$...viz obrázek, v 0 nelze sestrojit tečnu

$$f'_+(0) = \lim_{x\to x_{0+}} \frac{f(x)-f(0)}{x-0} = \lim_{x\to 0_+} \frac{|x|-0}{x} = \lim_{x\to 0_+} \frac{|x|}{x} = \lim_{x\to 0_+} \frac{x}{x} = 1$$
$$f'_-(0) = \lim_{x\to x_{0-}} \frac{f(x)-f(0)}{x-0} = \lim_{x\to 0_+} \frac{-x}{x} = -1$$

$f'_+(0) \neq f'_-(0)$, $f(x) = |x|$ nesmí v bodě 0 derivaci

## Příklad 12.2

$f(x) = C$ má v každém bodě $X_0 \in \mathbb{R}$ derivaci rovnou 0.
$f'(x_0) = \lim_{x\to x_0} \frac{f(x)-f(x_0)}{x-x_0} = \lim_{x\to x_0} \frac{c-c}{x-x_0} = \lim_{x\to x_0} \frac{0}{x-x_0} = \underline{\underline{0}}$
(***) $(c)' = 0$...viz. obrázek o směrnici tečny

$f(x) = x$ má v každém bodě $x_0 \in \mathbb{R}$ derivaci rovnou 1, tj. $x' = 1$.

40