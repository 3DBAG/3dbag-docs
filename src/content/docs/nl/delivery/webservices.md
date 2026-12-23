---
title: Webservices
---

Webservices maken het mogelijk om via een URL precies te specificeren welke modellen je uit de 3DBAG wilt downloaden. We bieden traditionele 2D webservices (WFS en WMS) en twee 3D webservices: de 3D Features API en 3D Tiles.

De 2D webservices worden ondersteund door alle grote GIS-softwarepakketten. Ze leveren direct de [2D lagen](../../schema/layers/) van de 3DBAG - de 2D-projecties van de dakvlakken met hun hoogte-attributen - en een tegelindex die overeenkomt met de 3DBAG-tegels die in verschillende formaten gedownload kunnen worden. De 2D lagen zijn alleen via deze webservices beschikbaar.

Daarnaast kan de 3D Features API gebruikt worden om 3DBAG-gebouwen met hun 3D-geometrie en alle beschikbare attributen op te halen in het [CityJSONFeatures](https://www.cityjson.org/specs/2.0.0/#text-sequences-and-streaming-with-cityjsonfeature) formaat.

De links naar de webservices vind je op de 3DBAG [Downloads-pagina](https://3dbag.nl/nl/viewer?download=webservices).


## Nieuwe service-URL's

| Service | Huidige editie |
| --- | --- |
| WFS | [https://api.3dbag.nl/latest/wfs](https://api.3dbag.nl/latest/wfs?service=WFS&request=GetCapabilities) |
| WMS | [https://api.3dbag.nl/latest/wms](https://api.3dbag.nl/latest/wms?service=WMS&request=GetCapabilities) |
| 3D Features API | [https://api.3dbag.nl/latest/features](https://api.3dbag.nl/latest/features) |

Gebruik deze URL's in QGIS of je applicatie om nieuwe releases te volgen. Gebruik gekwalificeerde namen zoals `typeNames=BAG3D:lod12` en `layers=BAG3D:lod12`. Het capabilities-document vermeldt de actieve editie. Om die expliciet te selecteren, vervang je `latest` door de identificatie ervan, bijvoorbeeld `v20261215`. Alleen de actieve editie is via deze live services beschikbaar.

**Migratieperiode.** Oude WFS- en WMS-adressen op `data.3dbag.nl/api/` verwijzen tijdelijk door naar de huidige editie. Vervang `/ows` door de juiste service-URL hierboven. Werk POST-clients direct bij, omdat sommige geen HTTP 307-redirects volgen. Niet-geversioneerde Features-verzoeken op `api.3dbag.nl` verwijzen tijdelijk door naar de gearchiveerde **v20250903**-API. Schakel over naar `/latest/features` voor actuele data. Na de overgangsperiode retourneren de oude adressen HTTP 410.


## 2D webservices



### WFS (2D)

De [Web Feature Service](https://www.ogc.org/standards/wfs) (WFS) is een standaard van het Open Geospatial Consortium die beschrijft hoe geografische data via internet opgevraagd, aangemaakt en bewerkt kan worden.

De 3DBAG WFS implementeert **WFS 2.0.0**. Features worden teruggeleverd in **EPSG:28992 (RD New / Amersfoort)**, standaard als GML 3.2, of als **GeoJSON** op verzoek (`outputFormat=application/json`). De service ondersteunt ruimtelijk filteren (`bbox`) en het beperken of pagineren van resultaten (`count`).

Het endpoint vind je op onze [Downloads-pagina](https://3dbag.nl/nl/viewer?download=webservices).

Beschikbare lagen (met hun technische typenamen):

| Laag | Typenaam |
| --- | --- |
| building_multisurface_lod0 | `BAG3D:multisurface` |
| lod12_2d | `BAG3D:lod12` |
| lod13_2d | `BAG3D:lod13` |
| lod22_2d | `BAG3D:lod22` |
| tiles | `BAG3D:tiles` |


Om de WFS-laag correct te filteren in Python, kun je [ons script](https://github.com/3DBAG/3dbag-scripts/blob/main/wfs_filtering.py) raadplegen.

### WMS (2D)

De [Web Map Service](https://www.ogc.org/standards/wms) (WMS) is een standaard van het Open Geospatial Consortium om kaarten als afbeeldingen via internet op te vragen.

De 3DBAG WMS implementeert **WMS 1.3.0** en biedt dezelfde lagen als de WFS (`BAG3D:lod12`, `BAG3D:lod13`, `BAG3D:lod22`, `BAG3D:multisurface`, `BAG3D:tiles`), weergegeven als afbeeldingen in EPSG:28992.

Het endpoint vind je op onze [Downloads-pagina](https://3dbag.nl/nl/viewer?download=webservices).

### 2D webservices in QGIS

[Hier](https://www.youtube.com/watch?v=dWTGOm3Emw4&list=PL4POqt8zsiXFJEEF88f6uAnfuOQSAoG6l) vind je een tutorial over het gebruik van webservices in QGIS, gemaakt door een van onze collega's van de 3D geoinformation-onderzoeksgroep. Op `3:18` in de video zie je hoe je de webservices van de vorige 3DBAG-versie laadt. Het proces is bijna hetzelfde voor de huidige 3DBAG-versie.

Beide services kun je toevoegen via **Layer → Add Layer → Add WFS Layer** en **Add WMS/WMTS Layer**. De data is in EPSG:28992; als je project een ander CRS gebruikt, zorg dan dat on-the-fly reprojectie aan staat.

De video verwijst ook naar de [PDOK services plugin](https://plugins.qgis.org/plugins/pdokservicesplugin/), die erg handig is voor het laden van achtergrondlagen.

## 3D webservices
### 3D Features API

In tegenstelling tot de 2D webservices hierboven levert de 3D Features API 3D-geometrieën. Je kunt er [een enkel gebouw](https://api.3dbag.nl/latest/features/collections/pand/items/NL.IMBAG.Pand.1655100000500568) mee ophalen (met de BAG `identificatie`-code) of [alle gebouwen binnen een bepaalde bounding box](https://api.3dbag.nl/latest/features/collections/pand/items?bbox=75900.011,447000.034,76000.011,447200.034) met alle beschikbare attributen in [CityJSONFeature-objecten](https://www.cityjson.org/specs/2.0.0/#text-sequences-and-streaming-with-cityjsonfeature).

 De 3D Features API retourneert een reeks CityJSONFeature-objecten die met het onderstaande Python-fragment in een [CityJSONSeq](https://www.cityjson.org/cityjsonseq/)-bestand met de extensie `city.jsonl` opgeslagen kunnen worden:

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

Als je je data in CityJSON-formaat nodig hebt, kun je CityJSONSeq naar CityJSON converteren met de tool [cjio](https://github.com/cityjson/cjio) als volgt:

```bash
cat <path-to>output.city.jsonl | cjio stdin save <path-to>output.city.json
```

Let op: voor verzoeken die meer dan 10 gebouwen retourneren, pagineert de 3D Features API de resultaten. We raden aan om [ons script te gebruiken om gepagineerde responses om te zetten naar één CityJSON-bestand](https://github.com/3DBAG/3dbag-scripts/blob/main/api_to_cityjson.py).

De 3D Features API is momenteel niet OGC-compliant, maar het is ons doel om in een latere release volledig compliant te zijn met de [OGC API Features-specificatie](https://ogcapi.ogc.org/features/). Op dit moment is het enige ondersteunde CRS Amersfoort / RD New + NAP-hoogte (EPSG:7415).

Het endpoint van de 3D Features API vind je op onze [Downloads-pagina](https://3dbag.nl/nl/viewer?download=webservices). Meer informatie over de beschikbare API-endpoints staat op de [ingebedde documentatiepagina](https://api.3dbag.nl/latest/features/api.html).

### 3D Tiles

[3D Tiles](https://www.ogc.org/standards/3dtiles/) is een OGC community standaard voor het streamen van enorme heterogene 3D-geospatiale datasets.
We gebruiken 3D Tiles om de gebouwmodellen naar onze 3D Viewer te streamen en stellen dezelfde set 3D Tiles ook beschikbaar voor extern gebruik.

De drie LoDs (LoD1.2, LoD1.3, LoD2.2) worden als aparte tegelsets aangeboden.
De tegelsets zijn beschikbaar op `https://data.3dbag.nl/<version>/cesium3dtiles/<lod>/tileset.json`, waarbij `<version>` de releaseversie is die in de download-URL's gebruikt wordt (bijv. `v20250903`) en `<lod>` `lod12`, `lod13` of `lod22` is. De link naar de tegelsets vind je ook op onze [Downloads-pagina](https://3dbag.nl/nl/viewer?download=webservices).

Het gebruik is momenteel niet beperkt, maar dit kan in de toekomst veranderen.
De [Copyright notice](../../copyright/) is verplicht.

Details van de 3D Tiles:

- Maakt gebruik van [3D Tiles v1.1](https://docs.ogc.org/cs/22-025r4/22-025r4.html).
- De tileset en content CRS is EPSG:4978.
- De content van de tileset is binair glTF (.glb).
- De glTF-assets bevatten metadata-attributen (per gebouw), met behulp van de [EXT_mesh_features](https://github.com/CesiumGS/glTF/tree/3d-tiles-next/extensions/2.0/Vendor/EXT_mesh_features) en [EXT_structural_metadata](https://github.com/CesiumGS/glTF/tree/3d-tiles-next/extensions/2.0/Vendor/EXT_structural_metadata) extensies.
- De gebouwen zijn in een uniforme kleur gekleurd.
- De glTF-bestanden zijn gecomprimeerd, met behulp van de [KHR_mesh_quantization](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Khronos/KHR_mesh_quantization) en [EXT_meshopt_compression](https://github.com/KhronosGroup/glTF/tree/main/extensions/2.0/Vendor/EXT_meshopt_compression) extensies.
- De hoofd-tileset gebruikt _explicit tiling_ en is opgesplitst in meerdere [External tilesets](https://docs.ogc.org/cs/22-025r4/22-025r4.html#core-external-tilesets).

Onze 3D Tiles worden gemaakt met [Tyler](https://github.com/3DGI/tyler).

Hieronder vind je een voorbeeldscript om de 3DBAG 3D Tiles in een Cesium viewer op te nemen.
Merk op dat je `<YOUR CESIUM ION TOKEN>` moet vervangen door je eigen [Cesium Ion access token](https://ion.cesium.com/signup/) en `<VERSION>` door de 3DBAG-releaseversie (bijv. `v20250903`).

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
