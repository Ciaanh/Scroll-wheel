#!/usr/bin/env python3
"""Parametric wide scroll wheel, derived from THQWGD001C by Taro Hayashi (CC BY 4.0).

Reads the original STEP files of this repository and writes the modified parts
and the matching KiCad footprints. All dimensions are in millimetres.

    python scroll_wheel.py --all                        # published variants
    python scroll_wheel.py --width 10 --diameter 18     # one custom variant

Frame of the original files: the axle runs along Y, the encoder is on the +Y side,
Z = 0 is the top of the PCB.
"""
import argparse
import math
import re
import sys
from pathlib import Path

import cadquery as cq

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "step" / "THQWGD001C"
FOOTPRINTS = ROOT / "KiCad" / "footprints"
MODELS = ROOT / "KiCad" / "3dmodels"

ORIGINAL_RIM = 6.0    # rim width of the original wheel
AXLE_Z = 10.98        # axle height above the PCB (11 mm encoder)
HUB_END = 3.47        # encoder side of the wheel hub
RIM_GAP = 0.5         # rim to encoder cover
ORING_SECTION = 1.5
ORING_PROUD = 0.4     # how far the O-rings stand out of the rim
WIDTHS = (6, 8, 10, 12)
DIAMETER = 16

V = cq.Vector


def load(name):
    return cq.importers.importStep(str(SRC / f"THQWGD001C_{name}.stp")).val()


def move(shape, x=0, y=0, z=0):
    return shape.moved(cq.Location(V(x, y, z)))


def section(shape, y):
    return cq.Face.makePlane(80, 80, (0, y, 11), (0, 1, 0)).intersect(shape).Faces()


def stretch(shape, y, extra):
    """Cut the shape at y and insert `extra` mm of its own section."""
    if extra <= 0:
        return shape
    upper = shape.intersect(cq.Solid.makeBox(80, 80, 80, V(-40, y, -20)))
    lower = shape.intersect(cq.Solid.makeBox(80, 80, 80, V(-40, y - 80, -20)))
    middle = [cq.Solid.extrudeLinear(f.outerWire(), f.innerWires(), V(0, -extra, 0)) for f in section(shape, y)]
    return upper.fuse(move(lower, y=-extra), *middle, tol=1e-3).clean()


def slim(shape, radius, half_width, y0, y1):
    """Thin a housing above the axle, so that a smaller wheel still stands out."""
    from shapely.geometry import Point, box
    from shapely.ops import unary_union

    outline = unary_union([Point(0, AXLE_Z).buffer(radius, quad_segs=24), box(-half_width, -6, half_width, 7.5)])
    points = list(outline.convex_hull.exterior.coords)[:-1]
    keep = cq.Workplane("XZ", origin=(0, y1, 0)).polyline(points).close().extrude(y1 - y0).val()
    return shape.intersect(keep)


def housings():
    return {
        "base": slim(load("base"), 5.7, 7.1, -10, 0),
        "cover": slim(load("cover"), 6.0, 7.6, 2, 10),
        "spacer": load("spacer"),
    }


