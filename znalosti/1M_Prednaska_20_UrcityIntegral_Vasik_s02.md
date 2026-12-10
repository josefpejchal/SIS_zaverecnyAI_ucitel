---
zdroj: 1M_Prednaska_20_UrcityIntegral_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Urcity Integral
---
# Aplikace určitého integrálu

## Poznámka 20.3

$$\int_a^b f[\varphi(x)]\cdot\varphi'(x)\,\mathrm{d}x=\int_\alpha^\beta f(t)\,\mathrm{d}t,$$ kde $\varphi(x)=t$, $\alpha=\varphi(a)$, $\beta=\varphi(b)$.

Tedy u substituce se nemusíme vracet od $t$ zpět k $x$, pokud přepočítáme meze.

## Příklad 20.2

(1)
$$\int_0^1 x\arctan x\,\mathrm{d}x=\left|\begin{array}{ll}u'=x, & u=\dfrac{x^2}{2}\\ v=\arctan x, & v'=\dfrac{1}{1+x^2}\end{array}\right|=\left[\frac{x^2}{x}\arctan x\right]_0^1-\frac{1}{2}\int_0^1\frac{x^2}{1+x^2}\,\mathrm{d}x=$$ [překlep v originálu?] (ve výrazu $\frac{x^2}{x}$ má být patrně $\frac{x^2}{2}$)

$$=\frac{1}{2}\cdot\frac{\pi}{4}-\frac{1}{2}\int_0^1\frac{(x^2+1)-1}{x^2+1}\,\mathrm{d}x=\frac{\pi}{8}-\frac{1}{2}\int_1^0\left(1-\frac{1}{1+x^2}\right)\mathrm{d}x=\frac{\pi}{8}-\frac{1}{2}\left[x-\arctan x\right]_0^1=$$ [překlep v originálu?] (meze druhého integrálu jsou zapsány jako $\int_1^0$, patrně má být $\int_0^1$)

$$=\frac{\pi}{8}-\frac{1}{2}\left(1-\frac{\pi}{4}\right)=\frac{\pi}{4}-\frac{1}{2}$$

(2)
$$\int_{\pi/6}^{\pi/2}\frac{(1-\sin^2 x)\cos x}{\sin^2 x}\,\mathrm{d}x=\left|\begin{array}{l}\sin x=t\\ \cos x\,\mathrm{d}x=\mathrm{d}t\end{array}\quad\begin{array}{l}\text{[chybí v originálu]}\\ \text{[chybí v originálu]}\end{array}\right|=\int_{1/2}^1\frac{1-t^2}{t^2}\,\mathrm{d}t=\left[-\frac{1}{t}-t\right]_{1/2}^1=$$
$$=\underbrace{\left(-\frac{1}{1}-1\right)}_{-2}-\underbrace{\left(-2-\frac{1}{2}\right)}_{-\frac{5}{2}}=\frac{1}{2}$$

(3) (D.ú.)

$$\int_0^{\pi/2}\sin^3 x\cos^2 x\,\mathrm{d}x=\frac{1}{3}-\frac{1}{5},\qquad \int_{\ln 2}^{\ln 3}\frac{e^x\,\mathrm{d}x}{e^{2x}-1}=\left|e^x=t\right|=\frac{1}{2}\left(\ln\frac{1}{2}-\ln\frac{1}{3}\right),$$

$$\int_1^9\frac{\mathrm{d}x}{1+\sqrt{x}}=\left|x=t^2\right|=4-2\ln 2,\qquad \int_4^5\frac{\sqrt{x-4}}{1+\sqrt{x-4}}\,\mathrm{d}x=\left|x-4=t^2\right|=2\ln 2-1$$

### Aplikace určitého integrálu

(a) **obsah rovinné množiny**
$$P=\int_a^b f(x)\,\mathrm{d}x$$

(a2) $$P=\int_a^b\big(f(x)-g(x)\big)\,\mathrm{d}x$$

(a3) Je-li $f$ dána parametricky rovnicemi $x=\varphi(t)$, $y=\psi(t)$, $t\in\langle\alpha\beta\rangle$ [překlep v originálu?] (chybí čárka mezi $\alpha$ a $\beta$), tak
$$P=\left|\int_\alpha^\beta\psi(t)\cdot\varphi'(t)\right|\mathrm{d}t$$

(b) **délka křivky $C$, jež je grafem funkce $f(x)$**
$$L(C)=\int_a^b\sqrt{1+\big(f'(x)\big)^2}\,\mathrm{d}x,\qquad L(C)=\int_\alpha^\beta\sqrt{\big(\varphi'(t)\big)^2+\big(\psi'(t)\big)^2}\,\mathrm{d}t$$

(c) **objem rotujícího tělesa** vzniklého rotací spojité nezáporné funkce $f(x)$ kolem osy $(\ast\ast\ast)$ [chybí v originálu].
$$V=\pi\int_a^b f^2(x)\,\mathrm{d}x,\qquad V=\pi\left|\int_\alpha^\beta\psi^2(t)\varphi'(t)\,\mathrm{d}t\right|$$

Při rotaci kolem osy $y$ je
$$V=2\pi\int_a^b \times f(x)\,\mathrm{d}x$$ [překlep v originálu?] (symbol $\times$ patrně má být $x$)

(d) **obsah pláště rotujícího tělesa** rotací kolem osy $x$: