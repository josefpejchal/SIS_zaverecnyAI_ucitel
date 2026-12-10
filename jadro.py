"""Matematické jádro: generování příkladů, jejich ověření a kontrola odpovědí studenta.

Vše počítá SymPy / NumPy / mpmath, jazykový model se tu nepoužívá.
"""
import random
import re
from dataclasses import dataclass, field

import mpmath
import numpy as np
import sympy as sp
from sympy.parsing.sympy_parser import (
    convert_xor, implicit_multiplication, parse_expr, standard_transformations)

x = sp.Symbol("x", real=True)


@dataclass
class Priklad:
    okruh: str
    obtiznost: int            # 1 = lehký, 2 = těžší
    zadani: str               # text s LaTeXem
    vysledek: object          # výraz, seznam výrazů nebo interval (a, b, zleva uzavřený, zprava uzavřený)
    typ: str                  # vyraz | primitivni | limita | seznam | mnozina | interval
    format: str               # jak má student odpověď zapsat
    napovedy: list
    teorie: str               # téma přednášky, ke kterému příklad patří
    data: dict = field(default_factory=dict)
    chyby: list = field(default_factory=list)   # [(popis typické chyby, chybný výsledek)]


# ---------------------------------------------------------------- čtení odpovědi studenta
FUNKCE = {"sin": sp.sin, "cos": sp.cos, "tg": sp.tan, "tan": sp.tan, "cotg": sp.cot, "cot": sp.cot,
          "arcsin": sp.asin, "arccos": sp.acos, "arctg": sp.atan, "arctan": sp.atan,
          "ln": sp.log, "log": sp.log, "exp": sp.exp, "sqrt": sp.sqrt, "abs": sp.Abs}
KONSTANTY = {"x": x, "e": sp.E, "pi": sp.pi}


class ChybaZapisu(ValueError):
    """Odpověď se nepodařilo přečíst."""


def vycisli(vyraz, bod=None, mist=30):
    """Vyčíslí výraz odspodu. Jakmile je mezivýsledek obří nebo nedefinovaný, vrátí None a nepočítá dál,
    takže ani sin(exp(exp(99))) aplikaci nezasekne."""
    if vyraz == x:
        return sp.Float(str(bod), mist) if not isinstance(bod, sp.Basic) else sp.N(bod, mist)
    if vyraz.is_Rational:
        return vyraz if abs(vyraz) < 10 ** 40 else None
    if not vyraz.args:
        return sp.N(vyraz, mist)
    casti = [vycisli(cast, bod, mist) for cast in vyraz.args]
    if any(cast is None for cast in casti):
        return None
    hodnota = sp.N(vyraz.func(*casti), mist)
    return hodnota if hodnota.is_finite and abs(hodnota) < 10 ** 40 else None


def precti_vyraz(text: str, upravit=True):
    """Převede zápis studenta na výraz. parse_expr používá eval, proto se vstup nejdřív přísně filtruje."""
    s = text.strip().lower().replace("π", "pi").replace("−", "-").replace("·", "*")
    s = re.sub(r"(?<=\d),(?=\d)", ".", s)                  # desetinná čárka
    s = re.sub(r"\|([^|]+)\|", r"(abs(\1))", s)            # ln|x| -> ln(abs(x))
    if not s or len(s) > 200:
        raise ChybaZapisu("Odpověď je prázdná nebo příliš dlouhá.")
    if not re.fullmatch(r"[0-9a-z+\-*/^().\s]+", s) or re.search(r"\.(?!\d)|(?<!\d)\.", s):
        raise ChybaZapisu("Nepovolený znak. Použij např. 3*x^2, sin(x), ln(x), sqrt(x).")
    for jmeno in re.findall(r"[a-z]+", s):
        if jmeno not in FUNKCE and jmeno not in KONSTANTY:
            raise ChybaZapisu(f"Neznám „{jmeno}“. Mezi činitele piš *, např. x*sin(x).")
    transformace = standard_transformations + (convert_xor, implicit_multiplication)
    slovnik = {**FUNKCE, **KONSTANTY}
    try:
        hruby = parse_expr(s, local_dict=slovnik, transformations=transformace, evaluate=False)
        # ochrana proti obřím číslům typu 9^9^9 nebo exp(exp(99))
        for uzel in sp.postorder_traversal(hruby):
            if not uzel.free_symbols and vycisli(uzel) is None:
                raise ChybaZapisu("Příliš velké číslo nebo nedefinovaný výraz.")
        vyraz = parse_expr(s, local_dict=slovnik, transformations=transformace) if upravit else hruby
    except ChybaZapisu:
        raise
    except Exception:
        raise ChybaZapisu("Zápisu nerozumím, zkontroluj závorky a operátory.") from None
    if not isinstance(vyraz, sp.Expr) or vyraz.has(sp.zoo, sp.nan, sp.oo):
        raise ChybaZapisu("Výraz není definovaný (např. dělení nulou).")
    return vyraz


