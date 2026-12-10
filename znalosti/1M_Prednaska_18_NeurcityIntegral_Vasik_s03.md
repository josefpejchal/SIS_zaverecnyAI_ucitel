---
zdroj: 1M_Prednaska_18_NeurcityIntegral_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Neurcity Integral
---
**(3)** $\int \ln x\,\mathrm{d}x = \int 1\cdot \ln x\,\mathrm{d}x = \left| \begin{array}{cc} u' = 1 & u = x \\ v = \ln x & v' = \frac{1}{x} \end{array} \right| = x\ln x - \int 1\,\mathrm{d}x = \underline{x\ln x - x + c}$

**(4)** $\int \arctan x\,\mathrm{d}x = \left| \begin{array}{cc} u' = 1 & u = x \\ v = \arctan x & v' = \frac{1}{1+x^2} \end{array} \right| = x\arctan x - \int \frac{x}{x^2+1}\,\mathrm{d}x = x\arctan x - \frac{1}{2}\int \frac{2x}{x^2+1}\,\mathrm{d}x = \underline{x\arctan x - \frac{1}{2}\ln(x^2+1) + c}$

**(5)** $\int \cos(\ln x)\,\mathrm{d}x = \left| \begin{array}{cc} u' = 1 & u = x \\ v = \cos(\ln x) & v' = -\sin(lnx)\cdot\frac{1}{x} \end{array} \right| = x\cos(\ln x) + \int \sin(\ln x)\,\mathrm{d}x = $ [překlep v originálu?]

$\left| \begin{array}{cc} u' = 1 & u = x \\ v = \sin(\ln x) & v' = \cos(\ln x)\cdot\frac{1}{x} \end{array} \right| = x\cos(\ln x) + x\sin(\ln x) - \int \cos(\ln x)\,\mathrm{d}x$

Tedy:

$$\int \cos(\ln x)\,\mathrm{d}x = x\cos(\ln x) + x\sin(\ln x) - \int \cos(\ln x)\,\mathrm{d}x \qquad / + \int \cos(\ln x)\,\mathrm{d}x$$

$$2\int \cos(\ln x)\,\mathrm{d}x = x\cos(\ln x) + x\sin(\ln x) \Rightarrow \int \cos(\ln x)\,\mathrm{d}x = \underline{x\,[\cos(\ln x) + \sin(\ln x)] +} \quad$$ [text je na okraji stránky useknut]

**Poznámka 18.3.** Typy integrálů, které lze spočítat metodou per partes

$\int x^n e^{ax}\,\mathrm{d}x:\ u' = e^{ax},\ v = x^n$

$\int x^n \cos ax\,\mathrm{d}x,\ \int x^n \sin ax\,\mathrm{d}x:\ v = x^n$

$\int x^n \arctan ax\,\mathrm{d}x,\ \int x^n \arcsin ax\,\mathrm{d}x,\ \int x^n (\ln x)^m\,\mathrm{d}x:\ u' = x^n$

## Příklad 18.5.

$\int \frac{(\ln x)^2}{\sqrt{x}}\,\mathrm{d}x = \int x^{-\frac{1}{2}}\cdot(\ln x)^2\,\mathrm{d}x = \sqrt{x}\,(2\ln^2 x - 8\ln x + 16) + c$

$\int \frac{\ln x}{x^2}\,\mathrm{d}x = \int x^{-2}\ln x\,\mathrm{d}x = -\frac{1}{x}(\ln x + 1) + c$