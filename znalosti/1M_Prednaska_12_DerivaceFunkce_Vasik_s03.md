---
zdroj: 1M_Prednaska_12_DerivaceFunkce_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Derivace Funkce
---
# Derivace

**Poznámka 12.2.** Označíme-li $x = x_0 + h$, lze derivace podat ve tvaru $f'(x_0) = \lim_{h\to 0} \frac{f(x_0+h)-f(x)}{h}$.

## Definice 12.3.
Řekneme, že funkce $f$ má v bodě $X_0 \in \mathbb{R}$ **nevlastní derivaci** $\infty$ $(-\infty)$, právě když platí $\lim_{x\to x_0} \frac{f(x)-f(x_0)}{x-x_0} = \infty$ $(-\infty)$.

## Definice 12.4.
**Derivaci funkce řádu $n$** definujeme $n$-krát provedeným opakováním derivace funkce $f$, značíme $f^{(i)}$. [překlep v originálu?]

## Příklad 12.4.
$(e^x)^{(n)} = e^x$, $(a^x)^{(n)} = a^x \cdot \ln^n a$.

## Příklad 12.5.
$f(x) = e^{-x^2}$. Spočtěte $f''(x)$, $f''(0)$.

$f'(x) = -2xe^{-x^2}$, $f''(x) = -2e^{-x^2} + 4x^2e^{-x^2} = e^{-x^2}(4x^2 - 2)$, $f''(0) = -2$.

## Příklad 12.6.
$f(x) = \ln(1+2x)$. Spočtěte $f'''(x)$.

$f'(x) = \frac{2}{1+2x}$, $f''(x) = \frac{-4}{(1+2x)^2}$, $f'''(x) = \frac{16}{(1+2x)^3}$.

## Příklad 12.7.
Spočtěte $f''$, $f''(0)$, $f''(1)$ pro $f(x) = x\sqrt{x^2 + 3}$ [f''(0) = 0, f''(1) = $\frac{11}{8}$].

**Poznámka 12.3.** (Tečna a normála ke křivce $y = f(x)$)

Rovnice přímky jdoucí bodem $[x_0, f(x_0)]$ a směrnicí $k$: $y - y_0 = k(x - x_0)$. Přitom směrnice tečny je $k_t$: $f'(x_0)$. Přímka jdoucí bodem $[X_0, f(x_0)]$ kolmo k tečně se nazývá **normála**. Pro $f'(x_0) \neq 0$ je směrnice normály $k_n = -\frac{1}{(***)}$ [chybí v originálu]. Pro $f'(x_0) = 0$ má (***) [chybí v originálu].

## Příklad 12.8.
Napište rovnici tečny a normály k hyperbole $xy = 1$ v bodě $A = \left[\frac{1}{2}, 2\right]$.

$y = f(x) = \frac{1}{x}$, $f'(x) = -\frac{1}{x^2}$, $f'\left(\frac{1}{2}\right) = -4$

$t: y - 2 = -4\left(x - \frac{1}{2}\right) \Rightarrow 4x + y - 4 = 0$

$n: y - 2 = \frac{1}{4}\left(x - \frac{1}{2}\right) \Rightarrow 2x - 8y + 15 = 0$

## Příklad 12.9.
Určete úhel, pod kterým se protínající grafy funkcí $f_1(x) = x^2$, $f_2(x) = x^3$.

$x^2 = x^3$, $x^3 - x^2 = 0$, $x^2(x-1) = 0$. Průsečíky $[1,1]$ a $[0,0]$.

(1) $A = [1,1]$, $f_1' = 2x$, $f_2' = 3x^2$, $h_1 = 2$, $h_2 = 3$, $\tan\alpha = \frac{h_1-h_2}{1+h_1h_2} = \frac{1}{7}$, $\alpha = \operatorname{arccotan}(***)$ [chybí v originálu]

(1) $B = [0,0]$, $h_1 = h_2 = 0$, $\alpha = 0$

**Poznámka 12.4.** Nechť $s(t)$ je dráha bodu za čas $t$. Pak $\frac{s(t)-s(t_0)}{t-t_0}$ znamená rychlost, kterou se bod pohybuje, aby se dostal z polohy $s(t_0)$ do polohy $s(t)$ za čas $t-t_0$. Pak $v = s'(t_0)$ značí **okamžitou rychlost** bodu v čase $t_0$, $a = s''(t_0) = v'(t_0)$ je **zrychlení**.