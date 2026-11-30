#!/usr/bin/env python3
"""Ray Generator 0.1 : le modèle 3D « Le Bocal » (copie V1 choisie par le joueur) mis dans le repère du jeu,
et sa texture usée (style vanilla : couleurs ternes, grain, salissures). Python standard seulement.

    python3 -I -B dev/modele/modele_jeu.py [--verifier=<dossier>]

1. Construit « copie 1 » avec make_energie.py (copie du constructeur du choix, même dossier). Avec --verifier, écrit
   aussi copie_v1.x / tex_copie_v1.png dans <dossier> pour les comparer octet pour octet au fichier choisi.
2. Tourne la scène d'un quart de tour : le rendu choisi est vu du sud-ouest, la caméra du jeu regarde du sud-est
   (même calcul que la soucoupe de Knox Visitor, dev/soucoupe/decoupe_soucoupe.py, branche v0.1/soucoupe).
3. Repère des fichiers .x du jeu : +X = ouest, +Y = haut, +Z = sud (miroir en X, ordre des sommets inversé).
   Origine au sol, au centre de la case : le jeu dessine le modèle au centre de la case de l'objet.
4. Écrit media/models_X/RayGenerator/RayGenerator.x et media/textures/RayGenerator/RayGenerator.png (256 x 256).

Texture : celle du constructeur, puis vieillie pour coller au jeu (règle du joueur : style vanilla, mat, usé) :
saturation et contraste baissés, colonnes vides remplies de gris, grain fin, taches de crasse et de rouille à
moyenne échelle, éclats de peinture sur le rouge. Contrôle : skill pz-mod-docs, scripts/pz_style.py.
"""
import importlib.util, math, os, random, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
MEDIA = os.path.join(ROOT, "mod", "Contents", "mods", "RayGenerator", "42", "media")
NAME = "RayGenerator"


def load_builder():
    spec = importlib.util.spec_from_file_location("make_energie", os.path.join(HERE, "make_energie.py"))
    ME = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ME)
    return ME


def to_world(p):
    """Constructeur (X est, Y haut, Z sud ; vu du sud-ouest) -> monde (est, haut, sud) après un quart de tour :
    le côté tourné vers le sud-ouest regarde le sud-est (caméra du jeu)."""
    x, y, z = p
    return (z, y, -x)


def to_file(p):
    """Monde (est, haut, sud) -> repère .x du jeu (+X ouest, +Y haut, +Z sud) : un miroir en X."""
    e, y, s = p
    return (-e, y, s)


# ---------------------------------------------------------------- texture usée
def hash_noise(x, y, seed):
    h = (x * 374761393 + y * 668265263 + seed * 2147483647) & 0xFFFFFFFF
    h = ((h ^ (h >> 13)) * 1274126177) & 0xFFFFFFFF
    return ((h ^ (h >> 16)) & 0xFFFF) / 65535.0


def value_noise(x, y, cell, seed):
    gx, gy = x / cell, y / cell
    x0, y0 = int(math.floor(gx)), int(math.floor(gy))
    fx, fy = gx - x0, gy - y0
    fx, fy = fx * fx * (3 - 2 * fx), fy * fy * (3 - 2 * fy)
    a = hash_noise(x0, y0, seed); b = hash_noise(x0 + 1, y0, seed)
    c = hash_noise(x0, y0 + 1, seed); d = hash_noise(x0 + 1, y0 + 1, seed)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy


