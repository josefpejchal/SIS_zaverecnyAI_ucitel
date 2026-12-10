---
zdroj: 1M_Prednaska_16_TayloruvPolynom_Vasik.pdf
strana: 3
druh: teorie
obtiznost: 0
tema: Tayloruv Polynom
---
$$f(0)=\cos 0=1$$

$$
\begin{aligned}
f'(x)&=-\sin x &\Rightarrow\quad f'(0)&=-\sin 0=0,\\
f''(x)&=-\cos x &\Rightarrow\quad f''(0)&=-\cos 0=-1,\\
f'''(x)&=\sin x &\Rightarrow\quad f'''(0)&=\sin 0=0,\\
f^{(4)}(x)&=\cos x &\Rightarrow\quad f^{(4)}(0)&=\cos 0=1\\
f^{(5)}(x)&=-\sin x.
\end{aligned}
$$

Tedy

$$\cos x \approx 1-\frac{x^2}{2!}+\frac{x^4}{4!}+R_5$$

Nyní se zabývejme odhadem chyby $R_5$, kterou lze pomocí vztahu (16.6) zapsat ve tvaru

$$R_5=\frac{-\sin(\vartheta x)}{5}x^5, \text{ kde } 0<\vartheta<1.$$ [překlep v originálu? – ve jmenovateli má být $5!$]

Vzhledem k tomu, že $-1\leq \sin x\leq$, bude pro všechna $x$ z intervalu $\langle -0{,}1;\,0{,}1\rangle$ platit [překlep v originálu? – chybí horní mez, patrně $1$]

$$|R_5|\geq \frac{0{,}1^5}{5!}=\frac{1}{12000000}.$$ [překlep v originálu? – má být pravděpodobně $\leq$]