#!/usr/bin/env python3
"""Frame-by-frame reference study tools. Needs ffmpeg, numpy, opencv-python-headless.

  study.py extract clip.mp4 FRAMES/                         every frame -> 0000.jpg (0-based)
  study.py sheet   FRAMES/ out.jpg --range 0 48 [--step 1] [--cols 8] [--width 240] [--box x,y,w,h]
  study.py metrics FRAMES/ out.csv                          per-frame change + fitted camera dx,dy,scale; prints cut candidates
  study.py stab    FRAMES/ out.jpg --range a b --ref f --box x,y,w,h [--step 1] [--cols 6] [--width 310]
                                                            crop locked to the painting; whatever still moves is acting or FX
  study.py loop    FRAMES/ --range a b --ref f --box x,y,w,h --lags 24 130
                                                            loop period of an effect, camera removed

Run with python3 -I. Frame numbers are 0-based. `stab` drifts if the box leaves the frame or
moving art outweighs fixed art, so check that the background really is still in its output.
"""
import argparse, csv, glob, os, subprocess
import cv2, numpy as np
cv2.setNumThreads(1)

def rd(d, i):
    im = cv2.imread(os.path.join(d, f'{i:04d}.jpg'))
    if im is None: raise SystemExit(f'missing frame {i} in {d}')
    return im
gray = lambda im: cv2.cvtColor(im, cv2.COLOR_BGR2GRAY)

def fit(p, g):
    """Similarity transform p->g from tracked texture; None when there is too little to track."""
    pts = cv2.goodFeaturesToTrack(p, 600, .01, 8)
    if pts is None or len(pts) < 12: return None, 0
    kw = dict(winSize=(25, 25), maxLevel=4)
    q, a, _ = cv2.calcOpticalFlowPyrLK(p, g, pts, None, **kw)
    b, _, _ = cv2.calcOpticalFlowPyrLK(g, p, q, None, **kw)
    ok = (a.ravel() > 0) & (np.linalg.norm((b - pts).reshape(-1, 2), axis=1) < .5)
    if ok.sum() < 12: return None, 0
    M, inl = cv2.estimateAffinePartial2D(pts.reshape(-1, 2)[ok], q.reshape(-1, 2)[ok],
                                         ransacReprojThreshold=.6, maxIters=4000)
    return (None, 0) if M is None else (np.vstack([M, [0, 0, 1]]), int(inl.sum()))

def locked(d, a, b, ref, box, width):
    """Yield (frame, crop) for a..b-1 with the camera path removed."""
    T = {ref: np.eye(3)}
    for rng in (range(ref + 1, b), range(ref - 1, a - 1, -1)):
        g0, A = gray(rd(d, ref)), np.eye(3)
        for i in rng:
            g = gray(rd(d, i)); M, _ = fit(g0, g)
            if M is None: break                      # lost registration: stop rather than guess
            A = M @ A; T[i] = A; g0 = g
    x, y, w, h = box; k = width / w
    for i in range(a, b):
        if i in T:
            V = np.array([[k, 0, -x * k], [0, k, -y * k], [0, 0, 1.]]) @ np.linalg.inv(T[i])
            yield i, cv2.warpPerspective(rd(d, i), V, (width, round(h * k)),
                                         flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)

