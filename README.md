# Soluna projects

Open projects you can see, understand and build, and methods you can learn and use, one folder each.

Soluna is a walkable 3D solarpunk city where every solution on show is a real one. This repository holds its project cards. The game reads them from here while it runs, so adding a project to the city means adding a folder to `cards/`, with no new version of the game.

The repository holds the cards only, not the code of the game.

## What is here

87 farm tools and workshop aids, rebuilt in 3D with building steps and a booklet from the plans of [L'Atelier Paysan](https://www.latelierpaysan.org/) and the groups named on each card.

- These are **adaptations**. The original makers have not made, checked or approved them. Each card links the original plan; if the two differ, follow the original.
- **Nobody has built any of them from these models yet.** They were tested only on a computer. Read the `doubts` on each card, and have someone qualified check a design and its welds before use.
- The licence of these 87 is [CC BY-NC-SA 3.0 FR](https://creativecommons.org/licenses/by-nc-sa/3.0/fr/): name the makers, no commercial use, and share changes under the same licence.

And [FarmBot Genesis v1.8](cards/farmbot/), a machine that sows, waters and weeds a raised bed, with 48 building steps made from FarmBot's own open CAD files (CC0). It is an independent adaptation too: FarmBot has not made, checked or approved it, and nobody has built one from this guide yet.

And 23 open solutions for the twelve sectors of THEOS: 12 things to build, from a solar cooker to a timber block house, and 11 methods, such as consent decision-making or a mini forest, each with its poster.

- Our models, building steps and most of the posters are our own work after the sources on each card. The makers have not checked or approved them, and nobody has built any of them from these guides yet. Read the `doubts` first.
- The posters are CC BY-SA 4.0, by whoever `poster_by` names.
- Where a maker states no clear licence for selling, the card says so, and the thing is shown as free to build only.

## A card

A card is a folder `cards/<id>/`. The id uses only small letters, digits and `-`.

| File | What it is |
|---|---|
| `card.json` | The facts: name, maker, licence, links, what it takes to build. Always needed. |
| `scene.json` | The 3D model with animated build steps, or |
| `model.glb` | a plain 3D model: glTF binary, in metres, uncompressed, with its textures inside. One of the two is needed. With both, the game shows `model.glb` as the finished object and takes the build steps from `scene.json`. |
| `booklet.pdf` | The building instructions |
| `posters.png` | The booklet's first and last page side by side, each filling one half of a square picture |
| `guide.md` | The instructions in words. Always needed. |
| `poster.jpg` or `poster.png` | Only for a method, instead of a 3D model, see below |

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
| `category` | Its sector: one of the twelve below |
| `kind` | `method` for a way of doing something, see below. Leave it out for a thing to build. |
| `plan`, `model`, `shop` | Optional https links to the plans, a 3D page and a place that sells it |
| `cad` | Optional https link to the original CAD files, for whoever wants to change the design |
| `build` | What it takes to build, see below |
| `needs`, `gives` | What it takes in and what it puts out: two lists of short texts, such as `"electricity"` and `"clean grain for the mill"` |
| `in_use` | How the city shows it at work: `scene` the title of the scene of its use, `where` the kind of place it belongs in (`field`, `garden`, `vines`, `orchard`, `street` or `yard`; a tool behind a tractor only in `field` or `vines`), `area` the part of the scene to show in centimetres, `people` who works it, `round` for a thing that rolls, `tractor` for one that is pulled (where it is hitched) and `pulled_by` what pulls it (`tractor`, `horse` or `cow`). Optional; without it the game shows a small model without people |
| `locations` | Optional, places where one stands, see below |
| `installations` | Optional, how many are known to be installed, a whole number. Leave it out when nobody has counted. |
| `installations_source` | The https page the number comes from, needed with `installations` |
| `orders`, `orders_source` | Optional, how many were ordered, and the https page that says so. An order is not an installation: the game ranks by it when there is no `installations`, and says "ordered". |
| `version` | Optional, the version of the original plan |
| `doubts` | Optional, what is not known or not tested |
| `place` | Optional, for something that stands in the open: `r` metres from the centre of the city, `bearing` and `turn` in degrees. Without it, the project stands in the spiral of its sector, outside the city. |

`id`, `name`, `what`, `by`, `licence`, `source`, `stage` and `category` are required.

### `build`

Leave out what you do not know. A number that nobody measured is an estimate: say so.

| Field | |
|---|---|
| `cost` | What the parts cost: `amount`, `currency` (`EUR`), `estimate` (`true` or `false`), `note` |
| `hours` | Hours of work for one person: `amount`, `estimate`, `note` |
| `skill` | `level`: `easy`, `medium` or `hard` |
| `size` | `length`, `width` and `height` of the finished thing, in metres |
| `weight` | `amount` in kg, `estimate`, `note` |
| `tools` | A list of the tools and machines, one text each |
| `parts` | A list of the parts and materials, one text each |

`note` says where the number is from, and `source` can hold an https link to that place.

```json
"build": {
 "cost": {"amount": 34, "currency": "EUR", "estimate": true, "note": "Raw material kit before VAT, from the maker's price list"},
 "hours": {"amount": 3.5, "estimate": true, "note": "Half a day, as the makers' page says"},
 "skill": {"level": "easy"},
 "size": {"length": 0.62, "width": 0.52, "height": 0.98},
 "tools": ["Metal saw", "Welder", "Drill press with 5 and 10 mm bits"],
 "parts": ["2 × Long leg: square tube 25 x 2, 988 mm", "2 M10 x 70 bolts"]
}
```

### A method

Some solutions are not things but ways of doing something, such as a way to decide together. Such a card has `"kind": "method"` and shows a poster instead of a 3D model. In the city the poster stands on a board; in the headset it fills the view and can be read up close. A method is never offered for purchase or investment.

- The poster is one upright picture, `poster.jpg` or `poster.png`: 1000 to 2048 pixels wide, at most 3072 high, 1.2 to 2 times as high as wide, at most 10 MB, in RGB.
- `poster_by`, `poster_licence` and `poster_source` (an https address) say whose picture it is. All three are required.
- The poster's licence must allow others to publish it. If it does not, draw a poster of your own. A picture under an ND licence may be made smaller, but not cropped, translated or redrawn.
- `plan` links the full guide of the method's makers.
- `guide.md` is needed and `booklet.pdf` is optional, as for every card. `scene.json`, `model.glb`, `posters.png` and `in_use` do not belong to a method.

Start from `template-method/`.

### `locations`

Only places that agreed to be shown here. Each has a `name`, `lat`, `lng` and `"agreed": true`, and may have a `link`. Do not add someone's home or farm without asking them. A place that changes its mind is taken out.

The categories are the [twelve sectors of THEOS](https://www.theos.io/sectors/): `community-and-resilience`, `governance-and-institutions`, `economy-and-wealth`, `habitat-and-infrastructure`, `water-availability`, `ecosystem-services`, `climate-change-intensity`, `energy-and-earth-resources`, `business-and-trade`, `food-and-agriculture`, `cultural-values-and-worldviews`, `health-and-wellbeing`.

## Add a project

1. Copy `template/` to `cards/<id>/` and fill in `card.json`.
2. Add the model and the instructions. For a method, copy `template-method/` instead, and add the poster and the instructions.
3. Open a pull request.

Only add work you may share. Name the designer, link the original, and keep its licence. A project under a non-commercial licence is shown as free to build, and is never offered for purchase or investment. The same goes for a design whose makers state no licence: write `no licence` in `licence`, and say what you found.

## Licence

Each card has its own licence, named in its `card.json`. There is no single licence for the whole repository.
