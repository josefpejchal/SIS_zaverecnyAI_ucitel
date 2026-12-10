# AI tutor Matematiky 1

Výukový chatbot pro Matematiku 1 na FSI VUT v Brně. Režim **Učitel** vysvětluje teorii podle přednášek, režim
**Zkoušející** generuje příklady a kontroluje odpověď i postup. Všechny výsledky počítá a ověřuje SymPy, jazykový
model (Claude) slouží jen k výkladu, nápovědám a přepisu fotek.

Podrobný popis je v dokumentaci `Dokumentace_AI_tutor.docx`.

## Spuštění

Potřeba je jen Python 3.10 nebo novější. Ve složce `aplikace`:

```
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Aplikace se otevře na `http://localhost:8501`.

- **Bez API klíče** funguje celý režim Zkoušející (příklady, kontrola, nápovědy, teorie z přednášek).
- **S klíčem Claude API** navíc funguje výklad Učitele, nápověda od AI a přepis fotek. Klíč zadejte v levém panelu
  aplikace, nebo zkopírujte `.streamlit/secrets.example.toml` jako `.streamlit/secrets.toml` a vyplňte ho.
  `HESLO` v tomto souboru zapne přihlášení heslem.

## Ovládání

V levém panelu zvolte režim, okruh a obtížnost. Zápis odpovědí:

| Co | Zápis | Co | Zápis |
|---|---|---|---|
| mocnina | `x^2` | logaritmus | `ln(x)`, `ln\|x\|` |
| násobení | `x*sin(x)`, `2x` | exponenciála | `e^(2x)` |
| zlomek | `(x+1)/(x-2)` | goniometrické | `sin(x)`, `tg(x)`, `arctg(x)` |
| odmocnina | `sqrt(x)` | konstanty | `pi`, `e` |
| více čísel | `1; -2; 3` | interval | `<-2; 3)` |

## Soubory

| Soubor | Obsah |
|---|---|
| `app.py` | webové rozhraní (Streamlit) |
| `jadro.py` | generování, ověření a kontrola příkladů (SymPy) |
| `tutor.py` | napojení na Claude: Učitel, nápovědy, přepis fotek |
| `nastroje.py` | výpočetní nástroj pro jazykový model, běží v odděleném procesu |
| `znalosti.py` | vyhledávání v přednáškách (BM25 pro češtinu) |
| `znalosti/` | 122 převedených stran přednášek a příkladů (Markdown + LaTeX) |
| `prevod.py` | převod PDF do Markdownu s LaTeXem (už proběhl, ke spuštění aplikace není potřeba) |
| `kontrola.py` | kontrola převedených stran |
| `test_jadro.py`, `test_app.py`, `test_hledani.py` | automatické testy (`python test_jadro.py` atd.) |

## Použité knihovny

streamlit, anthropic, sympy, mpmath, numpy, pillow, toml, pymupdf (jen pro `prevod.py`). Přesné verze jsou
v `requirements.txt`.
