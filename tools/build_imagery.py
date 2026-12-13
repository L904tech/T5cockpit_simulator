#!/usr/bin/env python3
"""Build the satellite imagery pack for T5cockpit_Simulator.

Downloads Sentinel-2 cloudless tiles (EOX IT Services GmbH, https://s2maps.eu)
for North Lincolnshire and the Yorkshire coast, stitches them into a few large
JPEG chunks and writes imagery/manifest.json for the app.

Runs inside the GitHub Action (which has normal internet access). Usage:
    python tools/build_imagery.py site/imagery
Tiles are cached in .tile-cache so later runs only download what is missing.
"""
import concurrent.futures as cf
import json
import math
import os
import sys
import time

import requests
from PIL import Image

LAYER = os.environ.get("S2_LAYER", "s2cloudless-2024_3857")
YEAR = LAYER.split("-")[1].split("_")[0]
URL = "https://tiles.maps.eox.at/wmts/1.0.0/{layer}/default/g/{z}/{y}/{x}.jpg"
OUT = sys.argv[1] if len(sys.argv) > 1 else "site/imagery"
CACHE = os.environ.get("TILE_CACHE", ".tile-cache")

# Areas (degrees). Overview covers everything the app can show; detail covers
# the Binbrook -> Grimsby -> Humber -> Whitby corridor; airfield is RAF Binbrook.
OVERVIEW = dict(z=10, n=54.8, s=53.0, w=-1.6, e=0.9)
DETAIL = dict(z=13, n=54.58, s=53.32, w=-1.05, e=0.30, chunk=8)
# Maximum detail: the same corridor again at zoom 14 (~5.6 m per pixel here; Sentinel-2 is 10 m native,
# so finer zooms only enlarge pixels). The app streams these only near the aircraft. FINE_Z=0 skips them.
FINE = dict(DETAIL, z=int(os.environ.get("FINE_Z", "14")))
BINBROOK = (53.4467, -0.2092)
AIRFIELD_Z, AIRFIELD_TILES = 14, 8

session = requests.Session()
session.headers["User-Agent"] = "T5cockpit_Simulator imagery builder (personal, non-commercial)"


def lon2x(lon, z): return (lon + 180) / 360 * 2 ** z
def lat2y(lat, z):
    r = math.radians(lat)
    return (1 - math.log(math.tan(r) + 1 / math.cos(r)) / math.pi) / 2 * 2 ** z
def x2lon(x, z): return x / 2 ** z * 360 - 180
def y2lat(y, z): return math.degrees(math.atan(math.sinh(math.pi - 2 * math.pi * y / 2 ** z)))


def tile(z, x, y):
    path = os.path.join(CACHE, str(z), str(x), f"{y}.jpg")
    if os.path.exists(path) and os.path.getsize(path) > 0:
        return path
    os.makedirs(os.path.dirname(path), exist_ok=True)
    for attempt in range(5):
        try:
            r = session.get(URL.format(layer=LAYER, z=z, x=x, y=y), timeout=30)
            if r.status_code == 200:
                with open(path, "wb") as f:
                    f.write(r.content)
                return path
            if r.status_code == 404:
                return None
        except requests.RequestException:
            pass
        time.sleep(2 * (attempt + 1))
    print(f"  gave up on {z}/{x}/{y}", flush=True)
    return None


def stitch(z, x0, y0, nx, ny, name, quality=80):
    jobs = [(x, y) for y in range(y0, y0 + ny) for x in range(x0, x0 + nx)]
    with cf.ThreadPoolExecutor(6) as ex:
        paths = list(ex.map(lambda t: tile(z, *t), jobs))
    img = Image.new("RGB", (nx * 256, ny * 256), (63, 106, 132))
    for (x, y), p in zip(jobs, paths):
        if p:
            try:
                img.paste(Image.open(p).convert("RGB"), ((x - x0) * 256, (y - y0) * 256))
            except Exception as err:  # a damaged tile just stays sea-coloured
                print(f"  bad tile {z}/{x}/{y}: {err}", flush=True)
    img.save(os.path.join(OUT, name), quality=quality, optimize=True, progressive=True)
    print(f"  wrote {name} ({img.width}x{img.height})", flush=True)
    return {"file": name, "z": z, "n": y2lat(y0, z), "s": y2lat(y0 + ny, z), "w": x2lon(x0, z), "e": x2lon(x0 + nx, z)}


def tile_range(a):
    z = a["z"]
    x0, x1 = int(lon2x(a["w"], z)), int(lon2x(a["e"], z))
    y0, y1 = int(lat2y(a["n"], z)), int(lat2y(a["s"], z))
    return x0, y0, x1 - x0 + 1, y1 - y0 + 1


def chunks(a):
    out, c = [], a["chunk"]
    x0, y0, nx, ny = tile_range(a)
    for cy in range(y0, y0 + ny, c):
        for cx in range(x0, x0 + nx, c):
            out.append(stitch(a["z"], cx, cy, c, c, f"d{a['z']}_{cx}_{cy}.jpg"))
    return out


def main():
    os.makedirs(OUT, exist_ok=True)
    print("Overview…", flush=True)
    x0, y0, nx, ny = tile_range(OVERVIEW)
    overview = stitch(OVERVIEW["z"], x0, y0, nx, ny, "overview.jpg", quality=82)

    print("Detail chunks…", flush=True)
    detail = chunks(DETAIL)
    fine = []
    if FINE["z"]:
        print("Fine (maximum detail) chunks…", flush=True)
        fine = chunks(FINE)

    print("Airfield…", flush=True)
    z, n = AIRFIELD_Z, AIRFIELD_TILES
    bx, by = int(lon2x(BINBROOK[1], z)), int(lat2y(BINBROOK[0], z))
    airfield = stitch(z, bx - n // 2, by - n // 2, n, n, "binbrook.jpg", quality=84)

    manifest = {
        "layer": LAYER,
        "credit": f"Contains modified Copernicus Sentinel data {YEAR}",
        "overview": overview,
        "detail": detail,
        "fine": fine,
        "airfield": airfield,
    }
    with open(os.path.join(OUT, "manifest.json"), "w") as f:
        json.dump(manifest, f, indent=1)
    total = sum(os.path.getsize(os.path.join(OUT, p)) for p in os.listdir(OUT))
    print(f"Done: {len(detail)} detail + {len(fine)} fine chunks, {total / 1048576:.1f} MB", flush=True)


if __name__ == "__main__":
    main()
