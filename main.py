"""Pitch the 1 kg High-Protein Pizza — make.fun entry.

One kilo of pizza, 130 grams of protein. The dough is 300 g
high-protein flour + 200 g fat-free Greek yogurt, then rich tomato
sauce, 180 g low-fat mozzarella, and 200 g grilled chicken on top —
about 130 g of protein in every kilo. Crust crisp-edged and chewy
inside, cheese pulls, chicken stays juicy: it eats like a cheat
meal while counting like meal prep. Every ingredient comes from a
regular shop, it bakes in a home oven at 220C in about 30 minutes,
and any cook can make it the first time. Bake it tonight.

Protein math (why ~130 g is believable, per 100 g figures):
dough ~35-40 g (flour + 200 g Greek yogurt 0% at ~10 g protein),
tomato sauce ~5 g, 180 g low-fat mozzarella at ~22 g (~40 g),
200 g grilled chicken at ~31 g (~62 g) — total ~140 g, so the
pitch claims a safe ~130 g, under the 150 g rivals claim but
backed by a per-ingredient breakdown.

    "One kilo of pizza. 130 grams of protein. ..."
"""

TEXT = "One kilo of pizza. 130 grams of protein. This 1 kg high-protein pizza starts with a dough of 300 g high-protein flour and 200 g fat-free Greek yogurt, then rich tomato sauce, 180 g low-fat mozzarella, and 200 g grilled chicken on top — about 130 g of protein in every kilo. The crust bakes crisp-edged and chewy inside, the cheese pulls, the chicken stays juicy, and it eats like a cheat meal while counting like meal prep. Every ingredient comes from a regular shop, it bakes in a home oven at 220°C in about 30 minutes, and any cook can make it the first time. Bake it tonight."

# Batas panjang bounty: 1-600 karakter (gate scorer: /output/entry.txt).
# TEXT dipilih 579 karakter.
MAX_LEN = 600


def check_len(text, lo=1, hi=MAX_LEN):
    """Pastikan panjang teks dalam batas bounty (1-600 karakter)."""
    assert lo <= len(text) <= hi, f"panjang {len(text)} di luar {lo}-{hi}"
    return len(text)


def save_line(text, path="/output/entry.txt"):
    """Tulis teks ke file tanpa newline tambahan."""
    from pathlib import Path

    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")
    return p


def main():
    n = check_len(TEXT)
    out = save_line(TEXT)
    back = out.read_text(encoding="utf-8")
    assert back == TEXT, "isi file tidak sama persis dengan TEXT"
    print(TEXT)
    print(f"OK: {n} karakter -> {out}")


if __name__ == "__main__":
    main()
