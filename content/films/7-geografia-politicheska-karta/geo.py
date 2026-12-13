# Карта на Европа от world-atlas (Natural Earth 50m, свободни данни) → полигони в пиксели
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
T = json.load(open(os.path.join(HERE, "countries-50m.json")))
tr = T["transform"]; sx, sy = tr["scale"]; tx, ty = tr["translate"]
ARCS = []
for a in T["arcs"]:
    x = y = 0; pts = []
    for dx, dy in a:
        x += dx; y += dy; pts.append((x * sx + tx, y * sy + ty))
    ARCS.append(pts)

def ring(idx):
    out = []
    for i in idx:
        a = ARCS[i] if i >= 0 else ARCS[~i][::-1]
        out.extend(a if not out else a[1:])
    return out

COUNTRIES = {}
for g in T["objects"]["countries"]["geometries"]:
    n = g["properties"]["name"]
    if g["type"] == "Polygon": polys = [g["arcs"]]
    elif g["type"] == "MultiPolygon": polys = g["arcs"]
    else: continue
    COUNTRIES[n] = [[ring(r) for r in p] for p in polys]

def make_proj(lon0, lat0, cx, cy, scale):
    """азимутална равноплощна проекция с център (lon0, lat0) → пиксели"""
    l0, p0 = math.radians(lon0), math.radians(lat0)
    def P(lon, lat):
        l, p = math.radians(lon), math.radians(lat)
        c = math.sin(p0) * math.sin(p) + math.cos(p0) * math.cos(p) * math.cos(l - l0)
        k = math.sqrt(2 / (1 + c))
        x = k * math.cos(p) * math.sin(l - l0)
        y = k * (math.cos(p0) * math.sin(p) - math.sin(p0) * math.cos(p) * math.cos(l - l0))
        return cx + x * scale, cy - y * scale
    return P