def oring_count(width):
    return int((width - 1) // 2.5)


def wheel(width, diameter, oring):
    hub = width + RIM_GAP
    y1, y0 = HUB_END, HUB_END - hub
    rim_y1 = y1 - RIM_GAP
    r = diameter / 2 - (ORING_PROUD if oring else 0)

    def plane(y):
        return cq.Workplane("XZ", origin=(0, y, AXLE_Z))

    body = plane(rim_y1).circle(r).extrude(width).edges("%CIRCLE").fillet(1.0)
    recess = min(2.6, width / 2 - 1)
    for y in (rim_y1, y0 + recess):
        body = body.cut(plane(y).circle(r - 2.6).extrude(recess))
    body = body.union(plane(y1).circle(3.4).extrude(hub))
    # Same keyed bore as the original wheel, turned to face the three ribs of the axle.
    source = load("wheel_curve")
    wires = [w for f in section(source, 0) for w in f.innerWires()]
    bore = min((w for w in wires if abs(w.Center().x) < 1 and abs(w.Center().z - AXLE_Z) < 1),
               key=lambda w: w.BoundingBox().xlen)
    bore = bore.rotate(V(0, 0, AXLE_Z), V(0, 1, AXLE_Z), 90)
    body = body.cut(cq.Workplane("XY").add(cq.Solid.extrudeLinear(move(bore, y=y1 + 1), [], V(0, -hub - 2, 0))))

    middle = (y0 + rim_y1) / 2
    if oring:
        n = oring_count(width)
        ring = (diameter - ORING_SECTION) / 2
        for i in range(n):
            y = middle + (i - (n - 1) / 2) * 2.5
            body = body.cut(cq.Workplane("XY").add(
                cq.Solid.makeTorus(ring, ORING_SECTION / 2 + 0.03, V(0, y, AXLE_Z), V(0, 1, 0))))
    else:
        n = 60
        for i in range(n):
            a = 2 * math.pi * i / n
            p = V((r + 0.02) * math.cos(a), y0 + 1, AXLE_Z + (r + 0.02) * math.sin(a))
            body = body.cut(cq.Workplane("XY").add(cq.Solid.makeCylinder(0.22, width - 2, p, V(0, 1, 0))))
    return body.val()


def check(parts, extra):
    """Fail on broken solids or on parts that collide."""
    errors = [f"{n}: not one valid solid" for n, s in parts.items() if len(s.Solids()) != 1 or not s.isValid()]
    placed = {n: move(s, y=-extra) if n in ("base", "spacer") else s for n, s in parts.items()}
    for w in ("wheel_oring", "wheel_ribbed"):
        for other, limit in (("base", 0.001), ("cover", 0.001), ("spacer", 0.1), ("axle", 0.15)):
            volume = placed[w].intersect(placed[other]).Volume()
            if volume > limit:
                errors.append(f"{w} / {other}: {volume:.3f} mm3 in common")
        for other in ("base", "cover"):
            if placed[w].distance(placed[other]) < 0.4:
                errors.append(f"{w} / {other}: less than 0.4 mm apart")
    return errors


def export(shape, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    work = cq.Workplane(obj=shape)
    cq.exporters.export(work, str(path.with_suffix(".step")))
    cq.exporters.export(work, str(path.with_suffix(".stl")), tolerance=0.03, angularTolerance=0.2)


def assembly(parts, extra, pins, path):
    """Assembly in the footprint frame: encoder on -X, switch on +X."""
    original = cq.importers.importStep(str(MODELS / "THQWGD001.3dshapes" / f"THQWGD001C [4pin] {pins}.stp")).val().Solids()

    def size(s):
        b = s.BoundingBox()
        return b.xlen, b.ylen, b.zlen

    def pick(target):
        return min(original, key=lambda s: sum(abs(a - b) for a, b in zip(size(s), target)))

    asm = cq.Assembly()
    asm.add(pick((4.99, 11.45, 18.96)), name="encoder")
    asm.add(move(pick((7.8, 6.0, 10.5)), x=extra), name="switch")
    for name in ("axle", "wheel_oring", "base", "cover", "spacer"):
        s = move(parts[name], y=-extra) if name in ("base", "spacer") else parts[name]
        # On the PCB the cover sits 0.39 mm and the base 0.17 mm further out than in the STEP frame.
        offset = {"cover": -0.39, "base": 0.17}.get(name, 0)
        asm.add(move(s.rotate(V(0, 0, 0), V(0, 0, 1), 90), x=offset), name=name)
    path.parent.mkdir(parents=True, exist_ok=True)
    asm.export(str(path))


def footprint(width, pins, extra, model):
    """Shift the switch side of the original footprint; the encoder side does not move."""
    name = f"ScrollWheel_W{width:g}_4pin_{pins[1:]}"
    text = (FOOTPRINTS / "THQWGD001.pretty" / f"THQWGD001C [4pin] {pins}.kicad_mod").read_text()

    def shift(m):
        x = float(m[2])
        return f"({m[1]} {x + extra if x > 2.9 else x:.6g} {m[3]}"

    text = re.sub(r"\((start|mid|end|center|at|xy) (-?[\d.]+) (-?[\d.]+)", shift, text)
    # Hidden text fields are not geometry: put them back on the module.
    text = re.sub(r'(\(property "(?:Datasheet|Description|Footprint)"[^\n]*\n\s*)\(at [^)]*\)', r"\1(at 0 0 0)", text)
    text = re.sub(r'\(footprint "[^"]*"', f'(footprint "{name}"', text, count=1)
    text = re.sub(r'(\(property "Value" )"[^"]*"', rf'\1"{name}"', text, count=1)
    text = re.sub(r'\(model "[^"]*"', f'(model "${{SCROLL_WHEEL_DIR}}/{model}"', text)
    out = FOOTPRINTS / "ScrollWheel.pretty" / f"{name}.kicad_mod"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text)


def build(width, diameter, out, kicad):
    extra = width - ORIGINAL_RIM
    parts = housings()
    parts["axle"] = stretch(load("shaft"), -1.0, extra)
    parts["wheel_oring"] = wheel(width, diameter, True)
    parts["wheel_ribbed"] = wheel(width, diameter, False)
    errors = check(parts, extra)
    tag = f"W{width:g}_D{diameter:g}"
    for name, shape in parts.items():
        common = name in ("base", "cover", "spacer")
        export(shape, out / ("common" if common else tag) / name)
    if kicad and extra:    # a 6 mm rim uses the original footprint
        for pins in ("#1", "#2"):
            model = f"KiCad/3dmodels/ScrollWheel.3dshapes/ScrollWheel_W{width:g}_4pin_{pins[1:]}.step"
            assembly(parts, extra, pins, ROOT / model)
            footprint(width, pins, extra, model)
    print(f"{tag}: {oring_count(width)} O-rings {diameter - 3:g} x {ORING_SECTION:g}, "
          f"switch side moved by {extra:g}", *(f"\n  ERROR {e}" for e in errors), flush=True)
    return not errors


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--width", type=float, default=12, help="rim width, 6 to 20 (default 12)")
    p.add_argument("--diameter", type=float, default=DIAMETER, help="16 to 20 (default 16)")
    p.add_argument("--all", action="store_true", help="build the published variants and the KiCad files")
    p.add_argument("--kicad", action="store_true", help="also write the KiCad files of a custom variant")
    p.add_argument("--out", type=Path, default=ROOT / "step" / "ScrollWheel")
    a = p.parse_args()
    if not 6 <= a.width <= 20 or not 16 <= a.diameter <= 20:
        p.error("width must be 6 to 20 and diameter 16 to 20")
    widths = WIDTHS if a.all else (a.width,)
    ok = [build(w, DIAMETER if a.all else a.diameter, a.out, a.all or a.kicad) for w in widths]
    sys.exit(not all(ok))


if __name__ == "__main__":
    main()