def nahled(p, text: str):
    """Zápis studenta vysázený v LaTeXu tak, jak ho program přečetl. Když ho nepřečte, vrátí None."""
    latex = lambda t: sp.latex(precti_vyraz(t, upravit=False), ln_notation=True)
    try:
        if p.typ == "interval":
            m = re.fullmatch(r"\s*([<(\[⟨])(.+);(.+)([>)\]⟩])\s*", text)
            leva, prava = ("(" if m[1] == "(" else "\\langle "), (")" if m[4] == ")" else "\\rangle")
            return f"{leva}{latex(m[2])};\\ {latex(m[3])}{prava}"
        if p.typ in ("seznam", "mnozina"):
            return ";\\ ".join(latex(cast) for cast in text.strip().strip("[]{}").split(";"))
        return latex(re.sub(r"\+\s*[cC]\s*$", "", text))
    except (ChybaZapisu, TypeError):
        return None


def precti_seznam(text: str):
    return [precti_vyraz(cast) for cast in text.strip().strip("[]{}").split(";")]


def precti_interval(text: str):
    m = re.fullmatch(r"\s*([<(\[⟨])(.+);(.+)([>)\]⟩])\s*", text)
    if not m:
        raise ChybaZapisu("Interval zapiš např. <-2; 3> nebo (-2; 3).")
    return precti_vyraz(m[2]), precti_vyraz(m[3]), m[1] != "(", m[4] != ")"


# ---------------------------------------------------------------- porovnávání
BODY = [mpmath.mpf(b) for b in ("0.137", "0.731", "1.283", "2.417", "3.619", "-0.413", "-1.871", "-3.137")]


def _hodnota(vyraz, bod):
    try:
        h = vycisli(vyraz, bod)
        return None if h is None else mpmath.mpc(*(sp.N(cast, 30)._mpf_ if cast.is_Float else int(cast) for cast in h.as_real_imag()))
    except (TypeError, ValueError, ZeroDivisionError):
        return None


def stejne(a, b) -> bool:
    """Rovnost výrazů: porovnání v bodech, kde je referenční výraz b reálný."""
    a, b = sp.sympify(a), sp.sympify(b)
    if a == b:
        return True
    porovnano = 0
    for bod in BODY:
        hb = _hodnota(b, bod)
        if hb is None or abs(hb.imag) > 1e-12:
            continue
        ha = _hodnota(a, bod)
        if ha is None or abs(ha - hb) > 1e-9 * (1 + abs(hb)):
            return False
        porovnano += 1
    return porovnano >= 2


def _blizko_bodu(vyraz, bod):
    """Číselná hodnota výrazu těsně u bodu limity."""
    kde = sp.Integer(10) ** 8 if bod == sp.oo else bod + sp.Rational(1, 10 ** 8)
    return vycisli(vyraz, sp.N(kde, 60), 60)


# ---------------------------------------------------------------- generátory příkladů
def _nenul(a, b):
    return random.choice([i for i in range(a, b + 1) if i != 0])


