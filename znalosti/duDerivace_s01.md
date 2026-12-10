---
zdroj: duDerivace.pdf
strana: 1
druh: reseny
obtiznost: 1
tema: Derivace
---
# 1M domácí úkol derivace

## Příklad 1

Napište rovnici tečny ke křivce $y = f(x)$, kde $f(x) = \arctan x$ v bodě $x = 1$.

**Řešení.** Derivace $f'(1) = \frac{1}{2}$, $f(1) = \frac{\pi}{4}$, tečna $y = \frac{1}{2}(x - 1) + \frac{\pi}{4}$

## Příklad 2

Určete úhel křivek $y = f(x)$ a $y = g(x)$, kde $f(x) = x^2$ a $g(x) = x$.

**Řešení.** Průsečíky v $x = 0$ a $x = 1$. Derivace $f'(0) = 0$, $g'(0) = 1$ a $f'(1) = 2$, $g'(1) = 1$. V obou případech $\alpha = \arctan 1 - \arctan 0 = \frac{\pi}{4}$. [překlep v originálu?]

## Příklad 3

Zderivujte $\sqrt[3]{\ln \tan \frac{x+3}{4}}$ (neupravujte).

**Řešení.** $\frac{1}{3}\left(\ln \tan \frac{x+3}{4}\right)^{-\frac{2}{3}} \frac{1}{\tan \frac{x+3}{4}} \frac{1}{\cos^2 \frac{x+3}{4}} \frac{1}{4}$

## Příklad 4

Spočítejte limitu $\lim_{x\to 0}(\cos 2x)^{\frac{3}{x^2}}$.

**Řešení.**

$$\lim_{x\to 0} e^{\frac{3}{x^2}\ln(\cos 2x)} = \lim_{x\to 0} e^{\frac{3}{2x\cos 2x}(-2\sin 2x)} = e^{\lim_{x\to 0}\frac{\sin 2x}{x}\,\lim_{x\to 0}\frac{-3}{\cos 2x}} = e^{-3\lim_{x\to 0}\frac{2\cos 2x}{1}} = e^{-6}.$$