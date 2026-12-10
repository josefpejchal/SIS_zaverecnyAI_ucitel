---
zdroj: 1M_Nereseny_07_KrivkyParametrickyPolarne_Doupovec.pdf
strana: 2
druh: neresene
obtiznost: 2
tema: Krivky Parametricky Polarne
---
# Křivky zadané parametricky a polárně - příklady

c) $\rho = 2^{\frac{\varphi}{\pi}}$, $\varphi \in \mathbf{R}$. *Výsledek:* Logaritmická spirála.

d) $\rho = \frac{\pi}{\varphi}$, $\varphi \in \mathbf{R} - \{0\}$. *Výsledek:* Hyperbolická spirála.

e) $\rho = \frac{1}{\sin \varphi}$, $\varphi \in \mathbf{R}$. *Výsledek:* Přímka.

f) $\rho^2 = a^2 \cos 2\varphi$. *Výsledek:* Lemniskata.

g) $\rho = a(1 + \cos \varphi)$. *Výsledek:* Kardioida.

## Příklad 5

Převeďte polární rovnice křivek z příkladu 4 na parametrické rovnice a určete derivaci příslušných funkcí lokálně zadaných parametrickými rovnicemi.

## Příklad 6

Určete asymptoty křivek zadaných parametrickými rovnicemi $x = \varphi(t)$, $y = \psi(t)$. Asymptoty přitom hledáme takto:

α) Asymptoty, které nejsou rovnoběžné se souřadnicovými osami existují pouze pro ty hodnoty parametru $t = t_0$, pro které současně platí

$$\lim_{t \to t_0} \varphi(t) = \lim_{t \to t_0} \psi(t) = \infty.$$

Rovnice asymptoty je pak

$$y = ax + b, \quad \text{kde} \quad a = \lim_{t \to t_0} \frac{\psi(t)}{\varphi(t)}, \; b = \lim_{t \to t_0} [\psi(t) - a\varphi(t)].$$

β) Je-li

$$\lim_{t \to t_0} \varphi(t) = \infty, \quad \lim_{t \to t_0} \psi(t) = b,$$

tak přímka $y = b$ je asymptotou. Je-li

$$\lim_{t \to t_0} \varphi(t) = a, \quad \lim_{t \to t_0} \psi(t) = \infty,$$

tak přímka $x = a$ je asymptotou. Konkrétní zadání:

a) $x = \frac{1}{t}$, $y = \frac{t}{t+1}$. *Výsledek:* $x = -1$, $y = 0$.

b) $x = \frac{2e^t}{t-1}$, $y = \frac{te^t}{t-1}$. *Výsledek:* $y = \frac{1}{2}x + \text{e}$.

## Příklad 7

Nalezněte úhel křivek:

a) První křivka je dána analyticky rovnicí $y = x^2$ a druhá parametricky rovnicemi $x = \frac{5}{3}\cos t$, $y = \frac{5}{4}\sin t$. *Výsledek:* $\alpha = \operatorname{arctg} \frac{41}{2}$.

b) První křivka je dána parametricky rovnicemi $x = a\cos t$, $y = a\sin t$ a druhá křivka je dána pro změnu zase parametricky rovnicemi $x = \frac{at^2}{1+t^2}$, $y = \frac{at\sqrt{3}}{1+t^2}$. *Výsledek:* $\alpha = \frac{\pi}{6}$. [překlep v originálu?]

## Příklad 8

Rozhodněte, zda křivka daná parametricky rovnicemi $x = t^3 + 3t + 1$, $y = t^3 - 3t + 1$ je grafem nějaké funkce. V kladném případě určete její definiční obor, extrémy, inflexní body a asymptoty.

*Výsledek:* Ano, je to funkce, protože $x(t) = t^3 + 3t + 1$ je prostá. Vyjde $Df = H(x(t)) = \mathbf{R}$, maximum nastává v bodě $[-3, 3]$, minimum v bodě $[5, -1]$, inflexním bodem je $[1, 1]$, asymptoty žádné nejsou.

## Příklad 9

Napište rovnici tečny a normály ke křivce zadané parametricky, resp. polárně:

a) $x = t^2 - 4t + 4$, $y = t^2 - 3t + 2$, bod dotyku je $A = [1, 0]$. *Výsledek:* $t : x - 2y - 1 = 0$, $n : 2x + y - 2 = 0$.

b) $x = 2(\cos t + t\sin t)$, $y = 2(\sin t - t\cos t)$, bod dotyku je dán hodnotou parametru $t = \frac{\pi}{4}$. *Výsledek:* $t : x - y - \frac{\pi}{\sqrt{2}} = 0$, $n : x + y - 2\sqrt{2} = 0$.

c) $x = \frac{3at}{1+t^3}$, $y = \frac{3at^2}{1+t^3}$, $t = 2$. *Výsledek:* $t : 4x - 5y + 4a = 0$, $n : 15x + 12y - 26a = 0$.

d) $\rho = \frac{\pi}{\varphi}$, bod dotyku odpovídá úhlu $\varphi = \frac{\pi}{2}$. *Výsledek:* $t : 2x - \pi y + 2\pi = 0$, $n : \pi x + 2y - 4 = 0$.