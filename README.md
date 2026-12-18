# Raconteur R-01

[![Upright R-01 with a segmented volume ring](concepts/r01-ring.png)](concepts/r01-ring.png)

Generated concept image. The enclosure hasn't been built yet. The aim is for the ring to disappear when the volume knob is idle.

Raconteur is a design for a music player that children could use before they can read. The idea is that you put a little figurine on top of it and it plays the music associated with that figurine.

The design takes quite a few cues from Teenage Engineering, particularly their fondness for oversized orange knobs.

Each figurine would have a little contactless tag underneath it, so the player could tell which one you'd put down. What the figurines will actually look like is still an open question.

## Project log

The images below are generated design studies. Neither player has been fully printed. The upright player has printed test pieces, including dial trials and lid, divider, reader and screw coupons. The single-colour reader coupon does not reproduce the two-colour target.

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

[![Early cube concept](concepts/fox-alternative.png)](concepts/fox-alternative.png)

The big orange knob is staying, but the fox isn't.

The first attempt at placing the five bars put them under the speaker.

Printing the grille face down would keep the holes round. That raised a question: how would a separate front panel look with a seam all the way around it?

[![Cube mockup with separate front and top panels](concepts/cube-seam-mockup.png)](concepts/cube-seam-mockup.png)

That version came out too square. The next one brought back the wider body and tighter corners.

[![Wider enclosure with an inset front](concepts/rounded-rect.png)](concepts/rounded-rect.png)

Then the front became a whole wall, with a straight seam down each side. The other three walls wrap around all four corners. The five bars moved up next to the knob.

[![Full-height front and vertical volume bars](concepts/r01-vertical-meter.png)](concepts/r01-vertical-meter.png)

The knob turns indefinitely, so a pointer on it would soon point to the wrong volume. In the [latest concept](concepts/r01-ring.png), the strip curls around the knob instead. Eight lights would shine through a thin layer of plastic as you turn it, then fade out.

Here's the first render generated from the actual enclosure geometry. The volume ring is off. The four screw holes are empty because the assembly only includes the printed parts. Nothing had been built yet.

[![Upright enclosure rendered from the ten printed parts](concepts/upright-cad.png)](concepts/upright-cad.png)

The next revision raised the Raconteur lettering 0.6 mm above the front panel. This close-up is a render of the revised geometry.

[![Raised Raconteur lettering](concepts/embossed.png)](concepts/embossed.png)

The current version recesses the lettering by 0.6 mm instead. That lets the front lie flat on the print bed again, with 2.4 mm of plastic behind the letters.

[![Render of the recessed Raconteur lettering](concepts/debossed.png)](concepts/debossed.png)

The USB-C socket sticks out just 0.6 mm past the charging board. The rear wall now has a pocket for the board edge, and a removable bracket holds the board on two rails on the base. The small round window beside the socket is for the charging light.

The battery holder turned out to be 26 mm tall. Beside it, the ESP32-C3 board planned at the time was listed at just 22 × 18 mm. A grid of raised bridges lets the controller and microSD breakout share the space. The cable ties run through the bridges, hidden inside the case. The front takes full-size MX switches.

The first lid print gave away the hidden volume ring before anyone switched it on. The walls of the light channel showed through as a dark circle. The model now has a thicker layer of plastic over the ring. Will it hide the walls without dimming the lights too much?

On the first light test, the knob hid part of each glowing patch and the edges looked fuzzy. The new black divider has eight curved slots just outside the knob. Each chamber takes an optional clear insert so you can compare the light with and without a diffuser.

The dial has to sit close to the lid without stopping the switch from clicking. Lengthening the skirt brought it down, but thinning the cap to shorten the dial let the shaft show through. The cap is thicker again, and that version has not been printed yet.

The lid prints face down, so a recessed puck seat would leave a wide gap to bridge. A graphite disc and fine marks now print flush with the lid. When the puck sits in the middle, a narrow graphite ring shows around it.

The reader sits under two fixed lips, with two printed tabs glued only to the lid. On the first test piece, the fixed lips sagged into the gap above the board. Raising them by one layer gave the board clearance. The revised coupon fitted the board well. Tag range, the tabs and the full lid have not been tested, and the single-colour coupon cannot show the two-colour target or its marks.

The original plan called for four bolts that ran all the way from the base to threaded inserts in the lid. Could short screws bite straight into the plastic instead?

The first test was a little block with three holes and a loose plate. The screw wouldn't even start in the smallest hole and was still snug in the largest. Even the plate, which the screw was supposed to slip through, caught the threads and left the head sticking out.

On the second print the screw slipped through the plate freely, though the head still stuck out a fraction. The surprise was the block. How could a screw measuring 2.96 mm across the threads be so hard to turn in a 3.0 mm hole?

The hole was 3.0 mm in the drawing. On this printer it came out at 2.5 mm, which gave the threads enough plastic to bite into.

That little block changed how the case comes apart. In the [new design](PROJECT.md#printing-and-trial-assembly), you can take the base off without loosening the lid. The trick was to stagger the two sets of screws. Otherwise the posts for the base would be right where the screwdriver needs to go to reach the lid.

That left four little shelves sticking out of the walls near the top of the case. Printing them flat would mean building supports nearly as tall as the player. The undersides now slope out from the walls at 45°. Giving the front mounts the same slope meant moving the top two screws up a little to clear the speaker.

Counting the pins for the finished player gave about 15: the encoder, the light ring, the card, the reader, the amplifier and three keys. The little ESP32-C3 board had about 11 to spare. The keys could have shared a single pin through a chain of resistors, but a slightly longer ESP32-S3 board gives every part its own pin, with room left over.

## Status

Run [`./cube.py`](cube.py) with uv to generate the upright enclosure, individual print files and an interactive preview. [PROJECT.md](PROJECT.md) covers the test prints, assembly and hardware for both designs.

If you run [`model.py`](model.py), you'll get the STEP and STL files for the flat version. It's still unprinted and its controls are just for show. The upright player now has a small PlatformIO firmware project in [`firmware/`](firmware/) that tests the encoder and volume ring, with no audio, WiFi or tag reader yet.

**The printable mockup is for adults only.** It has small parts that can come off, so keep it away from children.
