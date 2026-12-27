# Airfields: user manual

For version 0.7. By Johan Denoyer (F4WAT).

Airfields finds an airfield by its ICAO code, or lists those around you, and
lets you listen to their frequencies in AM. The data is in the app: it works
without a phone or a network. It only receives and never transmits.

> [!WARNING]
> A listening aid, not for navigation. The data ages and may be wrong: the
> official charts are the reference.

Version 0.6 was tested on a radio, with and without GPS. The screens below are drawn by the
app's code on a computer.

## What you need

- A UV-K1, a UV-K5 V3 or a UV-K10 Pro.
- The F4HWN firmware, 8.0.0 or later:
  [UV-K1 / UV-K5 V3](https://github.com/armel/uv-k1-k5v3-firmware-custom/releases),
  [UV-K10 Pro](https://github.com/armel/uv-k10pro-firmware-custom/releases).
- For the list around you, a position: the GPS of the UV-K10 Pro, or K5Viewer.
  The code search needs neither.

## Choose your app

The apps work the same way, only the airfields differ. One is enough.

| App | Airfields | Left out |
|---|---|---|
| Airfield EU | 7455: Europe, Turkey, Cyprus, Russia to 60 E | heliports without a known frequency |
| Airfield FR | 1675: France | none |
| Airfield AF | 3660: Africa | heliports without a known frequency |
| Airfield AS | 4484: Asia | heliports without a known frequency |
| Airfield OC | 3423: Oceania | heliports without a known frequency |
| Airfield SA | 9166: South America | heliports without a known frequency |
| Airfield NA | 4782: North America | airfields without a known frequency |
| Airfield WW | 8746: the world | airfields without a four-letter code or a known frequency |

Download it from the [first page](../../README.md) and install it as any other
app of the firmware, with [UV Studio](https://armel.github.io/uvstudio/) for
instance.

## Find an airfield by its code

![First page](images/home.png)

Type the beginning of the code as on an old phone: `5` once for J, twice for K,
three times for L. Wait a second before a second letter of the same key. The
matches appear as you type.

![Code search](images/search.png)

UP and DOWN choose an airfield, MENU opens it. The last line gives its kind and
its number of frequencies. EXIT erases the last letter.

## Find the airfields around you

With nothing typed, press MENU on `NEAR ME (GPS)`.

![Around you](images/near.png)

- Status line: the range, the number of airfields in it, then `GPS`, or `LAST`
  when the app has no fix and uses the last position it had.
- List: name and distance in km, nearest first.
- Below: code, bearing from you in degrees, kind, number of frequencies.

`F` changes the range: 5, 10, 20, 50 or 100 km. `*` hides or shows the
heliports. The app remembers both.

`GPS OFF OR ABSENT` replaces the choice when no receiver answers. On a UV-K10
Pro, turn the GPS on in the radio's menu. A K10 Basic, a UV-K1 or a UV-K5 V3 has
no GPS: connect K5Viewer to send a position.

![No GPS](images/nogps.png)

## Listen

MENU on an airfield opens its frequencies and listens to the first one.

![Frequencies](images/frequencies.png)

UP and DOWN change the frequency. The last line shows the signal level, a bar
while the squelch is open, and the squelch threshold: `1` raises it, `7` lowers
it, by 2 dB. `*` keeps the squelch open (`MON`). The status line gives the
source of the data.

### Two numbers for a frequency

Since the change to 8.33 kHz spacing, the number on the charts is a channel name,
not always the frequency. The app shows both:

- in big, the channel name, as on the charts;
- in small, the frequency the radio is tuned to (`SMALL=RX`), rounded to 1 kHz.
  Nothing there means it is the same number.

The ATIS of LFLC is 136.405 on the chart, and the radio listens on 136.400 MHz.
To listen from the VFO, enter the small one, in AM.

### Labels

| Label | Meaning |
|---|---|
| TWR, CNTR | tower, control |
| GND | ground |
| DEL | clearance delivery |
| APP, DEP, ARR | approach, departure, arrival |
| ATIS | recorded weather and runway information |
| AWOS, ASOS | automatic weather station |
| AFIS, FIS, FSS, INFO | flight information |
| A/A, CTAF, UNIC, ATF | common channel, pilots announce themselves |
| RAD | radar |

Other labels are shown as the source gives them, cut to four characters.

### Airfields without a known frequency

![Default frequencies](images/default.png)

In France, the app proposes the common air to air channels of the AIP, with
`DEFAULT` in the status line: 123.500, 125.335 for microlight fields, 123.065 for mountain strips.
The airfield may use another one. Elsewhere the app shows `NO DATA`.

## Keys

| Key | First page | Around you | Frequencies |
|---|---|---|---|
| 0 to 9 | type a code | | `1` / `7`: squelch up / down |
| UP / DOWN | choose | choose | change frequency |
| MENU | open, or around you if nothing is typed | open | |
| F (`#`) | | range | |
| `*` | | heliports on / off | squelch open |
| EXIT | erase, then quit | first page | back |

## Limits

- 118 to 144 MHz only: the civil airband and military channels up to 144 MHz, no
  UHF.
- 121.500 MHz, the distress frequency, is not listed.
- Distances are within about 0.3 km, in the tests on a computer.
- Names are shortened to fit the screen.
- Some countries restrict listening to these frequencies: check the rules of
  yours.

## Data

- France: [SIA](https://www.sia.aviation-civile.gouv.fr/), AIRAC cycle of
  24/12/2026. The app shows `SIA` and this date.
- Elsewhere, and French fields the SIA does not cover:
  [OurAirports](https://ourairports.com/data/), public domain, not official. The
  app shows `OURAIRPORTS`.

A new version of the app is the only way to update the data.

## Versions

- 0.7: the tuned frequency next to the channel name; 121.500 MHz removed.
- 0.6: first version shared.

## Licence

Copyright 2026 Johan Denoyer (F4WAT). Apache License 2.0: you may use, change
and share the app, commercially too, if you keep the licence and the copyright
notices. It comes without any warranty. Full text: [LICENSE](../../LICENSE).

Parts of the code come from GeoNav, by Armel (F4HWN), under the same licence.
The data keeps the terms of its sources.

## Problems

Open an [issue](https://github.com/jdenoy/uvk1-5v3-10pro-apps-compiled/issues)
with the app and its version (first line of the first page), your radio, its
firmware version, and the airfield.
