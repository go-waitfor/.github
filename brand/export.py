"""Rebuild the standalone signatures, dark mark and PNGs with Python and Inkscape."""
from copy import deepcopy
from pathlib import Path
import subprocess
from xml.etree import ElementTree as ET

HERE = Path(__file__).resolve().parent
SVG = "http://www.w3.org/2000/svg"
XLINK = "http://www.w3.org/1999/xlink"
ET.register_namespace("", SVG)
ET.register_namespace("xlink", XLINK)


def save(root, filename):
    for path in root.iter(f"{{{SVG}}}path"):
        path.set("d", " ".join(path.get("d").split()))
    ET.indent(root, space="  ")
    (HERE / filename).write_bytes(ET.tostring(root, encoding="utf-8") + b"\n")


def dark_mark(mark):
    variant = deepcopy(mark)
    # Draw behind the entire silhouette so internal joins stay clean.
    outline = ET.Element("g", id="outline", stroke="#FCEFD8",
                         attrib={"stroke-width": "26", "stroke-linejoin": "round"})
    for shape in ("caps", "barrels", "rims"):
        ET.SubElement(outline, "use", {f"{{{XLINK}}}href": "#" + shape})
    variant.find("./*[@id='binoculars']").insert(0, outline)
    return variant


def lockup(mark, lettering, dark=False):
    svg = ET.Element("svg", width="1470", height="1000", viewBox="0 0 1470 1000")
    ET.SubElement(svg, "title").text = "Wait for it!"
    # Keep the optical center just left of the canvas midpoint.
    icon = ET.SubElement(svg, "g", transform="translate(244 0) scale(.866)")
    icon.append(deepcopy(mark.find("./*[@id='binoculars']")))
    caption = deepcopy(lettering.find("./*[@id='lettering']"))
    caption.set("transform", "translate(0 764)")
    if dark:
        caption.set("fill", "#FCEFD8")
        caption.find(".//*[@id='for']").set("fill", "#27C6C6")
    svg.append(caption)
    return svg


def render(svg, filename, width):
    subprocess.run(["inkscape", "--pipe", f"--export-width={width}",
                    f"--export-filename={HERE / filename}"],
                   input=ET.tostring(svg, encoding="utf-8"), check=True)


def main():
    mark = ET.parse(HERE / "mark.svg").getroot()
    lettering = ET.parse(HERE / "lettering.svg").getroot()
    dark = dark_mark(mark)
    save(dark, "mark-dark.svg")
    light = lockup(mark, lettering)
    save(light, "lockup.svg")
    save(lockup(dark, lettering, dark=True), "lockup-dark.svg")
    render(light, "lockup.png", 2940)

    avatar = ET.Element("svg", width="1024", height="1024", viewBox="0 0 1024 1024")
    ET.SubElement(avatar, "rect", width="1024", height="1024", fill="#FCEFD8")
    group = ET.SubElement(avatar, "g", transform="translate(64 166) scale(.8)")
    group.append(deepcopy(mark.find("./*[@id='binoculars']")))
    render(avatar, "avatar.png", 1024)


if __name__ == "__main__":
    main()
