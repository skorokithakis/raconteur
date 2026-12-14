# Raconteur R-01 project notes

Raconteur is a contactless desktop music player concept. A PN532 reader would read a tag's ID, and controller firmware would map that ID to an audio track for a speaker. This repository ships the CadQuery source for the earlier horizontal deck; running `model.py` locally produces that deck's STEP and STL. It does not contain a working player, and the current upright cube design has not been modelled.

## Current design direction: upright cube

The current design direction is an upright cube. The existing render [`concepts/fox-alternative.png`](concepts/fox-alternative.png) is an early cube concept. The fox figure in that render is not part of the current design, and the cube is not a built device.

The plan for the cube is:

- A circular reader on top.
- An oversized orange EC11 push dial.
- A circular speaker grille on the front.
- Three vertical buttons.
- Five diffused NeoPixel bars on one strip, with the bar spacing pending measurement.
- A rear USB-C connector and charging light.
- A screw-fastened bottom service panel.

The cube has no CAD, STEP, STL, dimensions, fit validation, wiring, or electronics. Everything above is a plan. Do not apply the horizontal deck's dimensions or print instructions to the cube.

## Current model: horizontal deck

The only model is the horizontal deck. The repository ships `model.py`, the editable CadQuery source; running it locally produces the deck STEP and STL, and those generated files are not shipped. The deck is an appearance-and-fit prototype for adults.

- No audio electronics, firmware, wiring, or validated hardware. The volume dial, keys, and meter are cosmetic in the current model; the keys are fixed, and the dial is bonded to its spindle.
- The puck only has a recess for an optional tag. It does not include a tag.
- No physical print or fit test has been performed.
- The current deck render is [`concepts/r-01-mockup.png`](concepts/r-01-mockup.png). The original robot render [`concepts/original-concept.png`](concepts/original-concept.png) is historical.

The deck is not the current design direction. Its dimensions and printing notes are retained below as optional history.

## Optional deck history

These notes record the deck and are not the current next step.

### Dimensions and files

- Running `model.py` produces a STEP assembly that gives the exact placement of all parts. Units are millimetres. The body measures 192 × 92 × 29.6 mm with about 23.6 mm of internal height before local protrusions. The front is negative Y.
- About 22.4 mm is available under the stage. A nominal holder estimate is 22 mm, which leaves little margin. The holder estimate is not a confirmed measurement.
- Print one of each numbered STL at 100%. The parts are oriented for printing. The editable source runs with CadQuery 2.7 and the DejaVu Sans font. Run `python model.py` to regenerate the STEP and STL files.
- The deck render is a design reference, not a dimensioned drawing. It proposes a thicker case than the current CAD, but no thicker-case dimensions have been set.
- The CAD uses through holes for exposed screw heads and recessed markings for paint fill. The part numbers and colours below describe the deck model; generated `.step` and `.stl` files are build outputs and are ignored by git.

### Printing and assembly

These instructions apply only to the horizontal deck, not to the unmodelled cube. A PLA fit prototype on a Bambu Lab P1S was planned for the deck, but it is not the current next step.

1. Try a 0.4 mm nozzle, 0.16 or 0.20 mm layers, three walls and 15% infill. Use a smooth bed for the faceplate, which prints face down. Check first-layer compensation for the grille and engraved text. The deck needs at least 192 mm of usable bed width without a brim.
2. Use warm grey for 01 and 02, graphite for 03–05, 07, 08, 10 and 11, and orange for 06 and 09. Recessed markings can be filled with contrasting paint. Use supports under the stage's central recess as needed. Clear the small holes after printing.
3. Dry fit before bonding. From inside the faceplate, insert the stage with one mark toward the rear, the meter, and the three keys. The keys read previous, play, next from left to right with the flange extensions pointing toward the rear. Secure the flanges against the underside with adhesive compatible with your filament. The keys are fixed in this mock-up.
4. Insert the spindle from underneath and bond the dial to its tip from above. Leave about 0.4 mm below the dial. Lay the dark seam spacer on the tray with its relieved corner at front right. Install the faceplate with four M3 × 12 mm pan-head screws for plastic. The tray has 2.6 mm pilot holes. Check the fit with your fastener and filament before tightening.
5. The puck prints upside down. The underside recess is 26 mm across and 0.85 mm deep for an optional adhesive NFC tag. The puck does not include a tag. Centre the puck on the stage by hand.

## Industrial design

The design language takes cues from Teenage Engineering without copying a specific product:

