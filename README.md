# UV-K1 / UV-K5 V3 / UV-K10 Pro apps (F4WAT), compiled

Ready to install overlay apps for Armel's F4HWN firmware. The Airfields
files work on the UV-K1, the UV-K5 V3 and the UV-K10 Pro. App Update is for the
UV-K10 Pro only.

They need F4HWN **8.0.0 or later**:
[UV-K1 / UV-K5 V3](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases),
[UV-K10 Pro](https://github.com/armel/uv-k10pro-firmware-custom/releases).
Install them as any other app of this firmware.

## Airfields 0.7

Finds an airfield by its ICAO code, or those within 5 to 100 km of you, and
receives their frequencies in AM. Receive only.

**A listening aid, not for navigation.** The data ages and may be wrong: the
official charts are the reference.

New in 0.7: the frequency the radio is really tuned to, in small next to the
channel name of the charts. 121.500 MHz is no longer listed.

Tested on a radio, with and without GPS.

| App | Airfields | Download |
|---|---|---|
| Airfield WW | the world: only airfields with a four-letter code and a known frequency | [226 KB](apps/airfields/AirfieldWW-v0.7.app?raw=true) |
| Airfield EU | Europe, Turkey, Cyprus, Russia to 60 E | [161 KB](apps/airfields/AirfieldEU-v0.7.app?raw=true) |
| Airfield FR | France, every airfield | [47 KB](apps/airfields/AirfieldFR-v0.7.app?raw=true) |
| Airfield AF | Africa | [69 KB](apps/airfields/AirfieldAF-v0.7.app?raw=true) |
| Airfield AS | Asia | [90 KB](apps/airfields/AirfieldAS-v0.7.app?raw=true) |
| Airfield NA | North America | [131 KB](apps/airfields/AirfieldNA-v0.7.app?raw=true) |
| Airfield OC | Oceania | [71 KB](apps/airfields/AirfieldOC-v0.7.app?raw=true) |
| Airfield SA | South America | [187 KB](apps/airfields/AirfieldSA-v0.7.app?raw=true) |

How to use it: [user manual](apps/airfields/README.md). What changed:
[changelog](apps/airfields/CHANGELOG.md).

One is enough: they hold the same app with other airfields. The list around you
needs a position: the GPS of the UV-K10 Pro, or K5Viewer on any radio.

Data: SIA (France, AIRAC cycle of 24/12/2026) and
[OurAirports](https://ourairports.com/data/) (public domain).

## App Update 0.3

Installs or updates the apps of a UV-K10 Pro over Bluetooth. Tried on one
radio only, with several apps in a row. Bluetooth needs a firmware newer than
8.0.0.

Install App Update once from a computer, then send it apps from the
[web page](https://jdenoy.github.io/uvk10pro_app-update/), in Chrome.

[Download, 6 KB](apps/appupdate/AppUpdate-v0.3.app?raw=true),
[user manual](apps/appupdate/README.md),
[changelog](apps/appupdate/CHANGELOG.md).

## Files

The version is in the file name, and older versions stay in the folder.
`SHA256SUMS` lets you check a download: `shasum -a 256 -c SHA256SUMS`.

`apps.json` lists the latest version of each app, with the fields of
[fusion-community](https://github.com/armel/fusion-community): the web page reads
it. `update_lists.py` writes both from the `.app` files.

Apache 2.0. Copyright 2026 Johan Denoyer (F4WAT).
