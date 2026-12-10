---
zdroj: 1M_Prednaska_20_UrcityIntegral_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Urcity Integral
---
$x_1 = \frac{\pi}{6},\ x_2 = \frac{5}{6}\pi$. Tedy $a = \frac{\pi}{6},\ b = \frac{5}{6}\pi$

$$P = \int_{\frac{\pi}{6}}^{\frac{5}{6}\pi} \left(\sin x - \frac{1}{2}\right)\mathrm{d}x = \left[-\cos x - \frac{1}{2}x\right]_{\frac{\pi}{6}}^{\frac{5}{6}\pi} = \sqrt{3} - \frac{\pi}{3}$$

## Příklad 20.4.

Určete objem množiny vzniklé rotací funkce $f(x) = \sin x,\ x \in \langle 0, \pi \rangle$ kolem osy $x$.

$$V = \pi \int_0^{\pi} \sin^2 x\,\mathrm{d}x = \pi \int_0^{\pi} \frac{1-\cos 2x}{2}\,\mathrm{d}x = \frac{\pi}{2}\left[x - \frac{1}{2}\sin 2x\right]_0^{\pi} = \frac{\pi^2}{2}$$

## Příklad 20.5.

Určete obsah obrazce ohraničeného křivkami $f(x) = x^2,\ f(x) = \sqrt{4}$.

Průsečíky: $x^2 = \sqrt{4} \Rightarrow x^4 = x,\ x^4 - x = 0,\ x(x^3 - 1) = 0$

$x = 0,\ x = 1,\ A = [0, 0],\ B = [1, 1]$

$$P = \int_0^1 \left(\sqrt{x} - x^2\right)\mathrm{d}x = \left[\frac{2}{3}x^{\frac{3}{2}} - \frac{1}{3}x^3\right]_0^1 = \frac{1}{3}$$

## Příklad 20.6.

Určete objem a povrch tělesa vzniklého rotací asteroidy $x = a\cos^3 t,\ y = a\sin^3 t,\ t \in \langle 0, 2\pi \rangle$ kolem osy $x$.

$$V = \pi \left| \int_{\alpha}^{\beta} \psi^2(t)\varphi'(t)\,\mathrm{d}t \right|, \quad \int = 2\pi \int_{\alpha}^{\beta} \psi(t)\sqrt{(\varphi'(t))^2 + (\psi'(t))^2}\,\mathrm{d}t \quad [\text{překlep v originálu?}]$$

$\varphi(t) = a\cos^3 t,\ \psi(t) = a\sin^3 t$

$\varphi'(t) = -3a\cos^2 t\sin t,\ \varphi'(t) = 3a\sin^2 t\cos t$ [překlep v originálu?]

Symetrie: $V = 2 \cdot \pi \cdot \left| \int_0^{\frac{\pi}{2}} a^2\sin^6 t \cdot (-3a\cos^2 t\sin t)\,\mathrm{d}t \right| = 6\pi a^3 \left| \int_0^{\frac{\pi}{2}} \sin^7 t\cos^2 t\,\mathrm{d}t \right| =$

$$\left| \begin{array}{l} \cos t = u \\ -\sin t\,\mathrm{d}t = \mathrm{d}u \end{array} \right| = -6\pi a^3 \int_1^0 u^2(1-u^2)^3\,\mathrm{d}u = 6\pi a^3 \int_0^1 (u^2 - 3u^4 + 3u^6 - u^8)\,\mathrm{d}u =$$

$$6\pi a^3 \left[\frac{u^3}{3} - 3\frac{u^5}{5} + 3\frac{u^7}{7} - \frac{u^9}{9}\right]_0^1 = \frac{32\pi a^3}{105}$$

Symetrie: $\int = 2\cdot 2\pi \int_0^{\frac{\pi}{2}} a\sin^3 t\sqrt{9a^2\cos^4 t\sin^2 t + 9a^2\sin^4 t\cos^2 t}\,\mathrm{d}t = 12\pi a^2 \int_0^{\frac{\pi}{2}} \sin^4 t\cos t\,\mathrm{d}t =$

$$\left| \begin{array}{l} \sin t = u \\ \cos t\,\mathrm{d}t = \mathrm{d}u \end{array} \right| = 12\pi a^2 \int_0^1 u^4\,\mathrm{d}u = 12a^2 \left[\frac{u^5}{5}\right]_0^1 = \frac{12\pi a^2}{5}$$

## Příklad 20.7.

Určete délku asteroidy.

Symetrie: $L = 4\int_0^{\frac{\pi}{2}} \sqrt{9a^2\cos^4 t\sin^2 t + 9a^2\sin^4 t\cos^2 t}\,\mathrm{dt} = 12a\int_0^{\frac{\pi}{2}} \sin t\cos t\,\mathrm{d}t =$ [chybí v originálu]

## Příklad 20.8.

Určete obsah obrazce omezeného grafy funkcí $y = \sin^3 x,\ y = \cos^3 x$ a přímkami $x = 0,\ x = \frac{\pi}{4}$.

$$P = \int_0^{\frac{\pi}{4}} (\cos^3 x - \sin^3 x)\,\mathrm{d}x = \int_0^{\frac{\pi}{4}} \cos^3 x\,\mathrm{d}x - \int_0^{\frac{\pi}{4}} \sin^3 x\,\mathrm{d}x = I_1 - I_2$$

$$I_1 = \left| \begin{array}{l} \sin x = t \\ \cos x\,\mathrm{d}x = \mathrm{d}t \end{array} \right| = \int_0^{\frac{\sqrt{2}}{2}} (1-t^2)\,\mathrm{d}t = \left[t - \frac{t^3}{3}\right]_0^{\frac{\sqrt{2}}{2}} = \frac{\sqrt{2}}{2} - \frac{\sqrt{2}}{12}$$

$$I_2 = \left| \begin{array}{l} \cos x = t \\ -\sin x\,\mathrm{d}x = \mathrm{d}t \end{array} \right| = -\int_1^{\frac{\sqrt{2}}{2}} (1-t^2)\,\mathrm{d}t = \left[\frac{t^3}{3} - t\right]_1^{\frac{\sqrt{2}}{2}} = \frac{\sqrt{2}}{12} - \frac{\sqrt{2}}{2} - \frac{1}{3} + 1$$

$$P = I_1 - I_2 = \sqrt{2} - \frac{\sqrt{2}}{6} - \frac{2}{3} \doteq \varnothing \cdot 512 \text{(* * *)}$$

[chybí v originálu]