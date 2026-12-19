# Raconteur R-01 project notes

Raconteur is a contactless desktop music player concept. A PN532 reader would read a tag's ID, and controller firmware would map that ID to a track on an internal microSD card. The plan is to upload and manage audio over WiFi. Neither prototype has working audio electronics. The upright player has test firmware for the encoder and light ring only.

## Upright enclosure

Run `./cube.py` with uv and the DejaVu Sans font installed. The script builds the assembly in millimetres, checks each solid and tests the printed parts for intersections. It writes `Raconteur.step`, a coloured `Raconteur.glb` preview and seventeen STL files to `upright/`, including the separate `reader_test.stl` test piece, which is not an assembly part. The preview shows one sample diffuser and the ring switched off. The switches, fasteners and electronics are omitted.

The nominal body measures **148 × 124 × 130 mm** (width, depth, height), excluding the projecting controls and puck. The front faces negative Y. Edit the dimensions near the top of [`cube.py`](cube.py) and regenerate before slicing. Printed test pieces include dial trials, lid and divider prints, the reader and two screw coupons; all other fits in `cube.py` are nominal.

### Printing and trial assembly

The lid and base each take four **M3 × 14 mm countersunk self-tapping screws for plastic**. The length includes the head. The screws measure 2.96 mm across the threads, 2.36 mm at the root and 5.31 mm across the head. The 25 mm screws are too long.

The 3.0 mm pilot measured 2.5 mm on the printed block. The screw passed freely through the 3.6 mm clearance hole. The model uses a 6.2 mm countersink at 90°, allowing the head to sit 0.2 mm deeper than on the previous print. This is the chosen size, not a measured fit.

For an optional comparison, `./screw_test.py` exports `upright/screw_test.stl` with 3.1, 3.2 and 3.3 mm pilots. To check head seating with the chosen pilot, print just the new 3 mm plate and place it on the second block with the countersinks up. Use the 14 mm screw in the post labelled 3.0.

Use the meshes at 100%. They're oriented for printing. The four lid tabs and two upper front returns grow out from the upright shell at 45° so they can print without support towers. Check the horizontal insert holes in the slicer. Use the matching `U_shell.stl` and `front_panel.stl`: the upper front holes moved up 4 mm on both parts. The top has 1.0 mm of plastic over the light channel, five layers at 0.2 mm.

Import `top_plate.stl` (warm grey) and `reader_target.stl` (graphite) together as **one object with two parts**. Keep their relative positions. Check the first layer for the 36 mm disc and all 36 fine marks. Both colours touch the bed. The graphite extends 0.6 mm into the lid, so there's no gap to bridge under the puck.

1. Print the U-shaped shell upright. It carries the back, sides and all four rounded corners. Check the rear USB-C opening and charging light against the actual charger before mounting anything.
2. Print the full-height front **face down**, with the speaker bosses pointing up. The Raconteur lettering sits 0.6 mm below the surface, leaving 2.4 mm of solid plastic behind it. R-01 stays recessed by 0.8 mm.

   The speaker has an 80 mm rounded square frame, a 77 mm moving area and a raised 70 mm ring inside it. Nothing sits behind the speaker: there's about 43 mm to the battery holder at its lower edge and more than 100 mm to the rear wall behind its centre, so its depth doesn't constrain the layout. The four mounting holes lie on a 60 mm square. Verify the assumed 4 mm clearance holes, the 2.5 mm screw pilots and the 5 mm standoff before fastening. Check surround travel.
3. Use **full-size, plate-mount MX switches**. The square 14 × 14 mm openings have straight edges for the clips and a local plate thickness of 1.5 mm. Trial-fit the printed cross sockets and check that each cap clears the switch housing throughout its travel.
4. Check the 43.4 × 41.1 mm reader pocket against the measured 42.8 × 40.5 mm board. It's 4.8 mm deep to bring the reader closer to the puck. Test tag range through the remaining 3.2 mm of plastic (2.6 mm warm grey and 0.6 mm graphite). The puck has an optional tag recess. Fit the black divider from below with two small screws (nominal M2, 1.7 mm pilots). The divider is 2 mm deeper for the 10 mm strip, so check screw lengths before tightening.
5. With the base and front off, lower the lid onto the shell. Its four 9 mm diameter posts project 8 mm and rest on the internal tabs. Drive four screws upwards through the tabs from the open bottom. The model clears an 8 mm diameter shaft with a 6 mm tip for the final millimetre where the bore tapers into the countersink. The heads are 106 mm inside the shell, so allow extra reach for the handle. Start all four screws before tightening.
6. Thread the ties through the raised bridges before placing the boards. Install the charger and slide the shell and lid into place from behind before fitting the battery holder. Drive four more screws through the base into the short lower posts. Both the base and the lid tabs are 4 mm thick, giving about 10 mm of screw penetration in a 12 mm deep pilot.
7. Fit the front last. Its four recessed M3 screws still use inserts in the front returns. Check the 4.2 × 6 mm insert pockets against the selected inserts. The two vertical seams leave 0.25 mm per side. For service, remove the front and base first, sliding the shell back to clear the charging socket before lifting it.

