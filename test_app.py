"""Test rozhraní bez API klíče a s napodobeninou Claude (nic se neposílá ven). Spuštění: python test_app.py"""
import json
import os
import threading
from http.server import BaseHTTPRequestHandler, HTTPServer

os.environ.pop("ANTHROPIC_API_KEY", None)
from streamlit.testing.v1 import AppTest

import tutor

tutor.TAJNE = tutor.Path("neexistuje")      # test nesmí použít skutečný klíč


def tlacitko(at, text):
    return next(b for b in at.button if b.label == text)


# 1) bez klíče: oba režimy a všechny okruhy
at = AppTest.from_file("app.py", default_timeout=60)
at.secrets["HESLO"] = "tajne"
at.run()
assert len(at.text_input) == 1 and not at.radio, "bez hesla nesmí být nic vidět"
at.text_input[0].set_value("spatne").run()
assert at.error and not at.radio
at.text_input[0].set_value("tajne").run()
assert not at.exception, at.exception
at.chat_input[0].set_value("Co je derivace?").run()
assert not at.exception and at.warning
at.radio(key="rezim").set_value("Zkoušející").run()
for okruh in at.selectbox(key="okruh").options:
    at.selectbox(key="okruh").set_value(okruh).run()
    assert not at.exception, (okruh, at.exception)
    p = at.session_state["priklad"]
    assert tlacitko(at, "Ukázat výsledek").disabled and tlacitko(at, "Poradit od AI").disabled
    for _ in range(2):
        at.text_input(key=f"o{at.session_state['cislo']}").set_value("12345")
        tlacitko(at, "Zkontrolovat").click().run()
        assert at.error and not at.exception, okruh
    tlacitko(at, "Nápověda").click().run()
    assert at.info and at.session_state["priklad"] is p
    tlacitko(at, "Ukázat výsledek").click().run()
    assert any("Výsledek" in m.value for m in at.markdown) and not at.exception
print("bez klíče OK")

# 2) napodobenina Claude: nejdřív zavolá nástroj, pak odpoví
pozadavky = []


class Server(BaseHTTPRequestHandler):
    def do_POST(self):
        telo = json.loads(self.rfile.read(int(self.headers["content-length"])))
        pozadavky.append(telo)
        volat = telo.get("tools") and len(telo["messages"]) % 2 == 1 and "tool_result" not in json.dumps(telo)
        obsah = ([{"type": "tool_use", "id": "t1", "name": "vypocet", "input": {"operace": "derivace", "vyraz": "x^3"}}] if volat
                 else [{"type": "text", "text": "Hotovo $3x^2$"}])
        data = json.dumps({"id": "m", "type": "message", "role": "assistant", "model": telo["model"], "content": obsah,
                           "stop_reason": "tool_use" if volat else "end_turn", "stop_sequence": None,
                           "usage": {"input_tokens": 1, "output_tokens": 1}}).encode()
        self.send_response(200)
        self.send_header("content-type", "application/json")
        self.send_header("content-length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, *a):
        pass


server = HTTPServer(("127.0.0.1", 0), Server)
threading.Thread(target=server.serve_forever, daemon=True).start()
os.environ["ANTHROPIC_BASE_URL"] = f"http://127.0.0.1:{server.server_port}"
at = AppTest.from_file("app.py", default_timeout=60)
at.secrets["ANTHROPIC_API_KEY"] = "test"
at.run()
at.chat_input[0].set_value("Derivuj x^3").run()
assert not at.exception, at.exception
assert "Hotovo" in at.session_state["historie"][-1]["content"], at.session_state["historie"]
assert "3*x**2" in json.dumps(pozadavky[1]["messages"]), "výsledek nástroje se nevrátil modelu"
at.chat_input[0].set_value("A dál?").run()
assert len(at.session_state["historie"]) == 4 and not at.exception
at.radio(key="rezim").set_value("Zkoušející").run()
tlacitko(at, "Poradit od AI").click().run()
assert not at.exception and at.session_state["komentar"] == "Hotovo $3x^2$"
assert at.session_state["dotazu"] == 3
at.radio(key="rezim").set_value("Učitel").run()
assert len(at.session_state["historie"]) == 4, "přepnutí režimu nesmí smazat rozhovor"

# tlačítka mezi režimy: rozepsaná odpověď i příklad přežijí, Učitel dostane jen téma
tlacitko(at, "Procvičit okruh Determinant").click().run()
p = at.session_state["priklad"]
at.text_input(key=f"o{at.session_state['cislo']}").set_value("123")
tlacitko(at, "Zkontrolovat").click().run()
assert any("Tvůj zápis čtu jako" in m.value for m in at.markdown)
tlacitko(at, "Vysvětlit teorii s Učitelem").click().run()
assert not at.exception and at.radio(key="rezim").value == "Učitel" and len(at.session_state["historie"]) == 6
assert p.zadani not in json.dumps(pozadavky[-1], ensure_ascii=False)
tlacitko(at, "Procvičit okruh Determinant").click().run()
assert at.session_state["priklad"] is p and at.text_input(key=f"o{at.session_state['cislo']}").value == "123"

# fotky: zmenšení, odstranění metadat, vadný soubor
import base64
import io

from PIL import Image

obr = Image.new("RGB", (4000, 3000), "white")
exif = Image.Exif()
exif[0x0110] = "TajnyTelefon"
exif[0x0112] = 6
buf = io.BytesIO()
obr.save(buf, "JPEG", exif=exif)
blok = tutor.blok_fotky(buf.getvalue())
vysledek = Image.open(io.BytesIO(base64.b64decode(blok["source"]["data"])))
assert max(vysledek.size) == 1568 and vysledek.height > vysledek.width and not vysledek.getexif()
try:
    tutor.blok_fotky(b"tohle neni obrazek")
    raise SystemExit("vadná fotka prošla")
except tutor.ChybaFotky:
    pass
print("s napodobeninou Claude OK")
