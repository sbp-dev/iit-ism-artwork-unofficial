"""Build working copies of the centenary jacket's artwork groups."""

import argparse
from copy import deepcopy
import re
import xml.etree.ElementTree as ET
from pathlib import Path


SVG = "http://www.w3.org/2000/svg"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", "http://www.w3.org/1999/xlink")
DESIGN = Path(__file__).absolute().parent.parent
PROJECT = DESIGN.parents[2]
WORKING = PROJECT / "tmp" / "centenary-varsity"
ELEMENTS = PROJECT / "artwork" / "elements"
VARIANTS = {
    "black": "black_white-gold",
    "navy": "navyblue_white-gold",
}
WHITE = "#ffffff"
GOLD = "#c6a052"
DARK = "#191919"
SOURCES = {
    "crest": "institute-crest.svg",
    "name": "institute-name.svg",
    "iit": "varsity-iit.svg",
    "dhanbad": "ism-dhanbad.svg",
    "date": "estd-1926.svg",
    "laurels": "laurels-compact-badge.svg",
    "upper_arc": "centenary-1926-arc-compact-badge.svg",
    "lower_arc": "celebrations-2026-arc-compact-badge.svg",
    "tagline": "a-century-of-legacy.svg",
}


def svg_tag(name):
    return f"{{{SVG}}}{name}"


def load_source(key):
    with (ELEMENTS / SOURCES[key]).open("rb") as file:
        return ET.parse(file).getroot()


def find_id(root, name):
    return next(node for node in root.iter() if node.get("id") == name)


def document(title, width, height, viewbox, description=None):
    root = ET.Element(svg_tag("svg"), {
        "width": width, "height": height, "viewBox": viewbox,
        "role": "img", "aria-labelledby": "title",
    })
    ET.SubElement(root, svg_tag("title"), {"id": "title"}).text = title
    if description:
        root.set("aria-labelledby", "title description")
        ET.SubElement(root, svg_tag("desc"), {"id": "description"}).text = description
    return root


def place(parent, artwork, transform, **attributes):
    group = ET.SubElement(parent, svg_tag("g"), {"transform": transform, **attributes})
    group.append(deepcopy(artwork))


def box(root):
    return tuple(float(value) for value in root.get("viewBox").split())


def upper_back(assets):
    root = document(
        "IIT (ISM) Dhanbad upper back", "280mm", "57.077mm", "0 9 780 159",
        "Layout C with a taller institute name and heavier founding-year lettering.",
    )
    iit = assets["iit"]
    dhanbad = assets["dhanbad"]
    iit_letters = deepcopy(find_id(iit, "varsity-iit"))
    iit_letters.set("fill", WHITE)
    for node in iit_letters.iter():
        if node.get("stroke") == "#000000":
            node.set("stroke", GOLD)
    place(root, iit_letters, f"translate(0 9) scale({250 / box(iit)[2]})")
    _, _, width, height = box(dhanbad)
    dhanbad_letters = deepcopy(find_id(dhanbad, "ism-dhanbad"))
    dhanbad_letters.set("fill", WHITE)
    place(root, dhanbad_letters,
          f"translate(300 9) scale({480 / width} {68 / height})")

    panel = deepcopy(find_id(assets["date"], "founding-year-panel"))
    panel.set("fill", GOLD)
    ET.SubElement(root, svg_tag("path"), {
        "id": "gold-rule", "d": "M300 91 H780",
        "stroke": panel.get("fill"), "stroke-width": "2.7",
    })
    panel.attrib.update({"id": "gold-panel", "x": "300", "y": "105", "width": "480", "height": "62"})
    root.append(panel)

    lettering = deepcopy(find_id(assets["date"], "founding-year-lettering"))
    lettering.set("fill", DARK)
    tracking = 8
    scale = 38 / 64
    for index, glyph in enumerate(lettering):
        position = glyph.get("transform", "translate(0 0)")
        x = float(re.fullmatch(r"translate\(([\d.]+) 0\)", position)[1])
        glyph.set("transform", f"translate({x + index * tracking:g} 0)")
    # The width is measured from the source lettering, excluding the panel.
    approved_ink_width = (394 + tracking * (len(lettering) - 1)) * scale
    x = 540 - approved_ink_width / 2 - scale
    lettering.attrib.update({
        "transform": f"translate({x} 117) scale({scale})",
        "stroke": lettering.get("fill"), "stroke-width": "2.5", "stroke-linejoin": "round",
    })
    root.append(lettering)
    return root


