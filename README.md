# Raconteur R-01

Raconteur is a design for a music player that children could use before they can read. The idea is that you put a little figurine on top of it and it plays the music associated with that figurine.

The design takes quite a few cues from Teenage Engineering, particularly their fondness for oversized orange knobs.

[![Early cube concept](concepts/fox-alternative.png)](concepts/fox-alternative.png)

This is an early render of the cube, not a photo of a working player. The big orange knob is staying, but the fox isn't.

Each figurine would have a little contactless tag underneath it, so the player could tell which one you'd put down. What the figurines will actually look like is still an open question.

## Project log

The first design was quite a bit flatter than the cube, and it had a little robot on it:

[![Original Raconteur robot concept](concepts/original-concept.png)](concepts/original-concept.png)

The flat version got a head start for a fairly mundane reason: GPT had produced a printable model of it.

The next version of the model dropped the robot but kept the round puck it stood on, with a recess underneath for a tag. Then came the question of where to put the electronics.

There's 22.4 mm of space under the platform where the puck sits. The holder for the two 18650 cells still needs measuring, but at an estimated 22 mm tall, it would leave a fairly optimistic 0.4 mm for the reader itself.

That prompted another render with a thicker case. The printable model is still the original thickness.

[![Raconteur horizontal deck](concepts/r-01-mockup.png)](concepts/r-01-mockup.png)

The EC11 rotary encoder on hand for the volume knob also has a push switch. Pressing the knob could mute the player, which would save finding room for another button.

The five little bars next to the knob are supposed to show the volume. They're just recesses in the model, but there's a way to light them without having to solder five tiny LEDs individually: space the bars to match the LEDs on a strip.

At this point the project went back to the cube.

The plan is to keep the reader and volume knob on top, with the speaker and three playback buttons on the front. The five bars would go on the front too, with a diffuser between them and a single NeoPixel strip.

The cube would print as four pieces. A tube carries all the rounded edges and prints upright. The front and top are flat panels that print face down, so the grille holes and the reader marks come out clean, and a flat plate closes the bottom. Each panel would sit inside the tube's rounded edges with a deliberate thin seam around it. This mockup shows how those seams might look:

[![Cube mockup with separate front and top panels](concepts/cube-seam-mockup.png)](concepts/cube-seam-mockup.png)

It's a generated image, not a model or a built device. The light next to the keys isn't in the plan, which puts the charging light on the back.

## Status

Neither version has been built yet. The next step is to measure the parts on hand, including the spacing between the LEDs on the strip, before modelling the cube.

If you run [`model.py`](model.py), you'll get the STEP and STL files for the flat version. It's still unprinted, the controls are just for show, and the project doesn't include audio electronics or firmware yet.

**The printable mockup is for adults only.** It has small parts that can come off, so keep it away from children.

[PROJECT.md](PROJECT.md) has the dimensions and assembly instructions for anyone who wants to print the flat version, along with notes on the hardware for the cube.
