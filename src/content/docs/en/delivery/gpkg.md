---
title: GeoPackage
---

[GeoPackage](https://www.geopackage.org/) is an open geodata format, based on [SQLite](https://www.sqlite.org/index.html). It supports vector features, tile matrix sets, attributes and also extensions. The format can be used for storing certain types of 3D geometry. It is widely adopted and can be used in QGIS, ArcGIS and FME.

We have 3DBAG GeoPackage files available separately for each tile, and we also offer one big file that contains the entire 3DBAG dataset. All geometries are in the [Amersfoort / RD New + NAP height](https://epsg.io/7415) coordinate reference system (EPSG:7415).

Note: To automatically download multiple 3DBAG tiles in GeoPackage format, please refer to [this script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py).

## Layers

The structure of the GeoPackage changed in this release and is not compatible with earlier releases. Instead of a separate `pand` layer, 2D layers and one 3D layer per LoD, the file now follows the structure of the CityJSON data model: one row per building and building part, one row per semantic surface, and explicit hierarchy tables. This preserves the semantic surfaces, their attributes (such as roof slope, azimuth and elevation) and the object hierarchy in a single relational file, and keeps the attribute names consistent across all our output formats. The 2D layers are no longer included; the LoD0 footprint is available on `building_multisurface_lod0`.

Each GeoPackage file has the following layers:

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


### GeoPackage data dump file
When working with the compressed GeoPackage files, it is not strictly necessary to decompress them.
GDAL supports [virtual file systems](https://gdal.org/en/stable/user/virtual_file_systems.html#vsigzip-gzipped-file), which allows to access the contents of the compressed .gpkg without decompressing the file first.
The GeoPackage that contains the entire 3DBAG (the data dump file) is compressed with gzip (`.gpkg.gz`), which GDAL reads through the `/vsigzip/` virtual file system.
Note that gzip does not support random access, so operations that need to seek through the file can be slower than on a decompressed file.

An example GDAL command for accessing the compressed Netherlands GeoPackage:

`ogrinfo -so -al /vsigzip/3dbag_nl.gpkg.gz`

The compressed GeoPackage files can be imported directly to a PostgreSQL database using [GDAL](https://gdal.org) and more specifically the [ogr2ogr](https://gdal.org/programs/ogr2ogr.html) tool. Here is an example:

`PG_USE_COPY=YES OGR_TRUNCATE=YES ogr2ogr -gt 65536 -lco SPATIAL_INDEX=NONE -f PostgreSQL PG:"dbname=<DATABASE> port=<PORT> host=<HOST> user=<USER> active_schema=<SCHEMA> password=<PASSWORD>" "/vsigzip/3dbag_nl.gpkg.gz"`

## GeoPackage in 3D in QGIS

When opening a 3DBAG file in QGIS (by dragging the file or going to `Layer` -> `Add Layer` -> `Add Vector Layer...`), you can choose which layers to import.

To view the data in 3D (steps for QGIS 3.44, exact steps may vary between versions):

1. Open the 3D viewer with `View` -> `3D Map Views` -> `New 3D Map View`.
2. Open the `Layer Properties` of the layer you want to see. Go to the `3D View` tab, tick `Enable 3D Renderer` and keep the renderer on `Single Symbol`.
<figure>
  <a href="/images_common/gpkg.png">
    <img src="/images_common/gpkg.png" width="400" />
  </a>
  <figcaption>The tab in the Layer Properties with the settings for the 3D Map View.</figcaption>
</figure>

3. For the 3DBAG data, set `Altitude clamping` to `Absolute`, so the Z values (NAP elevations) are used instead of the terrain height, and set `Extrusion` to `0` since the geometry already has height.
4. In the 3D view, click `Zoom Full` to frame the data. Drag with the left mouse button to pan, with the middle button to tilt and rotate, and scroll to zoom.

The `buildingpart_solid_*` layers contain no geometry, so use `semantics` to view the 3D surfaces (roofs, walls and ground surfaces), and `building_multisurface_lod0` for the footprints and attributes.

`semantics` contains the surfaces of all LoDs together (LoD1.2, LoD1.3 and LoD2.2), distinguished by the `geometry_lod` column. The 3D view renders every visible layer that has 3D rendering enabled, so hide the footprint layer if you only want to see the building surfaces.

To view a single LoD, filter the `semantics` layer:

1. Right-click the layer in the `Layers` and open `Layer Properties` -> `Source` and click `Query Builder`.
2. Enter an expression, for example `"geometry_lod" = '2.2'`.
3. Click `OK`. Only the matching surfaces are drawn, in 2D and in 3D.

You can combine conditions, for example to see only the LoD2.2 roofs:

`"geometry_lod" = '2.2' AND "semantic_type" = 'RoofSurface'`

To remove the filter, right-click the layer and choose `Filter...` again, clear the expression and click `OK`.

If the 3D view stays empty, check that the layer is visible in the Layers panel, and inspect the camera settings under `Configure...` -> `Advanced` -> `Show camera info` (the `Near plane` and `Far plane` may need adjustment).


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
