"""Vérifie data.json avant de générer le guide.

Usage : python3 check.py   (build.py le lance tout seul en l'important)
Sort avec un code d'erreur et la liste des problèmes si quelque chose cloche.
"""
import json, os, sys

# Types autorisés et leur couleur (variable CSS). build.py utilise cette même liste.
TYPES = {"À voir": "--voir", "Restaurant": "--resto", "Café / boulangerie": "--cafe",
         "Pub / bar": "--pub", "Close / ruelle": "--close", "Librairie": "--libr",
         "Shopping": "--shop", "Hôtel": "--hotel", "Fermé": "--ferme"}

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    zones = json.load(open(os.path.join(HERE, "data.json"), encoding="utf-8"))
except Exception as ex:
    sys.exit(f"data.json illisible : {ex}")

# Règle : on ne supprime jamais de lieu. lieux.txt liste tous les noms qui doivent rester.
# Quand tu ajoutes ou renommes un lieu, ajoute son nom dans lieux.txt.
attendus = [l.strip() for l in open(os.path.join(HERE, "lieux.txt"), encoding="utf-8") if l.strip()]

errs = []
ids, noms = set(), set()
for z in zones:
    for k in ("id", "title", "lead", "places"):
        if not z.get(k):
            errs.append(f"Quartier {z.get('id', '?')} : champ « {k} » manquant")
    if z.get("id") in ids:
        errs.append(f"Quartier en double : {z['id']}")
    ids.add(z.get("id"))
    for p in z.get("places", []):
        nom = p.get("n") or "?"
        noms.add(nom)
        for k, label in (("n", "nom"), ("c", "type"), ("a", "adresse"), ("m", "lien Maps"), ("t", "catégorie")):
            if not p.get(k):
                errs.append(f"{nom} : {label} manquant")
        if p.get("c") and p["c"] not in TYPES:
            errs.append(f"{nom} : type inconnu « {p['c']} » (à ajouter dans TYPES de check.py)")
        if p.get("m") and not p["m"].startswith("https://www.google.com/maps/"):
            errs.append(f"{nom} : le lien Maps ne pointe pas vers Google Maps")
        r = p.get("r")
        if r is not None and not (isinstance(r, (int, float)) and 0 <= r <= 5):
            errs.append(f"{nom} : note Google invalide ({r})")

for n in attendus:
    if n not in noms:
        errs.append(f"Lieu disparu : « {n} » (supprimé ou renommé ?)")

if errs:
    print("Problèmes dans data.json :")
    for e in errs:
        print(" -", e)
    sys.exit("Rien n'a été généré." if __name__ != "__main__" else 1)
print(f"data.json OK : {len(noms)} lieux dans {len(zones)} quartiers.")
