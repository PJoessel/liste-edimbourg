# Liste Édimbourg

Guide perso d'Édimbourg (Pierre et Zoé), consulté sur iPhone en balade, hors connexion. Voir README.md.

## Règles sur le contenu

- **Notes perso (`p` dans data.json) : ne jamais réécrire.** Seules les fautes d'orthographe peuvent être corrigées. Garder le style, les anglicismes et le sens.
- **Ne jamais supprimer un lieu.** N'en ajouter que si Pierre le demande. `check.py` bloque si un nom de `lieux.txt` manque dans data.json ; ajouter le nom dans `lieux.txt` quand on ajoute un lieu.
- Tout le reste (design, textes de l'interface, code) peut changer.

## Fonctionnement

- Source : `data.json`. Générer avec `python3 build.py`, qui importe `check.py` (vérification + liste des types `TYPES`, seule source des types). Ne jamais modifier `edimbourg.html` à la main.
- `build.py` écrit aussi `index.html` et `sw.js` (version GitHub Pages : manifeste et hors connexion). Ne pas les modifier à la main.
- `edimbourg.html` doit rester un seul fichier HTML autonome : aucune ressource externe (polices, scripts, images), fiches écrites en dur.
- Elle doit marcher **sans JavaScript** (aperçu de l'app Fichiers sur iPhone). Le JS n'apporte que des bonus : filtre par type, quartier surligné.

## Publication

- Site : dépôt GitHub public `PJoessel/liste-edimbourg`, publié sur GitHub Pages depuis la branche `main`. Le fichier seul reste utilisable via le raccourci.
- **Ne rien publier ni pousser sans l'accord explicite de Pierre.**
- Git : toujours `git pull` puis `git push`, **jamais `--force`**. Proposer une étiquette de version après publication.

## Vérifications

- Tests dans un navigateur sans écran, **son coupé** (`--mute-audio`) : téléphone portrait (375×812), paysage (812×375) et ordinateur (1280×800). Vérifier qu'aucune largeur ne déborde et qu'il n'y a aucune erreur JS.