def determinant(obtiznost):
    n = 2 if obtiznost == 1 else 3
    A = sp.Matrix(n, n, lambda i, j: random.randint(-5, 5))
    d = A.det()
    chyby = [("chyba ve znaménku", -d)] if d else []
    if n == 2:
        chyby.append(("součiny na diagonálách se odečítají, ne sčítají", A[0, 0] * A[1, 1] + A[0, 1] * A[1, 0]))
    return Priklad("Determinant", obtiznost, f"Vypočtěte determinant matice $A = {sp.latex(A)}$.", d, "vyraz", "číslo",
                   ["Pro matici 2×2 platí $ad - bc$." if n == 2 else "Použij Sarrusovo pravidlo nebo rozvoj podle řádku.",
                    "Pozor na znaménka u záporných prvků."], "Matice a determinanty", {"A": A}, chyby)


def soustava(obtiznost):
    n = 2 if obtiznost == 1 else 3
    nezname = sp.symbols("x y z")[:n]
    while True:
        A = sp.Matrix(n, n, lambda i, j: random.randint(-4, 4))
        if A.det() != 0 and all(any(A.row(i)) for i in range(n)):
            break
    reseni = [sp.Integer(random.randint(-4, 4)) for _ in range(n)]
    b = A * sp.Matrix(reseni)
    rovnice = r" \\ ".join(sp.latex(sp.Add(*[A[i, j] * nezname[j] for j in range(n)])) + f" &= {b[i]}" for i in range(n))
    return Priklad("Soustavy rovnic", obtiznost, rf"Řešte soustavu $\begin{{aligned}} {rovnice} \end{{aligned}}$", reseni,
                   "seznam", "; ".join(map(str, nezname)) + " v tomto pořadí, např. " + "; ".join("123"[:n]),
                   ["Převeď soustavu na rozšířenou matici.", "Gaussovou eliminací ji uprav na schodovitý tvar.",
                    "Dosaď výsledek zpět do všech rovnic."], "Soustavy lineárních rovnic", {"A": A, "b": b},
                   [("chyba ve znaménku všech složek", [-r for r in reseni])] if any(reseni) else [])


def vektory(obtiznost):
    while True:
        u, v = (sp.Matrix([random.randint(-4, 4) for _ in range(3)]) for _ in range(2))
        w = u.cross(v)
        if any(w):
            break
    if obtiznost == 1:
        return Priklad("Vektory", 1, f"Vypočtěte skalární součin $u\\cdot v$, $u={tuple(u)}$, $v={tuple(v)}$.", u.dot(v),
                       "vyraz", "číslo", ["Vynásob odpovídající složky a výsledky sečti."], "Vektorový počet",
                       {"u": u, "v": v})
    return Priklad("Vektory", 2, f"Vypočtěte vektorový součin $u\\times v$, $u={tuple(u)}$, $v={tuple(v)}$.", list(w),
                   "seznam", "tři složky, např. 1; 2; 3",
                   ["Zapiš součin jako determinant s $i, j, k$ v prvním řádku.", "Prostřední složka má opačné znaménko.",
                    "Výsledek musí být kolmý na $u$ i $v$."], "Vektorový počet", {"u": u, "v": v},
                   [("zaměněné pořadí vektorů, součin má opačné znaménko", list(-w)),
                    ("chyba ve znaménku prostřední složky", [w[0], -w[1], w[2]])])


def definicni_obor(obtiznost):
    p = random.randint(-5, 2)
    q = p + random.randint(2, 6)
    vnitrek = sp.expand(-(x - p) * (x - q))
    odmocnina = random.choice([True, False])
    f = sp.sqrt(vnitrek) if odmocnina else sp.log(vnitrek)
    uzavreny_zprava = odmocnina
    if obtiznost == 2:                   # ještě dělení výrazem, který vyloučí pravý kraj
        f, uzavreny_zprava = f / (x - q), False
    return Priklad("Definiční obor", obtiznost, f"Určete definiční obor funkce $f(x) = {sp.latex(f, ln_notation=True)}$.",
                   (sp.Integer(p), sp.Integer(q), odmocnina, uzavreny_zprava), "interval", "interval, např. <-2; 3) ",
                   ["Pod odmocninou musí být výraz $\\geq 0$." if odmocnina else "Argument logaritmu musí být $> 0$.",
                    "Najdi kořeny kvadratického výrazu.", "Rozmysli si, jestli do oboru patří krajní body."],
                   "Funkce", {"f": f})


