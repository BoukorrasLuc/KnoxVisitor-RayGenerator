# Knox Ray Generator — mod Project Zomboid (Build 42)

<img src="docs/images/affiche.png" width="320" alt="Knox Ray Generator">

Un générateur fait maison, rouge et chrome, monté avec des pièces de récupération dans le style des années 50.
Il marche aux **cellules** au lieu de l'essence : **pas de fumées toxiques**, il peut tourner dans la maison, et les
zombies l'entendent à peine. Il est meilleur qu'un générateur du jeu, mais pas infini.

Dans l'histoire de la [série Knox Visitor](#la-série-knox-visitor), c'est le générateur des bricoleurs, d'après une revue
des années 50 ; le vrai, le Cœur du Visiteur, est au site du crash de Knox Visitor (mod facultatif).

Version **0.2.1** (quatre langues de plus) · jeu 42.22 et plus (écrit pour 42.22.2) · solo (multijoueur : prévu, non testé).
Identifiants : Mod ID `RayGenerator` (nom dans la liste des mods : « Knox Ray Generator ») · Workshop ID pas encore publié.
L'état des tests en jeu de chaque version est dans [CHANGELOG.md](CHANGELOG.md).

## Aperçu

| | Objet | Ce que c'est |
|---|---|---|
| <img src="docs/images/icone_raygenerator.png" width="64" alt="Générateur à rayons"> | **Générateur à rayons** (`RayGenerator.RayGenerator`) | Le générateur. Se pose, se branche et se ramasse comme un générateur du jeu. 40 kg, à porter à deux mains. |
| <img src="docs/images/icone_raycell.png" width="64" alt="Cellule à rayons"> | **Cellule à rayons** (`RayGenerator.RayCell`) | Son carburant : 20 cellules pour un plein. |
| <img src="docs/images/icone_raygeneratormagazine.png" width="64" alt="Revue"> | **L'Énergie de demain, vol. 1 : le générateur à rayons** (`RayGenerator.RayGeneratorMagazine`) | La revue qui apprend à l'assembler. |

<img src="docs/images/rendu_jeu.png" width="480" alt="Le générateur à rayons en 3D">

*Le modèle « Le Bocal » vu comme dans le jeu (caméra au sud-est) : caisse d'acier rouge à deux cadrans, batterie de
voiture sanglée devant, gros bocal de verre dans une cage chromée, ampoule verte au sommet. Rendu maison en Python,
pas une capture du jeu.*

<details><summary>Plus d'images</summary>

<img src="docs/images/rendu_choix_v1.png" width="480" alt="Le choix V1 du joueur">

*La version choisie par le joueur (page des choix, rendu du sud-ouest, avant la texture usée).*
</details>

## La série Knox Visitor

Dans les années 50, les revues pulp et la télé pour enfants promettaient des pistolets à rayons, des sabres à rayons et l'énergie sans fin. Des bricoleurs en ont monté des copies qui marchent à moitié. Le 4 juillet 1993 au soir, quelque chose est tombé dans le comté de Knox avec les vrais. La série compte **cinq mods** ; chacun marche seul.

