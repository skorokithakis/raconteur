#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["cadquery==2.7.0"]
# ///
"""Print a pilot-hole comparison for 14 mm countersunk screws for plastic."""

from pathlib import Path

import cadquery as cq


def main() -> None:
    pilots = [(-14, 3.1), (0, 3.2), (14, 3.3)]
    base = cq.Workplane("XY").box(42, 20, 2).translate((0, -4, 1))
    for x, diameter in pilots:
        post = cq.Workplane("XY", origin=(x, 0, 2)).circle(4.5).extrude(13)
        bore = cq.Workplane("XY", origin=(x, 0, 2)).circle(diameter / 2).extrude(13)
        label = cq.Workplane("XY", origin=(x, -9, 1.4)).text(
            f"{diameter:.1f}", 4, 0.6, font="DejaVu Sans", kind="bold"
        )
        base = base.union(post).cut(bore).cut(label)

    # The 5.8 mm countersink left the head slightly proud. At 90 degrees,
    # widening the opening by 0.4 mm lets the head sit 0.2 mm deeper.
    plate = (
        cq.Workplane("XY")
        .box(42, 10, 3)
        .faces(">Z").workplane()
        .pushPoints([(x, 0) for x, _ in pilots])
        .cskHole(3.6, 6.2, 90)
        .translate((0, 15, 1.5))
    )
    parts = cq.Compound.makeCompound([base.val(), plate.val()])
    assert parts.isValid() and len(parts.Solids()) == 2
    output = Path(__file__).parent / "upright" / "screw_test.stl"
    output.parent.mkdir(exist_ok=True)
    parts.exportStl(str(output), tolerance=0.01, angularTolerance=0.1)


if __name__ == "__main__":
    main()
