---
zdroj: 1M_Prednaska_19_SubstitucniMetoda_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Substitucni Metoda
---
# Integrace goniometrických funkcí

(4) D.ú.

$$\int \frac{11x^2+2x-33}{x^2-3}\,dx = \ln|x-3| + \ln\left|x+\sqrt{3}\right| + 11x + c \quad \text{[překlep v originálu?]}$$

(5)

$$\int \frac{8x-31}{x^2-9x+14}\,dx = 3\ln|x-2| + 5\ln|x-7| + c$$

(6)

$$\int \frac{27}{\sqrt{2}\,x-5}\,dx = \left| \begin{array}{l} \sqrt{2}\,x-5 = t \\ \sqrt{2}\,dx = dt \end{array} \right| = \frac{27}{\sqrt{2}}\ln\left|\sqrt{2}\,x-5\right| + c$$

**Integrace goniometrických funkcí**

$$\int R(\sin x, \cos x)\,dx, \text{ kde } \mathbb{R} \text{ je racionální funkce}$$

(1) Integrál změní znaménko při změně znaménka u $\cos x$: $\boxed{\sin x = t}$.

(2) Integrál změní znaménko při změně znaménka u $\sin x$: $\boxed{\cos x = t}$.

(3) Integrál nezmění znaménko při současné změně znaménka u $\sin x$ a $\cos x$: $\boxed{\tan x = t}$.

(4) Univerzální substituce (= funguje vždy): $\tan\frac{x}{2} = t$

## Příklad 19.3.

(1) (a)

$$\int \sin^5 x\,dx = \left| \begin{array}{l} \cos x = t \\ -\sin x\,dx = dt, \quad dx = -\dfrac{dt}{\sqrt{1-t^2}} \end{array} \right| = -\int \sqrt{(1-t^2)^5}\cdot\frac{1}{\sqrt{1-t^2}}\,dt =$$

$$= -\int (1-t^2)^2\,dt = -\int (1-2t^2+t^4)\,dt = -t+\frac{2}{3}t^3-\frac{15}{5} = -\cos x\,\frac{2}{3}\cos^3 x - \frac{1}{5}\cos^5 x + c$$

[překlep v originálu?] (v úpravě chybí člen $-\frac{1}{5}t^5$ a znaménko u $\frac{2}{3}t^3$ je zapsáno jako za $\cos x$; výraz $\frac{15}{5}$ místo $\frac{1}{5}t^5$)

(b)

$$\int \sin^5 x\,dx = \left| \begin{array}{l} \cos x = t \\ -\sin x\,dx = dt, \quad \sin^5 x = \sin^4 x\cdot\sin x = (1-\cos^2 x)^2\cdot\sin x \end{array} \right| = -\int (1-t^2)^2\,dt =$$

$$\ldots$$

(2)

$$\int \frac{\cos^5 x}{\sin^4 x}\,dx = \left| \begin{array}{l} \sin x = t \\ \cos x\,dx = dt, \quad dx = +\dfrac{dt}{\sqrt{1-t^2}} \end{array} \right| = \int \frac{\sqrt{(1-t^2)^5}}{t^4}\cdot\frac{1}{\sqrt{1-t^2}}\,dt = \int \frac{(1-t^2)^2}{t^4}\,dt =$$

$$\int (t^{-4}-2t^{-2}+1)\,dt = -\frac{1}{3\sin^3 x} + \frac{2}{\sin x} + \sin x + c$$

(3)

$$\int \frac{dx}{4\sin x - 7\cos x - 7} = \left| \begin{array}{l} \tan\frac{x}{2} = t \\ \frac{1}{\cos^2\frac{x}{2}}\cdot\frac{1}{2}dx = dt \\ \sin\frac{x}{2} = \frac{t}{\sqrt{1+t^2}},\ \cos\frac{x}{2} = \frac{1}{\sqrt{1+t^2}} \\ \sin x = \frac{2t}{1+t^2},\ \cos x = \frac{1-t^2}{1+t^2},\ dx = \frac{2\,dt}{1+t^2} \end{array} \right| =$$

$$\int \frac{1}{4\cdot\frac{2t}{1+t^2}-7\cdot\frac{1-t^2}{1+t^2}-7}\cdot\frac{2}{1+t^2}\,dt = \int \frac{dt}{4t-7} = \left| \begin{array}{l} 4t-7 = u \\ 4\,dt = du \end{array} \right| = \frac{1}{4}\ln|u| = \frac{1}{4}\ln|4t-7| =$$

$$\frac{1}{4}\ln\left|4\tan\frac{x}{2}-7\right| + c$$

(4)

$$\int \frac{\sin^3 x}{1+\cos^2 x}\,dx = \left| \cos x = t \right| = \int \frac{t^2-1}{t^2+1}\,dt = \cos x - 2\arctan(\cos x) + c$$

(5)

$$\int \frac{dx}{\sin x\cos 2x} = \int \frac{dx}{\sin x\cdot(\cos^2 x-\sin^2 x)} = \left| \cos x = t \right| = \frac{1}{2}\ln\left|\frac{1-\cos x}{1+\cos x}\right| + \frac{1}{\sqrt{2}}\ln\left|\frac{1+\sqrt{2}\cos x}{-1+\sqrt{2}\cos x}\right| + c$$

**Integrace jiných funkcí**