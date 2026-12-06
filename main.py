#!/usr/bin/env python3
"""One Line, One Excuse -- round 2 entry.

Writes one funny sentence excusing a game studio delaying its biggest
game again, to $OUTPUT_DIR/entry.txt (default /output/entry.txt).

Deterministic, stdlib only, no network, no randomness, no clock.
"""

import os
import sys

# ---------------------------------------------------------------------------
# Candidate lines (each a single sentence, at most 200 characters).
# Scored against the judge's brief: funny + believable at once, unexpected
# and specific, fresh (no stock "more polish / last-minute bug / day-one
# patch" excuses), one clean breath, and the voice of a real studio
# statement quietly falling apart.
#
# Round 1 used a background character the team fell in love with, so all
# three angles below are deliberately different: no beloved minor character,
# no NPC/animal the team got distracted by, no stock delay cliche.
#
# Candidate 1 -- the voice actor (144 chars):
#   "We delayed the game because our lead actor recorded 40,000 lines of
#   dialogue, then remembered he hates the character and asked us to start
#   over."
#   Lucu: kuat, angka 40.000 baris memberi bobot konkret dan pembalikan
#   ("lalu ingat dia benci karakternya") tak terduga. Bisa dipercaya:
#   cukup -- aktor memang bisa menolak. Kelemahan: punch-nya mendarat di
#   tengah kalimat dan ekornya ("asked us to start over") agak datar;
#   gag "aktor benci karakternya" sudah cukup dikenal, dan kalimatnya
#   paling panjang sehingga ritmenya kurang sekali napas.
#
# Candidate 2 -- the trademark (138 chars):
#   "We delayed the game because legal discovered our hero's name is
#   already trademarked -- by our own studio, in 2009, for a mobile
#   horse game."
#   Lucu: sangat kuat, twist-nya dua lapis (sudah dipatenkan -- oleh
#   studio sendiri -- untuk game kuda mobile tahun 2009). Spesifik dan
#   segar, dan suaranya persis pernyataan studio yang runtuh pelan-pelan.
#   Kelemahan: butuh tiga ketukan untuk sampai ke punchline, jadi
#   "satu tarikan napas"-nya sedikit lebih berat; punchline-nya
#   bergantung pada ekor yang panjang.
#
# Candidate 3 -- the lost box (110 chars) -- CHOSEN:
#   "We delayed the game because our office move lost exactly one box:
#   the one labelled 'final build, do not lose'."
#   Lucu: paling menghantam -- ironinya meledak di kata terakhir, label
#   kotaknya sendiri yang menjadi leluconnya. Bisa dipercaya: kantor
#   pindah dan kotak hilang adalah bencana dunia nyata yang sangat
#   mungkin. Konkret: "exactly one box" + label yang dikutip persis.
#   Segar: bukan alasan stok delay sama sekali. Ritme: paling pendek
#   dan paling bersih, satu kalimat yang langsung bisa diulang ke teman.
#   Suara: persis pengumuman studio yang runtuh -- kalimatnya tenang,
#   lalu label kotaknya mengkhianati semuanya. Inilah yang paling
#   berkesan di pandangan pertama, jadi ini yang dikirim.
# ---------------------------------------------------------------------------

ENTRY = (
    "We delayed the game because our office move lost exactly one box: "
    "the one labelled 'final build, do not lose'."
)

MAX_CHARS = 200


def validate(text):
    """Check the entry against the gate before writing anything."""
    if not text:
        raise ValueError("entry is empty")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if text.isspace():
        raise ValueError("entry is only whitespace")


def main():
    validate(ENTRY)
    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    # Round-trip check: what landed on disk must be exactly the validated
    # sentence, byte for byte -- a truncated or altered write must fail
    # loudly instead of shipping a broken entry to the gate.
    with open(path, "r", encoding="utf-8", newline="") as handle:
        if handle.read() != ENTRY:
            raise ValueError("written entry.txt does not match the entry")
    return 0


if __name__ == "__main__":
    sys.exit(main())
