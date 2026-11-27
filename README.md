# Liste Édimbourg

Notre guide d'Édimbourg à consulter sur le téléphone en se baladant : 122 adresses rangées par quartier (restos, pubs, cafés, closes, librairies…), avec nos notes, la note Google et un lien vers Google Maps.

Tout tient dans un seul fichier, `edimbourg.html`, qui marche hors connexion. Seul le lien vers Google Maps a besoin de réseau.

## Utiliser le guide

- En haut, la liste des quartiers : touche un quartier pour y aller.
- En défilant, la barre du haut affiche le quartier où tu es. Touche-la pour rouvrir la liste et changer de quartier.
- Touche une fiche pour voir l'adresse et le bouton « Ouvrir dans Google Maps ».
- Le bouton « Tous les types », à côté, filtre par type (pubs, cafés…). Il n'apparaît que si le JavaScript tourne. Sans lui, tout le reste marche.
- Le guide passe en mode sombre si le téléphone est en mode sombre.

## Sur l'iPhone, version site (recommandé)

Le guide est en ligne sur GitHub Pages. Ouvre l'adresse du site dans Safari, puis Partager → « Sur l'écran d'accueil ». Il s'ouvre ensuite comme une app et marche hors connexion, une fois ouvert au moins une fois avec du réseau. Quand le site est mis à jour, la nouvelle version arrive à la prochaine ouverture avec du réseau.

## Sur l'iPhone, version fichier

1. Envoie `edimbourg.html` sur l'iPhone (AirDrop) et enregistre-le dans Fichiers → Sur mon iPhone.
2. Ouvre-le une fois pour vérifier.
3. App Raccourcis : nouveau raccourci, action « Fichier » (choisir `edimbourg.html`), puis action « Aperçu ».
4. Réglages du raccourci → « Sur l'écran d'accueil », avec un nom et une icône.

## Modifier les adresses

Les données sont dans `data.json`, un bloc par quartier :

| Champ | Contenu |
|---|---|
| `n` | Nom du lieu |
| `c` | Type : Restaurant, Café / boulangerie, Pub / bar, À voir, Close / ruelle, Librairie, Shopping, Hôtel, Fermé |
| `p` | Notre note perso |
| `r`, `v` | Note Google et nombre d'avis (`null` si aucun) |
| `a` | Adresse |
| `t` | Catégorie Google |
| `m` | Lien Google Maps |

Puis régénère la page :

```bash
python3 build.py
```

`build.py` lance d'abord `check.py`, qui vérifie les données (champs manquants, type inconnu, lien Maps, lieu supprimé). S'il trouve un problème, il n'écrit rien.

- **Ajouter un lieu :** ajoute aussi son nom dans `lieux.txt`, la liste des lieux qui ne doivent jamais disparaître. **Renommer un lieu :** change aussi son nom dans `lieux.txt`.
- **Nouveau type de lieu :** ajoute-le avec sa couleur dans `TYPES`, en haut de `check.py`, et définis la couleur dans `build.py`.

## Fichiers

- `edimbourg.html` : le guide en un seul fichier (généré, ne pas modifier à la main)
- `index.html`, `sw.js` : la version site, avec le mode hors connexion (générés aussi)
- `manifest.webmanifest`, `icone-*.png` : nom et icône de l'app sur l'écran d'accueil
- `data.json` : les lieux
- `build.py` : fabrique le guide
- `check.py` : vérifie les données et liste les types
- `lieux.txt` : les noms des lieux qui ne doivent jamais disparaître
