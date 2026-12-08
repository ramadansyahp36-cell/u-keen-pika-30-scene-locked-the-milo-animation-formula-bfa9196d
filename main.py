#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

Writes one fresh formula (prompt template + workflow + tool chain + settings
+ scene-by-scene application) for AI animation video of Milo the Orange Cat
and the Rain Lantern to /output/entry.txt. Deterministic, offline, stdlib only.
"""
import hashlib
import os
import sys

FORMULA = """MILO SCENE-LOCK - paste this block verbatim at the top of every shot prompt; change only [SCENE]. CAT: Milo, small orange tabby, cream belly, green eyes, red scarf, same proportions, cel-shaded 3D, soft rim light. LOOK: rainy night street, teal-blue shadows, warm amber lantern glow, 24fps, 1080p, slow dolly-in, shallow depth. SOUND: rain loop -18dB, lantern hum 220Hz -24dB, piano motif C-Am-F-G, no dialogue. WORKFLOW: 1) lock still: seed 42 + same ref image; 2) Kling 2.1, 5s, cfg 0.6, motion 4; 3) CapCut grade: teal-amber LUT, +10 saturation; 4) compare cat, scarf, glow to previous shot - redo on drift. SCENES: S1 wide, rainy street, Milo shelters under awning, looks up. S2 tracking, follows dripping lantern light down the alley. S3 close-up, reaches the lantern, paws the glow, rain eases, hum swells. S4 crane up, lantern lights the street, Milo curls beneath it, glow holds, rain stops. CHECK: every shot, same cat, same scarf, same glow, same rain, same hum - any drift, redo the shot."""


def check(text):
    if not text or not text.strip():
        raise SystemExit("entry is empty or only whitespace")
    if not 1 <= len(text) <= 1000:
        raise SystemExit("entry length %d outside 1-1000" % len(text))
    if text != text.strip():
        raise SystemExit("entry has leading or trailing whitespace")
    if "  " in text:
        raise SystemExit("entry has double spaces")
    for needle in ("Milo", "lantern", "rain", "scarf", "CAT:", "SOUND:",
                   "WORKFLOW:", "SCENES:", "CHECK:"):
        if needle not in text:
            raise SystemExit("entry missing %r" % needle)
    if text.count("Milo") < 2:
        raise SystemExit("entry must name Milo in the lock and the scenes")
    if not text.endswith("."):
        raise SystemExit("entry must end with a full stop")
    for scene in ("S1", "S2", "S3", "S4"):
        if scene not in text:
            raise SystemExit("entry missing scene %s" % scene)
    for tool in ("Kling", "CapCut"):
        if tool not in text:
            raise SystemExit("entry missing tool %s" % tool)
    text.encode("utf-8")


def main(argv):
    check(FORMULA)
    out = argv[1] if len(argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    data = FORMULA.encode("utf-8")
    with open(out, "wb") as fh:
        fh.write(data)
    with open(out, "rb") as fh:
        back = fh.read()
    if back != data:
        raise SystemExit("read-back mismatch")
    print("wrote %d bytes to %s" % (len(data), out))
    print("sha256", hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main(sys.argv)