def tile(out, items, cols):
    ims = []
    for i, im in items:
        im = im.copy(); cv2.rectangle(im, (0, 0), (40, 13), (0, 0, 0), -1)
        cv2.putText(im, str(i), (2, 10), 0, .36, (0, 255, 255), 1, cv2.LINE_AA)
        ims.append(np.pad(im, ((1, 1), (1, 1), (0, 0))))
    if not ims: raise SystemExit('no frames in range')
    while len(ims) % cols: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(out, np.vstack([np.hstack(ims[i:i + cols]) for i in range(0, len(ims), cols)]),
                [cv2.IMWRITE_JPEG_QUALITY, 88])

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('cmd', choices='extract sheet metrics stab loop'.split())
    ap.add_argument('src'); ap.add_argument('out', nargs='?')
    ap.add_argument('--range', nargs=2, type=int); ap.add_argument('--ref', type=int)
    ap.add_argument('--box', type=lambda s: tuple(map(int, s.split(','))))
    ap.add_argument('--step', type=int, default=1); ap.add_argument('--cols', type=int)
    ap.add_argument('--width', type=int); ap.add_argument('--lags', nargs=2, type=int, default=(12, 130))
    a = ap.parse_args()
    if a.cmd != 'loop' and not a.out: ap.error('output path required')
    if a.cmd in ('stab', 'loop') and not (a.range and a.box): ap.error('--range and --box required')
    ref = a.ref if a.ref is not None else (a.range[1] - 1 if a.range else None)

    if a.cmd == 'extract':
        os.makedirs(a.out, exist_ok=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-i', a.src, '-fps_mode', 'passthrough', '-start_number', '0',
                        '-q:v', '2', os.path.join(a.out, '%04d.jpg')], check=True)
        print(len(glob.glob(os.path.join(a.out, '*.jpg'))), 'frames')
    elif a.cmd == 'sheet':
        items, w = [], a.width or 240
        for i in range(*a.range, a.step):
            im = rd(a.src, i)
            if a.box: x, y, W, H = a.box; im = im[y:y + H, x:x + W]
            items.append((i, cv2.resize(im, (w, round(im.shape[0] * w / im.shape[1])), interpolation=cv2.INTER_AREA)))
        tile(a.out, items, a.cols or 8)
    elif a.cmd == 'stab':
        items, prev, act = [], None, []
        for i, im in locked(a.src, *a.range, ref, a.box, a.width or 310):
            if prev is not None: act.append((round(float(np.abs(im.astype(int) - prev).mean()), 2), i))
            prev = im.astype(int)
            if (i - a.range[0]) % a.step == 0: items.append((i, im))
        tile(a.out, items, a.cols or 6)
        print('largest residual changes (frame, value):', [(i, v) for v, i in sorted(act, reverse=True)[:8]],
              'median', np.median([v for v, _ in act]))
    elif a.cmd == 'loop':
        X = np.stack([cv2.GaussianBlur(gray(im), (0, 0), 1.5).astype(np.float32)
                      for _, im in locked(a.src, *a.range, ref, a.box, 240)])
        m = X.std(0); m = m > np.percentile(m, 80)          # judge only the pixels that move
        r = [(round(float(np.abs(X[L:] - X[:-L])[:, m].mean()), 2), L) for L in range(a.lags[0], min(a.lags[1], len(X) - 8))]
        print('best lags (frames, error):', [(L, e) for e, L in sorted(r)[:5]],
              '| typical error', round(float(np.median([e for e, _ in r])), 2))
    else:
        n = len(glob.glob(os.path.join(a.src, '*.jpg'))); p, cuts = gray(rd(a.src, 0)), []
        with open(a.out, 'w', newline='') as fh:
            w = csv.writer(fh); w.writerow('frame changed dx dy scale inliers'.split())
            w.writerow([0, 0, 0, 0, 1, 0])
            for i in range(1, n):
                g = gray(rd(a.src, i)); ch = float((cv2.absdiff(g, p) > 18).mean()); M, k = fit(p, g)
                if ch > .5 and k < 40: cuts.append(i)
                if M is None: w.writerow([i, round(ch, 4), '', '', '', 0])
                else:
                    c = np.array([g.shape[1] / 2, g.shape[0] / 2, 1]); d = (M @ c - c)[:2]
                    w.writerow([i, round(ch, 4), round(d[0], 3), round(d[1], 3), round(float(np.hypot(M[0, 0], M[1, 0])), 5), k])
                p = g
        print('cut candidates (confirm by eye):', cuts)

if __name__ == '__main__': main()
