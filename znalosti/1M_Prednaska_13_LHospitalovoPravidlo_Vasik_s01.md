---
zdroj: 1M_Prednaska_13_LHospitalovoPravidlo_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: LHospitalovo Pravidlo
---
# 13 L'Hospitalovo pravidlo.

## Věta 13.1.

Nechť $X_0 \in \mathbb{R}^*$, $\lim_{x\to x_0} f(x) = \lim_{x\to x_0} g(x) = 0$ nebo $\lim_{x\to x_0} |g(x)| = \infty$.

Existuje-li limita $\lim_{x\to x_0} \dfrac{f'(x)}{g'(x)}$, existuje i limita $\lim_{x\to x_0} \dfrac{f(x)}{g(x)}$ a platí $\lim_{x\to x_0} \dfrac{f(x)}{g(x)} = \lim_{x\to x_0} \dfrac{f'(x)}{g'(x)}$.

## Poznámka 13.1.

Věta platí i pro limitu zprava a limitu zleva.

## Poznámka 13.2.

Neurčité výrazy, kde lze použít L'Hospitalovo pravidlo.

(1) $\lim_{x\to x_0} \dfrac{f(x)}{g(x)} = \left[\dfrac{0}{0}, \dfrac{\infty}{\infty}\right]$, $\lim_{x\to x_0} \dfrac{f(x)}{g(x)} = \lim_{x\to x_0} \dfrac{f'(x)}{g'(x)}$

(2) $\lim_{x\to x_0} [f(x) \cdot g(x)] = [0 \cdot \infty]$

$f(x) \cdot g(x) = \left.\begin{aligned} \dfrac{f(x)}{(g(x))^{-1}} &= \left[\dfrac{0}{0}\right] \\ \dfrac{g(x)}{(f(x))^{-1}} &= \left[\dfrac{\infty}{\infty}\right] \end{aligned}\right\}$ převedeme na 1

(3) $\lim_{x\to x_0} [f(x) - g(x)] = [\infty - \infty]$

$f(x) - g(x) = \dfrac{1}{(f(x))^{-1}} - \dfrac{1}{(g(x))^{-1}}$, převedeme na (1)

(4) $\lim_{x\to x_0} f(x)^{g(x)} = [1^\infty, \infty^0, 0^0]$

$f^g = e^{g \ln f}$, stačí spočítat $\lim_{x\to x_0} (g(x) \ln f(x))$

## Příklad 13.1.

## Příklad 13.2.

(1) $\lim_{x\to 0} \dfrac{e^x - e^{-x} - 2x}{x - \sin x} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{e^x - e^{-x} - 2}{1 - \cos x} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{e^x - e^{-x}}{+\sin x} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{e^x + e^{-x}}{+\cos x} = \underline{2}$

(2) $\lim_{x\to\infty} x \ln \dfrac{x+1}{x} = [\infty \cdot 0] = \lim_{x\to\infty} \dfrac{\ln \frac{x+1}{x}}{\frac{1}{x}} = \left[\dfrac{0}{0}\right] = \lim_{x\to\infty} \dfrac{\frac{x}{x+1} \cdot \frac{x-(x+1)}{x^2}}{-x^{-2}} = \lim_{x\to\infty} \dfrac{x}{x+1} = \left[\dfrac{\infty}{\infty}\right] = \lim_{x\to\infty} \dfrac{1}{1} = \underline{1}$

(3) $\lim_{x\to 0} \left(\dfrac{1}{x} - \dfrac{1}{\ln(x+1)}\right) = [\infty - \infty] = \lim_{x\to 0} \dfrac{\ln(x+1) - x}{x \ln(x+1)} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{\frac{1}{x+1} - 1}{\ln(x+1) + \frac{x}{x+1}} = \lim_{x\to 0} \dfrac{\frac{1-(x+1)}{x+1}}{\frac{(x+1)\ln(x+1) + x}{x+1}} = \lim_{x\to 0} \dfrac{-x}{(x+1)\ln(x+1) + x} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{-1}{\ln(x+1) + 1 + 1} = -\underline{\dfrac{1}{2}}$

(4) $\lim_{x\to \frac{\pi}{2}} \left(\dfrac{x}{\operatorname{cotg} x} - \dfrac{\pi}{2\cos x}\right) = [\infty - \infty] = \lim_{x\to \frac{\pi}{2}} \dfrac{2x\sin x - \pi}{2\cos x} = \left[\dfrac{0}{0}\right] = \lim_{x\to \frac{\pi}{2}} \dfrac{2\sin x + 2x\cos x}{-2\sin x} = \underline{\underline{-1}}$

(5) $\lim_{x\to 0} (\cos 2x)^{\frac{3}{x^2}} = [1^\infty] = \lim_{x\to 0} e^{\frac{3}{x^2}\ln\cos 2x} = \lim_{x\to 0} \dfrac{3\ln\cos 2x}{(***)} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{\frac{-6\sin 2x}{\cos 2x}}{(***)} = \lim_{x\to 0} \dfrac{-3\sin 2x}{x\cos 2x} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{-6\cos 2x}{\cos 2x - 2x\sin 2x} = -6 = \underline{\underline{e^{-6}}}$

(6) $\lim_{x\to\infty} \sqrt[x]{\dfrac{1}{x^2}} = \lim_{x\to\infty} \left(\dfrac{1}{x^2}\right)^{\frac{1}{x}} = [0^0] = \lim_{x\to\infty} e^{\frac{1}{x}\ln\frac{1}{x^2}} = \lim_{x\to\infty} \dfrac{1}{x}\ln\dfrac{1}{x^2} = \lim_{x\to\infty} \dfrac{1}{x}(\ln 1 - \ln x^2) = \lim_{x\to\infty} -\dfrac{\ln x^2}{x} = \left[\dfrac{\infty}{\infty}\right] = \lim_{x\to\infty} \dfrac{-\frac{1}{x^2}\cdot 2}{1} = \lim_{x\to\infty} -\dfrac{2}{x} = (***) = e^0 = \underline{1}$ [chybí v originálu]

(7) $\lim_{x\to 0} (\operatorname{cotg} x)^{\frac{1}{\ln x}} = [\infty^0] = \lim_{x\to 0} e^{\frac{1}{\ln x}\ln\operatorname{cotg} x} = \lim_{x\to 0} \dfrac{\ln\operatorname{cotg} x}{\ln x} = \left[\dfrac{\infty}{\infty}\right] = \lim_{x\to 0} \dfrac{\tan x \cdot \left(-\frac{1}{\sin^2 x}\right)}{\frac{1}{x}} = \lim_{x\to 0} \dfrac{-x}{\sin x \cos x} = \left[\dfrac{0}{0}\right] = \lim_{x\to 0} \dfrac{-1}{\cos^2 x - \sin^2 x} = (***) = \underline{\underline{e^{-1}}}$ [chybí v originálu]