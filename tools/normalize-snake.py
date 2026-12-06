from pathlib import Path

for path in Path("dist").glob("*.svg"):
    content = path.read_text(encoding="utf-8")
    content = content.replace('viewBox="-16 -32 880 192"', 'viewBox="0 0 840 120"')
    content = content.replace('width="880" height="192"', 'width="840" height="120"')
    path.write_text(content, encoding="utf-8")
