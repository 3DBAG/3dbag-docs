---
title: CityJSON
---

[CityJSON](https://www.cityjson.org/) is een open bestandsformaat voor het verspreiden van 3D-stadsmodellen (ook wel digital twins genoemd) en een JSON-codering van het [CityGML](https://www.ogc.org/standards/citygml)-datamodel. CityJSON is bezig een [community standard](https://www.ogc.org/standards/community) te worden van het Open Geospatial Consortium.

De CityJSON-specificatie schrijft voor hoe je de 3D-geometrie én de semantiek van veelvoorkomende objecten in een stad opslaat, bijvoorbeeld gebouwen, vegetatie, wegen, waterlichamen en bruggen. Daardoor is het datamodel uitermate geschikt voor ruimtelijke analyse.

De drie leidende principes van het formaat zijn compactheid, eenvoud en gebruiksgemak voor softwareontwikkeling. CityJSON-bestanden zijn ongeveer zes keer kleiner dan CityGML-bestanden dankzij de JSON-codering. Bovendien bestaan er al [verscheidene open-source tools die met CityJSON werken](https://www.cityjson.org/software/). Een aantal daarvan lichten we hieronder toe. Probeer ze uit!

## In 3DBAG

De CityJSON-bestanden van de 3DBAG worden per tegel geleverd en bevatten alle [3D lagen](../../schema/layers/) (LoD1.2, LoD1.3, LoD2.2). De coördinaten zijn in het [Amersfoort / RD New + NAP-hoogte](https://epsg.io/7415)-coördinatenstelsel (EPSG:7415).

Elk bestand bevat `Building`-objecten, één per BAG-pand, en `BuildingPart`-kinderen. Een `Building` bevat de LoD0-voetafdruk als een `MultiSurface` en alle [attributen](../../schema/attributes/) die op het hele gebouw van toepassing zijn; de 3D-geometrieën (LoD1.2, LoD1.3, LoD2.2) staan in de `BuildingPart`s als `Solid`-objecten met semantiek (bijv. `RoofSurface`, `WallSurface`, `GroundSurface`). Object-ID's zijn de sleutels van het `CityObjects`-woordenboek: een `Building` gebruikt de BAG-pandidentificatie (bijv. `NL.IMBAG.Pand.0168100000201055`) en zijn delen voegen een suffix toe (bijv. `NL.IMBAG.Pand.0168100000201055-0`). Wanneer er geen 3D-model kon worden gegenereerd (`b3_extrusie` is `skip`), bevat de `Building` alleen de LoD0-voetafdruk.

NB: Om geautomatiseerd meerdere 3DBAG-tegels in CityJSON-formaat te downloaden, kun je [dit script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py) gebruiken.

## Viewers

[CJLoupe](https://3dgi.github.io/CJLoupe/) is een webviewer voor het inspecteren van CityJSONL-bestanden, met ondersteuning voor val3dity-annotaties.

[Ninja](https://ninja.cityjson.org/) is een drag-and-drop webapplicatie voor het visualiseren en bewerken van CityJSON-bestanden.

Op macOS kan [azul](https://github.com/tudelft3d/azul) verschillende formaten visualiseren, waaronder CityJSON.

<figure>
  <a href="/images_common/ninja.png">
    <img src="/images_common/ninja.png" />
  </a>
  <figcaption>Een 3DBAG tegel gevisualiseerd met ninja.</figcaption>
</figure>

<figure>
  <a href="/images_common/azul.png">
    <img src="/images_common/azul.png" />
  </a>
  <figcaption>Een 3DBAG tegel gevisualiseerd met azul.</figcaption>
</figure>

## QGIS CityJSON Loader plugin

Met de [CityJSON Loader-plugin](https://github.com/cityjson/cityjson-qgis-plugin) kun je CityJSON-bestanden in QGIS 3 laden en ze in 3D bekijken. Je opent de 3D-weergave via `View` -> `3D Map Views` -> `New 3D Map View`.

<figure>
  <a href="/images_common/qgis.png">
    <img src="/images_common/qgis.png" />
  </a>
  <figcaption>Een 3DBAG tegel geopend in QGIS, met de 3D Map View boven en de features in 2D onder.</figcaption>
</figure>

## cjio

[cjio](https://github.com/cityjson/cjio) is een tool met een command-line-interface om met CityJSON-bestanden te werken. Je kunt er bijvoorbeeld informatie over de inhoud van een bestand mee opvragen, bestanden opdelen of samenvoegen, of ze naar andere formaten converteren.

Om alle attributen (en meer) van een 3DBAG-bestand weer te geven:

```shell
cjio <tegel-ID>.city.json info --long
```

Om alleen de LoD2.2 uit een 3DBAG-bestand te halen:

```shell
cjio <tegel-ID>.city.json lod_filter 2.2 save out.json
```

Een tegel subsetten op begrenzingsbox (in RD-coördinaten):

```shell
cjio <tegel-ID>.city.json subset --bbox 265742 475331 267000 476600 save subset.json
```
