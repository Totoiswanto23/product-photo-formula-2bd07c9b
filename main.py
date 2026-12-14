# The Product Photo Prompt Formula.
# A fill-in template with every photographic decision locked as a bracketed
# slot with a concrete default, plus one filled example (sage ceramic mug).
# 92 words, 655 characters: under the 120-word brief and 780-char gate.
# Every slot carries a shootable default, so a seller swaps only brackets.
# Writes the entry to entry.txt in MAKEFUN_OUTPUT_DIR (default /output).
import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

ENTRY = (
    "Template: Studio e-commerce photo of [PRODUCT: color/material/finish], "
    "centered on [SURFACE: matte white acrylic], [BACKGROUND: seamless "
    "pure-white sweep], [ANGLE: 3/4, eye-level], [LENS: 85mm, f/8, ISO 100], "
    "[LIGHT: large softbox 45\u00b0 left, bounce card right, 5500K], "
    "[SHADOW: soft contact], [STYLE: clean minimal, true color, tack-sharp "
    "label], [ASPECT: square 1:1, product fills 80% frame]. Negative: no "
    "hands, props, added text, glare, blur, distortion. Swap only brackets.\n"
    "Example: Studio photo of a matte sage ceramic mug, white acrylic, "
    "seamless white sweep, 3/4 eye-level, 85mm f/8, softbox 45\u00b0 left + "
    "bounce right, soft shadow, clean minimal, 1:1."
)


def main():
    words = len(ENTRY.split())
    chars = len(ENTRY)
    if words >= 120 or not 1 <= chars <= 780:
        raise SystemExit(f"entry must be <120 words and 1-780 chars, got {words}w {chars}c")
    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote entry ({words} words, {chars} chars) to {path}")


if __name__ == "__main__":
    main()
