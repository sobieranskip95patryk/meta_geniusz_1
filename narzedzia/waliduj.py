#!/usr/bin/env python3
"""Walidator rejestru SPACE MIRROR: dane/przestrzenie.json.

Sprawdza unikalność ID i kodów, wymagane pola, relacje rodzic-dziecko,
gałęzie 00-05, statusy, linki podstron i powiązania.
Błędny rejestr zwraca listę błędów i blokuje generowanie.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REJESTR = ROOT / "dane" / "przestrzenie.json"

GALEZIE = {"00", "01", "02", "03", "04", "05"}
STATUSY_BAZOWE = ("aktywna", "historia", "archiwum")
POLA_GALEZI = ("id", "nazwa", "opis", "etykieta_filtra")
POLA_PRZESTRZENI = (
    "id", "kod", "nazwa", "galaz", "rodzic", "status", "wersja",
    "aktualizacja", "akcent", "przeznaczenie", "opis_karty",
    "funkcje_rzeczywiste", "koncepcje", "powiazania", "podstrona",
)
ID_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
KOD_RE = re.compile(r"^\d\d\.\d+$")
KOLOR_RE = re.compile(r"^#[0-9a-fA-F]{6}$")
DATA_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def wczytaj(sciezka=REJESTR):
    with open(sciezka, encoding="utf-8") as f:
        return json.load(f)


def waliduj(dane, root=ROOT):
    bledy = []

    def blad(msg):
        bledy.append(msg)

    for pole in ("system", "wersja", "architektura", "aktualizacja",
                 "warstwa_przekrojowa", "galezie", "przestrzenie"):
        if pole not in dane:
            blad(f"brak pola głównego: {pole}")
    if bledy:
        return bledy

    wp = dane["warstwa_przekrojowa"]
    if wp.get("id") != "fenrir":
        blad("warstwa przekrojowa musi być Fenrir")

    galezie = dane["galezie"]
    id_galezi = [g.get("id") for g in galezie]
    if set(id_galezi) != GALEZIE or len(id_galezi) != 6:
        blad(f"gałęzie muszą być dokładnie 00-05, jest: {id_galezi}")
    for g in galezie:
        for pole in POLA_GALEZI:
            if not g.get(pole):
                blad(f"gałąź {g.get('id')}: brak pola {pole}")

    przestrzenie = dane["przestrzenie"]
    if not przestrzenie:
        blad("rejestr przestrzeni jest pusty")
    idy = [p.get("id") for p in przestrzenie]
    for i in idy:
        if not i or not ID_RE.match(i):
            blad(f"niepoprawny identyfikator: {i!r}")
    duplikaty = {i for i in idy if idy.count(i) > 1}
    if duplikaty:
        blad(f"zduplikowane ID: {sorted(duplikaty)}")
    kody = [p.get("kod") for p in przestrzenie]
    if len(set(kody)) != len(kody):
        blad("zduplikowane kody przestrzeni")
    podstrony = [p.get("podstrona") for p in przestrzenie]
    if len(set(podstrony)) != len(podstrony):
        blad("zduplikowane podstrony")

    znane = set(idy)
    flagowe = [p.get("id") for p in przestrzenie if p.get("wyroznienie")]
    if len(flagowe) > 1:
        blad(f"więcej niż jedna przestrzeń flagowa: {flagowe}")
    for p in przestrzenie:
        pid = p.get("id", "?")
        for pole in POLA_PRZESTRZENI:
            if p.get(pole) in (None, "", []):
                blad(f"{pid}: brak wymaganego pola {pole}")
        if p.get("galaz") not in GALEZIE:
            blad(f"{pid}: nieznana gałąź {p.get('galaz')!r}")
        if p.get("rodzic") != p.get("galaz"):
            blad(f"{pid}: rodzic {p.get('rodzic')!r} != gałąź {p.get('galaz')!r}")
        if not KOD_RE.match(p.get("kod") or ""):
            blad(f"{pid}: niepoprawny kod {p.get('kod')!r}")
        elif not p["kod"].startswith((p.get("galaz") or "") + "."):
            blad(f"{pid}: kod {p['kod']} nie należy do gałęzi {p.get('galaz')}")
        status = p.get("status") or ""
        if not any(status == s or status.startswith(s + " ·")
                   for s in STATUSY_BAZOWE):
            blad(f"{pid}: nieznany status {status!r}")
        if not KOLOR_RE.match(p.get("akcent") or ""):
            blad(f"{pid}: niepoprawny kolor akcentu {p.get('akcent')!r}")
        if not DATA_RE.match(p.get("aktualizacja") or ""):
            blad(f"{pid}: niepoprawna data aktualizacji {p.get('aktualizacja')!r}")
        pod = p.get("podstrona") or ""
        if pod.startswith(("http://", "https://", "/", "..")) or not pod.endswith(".html"):
            blad(f"{pid}: niepoprawny link podstrony {pod!r}")
        elif pod == "swingers-intelligence.html":
            if not (root / pod).exists():
                blad(f"{pid}: brak własnej podstrony {pod}")
        elif not pod.startswith("przestrzenie/"):
            blad(f"{pid}: podstrona poza katalogiem przestrzenie/: {pod}")
        if "wyroznienie" in p and not (isinstance(p["wyroznienie"], str) and p["wyroznienie"].strip()):
            blad(f"{pid}: pole wyroznienie musi być niepustym tekstem")
        for powiazanie in p.get("powiazania") or []:
            if powiazanie not in znane:
                blad(f"{pid}: powiązanie do nieznanej przestrzeni {powiazanie!r}")
            if powiazanie == pid:
                blad(f"{pid}: powiązanie do samej siebie")
    return bledy


def main():
    dane = wczytaj()
    bledy = waliduj(dane)
    if bledy:
        print("REJESTR BŁĘDNY — generowanie zablokowane:")
        for b in bledy:
            print(" -", b)
        return 1
    print(f"Rejestr poprawny: {len(dane['przestrzenie'])} przestrzeni, "
          f"{len(dane['galezie'])} gałęzi, Fenrir warstwą przekrojową.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
