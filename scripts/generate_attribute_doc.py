import argparse
from pathlib import Path
from typing import Optional
from tabulate import tabulate
from bag3d.specs.semantic import load_attributes, Attribute, DocumentationLanguage
from bag3d.specs.projections.cityjson import load_cityjson_projection
from bag3d.specs.projections.geopackage import load_geopackage_projection

# Constants
TABLE_FORMAT = "github"
DOUBLE_NEWLINE = "\n\n"

# Format projections (loaded once; used to build the availability table).
CITYJSON_PROJECTION = load_cityjson_projection()
GEOPACKAGE_PROJECTION = load_geopackage_projection()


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

    table_content = [
        ["Description", description],
        ["Source", format_value(attribute.source)],
        ["Data Type", format_value(str(attribute.type))],
        ["Unit", format_value(unit)],
        ["Scale", format_value(scale)],
        ["Precision", format_value(attribute.precision)],
        ["Value Format", format_value(attribute.value_format, verbatim=True)],
        ["Nullable", format_value(attribute.nullable)],
        ["Semantic Type", format_value(attribute.semantic_type)]
    ]

    if lang == DocumentationLanguage.EN:
        table_main_headers = ["Property", "Value"]
    else:
        table_main_headers = ["Eigenschap", "Waarde"]
    return tabulate(table_content, headers=table_main_headers, tablefmt=TABLE_FORMAT)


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


def cityjson_entries(name: str) -> list[tuple[str, str]]:
    """Return (location, type) entries for an attribute in CityJSON."""
    entries = []
    for location, container in CITYJSON_PROJECTION.objects.items():
        if name in container:
            entries.append((location, container[name].type))
    for location, container in CITYJSON_PROJECTION.semantic_surfaces.items():
        if name in container:
            entries.append((location, container[name].type))
    return entries


def geopackage_entries(name: str) -> list[tuple[str, str]]:
    """Return (location, type) entries for an attribute in GeoPackage."""
    entries = []
    for container in GEOPACKAGE_PROJECTION.containers:
        if name in container.attributes:
            location = container.name or container.kind
            entries.append((location, container.attributes[name].type))
    return entries


def create_formats_table(attribute_name: str, lang: DocumentationLanguage) -> Optional[str]:
    """Create the data format availability table for an attribute."""
    table_content = []

    for location, data_type in cityjson_entries(attribute_name):
        table_content.append(["CityJSON", "Locations", location])
        table_content.append(["CityJSON", "Data Type", data_type])

    for location, data_type in geopackage_entries(attribute_name):
        table_content.append(["GeoPackage", "Locations", location])
        table_content.append(["GeoPackage", "Data Type", data_type])

    if not table_content:
        return None

    if lang == DocumentationLanguage.EN:
        table_formats_headers = ["Data Format", "Property", "Value"]
    else:
        table_formats_headers = ["Bestandsformaat", "Eigenschap", "Waarde"]
    return tabulate(table_content, headers=table_formats_headers, tablefmt=TABLE_FORMAT)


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
        schema_text = "This is a list of all 3DBAG attributes"
    else:
        title = "Data Attributen"
        schema_text = "Dit is een lijst van alle 3DBAG attributen"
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
