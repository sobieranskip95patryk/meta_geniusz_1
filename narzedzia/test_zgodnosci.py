#!/usr/bin/env python3
"""Test zgodności SPACE MIRROR: wygenerowana mapa i podstrony
muszą odpowiadać rejestrowi dane/przestrzenie.json
(liczba kart, ID, gałęzie, statusy, linki, treści podstron)."""
import html
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from waliduj import ROOT, wczytaj, waliduj


def main():
    dane = wczytaj()
    bledy = waliduj(dane)
    if bledy:
        print("TEST NIEUDANY — rejestr błędny:")
        for b in bledy:
            print(" -", b)
        return 1

    index = (ROOT / "index.html").read_text(encoding="utf-8")
    karty = re.findall(
        r'<article class="space[^"]*" data-branch="(\d\d)" data-space-id="([^"]+)">'
        r'<h4>(.*?)</h4><p>(.*?)</p><span class="st [^"]*">([^<]*)</span>'
        r'<p><a href="([^"]*)">', index)
    if len(karty) != len(dane["przestrzenie"]):
        bledy.append(f"liczba kart {len(karty)} != liczba przestrzeni {len(dane['przestrzenie'])}")
    by_id = {p["id"]: p for p in dane["przestrzenie"]}
    widziane = set()
    for galaz, pid, tytul, opis, status, href in karty:
        p = by_id.get(pid)
        if p is None:
            bledy.append(f"karta o nieznanym ID: {pid}")
            continue
        widziane.add(pid)
        if galaz != p["galaz"]:
            bledy.append(f"{pid}: gałąź karty {galaz} != {p['galaz']}")
        if html.unescape(status) != p["status"]:
            bledy.append(f"{pid}: status karty {status!r} != {p['status']!r}")
        if href != p["podstrona"]:
            bledy.append(f"{pid}: link karty {href} != {p['podstrona']}")
        if html.unescape(opis) != p["opis_karty"]:
            bledy.append(f"{pid}: opis karty niezgodny z rejestrem")
        if p["nazwa"] not in html.unescape(re.sub(r"<[^>]+>", "", tytul)):
            bledy.append(f"{pid}: nazwa karty niezgodna z rejestrem")
        if not (ROOT / href).exists():
            bledy.append(f"{pid}: brak pliku podstrony {href}")
    brakujace = set(by_id) - widziane
    if brakujace:
        bledy.append(f"przestrzenie bez karty na mapie: {sorted(brakujace)}")

    for p in dane["przestrzenie"]:
        if not p["podstrona"].startswith("przestrzenie/"):
            continue
        tekst = (ROOT / p["podstrona"]).read_text(encoding="utf-8")
        for fragment, nazwa in ((p["nazwa"], "nazwa"), (p["status"], "status"),
                                (p["przeznaczenie"], "przeznaczenie"),
                                (p["funkcje_rzeczywiste"], "funkcje_rzeczywiste")):
            if html.escape(fragment) not in tekst:
                bledy.append(f"{p['id']}: podstrona nie zawiera pola {nazwa} z rejestru")
        if f'data-space-id="{p["id"]}"' not in tekst:
            bledy.append(f"{p['id']}: podstrona bez data-space-id")
        if p.get("wyroznienie") and html.escape(p["wyroznienie"]).upper() not in tekst:
            bledy.append(f"{p['id']}: podstrona bez wyróżnienia z rejestru")
    for p in dane["przestrzenie"]:
        if p.get("wyroznienie") and f'data-space-id="{p["id"]}"' in index \
                and "space-flagship" not in index:
            bledy.append(f"{p['id']}: karta flagowej przestrzeni bez klasy space-flagship")

    if bledy:
        print("TEST ZGODNOŚCI NIEUDANY:")
        for b in bledy:
            print(" -", b)
        return 1
    print(f"Test zgodności OK: {len(karty)} kart, ID, gałęzie, statusy, linki "
          f"i podstrony zgodne z dane/przestrzenie.json.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
