import argparse
from pathlib import Path
from typing import Optional
from tabulate import tabulate
from bag3d.specs.semantic import load_attributes, Attribute, DocumentationLanguage
from bag3d.specs.projections.cityjson import load_cityjson_projection
from bag3d.specs.projections.geopackage import load_geopackage_projection
from bag3d.specs.projections.ifc import load_ifc_projection
from bag3d.specs.projections.ogc3dtiles import load_ogc3dtiles_projection

# Constants
TABLE_FORMAT = "github"
DOUBLE_NEWLINE = "\n\n"

# Human-readable labels for the type of location an attribute lives in, per format.
LOCATION_TYPE_LABELS = {
    DocumentationLanguage.EN: {
        "cityobject": "CityObject",
        "semantic_surface": "Semantic surface",
        "layer": "Layer",
        "table": "Table",
        "property_set": "Property set",
        "tileset": "Tileset",
    },
    DocumentationLanguage.NL: {
        "cityobject": "CityObject",
        "semantic_surface": "Semantisch oppervlak",
        "layer": "Laag",
        "table": "Tabel",
        "property_set": "Eigenschappenset",
        "tileset": "Tileset",
    },
}

# Format projections (loaded once; used to build the availability table).
CITYJSON_PROJECTION = load_cityjson_projection()
GEOPACKAGE_PROJECTION = load_geopackage_projection()
IFC_PROJECTION = load_ifc_projection()
TILES_PROJECTION = load_ogc3dtiles_projection()


def format_value(value, verbatim: bool = False) -> str:
    """Format a value for display in markdown table."""
    if value is None:
        formatted = "-"
    elif isinstance(value, bool):
        formatted = str(value)
    elif isinstance(value, str) and value:
        formatted = value
    elif isinstance(value, list):
        formatted = ", ".join(map(str, value))
    else:
        formatted = str(value) if value else "-"
    if verbatim:
        formatted = f"`{formatted}`"
    return formatted


def create_main_table(attribute: Attribute, lang: DocumentationLanguage) -> str:
    """Create the main properties table for an attribute."""
    description = attribute.description.get_translation(lang)
    unit = attribute.unit.get_translation(lang) if attribute.unit else None
    scale = attribute.scale.get_translation(lang) if attribute.scale else None

    if lang == DocumentationLanguage.EN:
        labels = ["Description", "Source", "Data Type", "Unit", "Scale",
                  "Precision", "Value Format", "Nullable", "Semantic Type"]
        headers = ["Property", "Value"]
    else:
        labels = ["Omschrijving", "Bron", "Datatype", "Eenheid", "Schaal",
                  "Precisie", "Waardeformaat", "Nullable", "Semantisch type"]
        headers = ["Eigenschap", "Waarde"]

    table_content = [
        [labels[0], description],
        [labels[1], format_value(attribute.source)],
        [labels[2], format_value(str(attribute.type))],
        [labels[3], format_value(unit)],
        [labels[4], format_value(scale)],
        [labels[5], format_value(attribute.precision)],
        [labels[6], format_value(attribute.value_format, verbatim=True)],
        [labels[7], format_value(attribute.nullable)],
        [labels[8], format_value(attribute.semantic_type)]
    ]

    return tabulate(table_content, headers=headers, tablefmt=TABLE_FORMAT)


def create_values_table(attribute: Attribute, lang: DocumentationLanguage) -> Optional[str]:
    """Create the attribute values table if values exist."""
    if not attribute.values:
        return None

    table_content = []
    for value, value_desc in attribute.values.items():
        description = value_desc.get_translation(lang)
        table_content.append([format_value(value, verbatim=True), description])

    if lang == DocumentationLanguage.EN:
        table_values_headers = ["Attribute Value", "Description"]
    else:
        table_values_headers = ["Attribuutwaarde", "Omschrijving"]
    return tabulate(table_content, headers=table_values_headers, tablefmt=TABLE_FORMAT)


def cityjson_entries(name: str) -> list[tuple[str, str, str]]:
    """Return (location type, location, type) entries for an attribute in CityJSON."""
    entries = []
    for location, container in CITYJSON_PROJECTION.objects.items():
        if name in container:
            entries.append(("cityobject", location, container[name].type))
    for location, container in CITYJSON_PROJECTION.semantic_surfaces.items():
        if name in container:
            entries.append(("semantic_surface", location, container[name].type))
    return entries


def geopackage_entries(name: str) -> list[tuple[str, str, str]]:
    """Return (location type, location, type) entries for an attribute in GeoPackage."""
    entries = []
    for container in GEOPACKAGE_PROJECTION.containers:
        if name in container.attributes:
            location = container.name or container.kind
            location_type = "layer" if container.kind == "layer" else "table"
            entries.append((location_type, location, container.attributes[name].type))
    return entries


def ifc_entries(name: str) -> list[tuple[str, str, str]]:
    """Return (location type, location, type) entries for an attribute in IFC."""
    entries = []
    for pset_name, pset in IFC_PROJECTION.property_sets.items():
        if name in pset.attributes:
            entries.append(
                ("property_set", pset_name, pset.attributes[name].value_type)
            )
    return entries


