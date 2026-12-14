# Raconteur R-01

I want to build a music player that my kid can use before they can read. The idea is that you put a little figurine on top of it and it plays the music associated with that figurine.

I'm calling it Raconteur, and I'm trying to make it look like something Teenage Engineering would make, mostly because I really like how their stuff looks.

[![Early cube concept](concepts/fox-alternative.png)](concepts/fox-alternative.png)

This is an early render of the cube, not a photo of something I've built. I'm keeping the big orange knob, but not the fox.

Each figurine would have a little contactless tag underneath it, so the player could tell which one you'd put down. I haven't figured out what the figurines themselves will look like yet.

## Project log

The first design was quite a bit flatter than the cube, and it had a little robot on it:

[![Original Raconteur robot concept](concepts/original-concept.png)](concepts/original-concept.png)

I liked both designs, but I started with the flat one for a very simple reason: GPT gave me a printable model of it.

I took the robot off the model and kept the round puck it stood on, which has a recess underneath for a tag. Then I started looking at how much room I had for the bits that would actually play music.

I had 22.4 mm under the puck reader, and I reckoned the holder for my two 18650 cells would take up about 22 mm of that. I still need to measure the holder, but that left me a fairly optimistic 0.4 mm for the reader itself.

So I asked for another render with a thicker case. I never got around to making the printable model any thicker.

[![Raconteur horizontal deck](concepts/r-01-mockup.png)](concepts/r-01-mockup.png)

I already have an EC11 rotary encoder for the volume knob. You can also press down on the shaft, so I could use it to mute the player without having to find room for another button.

The five little bars next to the knob are supposed to show the volume. They're just recesses in the model, and I really don't want to solder five tiny LEDs individually. Luckily, I have a fairly dense NeoPixel strip, so I can space the bars to match the LEDs on it.

At this point I decided to go back to the cube.

I'll keep the reader and volume knob on top, with the speaker and three playback buttons on the front. I also want to put the five bars on the front of the cube, with a diffuser between them and the strip.

## Status

I haven't built either version yet. Next I need to measure the parts I have, including the spacing between the LEDs, so I can start modelling the cube.

If you run [`model.py`](model.py), you'll get the STEP and STL files for the flat version. I haven't printed it yet, the controls are just for show, and I haven't added any audio electronics or written the firmware.

**The printable mockup is for adults only.** It has small parts that can come off, so keep it away from children.

I've put the dimensions, printing and assembly instructions for the flat version, and my notes on the hardware for the cube in [PROJECT.md](PROJECT.md).
