# Journal des versions

Légende des tests en jeu : ✅ vu en jeu · ❌ problème vu en jeu · ⏳ pas encore testé.

## 0.1.1 — 01/12/2026

**Nom du mod : « Knox Ray Generator ».** Demande du joueur : les mods de la série Knox Visitor portent « Knox » devant
leur nom dans la liste des mods du jeu. Changent : `mod.info` (`name`), la page d'options de la partie
(`Sandbox_RayGenerator`, FR et EN), le titre et la liste des mods liés de `workshop.txt`, le README. Ne changent pas :
le Mod ID `RayGenerator`, les objets et leurs noms.

- ✅ 0.1.0 : se charge sans erreur (01/12/2026, solo, `-debug`, avec les autres mods de la série ; `console.txt`).
- ⏳ 0.1.1 : le nom « Knox Ray Generator » dans la liste des mods et sur la page d'options.
- Bancs : `lua dev/test_raygen.lua` 10 cas ✅ ; `check_readme` 0 erreur ✅.

## 0.1.0 — 30/11/2026

Première version : le générateur à rayons, copie humaine du Cœur du Visiteur (mod Knox Visitor).

- **Générateur à rayons** (`RayGenerator.RayGenerator`) : un vrai générateur du jeu, modèle 3D « Le Bocal » (choix V1
  du joueur), texture usée dans le style du jeu. Tuile `appliances_misc_01_1`, modèle lié à la tuile par un bloc
  `spriteModel`.
- **Aux cellules** : 20 Cellules à rayons (`RayGenerator.RayCell`) pour un plein (option 5 à 100). « Ajouter du
  carburant » remplacé par « Insérer des cellules » (1, 5, remplir), même allumé ; l'essence est refusée partout.
  Cellules du Retro Ray Gun acceptées si ce mod est actif (option) ; cellules du Ray Saber jamais.
- **Mieux que le jeu** : pas de fumées dans un bâtiment (le serveur efface le drapeau toxique), bruit 4 cases (2 dans
  une pièce), usure 1 chance sur 120 par heure (rouge du jeu : 30).
- **Recettes** : assembler le générateur (revue ou Électricité 8 ; Électricité 5, tournevis, clé, un générateur du
  jeu, une batterie de voiture, 2 amplificateurs, 4 fils, 15 Pièces électroniques, une ampoule verte) ; cellules
  (demi-pile ou 2 % de batterie de voiture + 2 Pièces électroniques → 4).
- **Butin** : la revue et quelques cellules, rarement (magasins d'électronique, quincailleries, présentoirs,
  dépôts de l'armée).
- **Fenêtre d'infos** : cellules, état, autonomie, « aucune fumée ».
- **Options de partie** (page Ray Generator) : CellsPerTank, NoFumes, RayGunCells, LootMultiplier.
- **Multijoueur** : les cellules sont retirées et la charge ajoutée par le serveur (complete de l'action) ; le
  serveur annule toute autre hausse de la charge.
- Hors jeu : `dev/test_raygen.lua` (10 cas en solo, serveur et joueur, 31 mutations toutes attrapées).
- **Série** : section « La série Knox Visitor » du README, la même dans les quatre mods (tableau original ↔ copie avec les dépôts, chaque mod marche seul, caisse K-7, cellules acceptées ou refusées par Ray Generator), et une ligne sur la série dans `workshop.txt`.

### Tests en jeu

- ⏳ Le modèle 3D s'affiche à la place du générateur rouge, bien tourné (cadrans à gauche, batterie à droite).
- ⏳ La recette apparaît après la revue ; elle marche en tenant un générateur à deux mains ; où arrive le générateur fabriqué (mains ou sol).
- ⏳ Poser, brancher, allumer : la maison a le courant ; ramasser rend un générateur à rayons avec sa charge.
- ⏳ « Insérer des cellules » : 1, 5, remplir ; cellules prises dans un sac ; plein = grisé.
- ⏳ Pas de « Ajouter du carburant » avec un bidon d'essence en main.
- ⏳ Allumé dans la maison : pas de fumées (pas de fatigue qui monte), fenêtre d'infos sans avertissement.
- ⏳ Zombies : ne viennent pas de loin au bruit.
- ⏳ Recettes des cellules (pile, batterie de voiture).
- ⏳ Avec Retro Ray Gun : ses cellules dans le menu.
- ⏳ Multijoueur (Héberger + un deuxième ordinateur).
