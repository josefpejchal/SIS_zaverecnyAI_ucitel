---
zdroj: 1M_Resene_Integraly_Mrazkova.pdf
strana: 1
druh: reseny
obtiznost: 2
tema: Integraly
---
1. $\lim_{x\to0}\frac{\sin^2 3x}{1+4x-e^{4x}} = \lim_{x\to0}\frac{2\sin 3x\cos 3x\cdot 3}{4-4e^{4x}} = 6\lim_{x\to0}\cos 3x \lim_{x\to0}\frac{\sin 3x}{4-4e^{4x}} = 6\lim_{x\to0}\frac{3\cos 3x}{-16e^{4x}} = 6\cdot\frac{3}{-16} = -\frac{9}{8}$

3. $\int_0^{\pi} x^2\sin x\,\mathrm{d}x = \begin{vmatrix} u'=\sin x & v=x^2 \\ u=-\cos x & v'=2x \end{vmatrix} = [-x^2\cos x]_0^{\pi}+2\int_0^{\pi} x\cos x\,\mathrm{d}x = \begin{vmatrix} u'=\cos x & v=x \\ u=\sin x & v'=1 \end{vmatrix} =$

$\pi^2+2\left([x\sin x]_0^{\pi}-\int_0^{\pi}\sin x\,\mathrm{d}x\right) = \pi^2-2[-\cos x]_0^{\pi} = \pi^2-4$

4. $\int\frac{1}{x^2-3x-10}\mathrm{d}x = \int\frac{1}{(x-5)(x+2)}\mathrm{d}x = \frac{1}{7}\int\frac{1}{x-5}\mathrm{d}x-\frac{1}{7}\int\frac{1}{x+2}\mathrm{d}x = \frac{1}{7}\ln|x-5|-\frac{1}{7}\ln|x+2|+c$

rozklad na parciální zlomky:

$$\frac{1}{(x-5)(x+2)} = \frac{A}{x-5}+\frac{B}{x+2} \quad / \cdot (x-5)(x+2)$$

$$1 = A(x+2)+B(x-5)$$

$$x=5:\ 1 = 7A \Rightarrow A=\frac{1}{7}$$

$$x=-2:\ 1 = -7B \Rightarrow B=-\frac{1}{7}$$

5. $\int\cos^3 x\sin^6 x\,\mathrm{d}x = \int\cos x(1-\sin^2 x)\sin^6 x\,\mathrm{d}x = \begin{vmatrix} t=\sin x \\ \mathrm{d}t=\cos x\mathrm{d}x \end{vmatrix} = \int(1-t^2)t^6\,\mathrm{d}t =$

$\int(t^6-t^8)\,\mathrm{d}t = \frac{t^7}{7}-\frac{t^9}{9} = \frac{\sin^7 x}{7}-\frac{\sin^9 x}{9}+c$

6. $\int_0^{\pi}\frac{1}{1+\sqrt{2x+3}}\mathrm{d}x = \begin{vmatrix} t^2=2x+3 \\ 2t\mathrm{d}t=2\mathrm{d}x \end{vmatrix} = \int_{\sqrt3}^{\sqrt{2\pi+3}}\frac{t}{1+t}\mathrm{d}t = \int_{\sqrt3}^{\sqrt{2\pi+3}}\frac{t+1-1}{t+1}\mathrm{d}t = \int_{\sqrt3}^{\sqrt{2\pi+3}}\mathrm{d}t-\int_{\sqrt3}^{\sqrt{2\pi+3}}\frac{1}{t+1}\mathrm{d}t =$

$[t]_{\sqrt3}^{\sqrt{2\pi+3}}-[\ln|t+1|]_{\sqrt3}^{\sqrt{2\pi+3}} = \sqrt{2\pi+3}-\sqrt3-\ln|1+\sqrt{2\pi+3}|+\ln|1+\sqrt3|$