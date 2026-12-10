---
zdroj: 1M_Prednaska_21_NevlastniIntegral_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Nevlastni Integral
---
(a) $\displaystyle\int_0^1 \ln x\,\mathrm{d}x=\lim_{t\to 0_+}\int_t^1 \ln x\,\mathrm{d}x=\lim_{t\to 0_+}\left[x\ln x-x\right]_t^1=\lim_{t\to 0_+}(-1-t\ln t+t)$

$\displaystyle\lim_{t\to 0_+} t\ln t=[0\cdot\infty]=\lim_{t\to 0_+}\frac{\ln t}{t^{-1}}=\lim_{t\to 0_+}\frac{\frac{1}{t}}{-\frac{1}{t^2}}=\lim_{t\to 0_+}\frac{-t^2}{t}=0.$

Tedy $\displaystyle\int_0^1 \ln x\,\mathrm{d}x=-1$

(b) analogicky, $\displaystyle\int_{-1}^0 \ln(-x)\,\mathrm{d}x=-1.$

Celkem $\displaystyle\int_{-1}^1 \ln|x|\,\mathrm{d}x=-1-1=\underline{-2}$

## Příklad 21.5

Dokažte, že konvergence a hodnota nevlast. integrálu $\displaystyle\int_{-\infty}^{\infty} f(x)\,\mathrm{d}x$ nezávisí na volbě $a\in\mathbb{R}$(???)

## Příklad 21.6

$\displaystyle\int_0^{\pi/2} \operatorname{cotg}x\,\mathrm{d}x=\int_0^{\pi/2} \frac{\cos x}{\sin x}\,\mathrm{d}x$: sin. bod je 0

$\displaystyle\lim_{t\to 0_+}\int_t^{\frac{\pi}{2}} \frac{\cos x}{\sin x}\,\mathrm{d}x=\lim_{t\to 0_+}\left[\ln|\sin x|\right]_t^{\frac{\pi}{2}}=\lim_{t\to 0_+}(0-\ln|\sin t|)=-\lim_{t\to 0_+}\ln|\sin t|=\infty$

Tedy integrál $\underline{\text{diverguje}}$.

## Příklad 21.7

$\displaystyle\int_0^4 \frac{x\,\mathrm{d}x}{\sqrt{16-x^2}}$: sin. bod je 4

$\displaystyle\lim_{t\to 4_-}\int_0^t \frac{x\,\mathrm{d}x}{\sqrt{16-x^2}}$:

$\displaystyle\int \frac{x\,\mathrm{d}x}{\sqrt{16-x^2}}=\left|\begin{array}{l}16-x^2=u\\-2x\,\mathrm{d}x=\mathrm{d}u\end{array}\right|=-\frac{1}{2}\int u^{-\frac{1}{2}}\,\mathrm{d}u=-\frac{1}{2}\cdot\frac{u^{\frac{1}{2}}}{\frac{1}{2}}=-\sqrt{u}=-\sqrt{1}(\ast\ast\ast)$ [chybí v originálu]

$\displaystyle\lim_{t\to 4_-}\int_0^t \frac{x\,\mathrm{d}x}{\sqrt{16-x^2}}=\lim_{t\to 4_-}\left[-\sqrt{16-x^2}\right]_0^t=\lim_{t\to 4_-}\left(-\sqrt{16-t^2}+4\right)=\underline{\underline{4}}$

## Příklad 21.8

$\displaystyle\int_0^1 \frac{\mathrm{d}x}{x}$: 0 je singulární bod

$\displaystyle\lim_{t\to 0_+}\int_t^1 \frac{\mathrm{d}x}{x}=\lim_{t\to 0_+}\left[|\ln x|\right]_t^1 [\text{překlep v originálu?}]=\lim_{t\to 0_+}(0-\ln t)=\infty\ldots\underline{\underline{\text{diverguje}}}$

## Příklad 21.9

$\displaystyle\int_0^{\infty} e^{-5x}\,\mathrm{d}x$

$\displaystyle\lim_{t\to\infty}\int_0^t e^{-5x}\,\mathrm{d}x=\lim_{t\to\infty}\left[-\frac{1}{5}e^{-5x}\right]_0^t=\lim_{t\to\infty}\left(-\frac{1}{5}e^{-5t}+\frac{1}{5}\right)=\underline{\underline{\frac{1}{5}}}$

## Příklad 21.10

(D.ú.):

$\displaystyle\int_{-1}^1 \frac{\mathrm{d}x}{\sqrt{1-x^2}}=\pi,\quad \int_1^{\infty} \frac{\mathrm{d}x}{x}\text{ diverguje},\quad \int_0^8 \frac{\mathrm{d}x}{\sqrt{x}}=4\sqrt{2},\quad \int_{-\infty}^{\infty} \frac{2x}{1+x^2}\,\mathrm{d}x\text{ diverguje}$

$\displaystyle\int_0^{\frac{1}{2}} \frac{\mathrm{d}x}{x\ln^2 x}=\frac{1}{\ln 2},\quad \int_0^{\frac{1}{2}} \frac{\mathrm{d}x}{x\ln x}\text{ diverguje},\quad \int_1^3 \frac{\mathrm{d}x}{\sqrt[3]{(2-x)^2}}=6$