"""Génère les images et le son du mod Ray Generator (Python standard, sans dépendance).

Usage (après dev/modele/modele_jeu.py, dont il utilise le modèle 3D et sa texture usée) :
    python3 -I -B make_assets.py

Produit :
- icônes 32x32 (media/textures/Item_RGEN_*.png) : le générateur est rendu depuis son modèle 3D, vu par la caméra
  du jeu ; la cellule et la revue sont dessinées ;
- textures 3D de la cellule et de la revue au sol (media/textures/RayGenerator/*.png), dessinées sur la
  disposition des textures du jeu (pile, magazine) dont elles réutilisent les maillages ;
- icon.png (64x64) et poster.png (512x512) du mod (mod/preview.png, image Workshop : bannieres du skill,
  voir docs/developper.md) ;
- le son media/sound/RGEN_CellsIn.wav ;
- les images du README (docs/images/).
Style : celui du jeu (couleurs ternes, usées), comme la texture du modèle ; contrôle avec pz_style.py du skill.
"""
import math, os, random, struct, sys, wave, zlib

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "dev", "modele"))  # python3 -I n'ajoute pas le dossier du script
from preview_model import parse_x, read_png, render  # noqa: E402

MOD = os.path.join(HERE, "mod", "Contents", "mods", "RayGenerator")
V42 = os.path.join(MOD, "42")
MEDIA = os.path.join(V42, "media")
TEX = os.path.join(MEDIA, "textures")
SND = os.path.join(MEDIA, "sound")
DOC = os.path.join(HERE, "docs", "images")


def write_png(path, img):
    h, w = len(img), len(img[0])
    raw = b"".join(b"\x00" + bytes(c for p in row for c in p) for row in img)
    def chunk(t, d):
        return struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d) & 0xFFFFFFFF)
    with open(path, "wb") as f:
        f.write(b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", w, h, 8, 6, 0, 0, 0))
                + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b""))


# ---------------------------------------------------------------- couleurs ternes (style du jeu)
OUT = (38, 36, 34, 255)          # contour des icônes
RED = (150, 58, 50, 255)         # rouge usé
RED_D = (98, 40, 36, 255)
STEEL = (150, 150, 146, 255)     # chrome terni
STEEL_D = (96, 96, 94, 255)
STEEL_L = (190, 188, 180, 255)
GLASS = (122, 156, 112, 255)     # verre verdâtre
GLASS_L = (172, 200, 150, 255)
GLASS_D = (76, 104, 72, 255)
AMBER = (196, 160, 96, 255)
PAPER = (206, 196, 168, 255)
NAVY = (52, 58, 78, 255)


def put(img, x, y, c):
    if 0 <= y < len(img) and 0 <= x < len(img[0]):
        img[y][x] = c


def rect(img, x0, y0, x1, y1, c):
    for y in range(y0, y1):
        for x in range(x0, x1):
            put(img, x, y, c)


def ellipse(img, cx, cy, rx, ry, c):
    for y in range(int(cy - ry) - 1, int(cy + ry) + 2):
        for x in range(int(cx - rx) - 1, int(cx + rx) + 2):
            if ((x + 0.5 - cx) / rx) ** 2 + ((y + 0.5 - cy) / ry) ** 2 <= 1:
                put(img, x, y, c)


def shade(c, k):
    return tuple(max(0, min(255, int(v * k))) for v in c[:3]) + (255,)


def grain(img, amount, seed, only_opaque=True):
    rnd = random.Random(seed)
    for y, row in enumerate(img):
        for x, p in enumerate(row):
            if p[3] or not only_opaque:
                d = rnd.uniform(-amount, amount)
                row[x] = tuple(max(0, min(255, int(c + d))) for c in p[:3]) + (p[3],)
    return img


def outline(img, color=OUT):
    h, w = len(img), len(img[0])
    out = [row[:] for row in img]
    for y in range(h):
        for x in range(w):
            if img[y][x][3] == 0:
                for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    xx, yy = x + dx, y + dy
                    if 0 <= xx < w and 0 <= yy < h and img[yy][xx][3]:
                        out[y][x] = color
                        break
    return out