### PN532 reader

The measured board is **42.8 × 40.5 × 1.6 mm**. Its two 3 mm mounting holes, 7.5 mm from each adjacent edge, stay unused. The pocket is **43.4 × 41.1 × 4.8 mm**, centred at the same reader position with 0.3 mm clearance per side and 1.5 mm corner fillets. The revised single-colour test piece gave a very good board fit; the full lid and tag range are untested.

The pocket leaves 3.2 mm under the reader: 2.6 mm of warm grey plus the 0.6 mm graphite target. The two solder reliefs are 1 mm deep. Each leaves 2.2 mm of plastic, including 0.6 mm of graphite where it crosses the target. Both reliefs extend 2 mm past each end pin centre. This is a design allowance, not a board measurement.

The SPI relief extends 8.5 mm inward from the rear pocket wall. The rightmost of the eight pins measures 15.3 mm from the board's right edge. The pin pitch is nominally 2.54 mm. The row's distance from the rear board edge is an estimate of 5.5 mm.

The I2C relief is 5 mm wide. The measured pin row sits 6.5 mm from the board's right edge, with the end pin centres 16.15 mm from the front and rear edges. Check both reliefs on the test piece.

Print `reader_test.stl`, `reader_tab_front.stl` and `reader_tab_rear.stl` first. The two tabs are identical. Print them flat as exported. Check the first layers of the two short overhangs inside the pocket for sag. Both the fixed lips and the loose tabs should overlap the centred board by 1.1 mm. The lips sagged on the first print, so they now leave 0.6 mm above the board, one layer more than the 0.4 mm under the loose tabs. The raised lips were printed in the revised test piece; tag range and the glued tabs are untested.

1. Lay the lid face down with the front at the top and the dial to the right. Hold the board chip-side up. Raise its right edge slightly (about 7°), slide the left edge under both lips, then lower the right edge. Stop if a solder joint catches.
2. Dry-fit both tabs on the right rim, directly opposite the lips, 11 mm either side of the pocket centre. Point the short steps down into the pocket. Check that the board sits flat and the retainers clear the components. Test tag range before gluing.
3. Apply a small dab of gel superglue to the outer part of each 6 × 6 mm foot. Bond only the feet to the lid. Keep adhesive away from the pocket and board. Let it cure before turning the lid over.

To replace the reader, cut off the two glued tabs, lift the right edge and slide the board out. Remove the remaining feet and adhesive before fitting new tabs. Leave the fixed lips intact.

The pocket keeps 1.5 mm corner fillets. The photo shows chamfered board corners, but the chamfer size has not been measured.

The `reader_test.stl` test piece is a single-colour coupon cropped 10 mm around the pocket (63.4 × 61.1 × 8.0 mm). It is not an assembly part. It prints face down with the target filled solid. Use it to check insertion, retention, solder clearance and bed contact. It cannot reproduce the visibility of the two-colour target and marks.

### Encoder and base mounts

Insert the bare EC11 from below, through the divider. The lid pocket has two flats 12.6 mm apart to keep a nominal 12 mm body from twisting. A threaded bushing passes through a 7.2 mm hole in a 2.4 mm seat. The lid face has no recess round the encoder, because the dial hides it and it was hard to print face down. Fit the washer and M7 nut from above, on the flat lid face, before pressing on the dial. Check the actual body, locating tabs, thread engagement and shaft length. On the first print the shaft held the 17 mm dial 2.4 mm above the lid, so the second dial's skirt reached 1.6 mm lower. On that 18.6 mm dial, the skirt still stood 2.0 mm above the lid with the switch clicked. The skirt now reaches another 1.4 mm lower, a 20.0 mm dial, which should leave about 1.1 mm at rest and 0.6 mm when clicked. On the 20.0 mm dial, the shaft tip stopped 0.8 mm short of the socket end, under a 2.0 mm cap. The top is now 1.7 mm lower, an 18.3 mm dial with the same skirt: the socket is 0.3 mm shallower, which leaves 0.5 mm above the tip, and the cap was 0.6 mm. On that print the shaft showed through the cap, so the top is now 0.5 mm higher, an 18.8 mm dial with a 1.1 mm cap. That revision has not been printed yet. Check that the switch clicks before the dial touches the lid.

