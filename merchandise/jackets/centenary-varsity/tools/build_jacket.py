"""Assemble working jacket panels or preview a saved design."""

import argparse
from copy import deepcopy
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from build_artwork_groups import DESIGN, SVG, VARIANTS, WORKING, svg_tag


LOCAL_PAINT_REFERENCE = re.compile(r"url\((['\"]?)#([^)'\"]+)\1\)")


def load_svg(path):
    return ET.parse(path).getroot()


def size_at_width(art, width):
    _, _, source_width, source_height = map(float, art.get("viewBox").split())
    return width, width * source_height / source_width


def canvas(title, width, height, unit=""):
    root = ET.Element(svg_tag("svg"), {
        "width": f"{width:g}{unit}", "height": f"{height:g}{unit}",
        "viewBox": f"0 0 {width:g} {height:g}", "role": "img", "aria-label": title,
    })
    ET.SubElement(root, svg_tag("title")).text = title
    return root


def embed(parent, source, x, y, width, height, prefix=""):
    art = ET.SubElement(parent, svg_tag("svg"), {
        "x": f"{x:g}", "y": f"{y:g}", "width": f"{width:g}", "height": f"{height:g}",
        "viewBox": source.get("viewBox"),
    })
    art.extend(deepcopy(child) for child in source if child.tag not in
               (svg_tag("title"), svg_tag("desc")))
    if prefix:
        for node in art.iter():
            if node.get("id"):
                node.set("id", prefix + node.get("id"))
            for attribute, value in node.attrib.copy().items():
                if attribute.rsplit("}", 1)[-1] == "href" and value.startswith("#"):
                    node.set(attribute, "#" + prefix + value[1:])
                elif "url(" in value:
                    node.set(attribute, LOCAL_PAINT_REFERENCE.sub(
                        lambda match: f"url({match[1]}#{prefix}{match[2]}{match[1]})", value))


def jacket(front):
    return ET.fromstring(f'''<g xmlns="{SVG}">
  <g fill="#eeeae2" stroke="#a6a19a" stroke-width="2">
    <path d="M155 139 L124 150 Q100 186 93 238 L38 522 Q34 551 54 561 L117 577 Q137 580 144 558 L194 361 L209 186 Z"/>
    <path d="M615 139 L646 150 Q670 186 677 238 L732 522 Q736 551 716 561 L653 577 Q633 580 626 558 L576 361 L561 186 Z"/>
  </g>
  <g fill="none" stroke="#ded9d0" stroke-width="3">
    <path d="M124 192 Q112 289 81 436 M646 192 Q658 289 689 436"/>
    <path d="M60 532 L133 552 M710 532 L637 552"/>
  </g>
  <g fill="#262628" stroke="#111114" stroke-width="2">
    <path d="M41 529 Q89 546 140 556 L129 589 Q85 586 51 566 Z"/>
    <path d="M729 529 Q681 546 630 556 L641 589 Q685 586 719 566 Z"/>
  </g>
  <g fill="none" stroke="#f0ece4" stroke-width="4">
    <path d="M47 541 Q94 558 136 568 M50 552 Q90 568 132 579"/>
    <path d="M723 541 Q676 558 634 568 M720 552 Q680 568 638 579"/>
  </g>
  <path d="M155 139 Q190 98 320 63 Q385 82 450 63 Q580 98 615 139 Q620 157 622 194
           L609 491 L602 567 Q600 596 582 606 H188 Q170 596 168 567 L161 491 L148 194
           Q150 157 155 139 Z" fill="#191919" stroke="#101012" stroke-width="2"/>
  <path d="M168 567 Q385 577 602 567 L594 601 Q590 611 579 611 H191 Q180 611 176 601 Z"
        fill="#242426" stroke="#101012" stroke-width="2"/>
  <g fill="none" stroke="#f0ece4" stroke-width="4">
    <path d="M172 581 Q385 590 598 581 M176 593 Q385 601 594 593"/>
  </g>
  <path d="M157 154 Q159 180 151 223 M613 154 Q611 180 619 223"
        fill="none" stroke="#424244" stroke-width="2"/>
  {front_details() if front else back_details()}
</g>''')


def front_details():
    snaps = "".join(f'<circle cx="385" cy="{y}" r="6.1"/>' for y in range(146, 587, 61))
    return f'''
  <path d="M320 63 Q334 55 346 45 Q385 59 424 45 Q436 55 450 63 Q439 111 385 125 Q331 111 320 63 Z"
        fill="#242426" stroke="#141416" stroke-width="2"/>
  <path d="M329 61 Q344 107 378 117 M337 56 Q348 100 377 109
           M441 61 Q426 107 392 117 M433 56 Q422 100 393 109"
        fill="none" stroke="#f0ece4" stroke-width="3.6"/>
  <path d="M372 121 L372 609 H398 V121" fill="#222224" stroke="#111113" stroke-width="2"/>
  <g fill="#39393b" stroke="#111113" stroke-width="1.5">{snaps}</g>
  <g fill="none" stroke-linecap="round">
    <path d="M257 396 L231 468 M513 396 L539 468" stroke="#121214" stroke-width="13"/>
    <path d="M254 396 L228 467 M516 396 L542 467" stroke="#3c3c3e" stroke-width="2"/>
  </g>'''


