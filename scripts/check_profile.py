"""Check local README images and verify that each is accessible as text."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
assets = re.findall(r'<img\s+src="(assets/[^"]+)"\s+alt="([^"]+)"', readme)
local_images = re.findall(r'<img\s+src="assets/[^"]+"', readme)
assert len(local_images) == len(assets) >= 5, "Missing local image or alt text"
for name, alt in assets:
    p = root / name
    assert p.resolve().is_relative_to(root / "assets")
    svg = ET.parse(p).getroot()
    ns = "{http://www.w3.org/2000/svg}"
    assert svg.tag == ns + "svg" and svg.get("viewBox"), name
    assert svg.findtext(ns + "title") and alt.strip(), name
    assert not svg.findall(".//" + ns + "script"), name
for section in range(1, 8):
    assert re.search(fr"^## {section:02} / ", readme, flags=re.M), section
print(f"Verified {len(assets)} local SVGs and seven README sections.")
