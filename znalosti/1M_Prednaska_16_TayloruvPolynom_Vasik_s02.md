---
zdroj: 1M_Prednaska_16_TayloruvPolynom_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Tayloruv Polynom
---
# B. Taylorův polynom

V předchozí kapitole jsme funkčí hodnotu v bodě $a+h$ nahrazovali pomocí přírůstku na tečně ke grafu funkce $y=f(x)$ v bodě $a$. Je zřejmé, že se tím dopouštíme určité nepřesnosti, která je ovšem vyvážena snadností výpočtu. Pokud bychom chtěli mít výpočet $f(a+h)$ přesnější, jistě by nás napadlo aproximovat graf funkce $y=f(x)$ v okolí bodu $a$ ne tečnou (tj. polynomem 1. stupně), ale polynomem vyššího stupně. To je hlavní myšlenkou aproximace funkce $f(x)$ pomocí Taylorova polynomu.

## Věta 16.1.

*(Taylorova věta).* Nechť má funkce $f(x)$ v intervalu $\langle a, a+h\rangle$ (resp. v $\langle a+h, a\rangle$ pro $h$ záporné) spojité derivace až do řádu $n$ včetně a v $(a, a+h)$ (resp. $(a+h, a)$) spojitou derivaci $(n+1)$-řádu. Pak

$$f(a+h)=f(a)+\frac{f'(a)}{1!}h+\frac{f''(a)}{2!}h^2+\dots+\frac{f^{(n)}(a)}{n!}h^n+R_{n+1},$$

kde tzv. Taylorův zbytek $\mathbb{R}_{n+1}$ lze zapsat například v Lagrangeově tvaru

$$R_{n+1}=\frac{f^{(n+1)}(a+\vartheta h)}{(n+1)!}h^{n+1},\ \text{kde}\ 0<\vartheta<1.$$

## Poznámka 16.6.

Píšeme-li přírůstek $h$ ve tvaru $h=x-a$, dostaneme často používaný tvar rovnice (16.5)

$$f(x)=f(a)+\frac{f'(a)}{1!}(x-a)+\frac{f''(a)}{2!}(x-a)^2+\dots+\frac{f(n)(a)}{n!}(x-a)^n+R_{n+1}.$$

Chceme-li danou funkci $f(x)$ nahradit v okolí bodu $a$ polynomem, použijeme tzv. Taylorův polynom.

## Definice 16.3.

Taylorovým polynomem stupně $n$ v bodě $a$ nazýváme polynom

$$T_n(x)=f(a)+\frac{f'(a)}{1!}(x-a)+\frac{f''(a)}{2!}(x-a)^2+\dots+\frac{f^{(n)}(a)}{n!}(x-a)^n.$$

## Poznámka 16.7.

Je-li $a=0$, pak se polynom (16.8) nazývá Maclaurinův polynom a má vyjádření

$$M_n(x)=f(0)+\frac{f'(0)}{1!}x+\frac{f''(0)}{2!}x^2+\dots+\frac{f^{(n)}(0)}{n!}x^n.$$

## Příklad 16.3.

Napište Maclaurinův polynom stupně $n=4$ funkce $e^x$.

*Řeš.:* Je třeba si určit funkční hodnotu v bodě 0 a první 4 derivace a jejich hodnoty v bodě 0.

$$f(0)=e^0=1$$

$$
\begin{aligned}
f'(x)&=e^x &\Rightarrow\quad f'(0)&=e^0=1,\\
f''(x)&=e^x &\Rightarrow\quad f''(0)&=e^0=1,\\
f'''(x)&=e^x &\Rightarrow\quad f'''(0)&=e^0=1,\\
f^{(4)}(x)&=e^x &\Rightarrow\quad f^{(4)}(0)&=e^0=1.
\end{aligned}
$$

Získané hodnoty dosaďme do vztahu (16.9)

$$e^x\approx M_4(x)=1+\frac{1}{1!}x+\frac{1}{2!}x^2+\frac{1}{3!}x^3+\frac{1}{4!}x^4=1+\frac{x}{1!}+\frac{x^2}{2!}+\frac{x^3}{3!}+\frac{x^4}{4!}.$$

## Příklad 16.4.

Nahraďte funkci $y=\cos x$ v okolí počátku (např. v intervalu $\langle -0{,}1;\,0{,}1\rangle$) polynomem čtvrtého stupně a odhadněte chybu.

*Řeš.:* Je třeba si určit funkční hodnotu v bodě 0, prvních 5 derivací.