The measured 78 × 41 × 26 mm holder rests on two raised runners with end lips and separate side stops. Thread one tie through each runner from front to back and loop it over the holder. Keep the ties clear of the contacts and check that the cells themselves stay seated.

The right side has six rows of five raised bridges. Rows are 10 mm apart and bridges are 10.5 mm apart within each row. For the nominal 23.5 × 18 mm ESP32-S3 SuperMini, try the last two columns in rows 4 and 5, counting from the front left. Run one tie sideways through both bridges in each row. Place the board on top with its long axis running front to back.

Use the other rows for the microSD breakout or other small boards. Its size doesn't matter: tie it to whichever bridges suit. Leave room to slide the card out and keep ties off connectors, components and the antenna. Check underneath each board and add insulating spacers if solder joints or pins would bear on the floor. The breakout footprint hasn't been measured.

Start with 2.5 mm wide ties. The tunnels are 3.8 mm wide and 2.2 mm high, with a 1.6 mm roof. A 1.2 mm fillet joins each bridge to the floor and a 0.6 mm fillet rounds the corners under the roof, because the tie pulls the roof upwards and loads the walls across their layer lines. Check that the slicer bridges the short gap without adding support inside. All straps stay above the solid floor.

### Charging board

The board measures 27.87 × 17.5 × 0.95 mm. Including the USB-C socket, it's 28.47 mm long and 4.2 mm high. The socket projects 0.60 mm beyond the board. The inside pocket leaves 0.9 mm of rear wall, so the socket face sits about 0.45 mm inside the case at the nominal board position.

1. With the shell off, place the board component side up between the base rails, socket towards the rear. The centre stop takes the load when plugging in a cable. Leave the solder pads clear.
2. Seat `charger_keeper` on the rails with its long fingers pointing towards the socket. Use two M2 screws for plastic (1.7 mm pilots, 7 mm deep). The bracket rests on the rails, leaving 0.2 mm above the board edges. Check the fingers against the components before tightening.
3. Print `light_guide` in translucent material. Dry-fit its round end into the rear wall from inside, with the flat collector over the two lights. Check the position and brightness before fixing the shoulder to the wall with a small amount of compatible adhesive.
4. With the front off, slide the shell onto the base from behind. Lowering it vertically could catch the connector. Confirm the plug seats fully and the board stays put during insertion and removal.

The clearance check uses the measured bare board and a centred, rounded socket with an assumed 9 mm width. Component positions, solder clearance and the light path are estimates from the photos. Check them against the physical board. The rear has only the USB-C opening and charging indicator.

### Hidden volume ring

The [ring concept](concepts/r01-ring.png) shows the light on. The unmarked knob turns indefinitely. Turning it should fade the volume display in, and a brief pause should fade it out.

The first light test showed a halo and the knob hid part of the glow. The strip also sat loose in the 0.9 mm gap. It measures 10 mm wide and 0.5 mm thick between lights. The new ribs leave a nominal 0.6 mm gap against the lid channel.

Print `divider.stl` in black PLA, solid floor down. The floor supports the strip and blocks light below it. Check the bridges over the open chambers before fitting the inserts. The 0.8 mm roof sits against the lid. Despite 0.05 mm of nominal radial interference with the strip's inner face, the printed roof still fits loosely. Check for light escaping around the edge.

The eight curved slots measure about 8 × 2.4 mm and start 2.1 mm beyond the knob. They moved 0.4 mm inward from 2.5 mm so the printer can lay one more line between the slots and the roof edge.

Print one `diffuser.stl` in clear PETG first. Slide it inward from the rim, narrow end first, with the recess facing out and the thinner edge above the recess towards the slots. The model allows 0.25 mm on each side and at the top and bottom. The recess is nominally 7 × 7 mm and 2.6 mm deep at the centre. Check it against the actual light package before printing more.

Fit the inserts before wrapping the strip around the ribs. Stand the strip on edge with the lights facing into the recesses. The backing follows a nominal 42.4 mm diameter. Check the bend and guide the leads through the rear notch. Hold the strip in place as you fit the divider to the lid.

The first test used the available 30 LEDs/m strip, with four lights in alternate chambers. The planned 120 LEDs/m strip gives 16 lights around the same 133.3 mm circumference, two per chamber. Check the new strip dimensions and package positions before adapting the single-light diffuser recess. A non-addressable 12 V RGB strip can't light single segments.

