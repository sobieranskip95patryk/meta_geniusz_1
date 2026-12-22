#!/usr/bin/env python3
"""Generator SPACE MIRROR 003.

Jedyne źródło danych: dane/przestrzenie.json.
Generuje mapę przestrzeni w index.html (między znacznikami SPACE-MIRROR)
oraz podstrony przestrzenie/*.html według wspólnego szablonu.
SWINGERS INTELLIGENCE™ zachowuje własną podstronę swingers-intelligence.html.
Błędny rejestr blokuje generowanie (waliduj.py).
Użycie: python3 narzedzia/generuj.py
"""
import html
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from waliduj import ROOT, wczytaj, waliduj

START = "<!-- SPACE-MIRROR:START"
END = "<!-- SPACE-MIRROR:END -->"


def esc(s):
    return html.escape(str(s), quote=True)


def klasa_statusu(status):
    if status.startswith("aktywna"):
        return "st-active"
    if status.startswith("historia"):
        return "st-history"
    return "st-archive"


def generuj_mape(dane):
    linie = []
    linie.append('  <div class="branch-filters" role="tablist" aria-label="Gałęzie ekosystemu">')
    linie.append('    <button class="branch-btn active" data-branch="all">Wszystkie</button>')
    for g in dane["galezie"]:
        linie.append(f'    <button class="branch-btn" data-branch="{g["id"]}">{esc(g["etykieta_filtra"])}</button>')
    linie.append("  </div>")
    linie.append("")
    for g in dane["galezie"]:
        linie.append(f'  <div class="branch-head" data-branch-head="{g["id"]}"><h3>{g["id"]} · {esc(g["nazwa"])}</h3><p>{esc(g["opis"])}</p></div>')
        linie.append('  <div class="spaces">')
        for p in dane["przestrzenie"]:
            if p["galaz"] != g["id"]:
                continue
            tag = f' <span class="tag">{esc(p["tag"])}</span>' if p.get("tag") else ""
            klasa = "space space-flagship" if p.get("wyroznienie") else "space"
            linie.append(
                f'    <article class="{klasa}" data-branch="{p["galaz"]}" data-space-id="{p["id"]}">'
                f'<h4>{esc(p["nazwa"])}{tag}</h4><p>{esc(p["opis_karty"])}</p>'
                f'<span class="st {klasa_statusu(p["status"])}">{esc(p["status"])}</span>'
                f'<p><a href="{esc(p["podstrona"])}">Zobacz odwzorowanie →</a></p></article>'
            )
        linie.append("  </div>")
        linie.append("")
    linie.append(
        '  <p class="status-note">Mapa według architektury MG-UNIFIED-ARCH-004 (grudzień 2026), '
        f'SPACE MIRROR {esc(dane["wersja"])}: {len(dane["przestrzenie"])} przestrzeni, centralny rejestr '
        'dane/przestrzenie.json, każda karta prowadzi do odwzorowania. Statusy mówią prawdę:\n'
        '  aktywna znaczy używana, historia i archiwum znaczą zachowane, nie udawane. Odświeżanie przestrzeni\n'
        '  odbywa się według decyzji właściciela i ekonomii tokenów.</p>'
    )
    return "\n".join(linie) + "\n"


def link_powiazania(cel):
    pod = cel["podstrona"]
    href = pod[len("przestrzenie/"):] if pod.startswith("przestrzenie/") else "../" + pod
    return f'<a href="{esc(href)}">{esc(cel["nazwa"])}</a>'


