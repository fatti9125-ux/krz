"""Real geography for map scenes. Borders: Natural Earth 1:10m admin-0 via the world-atlas npm package (TopoJSON, ISC/public domain).
Terrain: NASA Blue Marble Next Generation (bmng.jpg) + Natural Earth shaded relief (shadedrelief.jpg) shipped in the basemap-data
PyPI wheel (public domain). Projection: equirectangular with lon scaled by cos(lat0) (small-area plate carree)."""
import os, json, zipfile, io
import numpy as np, cv2
HERE = os.path.dirname(os.path.abspath(__file__))
BMD = os.environ.get("KRZ_BMD", "/tmp/claude-0/-home-user-krz/6f30b06b-3589-5245-bed6-ff456548f97b/scratchpad/geo/mpl_toolkits/basemap_data")
ISO = {"BFA": 854, "MLI": 466, "NER": 562, "GHA": 288, "CIV": 384, "TGO": 768, "BEN": 204, "MDG": 450, "MAR": 504, "FRA": 250, "SEN": 686,
       "GIN": 324, "NGA": 566, "DZA": 12, "MRT": 478}


def _topo():
    t = json.load(open(os.path.join(HERE, "countries-10m.json"))); sc, tr = t["transform"]["scale"], t["transform"]["translate"]
    arcs = []
    for a in t["arcs"]:
        q = np.cumsum(np.array(a, np.float64), 0); arcs.append(q * sc + tr)
    return t, arcs


_T = None


def country(iso_num):
    """List of rings (Nx2 lon/lat arrays) for a country id (numeric ISO as string in world-atlas)."""
    global _T
    if _T is None: _T = _topo()
    t, arcs = _T
    for g in t["objects"]["countries"]["geometries"]:
        if g.get("id") == f"{iso_num:03d}":
            polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
            rings = []
            for poly in polys:
                for ring in poly[:1]:                      # outer ring only
                    pts = []
                    for k in ring:
                        a = arcs[k] if k >= 0 else arcs[~k][::-1]
                        pts.extend(a[1:] if pts else a)
                    rings.append(np.array(pts))
            return rings
    raise KeyError(iso_num)


class Proj:
    """Map lon/lat to pixels for a canvas of w x h centred on (lon0, lat0) at ppd pixels per degree of latitude."""
    def __init__(self, w, h, lon0, lat0, ppd):
        self.w, self.h, self.lon0, self.lat0, self.ppd = w, h, lon0, lat0, ppd; self.k = np.cos(np.deg2rad(lat0))
    def __call__(self, lon, lat):
        return self.w / 2 + (np.asarray(lon) - self.lon0) * self.ppd * self.k, self.h / 2 - (np.asarray(lat) - self.lat0) * self.ppd
    def inv(self, x, y):
        return self.lon0 + (np.asarray(x) - self.w / 2) / (self.ppd * self.k), self.lat0 - (np.asarray(y) - self.h / 2) / self.ppd


def raster(name, proj):
    """Resample a global equirectangular raster (bmng / shadedrelief / etopo1) onto the projection (bicubic)."""
    im = cv2.cvtColor(cv2.imread(os.path.join(BMD, name + ".jpg")), cv2.COLOR_BGR2RGB).astype(np.float32) / 255
    H_, W_ = im.shape[:2]; yy, xx = np.mgrid[0:proj.h, 0:proj.w].astype(np.float32); lon, lat = proj.inv(xx, yy)
    mx = ((lon + 180) / 360 * W_ - 0.5).astype(np.float32); my = ((90 - lat) / 180 * H_ - 0.5).astype(np.float32)
    return cv2.remap(im, mx, my, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)


def ring_px(ring, proj):
    x, y = proj(ring[:, 0], ring[:, 1]); return np.stack([x, y], 1)


def all_rings(bbox=None):
    """Outer rings of every country (optionally only those intersecting bbox=(lon0, lat0, lon1, lat1))."""
    global _T
    if _T is None: _T = _topo()
    out = []
    for g in _T[0]["objects"]["countries"]["geometries"]:
        if "id" not in g: continue
        try: rings = country(int(g["id"]))
        except (KeyError, ValueError): continue
        for r in rings:
            if bbox is None or (r[:, 0].max() >= bbox[0] and r[:, 0].min() <= bbox[2] and r[:, 1].max() >= bbox[1] and r[:, 1].min() <= bbox[3]): out.append(r)
    return out
