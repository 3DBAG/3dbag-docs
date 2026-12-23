---
title: Wavefront OBJ
---

[Wavefront OBJ](http://paulbourke.net/dataformats/obj/) is een open bestandsformaat voor 3D graphics. Het bevat dus geen attributen van de 3DBAG gebouwen, maar uitsluitend de geometrieën. Het is voornamelijk beschikbaar voor het integreren van de 3DBAG data in 3D CAD software (waar mogelijk conversie van de data voor benodigd is) en software voor 3D-modellering (bijvoorbeeld [Blender](https://www.blender.org/)).

De OBJ-bestanden van de 3DBAG bevatten alleen de 3D geometrieën en [elke 3D laag](../../schema/layers/) is opgeslagen in een apart bestand. Per tegel zijn er drie OBJ-bestanden, gecomprimeerd in één ZIP-bestand: `{tile}-lod12.obj`, `{tile}-lod13.obj` en `{tile}-lod22.obj`. De object-coördinaten zijn in het [Amersfoort / RD New + NAP-hoogte](https://epsg.io/7415) coördinatenstelsel.

NB: In de nieuwste release bevat de OBJ-output geen materiaalkleuren (er wordt geen `.mtl`-bestand meegeleverd). Dit is een bekend probleem.

NB: Om geautomatiseerd meerdere 3DBAG-tiles in OBJ-formaat te downloaden, kun je [dit script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py) gebruiken.

## Blender

<figure>
  <a href="/images_common/blender.png">
    <img src="/images_common/blender.png" />
  </a>
  <figcaption>Een 3DBAG tegel in OBJ-formaat geopend in Blender.</figcaption>
</figure>

OBJ kan makkelijk geïmporteerd worden in Blender. Overigens is er ook een [CityJSON plugin](https://github.com/cityjson/Up3date) beschikbaar.

Omdat de bestanden werkelijke (en dus grote) coördinaten bevatten en niet gecentreerd zijn rondom de origin (0, 0, 0) in Blender zie je in eerste instantie dat de objecten flikkeren. Het is daarom een goed idee om ze te verplaatsen naar het midden van de scene.

<figure>
  <a href="/images_common/blender2.png">
    <img src="/images_common/blender2.png" width="600" />
  </a>
</figure>

Kies bij het importeren van de data voor `Z Up` zodat het model juist georiënteerd wordt. Om het makkelijker te maken kan je ook `Split by Object` uitzetten, zodat alle gebouwen als één object geladen worden. Je kunt na het importeren de camera focussen op het model door het te selecteren in `Scene Collection` rechts op het scherm, en vervolgens op `.` op het numpad te drukken (de normale `.` op het toetsenbord werkt niet).

<figure>
  <a href="/images_common/blender3.png">
    <img src="/images_common/blender3.png" width="450" />
  </a>
</figure>

Selecteer vervolgens het object (of alle individuele objecten als je ze op die manier ingeladen hebt) en druk op Tab om de Edit Mode te openen. Klik op het pijltje dat gemarkeerd is in bovenstaande screenshot...

<figure>
  <a href="/images_common/blender4.png">
    <img src="/images_common/blender4.png" width="300" />
  </a>
</figure>

En verander X en Y naar 0. Druk wederom op `.` op het numpad om de camera weer te focussen op het model.