The first print had a 0.4 mm skin, printed face down. The channel walls, which start directly on top of the skin, showed through as a dark line round the ring. The skin is now 1.0 mm. If the line still shows, the next option is to slope the edge of the channel roof so the skin thickens gradually.

The encoder nut clamps an island of lid inside the ring, and above the channel only the skin joins it to the rest of the lid. The divider's lip supports the island from below and carries the push load to the lid through its two screw posts. The posts stop 0.8 mm short of the lid, so the divider's top seats first when the screws are tightened. Without the divider, the skin alone takes the push, so fit it before pressing hard.

Try white and silver PLA before choosing the exterior. Light one chamber and check for bleed into the neighbours, visibility when idle and flex under the encoder push load. The continuous skin may spread light across the dividers.

## Earlier horizontal deck

Run `model.py` separately to produce the deck STEP and STL files locally. The deck is an appearance-and-fit prototype for adults.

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

These instructions apply only to the horizontal deck. A PLA fit prototype on a Bambu Lab P1S was planned for the deck.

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
- A flush reader with fine marks on the upright player.
- Restrained lowercase geometric type and the R-01 designation.
- A knurled orange push dial and square charcoal keys with an orange play key.
- A rear USB-C connector and charging light.
- No decorative clutter. Controls should be captive, and safety comes before aesthetics.

The horizontal deck went first because GPT produced a printable mockup of it, which made it the easiest starting point. The project later returned to the upright cube as the current design direction. The fox figure in the early cube render is not part of the current design.

## Hardware plans

These are plans, not fitted or validated hardware. The ESP32-S3 SuperMini pins below are assigned but not yet tested on a board.