def downscale(img, k):
    n = len(img) // k
    out = []
    for y in range(n):
        row = []
        for x in range(len(img[0]) // k):
            acc = [0, 0, 0]; a = 0
            for j in range(k):
                for i in range(k):
                    p = img[y * k + j][x * k + i]
                    if p[3]:
                        a += p[3]
                        for c in range(3):
                            acc[c] += p[c] * p[3]
            row.append((0, 0, 0, 0) if a == 0 else tuple(acc[c] // a for c in range(3))
                       + ((255 if a // (k * k) > 110 else 0),))
        out.append(row)
    return out


# ---------------------------------------------------------------- rendu du modèle, caméra du jeu
SENTINEL = (255, 0, 254)


def game_view(elev=30.0):
    """Repère des .x du jeu (+X ouest, +Y haut, +Z sud) -> écran (x droite, y bas, profondeur vers l'œil).
    Caméra du jeu au sud-est, qui regarde le nord-ouest, 30 degrés au-dessus de l'horizon."""
    s2 = 1 / math.sqrt(2)
    ce, se = math.cos(math.radians(elev)), math.sin(math.radians(elev))
    ne = (-s2, 0.0, -s2)       # écran droite = nord-est (est = -X, nord = -Z)
    sev = (-s2, 0.0, s2)       # vers la caméra (sud-est), à l'horizontale
    down = tuple(-u * ce + v * se for u, v in zip((0.0, 1.0, 0.0), sev))
    eye = tuple(v * ce + u * se for u, v in zip((0.0, 1.0, 0.0), sev))
    return (ne, down, eye)


def render_model(size, fill=0.92):
    mesh = parse_x(os.path.join(MEDIA, "models_X", "RayGenerator", "RayGenerator.x"))
    tex = read_png(os.path.join(TEX, "RayGenerator", "RayGenerator.png"))
    view = game_view()
    pts = [tuple(sum(view[i][k] * p[k] for k in range(3)) for i in range(3)) for p in mesh[0]]
    xs, ys = [p[0] for p in pts], [p[1] for p in pts]
    span = max(max(xs) - min(xs), max(ys) - min(ys))
    ext = ((max(xs) + min(xs)) / 2, (max(ys) + min(ys)) / 2, size * fill / span)
    img = render(mesh, tex, view, size, ext, bg=SENTINEL)
    return [[(0, 0, 0, 0) if c == SENTINEL else c + (255,) for c in row] for row in img]


def generator_icon(size=32):
    return outline(downscale(render_model(size * 6, fill=0.94), 6))


# ---------------------------------------------------------------- icônes dessinées
def cell_icon():
    """Cellule à rayons : cylindre de verre verdâtre terni, capuchons d'acier, bague rouge usée."""
    img = [[(0, 0, 0, 0)] * 32 for _ in range(32)]
    for y in range(4, 28):
        for x in range(11, 21):
            t = (x - 11) / 9
            k = 1.08 - 0.5 * abs(t - 0.3)
            if y < 8 or y > 23:
                c = shade(STEEL, k)
            elif 13 <= y <= 15:
                c = shade(RED, k)
            else:
                c = shade(GLASS, k)
            img[y][x] = c
    rect(img, 14, 2, 18, 4, STEEL_D)
    for y in range(9, 23):
        if y not in (13, 14, 15):
            put(img, 13, y, GLASS_L)
    for x in range(11, 21):
        put(img, x, 8, STEEL_D); put(img, x, 23, STEEL_D)
    return outline(grain(img, 9, 3))


def magazine_cover(w=52, h=64):
    """Couverture de revue de bricolage des années 50, papier jauni : bandeau rouge passé, titre, le générateur."""
    img = [[PAPER] * w for _ in range(h)]
    rect(img, 0, 0, w, 14, RED)
    rect(img, 3, 3, w - 3, 5, AMBER)                       # titre (traits : illisible à cette taille)
    rect(img, 6, 8, w - 6, 10, (222, 210, 182, 255))
    rect(img, 2, 16, w - 2, h - 8, (150, 156, 140, 255))   # fond de l'illustration
    gen = downscale(render_model(40 * 4, fill=0.95), 4)
    for y in range(40):
        for x in range(40):
            if gen[y][x][3]:
                put(img, x + (w - 40) // 2, y + 17, gen[y][x])
    rect(img, 2, h - 6, 20, h - 3, RED_D)
    for y in range(h):                                     # bords jaunis
        for x in range(w):
            d = min(x, y, w - 1 - x, h - 1 - y)
            if d < 3:
                img[y][x] = shade(img[y][x], 0.82 + 0.06 * d)
    return grain(img, 10, 5)


def magazine_texture():
    """64x64, disposition de textures/WorldItems/MagazineElectronics1.png : tranche à gauche (x 0-3),
    couverture (x 4-55), bord des pages à droite (x 56-63)."""
    img = [[RED_D] * 64 for _ in range(64)]
    cover = magazine_cover()
    for y in range(64):
        for x in range(52):
            img[y][4 + x] = cover[y][x]
    for x in range(56, 64):
        for y in range(64):
            img[y][x] = (200, 192, 170, 255) if x % 2 == 0 else (170, 162, 142, 255)
    return img


def magazine_icon():
    img = [[(0, 0, 0, 0)] * 32 for _ in range(32)]
    rect(img, 5, 2, 26, 30, PAPER)
    rect(img, 5, 2, 26, 8, RED)
    rect(img, 7, 4, 24, 5, AMBER)
    rect(img, 7, 9, 25, 27, (150, 156, 140, 255))
    gen = downscale(render_model(16 * 6, fill=0.95), 6)
    for y in range(16):
        for x in range(16):
            if gen[y][x][3]:
                put(img, 8 + x, 10 + y, gen[y][x])
    for y in range(3, 30):
        img[y][26] = (190, 182, 160, 255)
    return outline(grain(img, 8, 7))


def cell_texture():
    """64x128, disposition de textures/WorldItems/Battery.png : corps en haut (y 0-59), les deux bouts en bas
    (ellipses centrées en (11, 93) et (47, 93))."""
    img = [[(0, 0, 0, 255)] * 64 for _ in range(128)]
    for y in range(60):
        for x in range(64):
            k = 1.06 - 0.45 * abs(x - 22) / 42
            img[y][x] = shade(GLASS, k)
    rect(img, 0, 0, 64, 7, STEEL); rect(img, 0, 53, 64, 60, STEEL)
    rect(img, 0, 26, 64, 32, RED)
    rect(img, 8, 8, 11, 52, GLASS_L)
    rect(img, 0, 60, 64, 128, STEEL)
    ellipse(img, 11, 93, 10, 23, STEEL_D)
    ellipse(img, 11, 93, 6.5, 15, STEEL)
    ellipse(img, 47, 93, 17, 33, STEEL_D)
    ellipse(img, 47, 93, 12, 23, STEEL_L)
    ellipse(img, 47, 93, 5, 10, RED)
    return grain(img, 10, 9)


# ---------------------------------------------------------------- affiche et aperçu
def poster(N=512):
    """Mur de garage gris-vert, sol de béton, le générateur rendu avec la caméra du jeu, une ampoule verte."""
    rnd = random.Random(42)
    img = []
    for y in range(N):
        t = y / (N - 1)
        base = (86, 92, 84) if y < N * 0.62 else (118, 114, 106)
        img.append([shade(base + (255,), 0.85 + 0.25 * (1 - abs(t - 0.5))) for _ in range(N)])
    for _ in range(14):                                   # taches d'humidité
        cx, cy, r = rnd.randrange(N), rnd.randrange(int(N * 0.6)), rnd.randint(20, 70)
        for y in range(max(0, cy - r), min(N, cy + r)):
            for x in range(max(0, cx - r), min(N, cx + r)):
                d = math.hypot(x - cx, y - cy) / r
                if d < 1:
                    img[y][x] = shade(img[y][x], 1 - 0.12 * (1 - d))
    for y in range(int(N * 0.62) - 2, int(N * 0.62) + 2):
        for x in range(N):
            img[y][x] = (60, 60, 56, 255)
    gen = downscale(render_model(440 * 2, fill=0.9), 2)
    ox, oy = (N - len(gen)) // 2, N - len(gen) - 20
    gx, gy = ox + len(gen) // 2, oy + int(len(gen) * 0.08)   # lueur de l'ampoule, en haut du modèle
    for y in range(max(0, gy - 90), min(N, gy + 90)):
        for x in range(max(0, gx - 90), min(N, gx + 90)):
            a = max(0.0, 1 - math.hypot(x - gx, y - gy) / 90) ** 2 * 0.45
            if a > 0:
                p = img[y][x]
                img[y][x] = tuple(int(p[i] * (1 - a) + (150, 220, 130)[i] * a) for i in range(3)) + (255,)
    for y in range(len(gen)):                             # ombre au sol
        for x in range(len(gen[0])):
            if gen[y][x][3]:
                sy = oy + len(gen) - 6 + (y - len(gen)) // 6
                sx = ox + x + 18
                if 0 <= sy < N and 0 <= sx < N and y > len(gen) * 0.5:
                    img[sy][sx] = shade(img[sy][sx], 0.75)
    for y, row in enumerate(gen):
        for x, c in enumerate(row):
            if c[3] and 0 <= oy + y < N and 0 <= ox + x < N:
                img[oy + y][ox + x] = c
    return grain(img, 5, 11)


def downscale_rgb(img, k):
    n = len(img) // k
    return [[tuple(sum(img[k * y + j][k * x + i][c] for i in range(k) for j in range(k)) // (k * k) for c in range(4))
             for x in range(n)] for y in range(n)]


def scale_up(img, k):
    return [[p for p in row for _ in range(k)] for row in img for _ in range(k)]


# ---------------------------------------------------------------- son
SR = 44100


def save_wav(path, samples, gain=0.8):
    peak = max(1e-9, max(abs(v) for v in samples))
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(b"".join(struct.pack("<h", int(v / peak * gain * 32767)) for v in samples))


def clunk(seed, body=170.0, ring=1100.0, dur=0.12):
    """Pièce métallique qui se cale : choc grave, bruit d'impact, résonances de plaque (pas une note)."""
    rnd = random.Random(seed)
    out, ph = [], 0.0
    for i in range(int(SR * dur)):
        t = i / SR
        ph += 2 * math.pi * body * (1 + 1.5 * math.exp(-t * 60)) / SR
        metal = sum(math.sin(2 * math.pi * ring * p * t + p) / (k + 1) for k, p in enumerate((1.0, 2.76, 5.40)))
        out.append((0.9 * math.sin(ph) * math.exp(-t * 45) + 0.6 * rnd.uniform(-1, 1) * math.exp(-t * 300)
                    + 0.25 * metal * math.exp(-t * 70)) * min(1.0, (dur - t) / 0.01))
    return out


def hum_up(dur=0.5, seed=3):
    """Mise sous tension : bourdonnement grave (50 Hz et harmoniques) qui monte, un peu de grésillement."""
    rnd = random.Random(seed)
    out = []
    for i in range(int(SR * dur)):
        t = i / SR
        a = min(1.0, t / 0.25) * min(1.0, (dur - t) / 0.08)
        s = sum(math.sin(2 * math.pi * 50 * h * t) / h for h in (1, 2, 3, 5)) * 0.4
        out.append((s + 0.15 * rnd.uniform(-1, 1)) * a * 0.6)
    return out


def cells_in_sound():
    parts = [clunk(1), [0.0] * int(SR * 0.08), clunk(2, body=150, ring=980), [0.0] * int(SR * 0.05), hum_up()]
    return [v for p in parts for v in p]


# ---------------------------------------------------------------- tout générer
def main():
    for d in (TEX, os.path.join(TEX, "RayGenerator"), SND, DOC):
        os.makedirs(d, exist_ok=True)
    icons = {"RayGenerator": generator_icon(), "RayCell": cell_icon(), "RayGeneratorMagazine": magazine_icon()}
    for name, img in icons.items():
        write_png(os.path.join(TEX, "Item_RGEN_%s.png" % name), img)
        write_png(os.path.join(DOC, "icone_%s.png" % name.lower()), scale_up(img, 4))
    write_png(os.path.join(TEX, "RayGenerator", "RayCell.png"), cell_texture())
    write_png(os.path.join(TEX, "RayGenerator", "RayGeneratorMagazine.png"), magazine_texture())
    big = poster()
    write_png(os.path.join(V42, "poster.png"), big)
    write_png(os.path.join(DOC, "affiche.png"), big)
    write_png(os.path.join(V42, "icon.png"), downscale_rgb(big, 8))
    # mod/preview.png (image Workshop) : carré 512 x 512 au style de la série Knox (gabarit B), fait par
    # make_bannieres.swift du skill pz-mod-docs de l'auteur (CARRES=1) ; ce script ne l'écrit plus (05/12/2026).
    write_png(os.path.join(DOC, "rendu_jeu.png"), downscale(render_model(480 * 2, fill=0.9), 2))
    save_wav(os.path.join(SND, "RGEN_CellsIn.wav"), cells_in_sound())
    print("images et son écrits")


if __name__ == "__main__":
    main()
