"""Gera assets/jogo.ico a partir do ícone 32 × 32 da ROM japonesa. Uso, com Pillow: python gerar_icone.py ROM.nds"""
from pathlib import Path
from struct import unpack_from
import sys

from PIL import Image


def read_icon(rom):
    banner = int.from_bytes(rom[0x68:0x6C], 'little')
    tiles, palette = rom[banner + 0x20:banner + 0x220], unpack_from('<16H', rom, banner + 0x220)
    image = Image.new('RGBA', (32, 32))
    for y in range(32):
        for x in range(32):
            byte = tiles[(y // 8 * 4 + x // 8) * 32 + y % 8 * 4 + x % 8 // 2]
            index = byte >> 4 if x & 1 else byte & 15
            if index:
                image.putpixel((x, y), tuple((palette[index] >> s & 31) * 255 // 31 for s in (0, 5, 10)) + (255,))
    return image


def main():
    art = read_icon(Path(sys.argv[1]).read_bytes())
    # Múltiplos de 32 ficam com o ponto inteiro; os outros são reduzidos de uma ampliação exata, sem borrar.
    images = [art.resize((n, n), Image.NEAREST) if n % 32 == 0 else
              art.resize((n * 32, n * 32), Image.NEAREST).resize((n, n), Image.BOX)
              for n in (256, 128, 96, 64, 48, 40, 32, 24, 20, 16)]
    images[0].save(Path(__file__).resolve().parent / 'upgraded_installer/assets/jogo.ico', append_images=images[1:],
                   sizes=[i.size for i in images])


if __name__ == '__main__':
    main()
