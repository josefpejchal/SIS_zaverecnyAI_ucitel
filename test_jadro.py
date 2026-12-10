"""Test jádra, spuštění: python test_jadro.py"""
import random
import time

import sympy as sp

import jadro as j

random.seed(1)


def jako_student(p, v):
    """Zapíše výsledek tak, jak by ho zadal student."""
    if p.typ == "interval":
        return f"{'<' if v[2] else '('}{v[0]}; {v[1]}{'>' if v[3] else ')'}"
    if isinstance(v, list):
        return "; ".join(map(str, v))
    return str(v).replace("**", "^").replace("log", "ln").replace("E", "e").replace("atan", "arctg")


# 1) každý generátor: ověření, správná odpověď projde, typické chyby se poznají
chyb = 0
for okruh, generator in j.GENERATORY.items():
    for obtiznost in (1, 2):
        zacatek, zamitnuto = time.time(), 0
        for _ in range(40):
            zamitnuto += not j.over_priklad(generator(obtiznost))
            p = j.novy_priklad(okruh, obtiznost)
            ok, zprava = j.zkontroluj(p, jako_student(p, p.vysledek))
            if not ok:
                chyb += 1
                print("SPRÁVNÁ ODMÍTNUTA:", p.zadani, "|", jako_student(p, p.vysledek), "|", zprava)
            for popis, chybny in p.chyby:
                spravne = j._shoda(p, chybny, p.vysledek) if p.typ != "primitivni" else False
                ok, zprava = j.zkontroluj(p, jako_student(p, chybny))
                if ok and not spravne:
                    chyb += 1
                    print("CHYBNÁ PŘIJATA:", p.zadani, "|", chybny)
        print(f"{okruh:20} {obtiznost}  neověřených: {zamitnuto}/40  {time.time() - zacatek:.1f} s")

# 2) zápis studenta a bezpečnost vstupu
for text in ["2x", "x(x+1)", "3,5*x", "2sin(x)cos(x)", "x^2*e^x", "-x^-2", "sqrt(x)/2", "ln|x-5|/7", "|x|"]:
    print("čtu", text, "->", j.precti_vyraz(text))
for text in ["__import__('os')", "x.diff", "9^9^9^9", "9^999999", "(9^9)^(9^9)", "2^(10*10*10*10)", "1/0", "open(x)", "", "x+",
             "exp(exp(exp(99)))", "sin(exp(exp(99)))", "((99999^50)^50)^50", "9"*150, "lambda", "(((x"]:
    zacatek = time.time()
    try:
        print("!!! PROŠLO", text, "->", str(j.precti_vyraz(text))[:60])
    except j.ChybaZapisu as e:
        print("odmítnuto", repr(text), "-", e)
    if time.time() - zacatek > 2:
        chyb += 1
        print("!!! POMALÉ", text)

for text in ["sin(exp(exp(10x)))", "sin(exp(exp(exp(x))))", "x^x^x^x^x^x", "cos(exp(exp(x^40)))"]:
    for okruh in ("Derivace", "Neurčitý integrál", "Limity"):
        p, zacatek = j.novy_priklad(okruh, 2), time.time()
        assert not j.zkontroluj(p, text)[0]
        j.zkontroluj_postup(p, [text])
        assert time.time() - zacatek < 3, f"pomalé: {okruh} {text}"

# 3) kontrola postupu
x = j.x
p = j.Priklad("Derivace", 2, "", sp.diff(x**2 * sp.sin(x), x), "vyraz", "", [], "", {"f": x**2 * sp.sin(x)})
assert j.zkontroluj_postup(p, ["2x*sin(x)+x^2*cos(x)", "x*(2sin(x)+x*cos(x))"])[0] is None
assert j.zkontroluj_postup(p, ["2x*sin(x)+x^2*cos(x)", "x*(2sin(x)-x*cos(x))"])[0] == 2
p = j.Priklad("Limity", 2, "", sp.Rational(3, 2), "limita", "", [], "", {"f": sp.sin(3*x)/(2*x), "bod": sp.Integer(0)})
assert j.zkontroluj_postup(p, ["3cos(3x)/2", "3/2"])[0] is None
assert j.zkontroluj_postup(p, ["cos(3x)/2", "1/2"])[0] == 1
print("CHYB:", chyb)
