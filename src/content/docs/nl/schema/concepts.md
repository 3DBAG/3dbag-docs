---
title: Algemene concepten
---

## Level of Detail (LoD)

Ruimtelijke modellen zijn altijd een abstractie van de werkelijkheid. In 3D GIS geeft het Level of Detail (LoD) van een 3D model aan in welke mate van detail in het model is opgenomen.

Neem bijvoorbeeld een zeer simpel huis met vier hoeken en een puntdak. Een ruwe benadering van dit gebouw is een kubus. Een meer gedetailleerde representatie volgt de exacte (dak)vormen van het huis, waarbij de vlakken afzonderlijk identificeerbaar kunnen zijn, zodat er aanvullende informatie toegekend kan worden aan deze vlakken zoals het oppervlaktype, het materiaal etcetera.

Deze aanvullende labels heten ook wel *semantiek*, en derhalve noemen we gelabelde vlakken **semantische vlakken**. In het geval van gebouwmodellen spreken we bijvoorbeeld over een *grondoppervlak*, *muuroppervlak*, *dakoppervlak*, enzovoort.

In de 3DBAG gebruiken we de zogenaamde [*verfijnde LoD-specificatie*](http://doi.org/10.1016/j.compenvurbsys.2016.04.005), die in de onderstaande figuur getoond wordt.

<figure>
  <img src="/images_common/lodtud.png" />
  <figcaption><b>An improved LOD specification for 3D building models.</b> Filip Biljecki, Hugo Ledoux, and Jantien Stoter. Computers, Environment and Urban Systems, 59: 25–37, 2016. <a href="http://doi.org/10.1016/j.compenvurbsys.2016.04.005">DOI</a></figcaption>
</figure>

Voor de 3DBAG reconstrueren we data op de volgende detailniveaus: 1.2, 1.3 en 2.2, met de gebouwvoetafdruk als LoD0. Merk op dat behalve het verschil in de mate van geometrische details, een belangrijk verschil tussen LoD1 en LoD2 de aanwezigheid van *semantische oppervlakken* is. Deze informatie zorgt er bijvoorbeeld voor dat dak- en muuroppervlakken respectievelijk rood en grijs gevisualiseerd kunnen worden en dat hiermee analyses kunnen worden gedaan. Verder is het verschil tussen LoD1.2 en LoD1.3 dat laatstgenoemde onderscheid maakt tussen significante hoogteverschillen binnen een gebouw, terwijl het gebouw in LoD1.2 een uniforme hoogte heeft.

<!-- difficulties of modelling buildings in different LoDs -->

<!-- highest lod is not always the best -->

## 3D geometrische primitieven

In 2D GIS kan de geometrie van objecten worden gerepresenteerd door *punten*, *lijnen*, *polygonen* en variaties hierop. Er zijn standaarden die regels voorschrijven voor deze primitieven, zodat data probleemloos uitgewisseld kan worden (bijvoorbeeld [Simple Feature Access](https://www.ogc.org/standards/sfa)).

Voor 3D GIS moeten deze geometrische primitieven en de bijbehorende regels uitgebreid worden naar de derde dimensie. De onderstaande figuur geeft een overzicht van de veelgebruikte primitieven in 3D GIS.

<figure>
  <img src="https://val3dity.readthedocs.io/2.6.0/_images/geomprimitives.svg" />
  <figcaption>3D primitieven waar val3dity mee omgaat. Zie: <b>Val3dity: validation of 3D GIS primitives according to the international standards.</b> Hugo Ledoux. Open Geospatial Data, Software and Standards 3 (1), 2018, pp. 1. <a href="http://dx.doi.org/10.1186/s40965-018-0043-x">DOI</a></figcaption>
</figure>

<!-- I am unsure if there is a proper Dutch translation for Solid -->

Voor de 3DBAG is de meest relevante primitief de [Solid](https://val3dity.readthedocs.io/2.6.0/definitions/#solid), aangezien we gebouwmodellen als zodanig beschouwen. Dit onderscheid is belangrijk omdat er andere (striktere) regels voor Solids gelden, ten opzichte van andere 3D primitieven.

:::note[3D primitieven en dataformaten]
    Niet ieder dataformaat ondersteunt de bovengenoemde 3D primitieven. Dat geldt eigenlijk voor al onze exportformaten, behalve CityJSON. Daarom gebruiken we in deze andere formaten de geometrietypes die het meest gelijkwaardig zijn aan Solids. Het GeoPackage heeft bijvoorbeeld geen Solid-type: de LoD0-voetafdrukken worden opgeslagen als 3D MultiPolygons in `building_multisurface_lod0`, terwijl de 3D-modellen worden opgedeeld in hun oppervlakken - elk dak-, muur-, grond- of buitenplafondoppervlak is een 3D Polygon-rij in de `semantics`-laag, met het type in `semantic_type` en de oppervlakattributen. Daar koppelt `geometry_id` een oppervlak aan zijn gebouwdeel en bepalen `primitive_ix`, `shell_ix` en `surface_ix` de positie binnen het solid, zodat het Solid uit zijn oppervlakken kan worden samengesteld. Alle geometrieën zijn in EPSG:7415, met de Z-waarden als NAP-hoogtes.
:::

## Valide 3D geometrieën

De validiteit van geometrieën is belangrijk voor het gebruik van de data in toepassingen. Er zijn standaarden die regels definiëren voor valide 3D objecten. [val3dity](https://val3dity.readthedocs.io/) is een software die 3D primitieven valideert aan de hand van de internationale standaard ISO 19107.

We hebben val3dity in ons proces geïntegreerd, zodat we elk gereconstrueerd 3D-model valideren. De gebouwmodellen worden echter onafhankelijk van elkaar gevalideerd tijdens het reconstructieproces. Daardoor kunnen we geen fouten detecteren in de interactie tussen meerdere modellen (foutcodes boven de 500).

:::note[b3_val3dity_lod12, b3_val3dity_lod13, b3_val3dity_lod22]
    De attributen die beginnen met [`b3_val3dity_`](../attributes/#b3_val3dity_lod12) geven de val3dity foutcodes van een model aan als die er zijn.
:::

<figure>
  <img src="https://val3dity.readthedocs.io/2.6.0/_images/errorcodes.png" />
  <figcaption>val3dity foutcodes. Zie <a href="https://val3dity.readthedocs.io/2.6.0/errors/">de volledige omschrijving van iedere code</a> in de documentatie van val3dity.</figcaption>
</figure>
