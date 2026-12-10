---
zdroj: 1M_Prednaska_13_LHospitalovoPravidlo_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: LHospitalovo Pravidlo
---
## Poznámka 13.3.

L'Hospitalovým pravidlem odvodíme i známé limity

$$\lim_{x\to 0}\frac{\sin x}{x}=1, \qquad \lim_{x\to 0}\frac{e^x-1}{x}=1.$$

## Poznámka 13.4.

Někdy L'Hospitalovo pravidlo nevede k cíli, i když limita existuje.

$$\lim_{x\to\infty}\frac{x-\sin x}{x+\cos x}=\left[\frac{\infty}{\infty}\right]=\lim_{x\to\infty}\frac{1-\cos x}{1-\sin x}$$

...tato limita neexistuje, L'Hospitalovo pravidlo nevede k cíli.

Ale

$$\lim_{x\to\infty}\frac{x-\sin x}{x+\cos x}=\lim_{x\to\infty}\frac{1-\frac{\sin x}{x}}{1+\frac{\cos x}{x}}=1$$

## Příklad 13.3. (Těžký příklad)

$$\lim_{x\to 0+}\frac{\sin^3 x}{e^{-\frac{1}{4}}}\qquad\left[\infty\right] \quad [překlep v originálu?]$$

## Příklad 13.4.

$$\lim_{x\to 0+} x\ln x=\left[0\cdot\infty\right]=\lim_{x\to 0+}\frac{\ln x}{x^{-1}}=\left[\frac{\infty}{\infty}\right]=\lim_{x\to 0+}\frac{\frac{1}{x}}{(-1)x^{-2}}=\lim_{x\to 0+}\frac{-x^2}{x}=\underline{0}$$

## Příklad 13.5.

$$\lim_{x\to\infty}(e^x-x)=(\infty-\infty)\lim_{x\to\infty}e^x\left(1-\frac{x}{e^x}\right)$$

$$\lim_{x\to\infty}\frac{x}{e^x}=\left[\frac{\infty}{\infty}\right]=\lim_{x\to\infty}\frac{1}{e^x}=0$$

Tedy

$$L=\lim_{x\to\infty}e^x(1-0)=\underline{\underline{\infty}}$$

## Příklad 13.6.

$$\lim_{x\to 1}(1-x)\tan\frac{\pi x}{2}=\left[0\cdot\infty\right]=\lim_{x\to 1}\frac{1-x}{\operatorname{cotg}\frac{\pi x}{2}}=\left[\frac{0}{0}\right]=\lim_{x\to 1}\frac{-1}{-\frac{1}{\sin^2\frac{\pi x}{2}}\cdot\frac{\pi}{2}}=\underline{\frac{2}{\pi}}$$