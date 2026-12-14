# AGENTS.md

Guidance for agents working in this repository.

## Documentation

- Reserve first-person prose for text the human author wrote personally. Preserve it when editing. Write new documentation in conversational third person, and address the reader directly where useful. Do not write as the author or use “we” on their behalf.
- Lead `README.md` with the available render of the current design direction. The current direction is the upright cube, and the existing cube render is an early cube concept: label it as such, state that the fox figure is not part of the current design, and state that it is not a built device. Do not infer the current design from filename or recency.
- The current design direction and the current model are different things. The upright cube is unmodelled; the repository ships `model.py` for the horizontal deck, and running it locally produces that deck's STEP and STL. Keep the cube plan and the deck model clearly separate.
- Keep public docs accurate about generated files: only `model.py` ships; STEP and STL are local outputs.
- Do not apply the deck's dimensions, fit figures, or print instructions to the cube, and do not invent cube measurements, part fits, or wiring.
- Keep the earlier deck images inline in a chronological project story. Explain that the deck went first because GPT produced a printable mockup of it. Record the later cube decision without inventing a rationale.
- Keep the README maker log detailed in short narrative paragraphs: the deck holder clearance against the estimated height and the thicker render, how the EC11 push switch could save a separate control, five bars on one strip to avoid soldering tiny LEDs, then the later decision to return to the cube.
- Retain the deck print instructions as optional history. Do not present building the abandoned deck as the next step.
- Keep `README.md` attractive and product-focused. Put detailed history, dimensions, printing and assembly, hardware plans, unknowns, and safety in `PROJECT.md`, and refer to it from the README.
- Keep the cube plan clearly labelled as a plan, with its unmodelled status and pending measurements explicit. Do not present any cube detail as validated hardware.
- Describe playback as intended, not functional. The PN532 reader would read tags, and controller firmware would map tag IDs to tracks. The current model has no audio electronics or firmware, its controls are cosmetic, and the puck only has a recess for an optional tag.
- An existing speaker has mounting holes. Measure it and the available parts before designing a mount.
- Mention that this is an adult-only prototype with small detachable parts.
- Update the docs whenever the design, model, renders, or plans change.
- Do not reference concept image paths that do not exist.

## Concept images

- Preserve and link existing renders with relative paths:
  - `concepts/fox-alternative.png` for the early upright cube concept.
  - `concepts/r-01-mockup.png` for the robot-free horizontal deck.
  - `concepts/original-concept.png` for the original robot concept.
  - `concepts/cube-seam-mockup.png` for the cube's four-piece split and panel seams.
- Add every new render or mockup to `README.md` inline, in the chronological project story, and label it as a generated image, not a model or a built device.
- Keep the deck renders inline in the chronological project story.
- Do not regenerate or replace concept images without being asked.
- Ensure any new image has no personal metadata. Strip metadata before adding it.

## Industrial design

The design language is inspired by Teenage Engineering:

- Matte warm grey `#DFDDD5` body, graphite `#292929` details, signal orange `#FF5C00` accents, and off-white `#F4F1E8`.
- A grid-based layout with a flat face and consistent rounded corners.
- Precise circular perforations, recessed functional fasteners, and a thin graphite seam.
- A central dark reader platform with fine marks.
- Restrained lowercase geometric type and the R-01 designation.
- A knurled orange push dial and square charcoal keys with an orange play key.
- A rear USB-C connector and charging light.
- No decorative clutter. Controls must be captive, and safety comes before aesthetics.

## Model and outputs

- `model.py` is the editable CadQuery source for the horizontal deck. Keep it unchanged unless a ticket explicitly changes the model.
- Generated `.step` and `.stl` files are ignored and must not be committed. The ignore rules match both extensions in any letter case at any depth.
- Generated build outputs and local tooling, including tickets, stay out of the repository.
