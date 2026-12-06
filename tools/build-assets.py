"""Validate the local profile SVG assets.

Run with: python tools/build-assets.py
"""
from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
errors = []
for path in sorted((ROOT / "assets").glob("*.svg")):
    try:
        ET.parse(path)
    except ET.ParseError as exc:
        errors.append(f"{path.name}: {exc}")

if errors:
    raise SystemExit("\n".join(errors))
print(f"Validated {len(list((ROOT / 'assets').glob('*.svg')))} SVG assets.")
