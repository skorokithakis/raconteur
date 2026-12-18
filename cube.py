#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11,<3.14"
# dependencies = ["cadquery==2.7.0", "trimesh==5.2.5", "scipy"]
# ///
"""Nominal enclosure for the upright Raconteur R-01.

The enclosure prints as four panels:

* the plan-view U shell, open at the front, with the left, rear and right
  walls, all four rounded vertical corners and short front returns;
* the flat front panel, which runs from the lid to the floor and carries the
  full grille, the labels, the MX cutouts and the speaker pilot bosses;
* the flat top plate with the flush reader target, the encoder
  and the hidden LED channel;
* the bottom plate with raised tie bridges and charger rails.

Four short screws enter the lid posts from below through internal shell tabs.
Four more secure the base to separate shell posts. Four recessed M3 screws
hold the front panel to inserts in the U shell's front returns.

The charger dimensions are measured; clearances are provisional.
The model omits hardware and wiring.
The speaker is a physical part, not a printed one; the front panel
only provides its full 77 mm perforated field, the 60 mm square pilot bosses
and clear space behind it.

Print the two lid colours together, top face down. The graphite disc and
marks fill the warm grey plate so there is no bridge under the puck.
The PN532 and LED pockets open upwards. The upper shell mounts grow from
the side walls at 45 degrees when printed upright.

The LED master ring is the strip backing path. The channel runs 8 mm
inward for the lit face and is open to the underside, so the strip may
stand proud of the top plate and the divider insert can pick it up from
below.

Assembly coordinates put the front at -Y, the bottom at Z = 0, and the origin
at the centre of the footprint. Lengths are millimetres.
"""

from __future__ import annotations

import math
from pathlib import Path

import cadquery as cq
import trimesh
from cadquery import Vector

WIDTH = 148.0
HEIGHT = 130.0
DEPTH = 124.0
CORNER_RADIUS = 5.0
WALL = 3.0

TOP_THICKNESS = 8.0
BOTTOM_THICKNESS = 4.0
FRONT_THICKNESS = 3.0
FRONT_CLEARANCE = 0.25

INSERT_HOLE_DIAMETER = 4.2
INSERT_DEPTH = 6.0
SCREW_HOLE_DIAMETER = 3.4
SCREW_HEAD_DIAMETER = 6.2
SCREW_HEAD_DEPTH = 1.8
ENGRAVE_DEPTH = 0.8
LOGO_DEPTH = 0.6

SHELL_BOTTOM = BOTTOM_THICKNESS
SHELL_TOP = HEIGHT - TOP_THICKNESS
SHELL_HEIGHT = SHELL_TOP - SHELL_BOTTOM
FRONT_OPENING_HALF_WIDTH = WIDTH / 2 - CORNER_RADIUS
FRONT_PANEL_WIDTH = 2 * FRONT_OPENING_HALF_WIDTH - 2 * FRONT_CLEARANCE
FRONT_PANEL_BOTTOM = SHELL_BOTTOM + FRONT_CLEARANCE
FRONT_PANEL_TOP = SHELL_TOP - FRONT_CLEARANCE
FRONT_PANEL_HEIGHT = FRONT_PANEL_TOP - FRONT_PANEL_BOTTOM

GRILLE_XZ = (-20.0, 66.0)
GRILLE_DIAMETER = 77.0
GRILLE_HOLE_DIAMETER = 1.5
GRILLE_HOLE_PITCH = 2.5
GRILLE_HOLE_FIELD_RADIUS = GRILLE_DIAMETER / 2

SPEAKER_FRAME_SIZE = 80.0
SPEAKER_FRAME_HOLE_DIAMETER = 4.0
SPEAKER_SOFT_DIAMETER = 77.0
SPEAKER_SOFT_RADIUS = SPEAKER_SOFT_DIAMETER / 2
SPEAKER_HOLE_SQUARE = 60.0
SPEAKER_PILOT_BOSS_DIAMETER = 7.0
SPEAKER_PILOT_DIAMETER = 2.5
SPEAKER_PILOT_DEPTH = 6.0
SPEAKER_BOSS_HEIGHT = 5.0
SPEAKER_RESERVE_DEPTH = 35.0

READER_XY = (-26.5, -15.0)
READER_MARK_RADIUS = 28.0
READER_TARGET_DEPTH = 0.6
READER_DISC_DIAMETER = 36.0
READER_MARK_COUNT = 36
PUCK_DIAMETER = 32.0
PN532_WIDTH = 42.8
PN532_DEPTH = 40.5
PN532_THICKNESS = 1.6
PN532_POCKET_WIDTH = 43.4
PN532_POCKET_DEPTH = 41.1
PN532_POCKET_HEIGHT = 4.8
PN532_POCKET_FLOOR = SHELL_TOP + PN532_POCKET_HEIGHT
READER_RETAINER_WIDTH = 6.0
READER_RETAINER_REACH = 1.4
READER_RETAINER_Z = PN532_POCKET_FLOOR - PN532_THICKNESS - 0.4
# The fixed lips print as overhangs in the face-down lid, and their first layer
# sagged into the board gap. They leave one more 0.2 mm layer than the loose
# tabs, which print foot down without an overhang and keep the tighter gap.
READER_LIP_Z = PN532_POCKET_FLOOR - PN532_THICKNESS - 0.6
READER_RETAINER_CENTRES = (READER_XY[1] - 11.0, READER_XY[1] + 11.0)
READER_TAB_FOOT = 6.0
READER_TAB_THICKNESS = 1.6
PN532_RELIEF_DEPTH = 1.0
PN532_PIN_PITCH = 2.54
PN532_SPI_PINS = 8
PN532_SPI_RIGHT_INSET = 15.3
PN532_SPI_END_MARGIN = 2.0
PN532_SPI_RELIEF_INWARD = 8.5
PN532_SPI_ROW_FROM_REAR_EDGE = 5.5
PN532_I2C_WIDTH = 5.0
PN532_I2C_INSET = 6.5
PN532_I2C_END_INSET = 16.15
PN532_I2C_END_MARGIN = 2.0
READER_TEST_MARGIN = 10.0

ENCODER_XY = (38.0, 25.0)
ENCODER_HOLE_DIAMETER = 7.2
# The nut clamps the lid; the two parallel flats take the turning load.
ENCODER_BODY_WIDTH = 12.0
ENCODER_SIDE_CLEARANCE = 0.3
# The lid face has no recess round the encoder. The dial hides it, and printed
# face down it needed a 15 mm bridge. The seat is 2.4 mm thick so the encoder
# body stays where the old 0.4 mm recess over a 2 mm seat put it, and the
# measured dial height still holds. Only the nut sits 0.4 mm higher.
ENCODER_PANEL_THICKNESS = 2.4
ENCODER_PANEL_LAND_DIAMETER = 20.0
ENCODER_SEAT_Z = HEIGHT - ENCODER_PANEL_THICKNESS
LED_STRIP_PITCH = 1000.0 / 60.0
# Measured: the NeoPixel strip is 10 mm wide. It stands on edge, so its width
# sets how far the divider reaches below the lid. The channel keeps its 8 mm
# radial width so the printed lid face does not change.
LED_STRIP_WIDTH = 10.0
LED_CHANNEL_WIDTH = 8.0
LED_COUNT = 8
# The master ring is the strip backing path; eight LEDs at 60 per metre fit
# its circumference. The channel extends 8 mm inward from it.
LED_MASTER_RING_DIAMETER = LED_COUNT * LED_STRIP_PITCH / math.pi
LED_CHANNEL_OUTER_DIAMETER = LED_MASTER_RING_DIAMETER
LED_CHANNEL_INNER_DIAMETER = LED_MASTER_RING_DIAMETER - 2 * LED_CHANNEL_WIDTH
# One millimetre (five 0.2 mm layers) matches a typical solid shell. A 0.4 mm
# test print showed the channel walls as a dark line through the skin, and
# without the divider fitted the skin alone holds the encoder island.
LED_FACE_THICKNESS = 1.0
LED_STRIP_THICKNESS = 0.5  # Measured between packages.
MASK_RADIUS = LED_MASTER_RING_DIAMETER / 2 - LED_STRIP_THICKNESS - 0.1
MASK_BORE = LED_CHANNEL_INNER_DIAMETER / 2 + 0.25
MASK_WALL = 1.2
MASK_TOP = HEIGHT - LED_FACE_THICKNESS
MASK_CEILING = MASK_TOP - 0.8
MASK_FLOOR = MASK_TOP - LED_STRIP_WIDTH - 0.6
DIVIDER_POST_OFFSET = LED_MASTER_RING_DIAMETER / 2 + 4
DIVIDER_POST_RADIUS = 3.0
# The posts stop short of the lid so the mask top seats against the channel
# ceiling first. Posts that reached the lid would hold the mask off it.
DIVIDER_POST_TOP_GAP = 0.8
DIAL_RADIUS = 15.0
# Measured on the printed 18.6 mm dial, whose skirt reached 1.6 mm below the
# first 17 mm dial: with the switch clicked, the skirt still stood 2.0 mm above
# the lid. That is about 1.7 mm more than predicted from an earlier measurement
# of the first dial, so the model now places the dial from this one. The skirt
# grows downwards by another 1.4 mm, which leaves about 0.6 mm when clicked.
DIAL_CLICK_TRAVEL = 0.5
DIAL_MEASURED_CLICKED_GAP = 2.0
PRINTED_DIAL_SKIRT_EXTENSION = 1.6
DIAL_SKIRT_EXTENSION = PRINTED_DIAL_SKIRT_EXTENSION + 1.4
# Height of the 17 mm dial's base above the lid with the switch at rest.
DIAL_BASE_HEIGHT = (
    DIAL_MEASURED_CLICKED_GAP + DIAL_CLICK_TRAVEL + PRINTED_DIAL_SKIRT_EXTENSION
)
DIAL_GAP = DIAL_BASE_HEIGHT - DIAL_SKIRT_EXTENSION
# On the 20.0 mm dial the shaft tip stopped 0.8 mm short of the 15 mm socket
# end, under a 2.0 mm cap. The top comes down 1.7 mm and the skirt stays: the
# socket keeps 0.5 mm of air above the tip. On that print the shaft showed
# through the 0.6 mm cap, so the top goes up 0.5 mm for a 1.1 mm cap.
DIAL_SOCKET_DEPTH = 14.7
DIAL_TOP_HEIGHT = DIAL_SOCKET_DEPTH + 1.1