def limita(obtiznost):
    a, b = random.randint(2, 6), random.randint(2, 6)
    if obtiznost == 1:
        c = _nenul(-4, 4)
        f, bod = sp.expand((x - c) * (x + a)) / sp.expand((x - c) * (x + a + b)), sp.Integer(c)
        if c == -(a + b):
            return limita(obtiznost)
        napovedy = ["Po dosazení vyjde neurčitý výraz $0/0$.", f"Rozlož čitatele i jmenovatele, vytkni $(x - ({c}))$.",
                    "Zkrať a dosaď."]
        tema = "Limita a spojitost funkce"
    else:
        f, bod = random.choice([
            (sp.sin(a * x) / (b * x), sp.Integer(0)), ((sp.exp(a * x) - 1) / (b * x), sp.Integer(0)),
            ((1 - sp.cos(a * x)) / (b * x ** 2), sp.Integer(0)), (sp.log(1 + a * x) / (b * x), sp.Integer(0)),
            ((sp.sqrt(x + a ** 2) - a) / (b * x), sp.Integer(0)), ((1 + sp.Integer(min(a, 3)) / x) ** x, sp.oo),
            ((a * x ** 2 + b * x) / (b * x ** 2 + 1), sp.oo)])
        napovedy = ["Urči typ neurčitého výrazu ($0/0$ nebo $\\infty/\\infty$).",
                    "Použij l'Hospitalovo pravidlo: derivuj zvlášť čitatele a zvlášť jmenovatele."]
        if f.is_Pow and f.exp == x:
            napovedy = ["Je to neurčitý výraz typu $1^\\infty$.", "Přepiš $f^g = e^{g\\ln f}$ a počítej limitu exponentu."]
        tema = "L'Hospitalovo pravidlo"
    v = sp.limit(f, x, bod)
    return Priklad("Limity", obtiznost, f"Vypočtěte $\\lim_{{x\\to {sp.latex(bod)}}} {sp.latex(f, ln_notation=True)}$.", v, "limita", "číslo, např. 3/4",
                   napovedy, tema, {"f": f, "bod": bod},
                   [("chyba ve znaménku", -v), ("převrácený zlomek", 1 / v)] if v not in (0, 1, -1) else [])


def derivace(obtiznost):
    a, b, n = _nenul(-5, 5), _nenul(-5, 5), random.randint(2, 5)
    if obtiznost == 1:
        f = a * x ** n + b * random.choice([sp.sin(x), sp.cos(x), sp.exp(x), sp.log(x), sp.sqrt(x)])
        chyby, napovedy = [], ["Derivuj každý člen zvlášť.", "$(x^n)' = n x^{n-1}$."]
    elif random.random() < 1 / 3:
        u, v = x ** n, x ** 2 + abs(b)
        f = u / v
        chyby = [("v čitateli má být u'v - uv', máš opačné pořadí", (u * sp.diff(v, x) - sp.diff(u, x) * v) / v ** 2),
                 ("podíl se nederivuje jako podíl derivací", sp.diff(u, x) / sp.diff(v, x)),
                 ("v pravidle pro podíl má být minus", (sp.diff(u, x) * v + u * sp.diff(v, x)) / v ** 2)]
        napovedy = ["Je to podíl funkcí.", "$\\left(\\frac{u}{v}\\right)' = \\frac{u'v - uv'}{v^2}$."]
    elif random.random() < 0.5:
        vnitrni, vnejsi = a * x ** 2 + b, random.choice([sp.sin, sp.cos, sp.exp])
        f = vnejsi(vnitrni)
        chyby = [("chybí derivace vnitřní funkce", sp.diff(vnejsi(x), x).subs(x, vnitrni))]
        napovedy = ["Je to složená funkce.", "$(f(g(x)))' = f'(g(x))\\cdot g'(x)$."]
    else:
        g, h = x ** n, random.choice([sp.sin(a * x), sp.exp(a * x), sp.cos(a * x)])
        f = g * h
        chyby = [("součin se nederivuje jako součin derivací", sp.diff(g, x) * sp.diff(h, x)),
                 ("v pravidle pro součin má být plus", sp.diff(g, x) * h - g * sp.diff(h, x))]
        napovedy = ["Je to součin funkcí.", "$(uv)' = u'v + uv'$."]
    d = sp.diff(f, x)
    return Priklad("Derivace", obtiznost, f"Derivujte funkci $f(x) = {sp.latex(f, ln_notation=True)}$.", d, "vyraz", "výraz, např. 3*x^2*sin(x)",
                   napovedy, "Derivace funkce", {"f": f}, chyby + [("chyba ve znaménku celého výsledku", -d)])


