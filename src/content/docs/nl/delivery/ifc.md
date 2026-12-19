---
title: IFC
---

[IFC (Industry Foundation Classes)](https://technical.buildingsmart.org/standards/ifc/) is een wereldwijde, open standaard voor het uitwisselen van gegevens over gebouwen en faciliteiten. De standaard wordt veel gebruikt voor Building Information Modeling (BIM) tijdens de ontwerp- en constructiefase.

Sinds 3DBAG-versie 2025.09.03 bieden we een experimentele IFC-versie van de 3DBAG-data aan. De bestanden zijn in IFC4, in het IFC STEP-bestandsformaat (ISO 10303-21) met de extensie `.ifc`.

Elke tegel wordt geleverd als een ZIP-bestand met vier IFC-bestanden, één per LoD: `-0.ifc`, `-1.2.ifc`, `-1.3.ifc` en `-2.2.ifc`. De coördinaten zijn in het [Amersfoort / RD New + NAP-hoogte](https://epsg.io/7415)-coördinatenstelsel (EPSG:7415), gegeorefereerd via `IfcMapConversion`. De BAG- en 3DBAG-attributen staan in de property set `3DBAG_attributes`, en `Pset_BuildingCommon` bevat de algemene gebouwattributen (`BuildingID`, `NumberOfStories` en `YearOfConstruction`).

NB: Om geautomatiseerd meerdere 3DBAG-tegels in IFC-formaat te downloaden, kun je [dit script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py) gebruiken.