def back_details():
    return '''
  <path d="M320 63 Q336 55 346 45 Q385 55 424 45 Q434 55 450 63
           Q438 88 385 89 Q332 88 320 63 Z" fill="#242426" stroke="#141416" stroke-width="2"/>
  <path d="M328 61 Q385 82 442 61 M333 55 Q385 72 437 55"
        fill="none" stroke="#f0ece4" stroke-width="3.6"/>'''


def build_panels(groups):
    chest, upper, badge, tagline = (load_svg(groups / f"{name}.svg") for name in
        ("front-chest", "upper-back", "centenary-badge", "back-bottom-line"))
    front_width, front_height = size_at_width(chest, 115)
    front = canvas("Front jacket artwork", front_width, front_height, "mm")
    embed(front, chest, 0, 0, front_width, front_height)

    upper_width, upper_height = size_at_width(upper, 280)
    badge_width, badge_height = size_at_width(badge, 195)
    tagline_width, tagline_height = size_at_width(tagline, 195 * 230 / 318)
    badge_y = upper_height + 37
    tagline_y = badge_y + badge_height + 7
    back_height = tagline_y + tagline_height
    back = canvas("Back jacket artwork", upper_width, back_height, "mm")
    embed(back, upper, 0, 0, upper_width, upper_height)
    embed(back, badge, (upper_width-badge_width)/2, badge_y, badge_width, badge_height)
    embed(back, tagline, (upper_width-tagline_width)/2, tagline_y, tagline_width, tagline_height)
    return front, back


def page_size_mm(panel):
    dimensions = tuple(panel.get(attribute, "") for attribute in ("width", "height"))
    if any(not dimension.endswith("mm") for dimension in dimensions):
        raise ValueError("Set the front and back SVG page sizes in millimetres in Inkscape.")
    return tuple(float(dimension[:-2]) for dimension in dimensions)


def build_preview(front, back, colourway):
    front_width, front_height = page_size_mm(front)
    back_width, back_height = page_size_mm(back)
    proof = canvas("IIT (ISM) Dhanbad centenary jacket placement study", 1580, 720)
    ET.SubElement(proof, svg_tag("rect"), {"width": "1580", "height": "720", "fill": "#e9e8e3"})
    labels = ET.SubElement(proof, svg_tag("g"), {"font-family": "Arial, sans-serif", "fill": "#1b2030"})
    ET.SubElement(labels, svg_tag("text"), {"x": "36", "y": "38", "font-size": "29", "font-weight": "bold"}).text = "Jacket placement study"
    for x, label in ((395, "Front"), (1185, "Back")):
        ET.SubElement(labels, svg_tag("text"), {
            "x": str(x), "y": "682", "font-size": "22", "font-weight": "bold", "text-anchor": "middle",
        }).text = label
    for x, is_front in ((10, True), (800, False)):
        group = ET.SubElement(proof, svg_tag("g"), {"transform": f"translate({x} 48)"})
        group.append(jacket(is_front))
        if is_front:
            embed(group, front, 504 - front_width / 2, 199 - front_height / 2,
                  front_width, front_height, "front-")
        else:
            embed(group, back, 385 - back_width / 2, 155, back_width, back_height, "back-")

    if colourway == "navy":
        recolour_navy(proof)
    return proof


def recolour_navy(proof):
    proof.set("aria-label", "IIT (ISM) Dhanbad placement study on navy and white")
    proof.find(svg_tag("title")).text = proof.get("aria-label")
    proof.find(f"{svg_tag('g')}/{svg_tag('text')}").text = "Navy and white placement proof"
    garment_colours = {
        "#191919": "#17233d",
        "#222224": "#1d2944",
        "#242426": "#202e49",
        "#262628": "#22314d",
        "#39393b": "#303f5c",
        "#424244": "#364560",
        "#3c3c3e": "#303d55",
        "#eeeae2": "#f8f8f6",
        "#ded9d0": "#e7e7e5",
        "#f0ece4": "#f8f8f6",
    }
    for view in proof.findall(svg_tag("g")):
        if view.get("transform"):
            for shape in view[0].iter():
                for attribute in ("fill", "stroke"):
                    value = shape.get(attribute)
                    if value in garment_colours:
                        shape.set(attribute, garment_colours[value])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("colourway", choices=VARIANTS)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--preview", action="store_true", help="Build a preview from the saved front and back.")
    mode.add_argument("--assemble", action="store_true", help="Assemble working panels from artwork groups.")
    parser.add_argument("--groups", type=Path, help="Use an alternate artwork groups folder when assembling.")
    options = parser.parse_args()
    if options.groups and not options.assemble:
        parser.error("--groups requires --assemble.")

    variant = DESIGN / VARIANTS[options.colourway]
    working = WORKING / VARIANTS[options.colourway]
    if options.preview:
        front, back = (load_svg(variant / "export" / filename) for filename in ("front.svg", "back.svg"))
        files = {"preview.svg": build_preview(front, back, options.colourway)}
    else:
        front, back = build_panels(options.groups or variant / "working")
        files = {"front.svg": front, "back.svg": back}
        working = working / "assembled"

    working.mkdir(parents=True, exist_ok=True)
    for filename, root in files.items():
        destination = working / filename
        data = ET.tostring(root, encoding="utf-8") + b"\n"
        if not destination.exists() or destination.read_bytes() != data:
            destination.write_bytes(data)
    print(f"Wrote {', '.join(files)} to {working}.")


if __name__ == "__main__":
    main()
