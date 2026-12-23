---
title: Webservices
---

Webservices make it possible to specify via a URL exactly which models to download from the 3DBAG. We offer traditional 2D webservices (WFS and WMS) and two 3D web-services; the 3D Features API and 3D Tiles.

The 2D webservices are supported by all major GIS software packages. They directly serve the [2D layers](../../schema/layers/) of the 3DBAG - the 2D projections of the roof surfaces with their height attributes - and a tile index that corresponds to the 3DBAG tiles that are available for download in various formats. The 2D layers are only available through these webservices.

Additionally, the 3D Features API can be used to retrieve 3DBAG buildings with their 3D geometry and all the available attributes in the [CityJSONFeatures](https://www.cityjson.org/specs/2.0.0/#text-sequences-and-streaming-with-cityjsonfeature) format.

You can find the webservice links on the 3DBAG [downloads page](https://3dbag.nl/en/viewer?download=webservices).


## New service URLs

| Service | Current edition |
| --- | --- |
| WFS | [https://api.3dbag.nl/latest/wfs](https://api.3dbag.nl/latest/wfs?service=WFS&request=GetCapabilities) |
| WMS | [https://api.3dbag.nl/latest/wms](https://api.3dbag.nl/latest/wms?service=WMS&request=GetCapabilities) |
| 3D Features API | [https://api.3dbag.nl/latest/features](https://api.3dbag.nl/latest/features) |

Use these URLs in QGIS or your application to follow new releases. Use qualified names such as `typeNames=BAG3D:lod12` and `layers=BAG3D:lod12`. The capabilities document lists the active edition. To select it explicitly, replace `latest` with its identifier, for example `v20261215`. Only the active edition is available through these live services.

**Migration period.** Old WFS and WMS addresses on `data.3dbag.nl/api/` temporarily redirect to the current edition. Replace `/ows` with the appropriate service URL above. Update POST clients directly because some do not follow HTTP 307 redirects. Unversioned Features requests on `api.3dbag.nl` temporarily redirect to the archived **v20250903** API. Switch to `/latest/features` for current data. After the grace period the old addresses will return HTTP 410.

## 2D webservices


### WFS (2D)

The [Web Feature Service](https://www.ogc.org/standards/wfs) (WFS) is an Open Geospatial Consortium standard, and it describes how to query, create and modify geospatial data through the internet.

The 3DBAG WFS implements **WFS 2.0.0**. Features are returned in **EPSG:28992 (RD New / Amersfoort)**, as GML 3.2 by default, or as **GeoJSON** on request (`outputFormat=application/json`). The service supports spatial filtering (`bbox`) and limiting/paging results (`count`).


The endpoint can be found on our [downloads page](https://3dbag.nl/en/viewer?download=webservices).

Available layers (with their technical type names):

| Layer | Type name |
| --- | --- |
| building_multisurface_lod0 | `BAG3D:multisurface` |
| lod12_2d | `BAG3D:lod12` |
| lod13_2d | `BAG3D:lod13` |
| lod22_2d | `BAG3D:lod22` |
| tiles | `BAG3D:tiles` |


In order to properly filter the WFS layer in python, please take a look at [our script](https://github.com/3DBAG/3dbag-scripts/blob/main/wfs_filtering.py).

### WMS (2D)

The [Web Map Service](https://www.ogc.org/standards/wms) (WMS) is an Open Geospatial Consortium standard to retrieve maps as images through the internet.

The 3DBAG WMS implements **WMS 1.3.0** and offers the same layers as the WFS (`BAG3D:lod12`, `BAG3D:lod13`, `BAG3D:lod22`, `BAG3D:multisurface`, `BAG3D:tiles`), rendered as images in EPSG:28992.

The endpoint can be found on our [sownloads page](https://3dbag.nl/en/viewer?download=webservices).

### 2D webservices in QGIS

[Here](https://www.youtube.com/watch?v=dWTGOm3Emw4&list=PL4POqt8zsiXFJEEF88f6uAnfuOQSAoG6l) you find a tutorial on using webservices in QGIS, created by one of our colleagues of the 3D geoinformation research group. At `3:18` in the video you can see how to load the webservices of the previous 3DBAG version. The process is almost the same for the current 3DBAG version.

Both services can be added via **Layer → Add Layer → Add WFS Layer** and **Add WMS/WMTS Layer**. The data is in EPSG:28992; if your project uses another CRS, make sure on-the-fly reprojection is enabled.

The video also refers to the [PDOK services plugin](https://plugins.qgis.org/plugins/pdokservicesplugin/), which is very handy for loading base layers.

## 3D services
### 3D Features API

As opposed to the 2D webservices described above, the 3D Features API returns 3D geometries. It can be used to retrieve [a single building](https://api.3dbag.nl/latest/features/collections/pand/items/NL.IMBAG.Pand.1655100000500568) (using the BAG `identificatie` code) or [all buildings within a certain bounding box](https://api.3dbag.nl/latest/features/collections/pand/items?bbox=75900.011,447000.034,76000.011,447200.034) with all the available attributes in [CityJSONFeature objects](https://www.cityjson.org/specs/2.0.0/#text-sequences-and-streaming-with-cityjsonfeature).

 The 3D Features API returns a sequence of CityJSONFeature objects which can be saved in a [CityJSONSeq](https://www.cityjson.org/cityjsonseq/) file with the `city.jsonl` extension, using the Python snippet below:

```python
import urllib.request
import json

myurl = "https://api.3dbag.nl/latest/features/collections/pand/items/NL.IMBAG.Pand.1655100000500568"
with urllib.request.urlopen(myurl) as response:

    j = json.loads(response.read().decode('utf-8'))
    with open("output.city.jsonl", "w") as my_file:
        my_file.write(json.dumps(j["metadata"]) + "\n")
        if "feature" in j:
            my_file.write(json.dumps(j["feature"]) + "\n")
        if "features" in j:
            for f in j["features"]:
                my_file.write(json.dumps(f) + "\n")
```

If you need your data in CityJSON format, you can convert from CityJSONSeq to CityJSON, using the tool [cjio](https://github.com/cityjson/cjio) as follows:

```bash
cat <path-to>output.city.jsonl | cjio stdin save <path-to>output.city.json
```

Note: For requests that return more than 10 buildings, the 3D Features API paginates the results. We recommend using [our script to convert paginated responses into a single CityJSON file](https://github.com/3DBAG/3dbag-scripts/blob/main/api_to_cityjson.py).

The 3D Features API is currently not OGC-compliant, but we aim for full compliance with the [OGC API Features specification](https://ogcapi.ogc.org/features/) in a later release. At the moment the only supported CRS is Amersfoort / RD New + NAP height (EPSG:7415). 

The endpoint for the 3D Features API can be found on our [downloads page](https://3dbag.nl/en/viewer?download=webservices). More information about the available API endpoints can be found on its [embedded documentation page](https://api.3dbag.nl/latest/features/api.html). 

### 3D Tiles

[3D Tiles](https://www.ogc.org/standards/3dtiles/) is an Open Geospatial Consortium community standard for streaming massive heterogeneous 3D geospatial datasets.
We use 3D Tiles for streaming the building models into our 3D Viewer and we make the same set of 3D Tiles available for external use too.

The three LoDs (LoD1.2, LoD1.3, LoD2.2) are served as separate tilesets.
The link to the tilesets can be found on our [downloads page](https://3dbag.nl/en/viewer?download=webservices).

The volume of usage is not limited, but this may change in the future.
The [Copyright notice](../../copyright/) is required.

Details of the 3D Tiles:

- Uses [3D Tiles v1.1](https://docs.ogc.org/cs/22-025r4/22-025r4.html).
- Tileset and content CRS is EPSG:4978.
- The tileset content is binary glTF (.glb).
- The glTF assets contain feature metadata (per Building), using the [EXT_mesh_features](https://github.com/CesiumGS/glTF/tree/3d-tiles-next/extensions/2.0/Vendor/EXT_mesh_features) and [EXT_structural_metadata](https://github.com/CesiumGS/glTF/tree/3d-tiles-next/extensions/2.0/Vendor/EXT_structural_metadata) extensions.
- The buildings are colored to a uniform color.
- The glTF files are compressed, using the [KHR_mesh_quantization](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_mesh_quantization) and [EXT_meshopt_compression](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Vendor/EXT_meshopt_compression) extensions.
- The main tileset is using explicit tiling and it is split into several [External tilesets](https://docs.ogc.org/cs/22-025r4/22-025r4.html#core-external-tilesets).

Our 3D Tiles are generated with [Tyler](https://github.com/3DGI/tyler).

Below is a sample script to include the 3DBAG 3D Tiles in a Cesium viewer.
Note that you need to substitute `<YOUR CESIUM ION TOKEN>` with your own [Cesium Ion access token](https://ion.cesium.com/signup/), and `<VERSION>` with the 3DBAG release version (e.g. `v20250903`).

```html
<!DOCTYPE html>

<html lang="en">

<head>

  <meta charset="utf-8">

  <!-- Include the CesiumJS JavaScript and CSS files -->
  <script src="https://cesium.com/downloads/cesiumjs/releases/1.133/Build/Cesium/Cesium.js"></script>
  <link href="https://cesium.com/downloads/cesiumjs/releases/1.133/Build/Cesium/Widgets/widgets.css"
        rel="stylesheet">

</head>

<body>

<div id="cesiumContainer"></div>

<script type="module">
    // Your access token can be found at: https://ion.cesium.com/tokens.
    // Replace `your_access_token` with your Cesium ion access token.
    Cesium.Ion.defaultAccessToken = '<YOUR CESIUM ION TOKEN>';

    // Initialize the Cesium Viewer in the HTML element with the `cesiumContainer` ID.
    const viewer = new Cesium.Viewer('cesiumContainer', {
        terrain: Cesium.Terrain.fromWorldTerrain(),
    });


    try {
        const tileset = await Cesium.Cesium3DTileset.fromUrl(
            'https://data.3dbag.nl/<VERSION>/cesium3dtiles/lod22/tileset.json'
        );
        viewer.scene.primitives.add(tileset)
        viewer.zoomTo(
            tileset,
            new Cesium.HeadingPitchRange(
                0.5,
                -0.5,
                tileset.boundingSphere.radius * 0.05
            )
        );
    } catch (error) {
        // Handle errors
        console.log(`There was an error while creating the 3D tileset. ${error}`);
    }

</script>

</div>

</body>

</html>
```
