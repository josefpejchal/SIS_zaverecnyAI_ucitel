---
zdroj: 1M_Prednaska_21_NevlastniIntegral_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Nevlastni Integral
---
## Poznámka 21.2

Analogicky definujeme, že singulární bod $a$ pro funkci $f$ definovanou na $(a, b\rangle$ a nevlastní integrál $\int_a^b f(x)\,\mathrm{d}x$, kde $a$ je singulárním bodem. Obecně lze uvažovat nevlastní integrál $\int_a^b f(x)\,\mathrm{d}x$, kde oba body $a$, $b$ jsou singulární body funkce $f$ a uvnitř intervalu $(a, b)$ leží konečná množina $\{x_1, \dots, x_n;\ a < x_1 < x_2 \dots < x_n < b\}$ dalších singulárních bodů této funkce.

## Poznámka 21.3

Shrnutí: (+obrázky).

I. 

$$\int_a^{\infty} f(x)\,\mathrm{d}x = \lim_{t\to\infty}\int_a^t f(x)\,\mathrm{d}x, \qquad \int_{-\infty}^a f(x)\,\mathrm{d}x = \lim_{t\to-\infty}\int_t^a f(x)\,\mathrm{d}x, \qquad \int_{-\infty}^{\infty} f(x)\,\mathrm{d}x = \int_{-\infty}^a f(x)\,\mathrm{d}x + \int_a^{\infty} f(x)\,\mathrm{d}x$$

II.

b singulární bod:
$$\int_a^b f(x)\,\mathrm{d}x = \lim_{t\to b_-}\int_a^t f(x)\,\mathrm{d}x;$$

a singulární bod:
$$\int_a^b f(x)\,\mathrm{d}x = \lim_{t\to a_+}\int_t^b f(x)\,\mathrm{d}x.$$

## Příklad 21.1

$$\int_1^{\infty} \frac{\mathrm{d}x}{x^2}$$

$$\lim_{t\to\infty}\int_1^t x^{-2}\,\mathrm{d}x = \lim_{t\to\infty}\left[\frac{x^{-1}}{-1}\right]_1^t = \lim_{t\to\infty}\left(-\frac{1}{t} + 1\right) = 1.$$

Tedy $\int_1^{\infty} \frac{1}{x^2}\,\mathrm{d}x = \underline{1}$, konverguje.

## Příklad 21.2

$$\int_{-\infty}^{\infty} \frac{1}{1+x^2}\,\mathrm{d}x$$

$$\int_0^{\infty} \frac{1}{1 + x^2}\,\mathrm{d}x = \lim_{t\to\infty}\int_0^t \frac{1}{1 + x^2}\,\mathrm{d}x = \lim_{t\to\infty}\left[\arctan x\right]_0^t = \lim_{t\to\infty}\arctan t = \frac{\pi}{2}$$

$$\int_{-\infty}^0 \frac{1}{1 + x^2}\,\mathrm{d}x = +\frac{\pi}{2} \qquad \text{analogicky}$$

$$\int_{-\infty}^{\infty} \frac{1}{1+x^2}\,\mathrm{d}x = \frac{\pi}{2} + \frac{\pi}{2} = \underline{\pi}$$

## Příklad 21.3

$$\int_0^{\infty} \sin x\,\mathrm{d}x$$

derivujte [chybí v originálu]

## Příklad 21.4

$$\int_{-1}^{1} \ln |x|\,\mathrm{d}x$$