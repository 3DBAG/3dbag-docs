---
title: CityJSON
---

[CityJSON](https://www.cityjson.org/) is an open data format for distributing 3D city models (also known as digital twins), and a JSON-encoding of the [CityGML](https://www.ogc.org/standards/citygml) data model. CityJSON is in the process of becoming a [community standard](https://www.ogc.org/standards/community) of the Open Geospatial Consortium.

The CityJSON specification prescribes how to store the 3D geometry as well as the semantics of common objects in a city, e.g. buildings, vegetation, roads, waterways and bridges. This makes the data model optimal for spatial analysis.

The three guiding principles for the format are compactness, simplicity and ease of use for software development. CityJSON files are approximately six times smaller than CityGML files thanks to the JSON encoding. Furthermore, there are already [several open-source tools that work with CityJSON](https://www.cityjson.org/software/). We present a few of them below. Try them out!

## In 3DBAG

The CityJSON files of the 3DBAG are delivered per tile and contain all the [3D layers](../../schema/layers/) (LoD1.2, LoD1.3, LoD2.2). The coordinates are in the [Amersfoort / RD New + NAP height](https://epsg.io/7415) coordinate reference system (EPSG:7415).

Each file contains `Building` objects, one per BAG pand, and `BuildingPart` children. A `Building` holds the LoD0 footprint as a `MultiSurface` and all the [attributes](../../schema/attributes/) that apply to the whole building; its 3D geometries (LoD1.2, LoD1.3, LoD2.2) are stored in the `BuildingPart`s as `Solid` objects with semantics (e.g. `RoofSurface`, `WallSurface`, `GroundSurface`). Object IDs are the keys of the `CityObjects` dictionary: a `Building` uses the BAG pand identificatie (e.g. `NL.IMBAG.Pand.0168100000201055`) and its parts add a suffix (e.g. `NL.IMBAG.Pand.0168100000201055-0`). When no 3D model could be generated (`b3_extrusie` is `skip`), the `Building` contains only the LoD0 footprint.

Note: To automatically download multiple 3DBAG tiles in CityJSON format, please refer to [this script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py).

## Viewers

[CJLoupe](https://3dgi.github.io/CJLoupe/) is a web-based viewer for inspecting CityJSONL files, with support for val3dity annotations.

[Ninja](https://ninja.cityjson.org/) is a drag-and-drop web application for visualising and editing CityJSON files.

On macOS [azul](https://github.com/tudelft3d/azul) can visualise several data formats, including CityJSON.

<figure>
  <a href="/images_common/ninja.png">
    <img src="/images_common/ninja.png" />
  </a>
  <figcaption>A portion of the 3DBAG visualised in ninja.</figcaption>
</figure>

<figure>
  <a href="/images_common/azul.png">
    <img src="/images_common/azul.png" />
  </a>
  <figcaption>A portion of the 3DBAG visualised in azul.</figcaption>
</figure>

## QGIS CityJSON Loader plugin

With the [CityJSON loader plugin](https://github.com/cityjson/cityjson-qgis-plugin) it is possible to load CityJSON files into QGIS 3, and view them in 3D. You can open the 3D viewer by selecting `View` -> `3D Map Views` -> `New 3D Map View`.

<figure>
  <a href="/images_common/qgis.png">
    <img src="/images_common/qgis.png" />
  </a>
  <figcaption>A portion of the 3DBAG visualised in QGIS, with the 3D Map View on the top and the features in 2D on the bottom.</figcaption>
</figure>

## cjio

[cjio](https://github.com/cityjson/cjio) is a tool with a command-line interface for working with CityJSON files. For instance, you can get information about file contents, subset and merge files, or convert them to other formats.

List all the attributes (and more) in a 3DBAG file:

```shell
cjio <tile ID>.city.json info --long
```

Extract only the LoD2.2 from a 3DBAG file:

```shell
cjio <tile ID>.city.json lod_filter 2.2 save out.json
```

Subset a tile by bounding box (in RD coordinates):

```shell
cjio <tile ID>.city.json subset --bbox 265742 475331 267000 476600 save subset.json
```
