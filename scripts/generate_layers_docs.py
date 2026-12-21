import json
from pathlib import Path
import sys

project_dir = Path(sys.argv[1]).resolve()
lang = sys.argv[2]
# project_dir = Path("/home/balazs/Development/3dbag-docs").resolve()
# lang = "en"
assert lang in ("en", "nl")
layer_catalogue = project_dir / "layers.json"
assert layer_catalogue.exists()
layers_md = project_dir / "src" / "content" / "docs" / lang / "delivery" / "gpkg.md"

TABLE_HEADERS = {
    "en": ("Layer", "Geometry", "Contents"),
    "nl": ("Laag", "Geometrie", "Inhoud"),
}

with Path(layer_catalogue).resolve().open("r") as fo:
    layers = json.load(fo)

layers_md_txt = layers_md.read_text()
marker_start = "<!-- start layers (DO NOT REMOVE THIS MARKER AND DO NOT EDIT THE TEXT BELOW. SEE README.) -->"
marker_end = "<!-- end layers (DO NOT REMOVE THIS MARKER) -->"
idx_start = layers_md_txt.find(marker_start) + len(marker_start)
idx_end = layers_md_txt.find(marker_end)

header = TABLE_HEADERS[lang]
table_lines = [
    f"| {header[0]} | {header[1]} | {header[2]} |",
    "| --- | --- | --- |",
]
for lname, ldesc in layers.items():
    if lang in ldesc:
        info = ldesc[lang]
        table_lines.append(f"| `{lname}` | {info['geometry']} | {info['description']} |")

with layers_md.open("w") as fo:
    fo.write(layers_md_txt[:idx_start])
    fo.write("\n" + "\n".join(table_lines) + "\n")
    fo.write(layers_md_txt[idx_end:])
