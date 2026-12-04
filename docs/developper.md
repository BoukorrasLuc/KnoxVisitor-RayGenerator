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
| `make_assets.py` | icônes, textures de la cellule et de la revue, affiche, aperçu, son, images du README |
| `dev/test_raygen.lua` | banc d'essai hors jeu (`essais.md`) |
| `docs/` | cette documentation (index : [`README.md`](README.md)) ; images dans `docs/images/`, vignettes de la série dans `docs/images/serie/` (faites par `serie_sync.py`) |

## Installer pour développer

Lien symbolique `~/Zomboid/Workshop/RayGenerator` → `mod/` du dépôt ; puis cocher « Knox Ray Generator » dans les mods.

## Régénérer

```sh
python3 -I -B dev/modele/modele_jeu.py     # modèle et texture usée
python3 -I -B make_assets.py               # icônes, textures, affiche, aperçu, son, images du README
```

Vérifier que le constructeur rend bien le choix du joueur : `python3 -I -B dev/modele/modele_jeu.py --verifier=<dossier>`
(écrit `copie_v1.x` et `tex_copie_v1.png`, identiques octet pour octet au choix).

Tests : `lua dev/test_raygen.lua` et `lua dev/test_raygen.lua --mutations` (`essais.md`).

Cartes (skill pz-mod-docs) : `pz_where.py --list ElectricianTools ToolStoreBooks --json` puis
`pz_map.py --from-where … --overview`. Chances par meuble : `loot_chance.py --mod-loot <RGEN_Loot.lua> --item <objet>
--scripts <dossier scripts du mod>`.

Bandeau de la série dans les deux README : `serie_sync.py KnoxVisitor-RayGenerator` (skill pz-mod-docs), puis
`serie_sync.py --check KnoxVisitor-RayGenerator`. Ne pas écrire le bandeau à la main.
