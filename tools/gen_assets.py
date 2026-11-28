"""Generate all textures for skin.mybuild (tiles, icons, masks, panels, backgrounds)."""
import math
import random
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import os
BASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src")
os.chdir(BASE)
OUT = "skin.mybuild/media"
EMOJI = ImageFont.truetype("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", 109)
SS = 4  # supersampling


def rounded_mask(w, h, r):
    m = Image.new("L", (w * SS, h * SS), 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, w * SS - 1, h * SS - 1], r * SS, fill=255)
    return m.resize((w, h), Image.LANCZOS)


def save_white(name, w, h, r):
    im = Image.new("RGBA", (w, h), (255, 255, 255, 0))
    im.putalpha(rounded_mask(w, h, r))
    im.save(f"{OUT}/{name}")


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def hexc(h):
    h = h.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


# ---------------- common shapes ----------------
save_white("common/white.png", 16, 16, 0)
save_white("common/panel.png", 96, 96, 24)      # border=32
save_white("common/panel_sm.png", 48, 48, 12)   # border=16
save_white("common/pill.png", 120, 64, 32)      # border=32
save_white("common/circle.png", 128, 128, 64)
save_white("masks/mask_16x9.png", 480, 270, 22)
save_white("masks/mask_poster.png", 300, 450, 18)
save_white("masks/mask_square.png", 256, 256, 28)

# focus ring: rounded outline with soft glow (9-slice border=48)
def ring(name, size=128, r=34, width=6, glow=10):
    W = size
    base = Image.new("RGBA", (W * SS, W * SS), (0, 0, 0, 0))
    d = ImageDraw.Draw(base)
    pad = glow * SS
    d.rounded_rectangle([pad, pad, W * SS - pad - 1, W * SS - pad - 1], r * SS, outline=(255, 255, 255, 255), width=width * SS)
    g = base.filter(ImageFilter.GaussianBlur(glow * SS / 2))
    out = Image.alpha_composite(g, base).resize((W, W), Image.LANCZOS)
    out.save(f"{OUT}/common/{name}")


ring("focus_ring.png")

# soft drop shadow (9-slice border=48)
sh = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle([28, 32, 132, 136], 26, fill=(0, 0, 0, 170))
sh.filter(ImageFilter.GaussianBlur(14)).save(f"{OUT}/common/shadow.png")

# vertical / horizontal gradients (white with alpha), used with colordiffuse
g = Image.new("RGBA", (8, 256))
for y in range(256):
    for x in range(8):
        g.putpixel((x, y), (255, 255, 255, int(255 * (y / 255) ** 1.4)))
g.save(f"{OUT}/common/grad_v.png")  # transparent top -> solid bottom
g = Image.new("RGBA", (256, 8))
for x in range(256):
    for y in range(8):
        g.putpixel((x, y), (255, 255, 255, int(255 * (1 - x / 255) ** 1.2)))
g.save(f"{OUT}/common/grad_h.png")  # solid left -> transparent right

# spinner ring
sp = Image.new("RGBA", (128 * SS, 128 * SS), (0, 0, 0, 0))
d = ImageDraw.Draw(sp)
for i in range(270):
    a = math.radians(i)
    alpha = int(255 * (i / 270))
    d.arc([10 * SS, 10 * SS, 118 * SS, 118 * SS], i, i + 2, fill=(255, 255, 255, alpha), width=10 * SS)
sp.resize((128, 128), Image.LANCZOS).save(f"{OUT}/common/spinner.png")

# ---------------- backgrounds ----------------
def aurora(name, seed, c1, c2, c3):
    random.seed(seed)
    W, H = 1920, 1080
    im = Image.new("RGB", (W, H), hexc("#070A14"))
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    for (cx, cy, rad, col, a) in [(1500, 150, 620, c1, 150), (300, 900, 700, c2, 130), (1100, 1000, 520, c3, 90),
                                  (200, 120, 380, c3, 60)]:
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=hexc(col) + (a,))
    layer = layer.filter(ImageFilter.GaussianBlur(220))
    im = Image.alpha_composite(im.convert("RGBA"), layer)
    # fine grain
    noise = Image.effect_noise((W, H), 12).convert("L")
    im = Image.blend(im.convert("RGB"), Image.merge("RGB", (noise,) * 3), 0.035)
    im.save(f"skin.mybuild/backgrounds/{name}", quality=90)