def taylor(obtiznost):
    a = random.randint(1, 3)
    f = random.choice([sp.exp(a * x), sp.log(1 + a * x), sp.cos(a * x), sp.sin(a * x)])
    n = 2 if obtiznost == 1 else 3
    T = sum(sp.diff(f, x, k).subs(x, 0) * x ** k / sp.factorial(k) for k in range(n + 1))
    bez = sum(sp.diff(f, x, k).subs(x, 0) * x ** k for k in range(n + 1))
    return Priklad("Taylorův polynom", obtiznost,
                   f"Najděte Taylorův polynom stupně nejvýše {n} funkce $f(x) = {sp.latex(f, ln_notation=True)}$ v bodě $0$.",
                   T, "vyraz", "polynom, např. 1 + x - x^2/2",
                   ["Spočítej derivace v bodě 0.", "$T_n(x) = \\sum_{k=0}^n \\frac{f^{(k)}(0)}{k!}x^k$."], "Taylorův polynom",
                   {"f": f, "n": n}, [("chybí dělení faktoriálem k!", bez)] if bez != T else [])


def extremy(obtiznost):
    while True:
        p, q = sorted(random.sample(range(-4, 5), 2))
        if (p + q) % 2 == 0:
            break
    f = sp.expand(2 * x ** 3 - 3 * (p + q) * x ** 2 + 6 * p * q * x) / (2 if obtiznost == 1 else 1)
    f = sp.expand(f)
    if obtiznost == 1:
        return Priklad("Průběh funkce", 1, f"Najděte všechny stacionární body funkce $f(x) = {sp.latex(f)}$.",
                       [sp.Integer(p), sp.Integer(q)], "mnozina", "body oddělené středníkem, např. -1; 2",
                       ["Spočítej $f'(x)$.", "Vyřeš rovnici $f'(x) = 0$."], "Průběh funkce", {"f": f})
    return Priklad("Průběh funkce", 2, f"Najděte $x$-ovou souřadnici lokálního maxima a minima funkce $f(x) = {sp.latex(f)}$.",
                   [sp.Integer(p), sp.Integer(q)], "seznam", "nejdřív maximum, pak minimum, např. -1; 2",
                   ["Najdi stacionární body z $f'(x) = 0$.", "Rozhodni podle znaménka $f''$."], "Průběh funkce", {"f": f},
                   [("zaměněné maximum a minimum", [sp.Integer(q), sp.Integer(p)])])


def neurcity_integral(obtiznost):
    a, b, n = random.randint(2, 5), _nenul(-5, 5), random.randint(2, 4)
    if obtiznost == 1:
        f = a * x ** n + b * random.choice([sp.cos(x), sp.sin(x), sp.exp(x)])
        napovedy = ["Integruj každý člen zvlášť.", "$\\int x^n dx = \\frac{x^{n+1}}{n+1} + C$."]
    elif random.random() < 1 / 3:
        p, q = random.sample(range(-5, 6), 2)
        f = 1 / sp.expand((x - p) * (x - q))
        napovedy = ["Rozlož jmenovatele na součin.", "Použij rozklad na parciální zlomky $\\frac{A}{x-p} + \\frac{B}{x-q}$.",
                    "$\\int \\frac{1}{x-p}dx = \\ln|x-p| + C$."]
    elif random.random() < 1 / 4:
        f = x ** n * sp.log(x)
        napovedy = ["Použij metodu per partes.", "Derivuj logaritmus a integruj mocninu."]
    elif random.random() < 0.5:
        f = x * random.choice([sp.exp(a * x), sp.sin(a * x), sp.cos(a * x)])
        napovedy = ["Použij metodu per partes.", "Za $u$ zvol $x$, protože se derivováním zjednoduší."]
    else:
        f = 2 * x * random.choice([sp.exp(x ** 2 + b), sp.cos(x ** 2 + b), sp.sin(x ** 2 + b)])
        napovedy = ["Použij substituční metodu.", f"Zkus $t = {sp.latex(x ** 2 + b)}$."]
    F = sp.integrate(f, x)
    if f.is_rational_function(x):            # SymPy píše ln(x-p), správně je ln|x-p|
        F = F.replace(sp.log, lambda argument: sp.log(sp.Abs(argument)))
    return Priklad("Neurčitý integrál", obtiznost,
                   f"Vypočtěte $\\int {sp.latex(f, ln_notation=True)}\\,dx$.", F, "primitivni",
                   "výraz, konstantu + C můžeš připsat", napovedy, "Neurčitý integrál", {"f": f},
                   [("místo integrování jsi derivoval(a)", sp.diff(f, x))])