- **Controller:** ESP32-S3 SuperMini, a nominal 23.5 × 18 mm from published pinouts, not measured. It is the planned enclosure board. Firmware would map tag IDs to audio tracks. The first firmware is an encoder and light test in `firmware/`; see [Firmware status](#firmware-status).
- **Bench board:** a Wemos ESP32 board, exact model unknown (classic ESP32-D0WDQ6, CP210x USB, 4 MB flash, 5 V header pin), built with PlatformIO's `lolin32` board setting. It is for bench testing the firmware, not the enclosure.
- **Reader:** PN532 NFC reader. It reads the tags. On the cube it sits in a pocket in the top lid; on the deck it was planned behind the central stage, reading through the 1.7 mm central window. Reader range through printed parts still needs testing.
- **Control:** EC11 rotary encoder with push, half shaft, listed at 20 mm. The push switch could take on a function that would otherwise need a separate control. Dial fit has been trialled on the upright, where the current 18.8 mm dial is untested.
- **Audio:** an existing speaker has mounting holes. Measure it and the available parts before designing its mount. An amplifier board is also planned.
- **Power:** a USB-C charging board and two 18650 cells in a holder. The cells, holder, and their fit are not validated. The TP4056-style charger charges a single cell, so the two cells must be wired in parallel. Many two-cell holders are wired in series, so check the holder. An MT3608 boost module on hand would make the 5 V rail. Two Pololu Mini Pushbutton Power Switch LV boards would switch the power; see [Power switching](#power-switching).
- **Display:** the upright design uses the hidden ring. The deck still has five separate meter slots.

### Controller pin assignments

ESP32-S3 SuperMini, the planned enclosure board. These assignments are agreed with the user but not yet tested on hardware. Only the encoder, push switch and strip pins are in the firmware so far.

| Signal | GPIO | Notes |
| --- | --- | --- |
| Encoder A | 1 | Quadrature input with the internal pull-up enabled in firmware. |
| Encoder B | 2 | Quadrature input with the internal pull-up enabled in firmware. |
| Push switch | 4 | Internal pull-up, switch to ground, debounced in firmware. |
| NeoPixel data | 5 | Strip powered from the 5 V rail through the ring power switch. |
| I2S BCLK, LRCLK, data out | 6, 7, 8 | For an I2S amplifier. GPIO 8 is the controller's data output and goes to the amplifier's DIN. The ESP32-S3 has no DAC. |
| SPI SCK, MOSI, MISO | 12, 11, 13 | Shared by the microSD card and the PN532. |
| microSD chip select | 10 | |
| PN532 chip select | 9 | |
| Keys: previous, play, next | 14, 15, 16 | Solder pads on the back of the board. |
| Main power off | Unassigned | High pulse to the main switch's OFF pin, with a 100 kΩ pull-down. See [Power switching](#power-switching) for pin restrictions. |
| Ring power | Unassigned | Pulses the ring switch's CTRL pin, then floats. |

The full design needs 15 pins, plus two for power switching. The header has 15 GPIOs (1 to 13, 43 and 44), so the keys use back pads to keep the header free of the strapping pin GPIO 3 and the UART pins GPIO 43 and 44. These three stay spare, with more pads on the back for the two power switch pins, an amplifier shutdown pin, the PN532 interrupt or battery sensing. GPIO 0 (BOOT) and 19 and 20 (USB) don't reach the header, and GPIO 48 drives the onboard RGB LED. Among the back pads, GPIO 45 and 46 are also strapping pins. GPIO 33 to 37 are free only when neither the flash nor the PSRAM uses octal mode, as on the common ESP32-S3FH4R2 SuperMini. Check the chip marking on the board on hand before using them.

### Power switching

The aim is to cut power to everything when the player is not playing, and to the light ring when it is not glowing. This is a plan. None of it is bought, wired or tested.

The power path is: cells, then the charger board's OUT+, then the main power switch, then the MT3608 boost, then the 5 V rail. The charger sits before the switch, so the cells still charge when the player is off. Both switches are Pololu Mini Pushbutton Power Switch LV boards (item 2808). Pololu lists them at 2.2 to 16 V, 3 A continuous and about 0.01 µA when off.

- **Switching on:** the play key connects the main switch's A pin to ground. Pololu calls this on-only operation: a press switches the player on and does nothing while it is on.
- **Sharing the play key:** the ESP32 also reads the play key. Connect the key to A and to the GPIO through two 1N4148 diodes, cathodes towards the key. Without them, the unpowered ESP32's pin loads A and can block or cause switch-on.
- **Switching off:** after playback stops and a timeout passes, the ESP32 pulses the main switch's OFF pin high. A 100 kΩ pull-down keeps OFF low while the ESP32 boots. Use a pin that is not a strapping pin and stays low during boot. GPIO 43 is unsuitable, because it is the UART transmit pin and idles high. The firmware can also switch off at low battery voltage.
- **Ring power:** the second switch sits between the 5 V rail and the strip. One GPIO drives its CTRL pin: a high pulse switches the strip on, a low pulse switches it off, and the pin floats between pulses. Drive the data line low before cutting strip power, or the data pin powers the strip through the first LED and it may glow dimly. Dark NeoPixels draw about 0.6 to 1 mA each, so this saves about 10 to 16 mA, or about 4 % of the estimated playback current. It is the less valuable of the two switches.
- **Indicator LEDs:** most of each switch's on-state current, about 210 µA per volt, goes to its red LED. Remove the LEDs to save about 0.8 mA each.
- **Consequences:** the PN532 has no power when the player is off, so a tag cannot wake it. Press the play key, wait for boot, then place the tag. WiFi upload only works while the player is on.

Rejected: low-side N-channel MOSFET modules such as the IRF520 and D4184 boards. Switching the strip's ground lets current return through the data line into the ESP32 pin. A bare P-channel MOSFET driven from a 3.3 V pin cannot switch off a 5 V supply without an extra transistor.

### Bench board pin assignments

Wemos ESP32 bench board. The encoder and switch pins were tested with the serial log. The strip pin is not yet tested.

| Signal | GPIO | Notes |
| --- | --- | --- |
| Encoder A | 25 | Quadrature input with the internal pull-up enabled in firmware. |
| Encoder B | 32 | Quadrature input with the internal pull-up enabled in firmware. |
| Push switch | 27 | Internal pull-up, switch to ground, debounced in firmware. |
| NeoPixel data | 33 | Strip powered from the board's 5 V pin. |

The encoder pins were chosen to sit close together on the header. The encoder and switch pins have internal pull-ups and are RTC GPIOs, so they could wake the board from deep sleep if that is added later. None of the four is a strapping or flash pin. GPIO 34–39 are input-only without pull-ups, and GPIO 18, 19 and 23 can't wake the board. The strip and the board must share a ground. Both boards drive the strip's data line at 3.3 V, which many 5 V strips accept but some don't; if the ring stays dark or flickers, add a level shifter. Build and upload the bench firmware with `pio run -e lolin32 -t upload` in `firmware/`.

### Firmware status

The PlatformIO project in `firmware/` uses the Arduino framework and Adafruit NeoPixel. It is only an encoder and light ring test:

- The EC11 sets a level from 0 to 4 lights, matching the 30 per metre test strip. The firmware still needs adapting for the planned 16 lights. Each detent changes the level by one, clamped at both ends, and the level starts at half.
- Turning wakes the orange ring and it fades out after 2500 ms without a turn. Each LED fades on, off or between orange and red in 150 ms, with an easy-to-tune brightness cap. Only the fade out after the timeout is slower, at 500 ms.
- The push switch toggles mute. While muted, all segments are red, the ring stays awake and turns are ignored. Unmuting returns to the orange level and restarts the 2500 ms timeout.
- There is no audio, WiFi, PN532 reader, front key handling, state saving or OTA yet.
- The EC11 variant on hand is unknown. The firmware defaults to 4 quadrature transitions per detent and uses 2 for a 30-detent, 15-pulse encoder; check the detent setting on hardware.
- The firmware prints every step, push and ring timeout on the serial port at 115200 baud, so the encoder and switch can be checked without the strip. Read it with `pio device monitor -e lolin32` in `firmware/`.
- The firmware builds with `pio run` in `firmware/` for both the ESP32-S3 SuperMini and the Wemos ESP32 bench board. It has been flashed to the bench board, where the encoder and the push switch were checked with the serial log. One second after boot it prints a start line with its build time and pins. The strip is not yet connected or verified, and nothing has run on the ESP32-S3 SuperMini.

## Project history

1. **Original robot concept.** The first render placed a small robot figure on the central stage, making the contactless tag a character standing on the player. It communicated the interaction and gave the object a personality.
2. **Horizontal deck first.** The horizontal deck went first because GPT produced a printable mockup of it, which made it the easiest starting point. That deck became the only model.
3. **Robot-free deck model.** The robot figure was removed and the CAD kept a simple puck. The stage became a flat reader platform, and the original dimensions, print orientation, and five-step assembly instructions were documented around the puck-based model. The puck only has a recess for an optional tag.
4. **Deck fit and the thicker case.** The deck body is 192 × 92 × 29.6 mm with about 23.6 mm of internal height. About 22.4 mm is available under the stage, against a nominal 22 mm holder estimate; that estimate is not confirmed. The deck render proposes a thicker case, but the CAD has not been changed and no thicker-case dimensions exist.
5. **Return to the upright player.** The [early cube](concepts/fox-alternative.png) lost the fox. The full-height front replaced the inset panel, and the ring replaced the five bars.
6. **Upright enclosure model.** `cube.py` modelled the four-part enclosure: U shell, full-height front, flat lid and base. The lid carried a recessed puck seat and hidden volume ring. The first render showed the printed parts with the ring off.
7. **Front panel and wordmark.** The front panel got the 77 mm grille, full-size MX switch openings and Raconteur lettering. Raised lettering was tried, then replaced with a 0.6 mm recess so the front prints face down.
8. **Electronics and switch mounts.** The measured USB-C board sits between base rails under a removable keeper with a light guide. The encoder, battery holder, ESP32 and microSD breakout have printed mounts. Shared tie bridges replaced fixed ESP32 rails, and full-size MX switches seat in the front panel.
9. **Light ring, skin and diffusers.** A 10 mm NeoPixel strip set the divider depth. The first lid print's 0.4 mm skin showed the channel walls as a dark line, so the skin became 1.0 mm. The first light test showed a halo and the knob hid part of the glow, so the black divider added eight slots and optional clear diffusers. The bench strip has four lights at 30 LEDs/m; the planned strip is 120 LEDs/m with 16 lights.
10. **Firmware test project.** PlatformIO firmware in `firmware/` tests the encoder and volume ring. The encoder and push switch were checked on the Wemos bench board through the serial log, without the light strip connected. No audio, WiFi, tag reader or ESP32-C3 run exists yet.
11. **Dial fit.** The lid face lost its encoder recess because it was hard to print. The first 17 mm dial sat 2.4 mm above the lid. The 18.6 mm dial still stood 2.0 mm above the lid when clicked. The 20.0 mm dial reduced that gap, then the top was lowered 1.7 mm to 18.3 mm and the shaft showed through the 0.6 mm cap. The current 18.8 mm dial has a 1.1 mm cap and has not been printed.
12. **Divider roof and posts.** A print let a sliver of light past the divider roof edge. Increasing the diameter by 0.1 mm and then another 0.2 mm still left a loose fit. A further 0.3 mm increase was reverted in the model. The slots moved 0.4 mm inward, and the divider posts were shortened 0.8 mm so the divider seats before the posts touch the lid.
13. **Flush reader target.** The recessed puck seat was replaced with a flush graphite disc and 36 fine marks to avoid bridging under the face-down lid. The reader pocket was deepened to leave 3.2 mm of plastic under the board.
14. **Reader mount and revised test fit.** The measured PN532 went into a 43.4 × 41.1 × 4.8 mm pocket in the lid. With small M2 screws unavailable, two fixed lips and two glue-on printed tabs replaced the screws. The first single-colour test piece's fixed lips sagged, so they were raised 0.2 mm. The revised test piece fitted the board well; tag range, the tabs and the full lid remain untested.
15. **Screw fit tests.** The first print had 2.5, 2.6 and 2.7 mm pilots. The screw wouldn't start in the smallest hole and was snug in the largest. The threads caught in the plate's 3.4 mm through-hole and the head sat proud of the 5.31 mm countersink.
16. **Second screw trial.** The second print had 2.8, 2.9 and 3.0 mm pilots. Driving the screw into the 2.9 mm pilot nearly stripped the screw. Even 3.0 mm took considerable effort by hand. Measuring that hole explained why: it printed at 2.5 mm. That fit settled the choice of a 3.0 mm nominal pilot. The screw slid freely through the 3.6 mm through-hole, but the head sat slightly proud in the 5.8 mm countersink.

17. **Independent lid and base.** Four full-height bolt channels gave way to short lower posts and four upper tabs. Staggering them leaves a straight screwdriver path to each lid screw through the open bottom.
18. **Sloped shell mounts.** The upper mounts now print on 45° ramps. The front insert centres moved from 112 to 116 mm above the base to leave plastic under the inserts while clearing the nominal speaker frame by 1 mm.
19. **Controller change.** The full design needs about 15 pins, and the ESP32-C3 SuperMini had about 11 free. Rather than read the three front keys through one resistor ladder, the controller became an ESP32-S3 SuperMini, which gives each part its own pins and a second core for audio and WiFi.
20. **Power switching plan.** Battery drain, not the MT3608's output, was the concern. The boost costs roughly 10 to 15 % of the load, while an always-on ESP32, PN532 and dark ring would flatten the cells in weeks. The plan became a Pololu latching switch that cuts everything when the player is not playing, and a second one for the ring. The cost is that a tag can no longer wake the player.

## Handoff

This section records where the upright design stands, so work can resume without the earlier conversation (Linear SYM-501).

### Agreed decisions

- **Tool:** CadQuery, in `cube.py`. SolidCraft was considered and dropped in favour of CadQuery with interactive GLB previews. `model.py` (the deck) stays untouched.
- **Shape:** the original wider-than-tall rounded rectangle with tight corner radii, not an equal-sided cube. Generated mockups should use `concepts/fox-alternative.png` as a strict geometry reference.
- **Split:** a plan-view U shell (back, both sides, all four rounded corners), a flat full-height front, a flat lid and a flat base. The front shows only two straight vertical seams where the flat face meets the corners, and keeps four visible corner screws for the look. Rejected: an inset front panel with a seam all round it, an open-front box, a bottom service panel, and a three-piece top/middle/bottom split.
- **Front:** 77 mm grille on the left, three full-size plate-mount MX switches (previous, orange play/pause, next) on the right, "Raconteur" debossed 0.6 mm (raised lettering was tried and reverted), "R-01" recessed.
- **Lid:** the flush graphite disc and marks replace the recessed seat to avoid bridging when the lid prints face down. Centre the 32 mm off-white puck by hand, leaving a 2 mm graphite border. The EC11 turns indefinitely, so the knurled orange dial has no pointer or scale.
- **Volume display:** plan for 16 lights at 120 LEDs/m behind eight slots and a 1.0 mm skin. The one-piece black divider has a slotted roof and a solid floor. The open rim lets optional clear PETG wedges slide in before the strip goes on. Aim for a hidden ring when idle. Fade in on turning, fade out after a brief pause. Rejected positions: five bars under the grille, and five bars on the lid beside the dial.
- **Rear:** USB-C opening and a charging light only. No headphone jack.
- **Reader mount:** the measured PN532 sits in a 43.4 × 41.1 × 4.8 mm pocket in the lid. Small enough screws weren't available, so two fixed lips and two replaceable tabs hold the board instead. Glue the tabs only to the lid. Cut them off for service. The single-colour `reader_test.stl` coupon is not an assembly part. Its revised version fits the board; tag range, the tabs and the full lid are untested.
- **Mounting:** cable ties are preferred over bespoke mounts. The base has raised tie bridges, so nothing shows underneath.
- **Fasteners:** the lid and base screw separately to the shell with 14 mm countersunk screws for plastic. Use 3.0 mm pilots, 3.6 mm clearance holes and 6.2 mm countersinks. Keep the four front inserts separate from these mounts.
- **Storage:** audio on a microSD breakout inside the case, managed over WiFi.
- **Firmware:** a custom PlatformIO project in `firmware/`, using the Arduino framework and Adafruit NeoPixel. ESPHome was rejected because its media player has no microSD source or WiFi upload, so the final firmware would need custom code anyway.
- **Controller:** ESP32-S3 SuperMini, with the pin assignments in Hardware plans. Rejected: the ESP32-C3 SuperMini, which was short of pins and would have needed a resistor ladder for the keys.
- **Materials:** exterior in white or silver PLA (undecided), black PLA for the divider.
- **Power switching:** a Pololu Mini Pushbutton Power Switch LV cuts all power when the player is not playing. The play key switches it on and the ESP32 switches it off. A second one switches the light ring when it is dark. Details are in [Power switching](#power-switching). Rejected: low-side N-channel MOSFET modules.

### Measured parts

- **Speaker:** 80 × 80 mm squircle frame, holes on a 60 mm square, 77 mm soft area with a raised 70 mm ring inside it. Depth unmeasured, but nothing sits behind it, so it doesn't matter.
- **Charger:** TP4056-style USB-C board, 27.87 × 17.5 × 0.95 mm, 28.47 mm long including the socket, 4.2 mm high overall.
- **Battery holder:** 2 × 18650, 78 × 41 × 26 mm.
- **PN532:** 42.8 × 40.5 × 1.6 mm board, with two 3 mm mounting holes 7.5 mm from each adjacent edge. Tag range, the glued tabs, the full lid and visibility in white PLA are untested. The header offsets are measured, except the SPI pin-row estimate of 5.5 mm from the rear board edge.
- **ESP32 board:** ESP32-S3 SuperMini, a nominal 23.5 × 18 mm, not measured.
- **EC11:** bare encoder with a threaded bushing and nut. Body width is nominal. The 18.6 mm dial measured 2.0 mm above the lid when clicked; the 20.0 mm dial should leave about 0.6 mm. The 18.8 mm dial keeps that skirt and has a 1.1 mm cap over the shaft, because the shaft showed through the 0.6 mm cap of the 18.3 mm dial. The 18.8 mm dial is untested.
- **LED strips on hand:** 30 LEDs/m NeoPixels (addressable) and a 12 V RGB strip (not addressable). The NeoPixel strip is 10 mm wide.

### Open questions

- Which amplifier board is on hand. At high volume, a loud bass note during a WiFi transmit may need more than the roughly 1 A the MT3608 can give at 5 V from one cell, which could reset the ESP32.
- Whether the battery holder is wired in series or in parallel.
- Which GPIOs drive the main switch's OFF pin and the ring switch's CTRL pin.
- Tag range through the lid, the glued tabs, the full lid, visibility in white PLA and the two-colour target and marks remain untested. The single-colour `reader_test.stl` cannot check the exact two-colour target or mark visibility. Check solder clearance, the measured header offsets and the estimated SPI pin-row position on the full lid.
- Check for light leaking past the loose roof edge and between segments. Check visibility when idle before printing the whole lid.
- Trial-fit the new lid tabs and base posts. Check grip after refitting and head seating in the assembled parts.

## Unknowns and outstanding work

- Compare two lit chambers with and without a wedge. Check the halo, idle visibility, strip fit, package clearance and revised divider roof.
- Test PN532 read range through the full printed lid and fit the board with the glued tabs. Check solder clearance, the measured header offsets and the estimated SPI pin-row position.
- Measure the ESP32-S3 SuperMini and check its fit on the tie bridges. Validate its pin assignments and test firmware on hardware. Choose and validate the EC11 encoder, amplifier board, USB-C charging board, and 18650 holder.
- Measure speaker depth, confirm mounting holes and check the provisional bosses. The amplifier is undecided.
- Trial-fit the current 18.8 mm dial, the controller and the holder. Test the glue-on reader tabs and remaining board mounts, then check cable routing, strain relief and service access.
- Write firmware that maps tag IDs to audio tracks.
- Validate battery holder fit, charging, protection, heat, and mechanical retention.
- Bench test both power switches: switch-on from the play key, self-shutdown, the off-state current of the whole build and the dark ring with its power cut. Find a place for both boards in the case.

## Limitations and safety

- This is an adult project and a printable appearance-and-fit prototype, not a toy, and not for infants or young children.
- It contains small detachable parts, including the puck, keys, dial, and screws, which are choking hazards. Keep them away from children and pets.
- Do not treat the unpowered deck mock-up as a finished or safe electrical enclosure.
- A battery build using two 18650 cells needs protected cells, a compatible holder and charging board, correct polarity, short-circuit and mechanical-damage protection, and a design that manages heat. Do not charge unattended.
- Check every fit and all electrical safety before powering a build.
- The upright enclosure is not fully printed; test pieces include dial trials and lid, divider, reader and screw coupons. Check control retention and mechanical fits before considering a powered build.
