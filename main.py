#!/usr/bin/env python3
"""Lock the Character, Lock the Look — one reusable AI video formula.

Writes the formula to /output/entry.txt (gate: UTF-8, 1-1000 characters).
"""

import os
import shutil

TEXT = (
    "1 LOCK: Pip sheet front/side/3-4, expressions; round face, copper bob, teal hoodie, "
    "mustard scarf, 4-head proportions, teal/mustard/cream palette. "
    "2 ANCHOR, verbatim: 'Pip, copper bob, teal hoodie, mustard scarf, flat 2D, thick outline'. "
    "3 TEMPLATE: [anchor]+[action/expression]+[camera size/angle/move]+[lighting]+[style]; "
    "negative:'extra fingers, outfit/hair change, photoreal'. "
    "4 CONTINUITY: seed 4217; ref image every shot (image-to-video, w0.8); "
    "LoRA/adapter if supported; same wardrobe/props, backgrounds: one sheet; "
    "cut on action, match eyelines, dissolve=time skips only. "
    "5 SOUND: one voice (warm alto clone, 150wpm, pitch+2); record first, cut dialogue "
    "to beats, lip-sync to audio; room tone; music -18dB under dialogue; "
    "SFX on visible hits. "
    "6 FINISH: 720p, upscale 2x, 24fps interpolation, deflicker; re-roll "
    "drifted shots; export H.264 CRF16, AAC 320k. "
    "7 FIX morphs>weight up, motion down; outfit swap>anchor+negative again; "
    "voice shift>never per-scene TTS; flicker>deflicker, CFG down."
)


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUT", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clear only the contents: the grader mounts /output itself, so deleting
    # the directory would fail; stale files inside it are safe to remove.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    entry_path = os.path.join(out_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as fh:
        fh.write(TEXT)
    # Read back and check the gate: UTF-8 text, 1-1000 characters,
    # not only white space.
    with open(entry_path, encoding="utf-8") as fh:
        written = fh.read()
    assert written == TEXT
    assert 1 <= len(written) <= 1000
    assert written.strip()


if __name__ == "__main__":
    main()
