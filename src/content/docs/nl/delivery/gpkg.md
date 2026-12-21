---
title: GeoPackage
---

[GeoPackage](https://www.geopackage.org/) is een open geodataformaat, gebaseerd op [SQLite](https://www.sqlite.org/index.html). Het ondersteunt vectorfeatures, tile matrix sets, attributen en extensies. Het formaat kan gebruikt worden om bepaalde soorten 3D-geometrie op te slaan. Het is breed geadopteerd en kan gebruikt worden in QGIS, ArcGIS en FME.

We bieden per tegel een apart 3DBAG GeoPackage-bestand aan, en daarnaast één groot bestand dat de volledige 3DBAG-dataset bevat. Alle geometrieën zijn in het [Amersfoort / RD New + NAP-hoogte](https://epsg.io/7415)-coördinatenstelsel (EPSG:7415).

NB: Om geautomatiseerd meerdere 3DBAG-tegels in GeoPackage-formaat te downloaden, kun je [dit script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py) gebruiken.

## Lagen

De structuur van het GeoPackage is in deze release veranderd en is niet compatibel met eerdere releases. In plaats van een aparte `pand`-laag, 2D-lagen en één 3D-laag per LoD volgt het bestand nu de structuur van het CityJSON-datamodel: één rij per gebouw en gebouwdeel, één rij per semantisch oppervlak en expliciete hiërarchietabellen. Dit bewaart de semantische oppervlakken, hun attributen (zoals dakhelling, azimut en elevatie) en de objecthiërarchie in één relationeel bestand, en houdt de attribuutnamen consistent over al onze uitvoerformaten. De 2D-lagen zijn niet meer inbegrepen (ze blijven beschikbaar via de 2D webservices, zie [Webservices](../webservices/)); de LoD0-voetafdruk is beschikbaar op `building_multisurface_lod0`.

Elk GeoPackage-bestand heeft de volgende lagen:

| Laag | Geometrie | Inhoud |
| --- | --- | --- |
| `building_multisurface_lod0` | 3D MultiPolygon | De LoD0-voetafdruk van elk gebouw, met alle gebouwattributen. |
| `buildingpart_solid_lod1_2` | - (oppervlakken in `semantics`) | Eén rij per gebouwdeel in LoD1.2. |
| `buildingpart_solid_lod1_3` | - (oppervlakken in `semantics`) | Eén rij per gebouwdeel in LoD1.3. |
| `buildingpart_solid_lod2_2` | - (oppervlakken in `semantics`) | Eén rij per gebouwdeel in LoD2.2. |
| `semantics` | 3D Polygon | Eén rij per semantisch oppervlak, met de geometrie van het oppervlak en de oppervlakattributen. |
| `cityobject_hierarchy` | - | Ouder-kindrelaties tussen city objects. |
| `semantic_hierarchy` | - | Ouder-kindrelaties tussen semantische oppervlakken. |

De gebouwattributen staan op `building_multisurface_lod0`, in kolommen met het voorvoegsel `attribute__` (bijv. `attribute__b3_h_gebouw`). De kolom `cityobject_id` bevat de BAG-identificatie van het gebouw en kan gebruikt worden om de lagen te koppelen. De [attributenpagina](../../schema/attributes/) beschrijft elk attribuut.

De geometrie van het solid staat niet in de `geom`-kolom van de `buildingpart_solid_*`-lagen. In plaats daarvan koppelt `geometry_id` elk gebouwdeel aan de rijen in `semantics`, dat de geometrie van elk afzonderlijk oppervlak bevat. Daar bepalen `primitive_ix`, `shell_ix` en `surface_ix` de positie van het oppervlak binnen het solid, en geeft `semantic_type` het type aan (bijv. `RoofSurface` of `WallSurface`). Oppervlakattributen zoals `attribute__b3_hellingshoek` en `attribute__b3_z_dak_50p` staan ook in `semantics`.

`cityobject_hierarchy` koppelt elk `Building` aan zijn `BuildingPart`(s), terwijl `semantic_hierarchy` semantische oppervlakken aan elkaar koppelt.

### Semantische oppervlakken

In de 3D-modellen draagt elk oppervlak een semantisch label, zoals `RoofSurface`, `WallSurface`, `GroundSurface` of `OuterCeilingSurface`. In het GeoPackage is elk van deze oppervlakken een rij in de `semantics`-laag. De belangrijkste kolommen zijn:

| Kolom | Betekenis |
| --- | --- |
| `cityobject_id` | Het ID van het gebouwdeel waartoe het oppervlak behoort. |
| `geometry_id` | Koppelt het oppervlak aan de rij van zijn gebouwdeel in de `buildingpart_solid_*`-lagen. |
| `semantic_id` | Het ID van het semantische oppervlak. Rijen die het delen behoren tot hetzelfde semantische oppervlak en delen de attributen; `semantic_hierarchy` verwijst naar deze IDs. |
| `primitive_ix` | De index van het oppervlak binnen de geometrische primitief, geteld over al zijn oppervlakken. |
| `solid_ix`, `shell_ix`, `surface_ix` | De positie van het oppervlak in de geneste structuur solid → shell → surface. `solid_ix` is NULL voor een enkel Solid, `shell_ix` is 0 voor de buitenste shell, en `surface_ix` nummert de oppervlakken binnen die shell. |
| `geometry_type`, `geometry_lod` | De geometrische primitief (`Solid`) en de LoD (`1.2`, `1.3` of `2.2`). |
| `semantic_type` | Het type oppervlak, bijv. `RoofSurface`. |
| `geom` | De 3D-geometrie van het oppervlak. |

Voor de meeste 3DBAG-geometrieën is er één Solid met één shell, dus `solid_ix` is NULL, `shell_ix` is 0 en is `primitive_ix` gelijk aan `surface_ix`. De oppervlakattributen (bijv. `b3_z_dak_50p` of `b3_hellingshoek`) worden herhaald op elke rij die hetzelfde `semantic_id` deelt.

De hoogtes op gebouwniveau staan als attributen op `building_multisurface_lod0`; de hoogte van elk dakvlak staat op de afzonderlijke oppervlakken in `semantics`.

<!-- start layers (DO NOT REMOVE THIS MARKER AND DO NOT EDIT THE TEXT BELOW. SEE README.) -->
### `building_multisurface_lod0`

Eén rij per gebouw, inclusief gebouwen zonder 3D-model. Bevat de LoD0-voetafdruk (`MultiSurface`) als geometrie en alle attributen van het gebouw in kolommen met het voorvoegsel `attribute__`. De kolom `cityobject_id` bevat de BAG-identificatie en kan gebruikt worden om de lagen te koppelen.


### `buildingpart_solid_lod1_2`

De gebouwdelen in LoD1.2. De geometrie van elk oppervlak staat in `semantics`; `geometry_id` koppelt een gebouwdeel aan zijn oppervlakken.


### `buildingpart_solid_lod1_3`

De gebouwdelen in LoD1.3. De geometrie van elk oppervlak staat in `semantics`; `geometry_id` koppelt een gebouwdeel aan zijn oppervlakken.


### `buildingpart_solid_lod2_2`

De gebouwdelen in LoD2.2. De geometrie van elk oppervlak staat in `semantics`; `geometry_id` koppelt een gebouwdeel aan zijn oppervlakken.


### `semantics`

Eén rij per semantisch oppervlak van de LoD1.2-, LoD1.3- en LoD2.2-modellen, met de geometrie van het oppervlak, het type (`semantic_type`), de LoD (`geometry_lod`) en de oppervlakattributen (bijv. `b3_z_dak_50p`, `b3_hellingshoek` en de overbouwattributen). `geometry_id` koppelt een oppervlak aan zijn gebouwdeel, en `primitive_ix`, `shell_ix` en `surface_ix` bepalen de positie binnen het solid.


### `cityobject_hierarchy`

Ouder-kindrelaties tussen city objects: elk `Building` is gekoppeld aan zijn `BuildingPart`(s).


### `semantic_hierarchy`

Ouder-kindrelaties tussen semantische oppervlakken.

<!-- end layers (DO NOT REMOVE THIS MARKER) -->

## Importeren naar PostgreSQL

Het GeoPackage kan direct in een PostgreSQL-database met [PostGIS](https://postgis.net/) geïmporteerd worden, met behulp van [GDAL](https://gdal.org) en meer specifiek de [ogr2ogr](https://gdal.org/programs/ogr2ogr.html)-tool:

```sh
psql -d postgres -c 'CREATE DATABASE 3dbag;'
psql -d 3dbag -c 'CREATE EXTENSION postgis;'
ogr2ogr -f PostgreSQL PG:"dbname=3dbag" 8-908-556.gpkg -lco SPATIAL_INDEX=NONE -gt 65536
```

Alle lagen worden als aparte tabellen geïmporteerd, met de 3D-geometrieën als PostGIS-geometrieën in EPSG:7415.

Als alternatief kun je de lagen met QGIS importeren: open `Database` -> `DB Manager`, maak verbinding met je PostGIS-database en gebruik `Laag/bestand importeren`. Het geometrietype eerst converteren is niet meer nodig, omdat het geometrietype binnen elke laag al uniform is.

## GeoPackage data dump bestand
Bij het werken met de gecomprimeerde GeoPackage-bestanden is het niet strikt nodig ze uit te pakken.
GDAL ondersteunt [virtuele bestandssystemen](https://gdal.org/en/stable/user/virtual_file_systems.html#vsigzip-gzipped-file), waarmee de inhoud van de gecomprimeerde .gpkg benaderd kan worden zonder het bestand eerst uit te pakken.
Het GeoPackage met de volledige 3DBAG (het data dump bestand) is gecomprimeerd met gzip (`.gpkg.gz`), wat GDAL leest via het `/vsigzip/` virtuele bestandssysteem.
Let op: gzip ondersteunt geen random access, dus bewerkingen die door het bestand moeten zoeken kunnen langzamer zijn dan op een uitgepakt bestand.

Een voorbeeld van een GDAL-commando om het gecomprimeerde Nederlandse GeoPackage te benaderen:

`ogrinfo -so -al /vsigzip/3dbag_nl.gpkg.gz`

De gecomprimeerde GeoPackage-bestanden kunnen direct in een PostgreSQL-database geïmporteerd worden met [GDAL](https://gdal.org) en meer specifiek de [ogr2ogr](https://gdal.org/programs/ogr2ogr.html)-tool. Hier is een voorbeeld:

```sh
PG_USE_COPY=YES OGR_TRUNCATE=YES ogr2ogr -gt 65536 -lco SPATIAL_INDEX=NONE -f PostgreSQL PG:"dbname=<DATABASE> port=<PORT> host=<HOST> user=<USER> active_schema=<SCHEMA> password=<PASSWORD>" "/vsigzip/3dbag_nl.gpkg.gz"
```

## GeoPackage in 3D in QGIS

Bij het openen van een 3DBAG-bestand in QGIS (door het bestand te slepen of via `Layer` -> `Add Layer` -> `Add Vector Layer...`) kun je kiezen welke lagen je importeert.

Om de data in 3D te bekijken (stappen voor QGIS 3.44, exacte stappen kunnen per versie verschillen):

1. Open de 3D-weergave met `View` -> `3D Map Views` -> `New 3D Map View`.
2. Open de `Layer Properties` van de laag die je wilt zien. Ga naar de `3D View`-tab, vink `Enable 3D Renderer` aan en laat de renderer op `Single Symbol` staan.
<figure>
  <a href="/images_common/gpkg.png">
    <img src="/images_common/gpkg.png" width="400" />
  </a>
  <figcaption>De tab in de Layer Properties met de instellingen voor de 3D Map View.</figcaption>
</figure>

3. Stel voor de 3DBAG-data `Altitude clamping` in op `Absolute`, zodat de Z-waarden (NAP-elevaties) gebruikt worden in plaats van de terreinhoogte, en zet `Extrusion` op `0`, omdat de geometrie al hoogte bevat.
4. Klik in de 3D-weergave op `Zoom Full` om de data in beeld te brengen. Sleep met de linkermuisknop om te pannen, met de middelste knop om te kantelen en te roteren, en scroll om te zoomen.
<figure>
  <a href="/images_common/gpkg2.png">
    <img src="/images_common/gpkg2.png" />
  </a>
  <figcaption>Een deel van de 3DBAG-data in GeoPackage-formaat. Bovenaan de 3D Map View en links de attributen.</figcaption>
</figure>

De lagen `buildingpart_solid_*` bevatten geen geometrie, dus gebruik `semantics` om de 3D-oppervlakken (daken, muren en grondvlakken) te bekijken, en `building_multisurface_lod0` voor de voetafdrukken en attributen.

`semantics` bevat de oppervlakken van alle LoDs samen (LoD1.2, LoD1.3 en LoD2.2), te onderscheiden met de kolom `geometry_lod`. De 3D-weergave toont elke zichtbare laag met 3D-rendering ingeschakeld, dus verberg de voetafdruklaag als je alleen de gebouwoppervlakken wilt zien.

Om één LoD te bekijken, filter je de `semantics`-laag:

1. Klik met de rechtermuisknop op de laag in het paneel `Layers` en kies `Filter...`, of open `Layer Properties` -> `Source` en klik op `Query Builder`.
2. Voer een expressie in, bijvoorbeeld `"geometry_lod" = '2.2'`.
3. Klik op `OK`. Alleen de overeenkomende oppervlakken worden getekend, in 2D en in 3D.

Je kunt voorwaarden combineren, bijvoorbeeld om alleen de LoD2.2-daken te zien:

`"geometry_lod" = '2.2' AND "semantic_type" = 'RoofSurface'`
