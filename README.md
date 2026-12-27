# UV-K1 / UV-K5 V3 / UV-K10 Pro apps (F4WAT), compiled

Ready to install overlay apps for Armel's F4HWN firmware, one folder per radio:
`uvk1-uvk5v3` for the UV-K1 and the UV-K5 V3, `uvk10pro` for the UV-K10 Pro.

They need F4HWN **8.0.0 or later**:
[UV-K1 / UV-K5 V3](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases),
[UV-K10 Pro](https://github.com/armel/uv-k10pro-firmware-custom/releases).
Install them as any other app of this firmware.

## Airfields 0.6

Finds an airfield by its ICAO code, or those within 5 to 100 km of you, and
receives their frequencies in AM. Receive only.

**A listening aid, not for navigation.** The data ages and may be wrong: the
official charts are the reference. **Version 0.6 has not been tested on a radio
yet.**

| App | Airfields | UV-K1 / UV-K5 V3 | UV-K10 Pro |
|---|---|---|---|
| Airfield WW | the world: only airfields with a four-letter code and a known frequency | [226 KB](apps/airfields/uvk1-uvk5v3/AirfieldWW-v0.6.app?raw=true) | [226 KB](apps/airfields/uvk10pro/AirfieldWW-v0.6.app?raw=true) |
| Airfield EU | Europe, Turkey, Cyprus, Russia to 60 E | [161 KB](apps/airfields/uvk1-uvk5v3/AirfieldEU-v0.6.app?raw=true) | [161 KB](apps/airfields/uvk10pro/AirfieldEU-v0.6.app?raw=true) |
| Airfield FR | France, every airfield | [47 KB](apps/airfields/uvk1-uvk5v3/AirfieldFR-v0.6.app?raw=true) | [47 KB](apps/airfields/uvk10pro/AirfieldFR-v0.6.app?raw=true) |
| Airfield AF | Africa | [69 KB](apps/airfields/uvk1-uvk5v3/AirfieldAF-v0.6.app?raw=true) | [69 KB](apps/airfields/uvk10pro/AirfieldAF-v0.6.app?raw=true) |
| Airfield AS | Asia | [90 KB](apps/airfields/uvk1-uvk5v3/AirfieldAS-v0.6.app?raw=true) | [90 KB](apps/airfields/uvk10pro/AirfieldAS-v0.6.app?raw=true) |
| Airfield NA | North America | [131 KB](apps/airfields/uvk1-uvk5v3/AirfieldNA-v0.6.app?raw=true) | [131 KB](apps/airfields/uvk10pro/AirfieldNA-v0.6.app?raw=true) |
| Airfield OC | Oceania | [71 KB](apps/airfields/uvk1-uvk5v3/AirfieldOC-v0.6.app?raw=true) | [71 KB](apps/airfields/uvk10pro/AirfieldOC-v0.6.app?raw=true) |
| Airfield SA | South America | [187 KB](apps/airfields/uvk1-uvk5v3/AirfieldSA-v0.6.app?raw=true) | [187 KB](apps/airfields/uvk10pro/AirfieldSA-v0.6.app?raw=true) |

The files of the two radios are identical in this version: either works on both.

How to use it: [user manual](apps/airfields/README.md).

One is enough: they hold the same app with other airfields. The list around you
needs a position: the GPS of the UV-K10 Pro, or K5Viewer on any radio.

Data: SIA (France, AIRAC cycle of 24/12/2026) and
[OurAirports](https://ourairports.com/data/) (public domain).

## Files

The version is in the file name, and older versions stay in the folder.
`SHA256SUMS` lets you check a download: `shasum -a 256 -c SHA256SUMS`.

Apache 2.0. Copyright 2026 Johan Denoyer (F4WAT).
