---
zdroj: 1M_Prednaska_11_LimitaSpojitostFunkce_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Limita Spojitost Funkce
---
(c) Nechť $X_0 \in \mathbb{R}$. Pak $\lim_{x\to x_0} f(x) = a \in \mathbb{R}^* \Leftrightarrow \lim_{x\to x_0+} f(x) = \lim_{x\to x_0-} f(x) = a$.

(d) Nechť $\lim_{x\to x_0} |f(x)| = \infty$. Pak $\lim_{x\to x_0} \frac{1}{f(x)}$. [překlep v originálu?]

(e) Nechť $\lim_{x\to x_0} f(x) = 0$ a nechť $f(x) \neq 0$ na něj. ryzím okolí bodu $X_0$. Pak $\lim_{x\to x_0} \frac{1}{f(x)} = \infty$.

## Příklad 11.1.

(1) $f(x) = \begin{cases} x^2, & x \neq 0 \\ 1, & x = 0 \end{cases}$

$\lim_{x\to\infty} f(x) = \lim_{x\to-\infty} f(x) = \infty$, $\lim_{x\to 0} f(x) = 0$, $\lim_{x\to 5} f(x) = 25$

(2) $f(x) = \frac{1}{x}$

$\lim_{x\to\infty} f(x) = \lim_{x\to-\infty} f(x) = 0$, $\lim_{x\to 0+} f(x) = \infty$, $\lim_{x\to 0-} f(x) = -\infty$, $\lim_{x\to 0} \frac{1}{2}$ neexistuje [překlep v originálu?]

(3) $f(x) = \frac{|X|}{x}$ [překlep v originálu?]

$\lim_{x\to\infty} f(x) = 1$, $\lim_{x\to-\infty} f(x) = -1$, $\lim_{x\to 0+} f(x) = 1$, $\lim_{x\to 0-} f(x) = -1$, $\lim_{x\to 0} f(x)$ neexistuje

(4) $\lim_{x\to\infty} \sin x$ neexistuje

(5) $\lim_{x\to 1-} \arcsin x = -\frac{\pi}{2}$ [překlep v originálu?], $\lim_{x\to-\infty} \arctan x = -\frac{\pi}{2}$, $\lim_{x\to\infty} \operatorname{arccotg} x = 0$, $\lim_{x\to 0} 3^{-x} = 1$, $\lim_{x\to\infty} \pi^{-x} = 0$, $\lim_{x\to-\infty} \log x^2$, $\lim_{x\to 0+} \log |x|$

## Věta 11.2.

Nechť $\lim_{x\to-\infty} f(x) = a$, $\lim_{x\to x_0} f(x) = b$, $a, b \in \mathbb{R}$. Pak [překlep v originálu?]

(a) $\lim_{x\to x_0} |f(x)| = |a|$

(b) $\lim_{x\to x_0} (f(x) \pm g(x)) = a \pm b$

(c) $\lim_{x\to x_0} (f(x) \cdot g(x)) = a \cdot b$

(d) $\lim_{x\to x_0} \frac{f(x)}{g(x)} = \frac{a}{b}$ pro $b \neq 0$.

**Platí** (důležité limity)

(1) $\lim_{x\to 0} \frac{\sin x}{x} = 1$

(2) $\lim_{x\to 0} \frac{e^x - 1}{x} = 1$ [Nechť si vykreslí $f(x) = \frac{\sin x}{x}$, $f(x) = \frac{e^x - 1}{x}$ v programu DERIVE]

(1) $\lim_{x\to 2} \frac{x^2-4}{x-2} = \lim_{x\to 2} \frac{(x-2)(x-2)}{x-2} = \underline{4}$ [překlep v originálu?]

(2) $\lim_{x\to\infty} \frac{1}{1+e^{\frac{1}{x}}} = \frac{1}{1+e^0} = \underline{\frac{1}{2}}$

(3) $\lim_{x\to\frac{\pi}{4}} \frac{\cos x - \sin x}{\cos 2x} = \lim_{x\to\frac{\pi}{4}} \frac{\cos x - \sin x}{\cos^2 x - \sin^2 x} = \lim_{x\to\frac{\pi}{4}} \frac{1}{\cos x + \sin x} = \frac{1}{\frac{1}{\sqrt{2}} + \frac{1}{\sqrt{2}}} = \underline{\frac{\sqrt{2}}{2}}$

(4) $\lim_{x\to\infty} \frac{\cos^2 x}{x} = \lim_{x\to\infty} \left[\left(\frac{1}{x}\right) \cdot \cos^2 x\right] = 0$. Dle věty 11.1(b).