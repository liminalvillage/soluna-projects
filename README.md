# Soluna projects

Open projects you can see, understand and build, one folder each.

Soluna is a walkable 3D solarpunk city where every solution on show is a real one. This repository holds its project cards. The game is being built to read them from here while it runs, so adding a project to the city means adding a folder to `cards/`, with no new version of the game.

The repository holds the cards only, not the code of the game.

## A card

A card is a folder `cards/<id>/`. The id uses only small letters, digits and `-`.

| File | What it is |
|---|---|
| `card.json` | The facts: name, maker, licence, links. Always needed. |
| `scene.json` | The 3D model with animated build steps, or |
| `model.glb` | a plain 3D model: glTF binary, in metres, uncompressed, with its textures inside |
| `booklet.pdf` | The building instructions |
| `posters.png` | The booklet's first and last page side by side, each filling one half of a square picture |
| `guide.md` | The instructions in words |

Other files are ignored. A file can be up to 100 MB, a model up to 2 million triangles; well under 200,000 is better.

## card.json

| Field | |
|---|---|
| `id` | The name of the folder |
| `name` | What it is called |
| `what` | One sentence on what it does |
| `by` | Who designed it |
| `licence` | The licence of the design, for example `CC BY-SA 4.0` |
| `source` | The https address of the original |
| `stage` | `proven`, `trial` or `idea` |
| `plan`, `model`, `shop` | Optional https links to the plans, a 3D page and a place that sells it |
| `version` | Optional, the version of the original plan |
| `doubts` | Optional, what is not known or not tested |
| `place` | Optional, for something that stands in the open: `r` metres from the centre of the city, `bearing` and `turn` in degrees. Without it, the project gets a free place in the toolshed. |

The first seven are required.

## Add a project

1. Copy `template/` to `cards/<id>/` and fill in `card.json`.
2. Add the model and the instructions.
3. Open a pull request.

Only add work you may share. Name the designer, link the original, and keep its licence. A project under a non-commercial licence is shown as free to build, and is never offered for purchase or investment.

## Licence

Each card has its own licence, named in its `card.json`. There is no single licence for the whole repository.