BUTTON_X = 41.0
BUTTON_Z = (38.0, 66.0, 94.0)
MX_PLATE_THICKNESS = 1.5

FRONT_SCREW_X = 56.0
FRONT_SCREW_Z = (FRONT_PANEL_BOTTOM + 14.0, 116.0)
FRONT_TAB_INNER_X = 50.0
FRONT_TAB_DEPTH = 8.0
FRONT_LOWER_TOP = SHELL_BOTTOM + 20.0
# At the speaker corner (60, 106) the slope passes 1 mm above the frame.
FRONT_RAMP_TIP = 117.0

# The 3 mm pilot printed at 2.5 mm on the screw test block. The two
# patterns are staggered so the lower posts never block the driver.
PLATE_SCREW_LENGTH = 14.0
PLATE_CLEARANCE = 3.6
PLATE_PILOT = 3.0
PLATE_PILOT_DEPTH = 12.0
LID_MOUNTS = [(x, y) for x in (-65, 65) for y in (-33, 35)]
BASE_MOUNTS = [(x, y) for x in (-68, 68) for y in (-46, 49)]
LID_POST_RADIUS = 4.5
LID_POST_BOTTOM = SHELL_TOP - 8
LID_TAB_BOTTOM = LID_POST_BOTTOM - 4
DRIVER_RADIUS = 4.1
DRIVER_SHOULDER = LID_TAB_BOTTOM - (DRIVER_RADIUS - SCREW_HEAD_DIAMETER / 2)
BASE_POST_TOP = SHELL_BOTTOM + PLATE_PILOT_DEPTH + 2

HOLDER_WIDTH = 78.0
HOLDER_DEPTH = 41.0
HOLDER_HEIGHT = 26.0
HOLDER_CLEARANCE = 0.4
HOLDER_POCKET_CENTER_X = -25.0
HOLDER_POCKET_FRONT = -11.0
ESP32_WIDTH = 18.0
ESP32_LENGTH = 22.0
TIE_CHANNEL_WIDTH = 3.8
TIE_CHANNEL_HEIGHT = 2.2
BRIDGE_WALL = 1.6
BRIDGE_FOOT_FILLET = 1.2
BRIDGE_ROOF_FILLET = 0.6
BRIDGE_TOP = BOTTOM_THICKNESS + TIE_CHANNEL_HEIGHT + BRIDGE_WALL
BOARD_COLUMNS = (20.0, 30.5, 41.0, 51.5, 62.0)
BOARD_ROWS = (-32.0, -22.0, -12.0, -2.0, 8.0, 18.0)

USB_C_CENTER_X = 25.0
USB_C_CENTER_Z = 20.0
CHARGER_LENGTH = 27.87
CHARGER_OVERALL_LENGTH = 28.47
CHARGER_WIDTH = 17.5
CHARGER_THICKNESS = 0.95
CHARGER_HEIGHT = 4.2
SOCKET_OVERHANG = CHARGER_OVERALL_LENGTH - CHARGER_LENGTH
SOCKET_HEIGHT = CHARGER_HEIGHT - CHARGER_THICKNESS
USB_C_WIDTH = 9.6
USB_C_HEIGHT = SOCKET_HEIGHT + 0.7
CHARGER_BOTTOM = USB_C_CENTER_Z - SOCKET_HEIGHT / 2 - CHARGER_THICKNESS
CHARGER_TOP = CHARGER_BOTTOM + CHARGER_THICKNESS
REAR_INSIDE = DEPTH / 2 - WALL
PORT_WEB = 0.9
CHARGER_END = DEPTH / 2 - PORT_WEB - 0.15
CHARGER_START = CHARGER_END - CHARGER_LENGTH
RAIL_OFFSET = CHARGER_WIDTH / 2 + 0.25
CLAMP_HEIGHT = CHARGER_TOP + 0.2
CLAMP_SCREW_Y = CHARGER_START + 9
# Estimated from the component-side photo, with the socket facing the rear.
CHARGE_LIGHT_X = USB_C_CENTER_X + 7.0
CHARGE_LIGHT_Z = CHARGER_TOP + 4.5
CHARGE_LIGHT_DIAMETER = 3.2

FRONT_Y = -DEPTH / 2


def block(
    x0: float, x1: float, y0: float, y1: float, z0: float, z1: float
) -> cq.Workplane:
    """Axis-aligned solid between two corners, in any corner order."""
    xa, xb = sorted((x0, x1))
    ya, yb = sorted((y0, y1))
    za, zb = sorted((z0, z1))
    return (
        cq.Workplane("XY")
        .box(xb - xa, yb - ya, zb - za)
        .translate(((xa + xb) / 2, (ya + yb) / 2, (za + zb) / 2))
    )


def cylinder_z(radius: float, z0: float, z1: float, x: float, y: float) -> cq.Workplane:
    return cq.Workplane(
        obj=cq.Solid.makeCylinder(
            radius, abs(z1 - z0), Vector(x, y, min(z0, z1)), Vector(0, 0, 1)
        )
    )


def cylinder_x(radius: float, x0: float, x1: float, y: float, z: float) -> cq.Workplane:
    return cq.Workplane(
        obj=cq.Solid.makeCylinder(
            radius, abs(x1 - x0), Vector(min(x0, x1), y, z), Vector(1, 0, 0)
        )
    )


def cylinder_y(radius: float, y0: float, y1: float, x: float, z: float) -> cq.Workplane:
    return cq.Workplane(
        obj=cq.Solid.makeCylinder(
            radius, abs(y1 - y0), Vector(x, min(y0, y1), z), Vector(0, 1, 0)
        )
    )


def vertical_rounded_box(
    width: float, depth: float, z0: float, z1: float, radius: float
) -> cq.Workplane:
    return (
        cq.Workplane("XY")
        .box(width, depth, z1 - z0, centered=(True, True, False))
        .edges("|Z")
        .fillet(radius)
        .translate((0, 0, z0))
    )


def plate_clearance(
    x: float, y: float, bottom: float, top: float, radius: float = SCREW_HEAD_DIAMETER / 2
) -> cq.Workplane:
    # Both screw heads face down. Equal radial and axial taper gives a
    # 90 degree included angle even if the opening diameter changes.
    bore = PLATE_CLEARANCE / 2
    seat = cq.Solid.makeCone(radius, bore, radius - bore, Vector(x, y, bottom))
    return cylinder_z(bore, bottom, top, x, y).union(cq.Workplane(obj=seat))


def sloped_mount(
    side: float, inner: float, y0: float, y1: float, tip: float, top: float
) -> cq.Workplane:
    """Grow one millimetre inward per millimetre of height from the side wall."""
    wall = WIDTH / 2 - WALL
    return (
        cq.Workplane("XZ", origin=(0, y1, 0))
        .polyline([
            (side * wall, tip - (wall - inner)),
            (side * inner, tip),
            (side * inner, top),
            (side * wall, top),
        ])
        .close()
        .extrude(y1 - y0)
    )