Les vrais objets, faits par les visiteurs, sont dans le mod **Knox Visitor** ([fb1cc8d3/KnoxVisitor](https://github.com/fb1cc8d3/KnoxVisitor)), au site du crash : ils ne s'usent pas et se rechargent seuls. Les copies humaines n'ont pas été faites d'après eux : des bricoleurs les ont montées d'après les mêmes promesses des années 50, bien avant le 4 juillet 1993. Elles demandent des cellules et s'usent.

| La promesse des années 50 | Le vrai objet, fait par les visiteurs (Knox Visitor) | La version humaine | Mod (dépôt) | Comment l'obtenir |
|---|---|---|---|---|
| le pistolet à rayons (revue pulp de 1954, télé pour enfants) | **Rayon du Visiteur** | **Pistolet à rayons rétro**, à l'émail rouge passé | **Knox Retro Ray Gun** ([fb1cc8d3/KnoxVisitor-RayGun](https://github.com/fb1cc8d3/KnoxVisitor-RayGun)) | à trouver ou à fabriquer ; marche avec des cellules d'énergie fabriquées avec une pile ou une batterie de voiture |
| le sabre à rayons (couvertures pulp) | **Lame du Visiteur** | **Sabre à rayons**, à lame blanc chaud | **Knox Ray Saber** ([fb1cc8d3/KnoxVisitor-RaySaber](https://github.com/fb1cc8d3/KnoxVisitor-RaySaber)) | à trouver ou à fabriquer ; marche avec une cellule rechargée sur le chargeur de batterie du jeu |
| l'énergie sans fin (revue de bricolage) | **Cœur du Visiteur**, un seul par monde | **Générateur à rayons**, rouge et chrome | **Knox Ray Generator** ([fb1cc8d3/KnoxVisitor-RayGenerator](https://github.com/fb1cc8d3/KnoxVisitor-RayGenerator)) | à fabriquer (recette apprise dans une revue rare, ou d'office à Électricité 8) ; marche avec des cellules à rayons |
| — | — | **Parachute** | **Knox Parachute** ([fb1cc8d3/KnoxParachute](https://github.com/fb1cc8d3/KnoxParachute)) | à coudre, ou à trouver dans les surplus de l'armée |

**Ce mod fait le générateur des bricoleurs** : le Générateur à rayons, monté d'après une revue de bricolage des
années 50 qui promettait « l'énergie sans fin dans chaque foyer ». Il n'est pas sans fin : il marche aux cellules,
mieux qu'un générateur du jeu. Le vrai, le Cœur du Visiteur, est une source d'énergie sans fin ; il ne se trouve
qu'au site du crash de Knox Visitor, un seul par monde.

Dans la liste des mods du jeu, les trois copies s'appellent « Knox Retro Ray Gun », « Knox Ray Saber » et « Knox Ray Generator » (depuis le 01/12/2026, pour coller à la série). Leurs Mod ID ne changent pas.

**Chaque mod marche seul** : Knox Ray Generator n'a besoin d'aucun des quatre autres, et rien n'y manque sans eux.
En installer plusieurs ajoute des liens :
- **la caisse « pièce à conviction K-7 »** du site du crash de Knox Visitor donne un Rayon et une Lame du Visiteur
  **par compte** en multijoueur, directement dans l'inventaire (un de chaque par monde en solo), et **un seul Cœur
  par monde** ; elle donne aussi des cellules pour les autres mods de la série installés : 3 à 5 cellules
  d'énergie de Knox Retro Ray Gun (`RetroRayGun.EnergyCell`), 1 à 2 cellules de Knox Ray Saber (`PlasmaSaber.SaberCell` :
  le mod a changé de nom, pas ses objets), 1 à 2 cellules à rayons de Knox Ray Generator (`RayGenerator.RayCell`) ;
- **Knox Ray Generator accepte les cellules d'énergie de Knox Retro Ray Gun**, une cellule chacune (option
  `RayGunCells` de Knox Ray Generator, activée par défaut) ; il **refuse la cellule de Knox Ray Saber**, qui se
  recharge sur le chargeur de batterie du jeu : ce générateur peut alimenter le chargeur, et l'accepter en ferait
  un générateur sans fin ;
- **les papiers de l'histoire**, dans Knox Visitor, expliquent d'où viennent les copies : la revue de 1954 qui
  apprend à monter un pistolet à rayons, le jouet rouge « de l'armée » laissé chez un prêteur sur gages, les
  projecteurs XM-58 de l'armée, « copies de l'objet 57-E ».

Knox Parachute n'a pas encore de lien en jeu avec les autres mods.

⏳ Ces liens sont écrits dans Knox Visitor 0.1.0 et dans ce mod, mais pas encore essayés en jeu.

Le crash de la soucoupe était d'abord dans Retro Ray Gun 0.3.0 ; depuis Retro Ray Gun 0.4.0, il est dans Knox
Visitor, et Retro Ray Gun garde seulement le pistolet rouge.

## Installer

1. Copier le dossier `mod/` dans `~/Zomboid/Workshop/RayGenerator` (ou un lien symbolique vers lui). Pas encore
   sur le Workshop.
2. Menu principal > Mods : cocher **Knox Ray Generator**. Pour une partie existante : Charger > choisir la partie >
   « Choisir les mods ».
3. Dépendances : aucune. Va bien avec **Knox Visitor** (le Cœur du Visiteur, le vrai) et **Knox Retro Ray Gun** (ses
   cellules marchent aussi), sans les demander.

## Où le trouver

Le générateur lui-même ne se trouve jamais : **on le fabrique**. La revue et quelques cellules se trouvent, rarement.
Depuis la 0.2.0, l'usine de radios de Louisville garde aussi des **cartons de 12 cellules** (la « commande 58-K »).

### Sur la carte

<img src="docs/images/ou_trouver.png" width="640" alt="Carte du comté : magasins d'électronique et quincailleries">

*Exemples de magasins d'électronique et de quincailleries (pas tous).*

| Objet | Où chercher | Villes | Chance |
|---|---|---|---|
| Revue (`RayGenerator.RayGeneratorMagazine`) | caisses militaires des bureaux de l'armée (`ArmyStorageElectronics`) | bases de l'armée | ≈ 1,2 % par caisse |
| | étagères métalliques des magasins d'électronique (`ElectricianTools`) | Louisville, Riverside, Muldraugh, West Point, Fallas Lake, Brandenburg, Ekron | ≈ 0,9 % par étagère |
| | étagères des quincailleries (`ToolStoreBooks`) | 42 quincailleries | ≈ 0,7 % par étagère |
| | dépôts de l'armée (`ArmyStorageElectronics`) | 18 dépôts | ≈ 0,5 % par meuble |
| | présentoirs à magazines (`MagazineRackMixed`) | épiceries, stations-service, pharmacies | ≈ 0,1 à 0,2 % par présentoir |
| | caisse des générateurs (`CrateGenerator`) | magasins d'électronique | ≈ 0,01 % (cette caisse est rarement choisie par le jeu) |
| Cellule à rayons (`RayGenerator.RayCell`) | caisses militaires des bureaux de l'armée | bases de l'armée | ≈ 3,2 % par caisse |
| | étagères métalliques des magasins d'électronique | (comme ci-dessus) | ≈ 2,4 % par étagère |
| | dépôts de l'armée | 18 dépôts | ≈ 1,3 % par meuble |

Chances de `loot_chance.py` (préréglage Apocalypse, rareté par défaut) : chaque objet d'une liste est tiré à part,
plusieurs fois par meuble. L'option de partie « Multiplicateur de butin du générateur à rayons » les multiplie
(0 = jamais).

### Le carton de la commande 58-K (0.2.0)

<img src="docs/images/usine_radios_plan.png" width="480" alt="Plan de Louisville : l'usine de radios, sur la Dixie Highway, à 12552, 3700">
<img src="docs/images/usine_radios.png" width="480" alt="Carte du comté : l'usine de radios de Louisville et deux autres pièces d'expédition de radios, à West Point et à l'est de Louisville">

*L'usine de radios de Louisville, la seule de la carte (point rouge), et les deux autres pièces d'expédition de
radios (points bleus). Cartes tirées des fichiers de carte du jeu.*

| Objet | Où chercher | Villes | Chance |
|---|---|---|---|
| Carton de cellules à rayons (`RayGenerator.RayCellBox`) : 12 cellules, tampon « Commande permanente 58-K » | tous les meubles de l'atelier, du stockage et de l'expédition de l'usine de radios (`RadioFactoryComponents`, 4 tirages par meuble) | Louisville (12552, 3700, Dixie Highway) ; pièces d'expédition de radios à West Point (12021, 7134) et à l'est de Louisville (15595, 2786) | ≈ 9,3 % par meuble |

Un double-clic sur le carton le déballe en 12 cellules (comme les boîtes de 12 du jeu). Le carton a l'aspect du colis
générique du jeu, comme sa boîte de piles.

### Le fabriquer

| Recette | Compétence | Outils | Ingrédients (où les trouver) |
|---|---|---|---|
| **Assembler un générateur à rayons** (`RGEN_AssembleRayGenerator`) | Électricité 5 | tournevis, clé (gardés) | 1 générateur du jeu en état de marche (n'importe lequel ; le nouveau garde son état), 1 batterie de voiture (chargée ou pas), 2 Amplificateurs, 4 Fils électriques, 15 Pièces électroniques, 1 Ampoule verte |
| **Fabriquer des cellules à rayons** (`RGEN_MakeRayCells`) | Électricité 2 | tournevis | la moitié de la charge d'une Pile, 2 Pièces électroniques → 4 cellules |
| **Fabriquer des cellules à rayons (batterie de voiture)** (`RGEN_MakeRayCellsCarBattery`) | Électricité 3 | tournevis | 2 % de la charge d'une batterie de voiture, 2 Pièces électroniques → 4 cellules |
| **Déballer les cellules à rayons** (`RGEN_UnpackRayCellBox`, 0.2.0) | aucune | aucun | 1 carton de cellules à rayons → 12 cellules ; aussi par double-clic, possible dans le noir |

- La recette du générateur s'apprend en lisant la revue, ou d'office au niveau 8 en Électricité.
- Le générateur du jeu pèse 40 kg : on le tient **à deux mains** pendant la recette.
- Un plein coûte 2,5 piles (ou 10 % d'une batterie de voiture) et 10 Pièces électroniques.
- Les cellules coûtent comme celles du Knox Retro Ray Gun.

## Dans le jeu

1. **Poser** le générateur à rayons (le lâcher par terre), puis clic droit > **Générateur** > **Brancher**
   (Électricité 3 ou la revue du jeu sur les générateurs), comme un générateur du jeu.
2. **Charger** : clic droit > Générateur > **Insérer des cellules** > *1 cellule*, *5 cellules* ou *Remplir*. Les
   cellules des sacs portés sont d'abord mises dans l'inventaire. On peut le faire générateur allumé. Une cellule =
   5 % (avec 20 cellules par plein). Grisé quand il est plein ou sans cellules.
3. **Allumer** : clic droit > Générateur > **Allumer**. Il alimente la maison comme un générateur du jeu (même
   portée, mêmes appareils).
4. **Infos** : clic droit > Générateur > **Infos** : cellules restantes, état, autonomie à la consommation actuelle,
   appareils branchés.
5. **Réparer** avec des Pièces électroniques (menu du jeu), éteint. **Ramasser** : débranché ; il garde sa charge.

« Ajouter du carburant » n'existe pas pour ce générateur : il refuse l'essence.

### Options de partie (page « Knox Ray Generator »)

| Option | Défaut | Plage | Effet |
|---|---|---|---|
| Cellules pour un plein (`CellsPerTank`) | 20 | 5 à 100 | une cellule vaut 1/N du plein ; un plein dure comme un plein d'essence |
| Pas de fumées toxiques (`NoFumes`) | oui | oui / non | non : il fume comme un générateur du jeu |
| Accepter les cellules du Knox Retro Ray Gun (`RayGunCells`) | oui | oui / non | sans le mod Knox Retro Ray Gun, ne change rien |
| Multiplicateur de butin du générateur à rayons (`LootMultiplier`) | 1 | 0 à 5 | revue et cellules ; tirages futurs seulement |

## Comment ça marche

En une phrase : c'est un générateur du jeu, avec notre modèle, notre bruit et notre usure, dont l'essence est
remplacée par des cellules, et dont le serveur efface les fumées.

- **Un vrai générateur** : l'objet a l'étiquette `base:generator` et une tuile ; posé, le jeu en fait un
  `IsoGenerator` (vérifié : `IsoGridSquare.AddWorldInventoryItem`, 42.22.2). Le jeu retrouve le type d'objet par le
  nom de la tuile (`IsoGenerator.getGeneratorItemType`) : bruit (`SoundRadius = 4`, divisé par 2 dans une pièce),
  usure (`ConditionLowerChanceOneIn = 120`) et objet rendu au ramassage viennent de notre objet (vérifié :
  `IsoGenerator.update`, `ISTakeGenerator.lua`).
- **La tuile** `appliances_misc_01_1` (générateur rouge tourné vers le sud) : aucun objet du jeu ne l'utilise et le
  jeu remplace les générateurs de la carte par un générateur neuf à la tuile `_0` (vérifié : `MOGenerator.lua`).
- **Le modèle 3D** : un bloc de script `spriteModel` qui porte le nom de la tuile ; le jeu relie ces blocs aux tuiles
  au démarrage, après la lecture des scripts, puis dessine le modèle à la place de l'image (vérifié :
  `GameWindow.initShared`, `SpriteModels.fromScriptManager`, `SpriteModelsFile$Tileset.initSprites`,
  `IsoObject.render`). ⏳ jamais vu en jeu.
- **Les cellules** : le réservoir du jeu fait toujours 10 (vérifié : `IsoGenerator.getMaxFuel`) ; une cellule ajoute
  10/20. La consommation est celle du jeu : (0,02 + appareils) × option `GeneratorFuelConsumption` par heure.
- **Insérer des cellules** : l'option « Ajouter du carburant » est ajoutée par une fonction Lua que le menu Java
  appelle (`ISWorldObjectContextMenu.onAddFuelGenerator`, appelée par `ISWorldObjectContextMenuLogic.doGeneratorMenu`) :
  on ne l'ajoute pas pour notre générateur, et l'action du jeu `ISAddFuel` est refusée. Notre action
  `RGEN_InsertCellsAction` retire les cellules et ajoute la charge dans `complete()`, qui tourne en solo ou sur le
  serveur (vérifié : `LuaTimedActionNew.complete`, `NetTimedAction.set/parse`).
- **Pas de fumées** : seul un générateur rend un bâtiment toxique (vérifié : seuls `IsoGenerator` et le réseau
  appellent `IsoBuilding.setToxic`) ; dans un bâtiment toxique, un personnage sans masque se fatigue puis perd de la
  vie (vérifié : `IsoGameCharacter.updateInternal`). Le serveur efface le drapeau à chaque tick si un générateur à
  rayons allumé est dans le bâtiment et qu'aucun générateur à essence n'y tourne.
- **Fenêtre d'infos** : le jeu appelle `ISGeneratorInfoWindow.getRichText` par son nom ; on la remplace pour notre
  générateur.
- **Les sons** : le générateur en marche a les sons du générateur du jeu. Le jeu les choisit par la propriété
  `GeneratorSound` de la tuile, qui ne peut prendre qu'une valeur déjà connue des tuiles (vérifié :
  `IsoGenerator.getSoundPrefix`, `PropertyContainer.set`, `TilePropertyAliasMap.getIDFromPropertyValue`).

## Compatibilité

- **Multijoueur** : prévu (le serveur décide), ⏳ pas testé ; voir [Multijoueur](#multijoueur). Serveur :
  `Mods=RayGenerator` dans le .ini.
- **Partie existante** : peut être ajouté en cours de partie (nouvel objet, nouvelles recettes) ⏳.
- **Retirer le mod** : les générateurs à rayons posés deviennent des générateurs rouges du jeu (même tuile) ⏳ ;
  ceux des inventaires et les cellules disparaissent. Faire une copie de la sauvegarde avant.
- **Ce que le mod change dans le jeu de base** : aucun fichier remplacé ; fonctions enveloppées, qui ne changent
  rien pour les autres générateurs : `ISAddFuel.isValid`, `ISAddFuel.complete`,
  `ISWorldObjectContextMenu.onAddFuelGenerator`, `ISWorldObjectContextMenu.doAddFuelGenerator`,
  `ISGeneratorInfoWindow.getRichText`, `ISGeneratorInfoWindow.setObject`.
- **Mods en conflit connus** : aucun. Un mod qui utiliserait la tuile `appliances_misc_01_1` pour son propre
  générateur entrerait en conflit.
- **Knox Ray Saber** : ses cellules ne vont pas dans ce générateur (elles se rechargent sur le chargeur du jeu, qu'il
  peut alimenter : ce serait un générateur sans fin). Le générateur peut alimenter ce chargeur.

## Multijoueur

Pour les joueurs, rien ne change.

| Quoi | Qui l'exécute |
|---|---|
| Poser, brancher, allumer, consommation, usure, ramasser | le jeu (serveur) |
| Insérer des cellules | le joueur lance l'action ; le **serveur** revérifie, retire les cellules, ajoute la charge et l'envoie à tous |
| Refuser l'essence | le joueur (menu) et le serveur (action du jeu refusée) |
| Effacer les fumées | le **serveur** (le drapeau est envoyé à tous) |
| Protéger la charge | le **serveur** annule toute hausse qui ne vient pas des cellules (valeur envoyée par un client modifié, essence) |
| Modèle 3D, menu, fenêtre d'infos | chaque joueur |

- Administrateur : rien à régler. Une commande de debug qui remplit le réservoir sera annulée sur ce générateur.
- Tester à plusieurs : « Héberger » depuis le menu, puis un deuxième ordinateur qui rejoint (le mod copié dans son
  `Zomboid/mods/`). Lire `console.txt` des deux ordinateurs.
- État : ⏳ jamais testé en multijoueur.

## Limites connues

- On entend le **son du générateur à essence** du jeu quand il tourne (pour les joueurs ; les zombies n'entendent
  que 4 cases). Une tuile à nous permettrait nos propres sons (piste : la tuile créée en Lua du Cœur du Visiteur).
- Le titre « Groupe électrogène » des infobulles du menu est remplacé par « Générateur à rayons » ; l'infobulle de
  la tuile au survol reste celle du jeu.
- Réservoir et portée : ceux du jeu (codés en dur ou communs à tous les générateurs).
- Comme tout générateur du jeu, très abîmé (20 % ou moins) il peut prendre feu ou exploser.

## Langues

| Langue | Code | Fichiers |
|---|---|---|
| Anglais | EN | `media/lua/shared/Translate/EN/` (`ContextMenu`, `IG_UI`, `ItemName`, `Recipes`, `Sandbox`, `Tooltip`) |
| Français | FR | `media/lua/shared/Translate/FR/` (mêmes fichiers) |
| Espagnol | ES, ES_MX, ES_CL | `media/lua/shared/Translate/ES/`, copié tel quel dans `ES_MX/` et `ES_CL/` ; plus `Mod.json` |
| Portugais du Brésil | PTBR | `media/lua/shared/Translate/PTBR/` ; plus `Mod.json` |
| Russe | RU | `media/lua/shared/Translate/RU/` ; plus `Mod.json` |
| Chinois simplifié | CN | `media/lua/shared/Translate/CN/` ; plus `Mod.json` |

Les traductions espagnole, portugaise, russe et chinoise sont **faites par IA, corrections bienvenues** (en
commentaire sur la page Workshop). Le jeu affiche le mod dans sa langue ; une phrase qui manque reste en anglais.
Vérifié dans le code du jeu 42.22.2 (détails dans « Sources et outils ») :
- l'espagnol du Mexique et du Chili (`ES_MX`, `ES_CL`) ne reprend pas `ES` tout seul : sans la copie, ces joueurs
  verraient l'anglais ;
- `Mod.json` traduit la description dans la liste des mods ; le nom reste « Knox Ray Generator » ;
- le jeu prend lui-même ses polices russe et chinoise ; sa police chinoise n'a pas tous les caractères simplifiés :
  certains ne s'affichent pas, dans le mod comme dans les textes du jeu (⏳ à voir en jeu) ;
- contrôle : `python3 -I -B ~/.claude/skills/pz-mod-docs/scripts/check_translations.py . --game "<dossier Java du jeu>"`.

## Questions fréquentes

- **Je ne vois pas la recette ?** Il faut lire la revue (ou Électricité 8), avoir Électricité 5, et tenir un générateur
  du jeu à deux mains, avec les autres pièces dans l'inventaire.
- **« Insérer des cellules » est grisé ?** Le générateur est plein, ou vous n'avez pas de Cellules à rayons.
- **Je ne trouve jamais la revue ?** Elle est rare exprès : voir [Où le trouver](#où-le-trouver), ou montez
  Électricité jusqu'à 8.
- **Il fait le bruit d'un moteur ?** Oui, le son du jeu (voir Limites connues) ; les zombies, eux, ne l'entendent
  qu'à 4 cases.
- **Puis-je retirer le mod ?** Voir [Compatibilité](#compatibilité).

## Signaler un bug

Donner : la version du jeu, la version du mod, la liste des mods actifs, et les lignes autour de l'erreur dans
`~/Zomboid/console.txt` (lignes `[RayGenerator]` en mode `-debug`). Essayer d'abord avec ce mod seul.

## Pour développer

| Dossier / fichier | Rôle |
|---|---|
| `mod/` | le mod tel que le jeu le lit (`Contents/mods/RayGenerator/42/…`, `workshop.txt`, `preview.png`) |
| `dev/modele/modele_jeu.py` | modèle « Le Bocal » dans le repère du jeu et texture usée (`make_energie.py` = constructeur du choix) |
| `make_assets.py` | icônes, textures de la cellule et de la revue, affiche, aperçu, son, images du README |
| `dev/test_raygen.lua` | banc d'essai hors jeu |
| `docs/plan_0.1.md` | les choix de la 0.1.0 et leurs raisons |

Régénérer : `python3 -I -B dev/modele/modele_jeu.py` puis `python3 -I -B make_assets.py`. Vérifier que le
constructeur rend bien le choix du joueur : `python3 -I -B dev/modele/modele_jeu.py --verifier=<dossier>` (écrit
`copie_v1.x` et `tex_copie_v1.png`, identiques octet pour octet au choix). Tests : `lua dev/test_raygen.lua` et
`lua dev/test_raygen.lua --mutations`. Carte : `pz_where.py --list ElectricianTools ToolStoreBooks --json` puis
`pz_map.py --from-where … --overview` (skill pz-mod-docs). Installer : lien symbolique
`~/Zomboid/Workshop/RayGenerator` → `mod/`.

## Sources et outils

Tout ce sur quoi le mod s'appuie. Quand les sources se contredisent, c'est le code du jeu qui a raison.

### Ressources de tiers incluses

Aucune : modèle, textures, icônes, affiche et son sont générés par les scripts du dépôt. La cellule et la revue au
sol réutilisent les maillages du jeu `WorldItems/Battery` et `WorldItems/Magazine`.

### Code du jeu (42.22.2)

| Comportement | Vérifié dans |
|---|---|
| Objet générateur → `IsoGenerator` au sol | `IsoGridSquare.AddWorldInventoryItem`, `IsoGenerator.<init>`, `setInfoFromItem` |
| Type d'objet retrouvé par la tuile ; bruit, usure | `IsoGenerator.getGeneratorSpriteToType`, `getGeneratorItemType`, `update` |
| Générateurs de la carte → tuile `_0` | `media/lua/server/Map/MapObjects/MOGenerator.lua` |
| Carton de 12 (0.2.0) : colis générique, double-clic, déballage | `Base.BatteryBox` (`media/scripts/generated/items/normal.txt` : `Icon = Parcel_Small_Food`, `WorldStaticModel = Parcel_Food_Small`, `DoubleClickRecipe`) ; `UnpackBox12` et `UnpackBoxOfAdhesiveBandages` (`media/scripts/generated/recipes/recipes_packing.txt` : `UnPackBox_Small`, 50, `CanBeDoneInDark`) |
| L'usine de radios et ses pièces (0.2.0) | `RadioFactoryComponents` (`media/lua/server/Items/ProceduralDistributions.lua`, 4 tirages) tirée par `radiofactory`, `radiostorage` et `radioshipping` (`Distributions.lua`) ; pièces de la carte lues par `pz_where.py` : 1 usine (Louisville), 3 pièces d'expédition |
| Réservoir 10, `setFuel` borné et envoyé | `IsoGenerator.getMaxFuel`, `setFuel`, `syncIsoObjectReceive` |
| Fumées toxiques | `IsoGenerator.setActivated`, `update`, `IsoGameCharacter.updateInternal` |
| Lien tuile → modèle 3D | `GameWindow.initShared`, `SpriteModelManager.init`, `SpriteModels.fromScriptManager`, `BaseScriptObject.getScriptObjectName`, `SpriteModelsFile$Tileset.initSprites` |
| Sons du générateur | `IsoGenerator.getSoundPrefix`, `PropertyContainer.set`, `TilePropertyAliasMap` |
| Menu du générateur | `ISWorldObjectContextMenuLogic.doGeneratorMenu`, `media/lua/client/ISUI/ISWorldObjectContextMenu.lua` |
| Actions en multijoueur | `LuaTimedActionNew.complete`, `NetTimedAction.set/parse`, `PZNetKahluaTableImpl.save` |
| Recherche d'objets par type complet | `ItemContainer.compareType` |
| Butin | `media/lua/server/Items/ProceduralDistributions.lua`, `Distributions.lua` |
| Ingrédients | `media/scripts/generated/items/normal.txt`, `drainable.txt` |
| Une phrase absente dans la langue du joueur reste en anglais ; `ES_MX` et `ES_CL` n'ont pas de langue de base (d'où la copie de `ES`) ; `Mod.json` traduit la description du `mod.info` dans la liste des mods ; un `language.json` dans un mod remplacerait la langue du jeu (le mod n'en a pas) | `Translator.forLanguageStack`, `Translator.tryFillMapFromFile`, `Translator.readModTranslation` (appelé par `ChooseGameInfo.readModInfoAux`), `LanguageFile` (clé `base`), `Languages.loadTranslateDirectory` ; `media/lua/shared/Translate/*/language.json` (aucun n'a de `base`) |
| Le jeu charge lui-même ses polices selon la langue ; la police chinoise (la même que pour le chinois traditionnel, « Noto Sans TC », 15 862 caractères) n'a pas une partie des caractères simplifiés, qui ne sont pas dessinés | `TextManager.Init`, `TextManager.getFontFilePath`, `AngelCodeFont.render` ; `media/fonts/CN/fonts.txt`, `media/fonts/CN/1x/zomboidSmallChinese.fnt`, `media/fonts/RU/fonts.txt` |
| Noms du jeu repris dans les traductions (objets, compétences, artisanat, options, « option de partie ») et registre de chaque langue (tutoiement, guillemets, point décimal) | `media/lua/shared/Translate/ES/`, `PTBR/`, `RU/`, `CN/` (`ItemName.json`, `IG_UI.json`, `Sandbox.json`, `UI.json`, `ContextMenu.json`) |

### Documentation et outils de la communauté

| Source | Rôle pour ce mod |
|---|---|
| Umbrella (stubs EmmyLua 42.22) | chaque méthode Lua appelée par le mod |
| pz-scripts-data | clés des scripts d'objets et de recettes |

### Mods d'autres auteurs étudiés

| Mod (numéro Workshop) | Ce qui a servi |
|---|---|
| Plysken Solar Revolution | idée : un `IsoGenerator` de mod réglé par Lua (lu dans la recherche `E_energie.md`, rien de repris) |

### Outils

| Outil | Rôle |
|---|---|
| `dev/modele/modele_jeu.py`, `make_energie.py`, `preview_model.py` | modèle, texture, rendus |
| `make_assets.py` | images et son |
| `dev/test_raygen.lua` | banc d'essai |
| `KnoxVisitor-RayGun/dev/jdis.py` | lecture du code du jeu (jar), sans décompilateur |
| skill pz-mod-docs : `pz_where.py`, `loot_chance.py`, `pz_map.py`, `pz_style.py`, `check_readme.py` | où trouver, chances, carte (fichiers de carte du jeu), style des textures, contrôle du README |
| `check_translations.py` (skill `pz-mod-docs`) | contrôle des traductions : dans chaque langue, mêmes clés, paramètres (`%1`, `%%`) et balises que EN, JSON valide sans clé en double, textes restés en anglais, caractères absents des polices du jeu (`--game`) |

### Recherches

- `docs/plan_0.1.md` : choix de la 0.1.0.
- Recherche moteur sur les générateurs (`E_energie.md`, série Knox Visitor) et repère des modèles de la soucoupe
  (`docs/soucoupe.md`, dépôt KnoxVisitor, branche `v0.1/soucoupe`).
- **Histoire de la série** (01/12/2026) : la bible de l'histoire de la série Knox Visitor et sa relecture, faites
  par des agents et validées par le joueur (hors dépôt). Elles fixent la règle des textes : une seule promesse des
  années 50 et deux constructeurs (les bricoleurs et les visiteurs), rien de repris d'un film, d'une série, d'un
  livre ou d'un jeu. Les textes de la 0.1.2 en viennent.
- **La commande 58-K** (0.2.0) : étape 7 de la feuille de route de cette histoire : « une caisse de cellules à
  l'usine de radios de Louisville, le seul bâtiment de ce type sur la carte » ; dans la série, c'est la commande
  permanente de cellules de l'armée. Le carton se comprend seul : il ne nomme aucun autre mod.

### Tests en jeu

Rien encore : voir [CHANGELOG.md](CHANGELOG.md) (0.2.0 : le carton 58-K à l'usine de radios ⏳). Fichier à lire
après un test : `~/Zomboid/console.txt`.

### Droits

© 2026 fb1cc8d3. Tous droits réservés (dépôt privé). Rien n'est repris d'une marque, d'un film ou d'un jeu.
Project Zomboid est un jeu de The Indie Stone ; ce mod n'est pas officiel.
