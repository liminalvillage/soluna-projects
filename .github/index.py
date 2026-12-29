#!/usr/bin/env python3
"""Write cards/index.json: every file of every card, with its size and what git calls its content.

The game reads GitHub's own list of files first.  GitHub gives only 60 such answers an hour to one internet connection,
so the game falls back on this one.  The workflow index.yml runs this after each change to cards/.
"""
import hashlib
import json
import os

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
tree = []
for card in sorted(e.name for e in os.scandir(os.path.join(ROOT, "cards")) if e.is_dir() and not e.name.startswith(".")):
    folder = os.path.join(ROOT, "cards", card)
    for name in sorted(n for n in os.listdir(folder) if not n.startswith(".")):
        with open(os.path.join(folder, name), "rb") as f:
            data = f.read()
        tree.append({"path": f"cards/{card}/{name}", "type": "blob", "size": len(data), "sha": hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()})
with open(os.path.join(ROOT, "cards", "index.json"), "w") as f:
    f.write('{"tree": [\n' + ",\n".join(json.dumps(t, ensure_ascii=False) for t in tree) + "\n]}\n")
print(len(tree), "files listed")
