---
zdroj: 1M_Prednaska_17_KrivkyParametrickyPolarne_Vasik.pdf
strana: 2
druh: teorie
obtiznost: 0
tema: Krivky Parametricky Polarne
---
## Věta 17.1.

Je-li $\varphi$ prostá funkce, pak křivka $x=\varphi(t)$, $y=\psi(t)$, $t\in\langle\alpha\beta\rangle$ [překlep v originálu?] je grafem [chybí v originálu] funkce $y=f(x)$. $\varphi$ prostá $\Rightarrow$ existuje inverzní $\varphi^{-1}$ $\Rightarrow$ z rovnice $x=\varphi(t)$ lze spočítat $t=\varphi^{-1}(x)$, dosadíme $y=\psi[\varphi^{-1}(x)]$, neboli $f(x)=\psi[\varphi^{-1}(x)]$.

## Poznámka 17.3.

Postup z důkazu předchozí věty se nazývá eliminace (vyloučení) parametru. Rozhodněte, pro které hodnoty parametru $t$ představuje daná křivka spojitou funkci. Najděte rovnici $y=f(x)$ této funkce eliminací parametru.

$$x=\ln t$$
$$y=\frac{t^2+1}{2t},\ t\in(0,\infty)$$

$\varphi(t)=\ln t$ je prostá, $t=e^x$, $y=\frac{e^{2x}+1}{2e^{y}}$ $\forall t$ [překlep v originálu?]

$$x=e^t+t$$
$$y=2\ln(t^2+1)+\sin t,\ t\in\mathbb{R}$$

$\varphi'=e^t+1>0\ \forall t\in\mathbb{R} \Rightarrow \varphi$ je rostoucí $\Rightarrow \varphi$ je prostá. Tedy daná rovnice představuje $\forall t$ funkci. Nedovedeme however vyloučit parametr $t$ a spočítat $t$ jako funkci $x$.

To nesouvisí s tím, že rovnici $e^t+t=x$ nelze řešit analogicky.

(D.ú.):
$$x=4\cos t$$
$$y=3\sin t,\ t\in\langle 0,\pi\rangle$$

$$y=3\sqrt{\frac{16-x^2}{16}},\ x\in\langle -4,4\rangle \ldots \text{horní polovina elipsy}$$

## Věta 17.2. (O derivaci funkce dané parametry).

Nechť $\varphi'(t)\neq 0$. Pak

$$f'(x)=\frac{\psi'(t)}{\varphi'(t)},\quad f''(x)=\frac{d}{dt}(f')\cdot\frac{1}{\varphi'(t)},\quad f'''(x)=\frac{d}{dt}(f'')\cdot\frac{1}{\varphi'(t)},\ \ldots,\ f^{(n)}(x)=\frac{d}{dt}\left(f^{(n-1)}\right)\cdot\frac{1}{\varphi'(t)}$$

## Příklad 17.4.

Vypočtěte derivace funkce zadané parametricky.

(1) $x=e^{2t}$, $y=e^{3t}$

$$f'=\frac{3e^{3t}}{2e^{2t}}=\frac{3}{2}e^{t},\quad f''=\frac{3}{2}e^{t}\cdot\frac{1}{2e^{2t}}=\frac{3}{4}e^{-t},\quad f'''=-\frac{3}{4}e^{-t}\cdot\frac{1}{2e^{2t}}=-\frac{3}{8}e^{-3t}$$

(2) $x=a(t+1)$, $y=at^3$

$$f'=\frac{3at^2}{a}=3t^2,\quad f''=6t\cdot\frac{1}{a}=\frac{6}{a}t,\quad f'''=\frac{6}{a^2},\quad f^{(4)}=0,\ \ldots$$

(1) $x=a\sin t$, $y=a\cos t$

$$f'=-\tan t,\quad f''=-\frac{1}{\cos^2 t}\cdot\frac{1}{a\cos t}=-\frac{1}{a\cos^3 t}$$
[překlep v originálu? – číslo příkladu (3) je v originálu uvedeno jako (1)]

## Příklad 17.5.

Napište rovnici tečny a normály ke křivce zadané parametricky rovnicemi:

$$x=t^2-4t+4$$
$$y=t^2-3t+2$$

v bodě $A=[1,0]$.

Řeš.: $y-y_0=h(x-x_0)$, $[x_0,y_0]=[1,0]$, $f'=\frac{2t-3}{2t-4}$. Musíme určit parametr $t$:

$$t^2-4t+4=1 \Rightarrow t^2-4t+3=0 \text{ má řešení } 1,3$$
$$t^2-3t+2=0 \text{ má řešení } 1,2$$

bodu $A$ odpovídá parametr $t=1$.