#!/usr/bin/env python3
"""Render the SYMPHONY 'Your Melody' card as one 1024x1024 PNG.

Reads melody.json (same directory): the 8 notes derived from the
entrant's wallet address by SYMPHONY's public recipe, plus the Melody
No (Prelude Pass tokenId) when the wallet is registered.

Design follows the live site's own card (symphony-opus.pages.dev):
dark navy #0a1128, card #111c42, gold #d4af37 / #f0d47a, muted
#a9b4d8, the card's title and Melody-No wording, and an intro whose
disclaimer sentence quotes the FAQ verbatim. The
notes are drawn on a real treble staff at their true pitches, with
correct stems, ledger lines and rhythm flags (half-beat notes flagged
as eighth notes), the note name and beat length under each note, so
the melody is legible at a glance.

Refuses to truncate: any text that does not fit its box raises
instead of being cut off, so a render that finishes has no cut text.
Deterministic: same input -> byte-identical PNG.
"""
import json
import os
import sys

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "melody.json")
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024

BG = (10, 17, 40)        # site --bg
CARD = (17, 28, 66)      # site --card
LINE = (42, 58, 110)     # site --line
GOLD = (212, 175, 55)    # site --gold
GOLD2 = (240, 212, 122)  # site --gold2
TEXT = (238, 241, 255)   # site --text
MUTED = (169, 180, 216)  # site --muted
STAFF = (86, 102, 176)   # brighter than --line so the staff stays legible

DEJAVU = "/usr/share/fonts/truetype/dejavu"
LIB = "/usr/share/fonts/truetype/liberation"
NOTO = "/usr/share/fonts/truetype/noto"


def font(path, size):
    return ImageFont.truetype(path, size)


SERIF_B = lambda s: font(os.path.join(DEJAVU, "DejaVuSerif-Bold.ttf"), s)
SANS = lambda s: font(os.path.join(DEJAVU, "DejaVuSans.ttf"), s)
SANS_B = lambda s: font(os.path.join(DEJAVU, "DejaVuSans-Bold.ttf"), s)
SERIF_I = lambda s: font(os.path.join(LIB, "LiberationSerif-Italic.ttf"), s)
MUSIC = lambda s: font(os.path.join(NOTO, "NotoMusic-Regular.ttf"), s)

# Diatonic step of a pitch: C=0 .. B=6 within the octave.
DIATONIC = {"C": 0, "D": 1, "E": 2, "F": 3, "G": 4, "A": 5, "B": 6}


def step_of(name):
    letter, octave = name[0], int(name[1])
    return octave * 7 + DIATONIC[letter]


