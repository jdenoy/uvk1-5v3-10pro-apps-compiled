#!/usr/bin/env python3
# Copyright 2026 Johan Denoyer (F4WAT) - https://github.com/jdenoy
# SPDX-License-Identifier: Apache-2.0
"""Writes apps.json and each SHA256SUMS from the .app files. Run it after adding
a version, before the commit:

    ./update_lists.py           writes what has changed
    ./update_lists.py --check   writes nothing, fails if something is not up to date

apps.json lists the latest version of each app, with the fields of
armel/fusion-community (format 1). Everything is read in the files, except
"category" and "description": those are written by hand in apps.json, and kept.
"""
import datetime, hashlib, json, re, struct, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LIST = ROOT / "apps.json"
CATEGORIES = ("radio", "tools", "games", "demos")


def read(path):
    """An app file -> its entry, or an error: a wrong file must not be published."""
    m = re.fullmatch(r"([A-Za-z0-9]+)-v([\w.-]+)\.app", path.name)
    if not m:
        sys.exit(f"{path.name}: the name must be Name-vVERSION.app")
    b = path.read_bytes()
    if len(b) <= 64 or b[:4] != b"FAP1":
        sys.exit(f"{path.name}: not an app file")
    _, hdr, _, api, code, _, _, flags, name, version, _, caps, assets, _ = struct.unpack("<4sHBBIIHH16s16sIIHH", b[:64])
    name, version = (s.split(b"\0")[0].decode("ascii") for s in (name, version))
    if len(b) != 64 + code + assets:
        sys.exit(f"{path.name}: incomplete")
    key = re.sub(r"[^a-z0-9]", "", name.lower())
    if (key, version) != (m[1].lower(), m[2]):
        sys.exit(f"{path.name}: the file says {name} {version}")
    return dict(id=key, name=name, version=version, file=path.relative_to(ROOT).as_posix(), size=len(b), codeSize=code,
                assetSize=assets, sha256=hashlib.sha256(b).hexdigest(), api=api, caps=caps, hdr=hdr, flags=flags)


def order(version):
    """1.10 after 1.9, 1.0-BETA before 1.0."""
    numbers, rest = re.fullmatch(r"([\d.]*)(.*)", version).groups()
    numbers = [int(n) for n in numbers.split(".") if n]
    while numbers and not numbers[-1]:
        numbers.pop()
    return numbers, not rest, rest


def main():
    check = sys.argv[1:] == ["--check"]
    if sys.argv[1:] and not check:
        sys.exit(__doc__)
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    was = json.loads(LIST.read_text()) if LIST.exists() else dict(format=1, updated="", apps=[])
    old = {a["id"]: a for a in was["apps"]}
    new, last, missing = {}, {}, []
    for folder in sorted({p.parent for p in ROOT.glob("apps/*/*.app")}):
        sums = ""
        for path in sorted(folder.glob("*.app")):
            app = read(path)
            sums += f"{app['sha256']}  {path.name}\n"
            if app["id"] not in last or order(app["version"]) > order(last[app["id"]]["version"]):
                last[app["id"]] = app
        new[folder / "SHA256SUMS"] = sums
    for key, app in sorted(last.items()):
        o = old.get(key, {})
        app.update(category=o.get("category", ""), author="F4WAT", owner="jdenoy", description=o.get("description", ""),
                   published=o["published"] if o.get("sha256") == app["sha256"] else now)
        if app["category"] not in CATEGORIES or not app["description"]:
            missing.append(app["name"])
    apps = [last[k] for k in sorted(last)]
    new[LIST] = json.dumps(dict(format=1, updated=was["updated"] if apps == was["apps"] else now, apps=apps), indent=1, ensure_ascii=False) + "\n"

    late = [p for p, text in new.items() if not p.exists() or p.read_text() != text]
    for p in late:
        if not check:
            p.write_text(new[p])
        print("not up to date:" if check else "written:", p.relative_to(ROOT))
    if missing:
        print(f"In apps.json, write the category ({', '.join(CATEGORIES)}) and the description of: {', '.join(missing)}")
    if not late and not missing:
        print("All up to date.")
    return bool(missing or check and late)


if __name__ == "__main__":
    sys.exit(main())
