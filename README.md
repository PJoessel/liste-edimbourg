# Liste Édimbourg

Notre guide d'Édimbourg à consulter sur le téléphone en se baladant : 122 adresses rangées par quartier (restos, pubs, cafés, closes, librairies…), avec nos notes, la note Google et un lien vers Google Maps.

C'est une petite app web (PWA) hébergée sur GitHub Pages : https://pjoessel.github.io/liste-edimbourg/. Elle marche hors connexion ; seul le lien vers Google Maps a besoin de réseau.

## Utiliser le guide

- En haut, la liste des quartiers : touche un quartier pour y aller.
- En défilant, la barre du haut affiche le quartier où tu es. Touche-la pour rouvrir la liste et changer de quartier.
- Touche une fiche pour voir l'adresse et le bouton « Ouvrir dans Google Maps ».
- Le bouton « Tous les types », à côté, filtre par type (pubs, cafés…). Il n'apparaît que si le JavaScript tourne. Sans lui, tout le reste marche.
- Le guide passe en mode sombre si le téléphone est en mode sombre.

## Installer l'app sur l'iPhone

Le guide est en ligne sur GitHub Pages. Ouvre l'adresse du site dans Safari, puis Partager → « Sur l'écran d'accueil ». Il s'ouvre ensuite comme une app et marche hors connexion, une fois ouvert au moins une fois avec du réseau. L'app s'ouvre toujours tout de suite avec la copie du téléphone, même avec un réseau faible. Quand le site est mis à jour, elle télécharge la nouvelle version en arrière-plan et l'affiche à l'ouverture suivante.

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

Puis régénère la page et publie (commit, `git pull`, `git push`) :

```bash
python3 build.py
```

`build.py` lance d'abord `check.py`, qui vérifie les données (champs manquants, type inconnu, lien Maps, lieu supprimé). S'il trouve un problème, il n'écrit rien.

- **Ajouter un lieu :** ajoute aussi son nom dans `lieux.txt`, la liste des lieux qui ne doivent jamais disparaître. **Renommer un lieu :** change aussi son nom dans `lieux.txt`.
- **Nouveau type de lieu :** ajoute-le avec sa couleur dans `TYPES`, en haut de `check.py`, et définis la couleur dans `build.py`.

## Fichiers

- `index.html` : le guide (généré, ne pas modifier à la main)
- `sw.js` : le mode hors connexion (généré aussi)
- `manifest.webmanifest`, `icone-*.png` : nom et icône de l'app sur l'écran d'accueil
- `data.json` : les lieux
- `build.py` : fabrique le guide
- `check.py` : vérifie les données et liste les types
- `lieux.txt` : les noms des lieux qui ne doivent jamais disparaître
- `test_check.py` : vérifie que la génération s'arrête si un lieu disparaît ou si un type est inconnu (`python3 test_check.py`)
