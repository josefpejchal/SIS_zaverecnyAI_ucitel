"""Výpočetní nástroje pro jazykový model. Běží v odděleném procesu s časovým limitem,
aby složitý výpočet nezasekl aplikaci."""
import json
import subprocess
import sys

LIMIT_S = 15


def spocitej(operace, vyraz, bod="0", dolni="0", horni="1"):
    import sympy as sp

    import jadro as j
    x, f = j.x, j.precti_vyraz(vyraz)
    cti = lambda t: sp.oo if t.strip() in ("oo", "+oo") else -sp.oo if t.strip() == "-oo" else j.precti_vyraz(t)
    if operace == "zjednodus":
        v = sp.simplify(f)
    elif operace == "derivace":
        v = sp.diff(f, x)
    elif operace == "limita":
        kam = cti(bod)
        if kam.is_finite:
            zleva, zprava = sp.limit(f, x, kam, "-"), sp.limit(f, x, kam, "+")
            if zleva != zprava:
                return f"Oboustranná limita neexistuje: zleva {zleva}, zprava {zprava}."
        v = sp.limit(f, x, kam)
    elif operace == "neurcity_integral":
        v = sp.integrate(f, x)
        if v.has(sp.Integral) or not j.stejne(sp.diff(v, x), f):
            return "CHYBA: integrál se nepodařilo spočítat a ověřit."
        # SymPy píše ln(x), ve výuce se používá ln|x|
        v = v.replace(sp.log, lambda a: sp.log(a if a.is_positive else sp.Abs(a)))
    elif operace == "urcity_integral":
        v = sp.integrate(f, (x, cti(dolni), cti(horni)))
        if v.has(sp.Integral):
            return "CHYBA: integrál se nepodařilo spočítat."
    elif operace == "koreny":
        v = sp.solveset(f, x, sp.S.Reals)
    else:
        return f"CHYBA: neznámá operace {operace}"
    return f"{v}   (LaTeX: {sp.latex(v, ln_notation=True)})"


def spocitej_bezpecne(**parametry) -> str:
    """Spustí výpočet v samostatném procesu. Chybu vrátí jako text, aby na ni model mohl reagovat."""
    try:
        beh = subprocess.run([sys.executable, "-X", "utf8", __file__], input=json.dumps(parametry), encoding="utf-8",
                             capture_output=True, timeout=LIMIT_S)
    except subprocess.TimeoutExpired:
        return "CHYBA: výpočet trval příliš dlouho."
    return beh.stdout.strip() or "CHYBA: výpočet selhal."


if __name__ == "__main__":
    try:
        print(spocitej(**json.loads(sys.stdin.read())))
    except Exception as chyba:
        print(f"CHYBA: {chyba}")
