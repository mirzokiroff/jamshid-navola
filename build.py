# -*- coding: utf-8 -*-
"""
Taklifnomani ikki ko'rinishda yig'adi:
  1) taklifnoma.html  - bitta fayl, surat va musiqa ichiga joylangan (Artifact / offline uchun)
  2) docs/            - saytga joylash uchun (index.html + assets/), tez ochiladi
Ishga tushirish:  python build.py
"""
import base64
import io
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "taklifnoma.tpl.html")
PHOTO = os.path.join(HERE, "photo.jpg")
MUSIC = os.path.join(HERE, "music.mp3")
DIST = os.path.join(HERE, "docs")   # GitHub Pages faqat "/" yoki "/docs" ni qabul qiladi

TITLE = "Jamshid va Navola To'yi"
DESC = ("Jamshid Jo'raev va Sodiqova Navolaning to'y marosimiga taklifnoma. "
        "07 sentabr 2026, dushanba, 17:00 - Chinoz shahri, Sher to'yxonasi.")

FAVICON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
  <rect width="64" height="64" rx="12" fill="#404A1D"/>
  <text x="32" y="44" text-anchor="middle" font-family="Georgia, serif"
        font-size="30" fill="#E7EAD3">JN</text>
</svg>
"""


def read(path, mode="r"):
    if mode == "rb":
        with open(path, "rb") as f:
            return f.read()
    return io.open(path, encoding="utf-8").read()


def write(path, text):
    os.makedirs(os.path.dirname(path) or ".", exist_ok=True)
    io.open(path, "w", encoding="utf-8").write(text)


def data_uri(path, mime):
    return "data:%s;base64,%s" % (mime, base64.b64encode(read(path, "rb")).decode())


def build():
    tpl = read(TPL)

    # --- 1. bitta faylli variant ---
    single = tpl.replace("__PHOTO__", data_uri(PHOTO, "image/jpeg")) \
                .replace("__MUSIC__", data_uri(MUSIC, "audio/mpeg"))
    write(os.path.join(HERE, "taklifnoma.html"), single)

    # --- 2. saytga joylash uchun variant ---
    body_at = tpl.index('<div id="cover">')
    head, body = tpl[:body_at], tpl[body_at:]
    body = body.replace("__PHOTO__", "assets/photo.jpg").replace("__MUSIC__", "assets/music.mp3")

    page = (
        '<!doctype html>\n<html lang="uz">\n<head>\n'
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        '<meta name="description" content="%s">\n'
        '<meta name="theme-color" content="#404A1D">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:title" content="%s">\n'
        '<meta property="og:description" content="%s">\n'
        '<meta property="og:image" content="assets/photo.jpg">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<link rel="icon" href="favicon.svg" type="image/svg+xml">\n'
        '%s</head>\n<body>\n%s</body>\n</html>\n'
    ) % (DESC, TITLE, DESC, head, body)

    if os.path.isdir(DIST):
        shutil.rmtree(DIST)
    write(os.path.join(DIST, "index.html"), page)
    write(os.path.join(DIST, "favicon.svg"), FAVICON)
    os.makedirs(os.path.join(DIST, "assets"), exist_ok=True)
    shutil.copyfile(PHOTO, os.path.join(DIST, "assets", "photo.jpg"))
    shutil.copyfile(MUSIC, os.path.join(DIST, "assets", "music.mp3"))
    # GitHub Pages Jekyll ishlov berishini o'chirish
    write(os.path.join(DIST, ".nojekyll"), "")

    mb = len(single.encode("utf-8")) / 1048576.0
    kb = len(page.encode("utf-8")) / 1024.0
    print("taklifnoma.html  %.2f MB (bitta fayl)" % mb)
    print("docs/index.html  %.0f KB + assets/" % kb)


if __name__ == "__main__":
    build()