def urcity_integral(obtiznost):
    a, c = random.randint(1, 4), _nenul(-4, 4)
    if obtiznost == 1:
        f, dolni, horni = 3 * a * x ** 2 + c, sp.Integer(random.randint(-2, 0)), sp.Integer(random.randint(1, 3))
    else:
        f, dolni, horni = random.choice([(x * sp.sin(a * x), sp.Integer(0), sp.pi), (x * sp.exp(x), sp.Integer(0), sp.Integer(a)),
                                         (a / (1 + x ** 2), sp.Integer(0), sp.Integer(1)),
                                         (a * x * sp.log(x), sp.Integer(1), sp.E), (a / x, sp.Integer(1), sp.E)])
    F = sp.integrate(f, x)
    v = sp.simplify(F.subs(x, horni) - F.subs(x, dolni))
    return Priklad("Určitý integrál", obtiznost, f"Vypočtěte $\\int_{{{sp.latex(dolni)}}}^{{{sp.latex(horni)}}} {sp.latex(f, ln_notation=True)}\\,dx$.",
                   v, "vyraz", "číslo, např. pi/4 nebo e^2+1",
                   ["Najdi primitivní funkci $F$.", "Newtonova–Leibnizova formule: $F(b) - F(a)$."], "Určitý integrál",
                   {"f": f, "meze": (dolni, horni)},
                   [("zaměněné meze nebo chyba ve znaménku", -v),
                    ("hodnoty v mezích se odečítají, ne sčítají", F.subs(x, horni) + F.subs(x, dolni)),
                    ("zapomněl(a) jsi odečíst hodnotu v dolní mezi", F.subs(x, horni))] if v != 0 else [])


def nevlastni_integral(obtiznost):
    a, n = random.randint(1, 5), random.randint(2, 5)
    f, dolni = (a / x ** n, sp.Integer(1)) if obtiznost == 1 else (x * sp.exp(-a * x), sp.Integer(0))
    v = sp.integrate(f, (x, dolni, sp.oo))
    return Priklad("Nevlastní integrál", obtiznost, f"Vypočtěte $\\int_{{{dolni}}}^{{\\infty}} {sp.latex(f)}\\,dx$.", v, "vyraz",
                   "číslo, např. 1/2", ["Nahraď horní mez písmenem $b$ a počítej limitu pro $b\\to\\infty$.",
                                        "Najdi primitivní funkci."], "Nevlastní integrál",
                   {"f": f, "meze": (dolni, sp.oo)}, [("chyba ve znaménku", -v)])


def vlastni_cisla(obtiznost):
    l1, l2 = random.sample(range(-4, 6), 2)
    k = 0 if obtiznost == 1 else _nenul(-2, 2)
    P = sp.Matrix([[1, _nenul(-2, 2)], [k, 1]])
    if P.det() == 0:
        return vlastni_cisla(obtiznost)
    A = P * sp.diag(l1, l2) * P.inv()
    if any(not prvek.is_integer for prvek in A):
        return vlastni_cisla(obtiznost)
    return Priklad("Vlastní čísla", obtiznost, f"Najděte vlastní čísla matice $A = {sp.latex(A)}$.",
                   [sp.Integer(l1), sp.Integer(l2)], "mnozina", "čísla oddělená středníkem, např. 1; 3",
                   ["Řeš rovnici $\\det(A - \\lambda E) = 0$.", "Dostaneš kvadratickou rovnici pro $\\lambda$."],
                   "Vlastní čísla", {"A": A}, [("chyba ve znaménku obou čísel", [sp.Integer(-l1), sp.Integer(-l2)])])