def u_shell() -> cq.Workplane:
    outer = vertical_rounded_box(WIDTH, DEPTH, SHELL_BOTTOM, SHELL_TOP, CORNER_RADIUS)
    inner = vertical_rounded_box(
        WIDTH - 2 * WALL,
        DEPTH - 2 * WALL,
        SHELL_BOTTOM,
        SHELL_TOP,
        CORNER_RADIUS - WALL,
    )
    front_opening = block(
        -FRONT_OPENING_HALF_WIDTH,
        FRONT_OPENING_HALF_WIDTH,
        FRONT_Y - 1.0,
        FRONT_Y + FRONT_THICKNESS,
        SHELL_BOTTOM,
        SHELL_TOP,
    )
    body = outer.cut(inner).cut(front_opening)

    front = FRONT_Y + FRONT_THICKNESS
    rear = front + FRONT_TAB_DEPTH
    for side in (-1.0, 1.0):
        lower = block(
            side * (WIDTH / 2 - WALL), side * FRONT_TAB_INNER_X,
            front, rear, SHELL_BOTTOM, FRONT_LOWER_TOP,
        )
        upper = sloped_mount(side, FRONT_TAB_INNER_X, front, rear, FRONT_RAMP_TIP, SHELL_TOP)
        body = body.union(lower).union(upper)

    for x, y in LID_MOUNTS:
        tab = sloped_mount(
            math.copysign(1, x), abs(x) - 5, y - 6, y + 6, LID_TAB_BOTTOM, LID_POST_BOTTOM
        )
        # Continue the countersink down to the driver bore. A flat annular
        # shoulder here would leave a ledge printing over empty space.
        tab = tab.cut(cylinder_z(DRIVER_RADIUS, SHELL_BOTTOM, DRIVER_SHOULDER, x, y))
        seat = plate_clearance(x, y, DRIVER_SHOULDER, LID_POST_BOTTOM, DRIVER_RADIUS)
        body = body.union(tab.cut(seat))

    for x, y in BASE_MOUNTS:
        wall = math.copysign(WIDTH / 2, x)
        edge = math.copysign(abs(x) - 4.5, x)
        body = body.union(block(edge, wall, y - 5, y + 5, SHELL_BOTTOM, BASE_POST_TOP))
        body = body.cut(cylinder_z(
            PLATE_PILOT / 2, SHELL_BOTTOM, SHELL_BOTTOM + PLATE_PILOT_DEPTH, x, y
        ))

    body = cut_rear_connectors(body)
    for x in (FRONT_SCREW_X, -FRONT_SCREW_X):
        for z in FRONT_SCREW_Z:
            body = body.cut(
                cylinder_y(
                    INSERT_HOLE_DIAMETER / 2,
                    FRONT_Y + FRONT_THICKNESS,
                    FRONT_Y + FRONT_THICKNESS + INSERT_DEPTH,
                    x,
                    z,
                )
            )
    return body


def cut_rear_connectors(body: cq.Workplane) -> cq.Workplane:
    rear_y = DEPTH / 2
    # Recess the board edge as well as the socket. Only 0.60 mm of metal
    # projects past the board, much less than the full rear wall thickness.
    body = body.cut(
        block(
            USB_C_CENTER_X - RAIL_OFFSET - 0.3,
            USB_C_CENTER_X + RAIL_OFFSET + 0.3,
            REAR_INSIDE - 1,
            rear_y - PORT_WEB,
            CHARGER_BOTTOM - 1.2,
            CHARGER_BOTTOM + CHARGER_HEIGHT + 0.5,
        )
    )
    usb = block(
        USB_C_CENTER_X - USB_C_WIDTH / 2,
        USB_C_CENTER_X + USB_C_WIDTH / 2,
        rear_y - WALL - 1.0,
        rear_y + 1.0,
        USB_C_CENTER_Z - USB_C_HEIGHT / 2,
        USB_C_CENTER_Z + USB_C_HEIGHT / 2,
    )
    body = body.cut(usb.edges("|Y").fillet(1.5))
    body = body.cut(
        cylinder_y(
            CHARGE_LIGHT_DIAMETER / 2,
            rear_y - WALL - 1.0,
            rear_y + 1.0,
            CHARGE_LIGHT_X,
            CHARGE_LIGHT_Z,
        )
    )
    return body


def front_panel() -> cq.Workplane:
    body = block(
        -FRONT_PANEL_WIDTH / 2,
        FRONT_PANEL_WIDTH / 2,
        FRONT_Y,
        FRONT_Y + FRONT_THICKNESS,
        FRONT_PANEL_BOTTOM,
        FRONT_PANEL_TOP,
    )
    body = add_grille(body)
    body = add_buttons(body)
    body = add_front_screws(body)
    body = add_speaker_pilots(body)
    return add_lettering(body)


def add_grille(body: cq.Workplane) -> cq.Workplane:
    span = int(GRILLE_HOLE_FIELD_RADIUS / GRILLE_HOLE_PITCH)
    points = [
        (i * GRILLE_HOLE_PITCH, j * GRILLE_HOLE_PITCH)
        for i in range(-span, span + 1)
        for j in range(-span, span + 1)
        if math.hypot(i * GRILLE_HOLE_PITCH, j * GRILLE_HOLE_PITCH)
        <= GRILLE_HOLE_FIELD_RADIUS - GRILLE_HOLE_DIAMETER / 2
    ]
    grille = (
        cq.Workplane(
            "XZ",
            origin=(GRILLE_XZ[0], FRONT_Y + FRONT_THICKNESS, GRILLE_XZ[1]),
        )
        .pushPoints(points)
        .circle(GRILLE_HOLE_DIAMETER / 2)
        .extrude(FRONT_THICKNESS + 0.2)
    )
    return body.cut(grille)


def add_buttons(body: cq.Workplane) -> cq.Workplane:
    for z in BUTTON_Z:
        body = body.cut(mx_cutout(BUTTON_X, z))
        # The MX clips need a 1.5 mm plate, so the 3 mm panel is thinned from
        # the inside around each opening.
        body = body.cut(
            block(
                BUTTON_X - 10.0,
                BUTTON_X + 10.0,
                FRONT_Y + FRONT_THICKNESS,
                FRONT_Y + MX_PLATE_THICKNESS,
                z - 10.0,
                z + 10.0,
            )
        )
    return body


def mx_cutout(x: float, z: float) -> cq.Workplane:
    """Keep the edges straight for the retaining clips on full-size MX switches."""
    return block(
        x - 7.0,
        x + 7.0,
        FRONT_Y - 1.0,
        FRONT_Y + FRONT_THICKNESS + 1.0,
        z - 7.0,
        z + 7.0,
    )


def add_front_screws(body: cq.Workplane) -> cq.Workplane:
    for x in (FRONT_SCREW_X, -FRONT_SCREW_X):
        for z in FRONT_SCREW_Z:
            body = body.cut(
                cylinder_y(
                    SCREW_HEAD_DIAMETER / 2,
                    FRONT_Y,
                    FRONT_Y + SCREW_HEAD_DEPTH,
                    x,
                    z,
                )
            )
            body = body.cut(
                cylinder_y(
                    SCREW_HOLE_DIAMETER / 2,
                    FRONT_Y,
                    FRONT_Y + FRONT_THICKNESS,
                    x,
                    z,
                )
            )
    return body


def add_speaker_pilots(body: cq.Workplane) -> cq.Workplane:
    # The frame seats on these shoulders so its moving surround clears the grille.
    half = SPEAKER_HOLE_SQUARE / 2
    boss_y0 = FRONT_Y + FRONT_THICKNESS
    boss_y1 = boss_y0 + SPEAKER_BOSS_HEIGHT
    for dx in (-half, half):
        for dz in (-half, half):
            x = GRILLE_XZ[0] + dx
            z = GRILLE_XZ[1] + dz
            body = body.union(
                cylinder_y(
                    SPEAKER_PILOT_BOSS_DIAMETER / 2,
                    boss_y0,
                    boss_y1,
                    x,
                    z,
                )
            )
            body = body.cut(
                cylinder_y(
                    SPEAKER_PILOT_DIAMETER / 2,
                    boss_y1,
                    boss_y1 - SPEAKER_PILOT_DEPTH,
                    x,
                    z,
                )
            )
    return body


def add_lettering(body: cq.Workplane) -> cq.Workplane:
    # Positive extrusion on XZ points out of the front, towards negative Y.
    assert 0 < LOGO_DEPTH < FRONT_THICKNESS
    logo = cq.Workplane("XZ", origin=(-50, FRONT_Y + LOGO_DEPTH, 15)).text(
        "Raconteur",
        5.5,
        LOGO_DEPTH,
        font="DejaVu Sans",
        kind="bold",
        halign="left",
        valign="center",
    )
    designation = cq.Workplane("XZ", origin=(50, FRONT_Y + ENGRAVE_DEPTH, 15)).text(
        "R-01",
        4.0,
        ENGRAVE_DEPTH,
        font="DejaVu Sans",
        kind="bold",
        halign="right",
        valign="center",
    )
    return body.cut(logo).cut(designation)


def top_plate(cut_target: bool = True) -> cq.Workplane:
    body = vertical_rounded_box(WIDTH, DEPTH, SHELL_TOP, HEIGHT, CORNER_RADIUS)
    body = add_top_features(body, cut_target=cut_target)
    for x, y in LID_MOUNTS:
        body = body.union(cylinder_z(LID_POST_RADIUS, LID_POST_BOTTOM, SHELL_TOP, x, y))
        body = body.cut(cylinder_z(
            PLATE_PILOT / 2, LID_POST_BOTTOM, LID_POST_BOTTOM + PLATE_PILOT_DEPTH, x, y
        ))
    return body


def pn532_board_bounds() -> tuple[float, float, float, float]:
    return (
        READER_XY[0] - PN532_WIDTH / 2,
        READER_XY[0] + PN532_WIDTH / 2,
        READER_XY[1] - PN532_DEPTH / 2,
        READER_XY[1] + PN532_DEPTH / 2,
    )


