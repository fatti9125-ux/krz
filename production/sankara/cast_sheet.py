"""Research-corrected character sheet: full-body views + close-up expressions for named cast. python3 cast_sheet.py OUT.png"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, cast, acting
out = sys.argv[1]; rows = []
for nm in ("sankara", "compaore"):
    tiles = []
    for view, arms in (("front", "down"), ("3q", ["down", "chest"]), ("3qr", ["hip", "down"]), ("side", "down")):
        f = cast.paint(nm, 900, view=view, arms=arms, seed=7)
        can = np.ones((940, 560, 3), np.float32) * (0.93, 0.88, 0.78); h, w = f.shape[:2]; w = min(w, 560); x0 = (560 - w) // 2
        a = f[:, :w, 3:4]; can[940 - h:, x0:x0 + w] = can[940 - h:, x0:x0 + w] * (1 - a) + f[:, :w, :3] * a
        cv2.putText(can, view, (10, 30), 0, 0.9, (0.2, 0.15, 0.1), 2); tiles.append(can)
    for ex, yaw in (("neutral", -0.35), ("smile", 0.3), ("grin", -0.2), ("stern", 0.0)):
        c = acting.Closeup(nm, 560, yaw=yaw, expr=ex, seed=11).img
        can = np.ones((940, 560, 3), np.float32) * (0.93, 0.88, 0.78); h, w = c.shape[:2]; s = min(1, 560 / w, 900 / h)
        c = cv2.resize(c, (int(w * s), int(h * s))); h, w = c.shape[:2]; x0 = (560 - w) // 2; a = c[..., 3:4]
        can[940 - h:, x0:x0 + w] = can[940 - h:, x0:x0 + w] * (1 - a) + c[..., :3] * a; cv2.putText(can, ex, (10, 30), 0, 0.9, (0.2, 0.15, 0.1), 2); tiles.append(can)
    rows.append(np.hstack(tiles))
cv2.imwrite(out, cv2.cvtColor((np.vstack(rows) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
