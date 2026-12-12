"""Check image descriptions and portfolio sections without contacting external sites."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
assets = re.findall(r'<img\s+src="(assets/[^"]+)"\s+[^>]*?alt="([^"]+)"', readme)
local_images = re.findall(r'<img\s+src="assets/[^"]+"', readme)
assert len(local_images) == len(assets) == 3, "Missing image or alt text"
for name, alt in assets:
    path = (root / name).resolve()
    assert path.is_relative_to(root / "assets")
    svg = ET.parse(path).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    assert svg.tag == ns + "svg" and svg.get("viewBox"), name
    assert svg.findtext(ns + "title") and alt.strip(), name
    assert not svg.findall(".//" + ns + "script"), name
for heading in ("What I’m building", "How I work", "Beyond the repo"):
    assert "## " + heading in readme, heading
print("Verified three accessible fieldnotes illustrations and portfolio sections.")