def pn532_pocket_bounds() -> tuple[float, float, float, float]:
    return (
        READER_XY[0] - PN532_POCKET_WIDTH / 2,
        READER_XY[0] + PN532_POCKET_WIDTH / 2,
        READER_XY[1] - PN532_POCKET_DEPTH / 2,
        READER_XY[1] + PN532_POCKET_DEPTH / 2,
    )


def reader_tab(y: float) -> cq.Workplane:
    _, right, _, _ = pn532_pocket_bounds()
    half = READER_RETAINER_WIDTH / 2
    tip = right - READER_RETAINER_REACH
    # Only the flat foot touches the lid. The step reaches into the pocket
    # without scraping glue down the wall onto the board.
    foot = block(
        tip, right + READER_TAB_FOOT, y - half, y + half,
        SHELL_TOP - READER_TAB_THICKNESS, SHELL_TOP,
    )
    return foot.union(
        block(tip, right - 0.3, y - half, y + half, SHELL_TOP, READER_RETAINER_Z)
    )


def pn532_reliefs() -> tuple[tuple[float, float, float, float], ...]:
    _, x1, y0, y1 = pn532_board_bounds()
    _, _, _, pocket_y1 = pn532_pocket_bounds()
    spi_right = x1 - PN532_SPI_RIGHT_INSET
    spi_left = spi_right - (PN532_SPI_PINS - 1) * PN532_PIN_PITCH
    spi = (
        spi_left - PN532_SPI_END_MARGIN,
        spi_right + PN532_SPI_END_MARGIN,
        pocket_y1 - PN532_SPI_RELIEF_INWARD,
        pocket_y1,
    )
    i2c_x = x1 - PN532_I2C_INSET
    i2c = (
        i2c_x - PN532_I2C_WIDTH / 2,
        i2c_x + PN532_I2C_WIDTH / 2,
        y0 + PN532_I2C_END_INSET - PN532_I2C_END_MARGIN,
        y1 - PN532_I2C_END_INSET + PN532_I2C_END_MARGIN,
    )
    return spi, i2c


def add_top_features(body: cq.Workplane, cut_target: bool = True) -> cq.Workplane:
    if cut_target:
        body = body.cut(reader_target())

    px0, px1, py0, py1 = pn532_pocket_bounds()
    pn532 = block(px0, px1, py0, py1, SHELL_TOP, PN532_POCKET_FLOOR)
    body = body.cut(pn532.edges("|Z").fillet(1.5))
    half = READER_RETAINER_WIDTH / 2
    for y in READER_RETAINER_CENTRES:
        body = body.union(
            block(
                px0, px0 + READER_RETAINER_REACH, y - half, y + half,
                SHELL_TOP, READER_LIP_Z,
            )
        )
    for x0, x1, y0, y1 in pn532_reliefs():
        body = body.cut(
            block(
                x0,
                x1,
                y0,
                y1,
                PN532_POCKET_FLOOR - 1.0,
                PN532_POCKET_FLOOR + PN532_RELIEF_DEPTH,
            )
        )

    body = body.cut(
        cylinder_z(
            ENCODER_HOLE_DIAMETER / 2,
            HEIGHT - TOP_THICKNESS - 1.0,
            HEIGHT + 1.0,
            ENCODER_XY[0],
            ENCODER_XY[1],
        )
    )
    x, y = ENCODER_XY
    half = ENCODER_BODY_WIDTH / 2 + ENCODER_SIDE_CLEARANCE
    radius = ENCODER_PANEL_LAND_DIAMETER / 2
    pocket = cylinder_z(radius, SHELL_TOP, ENCODER_SEAT_Z, x, y)
    body = body.cut(
        pocket.intersect(
            block(
                x - half,
                x + half,
                y - radius - 1,
                y + radius + 1,
                SHELL_TOP - 1,
                HEIGHT,
            )
        )
    )
    for x in divider_mounts():
        body = body.cut(
            cylinder_z(0.85, SHELL_TOP - 1, SHELL_TOP + 5, x, ENCODER_XY[1])
        )
    return body.cut(led_channel())


def reader_test() -> cq.Workplane:
    px0, px1, py0, py1 = pn532_pocket_bounds()
    crop = block(
        px0 - READER_TEST_MARGIN,
        px1 + READER_TEST_MARGIN,
        py0 - READER_TEST_MARGIN,
        py1 + READER_TEST_MARGIN,
        SHELL_TOP - 1.0,
        HEIGHT + 1.0,
    )
    # Leave the target solid so the single-colour coupon prints face down with
    # full bed contact instead of a 0.6 mm recess under the first layer.
    return top_plate(cut_target=False).intersect(crop)


