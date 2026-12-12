"""Validate the profile's accessible header and two project links."""
from pathlib import Path
import re
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / 'README.md').read_text(encoding='utf-8')
images = re.findall(r'<img\s+src="(assets/[^"]+)"\s+alt="([^"]+)"', readme)
assert len(images) == 1, 'Expected one accessible header image'
filename, alt = images[0]
asset = (root / filename).resolve()
assert asset.is_relative_to(root / 'assets')
ns = '{http://www.w3.org/2000/svg}'
svg = ET.parse(asset).getroot()
assert svg.tag == ns + 'svg' and svg.get('viewBox')
assert svg.findtext(ns + 'title') and alt.strip()
assert not svg.findall('.//' + ns + 'script')
assert '## Selected work' in readme and '## Currently learning' in readme
for name in ('secureship-continuous-compliance', 'b1-network-anomaly-detection'):
    assert f'https://github.com/samvarthinisenthil/{name}' in readme, name
print('Accessible profile header and both project links verified.')