def centenary_badge(assets):
    laurels = assets["laurels"]
    upper, lower = assets["upper_arc"], assets["lower_arc"]
    canvas = laurels.get("viewBox")
    if any(arc.get("viewBox") != canvas for arc in (upper, lower)):
        raise ValueError("The compact date arcs and laurels must share a viewBox.")
    root = document("IIT (ISM) Dhanbad centenary badge", laurels.get("width"), laurels.get("height"), canvas)
    defs = ET.SubElement(root, svg_tag("defs"))
    for arc in (upper, lower):
        defs.extend(deepcopy(list(arc.find(svg_tag("defs")))))
    for arc in (upper, lower):
        inscription = deepcopy(arc.find(svg_tag("g")))
        inscription.set("fill", WHITE)
        root.append(inscription)

    crest = deepcopy(find_id(assets["crest"], "institute-crest"))
    del crest.attrib["id"]
    crest.set("fill", WHITE)
    place(root, crest, "translate(310 272) scale(0.7) translate(-224 -205)", id="institute-crest")
    for name in ("laurel-left", "laurel-right"):
        branch = deepcopy(find_id(laurels, name))
        for node in branch.iter():
            for attribute in ("fill", "stroke"):
                if node.get(attribute) == "#000000":
                    node.set(attribute, GOLD)
        root.append(branch)
    return root


def front_chest(assets):
    crest, name = assets["crest"], assets["name"]
    _, _, crest_width, crest_height = box(crest)
    _, _, name_width, name_height = box(name)
    source_gap = 60
    name_offset_y = 54
    scale = 90 / (crest_width + source_gap + name_width)
    crest_placement = (0, 0, crest_width * scale)
    name_placement = ((crest_width + source_gap) * scale, name_offset_y * scale, name_width * scale)
    height = max(crest_height, name_offset_y + name_height) * scale
    root = document("IIT (ISM) Dhanbad front chest", "90mm", f"{height:.6f}mm", f"0 0 90 {height:.6f}",
                    "Antique-gold crest beside the white institute wordmark in the source lockup proportions.")
    for source, element_id, placement, fill in (
        (crest, "institute-crest", crest_placement, GOLD),
        (name, "institute-name", name_placement, WHITE),
    ):
        x, y, width = placement
        min_x, min_y, source_width, _ = box(source)
        art = deepcopy(find_id(source, element_id))
        art.set("fill", fill)
        place(root, art, f"translate({x} {y}) scale({width / source_width}) translate({-min_x} {-min_y})")
    return root


def back_bottom_line(assets):
    tagline = assets["tagline"]
    _, _, width, height = box(tagline)
    # Match the selected proof: 230 units for the tagline against a 318-unit badge.
    scale = 195 / 318
    root = document("A Century of Legacy", f"{width * scale:.6f}mm", f"{height * scale:.6f}mm",
                    tagline.get("viewBox"), "Stacked centenary tagline with Georgia Italic and Georgia Bold.")
    lettering = deepcopy(find_id(tagline, "centenary-tagline"))
    lettering.set("fill", WHITE)
    root.append(lettering)
    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", choices=VARIANTS, help="Compare with a colourway's saved working artwork.")
    options = parser.parse_args()
    output = (DESIGN / VARIANTS[options.check] / "working"
              if options.check else WORKING / "artwork_groups")
    assets = {key: load_source(key) for key in SOURCES}
    builds = {
        "front-chest.svg": front_chest,
        "upper-back.svg": upper_back,
        "centenary-badge.svg": centenary_badge,
        "back-bottom-line.svg": back_bottom_line,
    }
    stale = []
    for filename, build in builds.items():
        path = output / filename
        content = ET.tostring(build(assets), encoding="utf-8") + b"\n"
        if options.check:
            if not path.is_file() or path.read_bytes() != content:
                stale.append(filename)
        elif not path.is_file() or path.read_bytes() != content:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content)
    if stale:
        parser.exit(1, "Out of date: " + ", ".join(stale) + "\n")
    print(f"{'Verified' if options.check else 'Built'} {len(builds)} artwork groups in {output}.")


if __name__ == "__main__":
    main()