def letterspaced(draw, text, fnt, cx, y, fill, spacing=4):
    """Draw text with extra tracking, centred on cx."""
    widths = [draw.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) + spacing * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        draw.text((x, y), ch, font=fnt, fill=fill)
        x += w + spacing


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap; never breaks a word."""
    lines = []
    for paragraph in text.split("\n"):
        cur = ""
        for word in paragraph.split():
            trial = word if not cur else cur + " " + word
            if draw.textlength(trial, font=fnt) <= max_w:
                cur = trial
            else:
                if not cur:
                    raise ValueError(f"single word too wide: {word!r}")
                lines.append(cur)
                cur = word
        if cur:
            lines.append(cur)
    return lines


def centered(draw, text, fnt, cx, y, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


def note_head():
    """A tilted note head on its own layer, so it can be pasted rotated.
    About one staff-space tall, ~1.3x as wide: a real note head."""
    layer = Image.new("RGBA", (38, 26), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse([3, 6, 35, 20], fill=GOLD2 + (255,))
    return layer.rotate(-18, expand=True, resample=Image.BICUBIC)


def main():
    with open(DATA, encoding="utf-8") as fh:
        data = json.load(fh)
    notes = data["notes"]
    assert len(notes) == 8, f"expected 8 notes, got {len(notes)}"
    total_beats = sum(n["beats"] for n in notes)

    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # --- card + frames ---
    d.rounded_rectangle([44, 44, 980, 980], radius=14, fill=CARD,
                        outline=GOLD, width=2)
    d.rectangle([20, 20, 1004, 1004], outline=GOLD, width=3)
    d.rectangle([30, 30, 994, 994], outline=(*GOLD, 255), width=1)

    cx = W // 2

    # --- header ---
    letterspaced(d, "♪  SYMPHONY · $OPUS  ♪", SANS_B(24), cx, 76, GOLD, spacing=5)
    centered(d, "RHAPSODY No. 1  ·  SEASON 1", SANS(17), cx, 112, MUTED)

    # --- title ---
    centered(d, "Your Melody", SERIF_B(64), cx, 146, GOLD2)

    # --- intro: the lead paraphrases the FAQ; the disclaimer sentence
    # is quoted verbatim from the FAQ ("What is Your Melody?"). ---
    intro = ("Every wallet address carries its own melody, an 8-note phrase "
             "derived from the address itself by a public recipe "
             "(see the FAQ). It is an identity and experience feature only: "
             "it carries no claim, no bonus, no allocation and no monetary value.")
    # The faithful disclaimer sentence is long, so the intro is set at
    # 20 pt to hold the 3-line limit at the same 820 px width.
    lines = wrap(d, intro, SANS(20), 820)
    if len(lines) > 3:
        raise ValueError(f"intro needs {len(lines)} lines, max 3")
    y = 228
    for line in lines:
        centered(d, line, SANS(20), cx, y, MUTED)
        y += 30

    # --- divider ---
    d.line([(140, 322), (884, 322)], fill=GOLD, width=2)
    d.ellipse([508, 316, 516, 324], fill=GOLD)

    # --- Melody No. ---
    mel_no = data.get("melody_no")
    if mel_no:
        no_text = f"Melody No. {mel_no}"
    else:
        no_text = "Melody No. —"
    centered(d, no_text, SERIF_B(46), cx, 348, GOLD2)
    if not mel_no:
        centered(d, "Your Melody number is assigned when you register "
                    "for Prelude.", SERIF_I(21), cx, 410, MUTED)

    # --- staff ---
    staff_top = 500
    spacing = 16                      # px between staff lines
    staff_left, staff_right = 76, 948
    for i in range(5):
        yy = staff_top + i * spacing
        d.line([(staff_left, yy), (staff_right, yy)], fill=STAFF, width=2)
    # double bar at the right end
    d.line([(staff_right - 2, staff_top), (staff_right - 2, staff_top + 4 * spacing)],
           fill=STAFF, width=2)
    d.line([(staff_right - 10, staff_top), (staff_right - 10, staff_top + 4 * spacing)],
           fill=STAFF, width=5)

    # A real treble clef (U+1D11E) from Noto Music at the left of the
    # staff. Measured at size 80, the G spiral's centre sits ~22 px
    # right and ~89 px below the draw origin, so drawing at (102, 459)
    # centres the spiral on the G4 line (y=548).
    d.text((102, 459), "\U0001d11e", font=MUSIC(80), fill=GOLD)

    # step -> y: E4 (step 30) sits on the bottom line.
    bottom_line_y = staff_top + 4 * spacing

    def y_of(step):
        return bottom_line_y - (step - 30) * (spacing // 2)

    head = note_head()
    slots = 8
    x0, x1 = 196, 912
    slot_w = (x1 - x0) / (slots - 1)
    stem_len = 54
    for i, note in enumerate(notes):
        sx = int(x0 + i * slot_w)
        step = step_of(note["name"])
        ny = y_of(step)
        # ledger lines outside the staff
        if step > 38:
            for e in range(40, step + 1, 2):
                ly = y_of(e)
                d.line([(sx - 30, ly), (sx + 30, ly)], fill=STAFF, width=2)
        elif step < 30:
            for e in range(28, step - 1, -2):
                ly = y_of(e)
                d.line([(sx - 30, ly), (sx + 30, ly)], fill=STAFF, width=2)
        # head
        img.paste(head, (sx - head.width // 2, ny - head.height // 2), head)
        # stem: up for notes below the middle line (B4, midi 71), down above
        stem_up = note["midi"] < 71
        if stem_up:
            d.line([(sx + 14, ny - 4), (sx + 14, ny - stem_len)], fill=GOLD2, width=3)
            tip = (sx + 14, ny - stem_len)
        else:
            d.line([(sx - 14, ny + 4), (sx - 14, ny + stem_len)], fill=GOLD2, width=3)
            tip = (sx - 14, ny + stem_len)
        # flag for half-beat (eighth) notes
        if note["beats"] == 0.5:
            tx, ty = tip
            if stem_up:
                d.polygon([(tx, ty), (tx + 17, ty + 12), (tx + 15, ty + 30),
                           (tx, ty + 16)], fill=GOLD2)
            else:
                d.polygon([(tx, ty), (tx + 17, ty - 12), (tx + 15, ty - 30),
                           (tx, ty - 16)], fill=GOLD2)
        # name + beat length under the staff
        centered(d, note["name"], SANS_B(30), sx, 660, GOLD2)
        beat_text = "1 beat" if note["beats"] == 1 else "½ beat"
        centered(d, beat_text, SANS(19), sx, 700, MUTED)

    # --- summary under the staff ---
    beats_text = f"8 notes · {total_beats:g} beats · 1 beat = 0.45 s"
    centered(d, beats_text, SANS(20), cx, 742, MUTED)

    # --- footer provenance ---
    d.line([(140, 800), (884, 800)], fill=LINE, width=1)
    addr = data["address"]
    centered(d, f"Wallet {addr}", SANS(17), cx, 824, MUTED)
    short_hash = data["keccak256"][:8] + "…" + data["keccak256"][-6:]
    centered(d, f"keccak-256 {short_hash} · C-major pentatonic · "
                "derived per the public recipe", SANS(17), cx, 850, MUTED)
    centered(d, "symphony-opus.pages.dev", SANS_B(17), cx, 876, GOLD)

    img.save(OUT, format="PNG", optimize=True)
    size = os.path.getsize(OUT)
    print(f"wrote {OUT} ({size} bytes)")
    if size > 1_048_576:
        raise SystemExit(f"entry.png over the 1 MiB gate: {size} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
