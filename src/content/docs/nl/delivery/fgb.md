---
title: FlatGeobuf
---

[FlatGeobuf](https://flatgeobuf.org/) is een performant binair bestandsformaat voor geografische data. We maken de tegelindex voor iedere 3DBAG-release in dit formaat beschikbaar als `tile_index.fgb`.

De tegelindex bevat één polygoonfeature per 3DBAG-tegel, in het [Amersfoort / RD New](https://epsg.io/28992)-coördinatenstelsel (EPSG:28992). Naast de tegel-ID en de voetafdruk bevat elke feature een link naar de downloadbare bestanden van elk formaat en de bijbehorende checksums, zodat je de data per tegel kunt vinden, downloaden en verifiëren.

| Veld | Beschrijving |
| --- | --- |
| `tile_id` | De identificatie van de tegel. |
| `has_cityjson`, `has_gpkg`, `has_ifc`, `has_obj` | Of dit formaat voor de tegel beschikbaar is. |
| `cj_download`, `cj_sha256` | Download-URL en SHA-256-checksum van het CityJSON-bestand. |
| `gpkg_download`, `gpkg_sha256` | Download-URL en SHA-256-checksum van het GeoPackage-bestand. |
| `obj_download`, `obj_sha256` | Download-URL en SHA-256-checksum van het OBJ-bestand. |
| `ifc_download`, `ifc_sha256` | Download-URL en SHA-256-checksum van het IFC-bestand. |

## QGIS
Je kunt de FlatGeobuf-tegelindex direct inladen in QGIS met de URL die je op de 3DBAG-downloadpagina vindt. Het is niet nodig het bestand te downloaden. Ga naar `Layer > Add layer > Add Vector Layer`. Selecteer voor `Source type` de optie `HTTP(S),cloud,etc.`, plak de URL in het URI-veld en klik op de 'Add'-knop.
