# App Update: user manual

Installs or updates the apps of your UV-K10 Pro over Bluetooth, one after the
other. UV-K10 Pro only.

**Version 0.3 has been tried on one radio only**, with several apps in a row from
the web page. Back up your radio before you use it.

## What you need

- A UV-K10 Pro. For Bluetooth, a F4HWN firmware newer than 8.0.0. With 8.0.0,
  App Update shows `USB-C` and uses the cable instead.
- Room for the old and the new version at the same time: 232 KB for Airfield WW.
- App Update itself, installed from a computer like any other app. It cannot
  replace itself.

## Update your apps

1. Open App Update. The radio shows up as `K10-UPDATE`.
2. Open the [web page](https://jdenoy.github.io/uvk10pro_app-update/), in Chrome on Android or on a computer, and
   connect. In Brave, turn Bluetooth on first: the page explains how. It shows
   the apps that have a newer version. Tick the apps you want, then press
   Install.
3. The radio shows the name, the versions and the size. `MENU` accepts, `EXIT`
   refuses. Check that it is the app you sent: anyone in range can offer a file
   while App Update is open, and an app can do anything to your radio.
4. Wait for `INSTALLED`. `EXIT` stops the transfer. With several apps, the radio
   then shows the next one: press `MENU` again.
5. After the last one, `EXIT` restarts the radio.

| Offer | Transfer | End |
|---|---|---|
| ![offer](images/ask.png) | ![transfer](images/receive.png) | ![end](images/done.png) |

Your settings of the app are kept. A log kept by the app is lost.

If the link drops, connect and send the same file again: it goes on from where it
stopped. If the radio is switched off during the transfer, the version you had
still works.

## Messages

| Message | Meaning |
|---|---|
| `NOT AN APP FILE` | wrong file, or a file for an older app format |
| `WRONG FIRMWARE` | the app needs a newer firmware, or App Update does not know this radio |
| `NO ROOM LEFT` | remove an app first |
| `USE A COMPUTER` | the file is App Update itself |
| `STOPPED` | refused or stopped with `EXIT`, or from the phone |
| `DAMAGED, RETRY` | send the file again |
| `FLASH ERROR` | the memory could not be written |

Apache 2.0. Copyright 2026 Johan Denoyer (F4WAT).
