---
title: Datamodellering
---

![3dbag_layers](../images/3d_bag_layers_nl.png)

De bovenstaande figuur laat het verband zien tussen een gebouw in het echt en hoe het in de 3DBAG gemodelleerd is. De [BAG](../../overview/sources/#bag) modelleert gebouwen op basis van hun grootste omtrek, gezien vanaf boven, inclusief ondergrondse structuren. Daarom kan het **BAG-polygoon** ook delen van het gebouw bevatten die onder het maaiveld liggen, zoals in de figuur te zien is.

Om een nauwkeurig model te maken van de <span style="color:#24a1c8ff">**bovengrondse**</span> delen van een gebouw, snijden we de <span style="color:#ff0000ff">**ondergrondse**</span> delen van het BAG-polygoon af. Dat baseren we op de [AHN-data](../../overview/sources/#ahn): waar het BAG-polygoon overlapt met AHN-punten die als grond geclassificeerd zijn, wordt het overlappende deel als ondergronds beschouwd en afgesneden.

Van de bovengrondse delen genereren we vervolgens de 3D-modellen in LoD1.2, 1.3 en 2.2. De gebouwvoetafdrukken worden in de meeste formaten als een LoD0-laag aangeboden, of in de `building_multisurface_lod0`-laag in het GeoPackage. Door dit afsnijden van ondergrondse delen zijn de 3DBAG-voetafdrukken niet identiek aan de BAG-polygonen.

:::note[b3_kas_warenhuis]
In het geval van kassen en grote magazijnen snijden we geen delen van het BAG-model af en nemen we de polygoon zoals die is, en genereren we alleen een LoD1.1-blokmodel. Zulke gebouwen hebben dus alleen een LoD1.1-model. Dit model is beschikbaar in alle LoD-lagen van 3DBAG en het gebouw is gemarkeerd met de attribuutwaarde [`b3_kas_warenhuis`](../attributes/#b3_kas_warenhuis)` = true`.
:::

Gebouwen waarvoor geen 3D-model kon worden gegenereerd (`b3_extrusie` = `skip`) zijn toch opgenomen in de LoD0-laag, met alleen hun voetafdruk en attributen. Het attribuut [`b3_extrusie`](../attributes/#b3_extrusie) legt vast welke methode voor elk gebouw is gebruikt.

Een BAG-object (een *feature*) kan afhankelijk van de representatie meerdere geometrie-delen hebben.

Sommige gebouwen hebben meerdere niet-verbonden bovengrondse delen, terwijl ze bijvoorbeeld via een ondergrondse garage aan elkaar verbonden zijn. In 3DBAG wordt elk deel gemodelleerd als een apart `BuildingPart` met een eigen `cityobject_id`, gekoppeld aan het `Building` waar het bij hoort. Het `cityobject_id` is gebaseerd op de pand-id uit de BAG, met het suffix `-<int>` dat het nummer van het `BuildingPart` aangeeft. Elke geometrie die bij het `BuildingPart` hoort, heeft een eigen `geometry_id`.

De onderstaande figuur illustreert de relatie tussen de **feature** en de verschillende bovengrondse geometrie-delen.

<img src="/images_common/3d_bag_layers_reference.png" alt="3dbag_ref" width="100%" />


## Overbouw

Een overbouw, zoals een doorgang onder een gebouw, is een deel van een gebouw dat boven een open ruimte op maaiveldniveau uitsteekt.

Overbouw wordt afgeleid uit het verschil tussen twee brondatasets: de [BAG](../../overview/sources/#bag) modelleert de grootste omtrek van het gebouw gezien vanaf boven, inclusief overbouwende delen, terwijl de [BGT](../../overview/sources/#bgt) de voetafdruk op maaiveldniveau bevat - de grens van het gebouw waar het de grond raakt. Waar de BAG-omtrek buiten de BGT-voetafdruk valt, overspant het gebouw open ruimte op maaiveldniveau.

De vrije hoogte onder een overbouw wordt gemeten met straat-lidar waar beschikbaar (in Amsterdam, geleverd door de gemeente Amsterdam); elders wordt een conservatieve schatting van 2,4 m gebruikt. Het attribuut [`b3_overbouw_hoogtebron`](../attributes/#b3_overbouw_hoogtebron) legt vast welke bron is gebruikt, [`b3_overbouw_betrouwbaarheidsscore`](../attributes/#b3_overbouw_betrouwbaarheidsscore) geeft een betrouwbaarheidsscore voor de geschatte plafondhoogte, en [`b3_overbouw_is_doorgang`](../attributes/#b3_overbouw_is_doorgang) geeft aan of de overbouw een doorgang is met meer dan één buitenopening. Op gebouwniveau geeft [`b3_bevat_overbouw`](../attributes/#b3_bevat_overbouw) aan of een gebouw ten minste één overbouw heeft.

Overbouw wordt gemodelleerd in LoD2.2: de onderkant van een overbouw is een semantisch oppervlak van het type `OuterCeilingSurface`. Overbouwen zijn niet zichtbaar in de 2D-lagen, omdat die projecties van de dakvlakken zijn, maar ze kunnen wel bekeken worden via de semantische oppervlakken, bijvoorbeeld door de `semantics`-laag te filteren op `semantic_type = 'OuterCeilingSurface'`.

![3dbag_overhangs](../images/3d_bag_overhangs_nl.png)


## Berekening van hoogtewaarden

Elk gebouw in de 3DBAG heeft één maaiveldhoogte (`b3_z_maaiveld`) en één of meer dakhoogtes (`b3_z_dak_*`). Alle hoogtes zijn gegeven in RD/NAP (EPSG:7408, onderdeel van EPSG:7415).

De maaiveldhoogte wordt bepaald als het 5e hoogtepercentiel van alle AHN-maaiveldpunten binnen een straal van 4 meter rond het BAG-polygoon van een gebouw.

De dakhoogtes ([`b3_z_dak_*`](../attributes/#b3_z_dak_50p)) van een gebouw zijn gebaseerd op het meest gedetailleerde gereconstrueerde 3D-model (LoD2.2). Per dakvlak berekenen we altijd het 0e (minimum), 50e (mediaan), 70e en 100e (maximum) percentiel. [`b3_z_dak_50p`](../attributes/#b3_z_dak_50p) betekent bijvoorbeeld de mediaanhoogte van het dakvlak.

:::note[Hoogte aflezen in de 3D webviewer]
Als je op een gebouw in onze 3D webviewer klikt, zie je linksonder in het scherm een hoogtewaarde. Dit is de hoogte van het gebouw op de geklikte locatie, gemeten vanaf de basis van het gebouw, dus `b3_z_maaiveld` is hier al van afgetrokken.
:::
