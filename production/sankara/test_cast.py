"""Paint test figures and show them over a dark and a light background: python3 test_cast.py OUT.png name:view:arms ..."""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cv2, cast
out = sys.argv[1]; tiles = []
for spec in sys.argv[2:]:
    nm, view, arms = (spec.split(":") + ["3q", "down"])[:3]
    arms = arms.split("+") if "+" in arms else arms
    t = time.time(); f = cast.paint(nm, 900, view=view, arms=arms, seed=1); print(nm, f"{time.time() - t:.0f}s", flush=True)
    for bgc in ((0.15, 0.12, 0.2), (0.93, 0.88, 0.78)):
        W = 640; can = np.ones((940, W, 3), np.float32) * bgc; h, w = f.shape[:2]; w = min(w, W); x0 = (W - w) // 2
        a = f[:, :w, 3:4]; can[940 - h:, x0:x0 + w] = can[940 - h:, x0:x0 + w] * (1 - a) + f[:, :w, :3] * a; tiles.append(can)
cv2.imwrite(out, cv2.cvtColor((np.concatenate(tiles, 1) * 255).astype(np.uint8), cv2.COLOR_RGB2BGR))
