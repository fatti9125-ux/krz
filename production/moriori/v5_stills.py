"""Render stills from v5 shots: python3 v5_stills.py OUT.jpg name1,name2 [times per shot: auto 3 per shot]"""
import os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import numpy as np, cv2
import shots3
out, names = sys.argv[1], sys.argv[2].split(",")
seq = shots3.SEQ; tiles = []
for i, (nm, t0, fac, tin) in enumerate(seq):
    if not any(nm.startswith(n) for n in names): continue
    t1 = seq[i + 1][1] if i + 1 < len(seq) else t0 + 8
    a = time.time(); sh = fac(); b = time.time()
    for q in (0.12, 0.5, 0.9):
        t = t0 + (t1 - t0) * q; f = sh.frame(t)
        im = cv2.resize((np.clip(f, 0, 1) * 255).astype(np.uint8), (640, 360), interpolation=cv2.INTER_AREA)
        cv2.putText(im, f"{nm} {t:.1f}", (8, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)
        tiles.append(im)
    print(f"{nm}: build {b - a:.0f}s, frame {(time.time() - b) / 3:.2f}s", flush=True)
rows = [np.concatenate(tiles[k:k + 3], 1) for k in range(0, len(tiles), 3)]
cv2.imwrite(out, cv2.cvtColor(np.concatenate(rows, 0), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
