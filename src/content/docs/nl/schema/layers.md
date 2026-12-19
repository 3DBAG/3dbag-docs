---
title: Datalagen
---

![3dbag_layers](../images/3d_bag_layers_nl.png)

De bovenstaande figuur laat het verband zien tussen een gebouw in het echt en hoe het in de 3DBAG gemodelleerd is.
De BAG modelleert gebouwen in 2D als de grootste omtrek, gezien vanaf boven. Dat komt neer op een enkele 2D-polygoon per gebouw, zoals de zwarte polygoon in de figuur. Daarom kan het **BAG-polygoon** ook delen van het gebouw bevatten die onder het maaiveld liggen.

Om een nauwkeurig model te maken van de <span style="color:#24a1c8ff">**bovengrondse**</span> delen van een gebouw, snijden we de <span style="color:#ff0000ff">**ondergrondse**</span> delen van het BAG-polygoon af. We beschouwen alleen de delen boven het maaiveld, omdat we geen gegevens hebben over de 3D-omvang van de delen onder het maaiveld.

Van de bovengrondse delen genereren we vervolgens de 3D-modellen in LoD1.2, 1.3 en 2.2. Daarnaast wordt de gebouwvoetafdruk als LoD0-laag aangeboden, samen met de gebouwattributen.

:::note[b3_kas_warenhuis]
    In het geval van kassen en grote magazijnen snijden we geen delen van het BAG-model af en nemen we de polygoon zoals die is, en genereren we alleen een LoD1.1-blokmodel. Zulke gebouwen hebben dus alleen een LoD1.1-model en zijn gemarkeerd met de attribuutwaarde [`b3_kas_warenhuis`](../attributes/#b3_kas_warenhuis)` = true`.
:::

Een BAG-object (een *feature*) kan afhankelijk van de representatie meerdere geometrie-delen hebben.

Sommige gebouwen hebben meerdere niet-verbonden bovengrondse delen, terwijl ze bijvoorbeeld via een ondergrondse garage aan elkaar verbonden zijn. In zulke gevallen kan [`b3_pand_deel_id`](../attributes/#b3_pand_deel_id) deze delen binnen dezelfde feature identificeren.

De onderstaande figuur illustreert de relatie tussen de **feature** en de verschillende bovengrondse geometrie-delen.

<img src="/images_common/3d_bag_layers_reference.png" alt="3dbag_ref" width="100%" />


## Berekening van hoogtewaarden

Elk gebouw in de 3DBAG heeft één maaiveldhoogte (`b3_z_maaiveld`) en één of meer dakhoogtes (`b3_z_dak_*`). Alle hoogtes zijn gegeven in RD/NAP (EPSG:7408, onderdeel van EPSG:7415).

De maaiveldhoogte wordt bepaald als het 5e hoogtepercentiel van alle AHN-maaiveldpunten binnen een straal van 4 meter rond het BAG-polygoon van een gebouw.

De dakhoogtes ([`b3_z_dak_*`](../attributes/#b3_z_dak_50p)) van een gebouw zijn gebaseerd op het meest gedetailleerde gereconstrueerde 3D-model (LoD2.2). Per dakvlak berekenen we altijd het 0e (minimum), 50e (mediaan), 70e en 100e (maximum) percentiel. [`b3_z_dak_50p`](../attributes/#b3_z_dak_50p) betekent bijvoorbeeld de mediaanhoogte van het dakvlak.

### Hoogtes in de lagen
De hoogtes op gebouwniveau worden als attributen op de gebouwlaag (`building_multisurface_lod0`) opgeslagen. De hoogte van elk dakvlak wordt ook op de afzonderlijke oppervlakken in de `semantics`-laag opgeslagen.

:::note[Hoogte aflezen in de 3D webviewer]
    Als je op een gebouw in onze 3D webviewer klikt, zie je linksonder in het scherm een hoogtewaarde. Dit is de hoogte van het gebouw op de geklikte locatie, gemeten vanaf de basis van het gebouw, dus `b3_z_maaiveld` is hier al van afgetrokken.
:::

:::note[2D-lagen]
    De 2D-projectielagen (`lod12`, `lod13` en `lod22`) zijn alleen beschikbaar via de 2D webservices (WFS en WMS), zie [Webservices](../../delivery/webservices/). Het GeoPackage bevat alleen 3D-geometrie.
:::

<!-- start layers (DO NOT REMOVE THIS MARKER AND DO NOT EDIT THE TEXT BELOW. SEE README.) -->
## `building_multisurface_lod0`

De LoD0-voetafdruk (`MultiSurface`) van elk gebouw, met alle attributen van het gebouw. De kolom `cityobject_id` bevat de BAG-identificatie en kan gebruikt worden om de lagen te koppelen. Attributen staan in kolommen met het voorvoegsel `attribute__`.


## `buildingpart_solid_lod1_2`

De gebouwdelen in LoD1.2. De geometrie van elk oppervlak staat in `semantics`; `geometry_id` koppelt een gebouwdeel aan zijn oppervlakken.


## `buildingpart_solid_lod1_3`

De gebouwdelen in LoD1.3. De geometrie van elk oppervlak staat in `semantics`; `geometry_id` koppelt een gebouwdeel aan zijn oppervlakken.


## `buildingpart_solid_lod2_2`

De gebouwdelen in LoD2.2. De geometrie van elk oppervlak staat in `semantics`; `geometry_id` koppelt een gebouwdeel aan zijn oppervlakken.


## `semantics`

Eén rij per semantisch oppervlak van de 3D-modellen, met de geometrie van het oppervlak, het type (`semantic_type`) en de oppervlakattributen (bijv. `b3_z_dak_50p` en `b3_hellingshoek`). `geometry_id` koppelt een oppervlak aan zijn gebouwdeel, en `primitive_ix`, `shell_ix` en `surface_ix` bepalen de positie binnen het solid.


## `cityobject_hierarchy`

Ouder-kindrelaties tussen city objects: elk `Building` is gekoppeld aan zijn `BuildingPart`(s).


## `semantic_hierarchy`

Ouder-kindrelaties tussen semantische oppervlakken.

<!-- end layers (DO NOT REMOVE THIS MARKER) -->