aurora("aurora.jpg", 1, "#1E6FD9", "#7C3AED", "#14B8A6")
aurora("aurora_dark.jpg", 2, "#0F3B7A", "#3B1F7A", "#0F5E57")

# ---------------- category tiles ----------------
TILES = {
    "search": ("🔍", "#2563EB", "#06B6D4"),
    "continue": ("▶️", "#DB2777", "#F97316"),
    "movies": ("🎬", "#B91C1C", "#F59E0B"),
    "series": ("📺", "#4F46E5", "#A855F7"),
    "kids": ("🧸", "#F59E0B", "#EC4899"),
    "docu": ("🎥", "#0F766E", "#22C55E"),
    "science": ("🔭", "#1D4ED8", "#7C3AED"),
    "food": ("🍳", "#EA580C", "#FACC15"),
    "travel": ("✈️", "#0284C7", "#2DD4BF"),
    "news": ("📰", "#334155", "#64748B"),
    "comedy": ("😂", "#CA8A04", "#F97316"),
    "sport": ("⚽", "#15803D", "#84CC16"),
    "fitness": ("🧘", "#0D9488", "#A3E635"),
    "learn": ("📚", "#7C2D12", "#F59E0B"),
    "diy": ("🛠️", "#475569", "#F59E0B"),
    "animals": ("🐶", "#92400E", "#FBBF24"),
    "cars": ("🏎️", "#991B1B", "#334155"),
    "games": ("🎮", "#6D28D9", "#22D3EE"),
    "podcasts": ("🎙️", "#9D174D", "#6366F1"),
    "relax": ("🌙", "#1E1B4B", "#4338CA"),
    "music": ("🎵", "#BE185D", "#8B5CF6"),
    "mymovies": ("🍿", "#9F1239", "#FB7185"),
    "myshows": ("🛋️", "#1E40AF", "#60A5FA"),
    "youtube": ("📹", "#B91C1C", "#EF4444"),
    "favourites": ("⭐", "#B45309", "#FDE047"),
    "radio": ("📻", "#065F46", "#10B981"),
    "settings": ("⚙️", "#1F2937", "#4B5563"),
    "addons": ("🧩", "#3730A3", "#0EA5E9"),
}


def tile(key, emoji, c1, c2, W=480, H=270):
    c1, c2 = hexc(c1), hexc(c2)
    im = Image.new("RGB", (W, H))
    px = im.load()
    for y in range(H):
        for x in range(W):
            t = (x / W * 0.65 + (1 - y / H) * 0.35)
            px[x, y] = lerp(c1, c2, t)
    im = im.convert("RGBA")
    deco = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(deco)
    d.ellipse([W - 260, -150, W + 120, 230], fill=(255, 255, 255, 38))
    d.ellipse([-120, H - 110, 200, H + 210], fill=(0, 0, 0, 45))
    d.ellipse([W * 0.42, H * 0.55, W * 0.42 + 70, H * 0.55 + 70], fill=(255, 255, 255, 18))
    deco = deco.filter(ImageFilter.GaussianBlur(6))
    im = Image.alpha_composite(im, deco)
    # emoji, large, right side (RTL), with soft shadow
    e = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
    ImageDraw.Draw(e).text((75, 75), emoji, font=EMOJI, embedded_color=True, anchor="mm")
    e = e.resize((190, 190), Image.LANCZOS)
    shadow = Image.new("RGBA", e.size, (0, 0, 0, 0))
    shadow.putalpha(e.getchannel("A").point(lambda a: int(a * 0.45)))
    shadow = shadow.filter(ImageFilter.GaussianBlur(10))
    ex, ey = W - 190 - 26, (H - 190) // 2 - 6
    im.alpha_composite(shadow, (ex + 6, ey + 12))
    im.alpha_composite(e, (ex, ey))
    # bottom-left darkening for label readability
    grad = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd = ImageDraw.Draw(grad)
    for y in range(H):
        a = int(110 * max(0, (y - H * 0.45) / (H * 0.55)) ** 1.5)
        gd.line([(0, y), (W, y)], fill=(0, 0, 0, a))
    im = Image.alpha_composite(im, grad)
    im.putalpha(rounded_mask(W, H, 26))
    im.save(f"{OUT}/tiles/{key}.png", optimize=True)


