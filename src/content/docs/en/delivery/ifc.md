---
title: IFC
---

[IFC (Industry Foundation Classes)](https://technical.buildingsmart.org/standards/ifc/) is a global, open standard for sharing building and facility data. It is widely used for Building Information Modelling (BIM) during the design and construction phases.

Since 3DBAG version 2025.09.03 we offer an experimental IFC version of the 3DBAG data. The files are provided in IFC4, in the IFC STEP-file format (ISO 10303-21) with the `.ifc` extension.

Each tile is delivered as a ZIP file with four IFC files, one per LoD: `-0.ifc`, `-1.2.ifc`, `-1.3.ifc` and `-2.2.ifc`. The coordinates are in the [Amersfoort / RD New + NAP height](https://epsg.io/7415) coordinate reference system (EPSG:7415), georeferenced through `IfcMapConversion`. The BAG and 3DBAG attributes are stored in the `3DBAG_attributes` property set, and `Pset_BuildingCommon` contains the common building attributes (`BuildingID`, `NumberOfStories` and `YearOfConstruction`).

Note: To automatically download multiple 3DBAG tiles in IFC format, please refer to [this script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py).
