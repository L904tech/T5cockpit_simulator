#!/usr/bin/env python3
"""Build the terrain height grid for T5cockpit_Simulator.

Downloads AWS Terrain Tiles (Mapzen "terrarium" encoding; public, no sign-in) for the area the app shows and
resamples them onto a regular latitude/longitude grid, written as little-endian int16 metres (sea and anything
below sea level = 0) to terrain/heights.bin, with terrain/meta.json describing the grid.

The app exaggerates the heights (2x), levels RAF Binbrook and fades the heights out towards the edge of the map.

Runs inside the GitHub Action (which has normal internet access). Usage:
    python tools/build_terrain.py site/terrain
Tiles are cached in .tile-cache/terrarium so later runs only download what is missing.
"""
import concurrent.futures as cf
import io
import json
import math
import os
import struct
import sys

import requests
from PIL import Image

URL = "https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{z}/{x}/{y}.png"
OUT = sys.argv[1] if len(sys.argv) > 1 else "site/terrain"
CACHE = os.path.join(os.environ.get("TILE_CACHE", ".tile-cache"), "terrarium")
Z = 10                                             # about 95 m per pixel at this latitude
AREA = dict(n=54.85, s=52.95, w=-1.70, e=1.00)     # the map (54.8-53.0N, 1.6W-0.9E) plus a margin
NX, NY = 460, 480                                  # grid: about 390 m east-west, 440 m north-south

session = requests.Session()
session.headers["User-Agent"] = "T5cockpit_Simulator terrain builder (personal, non-commercial)"


def tile_xy(lat, lon, z):
    n = 2 ** z
    x = (lon + 180) / 360 * n
    y = (1 - math.log(math.tan(math.radians(lat)) + 1 / math.cos(math.radians(lat))) / math.pi) / 2 * n
    return x, y


def fetch(z, x, y):
    path = os.path.join(CACHE, str(z), str(x), f"{y}.png")
    if not os.path.exists(path):
        r = session.get(URL.format(z=z, x=x, y=y), timeout=60)
        r.raise_for_status()
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "wb") as f:
            f.write(r.content)
    return (x, y), Image.open(path).convert("RGB")


def main():
    os.makedirs(OUT, exist_ok=True)
    x0, y0 = tile_xy(AREA["n"], AREA["w"], Z)
    x1, y1 = tile_xy(AREA["s"], AREA["e"], Z)
    tx0, ty0, tx1, ty1 = int(x0), int(y0), int(x1), int(y1)
    jobs = [(Z, x, y) for x in range(tx0, tx1 + 1) for y in range(ty0, ty1 + 1)]
    print(f"terrain: {len(jobs)} tiles at zoom {Z}")
    tiles = {}
    with cf.ThreadPoolExecutor(8) as ex:
        for key, im in ex.map(lambda j: fetch(*j), jobs):
            tiles[key] = im.load()

    def raw(px, py):  # height in metres at a global pixel position (z, 256 px tiles)
        tx, ty = int(px // 256), int(py // 256)
        p = tiles.get((tx, ty))
        if p is None:
            return 0.0
        r, g, b = p[int(px % 256), int(py % 256)]
        return r * 256 + g + b / 256 - 32768

    def sample(lat, lon):  # bilinear between pixel centres
        fx, fy = tile_xy(lat, lon, Z)
        px, py = fx * 256 - .5, fy * 256 - .5
        ix, iy = math.floor(px), math.floor(py)
        ax, ay = px - ix, py - iy
        h00, h10 = raw(ix, iy), raw(ix + 1, iy)
        h01, h11 = raw(ix, iy + 1), raw(ix + 1, iy + 1)
        return (h00 * (1 - ax) + h10 * ax) * (1 - ay) + (h01 * (1 - ax) + h11 * ax) * ay

    out = bytearray()
    top = 0
    for j in range(NY):                          # row 0 = north
        lat = AREA["n"] + (AREA["s"] - AREA["n"]) * j / (NY - 1)
        for i in range(NX):
            lon = AREA["w"] + (AREA["e"] - AREA["w"]) * i / (NX - 1)
            h = max(0, int(round(sample(lat, lon))))
            top = max(top, h)
            out += struct.pack("<h", min(h, 32767))
    with open(os.path.join(OUT, "heights.bin"), "wb") as f:
        f.write(out)
    meta = dict(AREA, nx=NX, ny=NY, format="int16le metres, row 0 north, sea = 0",
                credit="Terrain: AWS Terrain Tiles (Mapzen; SRTM, EU-DEM, GMTED and others)")
    with open(os.path.join(OUT, "meta.json"), "w") as f:
        json.dump(meta, f)
    print(f"terrain: wrote {NX}x{NY} grid, highest point {top} m")


if __name__ == "__main__":
    main()