for k, (e, a, b) in TILES.items():
    tile(k, e, a, b)

# ---------------- line icons (white) ----------------
def icon(name, draw_fn, size=96):
    S = size * SS
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    draw_fn(d, S)
    im.resize((size, size), Image.LANCZOS).save(f"{OUT}/icons/{name}.png")


W_ = (255, 255, 255, 255)


def lw(S, f=0.075):
    return max(1, int(S * f))


def tri(d, S, cx, cy, r, direction=1):
    d.polygon([(cx - r * 0.6 * direction, cy - r), (cx - r * 0.6 * direction, cy + r), (cx + r * 0.9 * direction, cy)], fill=W_)


icon("play", lambda d, S: tri(d, S, S * 0.47, S * 0.5, S * 0.32))
icon("pause", lambda d, S: [d.rounded_rectangle([S * .26, S * .2, S * .42, S * .8], S * .04, fill=W_),
                            d.rounded_rectangle([S * .58, S * .2, S * .74, S * .8], S * .04, fill=W_)])
icon("stop", lambda d, S: d.rounded_rectangle([S * .24, S * .24, S * .76, S * .76], S * .06, fill=W_))
icon("next", lambda d, S: [tri(d, S, S * .42, S * .5, S * .26), d.rectangle([S * .68, S * .24, S * .76, S * .76], fill=W_)])
icon("prev", lambda d, S: [tri(d, S, S * .58, S * .5, S * .26, -1), d.rectangle([S * .24, S * .24, S * .32, S * .76], fill=W_)])
icon("ff", lambda d, S: [tri(d, S, S * .36, S * .5, S * .22), tri(d, S, S * .62, S * .5, S * .22)])
icon("rew", lambda d, S: [tri(d, S, S * .64, S * .5, S * .22, -1), tri(d, S, S * .38, S * .5, S * .22, -1)])


def search(d, S):
    d.ellipse([S * .18, S * .18, S * .62, S * .62], outline=W_, width=lw(S, .09))
    d.line([S * .56, S * .56, S * .82, S * .82], fill=W_, width=lw(S, .11))


icon("search", search)


def gear(d, S):
    cx = cy = S / 2
    for i in range(8):
        a = math.radians(i * 45)
        x, y = cx + math.cos(a) * S * .3, cy + math.sin(a) * S * .3
        d.ellipse([x - S * .08, y - S * .08, x + S * .08, y + S * .08], fill=W_)
    d.ellipse([cx - S * .3, cy - S * .3, cx + S * .3, cy + S * .3], fill=W_)
    d.ellipse([cx - S * .12, cy - S * .12, cx + S * .12, cy + S * .12], fill=(0, 0, 0, 0))


icon("settings", gear)


def power(d, S):
    d.arc([S * .2, S * .22, S * .8, S * .82], -50, 230, fill=W_, width=lw(S, .09))
    d.line([S * .5, S * .14, S * .5, S * .5], fill=W_, width=lw(S, .09))


icon("power", power)


def star(d, S):
    pts = []
    for i in range(10):
        r = S * (.38 if i % 2 == 0 else .16)
        a = math.radians(-90 + i * 36)
        pts.append((S / 2 + math.cos(a) * r, S * .53 + math.sin(a) * r))
    d.polygon(pts, fill=W_)


