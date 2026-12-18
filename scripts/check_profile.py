"""Check local image links and animation fallbacks before publishing updates."""
import re
from pathlib import Path
from xml.etree import ElementTree as ET

root = Path(__file__).resolve().parents[1]
readme = (root / "README.md").read_text(encoding="utf-8")
links = set(re.findall(r'(?:src|srcset)="(assets/[^"]+\.svg)"', readme))
required = {"hero-banner", "hero-banner-mobile", "snake-light", "snake-dark", "terminal-intro"}
if not required.issubset({Path(link).stem for link in links}):
    raise ValueError("Missing hero, terminal or contribution calendar in README")

for link in sorted(links):
    markup = (root / link).read_text(encoding="utf-8")
    svg = ET.fromstring(markup)
    if not svg.tag.endswith("}svg") or "viewBox" not in svg.attrib:
        raise ValueError(f"Invalid SVG {link}")
    if "prefers-reduced-motion" not in markup or not re.search(r'animation:|<animateMotion', markup):
        raise ValueError(f"Check animation support in {link}")
    if re.search(r'<script|<foreignObject|href="(?!data:image/|#)', markup):
        raise ValueError(f"External dependency in {link}")
    if "hero-banner" in link and (
        "data:image/png;base64," not in markup or len(re.findall(r"@keyframes r\d+", markup)) != 6
    ):
        raise ValueError(f"Check portrait and rotating roles in {link}")
    if "snake-" in link and 'id="route"' in markup and "<animateMotion" not in markup:
        raise ValueError(f"Missing snake motion in {link}")
print(f"Checked {len(links)} profile images")
