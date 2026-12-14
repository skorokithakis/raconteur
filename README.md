# Raconteur R-01

Raconteur is a contactless music player for the desk. The intent is that placing a tagged token on the reader plays the music attached to that token, with no screen and no scrolling: one object, one album, one gesture.

The current design direction is an upright cube: a circular reader on top, an oversized orange EC11 push dial, a circular speaker grille on the front, three vertical buttons, and five diffused NeoPixel bars on one strip. It is an unmodelled design direction, not a built device.

[![Early cube concept](concepts/fox-alternative.png)](concepts/fox-alternative.png)

*Early cube concept. The fox figure is not part of the current design, and this is not a built device.*

## Project log

The first concept put a small robot figure on the central stage, making the token a character standing on the player.

[![Original Raconteur robot concept](concepts/original-concept.png)](concepts/original-concept.png)

The horizontal deck went first because GPT produced a printable mockup of it, which made it the easiest starting point. That deck became the only model.

[![Raconteur horizontal deck](concepts/r-01-mockup.png)](concepts/r-01-mockup.png)

The robot was removed, but the puck stayed as the token carrier. The puck only has a recess for an optional tag.

In the deck, about 22.4 mm is available under the stage, while the holder estimate is a nominal 22 mm. That leaves little clearance, and the estimate is not confirmed. The deck render proposes a thicker case, but the CAD has not been changed.

The EC11 encoder's push switch could take on a function that would otherwise need a separate control.

The deck model still has five cosmetic meter slots. For the cube, we plan to light all five bars with one NeoPixel strip behind a diffuser. That saves us from soldering five tiny LEDs individually. We'll measure the spacing between LEDs on the strip before setting the distance between bars.

The project later returned to the upright cube as the current design direction. Its early render shows a fox figure that is not part of the design. The cube is unmodelled, so its reader, dial, buttons, bars, and service panel are plans.

## Status

The repository ships `model.py` and the concept images; running `model.py` locally produces the deck STEP and STL. The only model is the horizontal deck, an appearance-and-fit prototype for adults with no audio electronics or firmware and cosmetic controls. It contains small detachable parts. The cube is unmodelled, and neither the deck parts nor the cube have been built. [PROJECT.md](PROJECT.md) covers the deck history, dimensions, printing and assembly, hardware plans, unknowns, safety, and outstanding work.
