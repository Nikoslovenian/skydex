---
id: j1439-0042-radio-fading
name: "J1439-0042 in NGC 5705"
short_description: "A radio source in a spiral arm of NGC 5705 has faded about five times since 1996. It may be a supernova that nobody saw."
claim: "Candidate radio supernova. A compact radio source in a star-forming knot of NGC 5705, 44 arcsec from the nucleus, faded at 1.4 GHz from 47.7 ± 1.8 mJy (NVSS, 1996) and 42.0 mJy (FIRST, 1998) to 8.6 mJy (RACS-mid, 2020-2022), about five times, while a source 2.2 arcmin away stayed nearly constant. A spectrum taken by SDSS in April 2000 shows [Fe II], [N II] 5755 and a wider H-alpha component, the signature of dense shocked gas seen in the old supernova SN 1978K and absent in 39 comparable star-forming regions. We found no earlier report of either and no recorded supernova at the position."
claim_type: new discovery
status: candidate
kind: radio-transient-candidate
uat:
  - Radio transient sources
  - Supernovae
  - Extragalactic radio sources
moving: false
discoverer: "Nikolaj Gregorcic Möller (@Nikoslovenian)"
discovered_date: "2027-01-02"
viewer: data-plot
images:
  cutout: null
  fov_arcsec: 90
  survey: auto
coords:
  ra_deg: 219.958229
  dec_deg: -0.706311
  epoch_mjd: null
identifiers:
  - "FIRST J143949.9-004222"
  - "NVSS J143950-004224"
  - "RACS-MID J143950.0-004223"
  - "LEDA 1136724"
  - "SHOC 476"
  - "NGC 5705"
summary_rows:
  - label: "July 1996, 1.4 GHz"
    value: "47.7 ± 1.8 mJy"
    dim: "NVSS catalogue"
  - label: "August 1998, 1.4 GHz"
    value: "42.0 mJy"
    dim: "FIRST catalogue, integrated; peak 41.0 ± 0.15 mJy/beam"
  - label: "2020-2022, 1.37 GHz"
    value: "8.6 mJy"
    dim: "RACS-mid catalogue, integrated; peak 7.5 mJy/beam"
  - label: "April 2019, 0.89 GHz"
    value: "16.5 ± 1.9 mJy"
    dim: "RACS-low catalogue"
  - label: "2019, 3 GHz"
    value: "4.4 ± 0.4 mJy"
    dim: "VLASS epoch 1 quick look"
  - label: "1990, 4.85 GHz"
    value: "77 ± 11 mJy, blended"
    dim: "PMN J1439-0041; includes a second source 2.2 arcmin away"
  - label: "April 2000, optical spectrum"
    value: "[Fe II] 7155 at 9 sigma"
    dim: "SDSS; also [Fe II] 5158, [N II] 5755 and H-alpha with a component about 590 km/s wide (FWHM)"
  - label: "Distance"
    value: "about 19.6 Mpc"
    dim: "NGC 5705, Cosmicflows-3"
viewer_data:
  plot:
    made_from: {"file": "findings/code/j1439-0042-radio-fading/radio_fluxes.csv", "x": "year", "y": ["flux_mJy"], "err": "error_mJy", "by": "survey"}
    mode: "scatter"
    x_label: "Year"
    y_label: "Radio flux at 1.4 GHz (mJy)"
    series:
      - label: "NVSS 1.4 GHz"
        style: points
        points:
          [[1996.57, 47.7, 1.8]]
      - label: "FIRST 1.4 GHz"
        style: points
        points:
          [[1998.61, 42, 2.1]]
      - label: "RACS-mid 1.37 GHz"
        style: points
        points:
          [[2021, 8.6, 0.9]]
reproduce:
  command: "python findings/code/j1439-0042-radio-fading/check_radio.py"
  files:
    - path: findings/code/j1439-0042-radio-fading/radio_fluxes.csv
      label: The numbers in the chart
    - path: findings/code/j1439-0042-radio-fading/check_radio.py
      label: Measures the knot and a steady neighbour in the NVSS, RACS-low and RACS-mid maps
    - path: findings/code/j1439-0042-radio-fading/map_values.csv
      label: Values measured in the three maps
    - path: findings/code/j1439-0042-radio-fading/spectrum_comparison.csv
      label: SDSS spectrum of the knot and of 39 ordinary star-forming regions, around three lines
  repo: null
  data_inputs: "NVSS, RACS-low and RACS-mid HiPS maps (CDS); NVSS, FIRST, RACS, VLASS and PMN catalogues (VizieR)"
credit:
  observed_by: "NRAO VLA (NVSS, FIRST, VLASS), CSIRO ASKAP (RACS), Parkes (PMN), SDSS"
  measured_by: "Survey catalogues; map values and comparison by Claude (Anthropic)"
  found_by: "Nikolaj Gregorcic Möller, using Claude (Anthropic)"
data:
  survey: "NVSS, FIRST, RACS, VLASS, PMN, SDSS"
  release: "FIRST 14Dec17, RACS-low DR1, RACS-mid, RACS-high, VLASS epoch 1 quick look, SDSS DR18"
  usage_rules: "Public survey data."
known_check:
  date: "2027-01-02"
  sources: ["SIMBAD (object and NGC 5705, titles of all linked papers)", "Transient Name Server (60 arcsec)", "OpenAlex full text (source names, SHOC 476, NGC 5705 with radio)", "Ofek et al. 2011, variable NVSS and FIRST sources (VizieR)", "Ofek 2017, FIRST sources in nearby galaxies, table 1 (VizieR)", "Reines et al. 2020, radio sources in dwarf galaxies (VizieR)", "Web search", "Skydex"]
  result: "None of these reports radio fading or a supernova here. NED did not answer on that date. Papers in preparation that compare NVSS or FIRST with RACS or VLASS may include it."
