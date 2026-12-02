"""Rapport de contraste WCAG entre deux couleurs hexadécimales.

Usage : python contraste.py 222E76 FFFFFF
Seuils : 4,5 pour le texte courant, 3 pour le grand texte.
"""
import sys


def luminance(hexa: str) -> float:
    hexa = hexa.lstrip("#")
    canaux = [int(hexa[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    lin = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in canaux]
    return 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]


def rapport(a: str, b: str) -> float:
    la, lb = sorted((luminance(a), luminance(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Usage : python contraste.py COULEUR_TEXTE COULEUR_FOND")
    r = rapport(sys.argv[1], sys.argv[2])
    print(f"Rapport : {r:.2f} pour 1")
    print("Texte courant (4,5) :", "OK" if r >= 4.5 else "insuffisant")
    print("Grand texte (3) :", "OK" if r >= 3 else "insuffisant")
