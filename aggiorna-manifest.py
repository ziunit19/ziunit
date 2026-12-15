#!/usr/bin/env python3
# Aggiorna i manifest.json delle cartelle foto/video.
# Quando aggiungi file nuovi in img/gli-mc, img/archivio-copertine,
# video/musicali o video/carne, lancia questo script e riposta il sito:
#   python3 aggiorna-manifest.py
# (se il tuo server mostra il listing delle cartelle non serve nemmeno:
#  il sito trova i file da solo)
import json, os

BASE = os.path.dirname(os.path.abspath(__file__))
CARTELLE = ["img/gli-mc", "img/archivio-copertine", "video/musicali", "video/carne"]

for d in CARTELLE:
    p = os.path.join(BASE, d)
    os.makedirs(p, exist_ok=True)
    fs = sorted(
        f for f in os.listdir(p)
        if os.path.isfile(os.path.join(p, f)) and f != "manifest.json" and not f.startswith(".")
    )
    with open(os.path.join(p, "manifest.json"), "w") as fh:
        json.dump(fs, fh, indent=1)
    print(d, "->", len(fs), "file")
print("Fatto: manifest aggiornati.")
