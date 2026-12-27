"""Rebuild assets/world.json (country outlines for the map) from Natural Earth, public domain.
Only needed if you want a different level of detail; the kit already ships a built world.json.

Save these two files next to this script as ne_110m.geojson and ne_50m.geojson, then run: python make_geo.py
https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_110m_admin_0_countries.geojson
https://raw.githubusercontent.com/nvkelso/natural-earth-vector/master/geojson/ne_50m_admin_0_countries.geojson
"""
import json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent

def simplify(pts, tol):
    """Douglas-Peucker on a ring, iterative."""
    if len(pts) < 5: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True
    stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop()
        (x1, y1), (x2, y2) = pts[a], pts[b]
        dx, dy = x2 - x1, y2 - y1; n = (dx * dx + dy * dy) ** .5 or 1e-12
        best, at = 0, None
        for i in range(a + 1, b):
            d = abs(dy * (pts[i][0] - x1) - dx * (pts[i][1] - y1)) / n if n > 1e-11 else ((pts[i][0] - x1) ** 2 + (pts[i][1] - y1) ** 2) ** .5
            if d > best: best, at = d, i
        if at is not None and best > tol:
            keep[at] = True; stack += [(a, at), (at, b)]
    return [p for p, k in zip(pts, keep) if k]

def rings(feature):
    g = feature["geometry"]
    polys = g["coordinates"] if g["type"] == "MultiPolygon" else [g["coordinates"]]
    return [poly[0] for poly in polys]   # outer rings only; lakes inside countries are not drawn

def level(features, keep, tol, scale, min_area=0):
    """Rings of the kept countries as [[x0, y0, dx, dy, ...], [start, kind, start, kind, ...]] in units of 1/scale degree.
    A stretch of a ring is kind 1 when another country has the very same segments (a land border) and kind 0 when it is coast.
    Each stretch is simplified on its own, end points kept, so the two sides of a border stay identical."""
    name = lambda f: f["properties"].get("ADM0_A3")
    key = lambda a, b: tuple(sorted(((round(a[0], 5), round(a[1], 5)), (round(b[0], 5), round(b[1], 5)))))
    seen = {}
    for f in features:
        for r in rings(f):
            for a, b in zip(r, r[1:]): seen[key(a, b)] = seen.get(key(a, b), 0) + 1
    out = []
    for f in features:
        if name(f) not in keep: continue
        for r in rings(f):
            xs, ys = [q[0] for q in r], [q[1] for q in r]
            if (max(xs) - min(xs)) * (max(ys) - min(ys)) < min_area: continue
            pts = [tuple(q[:2]) for q in r[:-1]]; n = len(pts)
            if n < 3: continue
            kind = [int(seen[key(pts[i], pts[(i + 1) % n])] > 1) for i in range(n)]
            start = next((i for i in range(n) if kind[i] != kind[i - 1]), 0)
            pts, kind = pts[start:] + pts[:start], kind[start:] + kind[:start]
            runs, i = [], 0
            while i < n:
                j = i
                while j + 1 < n and kind[j + 1] == kind[i]: j += 1
                runs.append((kind[i], pts[i:j + 1] + [pts[(j + 1) % n]])); i = j + 1
            flat, marks, px, py, count = [], [], 0, 0, 0
            for k, run in runs:
                run = simplify(run, tol) if tol else run
                marks += [count, k]
                for x, y in run[:-1]:
                    ix, iy = round(x * scale), round(y * scale)
                    if count and ix == px and iy == py: continue
                    flat += [ix - px, iy - py]; px, py = ix, iy; count += 1
            if count >= 4: out.append([flat, marks])
    return out


def main(raw=HERE):
    read = lambda n: json.loads((Path(raw) / n).read_text(encoding="utf-8"))["features"]
    w110, w50 = read("ne_110m.geojson"), read("ne_50m.geojson")
    name = lambda f: f["properties"].get("ADM0_A3")
    k110 = {name(f) for f in w110} - {"ATA"}
    k50 = {name(f) for f in w50} - {"ATA"}
    labels = []
    for f in w50:
        p = f["properties"]
        if name(f) == "ATA" or p.get("LABEL_X") is None: continue
        labels.append([p.get("NAME_HE") or p.get("NAME"), p.get("NAME_EN") or p.get("NAME"), round(p["LABEL_Y"], 2), round(p["LABEL_X"], 2), p.get("LABELRANK", 5)])
    out = dict(far=level(w110, k110, 0, 100), fine=level(w50, k50, .006, 500, .01), labels=labels)
    dst = HERE.parent / "assets" / "world.json"
    dst.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print({k: len(v) for k, v in out.items()}, dst.stat().st_size, "bytes")

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else HERE)
