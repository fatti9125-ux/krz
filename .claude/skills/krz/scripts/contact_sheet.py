#!/usr/bin/env python3
"""Labeled contact sheet / filmstrip with labels OUTSIDE the image.

Usage: python3 -I contact_sheet.py VIDEO OUT.png [--start F] [--end F] [--step N]
         [--cols C] [--width W] [--source-in SECONDS] [--crop x,y,w,h] [--fps 24]
--step 12 at 24 fps = 2 frames/s contact sheet; --step 1 = every-frame filmstrip.
--crop is in native pixels (inspect faces/eyes/text at native size; width 0 = native).
Labels: local frame id, local PTS, and source PTS when --source-in is given.
"""
import subprocess, sys, json
import numpy as np
from PIL import Image, ImageDraw

def arg(name, default, cast=str):
    return cast(sys.argv[sys.argv.index(name) + 1]) if name in sys.argv else default

def main():
    video, out = sys.argv[1], sys.argv[2]
    start, end, step = arg("--start", 0, int), arg("--end", -1, int), arg("--step", 12, int)
    cols, width, fps = arg("--cols", 6, int), arg("--width", 213, int), arg("--fps", 24.0, float)
    src_in = arg("--source-in", None, float); crop = arg("--crop", None)
    j = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                   "stream=width,height", "-of", "json", video], capture_output=True, text=True).stdout)
    W, H = j["streams"][0]["width"], j["streams"][0]["height"]
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", video, "-map", "0:v:0", "-an", "-fps_mode",
                          "passthrough", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    tiles = []; i = 0
    while True:
        b = p.stdout.read(W * H * 3)
        if len(b) < W * H * 3: break
        if i >= start and (end < 0 or i <= end) and (i - start) % step == 0:
            im = Image.fromarray(np.frombuffer(b, np.uint8).reshape(H, W, 3))
            if crop:
                x, y, w, h = map(int, crop.split(",")); im = im.crop((x, y, x + w, y + h))
            if width:
                im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
            lab = f"L{i:03d} {i / fps:.3f}s"
            if src_in is not None:
                s = src_in + i / fps; lab += f" | S{s:.3f} F{round(s * fps) - 1:06d}"
            if im.width < 170:
                lab = f"L{i:03d}"
            tiles.append((im, lab))
        if end >= 0 and i > end: break
        i += 1
    p.kill()
    tw, th = tiles[0][0].size; lh = 14; rows = -(-len(tiles) // cols)
    sheet = Image.new("RGB", (cols * (tw + 4), rows * (th + lh + 4)), (20, 20, 20)); d = ImageDraw.Draw(sheet)
    for k, (im, lab) in enumerate(tiles):
        x = (k % cols) * (tw + 4); y = (k // cols) * (th + lh + 4)
        d.text((x + 2, y + 1), lab, fill=(255, 230, 120)); sheet.paste(im, (x, y + lh))
    sheet.save(out); print(out, len(tiles), "tiles")

if __name__ == "__main__":
    main()
