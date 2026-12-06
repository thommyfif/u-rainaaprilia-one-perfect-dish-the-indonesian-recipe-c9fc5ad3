"""Entry for make.fun bounty "One Perfect Dish: The Indonesian Recipe Bounty".

Writes one concrete Indonesian recipe to /output/entry.txt: the dish, its
ingredients with amounts, and clear steps a home cook can follow.
Standard library only. No network, no secrets, no arguments.
"""

import os
import sys

RECIPE = """AYAM WOKU MANADO
Pedas, wangi daun jeruk dan kemangi. Untuk 4 porsi.

Bahan: 1 kg ayam, potong 8; 8 bawang merah, 5 bawang putih, 6 cabai merah,
5 cabai rawit, 3 cm kunyit, 3 cm jahe, 2 cm lengkuas (haluskan); 2 batang
serai, geprek; 4 lembar daun jeruk; 2 lembar daun salam; 2 buah tomat,
potong; 1 ikat daun kemangi; 500 ml air; 1 sdt garam; 1 sdt gula pasir;
3 sdm minyak.

Cara: 1. Tumis bumbu halus bersama serai, daun jeruk, dan daun salam
5 menit sampai harum dan minyaknya keluar. 2. Masukkan ayam, aduk sampai
semua sisi berubah warna. 3. Tuang air, masukkan tomat, garam, dan gula;
masak 25 menit dengan api sedang sampai ayam empuk dan kuah menyusut
setengah. 4. Masukkan kemangi, aduk 1 menit sampai layu. Sajikan panas
dengan nasi hangat -- kuahnya pedas segar, aromanya wangi jeruk dan kemangi."""

MAX_CHARS = 1000  # the bounty gate: /output/entry.txt, 1 to 1000 characters


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = RECIPE.strip()
    if not text or len(text) > MAX_CHARS:
        print("recipe fails the 1-1000 character gate", file=sys.stderr)
        return 1
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    # Round-trip check: the gate reads UTF-8 text, so prove it decodes.
    with open(path, "r", encoding="utf-8") as f:
        if f.read().strip() != text:
            print("round-trip mismatch", file=sys.stderr)
            return 1
    for section in ("AYAM WOKU MANADO", "Bahan:", "Cara:"):
        if section not in text:
            print(f"missing section: {section}", file=sys.stderr)
            return 1
    print(f"wrote {path}: {len(text)} characters")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