reported_to: "Transient Name Server, AstroNote 2027-5"
---

## Plain-language summary

NGC 5705 is a spiral galaxy about 64 million light-years away. In the 1990s one of its clusters of young stars held a strong radio source. Today that source is about five times fainter. The most likely explanation is a massive star that exploded some decades ago without anyone noticing, and whose glow is still dying out. A spectrum taken in 2000 supports this: it shows iron and nitrogen lines that come from gas hit by a blast wave.

## Introduction

Some supernovae are bright in radio for decades because the blast hits gas that the star had shed. A few were found in radio first, such as [SN 1982aa in Mrk 297](https://doi.org/10.3847/1538-4357/abccd9), and the cause of [FIRST J141918.9+394036](https://arxiv.org/abs/1808.08964) is still discussed. New cases help to count the explosions that optical searches missed.

## Methods

We compared the NVSS maps (1990s) with the RACS-mid maps (2020-2022) between declinations -40° and +49°, with RACS-mid blurred to the NVSS resolution and scaled to agree with NVSS in each area. This source is one of 74 that dropped below a quarter of their NVSS brightness. We then read its catalogue values in other surveys.

Within 1.5° of the source, 68 other sources above 15 mJy have a median RACS-mid to NVSS ratio of 1.00, with a scatter of 0.07. The lowest is 0.71. This source has 0.23.

## Results

| Survey | Date | Frequency (GHz) | Flux (mJy) |
|---|---|---|---|
| PMN | 1990 | 4.85 | 77 ± 11, blended |
| NVSS | July 1996 | 1.4 | 47.7 ± 1.8 |
| FIRST | August 1998 | 1.4 | 42.0 |
| RACS-low | April 2019 | 0.89 | 16.5 ± 1.9 |
| VLASS | 2019 | 3.0 | 4.4 ± 0.4 |
| RACS-mid | 2020-2022 | 1.37 | 8.6 |
| RACS-high | date not retrieved | 1.66 | 6.9 |

**Place.** The FIRST position is 0.8" from a compact blue knot (LEDA 1136724, SHOC 476) in an arm of NGC 5705, about 4 kpc in projection from the nucleus. Its SDSS spectrum (April 2000) is that of a star-forming region at z = 0.0060, the redshift of NGC 5705. Catalogues list the knot as a galaxy of its own, but in the images it lies in the arm.

**Neighbour.** FIRST J143947.0-004021, 2.2' away, went from 31.9 to 28.5 mJy/beam between the same NVSS and RACS-mid maps, which have different resolutions.

**Optical spectrum.** We measured the SDSS spectrum of the knot (plate 307, MJD 51663, fibre 99) and, in the same way, those of 39 other star-forming regions at z = 0.003 to 0.012 with similar H-alpha flux and strong lines. Values are relative to H-alpha = 1000:

| Line | This knot (S/N) | 39 regions, highest S/N | [SN 1978K in 2007](https://arxiv.org/abs/1512.02108) |
|---|---|---|---|
| [Fe II] 5158 | 11.5 (8.6) | 3.4 | 34 |
| [Fe II] 5261 | 5.6 (4.7) | 2.8 | 27 |
| [N II] 5755 | 11.9 (6.9) | 3.2 | 31 |
| [O I] 6300 | 41 (44) | values 4 to 22 | 102 |
| [Fe II] 7155 | 7.9 (9.2) | 4.0 | 38 |

H-alpha also has a wider component, about 590 km/s (FWHM), with about 13% of the flux. None of the 39 regions shows it. If a source like SN 1978K gave 20 to 40% of the H-alpha light in the fibre and an ordinary star-forming region gave the rest, all the ratios in the table would follow.

**Power.** At 19.6 Mpc the 1.4 GHz luminosity was about 2.2 × 10²⁸ erg/s/Hz in 1996 and is about 4 × 10²⁷ now. Published peaks are about [1.5 × 10²⁸ for SN 1986J](https://arxiv.org/abs/1707.06596) and [2.3 × 10²⁸ for SN 1988Z](https://arxiv.org/abs/astro-ph/0208190) (at 5 GHz).

**1990.** The Parkes survey PMN lists 77 ± 11 mJy at 4.85 GHz, at a position between this source and the neighbour. If the neighbour has a typical spectral index of -0.7, it gives about 17 mJy, which leaves about 60 mJy for this source. That share is an estimate, not a measurement.

**Spectrum now.** The modern values fall with frequency with an index of about -1.1, as expected from thin synchrotron emission. They were not taken on the same day.

## Discussion

The place, the power and the slow fading fit an old supernova in dense gas. The spectrum of 2000 strengthens this. Iron and [N II] 5755 lines need dense gas, and SN 1978K, a supernova still fighting its way through dense gas decades later, shows the same lines with similar widths. A luminous blue variable star can show similar lines, but we know of none with this radio power. We have no optical detection of the explosion and no date for it.

An active galaxy behind the knot is now unlikely, because the shocked gas is at the redshift of NGC 5705. Sources this bright number about 4 per square degree here, so the chance that one falls within 1" of a given point is about one in a million.

A new optical spectrum would show whether the lines are still there, and high-resolution radio images may show an expanding shell. Both are needed to call it a confirmed supernova.

## Corrections

- **2027-01-02:** Added the analysis of the SDSS spectrum of 2000, which the first version could not download. The radio values are unchanged.

**Use of AI:** N. Gregorcic Möller started the project, set its goal and directed it. Claude (Anthropic) designed and ran the search, wrote the code, carried out the analysis and checks, and drafted this text. The author takes responsibility for the content.
