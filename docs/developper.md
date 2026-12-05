# Pour développer

## Organisation du dépôt

| Dossier / fichier | Rôle |
|---|---|
| `mod/` | le mod tel que le jeu le lit (`Contents/mods/RayGenerator/42/…`, `workshop.txt`, `preview.png`) |
| `mod/.../42/media/scripts/RayGenerator/RGEN_{Items,Models,Recipes,Sounds}.txt` | objets, modèle et lien à la tuile, recettes, son |
| `mod/.../42/media/lua/shared/RayGenerator/RGEN_Core.lua` | réglages et calculs communs |
| `mod/.../42/media/lua/shared/TimedActions/RayGenerator/RGEN_InsertCellsAction.lua` | action « Insérer des cellules », essence refusée |
| `mod/.../42/media/lua/server/RayGenerator/RGEN_Server.lua` | fumées, charge protégée (serveur et solo) |
| `mod/.../42/media/lua/server/RayGenerator/RGEN_Loot.lua` | butin et multiplicateur |
| `mod/.../42/media/lua/client/RayGenerator/RGEN_Client.lua` | menu, fenêtre d'infos |
| `mod/.../42/media/sandbox-options.txt` | options de partie (page « Knox Ray Generator ») |
| `dev/modele/modele_jeu.py` | modèle « Le Bocal » dans le repère du jeu et texture usée (`make_energie.py` = constructeur du choix, `preview_model.py` = rendus) |
| `make_assets.py` | icônes, textures de la cellule et de la revue, affiche, son, images du README |
| `dev/test_raygen.lua` | banc d'essai hors jeu (`essais.md`) |
| `docs/` | cette documentation (index : [`README.md`](README.md)) ; images dans `docs/images/`, vignettes de la série dans `docs/images/serie/` (faites par `serie_sync.py`) |

## Installer pour développer

Lien symbolique `~/Zomboid/Workshop/RayGenerator` → `mod/` du dépôt ; puis cocher « Knox Ray Generator » dans les mods.

## Régénérer

```sh
python3 -I -B dev/modele/modele_jeu.py     # modèle et texture usée
python3 -I -B make_assets.py               # icônes, textures, affiche, son, images du README
```

Vérifier que le constructeur rend bien le choix du joueur : `python3 -I -B dev/modele/modele_jeu.py --verifier=<dossier>`
(écrit `copie_v1.x` et `tex_copie_v1.png`, identiques octet pour octet au choix).

Tests : `lua dev/test_raygen.lua` et `lua dev/test_raygen.lua --mutations` (`essais.md`).

Cartes (skill pz-mod-docs) : `pz_where.py --list ElectricianTools ToolStoreBooks --json` puis
`pz_map.py --from-where … --overview`. Chances par meuble : `loot_chance.py --mod-loot <RGEN_Loot.lua> --item <objet>
--scripts <dossier scripts du mod>`.

Les trois cartes de `docs/images/` sont faites par `pz_map.py` (skill pz-mod-docs, hors dépôt), chacune en deux
langues : en français (`x.png`) pour `README.fr.md` et docs/, en anglais (`x.en.png`) pour `README.md` ; mêmes
points, seuls les libellés changent. Depuis la racine du dépôt (vérifié le 05/12/2026 : ces commandes refont à
l'octet près les images du dépôt).

`ou_trouver` : les 9 exemples que `pz_map.py --from-where where.json` choisit (une adresse par pièce et par ville, à
tour de rôle ; 9 par défaut) sont repassés un par un avec `--point`, dans le même ordre, pour remplacer les noms
internes des pièces (`electronicstore`, `toolstore`) par de vrais libellés. Les coordonnées se lisent dans la légende
de la carte faite avec `--from-where`, ou dans les `examples` de `where.json`.

```sh
S=<dossier du skill pz-mod-docs>/scripts
# magasins d'électronique et quincailleries : d'où viennent les 9 points
python3 -I -B $S/pz_where.py --list ElectricianTools ToolStoreBooks --json > where.json
python3 -I -B $S/pz_map.py --from-where where.json --overview --out ou_trouver_brut.png   # légende = noms des pièces
# les mêmes points, avec leurs libellés
python3 -I -B $S/pz_map.py --overview --lang fr --out docs/images/ou_trouver.png \
 --point "13414,1478,Magasin d'électronique" --point "13279,1882,Quincaillerie" \
 --point "6191,5359,Magasin d'électronique" --point "10880,9617,Quincaillerie" \
 --point "2015,6392,Magasin d'électronique" --point "7445,8352,Quincaillerie" \
 --point "442,9794,Magasin d'électronique" --point "8178,11294,Quincaillerie" \
 --point "7293,8347,Magasin d'électronique"
python3 -I -B $S/pz_map.py --overview --lang en --out docs/images/ou_trouver.en.png \
 --point "13414,1478,Electronics store" --point "13279,1882,Tool store" \
 --point "6191,5359,Electronics store" --point "10880,9617,Tool store" \
 --point "2015,6392,Electronics store" --point "7445,8352,Tool store" \
 --point "442,9794,Electronics store" --point "8178,11294,Tool store" \
 --point "7293,8347,Electronics store"
# l'usine de radios et les deux autres pièces d'expédition de radios (une couleur par type)
python3 -I -B $S/pz_map.py --overview --by-label --width 900 --lang fr --out docs/images/usine_radios.png \
 --point "12552,3700,Usine de radios" --point "12021,7134,Expédition de radios" --point "15595,2786,Expédition de radios"
python3 -I -B $S/pz_map.py --overview --by-label --width 900 --lang en --out docs/images/usine_radios.en.png \
 --point "12552,3700,Radio factory" --point "12021,7134,Radio shipping" --point "15595,2786,Radio shipping"
# plan de l'usine
python3 -I -B $S/pz_map.py --span 300x200 --lang fr --out docs/images/usine_radios_plan.png \
 --point "12552,3700,Usine de radios de Louisville"
python3 -I -B $S/pz_map.py --span 300x200 --lang en --out docs/images/usine_radios_plan.en.png \
 --point "12552,3700,Louisville radio factory"
```

`where.json` et `ou_trouver_brut.png` sont des fichiers de travail : ne pas les versionner.

Bandeau de la série dans les deux README : `serie_sync.py KnoxVisitor-RayGenerator` (skill pz-mod-docs), puis
`serie_sync.py --check KnoxVisitor-RayGenerator`. Ne pas écrire le bandeau à la main.

## Image Workshop (`mod/preview.png`)

Carré 512 × 512 au style de la série Knox (gabarit B, réclame pulp de 1954), comme les bannières des README. Il est
fait par `make_bannieres.swift`, l'outil de bannières du skill `pz-mod-docs` de l'auteur (hors dépôt), à partir de
l'image du mod : `CARRES=1 <binaire> <sortie>`, lancé depuis le dossier du script (il charge ses polices), puis
`B/<clé>_512.png` copié en `mod/preview.png`. Les scripts d'images du dépôt ne l'écrivent pas.
