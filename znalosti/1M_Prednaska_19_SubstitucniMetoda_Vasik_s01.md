---
zdroj: 1M_Prednaska_19_SubstitucniMetoda_Vasik.pdf
strana: 1
druh: teorie
obtiznost: 0
tema: Substitucni Metoda
---
# 19 Substituční metoda.

## Příklad 19.1.

(1) $$\int \cos(3x-5)\,\mathrm{d}x = \left|\begin{array}{l} 3x-5=t \\ 3\,\mathrm{d}x=\mathrm{d}t,\quad \mathrm{d}x=\frac{1}{3}\mathrm{d}t \end{array}\right| = \frac{1}{3}\int \cos t\,\mathrm{d}t = \frac{1}{3}\sin t = \frac{1}{3}\sin(3x-5)+c$$

(2) $$\int (4x-2)^{13}\,\mathrm{d}x = \left|\begin{array}{l} 4x-2=t \\ 4\,\mathrm{d}x=\mathrm{d}t,\quad \mathrm{d}x=\frac{1}{4}\mathrm{d}t \end{array}\right| = \frac{1}{4}\int t^{13}\,\mathrm{d}t = \frac{1}{4}\cdot\frac{t^{14}}{14} = \frac{(4x-2)^{14}}{56}+c$$

(3) $$\int \frac{1}{x\ln x}\,\mathrm{d}x = \left|\begin{array}{l} \ln x=t \\ \frac{1}{x}\,\mathrm{d}x=\mathrm{d}t \end{array}\right| = \int \frac{1}{t}\,\mathrm{d}t = \ln|t| = \ln|\ln x|+c$$

(4) $$\int \frac{\sqrt[3]{\arctan x}}{1+x^2}\,\mathrm{d}x = \left|\begin{array}{l} \arctan x=t \\ \frac{1}{1+x^2}\,\mathrm{d}x=\mathrm{d}t \end{array}\right| = \int t^{\frac{1}{3}}\,\mathrm{d}t = \frac{t^{\frac{4}{3}}}{\frac{4}{3}} = \frac{3}{4}\sqrt[3]{(\arctan x)^4}+c$$

(5) $$\int \sin^5 x\cos x\,\mathrm{d}x = \left|\begin{array}{l} \sin x=t \\ \cos x\,\mathrm{d}x=\mathrm{d}t \end{array}\right| = \int t^5\,\mathrm{d}t = \frac{t^6}{6} = \frac{16}{6} = \frac{1}{6}\sin^6 x+c \quad \text{[překlep v originálu?]}$$

(6) $$\int \frac{\sin x}{\sqrt[3]{1+2\cos x}}\,\mathrm{d}x = \left|\begin{array}{l} 1+2\cos x=t \\ -2\sin x\,\mathrm{d}x=\mathrm{d}t \quad \sin x\,\mathrm{d}x=-\frac{1}{2}\mathrm{d}t \end{array}\right| = -\frac{1}{2}\int t^{-\frac{1}{3}}\,\mathrm{d}t = -\frac{1}{2}\cdot\frac{t^{\frac{2}{3}}}{\frac{2}{3}} = -\frac{3}{4}\sqrt[3]{(1+2\cos x)^2}$$

(7) $$\int x\sqrt{x^2+1}\,\mathrm{d}x = \left|\begin{array}{l} x^2+1=t \\ 2x\,\mathrm{d}x=\mathrm{d}t \end{array}\right| = \frac{1}{2}\int t^{\frac{1}{2}}\,\mathrm{d}t = \frac{1}{2}\cdot\frac{t^{\frac{3}{2}}}{\frac{3}{2}} = \frac{1}{3}\sqrt{(x^2+1)^3}+c$$

(8) $$\int \arcsin x\,\mathrm{d}x = \left|\begin{array}{l} u'=1 \quad u=x \\ v=\arcsin x \quad v'=\frac{1}{\sqrt{1-x^2}} \end{array}\right| = x\arcsin x - \int \frac{x\,\mathrm{d}x}{\sqrt{1-x^2}} = \left|\begin{array}{l} 1-x^2=t^2 \\ -2x\,\mathrm{d}x=2t\,\mathrm{d}t \\ x\,\mathrm{d}x=-t\,\mathrm{d}t \end{array}\right| =$$
$$= x\arcsin x + \int \frac{t\,\mathrm{d}t}{t} = x\arcsin x + t = x\arcsin x + \sqrt{1-x^2}+c$$

$$\int \arctan \sqrt{x}\,\mathrm{d}x = \left|\begin{array}{l} x=t^2 \\ \mathrm{d}x=2t\,\mathrm{d}t \end{array}\right| = 2\int r\arctan t\,\mathrm{d}t = \left|\begin{array}{l} u'=t \quad u=\frac{b^2}{2} \\ v=\arctan t \quad v'=\frac{1}{1+b^2} \end{array}\right| =$$
$$t^2\arctan t - \int \frac{t^2}{t^2+1}\,\mathrm{d}t = t^2\arctan t - \int \frac{(t^2+1)-1}{t^2+1}\,\mathrm{d}t = t^2\arctan t - \int \left(1-\frac{1}{t^2+1}\right)\mathrm{d}t =$$ [chybí v originálu]

[překlepy v originálu: "2∫ r arctan t dt" (má být t), "u = b²/2, v' = 1/(1+b²)" (má být t²/2 a 1/(1+t²))]

## Poznámka 19.1.

Výpočet integrálů $\int \sin^2 x\,\mathrm{d}x$, $\int \cos^2 x\,\mathrm{d}x$.

Před integrací upravíme: $\sin^2 x = \frac{1-\cos^2 x}{2}$, $\cos^2 x = \frac{1+\cos^2 x}{2}$ (= známé vzorečky)

$$\int \sin^2 x\,\mathrm{d}x = \frac{1}{2}\int(1-\cos 2x)\,\mathrm{d}x = \frac{1}{2}x - \frac{1}{2}\int \cos 2x\,\mathrm{d}x = \left|\begin{array}{l} 2x=t \\ 2\,\mathrm{d}x=\mathrm{d}t,\quad \mathrm{d}x=\frac{1}{2}\mathrm{d}t \end{array}\right| = \frac{1}{2}x - \frac{1}{4}\int \cos t\,\mathrm{d}t = \frac{1}{2}x - \frac{1}{4}\sin 2x + c$$

[překlep v originálu: v úpravě pro $\cos^2 x$ je vzorec $\frac{1+\cos^2 x}{2}$ (má být $\frac{1+\cos 2x}{2}$)]

## Poznámka 19.2.

Interpretace racionálně lomené funkce $R(x) = \frac{P(x)}{Q(x)}$:

(a) polynom $Q(x)$ má něj. komplexní kořen: Tento případ nebudeme probírat.

(b) polynom $Q(x)$ má pouze reálné kořeny.

Postup:

(1) Je-li $\operatorname{st} P(x) \geq \operatorname{st} Q(x)$, tak provedeme dělení $P(x) = Q(x)$ a tím rozložíme $R(x)$ na součet polynomu a ryze lomené rac. funkce.