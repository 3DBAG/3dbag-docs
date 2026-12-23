---
title: FlatGeobuf
---

[FlatGeobuf](https://flatgeobuf.org/) is a performant binary encoding for geographic data. We make the tile index for each 3DBAG release available in this format as `tile_index.fgb`.

The tile index contains the tile polygons in the [Amersfoort / RD New](https://epsg.io/28992) coordinate reference system (EPSG:28992). Additionally, each tile has links to the downloadable files of every available format and records their checksums, so you can use it to find, download and verify the data per tile.

| Field | Description |
| --- | --- |
| `tile_id` | The tile identifier. |
| `has_cityjson`, `has_gpkg`, `has_ifc`, `has_obj` | Whether this format is available for the tile. |
| `cj_download`, `cj_sha256` | Download URL and SHA-256 checksum of the CityJSON file. |
| `gpkg_download`, `gpkg_sha256` | Download URL and SHA-256 checksum of the GeoPackage file. |
| `obj_download`, `obj_sha256` | Download URL and SHA-256 checksum of the OBJ file. |
| `ifc_download`, `ifc_sha256` | Download URL and SHA-256 checksum of the IFC file. |

## QGIS
You can directly load the FlatGeobuf tile index with the URL that you find on the 3DBAG download page. No need to download the file. To do this go to `Layer > Add layer > Add Vector Layer`. Then select for `Source type` the option `HTTP(S),cloud,etc.`, paste the URL in the URI field and click the 'Add' button.
