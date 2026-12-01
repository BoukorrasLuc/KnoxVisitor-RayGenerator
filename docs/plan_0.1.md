# Ray Generator 0.1.0 : plan et choix

Ray Generator est la **copie humaine** du Cœur du Visiteur (mod Knox Visitor) : un générateur fait maison,
rouge et chrome, monté avec des pièces de récupération. Il est meilleur qu'un générateur du jeu mais pas infini.
Le mod marche **seul** ; avec les autres mods de la série, il se branche en douceur (on teste que l'objet existe).

## Choix du joueur (30/11/2026)

- Modèle **V1 « Le Bocal »** : caisse rouge à deux cadrans, batterie de voiture sanglée devant, gros bocal de verre
  dans une cage chromée, ampoule verte au sommet. Nouvelle règle : **style du jeu** (mat, terni, sale) : la texture
  du choix est vieillie par `dev/modele/modele_jeu.py` (note 97/100 avec `pz_style.py` contre des textures
  d'appareils du jeu ; écart restant : un peu moins de pixels vifs que le jeu).
- Gameplay **B « À cellules »** : 20 cellules pour un plein, pas de fumées (il peut tourner dans la maison),
  bruit 4 cases, usure plus lente, revue qui apprend la recette (ou Électricité 8).

## Les cellules (le carburant)

| Cellule | Acceptée | Valeur | Pourquoi |
|---|---|---|---|
| **Cellule à rayons** `RayGenerator.RayCell` (ce mod) | toujours | 1/20 du plein | le mod doit marcher seul |
| Cellule d'énergie `RetroRayGun.EnergyCell` (Retro Ray Gun) | si l'objet existe et option `RayGunCells` (oui par défaut) | 1/20 du plein | même famille, même coût |
| Cellule du sabre `PlasmaSaber.SaberCell` (Ray Saber) | **jamais** | — | elle se recharge sur le chargeur de batterie du jeu, que le générateur peut alimenter : un chargeur branché sur le générateur rendrait plus d'énergie qu'il n'en coûte (générateur sans fin) |

- **Recettes des Cellules à rayons**, comme celles du Retro Ray Gun (mêmes coûts, donc pas d'astuce entre les
  deux) : tournevis + une demi-pile (71 utilisations de `Base.Battery`) + 2 Pièces électroniques → 4 cellules
  (Électricité 2) ; ou 2 % d'une batterie de voiture (2000 utilisations) + 2 Pièces électroniques → 4 cellules
  (Électricité 3). Un plein coûte donc 2,5 piles ou 10 % d'une batterie de voiture, **et 10 Pièces électroniques** :
  c'est ce qui l'empêche d'être infini (une batterie de voiture se recharge, les Pièces électroniques non).
- La liste des batteries de voiture est écrite à la main (`CarBattery1/2/3`), pas l'étiquette `base:carbattery` :
  la cellule du sabre porte cette étiquette.
- Un peu de butin : magasins d'électronique et dépôts de l'armée (README, « Où le trouver »).
- Knox Visitor (lot « port ») peut mettre quelques `RayGenerator.RayCell` dans la caisse K-7 si l'objet existe.
- « Ajouter du carburant » est remplacé par **« Insérer des cellules »** (1, 5 ou « Remplir »), même générateur
  allumé. L'essence est refusée partout (menu, action du jeu, serveur).

## Le générateur : un vrai générateur du jeu

Recherche moteur reprise : `scratchpad/crash_v2/energie/E_energie.md` (preuves dans le code 42.22.2).

- L'objet `RayGenerator.RayGenerator` porte l'étiquette `base:generator` et une tuile (`WorldObjectSprite`) : le
  poser le change en `IsoGenerator` (`IsoGridSquare.AddWorldInventoryItem`). Brancher, allumer, éteindre, réparer,
  ramasser, la zone alimentée, la sauvegarde et le réseau sont ceux du jeu.
- Le jeu retrouve le type d'objet par le **nom de la tuile** (`IsoGenerator.getGeneratorItemType`, table construite
  depuis tous les objets « générateur »). D'où le bruit (`SoundRadius 4`), l'usure (`ConditionLowerChanceOneIn
  120`) et l'objet rendu quand on le ramasse.
- **Tuile : `appliances_misc_01_1`**, le générateur rouge du jeu tourné vers le sud. Aucun objet du jeu ne l'a comme
  `WorldObjectSprite` (les quatre générateurs utilisent `_0`, `_4`, `_8`, `_12`) et le jeu ne pose jamais de
  générateur avec elle : `MOGenerator.lua` remplace les générateurs de la carte par un `Base.Generator` neuf, donc
  tuile `_0`. Elle ne désigne donc que le nôtre. **Réservée par ce mod** : un autre mod de la série ne doit pas la
  prendre (le Cœur du Visiteur a sa propre tuile `knoxvisitor_core_01_0`).
- **Modèle 3D lié à la tuile** par un bloc de script `spriteModel appliances_misc_01_1` (`RGEN_Models.txt`). Chemin
  vérifié dans le jar : `GameWindow.initShared` lit les scripts (`ScriptManager.Load`) puis
  `SpriteModelManager.init` → `SpriteModels.fromScriptManager` relie tout bloc nommé `<jeu>_<n>` à la tuile
  (`getScriptObjectName` = le nom sans module) ; `IsoWorld.loadedTileDefinitions` → `initSprites` pose
  `IsoSprite.spriteModel` ; `IsoObject.render` dessine le modèle à la place de l'image 2D. Rien à faire en Lua, rien
  à envoyer sur le réseau : chaque joueur dessine le modèle. Si le modèle ne charge pas : image du générateur rouge.
- Repère du modèle : celui de la soucoupe de Knox Visitor (`docs/soucoupe.md`, branche `v0.1/soucoupe`) : +X ouest,
  +Y haut, +Z sud, 1 unité = 1 case, origine au sol au centre de la case ; quart de tour car le rendu choisi est vu
  du sud-ouest et la caméra du jeu du sud-est.

### Comparaison avec le lot « cœur » (Knox Visitor, branche v0.1/coeur, en cours)

Le cœur crée **sa propre tuile en Lua** (`IsoSpriteManager.AddSprite` avec un numéro fixe, au chargement des
tuiles), ajoute une valeur à la propriété `GeneratorSound` avant la table des propriétés (`OnInitWorld`), et lie le
modèle par `common/media/spriteModels.txt`. Avantage : ses propres sons. Ce mod garde pour la 0.1.0 la tuile du jeu,
dont chaque étape est prouvée dans le code ; si la tuile maison du cœur marche en jeu, la 0.2 pourra la reprendre
pour donner au générateur à rayons son propre bourdonnement.

## Mieux que le jeu, mais pas infini

| | Générateur rouge du jeu | Générateur à rayons |
|---|---|---|
| Carburant | 10 L d'essence | 20 cellules (option 5 à 100), même durée qu'un plein |
| Fumées dans un bâtiment | oui (fatigue puis blessures) | **non** (le serveur efface le drapeau, sauf si un générateur à essence tourne dans le même bâtiment) |
| Bruit pour les zombies | 20 cases (10 dans une pièce) | **4 cases (2 dans une pièce)** |
| Usure | 1 chance sur 30 par heure | **1 chance sur 120** |
| Réservoir, portée | 10, 20 cases | identiques (codés en dur ou communs à tous) |

**Usure 1/120, pourquoi** : à chaque heure de marche le jeu enlève 1 ou 2 points d'état avec une chance sur
`ConditionLowerChanceOneIn` (`IsoGenerator.update`). Avec 120 : 0,0125 point par heure, donc de 100 % à 50 % (où il
peut rater son démarrage) en environ 4 000 heures, ≈ 5 mois et demi de jeu en marche continue, contre 6 semaines pour
le rouge. C'est solide comme un appareil ménager, mais il faut le réparer de temps en temps (Pièces électroniques,
comme le jeu) : ce n'est pas le Cœur du Visiteur.

