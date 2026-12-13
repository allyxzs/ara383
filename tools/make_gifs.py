#!/usr/bin/env python3
"""Gera assets/demo.gif e assets/print.png (820x460) da demo real.

Estilo: vitral de rosacea -- chumbo escuro, vidros coloridos
chapados (rubi, safira, ambar, esmeralda, violeta, laranja),
sem gradientes nem efeitos.
"""
import math
import subprocess
import sys
import textwrap
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

RAIZ = Path(__file__).resolve().parent.parent
LARG, ALT = 820, 460
FUNDO = (23, 23, 31)
CHUMBO = (16, 16, 22)
CREME = (242, 234, 216)
AMBAR = (201, 151, 0)
CORES = [(164, 38, 60), (31, 78, 121), (201, 151, 0),
         (30, 122, 90), (91, 42, 134), (184, 92, 30)]


def fonte(tamanho, mono=False, negrito=False):
    if mono:
        nomes = ["/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"]
    elif negrito:
        nomes = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"]
    else:
        nomes = ["/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
                 "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"]
    for nome in nomes:
        try:
            return ImageFont.truetype(nome, tamanho)
        except OSError:
            continue
    return ImageFont.load_default()


def rosacea(d, cx, cy, r):
    for k in range(12):
        a = 2 * math.pi * k / 12
        pts = [(cx + rr * r * math.cos(a + da),
                cy + rr * r * math.sin(a + da))
               for rr, da in [(0.22, -0.20), (0.66, -0.17), (1.0, 0),
                              (0.66, 0.17), (0.22, 0.20)]]
        d.polygon(pts, fill=CORES[k % 6], outline=CHUMBO, width=3)
    d.ellipse([cx - 0.30 * r, cy - 0.30 * r, cx + 0.30 * r,
               cy + 0.30 * r], fill=AMBAR, outline=CHUMBO, width=4)
    d.ellipse([cx - 0.14 * r, cy - 0.14 * r, cx + 0.14 * r,
               cy + 0.14 * r], fill=CORES[0], outline=CHUMBO, width=3)
    d.ellipse([cx - 1.04 * r, cy - 1.04 * r, cx + 1.04 * r,
               cy + 1.04 * r], outline=CHUMBO, width=5)


def quadro(linhas, destaque=None):
    img = Image.new("RGB", (LARG, ALT), FUNDO)
    d = ImageDraw.Draw(img)
    # faixa de vidros no topo, separados por chumbo
    for i in range(10):
        d.rectangle([i * 82, 0, (i + 1) * 82, 26],
                    fill=CORES[i % 6], outline=CHUMBO, width=3)
    rosacea(d, 86, 108, 62)
    d.text((168, 58), "ARA 383 -- Formas modulares",
           font=fonte(27, negrito=True), fill=CREME)
    d.text((170, 96), "A simetria, em vitral  ·  FriCAS",
           font=fonte(17), fill=AMBAR)
    d.rectangle([36, 182, LARG - 37, ALT - 44],
                fill=(30, 30, 40), outline=CHUMBO, width=4)
    y = 196
    for i, linha in enumerate(linhas):
        cor = AMBAR if i == destaque else CREME
        if linha.startswith("PAINEL"):
            cor = CORES[(i // 4) % 6]
            cor = tuple(min(255, c + 90) for c in cor)
        d.text((54, y), linha, font=fonte(13, mono=True), fill=cor)
        y += 20
        if y > ALT - 66:
            break
    d.text((LARG // 2, ALT - 24), "ARA 383 · A simetria, em vitral",
           font=fonte(14), fill=AMBAR, anchor="mm")
    return img


def main():
    demo = subprocess.run([str(RAIZ / "bin" / "ara383"), "demo"],
                          capture_output=True, text=True,
                          check=True).stdout
    linhas = []
    for linha in demo.splitlines():
        if linha.strip():
            linhas.extend(textwrap.wrap(linha, 86) or [linha])
    # print.png: primeiro painel completo da demo
    quadro(linhas[:11]).save(RAIZ / "assets" / "print.png")
    # demo.gif: paineis revelando as linhas, ~15 s no total
    paginas = [linhas[i:i + 11] for i in range(0, len(linhas), 11)]
    quadros = []
    for pagina in paginas:
        for corte in range(2, len(pagina) + 1, 2):
            quadros.append(quadro(pagina[:corte], destaque=corte - 1))
        quadros.append(quadro(pagina))
    duracao = max(300, 15000 // len(quadros))
    quadros[0].save(RAIZ / "assets" / "demo.gif", save_all=True,
                    append_images=quadros[1:], duration=duracao, loop=0)
    print(f"{len(quadros)} quadros, {duracao} ms cada, "
          f"total {len(quadros) * duracao / 1000:.1f} s")
    return 0


if __name__ == "__main__":
    sys.exit(main())