- Matte warm grey body `#DFDDD5`, graphite details `#292929`, signal orange accents `#FF5C00`, and off-white `#F4F1E8`.
- A grid-based layout with a flat face and consistent rounded corners.
- Precise circular perforations, recessed functional fasteners, and a thin graphite seam.
- A central dark reader platform with fine marks.
- Restrained lowercase geometric type and the R-01 designation.
- A knurled orange push dial and square charcoal keys with an orange play key.
- A rear USB-C connector and charging light.
- No decorative clutter. Controls should be captive, and safety comes before aesthetics.

The horizontal deck went first because GPT produced a printable mockup of it, which made it the easiest starting point. The project later returned to the upright cube as the current design direction. The fox figure in the early cube render is not part of the current design.

## Hardware plans

These are plans, not fitted or validated hardware. No wiring, pin assignments, or part numbers are defined.

- **Controller:** ESP32. Firmware would map tag IDs to audio tracks.
- **Reader:** PN532 NFC reader. It reads the tags. On the cube it is planned for the top; on the deck it was planned behind the central stage, reading through the 1.7 mm central window. Reader range through printed parts still needs testing.
- **Control:** EC11 rotary encoder with push, half shaft, listed at 20 mm. The push switch could take on a function that would otherwise need a separate control. Shaft length and fit with the printed dial and spindle are not validated.
- **Audio:** an existing speaker has mounting holes. Measure it and the available parts before designing its mount. An amplifier board is also planned.
- **Power:** a USB-C charging board and two 18650 cells in a holder. The cells, holder, and their fit are not validated.
- **Display:** the cube plan uses five diffused NeoPixel bars on one strip, with the spacing pending measurement. The deck model still has five separate meter slots. No model changes have been made for the deck, and no cube model exists.

## Project history

1. **Original robot concept.** The first render placed a small robot figure on the central stage, making the contactless tag a character standing on the player. It communicated the interaction and gave the object a personality.
2. **Horizontal deck first.** The horizontal deck went first because GPT produced a printable mockup of it, which made it the easiest starting point. That deck became the only model.
3. **Robot-free deck model.** The robot figure was removed and the CAD kept a simple puck. The stage became a flat reader platform, and the original dimensions, print orientation, and five-step assembly instructions were documented around the puck-based model. The puck only has a recess for an optional tag.
4. **Deck fit and the thicker case.** The deck body is 192 × 92 × 29.6 mm with about 23.6 mm of internal height. About 22.4 mm is available under the stage, against a nominal 22 mm holder estimate; that estimate is not confirmed. The deck render proposes a thicker case, but the CAD has not been changed and no thicker-case dimensions exist.
5. **Return to the upright cube.** The project later returned to the upright cube as the current design direction. The existing cube render is an early concept, and the fox figure in it is not part of the design. The cube has not been modelled.
6. **Cube plan.** The cube plan is a top circular reader, an oversized orange EC11 push dial, a front circular speaker grille, three vertical buttons, five diffused NeoPixel bars on one strip with spacing pending measurement, a rear USB-C connector and charging light, and a screw-fastened bottom service panel.

## Unknowns and outstanding work

- Model the upright cube and set its dimensions, fit, and print orientation.
- Determine the cube's reader, dial, button, bar, and service-panel geometry.
- Determine the NeoPixel strip pitch and the spacing of the five diffused bars.
- Test PN532 read range through the printed parts before designing a reader mount.
- Choose and validate the ESP32 board, PN532 module, EC11 encoder, amplifier board, USB-C charging board, and 18650 holder.
- Measure the existing speaker and the available parts, then design its mount and retention.
- Design mounts and retention for the reader, boards, and cells; define cable routing, strain relief, and service access.
- Write firmware that maps tag IDs to audio tracks.
- Validate battery holder fit, charging, protection, heat, and mechanical retention.

## Limitations and safety

- This is an adult project and a printable appearance-and-fit prototype, not a toy, and not for infants or young children.
- It contains small detachable parts, including the puck, keys, dial, and screws, which are choking hazards. Keep them away from children and pets.
- Do not treat the unpowered deck mock-up as a finished or safe electrical enclosure.
- A battery build using two 18650 cells needs protected cells, a compatible holder and charging board, correct polarity, short-circuit and mechanical-damage protection, and a design that manages heat. Do not charge unattended.
- Check every fit and all electrical safety before powering a build.
- The upright cube has not been modelled or built, so it has no validated dimensions, fit, or electrical safety.
