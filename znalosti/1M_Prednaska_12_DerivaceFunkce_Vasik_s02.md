---
zdroj: 1M_Prednaska_12_DerivaceFunkce_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Derivace Funkce
---
## Věta 12.2 (Přehled vzorců pro derivování).

1. $(c)' = 0$
2. $(x^a)' = a \cdot x^{a-1}$
3. $(e^x)' = e^4$ [překlep v originálu?]
4. $(a^x)' = a^x \cdot \ln a$
5. $(\ln^x)' = \frac{1}{x}$ [překlep v originálu?]
6. $(\log_a x)' = \frac{1}{x \ln_a}$
7. $(\sin x)' = \cos x$
8. $(\cos x)' = -\sin x$
9. $(\tan x)' = \frac{1}{\cos^2 x}$
10. $(\operatorname{cotg} x)' = -\frac{1}{\sin^2 x}$
11. $(\arcsin x)' = \frac{1}{\sqrt{1-x^2}}$
12. $(\arccos x)' = -\frac{1}{\sqrt{1-x^2}}$
13. $(\arctan x)' = \frac{1}{1+x^2}$
14. $(\operatorname{arccotg} x)' = -\frac{1}{1+x^2}$
15. $(C \cdot f(x))' = C \cdot f'(x)$
16. $(f \pm g)' = f' \pm g'$
17. $(f \cdot g)' = f'g + fg'$
18. $\left(\frac{f}{g}\right)' = \frac{f'g - fg'}{g^2}$
19. $(f[\varphi(x)])' = f'[\varphi(x)] \cdot \varphi'(x)$
20. $f(x)^{g(x)} = e^{g(x)\cdot \ln f(x)}, \quad (f(x)^{g(x)})' = e^{g \ln f} \left[g' \ln f + g \cdot \frac{f'}{f}\right].$

## Příklad 12.3 Zderivujte

1. $y = \frac{5x^2}{\sqrt[5]{x}} + 30\sqrt[15]{x} + \frac{6}{\sqrt[3]{x}}$
2. $y = \sqrt[3]{x^2\sqrt{x^4\sqrt{x^3}}}$
3. $y = \frac{x^3 + 3x^2 - 1}{x^4 + 2}$
4. $y = (5x^4 - 3x^3 + 2x - 11)^6$
5. $y = \sqrt[4]{1 + \sqrt[3]{1 + \sqrt{x}}}$
6. $y = \cos(5x + 3)$
7. $y = \sin^3 x^5$
8. $y = \sin^2(3x + 5)$
9. $y = \tan(x^2 + 1)$
10. $y = \sin(\sin(\sin x))$
11. $y = \sin^3(\cos^2(\tan x))$
12. $y = \frac{\cos^2 x}{\cos x^2}$
13. $y = \log_2^2 x$
14. $y = 3^{\ln x^2}$
15. $y = \ln \operatorname{arccotg} \frac{1}{\sqrt{x}}$
16. $y = 10^{x \cdot \tan x}$
17. $y = \frac{2}{\sqrt{\tan x}}$
18. $y = x^{\sin x}$
19. $y = x \sin^2 x^3 \ln x^2$
20. $y = \sqrt{x \sin x \sqrt{1-x^2}}$
21. $y = \frac{2x+1}{3} + e^{-5} + e^{-x}$

## Poznámka 12.1

$(f \cdot g)' = f'g + fg'$; $(f \cdot g \cdot h)' = f'gh + fg'h + fgh', \ldots$