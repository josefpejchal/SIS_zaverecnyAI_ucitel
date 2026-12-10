---
zdroj: 1M_Prednaska_17_KrivkyParametrickyPolarne_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Krivky Parametricky Polarne
---
## Příklad 17.8

Určete rovnici tečny a normály ke křivce $\rho = \dfrac{\pi}{\varphi}$.

Bod dotyku odpovídá úhlu $\varphi = \dfrac{\pi}{2}$.

$[t: \; 2x - \pi y + 2\pi = 0, \; n: \; \pi x + 2y - 4 = 0]$

Řeš.: $x = \dfrac{\pi}{\varphi}\cos\varphi$

$y = \dfrac{\pi}{\varphi}\sin\varphi$

Bod dotyku: $x = 0, \; y = 2, \; A = [0, 2]$

$$f' = \frac{-\dfrac{\pi}{\varphi^2}\sin\varphi + \dfrac{\pi}{\varphi}\cos\varphi}{-\dfrac{\pi}{\varphi^2}\cos\varphi - \dfrac{\pi}{\varphi}\sin\varphi} = \frac{\cos\varphi - \dfrac{1}{\varphi}\cos\varphi}{-\sin\varphi - \dfrac{1}{\varphi}\cos\varphi}, \quad k = f'\left(\frac{\pi}{2}\right) = \frac{-\dfrac{2}{\pi}}{-1} = \frac{2}{\pi}$$

$t: \; y - 2 = \dfrac{2}{\pi}(x - 0) \Rightarrow 2x - \pi y + 2\pi = 0$

$n: \; y - 2 = -\dfrac{\pi}{2}(x - 0) \Rightarrow \pi x + 2y - 4 = 0$

## Příklad 17.9

Určete rovnici tečny a normály ke křivce $\rho = 2\varphi$ v bodě, který odpovídá úhlu $\varphi = \dfrac{\pi}{2}$.

Řeš.: Převod na param. rovnice

$x = 2\varphi\cos\varphi$

$y = 2\varphi\sin\varphi$

Bod dotyku: $x_0 = \pi \cdot \cos\dfrac{\pi}{2} = 0, \; y_0 = \pi \cdot \sin\dfrac{\pi}{2} = \pi, \; A = [0, 2\pi]$

$$f' = \frac{2\sin\varphi + 2\varphi\cos\varphi}{2\cos\varphi - 2\varphi\sin\varphi}, \quad k_t = f'\left(\frac{\pi}{2}\right) = \frac{2}{-2\cdot\frac{\pi}{2}} = -\frac{2}{\pi}, \quad k_n = \frac{\pi}{2}$$

$t: \; y - \pi = -\dfrac{2}{\pi}(x - 0) \Rightarrow 2x + \pi y - \pi^2 = 0$

$n: \; y - \pi = \dfrac{\pi}{2}(x - 0) \Rightarrow \pi x - 2y + 2\pi = 0$