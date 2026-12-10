"""Webové rozhraní. Spuštění: python -m streamlit run app.py"""
import datetime
import hmac

import streamlit as st
import sympy as sp

import jadro
import tutor
import znalosti

DOTAZU_NA_RELACI = 20
DOTAZU_ZA_DEN = 200          # dohromady za všechny uživatele, chrání majitele klíče před útratou

st.set_page_config(page_title="Tutor Matematiky 1", page_icon="∫")


def tajne(nazev):
    try:
        return st.secrets.get(nazev)
    except FileNotFoundError:
        return None


@st.cache_resource
def hledac():
    return znalosti.Hledac(znalosti.nacti())


@st.cache_resource
def pocitadlo():
    return {"den": None, "pocet": 0}


def povol_dotaz():
    """Hlídá limity jen u sdíleného klíče. Vlastní klíč si platí student sám."""
    if vlastni_klic:
        return True
    p, dnes = pocitadlo(), datetime.date.today()
    if p["den"] != dnes:
        p.update(den=dnes, pocet=0)
    if st.session_state.get("dotazu", 0) >= DOTAZU_NA_RELACI or p["pocet"] >= DOTAZU_ZA_DEN:
        st.warning("Limit dotazů na AI je vyčerpaný. Příklady a jejich kontrola fungují dál.")
        return False
    p["pocet"] += 1
    st.session_state.dotazu = st.session_state.get("dotazu", 0) + 1
    return True


# ---------------------------------------------------------------- přístup a nastavení
heslo = tajne("HESLO")
if heslo and not st.session_state.get("prihlasen"):
    st.title("Tutor Matematiky 1")
    zadane = st.text_input("Heslo pro studenty", type="password")
    if zadane and hmac.compare_digest(zadane.encode(), str(heslo).encode()):
        st.session_state.prihlasen = True
        st.rerun()
    elif zadane:
        st.error("Špatné heslo.")
    st.stop()

with st.sidebar:
    rezim = st.radio("Režim", ["Učitel", "Zkoušející"], key="rezim")
    okruh = st.selectbox("Okruh", list(jadro.GENERATORY), key="okruh")
    obtiznost = st.radio("Obtížnost", [1, 2], format_func={1: "lehčí", 2: "těžší"}.get, horizontal=True)
    vlastni_klic = st.text_input("Vlastní Claude API klíč (nepovinné)", type="password",
                                 help="Použije se jen v této relaci a nikam se neukládá.")
    with st.expander("Jak aplikaci ovládat"):
        st.markdown("""
**Učitel** vysvětluje teorii podle přednášek. **Zkoušející** dává příklady a kontroluje je výpočtem v SymPy.

| Co | Jak napsat |
|---|---|
| mocnina | `x^2` |
| násobení | `x*sin(x)` |
| zlomek | `(x+1)/(x-2)` |
| odmocnina | `sqrt(x)` |
| logaritmus | `ln(x)`, `ln\\|x\\|` |
| exponenciála | `e^(2x)` |
| tangens | `tg(x)`, `arctg(x)` |
| konstanty | `pi`, `e` |
| více čísel | `1; -2; 3` |
| interval | `<-2; 3)` |
""")
klient = tutor.vytvor_klienta(vlastni_klic or tajne("ANTHROPIC_API_KEY"))


def prepni(novy_rezim, dotaz=None):
    """Volá se z tlačítek. Případný dotaz se po přepnutí rovnou pošle Učiteli."""
    st.session_state.rezim = novy_rezim
    st.session_state.predem = dotaz


# ---------------------------------------------------------------- Učitel
def rezim_ucitel():
    st.title("Učitel")
    historie = st.session_state.setdefault("historie", [])
    for zprava in historie:
        st.chat_message(zprava["role"]).markdown(zprava["content"])
    vstup = st.chat_input("Na co se chceš zeptat? Můžeš přiložit fotku.", max_chars=1500, accept_file=True,
                          file_type=["jpg", "jpeg", "png"])
    dotaz = st.session_state.pop("predem", None) or (vstup.text if vstup else None)
    fotka = vstup.files[0].getvalue() if vstup and vstup.files else None
    if fotka and not dotaz:
        dotaz = "Vysvětli mi, co je na fotce."
    if not dotaz:
        if historie:
            st.button(f"Procvičit okruh {okruh}", on_click=prepni, args=("Zkoušející",))
        if not historie:
            st.info(f"Zeptej se na teorii, třeba z okruhu {okruh}. Procvičovat můžeš v režimu Zkoušející.")
        return
    with st.chat_message("user"):
        st.markdown(dotaz)
        if fotka:
            st.caption("📷 přiložená fotka")
    kousky = hledac().hledej(dotaz, okruh=okruh)
    with st.chat_message("assistant"):
        if klient is None:
            st.warning("Bez API klíče neumím vysvětlovat, ukážu aspoň nalezené části přednášek.")
            for k in kousky[:3]:
                st.markdown(k["text"])
                st.caption(f"{k['zdroj']}, str. {k['strana']}")
            if not kousky:
                st.write("V přednáškách jsem nic nenašel.")
            return
        if not povol_dotaz():
            return
        with st.spinner("Přemýšlím a ověřuji výpočty…"):
            try:
                odpoved = tutor.ucitel(klient, historie, dotaz, kousky, fotka)
            except tutor.ChybaFotky as chyba:
                st.error(str(chyba))
                return
        if kousky:
            odpoved += "\n\n*Zdroje: " + "; ".join(dict.fromkeys(f"{k['zdroj']} str. {k['strana']}" for k in kousky)) + "*"
        st.markdown(odpoved)
    historie += [{"role": "user", "content": dotaz + (" [přiložena fotka]" if fotka else "")},
                 {"role": "assistant", "content": odpoved}]
    st.button(f"Procvičit okruh {okruh}", on_click=prepni, args=("Zkoušející",))


