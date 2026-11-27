# Liste Édimbourg

Guide perso d'Édimbourg (Pierre et Zoé), consulté sur iPhone en balade, hors connexion. Voir README.md.

## Règles sur le contenu

- **Notes perso (`p` dans data.json) : ne jamais réécrire.** Seules les fautes d'orthographe peuvent être corrigées. Garder le style, les anglicismes et le sens.
- **Ne jamais supprimer un lieu.** N'en ajouter que si Pierre le demande. `check.py` bloque si un nom de `lieux.txt` manque dans data.json ; ajouter le nom dans `lieux.txt` quand on ajoute un lieu.
- Tout le reste (design, textes de l'interface, code) peut changer.

## Fonctionnement

- Source : `data.json`. Générer avec `python3 build.py`, qui importe `check.py` (vérification + liste des types `TYPES`, seule source des types). Ne jamais modifier `index.html` ni `sw.js` à la main.
- `build.py` écrit `index.html` et `sw.js` (hors connexion ; le numéro de cache change quand la page, le manifeste ou une icône change).
- `index.html` reste une seule page autonome : aucune ressource externe (polices, scripts, images), fiches écrites en dur. Seuls à côté : manifeste, icônes, sw.js.
- Les fiches s'affichent sans JavaScript (affichage immédiat) ; le JS ajoute le filtre par type, le quartier courant et le hors connexion.

## Publication

- Site : dépôt GitHub public `PJoessel/liste-edimbourg`, publié sur GitHub Pages depuis la branche `main`. Usage : l'app sur l'écran d'accueil uniquement (plus de version fichier).
- **Ne rien publier ni pousser sans l'accord explicite de Pierre.**
- Git : toujours `git pull` puis `git push`, **jamais `--force`**. Proposer une étiquette de version après publication.

## Vérifications

- Tests dans un navigateur sans écran, **son coupé** (`--mute-audio`) : téléphone portrait (375×812), paysage (812×375) et ordinateur (1280×800). Vérifier qu'aucune largeur ne déborde et qu'il n'y a aucune erreur JS.