def generuj_podstrone(dane, p):
    galezie = {g["id"]: g for g in dane["galezie"]}
    by_id = {x["id"]: x for x in dane["przestrzenie"]}
    g = galezie[p["galaz"]]
    powiazania = "".join(link_powiazania(by_id[i]) for i in p["powiazania"])
    baner = (f'<p class="eyebrow">★ WYRÓŻNIENIE: {esc(p["wyroznienie"]).upper()}</p>'
             if p.get("wyroznienie") else "")
    return f"""<!doctype html><html lang="pl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(p['nazwa'])} | META-GENIUSZ™ SPACE MIRROR</title><meta name="description" content="{esc(p['przeznaczenie'])}">
<link rel="stylesheet" href="../style.css"><style>:root{{--accent:{p['akcent']}}}
.mirror{{max-width:900px;margin:auto;padding:48px 20px 70px}}.mirror .eyebrow{{color:var(--accent);letter-spacing:.18em;font-size:12px;font-weight:800}}
.mirror h1{{font-size:clamp(34px,7vw,64px);line-height:1.05;margin:14px 0}}.mirror .lead{{font-size:19px;opacity:.88}}
.meta-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:12px;margin:28px 0}}
.meta-grid div,.panel{{border:1px solid color-mix(in srgb,var(--accent) 45%,transparent);border-radius:14px;padding:16px;background:rgba(255,255,255,.03)}}
.meta-grid span{{display:block;font-size:11px;letter-spacing:.14em;opacity:.65}}.panel{{margin:14px 0}}.panel h2{{margin-top:0;color:var(--accent)}}
.rel a{{display:inline-block;margin:4px 6px 4px 0;padding:8px 12px;border:1px solid var(--accent);border-radius:999px}}
.back{{color:var(--accent);font-weight:800}}</style></head><body><main class="mirror" data-space-id="{p['id']}">
<a class="back" href="../index.html#przestrzenie">← Mapa przestrzeni</a>
{baner}<p class="eyebrow">SPACE MIRROR {esc(dane['wersja'])} · GAŁĄŹ {p['galaz']} · {esc(g['nazwa'])}</p><h1>{esc(p['nazwa'])}</h1><p class="lead">{esc(p['przeznaczenie'])}</p>
<div class="meta-grid"><div><span>IDENTYFIKATOR</span>{p['id']} · {p['kod']}</div><div><span>RODZIC</span>{p['galaz']} · {esc(g['nazwa'])}</div>
<div><span>STATUS</span>{esc(p['status'])}</div><div><span>WERSJA / AKTUALIZACJA</span>{esc(p['wersja'])} · {esc(p['aktualizacja'])}</div></div>
<section class="panel"><h2>Co działa naprawdę</h2><p>{esc(p['funkcje_rzeczywiste'])}</p></section>
<section class="panel"><h2>Koncepcja / kierunek</h2><p>{esc(p['koncepcje'])}</p><p><em>To kierunek rozwoju, nie deklaracja gotowej funkcji.</em></p></section>
<section class="panel"><h2>Miejsce w ekosystemie</h2><p>Jedna odpowiedzialność, jeden rodzic w piramidzie MG-UNIFIED-ARCH-004.
Fenrir pozostaje warstwą przekrojową ewaluacji nad całą piramidą. Ta podstrona jest publicznym odwzorowaniem:
pokazuje przeznaczenie i status, nie prywatne wnętrze przestrzeni. Źródło danych: dane/przestrzenie.json,
generowane automatycznie przez narzedzia/generuj.py.</p></section>
<section class="panel rel"><h2>Powiązania</h2>{powiazania}</section>
</main></body></html>
"""


def main():
    dane = wczytaj()
    bledy = waliduj(dane)
    if bledy:
        print("REJESTR BŁĘDNY — generowanie zablokowane, nic nie zapisano:")
        for b in bledy:
            print(" -", b)
        return 1

    index = ROOT / "index.html"
    tekst = index.read_text(encoding="utf-8")
    if START not in tekst or END not in tekst:
        print("Brak znaczników SPACE-MIRROR w index.html — nic nie zapisano.")
        return 1
    przed, reszta = tekst.split(START, 1)
    _, po = reszta.split(END, 1)
    znacznik_start = START + reszta.split("-->", 1)[0] + "-->"
    nowy = przed + znacznik_start + "\n" + generuj_mape(dane) + "  " + END + po
    index.write_text(nowy, encoding="utf-8")

    wygenerowane = 0
    for p in dane["przestrzenie"]:
        if not p["podstrona"].startswith("przestrzenie/"):
            continue  # własna podstrona, np. SWINGERS INTELLIGENCE™
        (ROOT / p["podstrona"]).write_text(generuj_podstrone(dane, p), encoding="utf-8")
        wygenerowane += 1
    print(f"Wygenerowano mapę ({len(dane['przestrzenie'])} kart) i {wygenerowane} podstron "
          f"z dane/przestrzenie.json (SPACE MIRROR {dane['wersja']}).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
