#!/usr/bin/env python3
"""Radio brightness of the galaxy SDSS J150855.09+373329.7 in three public sky surveys.

Reads the survey maps as FITS HiPS tiles from the CDS server and prints the peak
and the local noise at the galaxy and at a steady source 13 arcmin away.
Tiles are resampled, so peaks come out somewhat below the catalogue values.
Needs numpy, astropy, astropy-healpix.
"""
import csv, io, os, urllib.request
import numpy as np
import astropy.units as u
from astropy.io import fits
from astropy_healpix import HEALPix

TARGETS = [("galaxy", 227.2295911, 37.5582444),          # FIRST position, 1994
           ("steady neighbour", 227.16926, 37.76939)]  # brightness peak in RACS-mid
BASE = "https://alasky.cds.unistra.fr/"
MAPS = [("NVSS 1.4 GHz (1993-1996)", "NVSS/intensity", 5),
        ("RACS-low 0.8875 GHz (2019-2020)", "CASDA/CSIRO_P_RACS_low_I", 7),
        ("RACS-mid 1.3675 GHz (2020-2022)", "CASDA/CSIRO_P_RACS_mid_I", 7)]

def bits(p, shift):
    return sum(((p >> (2 * b + shift)) & 1) << b for b in range(9))

rows = []
for who, ra, dec in TARGETS:
    for name, path, order in MAPS:
        npix = int(HEALPix(2**order, order="nested").lonlat_to_healpix(ra * u.deg, dec * u.deg))
        url = f"{BASE}{path}/Norder{order}/Dir{npix // 10000 * 10000}/Npix{npix}.fits"
        with urllib.request.urlopen(url, timeout=90) as r:
            d = fits.open(io.BytesIO(r.read()), ignore_missing_end=True)[0].data.astype(float)
        p = int(HEALPix(2**order * 512, order="nested").lonlat_to_healpix(ra * u.deg, dec * u.deg)) - npix * 4**9
        i, j = 511 - bits(p, 0), bits(p, 1)
        peak = np.nanmax(d[max(i - 2, 0):i + 3, max(j - 2, 0):j + 3])
        w = d[max(i - 40, 0):i + 41, max(j - 40, 0):j + 41]
        noise = 1.4826 * np.nanmedian(np.abs(w - np.nanmedian(w)))
        rows.append([who, name, round(peak * 1e3, 2), round(noise * 1e3, 2)])
        print(f"{who:17s} {name:34s} peak {peak*1e3:6.2f} mJy/beam   local noise {noise*1e3:5.2f}")
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "map_values.csv")
with open(out, "w", newline="") as f:
    csv.writer(f).writerows([["target", "survey", "peak_mJy_beam", "local_noise_mJy_beam"], *rows])