**Pas de fumées, comment** : seul `IsoGenerator` pose le drapeau toxique d'un bâtiment (à l'allumage et à chaque
heure de jeu). Le serveur (et le solo) regarde à chaque tick les générateurs à rayons allumés : si leur bâtiment est
toxique et qu'aucun autre générateur n'y tourne, il enlève le drapeau (un seul paquet). Le drapeau ne reste qu'un
tick par heure de jeu.

## Multijoueur : le serveur décide

| Quoi | Qui |
|---|---|
| Poser, brancher, allumer, ramasser, consommation, usure | le jeu (complete() des actions et calcul horaire sur le serveur) |
| Insérer des cellules | le joueur lance l'action ; `complete()` sur le serveur retire les cellules et ajoute la charge (revérifie tout) |
| Refuser l'essence | `ISAddFuel` refusé partout ; menu sans « Ajouter du carburant » |
| Pas de fumées, charge protégée | serveur : la charge ne monte que par les cellules (toute autre hausse est annulée) |
| Modèle 3D, menu, fenêtre d'infos | chaque joueur |

## Fichiers

| Fichier | Rôle |
|---|---|
| `mod/.../42/media/scripts/RayGenerator/RGEN_{Items,Models,Recipes,Sounds}.txt` | objets, modèle et lien à la tuile, recettes, son |
| `mod/.../42/media/lua/shared/RayGenerator/RGEN_Core.lua` | réglages et calculs communs |
| `mod/.../42/media/lua/shared/TimedActions/RayGenerator/RGEN_InsertCellsAction.lua` | action « Insérer des cellules », essence refusée |
| `mod/.../42/media/lua/server/RayGenerator/RGEN_Server.lua` | fumées, charge protégée (serveur et solo) |
| `mod/.../42/media/lua/server/RayGenerator/RGEN_Loot.lua` | butin et multiplicateur |
| `mod/.../42/media/lua/client/RayGenerator/RGEN_Client.lua` | menu, fenêtre d'infos |
| `dev/modele/modele_jeu.py`, `make_energie.py`, `preview_model.py` | modèle et texture usée ; rendu |
| `make_assets.py` | icônes, textures de la cellule et de la revue, affiche, son |
| `dev/test_raygen.lua` | banc d'essai (solo, serveur, joueur) et mutations |