icon("star", star)


def home(d, S):
    d.polygon([(S * .5, S * .16), (S * .86, S * .48), (S * .14, S * .48)], fill=W_)
    d.rectangle([S * .24, S * .46, S * .76, S * .82], fill=W_)
    d.rectangle([S * .43, S * .6, S * .57, S * .82], fill=(0, 0, 0, 0))


icon("home", home)


def subtitles(d, S):
    d.rounded_rectangle([S * .12, S * .24, S * .88, S * .76], S * .08, outline=W_, width=lw(S))
    for y, x1, x2 in [(.44, .24, .52), (.44, .6, .76), (.6, .24, .4), (.6, .48, .76)]:
        d.line([S * x1, S * y, S * x2, S * y], fill=W_, width=lw(S, .06))


icon("subtitles", subtitles)


def audio(d, S):
    d.polygon([(S * .14, S * .38), (S * .3, S * .38), (S * .5, S * .2), (S * .5, S * .8), (S * .3, S * .62), (S * .14, S * .62)], fill=W_)
    d.arc([S * .4, S * .3, S * .7, S * .7], -50, 50, fill=W_, width=lw(S, .06))
    d.arc([S * .4, S * .18, S * .86, S * .82], -50, 50, fill=W_, width=lw(S, .06))


icon("audio", audio)


def sliders(d, S):
    for y, k in [(.28, .65), (.5, .35), (.72, .55)]:
        d.line([S * .14, S * y, S * .86, S * y], fill=W_, width=lw(S, .06))
        d.ellipse([S * k - S * .08, S * y - S * .08, S * k + S * .08, S * y + S * .08], fill=W_)


icon("sliders", sliders)


def back(d, S):
    d.line([S * .62, S * .2, S * .32, S * .5, S * .62, S * .8], fill=W_, width=lw(S, .1), joint="curve")


icon("back", back)


def arrow_r(d, S):
    d.line([S * .38, S * .2, S * .68, S * .5, S * .38, S * .8], fill=W_, width=lw(S, .1), joint="curve")


icon("arrow_right", arrow_r)
icon("arrow_left", back)


def check(d, S):
    d.line([S * .2, S * .52, S * .42, S * .74, S * .82, S * .28], fill=W_, width=lw(S, .11), joint="curve")


icon("check", check)


def radio_off(d, S):
    d.rounded_rectangle([S * .1, S * .3, S * .9, S * .7], S * .2, outline=W_, width=lw(S, .06))
    d.ellipse([S * .18, S * .38, S * .42, S * .62], fill=W_)


def radio_on(d, S):
    d.rounded_rectangle([S * .1, S * .3, S * .9, S * .7], S * .2, fill=W_)
    d.ellipse([S * .58, S * .38, S * .82, S * .62], fill=(0, 0, 0, 0))


icon("toggle_off", radio_off)
icon("toggle_on", radio_on)


def folder(d, S):
    d.rounded_rectangle([S * .12, S * .3, S * .88, S * .8], S * .06, fill=W_)
    d.rounded_rectangle([S * .12, S * .22, S * .45, S * .36], S * .05, fill=W_)


icon("folder", folder)


def info(d, S):
    d.ellipse([S * .14, S * .14, S * .86, S * .86], outline=W_, width=lw(S))
    d.ellipse([S * .46, S * .28, S * .54, S * .36], fill=W_)
    d.rectangle([S * .46, S * .44, S * .54, S * .72], fill=W_)


icon("info", info)


def grid(d, S):
    for x in (.16, .54):
        for y in (.16, .54):
            d.rounded_rectangle([S * x, S * y, S * (x + .3), S * (y + .3)], S * .05, fill=W_)


icon("grid", grid)


def listic(d, S):
    for y in (.24, .46, .68):
        d.rounded_rectangle([S * .14, S * y, S * .86, S * (y + .1)], S * .04, fill=W_)


icon("list", listic)


