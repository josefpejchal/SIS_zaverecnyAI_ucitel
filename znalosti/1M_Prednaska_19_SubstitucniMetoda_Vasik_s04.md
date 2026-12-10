---
zdroj: 1M_Prednaska_19_SubstitucniMetoda_Vasik.pdf
strana: 4
druh: teorie
obtiznost: 0
tema: Substitucni Metoda
---
## Příklad 19.4.

$$\int \frac{\sqrt{x}}{1+\sqrt[4]{x^3}}\,\mathrm{d}x = \left|\begin{array}{l} x=t^4 \\ \mathrm{d}x=4t^3\,\mathrm{d}t \end{array}\right| = \int \frac{t^2}{1+t^3}\cdot 4t^3\,\mathrm{d}t = 4\int \frac{t^5}{t^3+1}\,\mathrm{d}t = \left|\, t^5 : (t^3+1) = t^2-\frac{t^2}{t^3+1} \,\right| =$$

$$= 4\int \left(t^2-\frac{t^2}{t^3+1}\right)\mathrm{d}t = 4\int \left(t^2-\frac{1}{3}\cdot\frac{3t^2}{t^3+1}\right)\mathrm{d}t = 4\cdot\frac{t^3}{3}-\frac{4}{3}\ln|t^3+1| = \frac{4}{3}\left(x^{\frac{3}{4}}-\ln|x^{\frac{3}{4}}+1|\right)+C$$

## Příklad 19.5.

$$\int \frac{1+x}{1+\sqrt{x}}\,\mathrm{d}x = \left|\begin{array}{l} x=t^2 \\ \mathrm{d}x=2t\,\mathrm{d}t \end{array}\right| = \int \frac{(1+t^2)\cdot 2t}{1+t}\,\mathrm{d}t = 2\int \frac{t^3+t}{1+t}\,\mathrm{d}t =$$

$$= 2\left[\frac{\sqrt{x^3}}{3}-\frac{x}{2}+2\sqrt{x}-2\ln\sqrt{x+1}\right]+c$$

## Příklad 19.6.

$$\int \frac{\mathrm{d}x}{x\sqrt{2x+1}} = \left|\begin{array}{l} 2x+1=t^2 \\ \mathrm{d}x=t\,\mathrm{d}t \end{array}\right| = \int \frac{t\,\mathrm{d}t}{\frac{t^2-1}{2}\cdot t} = 2\int \frac{\mathrm{d}t}{t^2-1} = \int \left(\frac{1}{t-1}-\frac{1}{t+1}\right)\mathrm{d}t = \ln\left|\frac{t-1}{t+1}\right| =$$

$$= \ln\left|\frac{\sqrt{2x+1}-1}{\sqrt{2x+1}+1}\right| + c$$

## Příklad 19.7.

$$\int x^2\sqrt[3]{1-x}\,\mathrm{d}x = \left|\begin{array}{l} 1-x=t^3, \quad x=1-t^3 \\ \mathrm{d}x=-3t^2\,\mathrm{d}t \end{array}\right| = \int (1-t^3)^2\cdot t\cdot(-3)t^2\,\mathrm{d}t =$$

$$= -\frac{3}{10}\sqrt[3]{(1-x)^{10}}+\frac{6}{7}\sqrt[3]{(1-x)^{7}}-\frac{3}{4}\sqrt[3]{(1-x)^{4}}+c$$

## Příklad 19.8.

$$\int \frac{2+\sqrt{x}}{x\left(\sqrt[4]{x}+\sqrt[6]{x}\right)}\,\mathrm{d}x = \left|\begin{array}{l} x=t^{12} \\ \mathrm{d}x=12t^{11}\,\mathrm{d}t \end{array}\right| = \int \frac{2+t^6}{t^{12}(t^3+t^2)}\cdot 12t^{11}\,\mathrm{d}t = 12\int \frac{t^6+2}{t^3(t+1)}\,\mathrm{d}t =$$

$$= \left|\, (t^6+2) \div (t^4+t^3) = t^2-t+1+\frac{2-t^3}{t^3(t+1)} \,\right| = 12\int \left(t^2-t+1+\frac{2}{t}-\frac{2}{t^2}+\frac{2}{t^3}-\frac{3}{t+1}\right)\mathrm{d}t =$$

$$= 4\sqrt[4]{x}-6\sqrt[6]{x}+12\sqrt[12]{x}+24\ln\left|\sqrt[12]{x}\right|-\frac{24}{\sqrt[12]{x}}-\frac{12}{\sqrt[6]{x}}-36\ln\left|\sqrt[12]{x}+1\right|+c$$

## Poznámka 19.4.

V některých případech primitivní funkce k elementární funkci není elementární. Přitom [elementární funkcí](https://example.invalid) rozumíme funkci, kterou lze vyjádřit pomocí základních elementárních funkcí $e^x$, $\ln x$, ..., $\sin x$, ..., $\arctan x$ aplikací $+$, $-$, $\cdot$, $\div$ a operací skládání funkcí v konečném počtu. Funkce, která není elementární se nazývá vyšší funkce. Vyššími funkcemi jsou např.:

$$\int \frac{\sin x}{x}\,\mathrm{d}x,\quad \int \sin x^2\,\mathrm{d}x,\quad \int e^{-x^2}\,\mathrm{d}x,\quad \int \frac{1}{\ln x}\,\mathrm{d}x \text{ a další.}$$

Fresnelovy integrály

- $e^{-x^2}$ [Obrázek: graf funkce $e^{-x^2}$]
- $(n+1)! = \Gamma(x)$
- Stirling: $n! \approx \left(\frac{n}{e}\right)^n \cdot \sqrt{2\pi n}$

## Poznámka 19.5. Binomické integrály

$$\int x^m(a+bx^n)^p\,\mathrm{d}x$$

(a) $p \in$ [chybí v originálu]: substituce $x=t^s$, kde $s$ je spol jmenovatel č. $m$, $n$

(b) $\frac{m+1}{n} \in$ [chybí v originálu]: substituce $a+bx^n=t^s$, kde $s$ je jmenovatel č. $p$

(c) $\frac{m+1}{n} \in$ [chybí v originálu]: substituce $ax^{-n}+b=t^s$, kde $s$ je jmenovatel č. $p$.

## Poznámka 19.6. Goniometrické substituce