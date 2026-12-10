"""Vyhledávání v převedených přednáškách (RAG). Používá BM25 upravené pro češtinu.

BM25 porovnává přesná slova, což v češtině kazí koncovky. Proto se slova zbaví diakritiky
a porovnává se jejich začátek: „limita“ i „limitu“ jsou pak totéž.
"""
import math
import re
import unicodedata
from collections import Counter
from pathlib import Path

ZNALOSTI = Path(__file__).parent / "znalosti"

# okruh příkladů -> slova, podle kterých se k němu najde teorie (propojení příkladů s přednáškami)
OKRUH_TEORIE = {
    "Determinant": "determinant matice Sarrusovo pravidlo", "Soustavy rovnic": "soustavy lineárních rovnic Gaussova eliminace",
    "Vektory": "vektorový počet skalární součin vektorový součin", "Vlastní čísla": "vlastní čísla vektory matice",
    "Definiční obor": "funkce definiční obor", "Limity": "limita spojitost funkce l'Hospitalovo pravidlo",
    "Derivace": "derivace funkce pravidla pro derivování", "Taylorův polynom": "Taylorův polynom",
    "Průběh funkce": "průběh funkce extrémy monotónnost", "Neurčitý integrál": "neurčitý integrál per partes substituční metoda",
    "Určitý integrál": "určitý integrál Newton Leibniz", "Nevlastní integrál": "nevlastní integrál"}


STOP = set("jak jaky jaka jake jsou jsem byt byl mam mas muze muzes proc kdy kde kdo nebo tedy kdyz aby ten tato tento toto "
           "pocita pocitat spocitam spocitat vypocitam vysvetli prosim chci".split())
SYNONYMA = {"arkus": "arcsin arccos arctan cyklometricke", "derivovat": "derivace", "integrovat": "integral"}


def slova(text):
    """Z každého slova udělá kratší a delší základ: krátký odpouští koncovky, delší odliší „hodnost“ od „hodnota“."""
    bez_diakritiky = unicodedata.normalize("NFKD", text.lower()).encode("ascii", "ignore").decode()
    vysledek = []
    for s in re.findall(r"[a-z0-9]+", bez_diakritiky):
        if (len(s) > 2 or s.isdigit()) and s not in STOP:
            vysledek.append(s[:5])
            if len(s) > 6:
                vysledek.append("=" + s[:7])
    return vysledek


def rozsir(dotaz):
    """Přidá k dotazu slova, která používají přednášky."""
    bez_diakritiky = unicodedata.normalize("NFKD", dotaz.lower()).encode("ascii", "ignore").decode()
    return dotaz + " " + " ".join(nahrada for zacatek, nahrada in SYNONYMA.items() if zacatek in bez_diakritiky)


def nacti(slozka=ZNALOSTI):
    """Rozdělí stránky na kousky podle definic, vět a příkladů."""
    kousky = []
    for soubor in sorted(Path(slozka).glob("*.md")):
        _, hlavicka, text = soubor.read_text(encoding="utf-8").split("---\n", 2)
        text = re.sub(r"(?m)^\$\$[ \t]+(?=\[)", "$$\n\n", text)      # text hned za koncem vzorce rozbíjí sazbu
        meta = dict(radek.split(": ", 1) for radek in hlavicka.strip().splitlines())
        for cast in re.split(r"(?m)^(?=## )", text):
            if cast.strip() and not re.fullmatch(r"#+ .*", cast.strip()):      # holý nadpis přeskočit
                nadpis = re.match(r"## (.+)", cast)
                kousky.append({**meta, "nadpis": nadpis[1] if nadpis else "", "text": cast.strip()})
    return kousky


# řešené a hlavně neřešené sbírky mají při výkladu menší váhu než přednášky
VAHA_DRUHU = {"teorie": 1.0, "reseny": 0.7, "neresene": 0.4}


class Hledac:
    def __init__(self, kousky):
        self.kousky = kousky
        # téma je v indexu dvakrát, aby mělo větší váhu
        self.cetnosti = [Counter(slova(k["tema"] + " " + k["tema"] + " " + k["text"])) for k in kousky]
        self.delky = [sum(c.values()) for c in self.cetnosti]
        self.prumer = sum(self.delky) / len(kousky) if kousky else 1
        self.vyskyty = Counter(s for c in self.cetnosti for s in c)

    def hledej(self, dotaz, k=6, okruh=None):
        """Vrátí k nejlepších kousků. Vybraný okruh se přidá k dotazu s malou vahou."""
        vahy = Counter()
        for s in slova(rozsir(dotaz)):
            vahy[s] += 1
        for s in slova(OKRUH_TEORIE.get(okruh, "")):
            vahy[s] += 0.3
        vysledky = []
        for i, cetnost in enumerate(self.cetnosti):
            skore = 0
            for s, vaha in vahy.items():
                if cetnost[s]:
                    idf = math.log(1 + (len(self.kousky) - self.vyskyty[s] + 0.5) / (self.vyskyty[s] + 0.5))
                    skore += vaha * idf * cetnost[s] * 2.5 / (cetnost[s] + 1.5 * (0.25 + 0.75 * self.delky[i] / self.prumer))
            if skore > 0:
                vysledky.append((skore * VAHA_DRUHU.get(self.kousky[i]["druh"], 1.0), i))
        vysledky = sorted(vysledky, reverse=True)[:k]
        # slabé nálezy vynechat, nesouvisející úryvek model jen mate
        return [self.kousky[i] for skore, i in vysledky if skore >= 0.4 * vysledky[0][0]]
