---
title: Algemene concepten
---

## Level of Detail (LoD)

Alle ruimtelijke modellen zijn een abstractie van de werkelijkheid. Sommige liggen dichter bij de werkelijkheid dan andere. In 3D GIS beschrijft het Level of Detail (LoD) van een 3D-model de hoeveelheid detail die in het model is vastgelegd, hoewel een hoog LoD nog steeds een onnauwkeurige benadering van de werkelijkheid kan zijn.
Neem bijvoorbeeld een heel eenvoudig gebouw met vier hoeken en een zadeldak. Een zeer ruwe benadering van dit gebouw zou een kubus zijn, terwijl we aan de andere kant individuele oppervlakken in het model kunnen hebben die de vorm van het gebouw exact volgen, elk gelabeld met aanvullende informatie zoals oppervlaktype, materiaal enz.

Hogere LoDs (LoD2 en hoger) kunnen de oppervlakken van het model labelen op basis van hun functie in het echte object.
Deze labels noemen we *semantiek*, en daarom noemen we de gelabelde oppervlakken **semantische oppervlakken**. In het geval van gebouwmodellen kunnen we bijvoorbeeld een *grondoppervlak*, *muuroppervlak*, *dakoppervlak* enz. identificeren.

In de 3DBAG gebruiken we de zogenaamde [*verfijnde LoD-specificatie*](http://doi.org/10.1016/j.compenvurbsys.2016.04.005), zoals weergegeven in de onderstaande figuur.

<figure>
  <img src="/images_common/lodtud.png" />
  <figcaption><b>An improved LOD specification for 3D building models.</b> Filip Biljecki, Hugo Ledoux, and Jantien Stoter. Computers, Environment and Urban Systems, 59: 25–37, 2016. <a href="http://doi.org/10.1016/j.compenvurbsys.2016.04.005">DOI</a></figcaption>
</figure>

Voor de 3DBAG zijn de relevante LoDs 1.2, 1.3 en 2.2, waarbij de gebouwvoetafdruk als LoD0 wordt geleverd. Merk op dat, afgezien van de hoeveelheid geometrisch detail, het belangrijkste verschil tussen LoD1 en LoD2 de aanwezigheid van *semantische oppervlakken* is, zodat bijvoorbeeld dakoppervlakken rood en muuroppervlakken grijs gekleurd kunnen worden. Verder is het verschil tussen LoD1.2 en LoD1.3 dat LoD1.3 onderscheid maakt tussen significante hoogteverschillen binnen één gebouw, terwijl in het geval van LoD1.2 het hele model een uniforme hoogte heeft.

<!-- difficulties of modelling buildings in different LoDs -->

<!-- highest lod is not always the best -->

## 3D geometrische primitieven

In 2D GIS kan de geometrie van objecten worden weergegeven door *punten*, *lijnen*, *polygonen* en variaties daarop. Er zijn standaarden die regels voorschrijven voor deze primitieven, zodat data op een interoperabele manier uitgewisseld kan worden (bijv. [Simple Feature Access](https://www.ogc.org/standards/sfa)).

In 3D GIS moeten de geometrische primitieven en hun regels uitgebreid worden naar de derde dimensie, zodat hun interacties op een betekenisvolle manier beschreven kunnen worden. De onderstaande figuur geeft een overzicht van de veelgebruikte primitieven in 3D GIS.

<figure>
  <img src="https://val3dity.readthedocs.io/2.6.0/_images/geomprimitives.svg" />
  <figcaption>3D primitieven waar val3dity mee omgaat. Zie: <b>Val3dity: validation of 3D GIS primitives according to the international standards.</b> Hugo Ledoux. Open Geospatial Data, Software and Standards 3 (1), 2018, pp. 1. <a href="http://dx.doi.org/10.1186/s40965-018-0043-x">DOI</a></figcaption>
</figure>

Voor de 3DBAG is de meest relevante primitief de [Solid](https://val3dity.readthedocs.io/2.6.0/definitions/#solid), aangezien we de gebouwmodellen in ons proces als Solids behandelen. Dit onderscheid is belangrijk vanwege de (striktere) regels die voor Solids gelden, vergeleken met andere 3D primitieven.

:::note[3D primitieven en dataformaten]
Niet ieder dataformaat ondersteunt de bovengenoemde 3D primitieven. Dat geldt eigenlijk voor al onze exportformaten, behalve CityJSON. Daarom gebruiken we in dergelijke formaten de geometrietypes die het dichtst bij Solids komen. In het GeoPackage worden de LoD0-voetafdrukken bijvoorbeeld opgeslagen als 3D MultiPolygons (MultiPolygonZ), en de oppervlakken van de 3D-modellen als 3D Polygons (PolygonZ) in de `semantics`-laag.
:::

## Valide 3D geometrieën

Het hebben van valide geometrieën is belangrijk voor het gebruik van de data in verschillende toepassingen. Standaarden helpen een gemeenschappelijke set regels te definiëren waaraan zowel dataproducenten als -consumenten zich kunnen houden bij het werken met data. [val3dity](https://val3dity.readthedocs.io/2.6.0/) is software die 3D primitieven valideert volgens de internationale standaard ISO 19107.

We hebben val3dity in ons proces geïntegreerd, zodat we elk gereconstrueerd 3D-model valideren. De gebouwmodellen worden echter onafhankelijk van elkaar gevalideerd tijdens het reconstructieproces. Daardoor kunnen we geen fouten detecteren in de interactie tussen meerdere modellen (foutcodes boven de 500).

:::note[b3_val3dity_lod12, b3_val3dity_lod13, b3_val3dity_lod22]
De attributen die beginnen met [`b3_val3dity_`](../attributes/#b3_val3dity_lod12) geven de val3dity foutcodes van een model aan als die er zijn.
:::

<figure>
  <img src="https://val3dity.readthedocs.io/2.6.0/_images/errorcodes.png" />
  <figcaption>val3dity foutcodes. Zie <a href="https://val3dity.readthedocs.io/2.6.0/errors/">de volledige omschrijving van iedere code</a> in de documentatie van val3dity.</figcaption>
</figure>
