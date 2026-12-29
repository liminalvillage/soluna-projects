# FarmBot Genesis v1.8

A machine on rails over a 1.36 x 3 m garden bed. It sows, waters, measures and weeds. You draw the garden in a web app.

## Credit

Adapted from the FarmBot Genesis v1.8 plans by **FarmBot Inc.** (workshop drawings by Rory Aronson).

- Original instructions: https://genesis.farm.bot/v1.8/assembly/intro
- Original 3D model: https://cad.onshape.com/documents/6626b842adca229e69544ad1/v/29ff27176ad028c3b865f257/e/460407715c4d7785c8d45098
- Original raised bed: https://cad.onshape.com/documents/073bdf5dd4d58b5100ca194d/v/797df78c9da2ef7e23a1a23b/e/9366072d0da225a911b6a253
- CAD files of every part: https://genesis.farm.bot/v1.8/extras/cad
- Parts list: https://genesis.farm.bot/v1.8/bom
- Licence of the original: CAD models and documentation CC0, software MIT, see [FarmBot's licensing page](https://meta.farm.bot/v2022/farmbot/intro/licensing). The FarmBot name, logo, photos and brand assets are not part of that, so our drawings and 3D models leave the logo out.

What changed: the drawings and 3D scenes were made from FarmBot's own 3D model, and the steps are shortened and rewritten. This is an independent adaptation. FarmBot has not made, checked or approved it. If the two differ, follow the original.

## How it works

Rails on the bed carry a beam that drives along it (X). A cross-slide runs along the beam (Y), and a leadscrew moves the Z-axis up and down. Magnets on the tool mount pick up a seeder, watering nozzle, soil sensor or rotary weeder from the tool bays. A Raspberry Pi gets the garden plan from the web app. The Farmduino board drives motors, valve and pump. Encoders report the real position.

## Build it

`booklet.pdf` has 48 drawn steps, with the parts to make, the parts to buy and the cable table. The 3D scenes show the same steps in the same order.

- Buying the kit: do the chapters Bed, Rails, Gantry, Belts, Cables and Tool bays. The rest comes assembled.
- Making it yourself: do every chapter.

Machines, our suggestion from the shape of each part:

- Circular saw and drill: the wooden bed
- Laser or waterjet cutter and drill press: 5 mm plates, 6061 aluminium
- Press brake: corner brackets and tool bays, 5052 aluminium
- CNC mill: Z motor mount, joining bar, cable mounts, belt clips
- 3D printer, ASA or UV-stable ABS: covers, tool mount, tools, seed holders
- Buy: aluminium profiles, motors, electronics, pump, valve, magnets, screws

## Stay safe

- Keep fingers, hair, clothes and children away while it moves. The red button stops it.
- Unplug it before you touch a wire. Use an outlet with a GFCI (RCD).
- Never lean or sit on the beam.
- Have someone qualified check the electrics.

## Tested on the computer, not built

Nobody has built a FarmBot from this guide yet.

- Every screw, nut and spacer counted in the steps matches FarmBot's model.
- In a simplified 3D rebuild each axis moves through its range without hitting anything, if Z is raised near the tool bays. A low tool mount hits them.
- The bar that joins the two beams: estimated safety factor 8 with the machine's own load. An adult leaning on the beam would bend it.
- Not tested: wiring, water, software, wind, long use.

Read differently from the original: its page asks for "1 m²" of soil, we read 1 m³. For the 60 mm cable mount it says M5 x 16 screws, the model has M5 x 20.
