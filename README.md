# Soluna projects

Open projects you can see, understand and build, one folder each.

Soluna is a walkable 3D solarpunk city where every solution on show is a real one. This repository holds its project cards. The game reads them from here while it runs, so adding a project to the city means adding a folder to `cards/`, with no new version of the game.

The repository holds the cards only, not the code of the game.

## What is here

65 farm tools and workshop aids, rebuilt in 3D with building steps and a booklet from the plans of [L'Atelier Paysan](https://www.latelierpaysan.org/) and the groups named on each card.

- These are **adaptations**. The original makers have not made, checked or approved them. Each card links the original plan; if the two differ, follow the original.
- **Nobody has built any of them from these models yet.** They were tested only on a computer. Read the `doubts` on each card, and have someone qualified check a design and its welds before use.
- Their licence is [CC BY-NC-SA 3.0 FR](https://creativecommons.org/licenses/by-nc-sa/3.0/fr/): name the makers, no commercial use, and share changes under the same licence.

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
| `category` | Optional, but needed to show up in its sector: one of the twelve below |
| `installations` | Optional, how many are known to be installed, a whole number. Leave it out when nobody has counted. |
| `installations_source` | The https page the number comes from, needed with `installations` |
| `version` | Optional, the version of the original plan |
| `doubts` | Optional, what is not known or not tested |
| `place` | Optional, for something that stands in the open: `r` metres from the centre of the city, `bearing` and `turn` in degrees. Without it, the project gets a free place in the toolshed. |

The first seven are required.

The categories are the [twelve sectors of THEOS](https://www.theos.io/sectors/): `community-and-resilience`, `governance-and-institutions`, `economy-and-wealth`, `habitat-and-infrastructure`, `water-availability`, `ecosystem-services`, `climate-change-intensity`, `energy-and-earth-resources`, `business-and-trade`, `food-and-agriculture`, `cultural-values-and-worldviews`, `health-and-wellbeing`.

## Add a project

1. Copy `template/` to `cards/<id>/` and fill in `card.json`.
2. Add the model and the instructions.
3. Open a pull request.

Only add work you may share. Name the designer, link the original, and keep its licence. A project under a non-commercial licence is shown as free to build, and is never offered for purchase or investment.

## Licence

Each card has its own licence, named in its `card.json`. There is no single licence for the whole repository.
