---
title: GeoPackage
---

[GeoPackage](https://www.geopackage.org/) is an open geodata format, based on [SQLite](https://www.sqlite.org/index.html). It supports vector features, tile matrix sets, attributes and also extensions. The format can be used for storing certain types of 3D geometry. It is widely adopted and can be used in QGIS, ArcGIS and FME.

We have 3DBAG GeoPackage files available separately for each tile, and we also offer one big file that contains the entire 3DBAG dataset. All geometries are in the [Amersfoort / RD New + NAP height](https://epsg.io/7415) coordinate reference system (EPSG:7415).

Note: To automatically download multiple 3DBAG tiles in GeoPackage format, please refer to [this script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py).

## Layers

| Layer | Geometry | Contents |
| --- | --- | --- |
| `building_multisurface_lod0` | 3D MultiPolygon | The LoD0 footprint of each building, with all building attributes. |
| `buildingpart_solid_lod1_2` | - (surfaces in `semantics`) | One row per building part at LoD1.2. |
| `buildingpart_solid_lod1_3` | - (surfaces in `semantics`) | One row per building part at LoD1.3. |
| `buildingpart_solid_lod2_2` | - (surfaces in `semantics`) | One row per building part at LoD2.2. |
| `semantics` | 3D Polygon | One row per semantic surface, with the surface geometry and surface attributes. |
| `cityobject_hierarchy` | - | Parent/child relations between city objects. |
| `semantic_hierarchy` | - | Parent/child relations between semantic surfaces. |

The building attributes are stored on `building_multisurface_lod0`, in columns prefixed with `attribute__` (e.g. `attribute__b3_h_gebouw`). The column `cityobject_id` contains the BAG identificatie of the building and can be used to join the layers. The [attributes page](../../schema/attributes/) describes each attribute.

The solid geometry is not stored in the `geom` column of the `buildingpart_solid_*` layers. Instead, `geometry_id` links each building part to the rows in `semantics`, which contains the geometry of every individual surface. There, `primitive_ix`, `shell_ix` and `surface_ix` locate the surface within the solid, and `semantic_type` gives its type (e.g. `RoofSurface` or `WallSurface`). Surface attributes such as `attribute__b3_hellingshoek` and `attribute__b3_z_dak_50p` are also stored in `semantics`.

`cityobject_hierarchy` links each `Building` to its `BuildingPart`s, while `semantic_hierarchy` links semantic surfaces to each other.

Note: The 2D layers and the separate `pand` layer of earlier releases are no longer included.

### GeoPackage data dump file
When working with the compressed GeoPackage files, it is not strictly necessary to decompress them.
GDAL supports [virtual file systems](https://gdal.org/user/virtual_file_systems.html#vsizip-zip-archives), which allows to access the contents of the compressed .gpkg without decompressing the file first.
The GeoPackage that contains the entire 3DBAG (the data dump file) has been compressed as a [Seek-Optimized ZIP (SOZip)](https://gdal.org/user/virtual_file_systems.html#sozip-seek-optimized-zip) file.
[GDAL (from version 3.7)](https://gdal.org/user/virtual_file_systems.html#sozip-seek-optimized-zip) supports the seek-optimized profile for .zip files, giving an improved performance.

An example GDAL command for accessing the uncompressed Netherlands GeoPackage:

`ogrinfo -so -al /vsizip/3dbag_nl.gpkg.zip`

The compressed GeoPackage files can be imported directly to a PostgreSQL database using [GDAL](https://gdal.org) and more specifically the [ogr2ogr](https://gdal.org/programs/ogr2ogr.html) tool. Here is an example:

`PG_USE_COPY=YES OGR_TRUNCATE=YES ogr2ogr -gt 65536 -lco SPATIAL_INDEX=NONE -f PostgreSQL PG:"dbname=<DATABASE> port=<PORT> host=<HOST> user=<USER> active_schema=<SCHEMA> password=<PASSWORD>" "/vsizip/3dbag_nl.gpkg.zip"`

## GeoPackage in 3D in QGIS

When opening a 3DBAG file in QGIS (by dragging the file or going to `Layer` -> `Add Layer` -> `Add Vector Layer...`), you can choose which layers to import. All layers are 3D, so you can view them in the 3D viewer (exact steps may vary between QGIS versions):

1. Adjust the `Layer Properties`. Go to the `3D View` tab and change `No Symbols` to `Single Symbol` and adjust the settings to your preference. In older QGIS 3 versions you will find the button `Enable 3D renderer` instead.

2. Go to `View` -> `3D Map View` to open the 3D viewer.

<figure>
  <a href="/images_common/gpkg.png">
    <img src="/images_common/gpkg.png" width="400" />
  </a>
  <figcaption>The tab in the Layer Properties with the settings for the 3D Map View.</figcaption>
</figure>

<figure>
  <a href="/images_common/gpkg2.png">
    <img src="/images_common/gpkg2.png" />
  </a>
  <figcaption>A portion of the 3DBAG data in GeoPackage format. On the top is the 3D Map View, in the left the attributes, and in the bottom the 2D features.</figcaption>
</figure>

## Import from QGIS to Postgres
To import your 3DBAG `.gpkg` file from QGIS into your PostgreSQL database, you may need to convert the geometry column type to ensure compatibility. Follow these steps:

#### 1) Convert Geometry Type:

Use the `Collect Geometries` tool to standardize the geometry type.
Go to `Vector` → `Geometry Tools` → `Collect Geometries`.
Select your layer and create a temporary output layer.

 <figure>
  <a href="/images_common/gpkg3.png">
    <img src="/images_common/gpkg3.png" />
  </a>
  <figcaption>Changing the geometry column type in QGIS.</figcaption>
</figure>

#### 2) Import the Layer to PostgreSQL

1) Open `Database`-->`DB Manager`
2) Expand `PostGIS` and connect to your database.
3) Click the `Import Layer/File` button and
4) Select the temporary layer as the input.
5) Fill in the required details (table name, schema, etc.)

 <figure>
  <a href="/images_common/gpkg4.png">
    <img src="/images_common/gpkg4.png" />
  </a>
  <figcaption>How to import layer from QGIS to your DB.</figcaption>
</figure>
