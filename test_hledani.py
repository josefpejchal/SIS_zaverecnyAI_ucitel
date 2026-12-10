"""Test vyhledávání: najde se k otázce správná kapitola? Spuštění: python test_hledani.py"""
import znalosti

OTAZKY = [("co je derivace funkce v bodě", "Derivace"), ("jak derivovat složenou funkci", "Derivace"),
          ("l'Hospitalovo pravidlo", "LHospital"), ("jak se počítá determinant 3x3", "Matice"),
          ("Gaussova eliminační metoda", "Soustavy"), ("vektorový součin", "Vektorovy"),
          ("co jsou vlastní čísla matice", "Vlastni"), ("limita posloupnosti", "Posloupnosti"),
          ("kdy je funkce spojitá", "Limita"), ("metoda per partes", "Neurcity"), ("substituční metoda", "Substitucni"),
          ("parciální zlomky", ""), ("Newtonova Leibnizova formule", "Urcity"), ("nevlastní integrál", "Nevlastni"),
          ("lokální extrémy funkce", "Prubeh"), ("inflexní bod", "Prubeh"), ("Taylorův polynom", "Taylor"),
          ("diferenciál funkce", "Diferencial"), ("hodnost matice", "Soustavy"), ("arkussinus", "Funkce Goniometricke")]
h = znalosti.Hledac(znalosti.nacti())
prvni = trojice = 0
for otazka, tema in OTAZKY:
    n = h.hledej(otazka)
    if not tema:
        print(f"      {otazka}: {[k['tema'] for k in n[:3]]}")
        continue
    prvni += bool(n) and n[0]["tema"].startswith(tema)
    ok = any(k["tema"].startswith(tema) for k in n[:3])
    trojice += ok
    print("OK   " if ok else "CHYBA", f"{otazka}: {[k['tema'] for k in n[:3]]}, celkem {len(n)}")
celkem = sum(bool(t) for _, t in OTAZKY)
print(f"Správná kapitola na 1. místě: {prvni}/{celkem}, mezi prvními třemi: {trojice}/{celkem}")