GENERATORY = {"Determinant": determinant, "Soustavy rovnic": soustava, "Vektory": vektory, "Vlastní čísla": vlastni_cisla,
              "Definiční obor": definicni_obor, "Limity": limita, "Derivace": derivace, "Taylorův polynom": taylor,
              "Průběh funkce": extremy, "Neurčitý integrál": neurcity_integral, "Určitý integrál": urcity_integral,
              "Nevlastní integrál": nevlastni_integral}


# ---------------------------------------------------------------- nezávislé ověření příkladu
def over_priklad(p: Priklad) -> bool:
    """Ověří výsledek jiným postupem, než kterým vznikl."""
    d, v = p.data, p.vysledek
    if p.okruh == "Determinant":
        return abs(np.linalg.det(np.array(d["A"], dtype=float)) - float(v)) < 1e-6
    if p.okruh == "Soustavy rovnic":
        return np.allclose(np.linalg.solve(np.array(d["A"], dtype=float), np.array(d["b"], dtype=float).ravel()),
                           [float(r) for r in v])
    if p.okruh == "Vektory":
        u, w = (np.array(d[k], dtype=float).ravel() for k in "uv")
        return np.allclose(np.dot(u, w), float(v)) if p.obtiznost == 1 else np.allclose(np.cross(u, w), [float(s) for s in v])
    if p.okruh == "Vlastní čísla":
        return all((d["A"] - l * sp.eye(2)).det() == 0 for l in v) and sum(v) == d["A"].trace()
    if p.okruh == "Definiční obor":
        a, b, leva, prava = v

        def definovano(bod):
            h = d["f"].subs(x, bod)
            return bool(h.is_finite) and bool(h.is_real)
        return (definovano((a + b) / sp.Integer(2)) and definovano(a) == leva and definovano(b) == prava
                and not definovano(a - 1) and not definovano(b + 1))
    if p.okruh == "Limity":
        return abs(_blizko_bodu(d["f"], d["bod"]) - v) < 1e-5
    if p.okruh == "Derivace":
        with mpmath.workdps(30):
            f, df = sp.lambdify(x, d["f"], "mpmath"), sp.lambdify(x, v, "mpmath")
            return all(abs(mpmath.diff(f, b) - df(b)) < 1e-6 * (1 + abs(df(b))) for b in BODY[:3])
    if p.okruh == "Taylorův polynom":
        return stejne(v, sp.series(d["f"], x, 0, d["n"] + 1).removeO())
    if p.okruh == "Průběh funkce":
        prvni, druha = sp.diff(d["f"], x), sp.diff(d["f"], x, 2)
        return all(prvni.subs(x, b) == 0 for b in v) and (p.obtiznost == 1 or druha.subs(x, v[0]) < 0 < druha.subs(x, v[1]))
    if p.okruh == "Neurčitý integrál":
        return stejne(sp.diff(v, x), d["f"])
    if p.okruh in ("Určitý integrál", "Nevlastní integrál"):
        dolni, horni = (mpmath.inf if m == sp.oo else mpmath.mpf(sp.N(m, 20)) for m in d["meze"])
        return abs(mpmath.quad(sp.lambdify(x, d["f"], "mpmath"), [dolni, horni]) - mpmath.mpf(sp.N(v, 20))) < 1e-6
    return False


def novy_priklad(okruh: str, obtiznost: int = 1) -> Priklad:
    """Vygeneruje příklad a pustí ven jen takový, který prošel nezávislým ověřením."""
    for _ in range(20):
        p = GENERATORY[okruh](obtiznost)
        if over_priklad(p):
            return p
    raise RuntimeError(f"Nepodařilo se vytvořit ověřený příklad: {okruh}")


# ---------------------------------------------------------------- kontrola odpovědi
def _shoda(p: Priklad, odpoved, vzor) -> bool:
    if p.typ == "seznam":
        return len(odpoved) == len(vzor) and all(stejne(a, b) for a, b in zip(odpoved, vzor))
    if p.typ == "mnozina":
        return (len(odpoved) == len(vzor) and all(any(stejne(a, b) for a in odpoved) for b in vzor))
    return stejne(odpoved, vzor)


