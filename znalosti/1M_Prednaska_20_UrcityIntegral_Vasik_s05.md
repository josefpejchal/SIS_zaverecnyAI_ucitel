---
zdroj: 1M_Prednaska_20_UrcityIntegral_Vasik.pdf
strana: 5
druh: teorie
obtiznost: 0
tema: Urcity Integral
---
## Příklad 20.9. Odvoďte vzorec pro povrch koule.

Koule vznikne rotací kružnice $x = r\cos t,\ y = r\sin t,\ t \in \langle 0, \pi\rangle$ kolem osy $x$.

$\varphi'(t) = -r\sin t,\ \psi'(t) = r\cos t$

$$\int = 2\pi\int_0^{\pi} r\sin t\sqrt{r^2\sin^2 t + r^2\cos^2 t}\,\mathrm{d}t = 2\pi r^2\int_0^{\pi}\sin t\,\mathrm{d}t = 2\pi r^2\left[-\cos t\right]_0^{\pi} = 4\pi r^2$$

## Příklad 20.10. Určete obsah obrazce omezeného parabolami $y = \dfrac{x^2-2}{3}$, $y = x^2 - \dfrac{4}{3}x - 6$.

$[24]$

## Příklad 20.11. Vypočtěte objem [chybí v originálu] o vnějším poloměru $a$, vnitřním poloměru $r$.

Kružnici $(x - a)^2 + x^2 = r^2$ necháme rotovat kolem osy $y$. [překlep v originálu?]

Symetrie dává: necháme rotovat horní půlkružnici a výsledek vynásobíme 2.

$y = f(x):\quad y = \sqrt{r^2 - (x-a)^2}$

Vzorec: $$V = 2\pi\int_a^b x f(x)\,\mathrm{d}x$$ objem tělesa vzniklého rotací spojité nezáporné funkce $y = f(x)$ kolem osy $y$.

Symetrie:

$$V = 2\cdot 2\pi\int_{a-r}^{a+r} x\sqrt{r^2-(x-a)^2}\,\mathrm{d}x = \left|\begin{array}{c} x-a=t \\ \mathrm{d}x=\mathrm{d}t\end{array}\right| = 4\pi\int_{-r}^{r}(t+a)\sqrt{r^2-t^2}\,\mathrm{d}t =$$

$$= \left|\begin{array}{c} t=r\sin u \\ \mathrm{d}t=r\cos u\,\mathrm{d}u\end{array}\right| = 4\pi\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}(r\sin u + a)\sqrt{r^2-r^2\sin^2 u}\cdot r\cos u\,\mathrm{d}u =$$

$$= 4\pi r^2\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}(r\sin u + a)\cos^2 u\,\mathrm{d}u = \underbrace{4\pi r^3\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\cos^2 u\sin u\,\mathrm{d}u}_{I_1} + \underbrace{4\pi r^2 a\int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\cos^2 u\,\mathrm{d}u}_{I_2}$$

$$I_1 = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\cos^2 u\sin u\,\mathrm{d}u = \left|\begin{array}{c} \cos u = s \\ -\sin u\,\mathrm{d}u = \mathrm{d}s\end{array}\right| = -\int_0^0 s^2\,\mathrm{d}s = 0$$

$$I_2 = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\cos^2 u\,\mathrm{d}u = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\frac{1+\cos 2u}{2}\,\mathrm{d}u = \int_{-\frac{\pi}{2}}^{\frac{\pi}{2}}\left(\frac12 + \frac12\cos 2u\right)\mathrm{d}u = \left[\frac12 u + \frac14\sin 2u\right]_{-\frac{\pi}{2}}^{\frac{\pi}{2}} = \frac{\pi}{2}$$

Tedy $V = 4\pi r^2 a\cdot\dfrac{\pi}{2} = 2\pi^2 r^2 a$ (výsledek souhlasí).

## Příklad 20.12. Vypočtěte povrch [chybí v originálu] plochy.

Vyjde $S = 4\pi^2 a r$