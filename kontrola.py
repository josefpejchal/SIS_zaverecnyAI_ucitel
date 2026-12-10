"""Automatická kontrola převedených stránek: nespárované $, prázdné přepisy, neobvyklé příkazy LaTeXu.

    python kontrola.py
"""
import re
from collections import Counter, defaultdict

from prevod import ZNALOSTI

# příkazy, které KaTeX nezná, a čím je nahradit
NEPODPOROVANE = {r"\cotan": r"\operatorname{cotg}", r"\arccotan": r"\operatorname{arccotg}", r"\cotg": r"\operatorname{cotg}",
                 r"\arccotg": r"\operatorname{arccotg}", r"\tg": r"\operatorname{tg}", r"\arctg": r"\operatorname{arctg}",
                 r"\sgn": r"\operatorname{sgn}"}


def main():
    prikazy, kde, preklepy, necitelne = Counter(), defaultdict(set), 0, 0
    soubory = sorted(ZNALOSTI.glob("*.md"))
    for soubor in soubory:
        text = soubor.read_text(encoding="utf-8").split("---\n", 2)[2]
        for prikaz in re.findall(r"\\[A-Za-z]+", text):
            prikazy[prikaz] += 1
            kde[prikaz].add(soubor.name)
        preklepy += text.count("překlep v originálu")
        necitelne += text.count("[nečitelné]")
        if len(re.findall(r"(?<!\\)\$", text)) % 2:
            print("NESPÁROVANÝ $:", soubor.name)
        if len(text.strip()) < 100:
            print("KRÁTKÝ PŘEPIS:", soubor.name, repr(text.strip()))
        if "```" in text:
            print("BLOK KÓDU:", soubor.name)
        if len(re.findall(r"\\begin\{", text)) != len(re.findall(r"\\end\{", text)):
            print("NESPÁROVANÉ begin/end:", soubor.name)
    for prikaz in NEPODPOROVANE:
        if prikazy[prikaz]:
            print(f"KaTeX nezná {prikaz} ({prikazy[prikaz]}x):", ", ".join(sorted(kde[prikaz])))
    print("Vzácné příkazy:", " ".join(sorted(p for p, n in prikazy.items() if n <= 3)))
    print(f"Stránek: {len(soubory)}, označených překlepů: {preklepy}, nečitelných míst: {necitelne}")


if __name__ == "__main__":
    main()