def zkontroluj(p: Priklad, text: str):
    """Vrátí (je_spravne, zpráva). Zpráva nikdy neobsahuje správný výsledek."""
    try:
        if p.typ == "interval":
            a, b, leva, prava = precti_interval(text)
            if not (stejne(a, p.vysledek[0]) and stejne(b, p.vysledek[1])):
                return False, "Chyba v určení definičního oboru: krajní body nesedí."
            if (leva, prava) != p.vysledek[2:]:
                return False, "Krajní body máš dobře, ale zkontroluj, jestli do definičního oboru patří."
            return True, "Správně!"
        if p.typ in ("seznam", "mnozina"):
            odpoved = precti_seznam(text)
            if len(odpoved) != len(p.vysledek):
                return False, f"Očekávám {len(p.vysledek)} hodnoty oddělené středníkem."
        else:
            konstanta = re.search(r"\+\s*[cC]\s*$", text)
            if p.typ == "primitivni" and konstanta:
                text = text[:konstanta.start()]
            odpoved = precti_vyraz(text)
    except ChybaZapisu as chyba:
        return False, f"Zápis: {chyba}"

    if p.typ == "primitivni":
        derivace_odpovedi = sp.diff(odpoved, x)
        if stejne(derivace_odpovedi, p.data["f"]):
            bez_abs = p.vysledek.has(sp.Abs) and not odpoved.has(sp.Abs)
            return True, ("Správně!" + ("" if konstanta else " Nezapomeň na integrační konstantu C.")
                          + (" Přesněji patří do logaritmu absolutní hodnota, např. ln|x-2|." if bez_abs else ""))
        if stejne(derivace_odpovedi, -p.data["f"]):
            return False, "Chyba ve znaménku."
    elif _shoda(p, odpoved, p.vysledek):
        return True, "Správně!"

    for popis, chybny in p.chyby:
        if _shoda(p, odpoved, chybny):
            return False, f"Typická chyba: {popis}."
    if p.typ in ("vyraz", "primitivni") and p.okruh in ("Derivace", "Neurčitý integrál"):
        zaklad, moje = (p.vysledek, odpoved) if p.typ == "vyraz" else (p.data["f"], sp.diff(odpoved, x))
        pomery = [_hodnota(moje, b) / _hodnota(zaklad, b) for b in BODY[:4] if _hodnota(zaklad, b) and _hodnota(moje, b)]
        if len(pomery) >= 3 and all(abs(r - pomery[0]) < 1e-9 for r in pomery):
            return False, "Tvar je dobře, ale liší se číselný koeficient."
    return False, "Výsledek není správně. Zkus si vzít nápovědu nebo zkontroluj postup po řádcích."


def zkontroluj_postup(p: Priklad, radky: list):
    """Najde první chybný řádek postupu. Každý řádek má mít stejnou hodnotu jako výsledek.

    U limit se řádky s x vyčíslují těsně u limitního bodu, u integrálů se řádek derivuje.
    """
    if p.typ not in ("vyraz", "limita", "primitivni"):
        return None, "U tohoto typu příkladu kontroluji jen konečný výsledek."
    for cislo, radek in enumerate((r for r in radky if r.strip()), 1):
        try:
            vyraz = precti_vyraz(re.sub(r"\+\s*[cC]\s*$", "", radek).strip().lstrip("="))
        except ChybaZapisu as chyba:
            return cislo, f"Řádek {cislo}: {chyba}"
        if p.typ == "limita" and vyraz.has(x):
            h = _blizko_bodu(vyraz, p.data["bod"])
            v_poradku = h is not None and bool(abs(h - p.vysledek) < 1e-5)
        elif p.typ == "primitivni":
            v_poradku = stejne(sp.diff(vyraz, x), p.data["f"])
        else:
            v_poradku = stejne(vyraz, p.vysledek)
        if not v_poradku:
            return cislo, f"První chyba je na řádku {cislo}."
    return None, "Všechny řádky jsou v pořádku."