def reader_target() -> cq.Workplane:
    disc = cylinder_z(
        READER_DISC_DIAMETER / 2, HEIGHT - READER_TARGET_DEPTH, HEIGHT, *READER_XY
    )
    marks = []
    for index in range(READER_MARK_COUNT):
        length = 3.4 if index % (READER_MARK_COUNT // 4) == 0 else 2.2
        mark = (
            cq.Workplane("XY")
            .box(0.6, length, READER_TARGET_DEPTH)
            .translate((0.0, READER_MARK_RADIUS, HEIGHT - READER_TARGET_DEPTH / 2))
            .rotate((0, 0, 0), (0, 0, 1), index * 360 / READER_MARK_COUNT)
            .translate((READER_XY[0], READER_XY[1], 0.0))
        )
        marks.append(mark.val())
    return cq.Workplane(obj=cq.Compound.makeCompound([disc.val(), *marks]))


def led_channel() -> cq.Workplane:
    # The backing path is the master ring. The strip sits against its outer
    # wall with the LEDs facing inward. The channel is open to the underside,
    # so the 10 mm strip may project below the 8 mm top plate and the divider
    # insert can pick it up.
    channel = cylinder_z(
        LED_CHANNEL_OUTER_DIAMETER / 2,
        HEIGHT - TOP_THICKNESS,
        HEIGHT - LED_FACE_THICKNESS,
        ENCODER_XY[0],
        ENCODER_XY[1],
    )
    return channel.cut(
        cylinder_z(
            LED_CHANNEL_INNER_DIAMETER / 2,
            HEIGHT - TOP_THICKNESS - 1.0,
            HEIGHT + 1.0,
            ENCODER_XY[0],
            ENCODER_XY[1],
        )
    )


def charger_rails(body: cq.Workplane) -> cq.Workplane:
    # Stop against the bare centre of the terminal end. The corners and
    # underside of the connector need room for pads and solder joints.
    x = USB_C_CENTER_X
    stop = CHARGER_START - 0.2
    body = body.union(
        block(x - 2, x + 2, stop - 3, stop, BOTTOM_THICKNESS, CHARGER_TOP + 1)
    )
    for side in (-1, 1):
        edge = x + side * RAIL_OFFSET
        screw = edge + side * 3
        body = body.union(
            block(
                x + side * 4,
                edge,
                CHARGER_START + 6,
                CHARGER_END - 8,
                BOTTOM_THICKNESS,
                CHARGER_BOTTOM,
            )
        )
        body = body.union(
            block(
                edge,
                edge + side * 6,
                CHARGER_START + 4,
                REAR_INSIDE - 1,
                BOTTOM_THICKNESS,
                CLAMP_HEIGHT,
            )
        )
        body = body.cut(
            cylinder_z(0.85, CLAMP_HEIGHT - 7, CLAMP_HEIGHT + 1, screw, CLAMP_SCREW_Y)
        )
    return body


def charger_keeper() -> cq.Workplane:
    # The bridge prints upside down. Its feet seat on the rails so the
    # screws cannot clamp the components or bend the circuit board.
    x = USB_C_CENTER_X
    y = CLAMP_SCREW_Y
    top = CHARGER_BOTTOM + CHARGER_HEIGHT + 1
    part = block(x - RAIL_OFFSET - 1, x + RAIL_OFFSET + 1, y - 2, y + 2, top, top + 2)
    for side in (-1, 1):
        edge = x + side * RAIL_OFFSET
        part = part.union(
            block(edge, edge + side * 6, y - 3, y + 3, CLAMP_HEIGHT, top + 2)
        )
        # Leave the estimated status light positions clear between the fingers.
        part = part.union(block(edge, edge + side * 2, y - 3, y + 13, top, top + 2))
        for offset in (-3, 11):
            part = part.union(
                block(
                    edge - side * 1.05,
                    edge + side * 2,
                    y + offset,
                    y + offset + 2,
                    CLAMP_HEIGHT,
                    top + 2,
                )
            )
        part = part.cut(cylinder_z(1.15, CLAMP_HEIGHT - 1, top + 3, edge + side * 3, y))
    return part


def light_guide() -> cq.Workplane:
    # Keep the entire collector inside the keeper fingers so the shell can
    # slide into place from behind with the guide already attached.
    x, z = CHARGE_LIGHT_X, CHARGE_LIGHT_Z
    collector = block(x - 1.6, x + 0.6, CHARGER_END - 16, REAR_INSIDE, z - 1.6, z + 1.6)
    lens = cylinder_y(
        CHARGE_LIGHT_DIAMETER / 2 - 0.2, REAR_INSIDE, DEPTH / 2 - 0.1, x, z
    )
    return collector.union(lens)


def tie_bridge(length: float) -> cq.Workplane:
    # The roof bridges only the width of the strap, even on the long
    # battery runners. The entire floor stays solid under the strap.
    half = TIE_CHANNEL_WIDTH / 2
    end = length / 2
    bridge = block(
        -end, end, -half - BRIDGE_WALL, half + BRIDGE_WALL, BOTTOM_THICKNESS, BRIDGE_TOP
    )
    tunnel_top = BOTTOM_THICKNESS + TIE_CHANNEL_HEIGHT
    bridge = bridge.cut(
        block(-end - 1, end + 1, -half, half, BOTTOM_THICKNESS - 1, tunnel_top)
    )
    # The tie pulls the roof upwards, which loads the walls across their
    # layer lines. Fillets at the floor and under the roof spread that load
    # away from the sharp corners where a crack would otherwise start.
    outer = half + BRIDGE_WALL
    for side in (-1, 1):
        foot = block(
            -end,
            end,
            side * outer,
            side * (outer + BRIDGE_FOOT_FILLET),
            BOTTOM_THICKNESS,
            BOTTOM_THICKNESS + BRIDGE_FOOT_FILLET,
        ).cut(
            cylinder_x(
                BRIDGE_FOOT_FILLET,
                -end - 1,
                end + 1,
                side * (outer + BRIDGE_FOOT_FILLET),
                BOTTOM_THICKNESS + BRIDGE_FOOT_FILLET,
            )
        )
        corner = block(
            -end,
            end,
            side * (half - BRIDGE_ROOF_FILLET),
            side * half,
            tunnel_top - BRIDGE_ROOF_FILLET,
            tunnel_top,
        ).cut(
            cylinder_x(
                BRIDGE_ROOF_FILLET,
                -end - 1,
                end + 1,
                side * (half - BRIDGE_ROOF_FILLET),
                tunnel_top - BRIDGE_ROOF_FILLET,
            )
        )
        bridge = bridge.union(foot).union(corner)
    return bridge


def tie_mounts() -> cq.Compound:
    bridge = tie_bridge(6)
    mounts = [
        bridge.val().translate((x, y, 0)) for x in BOARD_COLUMNS for y in BOARD_ROWS
    ]
    # End lips locate the holder front to back without obstructing the
    # tunnel mouths. The two side stops prevent it sliding along its length.
    end = HOLDER_DEPTH / 2 + HOLDER_CLEARANCE
    runner = tie_bridge(2 * (end + BRIDGE_WALL))
    for side in (-1, 1):
        runner = runner.union(
            block(
                side * end,
                side * (end + BRIDGE_WALL),
                -3.5,
                3.5,
                BRIDGE_TOP,
                BRIDGE_TOP + 1.5,
            )
        )
    runner = runner.rotate((0, 0, 0), (0, 0, 1), 90)
    y = HOLDER_POCKET_FRONT + HOLDER_DEPTH / 2
    for side in (-1, 1):
        x = HOLDER_POCKET_CENTER_X + side * HOLDER_WIDTH / 4
        mounts.append(runner.val().translate((x, y, 0)))
        edge = HOLDER_POCKET_CENTER_X + side * (HOLDER_WIDTH / 2 + HOLDER_CLEARANCE)
        mounts.append(
            block(
                edge,
                edge + side * BRIDGE_WALL,
                y - 4,
                y + 4,
                BOTTOM_THICKNESS,
                BRIDGE_TOP + 1.5,
            ).val()
        )
    return cq.Compound.makeCompound(mounts)


def bottom_plate() -> cq.Workplane:
    body = vertical_rounded_box(WIDTH, DEPTH, 0.0, BOTTOM_THICKNESS, CORNER_RADIUS)
    body = body.union(tie_mounts())
    for x, y in BASE_MOUNTS:
        body = body.cut(plate_clearance(x, y, 0, BOTTOM_THICKNESS))
    return charger_rails(body)


def divider_mounts() -> tuple[float, float]:
    offset = DIVIDER_POST_OFFSET
    return ENCODER_XY[0] - offset, ENCODER_XY[0] + offset


def mask_slot() -> cq.Workplane:
    """An 8 mm curved pill, including the two semicircular ends."""
    half_width = 1.2
    # With a 2.5 mm gap to the knob, only about 0.8 mm of roof stayed outside
    # the slots, so the printer laid about two 0.4 mm lines there. The 2.1 mm
    # gap leaves about 1.2 mm, room for one more line.
    radius = DIAL_RADIUS + 2.1 + half_width
    angle = (4 - half_width) / radius
    cosine, sine = math.cos(angle), math.sin(angle)
    inner, outer = radius - half_width, radius + half_width
    tip = (radius * cosine - half_width * sine, radius * sine + half_width * cosine)
    return (
        cq.Workplane(origin=(0, 0, MASK_CEILING - 1))
        .moveTo(inner * cosine, -inner * sine)
        .threePointArc((inner, 0), (inner * cosine, inner * sine))
        .threePointArc(tip, (outer * cosine, outer * sine))
        .threePointArc((outer, 0), (outer * cosine, -outer * sine))
        .threePointArc((tip[0], -tip[1]), (inner * cosine, -inner * sine))
        .close()
        .extrude(3)
    )


def divider() -> cq.Workplane:
    # A lip under the encoder island takes the push load off the thin skin.
    inner = LED_CHANNEL_INNER_DIAMETER / 2
    outer = LED_MASTER_RING_DIAMETER / 2
    floor = MASK_FLOOR
    base = floor - 2
    part = cylinder_z(outer + 1.2, base, floor, 0, 0)
    part = part.union(cylinder_z(inner - 0.2, floor, SHELL_TOP, 0, 0))
    part = part.cut(cylinder_z(11, base - 1, SHELL_TOP + 1, 0, 0))
    # Keep the outer edge open so each diffuser can slide in before the
    # strip wraps around the ribs. The floor supports the strip from below.
    wall = cylinder_z(MASK_BORE + MASK_WALL, floor, MASK_TOP, 0, 0)
    # A print showed a sliver of light past the roof edge, so the roof alone
    # grew 0.1 mm in diameter. That print still fitted loosely, so it grew by
    # another 0.2 mm. The roof edge now presses 0.05 mm into the strip's
    # nominal inner face, which the flexible strip takes up. The ribs and
    # diffusers keep the original radius so they still slide in.
    roof = cylinder_z(MASK_RADIUS + 0.15, MASK_CEILING, MASK_TOP, 0, 0)
    mask = wall.union(roof).cut(cylinder_z(MASK_BORE, floor - 1, MASK_TOP + 1, 0, 0))
    half = MASK_WALL / 2
    rib = block(MASK_BORE + half, MASK_RADIUS, -half, half, floor, MASK_CEILING)
    rib = rib.intersect(cylinder_z(MASK_RADIUS, floor, MASK_CEILING, 0, 0))
    slot = mask_slot()
    pitch = 360 / LED_COUNT
    for index in range(LED_COUNT):
        mask = mask.union(rib.rotate((0, 0, 0), (0, 0, 1), pitch * index))
        mask = mask.cut(slot.rotate((0, 0, 0), (0, 0, 1), pitch * (index + 0.5)))
    part = part.union(mask)
    # The strip ends meet at the back. Leads leave through the backing plate.
    part = part.cut(block(-3, 3, outer - 3, outer + 2, base - 1, floor + 0.1))
    part = part.translate((*ENCODER_XY, 0))
    for x in divider_mounts():
        side = 1 if x > ENCODER_XY[0] else -1
        y = ENCODER_XY[1]
        part = part.union(block(x - side * 6, x + side * 3, y - 3, y + 3, base, floor))
        post_top = SHELL_TOP - DIVIDER_POST_TOP_GAP
        part = part.union(cylinder_z(DIVIDER_POST_RADIUS, floor, post_top, x, y))
        part = part.cut(cylinder_z(1.15, base - 1, SHELL_TOP + 1, x, y))
    return part


def diffuser() -> cq.Workplane:
    """One optional insert, loaded radially before the strip closes the chamber."""
    clearance = 0.25
    floor = MASK_FLOOR + clearance
    ceiling = MASK_CEILING - clearance
    outer = MASK_RADIUS - clearance
    inner = MASK_BORE + MASK_WALL + clearance
    sector = cylinder_z(outer, floor, ceiling, 0, 0).cut(
        cylinder_z(inner, floor - 1, ceiling + 1, 0, 0)
    )
    # Offset the sides parallel to the ribs for uniform sliding clearance.
    pitch = 360 / LED_COUNT
    offset = MASK_WALL / 2 + clearance
    for side in (-1, 1):
        trim = block(-30, 30, -side * offset, side * 30, floor - 1, ceiling + 1)
        sector = sector.cut(trim.rotate((0, 0, 0), (0, 0, 1), side * pitch / 2))
    # The outer corners pass the screw posts partway through insertion.
    # Limit the width to the clear corridor along the insertion axis.
    post_distance = DIVIDER_POST_OFFSET * math.sin(math.pi / LED_COUNT)
    half_width = post_distance - DIVIDER_POST_RADIUS - clearance
    sector = sector.intersect(
        block(0, outer + 1, -half_width, half_width, floor, ceiling)
    )
    # The package has not been measured. Allow for the strip's vertical play.
    centre = (MASK_FLOOR + MASK_TOP) / 2
    pocket = block(outer - 2.6, outer + 1, -3.5, 3.5, centre - 3.5, centre + 3.5)
    wedge = sector.cut(pocket)
    return wedge.rotate((0, 0, 0), (0, 0, 1), pitch / 2).translate((*ENCODER_XY, 0))


def dial() -> cq.Workplane:
    # Leave travel below the skirt and keep the nut clear of the D socket.
    drop = DIAL_SKIRT_EXTENSION
    part = (
        cq.Workplane(origin=(0, 0, -drop))
        .circle(DIAL_RADIUS)
        .extrude(DIAL_TOP_HEIGHT + drop)
        .edges(">Z")
        .chamfer(0.6)
    )
    points = [
        (15.2 * math.cos(i * math.pi / 20), 15.2 * math.sin(i * math.pi / 20))
        for i in range(40)
    ]
    part = part.cut(
        cq.Workplane(origin=(0, 0, -drop - 1))
        .pushPoints(points)
        .circle(0.9)
        .extrude(DIAL_TOP_HEIGHT + 2 + drop, combine=False)
    )
    socket = cylinder_z(3.1, 0, DIAL_SOCKET_DEPTH, 0, 0).intersect(
        block(-4, 4, -4, 1.6, 0, DIAL_SOCKET_DEPTH + 1)
    )
    part = part.cut(socket).cut(cylinder_z(7.5, -drop - 1, 3, 0, 0))
    # The model places the dial where the measured shaft would hold it.
    return part.translate((*ENCODER_XY, HEIGHT + DIAL_BASE_HEIGHT))


def keycap(direction: int) -> cq.Workplane:
    # Model normal to the key face before rotating the stem towards the switch.
    part = vertical_rounded_box(23, 23, 5, 12, 2).edges(">Z").chamfer(1)
    part = part.cut(vertical_rounded_box(20, 20, 4, 10, 1))
    part = part.union(cylinder_z(2.85, 5, 10, 0, 0))
    for width, depth in ((4.2, 1.35), (1.35, 4.2)):
        part = part.cut(block(-width / 2, width / 2, -depth / 2, depth / 2, 4, 9.5))
    for x in [-3] if direction == 0 else [-2.6, 2.6]:
        half = 2 * (direction or 1)
        symbol = (
            cq.Workplane(origin=(0, 0, 11.4))
            .polyline([(x - half, -3), (x - half, 3), (x + half, 0)])
            .close()
            .extrude(1)
        )
        part = part.cut(symbol)
    if direction == 0:
        for x in (0.5, 3.5):
            part = part.cut(block(x, x + 1.5, -3, 3, 11.4, 13))
    return part.rotate((0, 0, 0), (1, 0, 0), 90).translate(
        (BUTTON_X, FRONT_Y, BUTTON_Z[1 - direction])
    )


def puck() -> cq.Workplane:
    bottom = HEIGHT
    part = cylinder_z(PUCK_DIAMETER / 2, bottom, bottom + 3.6, *READER_XY)
    return (
        part.edges(">Z")
        .chamfer(0.5)
        .cut(cylinder_z(13, bottom - 1, bottom + 0.9, *READER_XY))
    )


def build() -> dict[str, cq.Workplane]:
    return {
        "U_shell": u_shell(),
        "front_panel": front_panel(),
        "top_plate": top_plate(),
        "reader_target": reader_target(),
        "reader_tab_front": reader_tab(READER_RETAINER_CENTRES[0]),
        "reader_tab_rear": reader_tab(READER_RETAINER_CENTRES[1]),
        "bottom_plate": bottom_plate(),
        "charger_keeper": charger_keeper(),
        "light_guide": light_guide(),
        "divider": divider(),
        "diffuser": diffuser(),
        "dial": dial(),
        "previous": keycap(-1),
        "play": keycap(0),
        "next": keycap(1),
        "puck": puck(),
    }


def expected_solids(name: str) -> int:
    return 1 + READER_MARK_COUNT if name == "reader_target" else 1


def validate_reader_cuts(part: cq.Workplane, name: str, cut_target: bool) -> None:
    # Isolate the insertion path from the unmeasured corner chamfers and
    # component heights. The actual populated board still needs a trial fit.
    left, right, front, rear = pn532_board_bounds()
    floor = PN532_POCKET_FLOOR
    board = block(left, right, front, rear, floor - PN532_THICKNESS, floor)
    board = board.edges("|Z").fillet(1.5)
    assert READER_RETAINER_REACH > PN532_POCKET_WIDTH - PN532_WIDTH
    for angle in (0, 3.5, 7):
        tilted = board.rotate((left, 0, floor), (left, 1, floor), angle)
        assert part.intersect(tilted).val().Volume() < 0.001, name
    for offset in (0.8, 1.6):
        entering = tilted.translate((offset, 0, 0))
        assert part.intersect(entering).val().Volume() < 0.001, name
    for y in READER_RETAINER_CENTRES:
        tab = reader_tab(y)
        assert tab.intersect(board).val().Volume() < 0.001, name
        assert part.intersect(tab).val().Volume() < 0.001, name
        # A small virtual push into the lid must engage the entire glue foot.
        push = 0.1
        contact = part.intersect(tab.translate((0, 0, push))).val().Volume()
        assert math.isclose(
            contact, READER_TAB_FOOT * READER_RETAINER_WIDTH * push, abs_tol=0.001
        ), f"{name} does not support the full reader tab foot"
        lifted = board.translate((0, 0, -0.7))
        assert tab.intersect(lifted).val().Volume() > 0, name
        lip = block(left, left + 1, y - 1, y + 1, SHELL_TOP, floor)
        assert part.intersect(lip).intersect(lifted).val().Volume() > 0, name

    def probe(x: float, y: float) -> tuple[float, float]:
        column = cylinder_z(0.2, PN532_POCKET_FLOOR, HEIGHT + 1.0, x, y)
        bounds = part.intersect(column).val().BoundingBox()
        return bounds.zmin - PN532_POCKET_FLOOR, bounds.zlen

    relief_remaining = TOP_THICKNESS - PN532_POCKET_HEIGHT - PN532_RELIEF_DEPTH
    if cut_target:
        relief_remaining -= READER_TARGET_DEPTH
    for label, (x0, x1, y0, y1) in zip(("SPI", "I2C"), pn532_reliefs()):
        depth, remaining = probe((x0 + x1) / 2, (y0 + y1) / 2)
        assert math.isclose(depth, PN532_RELIEF_DEPTH, abs_tol=0.01), (
            f"{name} {label} relief depth is {depth:.2f} mm"
        )
        assert math.isclose(remaining, relief_remaining, abs_tol=0.01), (
            f"{name} {label} relief leaves {remaining:.2f} mm"
        )
        assert remaining >= 1.5, f"{name} {label} relief leaves too little material"


def validate(parts: dict[str, cq.Workplane]) -> None:
    assert 0 < SOCKET_OVERHANG < PORT_WEB
    assert CHARGER_BOTTOM > BOTTOM_THICKNESS
    assert CHARGER_THICKNESS < CLAMP_HEIGHT - CHARGER_BOTTOM
    assert CHARGE_LIGHT_X + 0.6 < USB_C_CENTER_X + RAIL_OFFSET - 1.05
    # Check the measured board and a nominal rounded connector
    # envelope, independent of the omitted electronic components.
    x = USB_C_CENTER_X
    board = block(
        x - CHARGER_WIDTH / 2,
        x + CHARGER_WIDTH / 2,
        CHARGER_START,
        CHARGER_END,
        CHARGER_BOTTOM,
        CHARGER_TOP,
    )
    socket = (
        block(
            x - 4.5,
            x + 4.5,
            CHARGER_END - 7,
            CHARGER_END + SOCKET_OVERHANG,
            CHARGER_TOP,
            CHARGER_BOTTOM + CHARGER_HEIGHT,
        )
        .edges("|Y")
        .fillet(1.3)
    )
    for name in ("U_shell", "bottom_plate", "charger_keeper", "light_guide"):
        for envelope in (board, socket):
            assert parts[name].intersect(envelope).val().Volume() < 0.001, name
    for name, part in parts.items():
        shape = part.val()
        assert shape.isValid(), f"{name} is not a valid solid"
        assert len(shape.Solids()) == expected_solids(name), name
        assert shape.Volume() > 0.0, f"{name} has no volume"

    names = list(parts)
    for index, first in enumerate(names):
        for second in names[index + 1 :]:
            overlap = parts[first].intersect(parts[second]).val().Volume()
            assert overlap < 0.01, f"{first} and {second} overlap by {overlap:.3f} mm³"

    # A seated wedge can fit even when its outer corners catch a screw post
    # on the way in. Check each chamber before the strip and lid go on.
    for index in range(LED_COUNT):
        rotation = index * 360 / LED_COUNT
        angle = math.radians(rotation + 180 / LED_COUNT)
        wedge = parts["diffuser"].rotate((*ENCODER_XY, 0), (*ENCODER_XY, 1), rotation)
        for distance in range(15):
            step = (distance * math.cos(angle), distance * math.sin(angle), 0)
            overlap = parts["divider"].intersect(wedge.translate(step)).val().Volume()
            assert overlap < 0.001, f"diffuser catches in chamber {index + 1} at {distance} mm"

    reader_skin = TOP_THICKNESS - READER_TARGET_DEPTH - PN532_POCKET_HEIGHT
    assert reader_skin >= 2.5, "the reader pocket leaves too little top skin"
    assert PN532_THICKNESS < PN532_POCKET_HEIGHT
    assert PN532_WIDTH < PN532_POCKET_WIDTH
    assert PN532_DEPTH < PN532_POCKET_DEPTH
    validate_reader_cuts(parts["top_plate"], "top_plate", cut_target=True)
    px0, px1, py0, py1 = pn532_pocket_bounds()
    reliefs = pn532_reliefs()
    for x0, x1, y0, y1 in reliefs:
        assert px0 < x0 < x1 < px1 and py0 < y0 < y1 <= py1, (
            "a solder relief leaves the pocket floor"
        )
    spi_y = pn532_board_bounds()[3] - PN532_SPI_ROW_FROM_REAR_EDGE
    assert reliefs[0][2] < spi_y < reliefs[0][3], (
        "the SPI relief misses the estimated pin row"
    )
    assert SHELL_TOP < ENCODER_SEAT_Z < HEIGHT
    assert ENCODER_HOLE_DIAMETER < ENCODER_BODY_WIDTH
    assert ENCODER_BODY_WIDTH * math.sqrt(2) < ENCODER_PANEL_LAND_DIAMETER
    assert ENCODER_PANEL_LAND_DIAMETER / 2 + 2.0 < LED_CHANNEL_INNER_DIAMETER / 2, (
        "the encoder relief crowds the LED channel"
    )
    assert (
        FRONT_Y + FRONT_THICKNESS + SPEAKER_BOSS_HEIGHT + SPEAKER_RESERVE_DEPTH
        <= HOLDER_POCKET_FRONT
    ), "the holder pocket enters the speaker reserve"
    holder_floor = BRIDGE_TOP
    holder = block(
        HOLDER_POCKET_CENTER_X - HOLDER_WIDTH / 2,
        HOLDER_POCKET_CENTER_X + HOLDER_WIDTH / 2,
        HOLDER_POCKET_FRONT,
        HOLDER_POCKET_FRONT + HOLDER_DEPTH,
        holder_floor,
        holder_floor + HOLDER_HEIGHT,
    )
    # Check one possible controller placement without prescribing the breakout size.
    left, right = BOARD_COLUMNS[-2:]
    x = (left + right) / 2
    y = (BOARD_ROWS[-3] + BOARD_ROWS[-2]) / 2
    assert right - left < ESP32_WIDTH
    assert BOARD_ROWS[-2] - BOARD_ROWS[-3] < ESP32_LENGTH
    seat = BRIDGE_TOP
    controller = block(
        x - ESP32_WIDTH / 2,
        x + ESP32_WIDTH / 2,
        y - ESP32_LENGTH / 2,
        y + ESP32_LENGTH / 2,
        seat,
        seat + 15,
    )
    assert holder.intersect(controller).val().Volume() < 0.001
    for reserved in (holder, controller):
        # The holder and charger stop overlap in depth but sit side by side.
        for component in (board, socket):
            assert reserved.intersect(component).val().Volume() < 0.001
        for name in (
            "U_shell",
            "bottom_plate",
            "charger_keeper",
            "light_guide",
            "top_plate",
        ):
            assert parts[name].intersect(reserved).val().Volume() < 0.001, name
    assert FRONT_PANEL_WIDTH < 2 * FRONT_OPENING_HALF_WIDTH, "front panel is too wide"
    assert FRONT_PANEL_HEIGHT < SHELL_HEIGHT, "front panel is too tall"
    assert SPEAKER_FRAME_SIZE < FRONT_PANEL_WIDTH, "speaker frame overhangs the front"
    assert SPEAKER_FRAME_SIZE < SHELL_HEIGHT, "speaker frame is taller than the shell"

    half = SPEAKER_HOLE_SQUARE / 2
    boss_radius = SPEAKER_PILOT_BOSS_DIAMETER / 2
    for dx in (-half, half):
        for dz in (-half, half):
            radial = math.hypot(dx, dz)
            assert radial - boss_radius >= SPEAKER_SOFT_RADIUS, (
                "a speaker pilot boss enters the 77 mm moving area"
            )

    frame_half = SPEAKER_FRAME_SIZE / 2
    frame_bottom = GRILLE_XZ[1] - frame_half
    frame_top = GRILLE_XZ[1] + frame_half
    frame_edge = abs(GRILLE_XZ[0]) + frame_half
    assert FRONT_LOWER_TOP < frame_bottom
    assert FRONT_RAMP_TIP - (frame_edge - FRONT_TAB_INNER_X) > frame_top
    assert BASE_POST_TOP < frame_bottom and LID_TAB_BOTTOM > frame_top
    assert (
        GRILLE_XZ[0] - GRILLE_HOLE_FIELD_RADIUS > -FRONT_PANEL_WIDTH / 2
        and GRILLE_XZ[0] + GRILLE_HOLE_FIELD_RADIUS < FRONT_PANEL_WIDTH / 2
    ), "the grille field overhangs the front panel"
    assert (
        GRILLE_XZ[0] - frame_half > -FRONT_PANEL_WIDTH / 2
        and GRILLE_XZ[0] + frame_half < FRONT_PANEL_WIDTH / 2
    ), "the speaker frame overhangs the front panel"
    assert (
        GRILLE_XZ[1] - frame_half > FRONT_PANEL_BOTTOM
        and GRILLE_XZ[1] + frame_half < FRONT_PANEL_TOP
    ), "the speaker frame overhangs the front panel"
    assert (
        SPEAKER_PILOT_DIAMETER
        < SPEAKER_FRAME_HOLE_DIAMETER
        < SPEAKER_PILOT_BOSS_DIAMETER
    )
    assert SPEAKER_PILOT_DEPTH <= SPEAKER_BOSS_HEIGHT + FRONT_THICKNESS - 1.0, (
        "the speaker pilot is too deep for the panel and boss"
    )
    lower, upper = FRONT_SCREW_Z
    radius = INSERT_HOLE_DIAMETER / 2
    assert SHELL_BOTTOM + radius < lower < FRONT_LOWER_TOP - radius
    ramp_at_insert = FRONT_RAMP_TIP - (FRONT_SCREW_X - FRONT_TAB_INNER_X)
    assert (upper - ramp_at_insert) / math.sqrt(2) > radius + 1
    assert upper + radius < SHELL_TOP
    for z in FRONT_SCREW_Z:
        assert (
            FRONT_PANEL_BOTTOM + SCREW_HEAD_DIAMETER / 2
            <= z
            <= FRONT_PANEL_TOP - SCREW_HEAD_DIAMETER / 2
        ), "a front screw head crosses the front panel edge"
    assert FRONT_TAB_INNER_X + SCREW_HEAD_DIAMETER / 2 < FRONT_SCREW_X, (
        "a front screw head misses its return"
    )
    assert FRONT_SCREW_X + SCREW_HEAD_DIAMETER / 2 < FRONT_PANEL_WIDTH / 2, (
        "a front screw head crosses the front panel edge"
    )
    assert FRONT_TAB_INNER_X + INSERT_HOLE_DIAMETER / 2 < FRONT_SCREW_X, (
        "a front screw insert breaks the return edge"
    )
    assert FRONT_SCREW_X + INSERT_HOLE_DIAMETER / 2 < WIDTH / 2 - WALL, (
        "a front screw insert breaks the return edge"
    )
    assert LID_POST_BOTTOM + PLATE_PILOT_DEPTH <= HEIGHT - 2
    for thickness in (BOTTOM_THICKNESS, LID_POST_BOTTOM - LID_TAB_BOTTOM):
        assert 0 < PLATE_SCREW_LENGTH - thickness <= PLATE_PILOT_DEPTH - 1
    # With the base off, the whole shaft must clear the lower posts, not
    # just the screw tip at the tab. Allow an 8 mm diameter driver.
    for x, y in LID_MOUNTS:
        driver = cylinder_z(4, 0, DRIVER_SHOULDER, x, y).union(
            cylinder_z(3, DRIVER_SHOULDER, LID_TAB_BOTTOM, x, y)
        )
        assert parts["U_shell"].intersect(driver).val().Volume() < 0.001, (x, y)
    for dx in (-half, half):
        for dz in (-half, half):
            px = GRILLE_XZ[0] + dx
            pz = GRILLE_XZ[1] + dz
            assert (
                abs(px) + boss_radius < FRONT_PANEL_WIDTH / 2
                and FRONT_PANEL_BOTTOM + boss_radius
                < pz
                < FRONT_PANEL_TOP - boss_radius
            ), "a speaker pilot boss overhangs the front panel"
    for x, y in BASE_MOUNTS:
        assert abs(x) + SCREW_HEAD_DIAMETER / 2 < WIDTH / 2
        assert abs(y) + SCREW_HEAD_DIAMETER / 2 < DEPTH / 2 - CORNER_RADIUS
    for dx in (-half, half):
        for dz in (-half, half):
            px = GRILLE_XZ[0] + dx
            pz = GRILLE_XZ[1] + dz
            for sx in (FRONT_SCREW_X, -FRONT_SCREW_X):
                for sz in FRONT_SCREW_Z:
                    assert (
                        math.hypot(px - sx, pz - sz)
                        > (SCREW_HEAD_DIAMETER + SPEAKER_PILOT_BOSS_DIAMETER) / 2
                    ), "a speaker pilot boss and a front screw collide"
    assert LED_STRIP_WIDTH > TOP_THICKNESS - LED_FACE_THICKNESS, (
        "the strip should stand proud of the top plate for the divider"
    )
    for x in (FRONT_SCREW_X, -FRONT_SCREW_X):
        for z in FRONT_SCREW_Z:
            assert (
                math.hypot(x - GRILLE_XZ[0], z - GRILLE_XZ[1]) - SCREW_HOLE_DIAMETER / 2
                > SPEAKER_SOFT_RADIUS
            ), "a front screw enters the 77 mm moving area"

    for name in ("previous", "play", "next"):
        pressed = parts[name].translate((0, 4, 0))
        assert pressed.val().BoundingBox().ymax < FRONT_Y, name
    dial_gap = parts["dial"].val().BoundingBox().zmin - HEIGHT
    assert abs(dial_gap - DIAL_GAP) < 0.01, dial_gap
    assert DIAL_GAP > DIAL_CLICK_TRAVEL, "the skirt lands before the switch clicks"


def validate_reader_test(part: cq.Workplane) -> None:
    shape = part.val()
    assert shape.isValid(), "the reader test piece is not a valid solid"
    assert len(shape.Solids()) == 1, "the reader test piece has extra solids"
    bounds = shape.BoundingBox()
    assert math.isclose(
        bounds.xlen, PN532_POCKET_WIDTH + 2 * READER_TEST_MARGIN, abs_tol=0.01
    )
    assert math.isclose(
        bounds.ylen, PN532_POCKET_DEPTH + 2 * READER_TEST_MARGIN, abs_tol=0.01
    )
    assert math.isclose(bounds.zmin, SHELL_TOP, abs_tol=0.01)
    assert math.isclose(bounds.zlen, TOP_THICKNESS, abs_tol=0.01)
    probe = block(
        READER_XY[0] - 1.0,
        READER_XY[0] + 1.0,
        READER_XY[1] - 1.0,
        READER_XY[1] + 1.0,
        HEIGHT - READER_TARGET_DEPTH,
        HEIGHT,
    )
    assert math.isclose(
        part.intersect(probe).val().Volume(), probe.val().Volume(), rel_tol=0.001
    ), "the reader test piece does not fill the target"
    validate_reader_cuts(part, "reader_test", cut_target=False)


def export(parts: dict[str, cq.Workplane], test_piece: cq.Workplane) -> None:
    directory = Path(__file__).parent / "upright"
    directory.mkdir(exist_ok=True)
    assembly = cq.Assembly(name="Raconteur")
    scene = trimesh.Scene()
    graphite = (41, 41, 41)
    orange = (255, 92, 0)
    colors = {
        "reader_target": graphite,
        "divider": graphite,
        "diffuser": (204, 227, 233),
        "bottom_plate": graphite,
        "previous": graphite,
        "next": graphite,
        "play": orange,
        "dial": orange,
        "puck": (244, 241, 232),
    }
    # Recessed lettering lets the panel lie flat with the speaker bosses up.
    rotations = {
        "front_panel": 90,
        "charger_keeper": 180,
        "previous": 90,
        "play": 90,
        "next": 90,
        "top_plate": 180,
        "reader_target": 180,
        "puck": 180,
        "dial": 180,
    }
    # The two planar grille faces (about 730 holes each) take 45.8 s at 0.14 rad;
    # 0.5 rad cuts front_panel to about 7 s with +0.08% volume error. Other parts
    # stay at 0.14 rad because they mesh in about 1 s.
    angular_tolerances = {
        "front_panel": 0.5,
    }
    for name, part in parts.items():
        shape = part.val()
        color = colors.get(name, (223, 221, 213))
        assembly.add(
            shape, name=name, color=cq.Color(*(channel / 255 for channel in color))
        )
        vertices, faces = shape.tessellate(0.01, angular_tolerances.get(name, 0.14))
        mesh = trimesh.Trimesh(
            [point.toTuple() for point in vertices], faces, validate=True
        )
        assert mesh.is_volume and mesh.body_count == expected_solids(name), name
        assert math.isclose(mesh.volume, shape.Volume(), rel_tol=0.005), name
        # glTF uses metres with Y up. Keep the assembled origin for every part.
        preview = mesh.copy()
        preview.apply_transform(
            trimesh.transformations.rotation_matrix(-math.pi / 2, [1, 0, 0])
        )
        preview.apply_scale(0.001)
        preview.unmerge_vertices()
        preview.visual.face_colors = (*color, 255)
        scene.add_geometry(preview, geom_name=name, node_name=name)
        angle = math.radians(rotations.get(name, 0))
        mesh.apply_transform(trimesh.transformations.rotation_matrix(angle, [1, 0, 0]))
        # Both colours share the lid origin. Centring the graphite separately
        # would move it away from the reader pocket.
        if name in ("top_plate", "reader_target"):
            mesh.apply_translation([0, 0, HEIGHT])
        else:
            mesh.apply_translation(
                [-mesh.bounds[:, 0].mean(), -mesh.bounds[:, 1].mean(), -mesh.bounds[0, 2]]
            )
        path = directory / f"{name}.stl"
        mesh.export(path)
        printed = trimesh.load_mesh(path)
        assert printed.is_volume and printed.body_count == expected_solids(name), name
        assert abs(printed.bounds[0, 2]) < 0.001, name
        if name in ("top_plate", "reader_target"):
            # A slicer needs the offset between colours even when each mesh
            # passes the volume and bed contact checks on its own.
            x, y = READER_XY if name == "reader_target" else (0, 0)
            assert abs(printed.bounds[:, 0].mean() - x) < 0.001, name
            assert abs(printed.bounds[:, 1].mean() + y) < 0.001, name
    test_shape = test_piece.val()
    vertices, faces = test_shape.tessellate(0.01, 0.14)
    test_mesh = trimesh.Trimesh(
        [point.toTuple() for point in vertices], faces, validate=True
    )
    assert test_mesh.is_volume and test_mesh.body_count == 1, "reader_test"
    assert math.isclose(test_mesh.volume, test_shape.Volume(), rel_tol=0.005)
    test_mesh.apply_transform(
        trimesh.transformations.rotation_matrix(math.pi, [1, 0, 0])
    )
    test_mesh.apply_translation(
        [
            -test_mesh.bounds[:, 0].mean(),
            -test_mesh.bounds[:, 1].mean(),
            -test_mesh.bounds[0, 2],
        ]
    )
    test_path = directory / "reader_test.stl"
    test_mesh.export(test_path)
    printed_test = trimesh.load_mesh(test_path)
    assert printed_test.is_volume and printed_test.body_count == 1
    assert abs(printed_test.bounds[0, 2]) < 0.001
    test_extents = printed_test.bounds[1] - printed_test.bounds[0]
    assert math.isclose(
        test_extents[0], PN532_POCKET_WIDTH + 2 * READER_TEST_MARGIN, abs_tol=0.01
    )
    assert math.isclose(
        test_extents[1], PN532_POCKET_DEPTH + 2 * READER_TEST_MARGIN, abs_tol=0.01
    )
    assert math.isclose(test_extents[2], TOP_THICKNESS, abs_tol=0.01)
    assembly.export(str(directory / "Raconteur.step"))
    preview_path = directory / "Raconteur.glb"
    scene.export(preview_path)
    loaded = trimesh.load_scene(preview_path)
    assert set(loaded.geometry) == set(parts)
    assert math.isclose(loaded.extents[0] * 1000, WIDTH, abs_tol=0.01)


def main() -> None:
    parts = build()
    validate(parts)
    test_piece = reader_test()
    validate_reader_test(test_piece)
    for name, part in parts.items():
        bounds = part.val().BoundingBox()
        print(
            f"{name}: volume {part.val().Volume():.0f} mm³, "
            f"bounds {bounds.xlen:.1f} x {bounds.ylen:.1f} x {bounds.zlen:.1f} mm",
            flush=True,
        )
    bounds = test_piece.val().BoundingBox()
    print(
        f"reader_test: volume {test_piece.val().Volume():.0f} mm³, "
        f"bounds {bounds.xlen:.1f} x {bounds.ylen:.1f} x {bounds.zlen:.1f} mm",
        flush=True,
    )
    export(parts, test_piece)
    print(f"{len(parts)} valid parts, no unintended overlaps. Exports in upright/.")


if __name__ == "__main__":
    main()