def tiles_entries(name: str) -> list[tuple[str, str, str]]:
    """Return (location type, location, type) entries for an attribute in 3D Tiles."""
    lods, component_types = [], []
    for tileset in TILES_PROJECTION.tilesets:
        if name in tileset.properties:
            lods.append(tileset.lod)
            component_type = tileset.properties[name].component_type
            if component_type not in component_types:
                component_types.append(component_type)
    if not lods:
        return []
    return [("tileset", ", ".join(lods), ", ".join(component_types))]


def create_formats_table(attribute_name: str, lang: DocumentationLanguage) -> Optional[str]:
    """Create the data format availability table for an attribute."""
    if lang == DocumentationLanguage.EN:
        headers = ["Data Format", "Locations", "Data Type"]
    else:
        headers = ["Bestandsformaat", "Locaties", "Datatype"]

    location_type_labels = LOCATION_TYPE_LABELS[lang]
    table_content = []

    format_entries = [
        ("CityJSON", cityjson_entries(attribute_name)),
        ("GeoPackage", geopackage_entries(attribute_name)),
        ("IFC", ifc_entries(attribute_name)),
        ("3D Tiles", tiles_entries(attribute_name)),
    ]

    for format_name, entries in format_entries:
        # Group locations that share a location type and data type, so each
        # format gets one row per combination instead of two rows per entry.
        grouped: dict[tuple[str, str], list[str]] = {}
        for location_type, location, data_type in entries:
            label = location_type_labels[location_type]
            grouped.setdefault((label, data_type), []).append(location)
        for (label, data_type), locations in grouped.items():
            table_content.append(
                [format_name, f"{label}: {', '.join(locations)}", data_type]
            )

    if not table_content:
        return None

    return tabulate(
        table_content,
        headers=headers,
        tablefmt=TABLE_FORMAT,
    )


def attribute_to_markdown(attribute_name: str, attribute: Attribute,
                          lang: DocumentationLanguage) -> str:
    """Convert a single attribute to markdown documentation."""
    sections = []

    # Add attribute name as header
    sections.append(f"## `{attribute_name}`")

    # Add main properties table
    sections.append(create_main_table(attribute, lang))

    # Add values table if applicable
    if values_table := create_values_table(attribute, lang):
        table_title = "Attribute Values" if lang == DocumentationLanguage.EN else "Attribuutwaarden"
        sections.append(f"**{table_title}**")
        sections.append(values_table)

    # Add formats table if applicable
    if formats_table := create_formats_table(attribute_name, lang):
        table_title = "Data format availability" if lang == DocumentationLanguage.EN else "Beschikbaarheid bestandsformaten"
        sections.append(f"**{table_title}**")
        sections.append(formats_table)

    # Join all sections with double newlines
    return DOUBLE_NEWLINE.join(sections)


def write_header(lang: DocumentationLanguage) -> str:
    """Generate the document header."""
    if lang == DocumentationLanguage.EN:
        title = "Data Attributes"
        schema_text = ("This is a list of all 3DBAG attributes. Attributes prefixed with `b3_` "
                       "are specific to the 3DBAG. For each attribute, the tables below list "
                       "its properties and the formats in which it is available")
    else:
        title = "Data Attributen"
        schema_text = ("Dit is een lijst van alle 3DBAG-attributen. Attributen met het voorvoegsel "
                       "`b3_` zijn specifiek voor de 3DBAG. Per attribuut geven de tabellen hieronder "
                       "de eigenschappen en de formaten waarin het beschikbaar is")
    return (
            f"---" + DOUBLE_NEWLINE +
            f"title: {title}" + DOUBLE_NEWLINE +
            f"---" + DOUBLE_NEWLINE +
            f"{schema_text}."
    )


def parse_arguments():
    """Parse command line arguments."""
    parser = argparse.ArgumentParser(
        description="Generate Markdown documentation from the 3DBAG attribute specifications for the provided language."
    )
    parser.add_argument('--lang', required=True,
                        type=DocumentationLanguage.from_string,
                        help='Language: en or nl')
    parser.add_argument('--root', required=True,
                        help='Project root directory')
    return parser.parse_args()


def main():
    args = parse_arguments()

    # Setup paths
    project_dir = Path(args.root).resolve()
    attributes_md = project_dir / "src" / "content" / "docs" / str(args.lang) / "schema" / "attributes.md"

    # Load specifications
    specs = load_attributes()

    # Generate markdown
    with open(attributes_md, "w") as fo:
        # Write header
        fo.write(write_header(args.lang))
        fo.write(DOUBLE_NEWLINE)

        # Write each attribute
        for attribute_name, attribute in specs.items():
            fo.write(attribute_to_markdown(attribute_name, attribute, args.lang))
            fo.write(DOUBLE_NEWLINE)


if __name__ == '__main__':
    main()
