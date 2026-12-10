---
zdroj: 1M_Prednaska_18_NeurcityIntegral_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Neurcity Integral
---
## Příklad 18.3.

(1) $\int \sqrt[5]{2x\sqrt[3]{x^2}}\,\mathrm{d}x = \sqrt[5]{2}\int x^{\frac{1}{5}}\cdot x^{\frac{2}{15}}\,\mathrm{d}x = \sqrt[5]{2}\int x^{\frac{5}{15}}\,\mathrm{d}x = \sqrt[5]{2}\int x^{\frac{1}{3}}\,\mathrm{d}x = \sqrt[5]{2}\cdot\frac{x^{\frac{4}{3}}}{\frac{4}{3}} = \frac{3\sqrt[5]{2}}{4}\sqrt[3]{x^4}+c$

(2) $\int \frac{\left(1+\sqrt{x}\right)^3}{\sqrt[3]{x}}\,\mathrm{d}x = \int \frac{1+3\sqrt{x}+3x+\sqrt{x^3}}{\sqrt[3]{x}}\,\mathrm{d}x = \int \left(x^{-\frac{1}{3}} + 3\cdot x^{\frac{1}{6}} + 3x^{\frac{2}{3}} + x^{\frac{7}{6}}\right)\mathrm{d}x = \frac{3}{2}x^{\frac{2}{3}} + \frac{18}{7}x^{\frac{7}{6}} + \frac{9}{5}x^{\frac{5}{3}} + \frac{16}{13}x^{\frac{13}{6}} + c$ [překlep v originálu? – koeficient u posledního členu má být $\frac{6}{13}$]

$\underline{\text{PRINCIP:}}$ Rozdělit zlomek na součet integrálů (ZAPSAT SI!).

(3) $\int \tan x\,\mathrm{d}x = \int \frac{\sin x}{\cos x}\,\mathrm{d}x = -\int \frac{-\sin x}{\cos x}\,\mathrm{d}x = -\ln|\cos x| + c$

(4) $\int \frac{3x^2+6x}{x^3+3x^2+5}\,\mathrm{d}x = \ln|x^3+3x^2+5| + c$

(5) $\int \frac{2}{3x-7}\,\mathrm{d}x = 2\cdot\frac{1}{3}\int \frac{3}{3x-7}\,\mathrm{d}x = \frac{2}{3}\ln|3x-7| + c$

(6) $\int \frac{2}{\sqrt{2+2x^2}}\,\mathrm{d}x = \int \frac{2}{\sqrt{2\sqrt{1+x^2}}}\,\mathrm{d}x = \sqrt{2}\ln\left|x+\sqrt{1+x^2}\right| + c$ [překlep v originálu? – ve jmenovateli má být $\sqrt{2+2x^2}=\sqrt{2}\sqrt{1+x^2}$]

(7) $\int \frac{x}{x^2-3}\,\mathrm{d}x = \frac{1}{2}\int \frac{2x}{x^2-3}\,\mathrm{d}x = \frac{1}{2}\ln|x^2-3| + c$

(8) $\int \frac{\sin^2 x}{\cos^2 x}\,\mathrm{d}x = \int \frac{1-\cos^2 x}{\cos^2 x}\,\mathrm{d}x = \int \frac{1}{\cos^2 x}\,\mathrm{d}x - \int 1\,\mathrm{d}x = \tan x - x + c$

(9) $\int \frac{\mathrm{d}x}{\sin x\cos x} = \int \frac{\sin^2 x+\cos^2 x}{\sin x\cos x}\,\mathrm{d}x = \int \frac{\sin x}{\cos x}\,\mathrm{d}x + \int \frac{\cos x}{\sin x}\,\mathrm{d}x = -\ln|\cos x| + \ln|\sin x| = \ln|\tan x| + c$

(10) $\int \frac{\mathrm{d}x}{3x^2+5} = \frac{1}{3}\int \frac{\mathrm{d}x}{x^2+\frac{5}{3}} = \frac{1}{3}\cdot\frac{1}{\sqrt{\frac{5}{3}}}\arctan\frac{x}{\sqrt{\frac{5}{3}}}$

(11) $\int \frac{x^3+2x^2+3x-1}{x^3}\,\mathrm{d}x$

## Věta 18.5. (metoda per partes)

$\int u'(x)v(x)\,\mathrm{d}x = u(x)v(x) - \int u(x)v'(x)\,\mathrm{d}x$

## Důsledek 18.2.

$(u(x)v(x))' = u'(x)v(x) + u(x)v'(x)$ $\Rightarrow$ $\int u(x)v(x) = \int u'(x)v(x) + \int u(x)v'(x)\,\mathrm{d}x$

## Příklad 18.4.

(1) $\int xe^{-x}\,\mathrm{d}x = \left| \begin{array}{ll} u' = e^{-x} & u = -e^{-x} \\ v = x & v = 1 \end{array} \right| = -xe^{-x} + \int e^{-x}\,\mathrm{d}x = -xe^{-x} - e^{-x} = e^{-x}(-x-1) + c$

(2) $\int x^3\cos x\,\mathrm{d}x = \left| \begin{array}{ll} u' = \cos x & u = \sin x \\ v = x^3 & v' = 3x^2 \end{array} \right| = x^3\sin x - 3\int x^2\sin x\,\mathrm{d}x = \left| \begin{array}{ll} u' = \sin x & u = -\cos x \\ v = x^2 & v' = 2x \end{array} \right|$

$= x^3\sin x - 3\left[-x^2\cos x + 2\int x\cos x\,\mathrm{d}x\right] = \left| \begin{array}{ll} u' = \cos x & u = \sin x \\ v = x & v' = 1 \end{array} \right| = x^3\sin x + 3x^2\cos x - 6\left[x\sin x - \int\sin x\,\mathrm{d}x\right]$

$= x^3\sin x + 3x^2\cos x - 6x\sin x - 6\cos x = \underline{(x^3-6x)\sin x + (3x^2-6)\cos x + c}$