def lum(c):
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def weather(img, b, ME):
    """Vieillit la texture du constructeur. Matières lumineuses (bocal, ampoule) : moins ternies."""
    cols = {}
    for name, (c0, w) in b.col.items():
        for c in range(c0, c0 + w):
            cols[c] = name
    glow = {"lueur", "bocal"}
    out = []
    for y, row in enumerate(img):
        nrow = []
        for x, p in enumerate(row):
            mat = cols.get(x // ME.COLW)
            r, g, bl = p[0], p[1], p[2]
            if mat is None:                        # colonne vide : gris sale (jamais vue sur le modèle)
                r = g = bl = 92
            L = lum((r, g, bl))
            sat_k = 0.92 if mat in glow else 0.60  # moins saturé (la lueur verte reste vive)
            r, g, bl = (L + (c - L) * sat_k for c in (r, g, bl))
            con_k = 0.85 if mat in glow else 0.66  # moins de contraste, noirs relevés
            mid = 112.0
            r, g, bl = (mid + (c - mid) * con_k + 6 for c in (r, g, bl))
            # crasse à moyenne échelle (taches brunes) et grain fin
            n1 = value_noise(x, y, 14, 3)
            n2 = value_noise(x, y, 5, 7)
            dirt = max(0.0, n1 * 0.75 + n2 * 0.25 - 0.45) * (0.55 if mat in glow else 0.9)
            tint = (96, 82, 62)
            r, g, bl = (c * (1 - dirt) + t * dirt for c, t in zip((r, g, bl), tint))
            if mat == "rouge" and value_noise(x, y, 3, 11) > 0.80:   # éclats de peinture : métal gris
                r, g, bl = (c * 0.35 + 118 * 0.65 for c in (r, g, bl))
            if mat in ("chrome", "gris") and value_noise(x, y, 6, 13) > 0.70:  # piqûres de rouille
                k = (value_noise(x, y, 6, 13) - 0.70) / 0.30 * 0.55
                r, g, bl = (c * (1 - k) + t * k for c, t in zip((r, g, bl), (122, 78, 52)))
            gr = (hash_noise(x, y, 21) - 0.5) * 22
            nrow.append(tuple(max(0, min(255, int(round(c + gr)))) for c in (r, g, bl)) + (255,))
        out.append(nrow)
    return out


def main():
    ME = load_builder()
    title, mf, fn = ME.VARIANTS[("copie", "1")]
    verif = [a.split("=", 1)[1] for a in sys.argv[1:] if a.startswith("--verifier=")]
    if verif:
        os.makedirs(verif[0], exist_ok=True)
        ME.make("copie", "1", verif[0])
    b = ME.Builder(mf("1"))
    fn(b)
    N = ME.normals(b.V, b.F)
    UV = ME.compute_uv(b, N)
    V = [to_file(to_world(p)) for p in b.V]
    Nf = [to_file(to_world(n)) for n in N]
    F = [(a, c, bb) for a, bb, c in b.F]          # miroir : ordre des sommets inversé
    # contrôle : faces vers l'extérieur (volume signé positif), rien sous le sol, tient dans sa case
    vol = 0.0
    for a, bb, c in F:
        pa, pb, pc = V[a], V[bb], V[c]
        vol += ME.dot(pa, ME.cross(pb, pc)) / 6.0
    xs = [p[0] for p in V]; ys = [p[1] for p in V]; zs = [p[2] for p in V]
    assert vol > 0, "volume signé négatif"
    assert min(ys) >= -1e-9 and max(abs(v) for v in xs + zs) < 0.5, "sort de la case"
    os.makedirs(os.path.join(MEDIA, "models_X", NAME), exist_ok=True)
    os.makedirs(os.path.join(MEDIA, "textures", NAME), exist_ok=True)
    ME.write_x(os.path.join(MEDIA, "models_X", NAME, NAME + ".x"), V, F, Nf, UV, NAME, NAME)
    tex = weather(ME.texture(b), b, ME)
    ME.write_png(os.path.join(MEDIA, "textures", NAME, NAME + ".png"), tex)
    print("%s (%s) : %d sommets, %d triangles, volume %.4f m3 ; ouest-est %+.3f..%+.3f, haut 0..%.3f, nord-sud %+.3f..%+.3f"
          % (NAME, title, len(V), len(F), vol, min(xs), max(xs), max(ys), min(zs), max(zs)))


if __name__ == "__main__":
    main()