# ---------------------------------------------------------------- Zkoušející
def vysledek_latex(p):
    v = p.vysledek
    if p.typ == "interval":
        return rf"{chr(92) + 'langle' if v[2] else '('} {v[0]};\ {v[1]} {chr(92) + 'rangle' if v[3] else ')'}"
    if isinstance(v, list):
        return r";\ ".join(sp.latex(s) for s in v)
    return sp.latex(v, ln_notation=True) + (" + C" if p.typ == "primitivni" else "")


def rezim_zkousejici():
    st.title("Zkoušející")
    s = st.session_state
    if st.button("Nový příklad", type="primary") or "priklad" not in s or s.nastaveni != (okruh, obtiznost):
        s.priklad, s.nastaveni = jadro.novy_priklad(okruh, obtiznost), (okruh, obtiznost)
        s.napoved, s.pokusu, s.verdikt, s.komentar, s.vzdano = 0, 0, None, None, False
        s.odpoved, s.postup, s.poznamka = "", "", None
        s.cislo = s.get("cislo", 0) + 1          # nové klíče polí = prázdná odpověď
    p = s.priklad
    st.markdown(p.zadani)

    with st.expander("📷 Nahrát fotku řešení"):
        fotka = st.file_uploader("Fotka ručně psaného postupu", type=["jpg", "jpeg", "png"], key=f"f{s.cislo}")
        st.caption("Fotka se pošle službě Claude k přepisu. Nefoť nic osobního.")
        if st.button("Přepsat do polí", disabled=klient is None or fotka is None) and povol_dotaz():
            try:
                with st.spinner("Čtu rukopis…"):
                    prepis = tutor.prepis_fotku(klient, p, fotka.getvalue())
                s.odpoved, s.postup = prepis["odpoved"][:200], chr(10).join(prepis["postup"])[:2000]
                s.poznamka, s.verdikt, s.komentar = prepis["poznamka"], None, None
                s.cislo += 1
                st.rerun()
            except tutor.ChybaFotky as chyba:
                st.error(str(chyba))
    if s.poznamka is not None:
        st.info("Přepis z fotky zkontroluj a oprav, pak dej Zkontrolovat. " + s.poznamka)
    # při návratu z režimu Učitel se rozepsaná odpověď obnoví
    s.setdefault(f"o{s.cislo}", s.odpoved)
    s.setdefault(f"p{s.cislo}", s.postup)

    with st.form(f"odpoved{s.cislo}"):
        odpoved = st.text_input(f"Odpověď ({p.format})", key=f"o{s.cislo}", max_chars=200)
        postup = st.text_area("Postup (nepovinné), každá úprava na nový řádek", key=f"p{s.cislo}", max_chars=2000,
                              help="Řádek má mít stejnou hodnotu jako výsledek, např. 2x*sin(x)+x^2*cos(x).")
        odeslano = st.form_submit_button("Zkontrolovat")
    s.odpoved, s.postup = odpoved, postup
    if odeslano and odpoved.strip():
        s.poznamka = None
        spravne, zprava = jadro.zkontroluj(p, odpoved)
        if postup.strip():
            zprava += " Postup: " + jadro.zkontroluj_postup(p, postup.splitlines()[:15])[1]
        s.verdikt, s.komentar, s.pokusu = (spravne, zprava), None, s.pokusu + 1
        s.precteno = jadro.nahled(p, odpoved)
    if s.verdikt:
        if s.get("precteno"):
            st.markdown(f"Tvůj zápis čtu jako $\\displaystyle {s.precteno}$")
        (st.success if s.verdikt[0] else st.error)(s.verdikt[1])

    for i, napoveda in enumerate(p.napovedy[:s.napoved], 1):
        st.info(f"Nápověda {i}: {napoveda}")
    a, b, c = st.columns(3)
    if a.button("Nápověda", disabled=s.napoved >= len(p.napovedy)):
        s.napoved += 1
        st.rerun()
    if b.button("Poradit od AI", disabled=klient is None or bool(s.verdikt and s.verdikt[0])) and povol_dotaz():
        with st.spinner("Čtu tvůj postup…"):
            s.komentar = tutor.zkousejici(klient, p, odpoved, postup, s.verdikt[1] if s.verdikt else "zatím nekontrolováno")
    # řešení se odemkne až po dvou pokusech nebo po správné odpovědi
    if c.button("Ukázat výsledek", disabled=s.pokusu < 2 and not (s.verdikt and s.verdikt[0])):
        s.vzdano = True
    if s.komentar:
        st.markdown(s.komentar)
    if s.vzdano:
        st.markdown(f"Výsledek: ${vysledek_latex(p)}$")
    # Učiteli se posílá jen téma, ne zadání, aby příklad nevyřešil za studenta
    st.button("Vysvětlit teorii s Učitelem", on_click=prepni, disabled=klient is None, args=(
        "Učitel", f"Vysvětli mi, jak se řeší příklady na téma {p.okruh} ({p.teorie}), a ukaž to na jednom vlastním příkladu."))
    with st.expander("Teorie k příkladu"):
        kousky = hledac().hledej(p.teorie, k=3, okruh=p.okruh)
        for k in kousky:
            st.markdown(k["text"])
            st.caption(f"{k['zdroj']}, str. {k['strana']}")
        if not kousky:
            st.write("Znalostní báze zatím není převedená.")


if rezim == "Učitel":
    rezim_ucitel()
else:
    rezim_zkousejici()
