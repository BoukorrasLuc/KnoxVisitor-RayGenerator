# Essais

Les résultats, version par version, sont dans [`../CHANGELOG.md`](../CHANGELOG.md) (✅ vu en jeu, ❌ problème vu en
jeu, ⏳ pas encore testé). Ici : comment le mod est contrôlé, et ce qui reste à voir en jeu.

## Banc d'essai hors jeu

`dev/test_raygen.lua` (Lua 5.4 ou plus) :

```sh
lua dev/test_raygen.lua               # les cas, en solo, sur un serveur et chez un joueur
lua dev/test_raygen.lua --mutations   # chaque mutation du code du mod doit faire échouer le banc
```

- Un « jeu simulé strict » : chaque machine (solo, serveur, joueur) a son propre environnement Lua, avec seulement les
  fonctions du jeu dont le mod se sert (vérifiées dans Umbrella et le jar 42.22.2) ; toute autre variable globale lue
  est une erreur. Comme dans Kahlua : pas de `next`, pas de `math.random`.
- Le dossier `server/` est chargé aussi chez le joueur (comme dans le jeu), le dossier `client/` jamais sur le
  serveur. L'envoi d'une action au serveur imite `NetTimedAction` (42.22.2) : le joueur lit les champs nommés comme
  les paramètres de `new`, le serveur rappelle `new` avec ces valeurs puis `complete` (jamais `isValid`).
- 11 cas (0.2.2), dont le Cœur du Visiteur dans le même bâtiment (option de Knox Visitor active, coupée, remise ;
  avec un générateur à essence en plus), le carton (double-clic = déballer, 1 → 12, action du jeu ; icône et modèle du jeu prouvés par
  les scripts du jeu ; butin à l'usine seulement) et les fichiers de langue (chaque langue comparée à EN fichier par
  fichier, chaque clé du code Lua, chaque recette, objet et option dans les 8 dossiers, un `Mod.json` avec la
  description). Mutations : 36 attrapées sur 36.

## Autres contrôles

| Contrôle | Commande |
|---|---|
| Traductions : mêmes clés, paramètres (`%1`, `%%`) et balises que EN, JSON valide sans clé en double, textes restés en anglais, caractères absents des polices du jeu | `check_translations.py . --game "<dossier Java du jeu>"` (skill pz-mod-docs) |
| README et docs : sections, liens, images, noms en jeu, version, bandeau de la série | `check_readme.py .` (skill pz-mod-docs) |
| Fonctions Lua sous la limite de 200 variables locales de Kahlua | `kahlua_limits.py` (skill pz-mod-docs) |

Contrôles de la 0.2.2 : banc 11 cas TOUT OK ; mutations 36 / 36 ; `kahlua_limits.py` et `check_readme.py` : voir le
CHANGELOG. Contrôles de la 0.2.1 : `check_translations.py` 0 erreur ; banc 10 cas TOUT OK ; mutations 33 / 33 ;
`check_readme.py` 0 erreur.

## Essais en jeu

Lancer le jeu avec `-debug`. Fichier à lire après un essai : `~/Zomboid/console.txt` (lignes `[RayGenerator]`).

| Point | État |
|---|---|
| Le mod se charge sans erreur avec les autres mods de la série | ✅ 0.1.0 (2026-12-01) ; ✅ 0.2.1 (2026-12-04) |
| « Insérer des cellules » avec 1 cellule : 0,50 sur 10, soit 5 % (option à 20) ; charge gardée après rechargement | ✅ 2026-12-04, solo |
| Le modèle 3D s'affiche à la place du générateur rouge, bien tourné (cadrans à gauche, batterie à droite) | ⏳ |
| La recette apparaît après la revue ; elle marche avec le groupe électrogène en main, ou posé au sol à côté du personnage (`CanBeDoneFromFloor`) ; où arrive le générateur fabriqué (mains ou sol) | ⏳ |
| Poser, brancher, allumer : la maison a le courant ; ramasser rend un générateur à rayons avec sa charge | ✅ poser, brancher, allumer, courant (2026-12-05, multijoueur local, serveur dédié) ; ⏳ ramasser |
| « Insérer des cellules » : 5 cellules, « Remplir » ; cellules prises dans un sac ; plein = grisé | ✅ 20 cellules, de 0 à 100 % (2026-12-05, multijoueur local) ; ⏳ le reste |
| Pas de « Ajouter du carburant » avec un bidon d'essence en main | ⏳ |
| Allumé dans la maison : pas de fumées (pas de fatigue qui monte), fenêtre d'infos sans avertissement | ⏳ |
| Zombies : ne viennent pas de loin au bruit | ⏳ |
| Recettes des cellules (pile, batterie de voiture) | ⏳ |
| Avec Knox Retro Ray Gun : ses cellules dans le menu | ⏳ |
| Avec Knox Visitor : 1 à 2 Cellules à rayons dans la caisse K-7 | ⏳ |
| Avec Knox Visitor : un générateur à rayons et un Cœur du Visiteur allumés dans la même maison : pas de fumées (pas de fatigue qui monte), fenêtre d'infos sans avertissement (corrigé en 0.2.2, `technique.md` § 11) | ✅ bâtiment pas toxique d'après le serveur (2026-12-05, multijoueur local) ; ⏳ fatigue et fenêtre d'infos |
| Le carton 58-K à l'usine de radios de Louisville (12552, 3700) ; double-clic = 12 cellules ; au sol, l'aspect d'un colis | ⏳ (usine visitée le 2026-12-04, pas de carton trouvé : ≈ 9,3 % par meuble, pas encore un problème) |
| Le nom « Knox Ray Generator » dans la liste des mods et sur la page d'options ; l'infobulle du générateur ; le nom de l'option « Accepter les cellules du Knox Retro Ray Gun » ; la description dans la liste des mods | ⏳ |
| Langues : Español (España) puis Español (México), Português (Brasil), Russian, Chinese (Simplified) : noms, infobulles, menus, options de partie, description traduite (en chinois, des caractères peuvent manquer, comme dans les menus du jeu) | ⏳ |
| Ajouter le mod à une partie existante ; retirer le mod (le générateur posé devient un générateur rouge) | ⏳ |
| Multijoueur (Héberger + un deuxième ordinateur) : `multijoueur.md` ; un autre joueur voit les mêmes meubles (butin du serveur) | ⏳ |