def sort(d, S):
    d.line([S * .32, S * .2, S * .32, S * .8], fill=W_, width=lw(S))
    d.polygon([(S * .18, S * .34), (S * .46, S * .34), (S * .32, S * .16)], fill=W_)
    d.line([S * .68, S * .2, S * .68, S * .8], fill=W_, width=lw(S))
    d.polygon([(S * .54, S * .66), (S * .82, S * .66), (S * .68, S * .84)], fill=W_)


icon("sort", sort)


def backspace(d, S):
    d.polygon([(S * .1, S * .5), (S * .32, S * .24), (S * .88, S * .24), (S * .88, S * .76), (S * .32, S * .76)], outline=W_, width=lw(S, .06))
    d.line([S * .46, S * .38, S * .7, S * .62], fill=W_, width=lw(S, .06))
    d.line([S * .7, S * .38, S * .46, S * .62], fill=W_, width=lw(S, .06))


icon("backspace", backspace)


def shift(d, S):
    d.polygon([(S * .5, S * .14), (S * .86, S * .52), (S * .66, S * .52), (S * .66, S * .82), (S * .34, S * .82), (S * .34, S * .52), (S * .14, S * .52)], outline=W_, width=lw(S, .06))


icon("shift", shift)


def globe(d, S):
    d.ellipse([S * .14, S * .14, S * .86, S * .86], outline=W_, width=lw(S, .06))
    d.ellipse([S * .34, S * .14, S * .66, S * .86], outline=W_, width=lw(S, .05))
    d.line([S * .14, S * .5, S * .86, S * .5], fill=W_, width=lw(S, .05))


icon("globe", globe)


def space(d, S):
    d.line([S * .14, S * .5, S * .14, S * .68, S * .86, S * .68, S * .86, S * .5], fill=W_, width=lw(S, .07))


icon("space", space)


def plus(d, S):
    d.line([S * .5, S * .2, S * .5, S * .8], fill=W_, width=lw(S, .1))
    d.line([S * .2, S * .5, S * .8, S * .5], fill=W_, width=lw(S, .1))


icon("plus", plus)


def trash(d, S):
    d.rectangle([S * .2, S * .24, S * .8, S * .3], fill=W_)
    d.rectangle([S * .4, S * .16, S * .6, S * .24], fill=W_)
    d.polygon([(S * .26, S * .34), (S * .74, S * .34), (S * .68, S * .86), (S * .32, S * .86)], fill=W_)


icon("trash", trash)


def heart(d, S):
    d.ellipse([S * .14, S * .2, S * .52, S * .56], fill=W_)
    d.ellipse([S * .48, S * .2, S * .86, S * .56], fill=W_)
    d.polygon([(S * .16, S * .44), (S * .84, S * .44), (S * .5, S * .84)], fill=W_)


icon("heart", heart)


def clock(d, S):
    d.ellipse([S * .14, S * .14, S * .86, S * .86], outline=W_, width=lw(S, .07))
    d.line([S * .5, S * .28, S * .5, S * .5, S * .66, S * .62], fill=W_, width=lw(S, .07), joint="curve")


icon("clock", clock)

# app icon / fanart
ic = Image.open(f"{OUT}/tiles/movies.png").resize((256, 144))
logo = Image.new("RGBA", (512, 512), hexc("#0B1020") + (255,))
bg = Image.open("skin.mybuild/backgrounds/aurora.jpg").resize((910, 512)).crop((200, 0, 712, 512))
logo.paste(bg)
e = Image.new("RGBA", (150, 150), (0, 0, 0, 0))
ImageDraw.Draw(e).text((75, 75), "🎬", font=EMOJI, embedded_color=True, anchor="mm")
logo.alpha_composite(e.resize((300, 300), Image.LANCZOS), (106, 106))
logo.convert("RGB").save("skin.mybuild/resources/icon.png")
Image.open("skin.mybuild/backgrounds/aurora.jpg").save("skin.mybuild/resources/fanart.jpg", quality=85)
print("assets done")
