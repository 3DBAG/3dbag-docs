---
title: Release-opmerkingen
---

## 2026.12.15

*Publicatiedatum: 23 december 2026*

🎄 Fijne feestdagen namens het 3DBAG-team! Onze nieuwste versie, v20261215, is nu beschikbaar.

Deze nieuwe versie van de 3DBAG bevat een aantal belangrijke verbeteringen. Dankzij het gebruik van de nieuwe AHN6-puntenwolk zijn de gebouwmodellen actueler. Daarnaast wordt overbouw nu gemodelleerd in de LoD2.2-geometrieën en is de website 3dbag.nl volledig vernieuwd. Ook is de geometrische validiteit sterk verbeterd en is het detailniveau verhoogd, waardoor onder andere dakkapellen beter worden weergegeven. Verder zijn er nieuwe attributen toegevoegd, zoals `b3_gebouwpositie`, waarmee onder meer onderscheid kan worden gemaakt tussen hoek- en tussenwoningen, en `b3_h_gebouw`, de hoogte van het gebouw, berekend door de maaiveldhoogte af te trekken van de maximale dakhoogte.

### Nieuwe service-endpoints

Vanaf deze release veranderen de endpoints van al onze services. De oude endpoints blijven beschikbaar tot <strong style="color:var(--sl-color-red)">31 januari 2027</strong>; daarna retourneren ze HTTP 410.

| Service | Oude endpoints (`v20250903`, <span style="color:var(--sl-color-red); font-size: smaller; font-style: italic;">vervalt na 31 januari 2027</span>) | Nieuwe endpoints (`latest` = `v20261215`) |
| --- | --- | --- |
| WFS | [~~https://data.3dbag.nl/api/BAG3D/wfs~~](https://data.3dbag.nl/api/BAG3D/wfs?service=WFS&request=GetCapabilities) | [https://api.3dbag.nl/latest/wfs](https://api.3dbag.nl/latest/wfs?service=WFS&request=GetCapabilities) |
| WMS | [~~https://data.3dbag.nl/api/BAG3D/wms~~](https://data.3dbag.nl/api/BAG3D/wms?service=WMS&request=GetCapabilities) | [https://api.3dbag.nl/latest/wms](https://api.3dbag.nl/latest/wms?service=WMS&request=GetCapabilities) |
| 3D Features API | [~~https://api.3dbag.nl~~](https://api.3dbag.nl) | [https://api.3dbag.nl/latest/features](https://api.3dbag.nl/latest/features) |

De transitieperiode van ongeveer een maand geldt voor elke release. In die periode blijven beide edities beschikbaar: de `latest`-endpoints leveren altijd de meest recente editie (`v20261215` vanaf deze release), terwijl de vorige editie (`v20250903`) bereikbaar blijft via de oude endpoints hierboven, die doorverwijzen naar het archief ervan.

We raden je aan de `latest`-endpoints in je toepassing alleen te gebruiken als je nieuwe releases wilt volgen, ook wanneer die breaking changes bevatten. Geef je de voorkeur aan een vaste versie voor stabiliteit, vervang dan `latest` door een editie-identificatie, bijvoorbeeld `v20261215`.

Werk je toepassing bij voordat de transitieperiode voorbij is. Wil je op de hoogte blijven van nieuwe releases, het uitfaseren van oudere releases en de bijbehorende transitieperiodes, abonneer je dan op onze [nieuwsbrief](../../contact/#mail--nieuwsbrief).

### 3DBAG Status

De [status.3dbag.nl](https://status.3dbag.nl) pagina geeft de huidige status van alle diensten weer en biedt aanvullende informatie over lopende incidenten.

### Overbouw

Van overbouw is sprake wanneer een deel van een gebouw boven de open ruimte op maaiveldniveau uitsteekt, bijvoorbeeld bij een onderdoorgang. We gebruiken de 2D BAG als bron data en daarmee ook hoe de BAG deze overbouw-situaties definieert: Dakoverstekken worden alleen meegenomen wanneer zij onderdeel zijn van het gebouw en daadwerkelijk een omsloten en bruikbare binnenruimte creëren. Dit betekent dat elementen zoals dakoverstekken, dakgoten, uitstekende dakranden, luifels boven entrees en vergelijkbare overkappingen niet worden opgenomen in de BAG-geometrie. Deze vallen daarmee buiten de scope van de 3DBAG-overbouw.

De 2D-geometrie van overbouw bepalen we aan de hand van het verschil tussen de dakomtrek uit de BAG en de voetafdruk op maaiveldniveau uit de BGT. Alleen in LoD 2.2 modelleren we overbouw. 

Voor het bepalen van de overbouwhoogte in de Amsterdam gebruiken we straatlidardata (mobile mapping vanuit een auto). Deze gegevens zijn beschikbaar gesteld door de gemeente Amsterdam, een van de partners van het 3DBAG-innovatieplatform. Voor de rest van Nederland hanteren we een conservatieve schatting van 2,4 meter op basis van een analyse op overbouw-situaties in Amsterdam, waarbij we aannemen dat de overbouw ten minste deze hoogte heeft. De bron van de overbouwhoogte (straatlidar of aanname) is als attribuut beschikbaar.

We nodigen bronhouders van straatlidardata uit om hun gegevens beschikbaar te stellen voor toekomstige versies van de 3DBAG. Zo kunnen we ook in andere delen van Nederland de overbouwhoogtes realistischer modelleren. Ben je bronhouder en heb je hier interesse in? Laat het ons weten via info@3dbag.nl.


### Compleetheid en Geometrische validiteit
Deze versie bevat 11 284 925 BAG-objecten, waarvan 11 044 912 met een 3D-model. De geometrische validiteit van de LoD2.2-geometrieën bedraagt 99,96% (CityJSON).

### Financiële support
Financiering door RVO, RIVM, Geonovum en het Kadaster heeft deze nieuwe 3DBAG release mogelijk gemaakt als onderdeel van het [3DBAG-innovatieplatform](https://innovation.3dbag.nl).
De functionaliteit voor de modellering van overbouw en de verbeteringen in de geometrische validiteit zijn mogelijk gemaakt door het Innovatiebudget Digitale Overheid 2025 en gerealiseerd in samenwerking met de partners van het 3DBAG-innovatieplatform.
De gemeente Amsterdam (ook partner van het 3DBAG-innovatieplatform) heeft straatniveau-lidardata ingekocht onder de voorwaarde dat het eigendom van deze data bij de gemeente blijft. Hierdoor kon de data worden ingezet voor dit innovatieproject. Dankzij aanvullende financiering door de gemeente Amsterdam kan het gebruik van straatlidar-data voor het modelleren van onderdoorgangen als standaardfunctionaliteit worden opgenomen in de 3DBAG-reconstructiepijplijn. Dit maakt het mogelijk dat in de toekomst ook andere organisaties straatniveau-lidardata kunnen gebruiken als invoer voor de reconstructie van onderdoorgangen.
### 3DBAG Status

In deze release introduceren we ook [status.3dbag.nl](https://status.3dbag.nl), een statuspagina die de huidige status van al onze diensten weergeeft en aanvullende informatie biedt over lopende incidenten.

### Tot slot

We maken 3DBAG volledig met [opensourcesoftware](https://github.com/3DBAG). Voor deze versie gebruikten we versie 1.1.0-beta-2 van onze software voor gebouwreconstructie [*roofer*](https://innovation.3dbag.nl/roofer/). Wil je de software van 3DBAG gebruiken of bijdragen aan 3DBAG? Je bent welkom in onze [Zulip-chat](https://3dbag.zulipchat.com).


#### Gewijzigd / Opgelost
+ De reconstructieparameters zijn aangepast om dakkapellen beter te herkennen en meer details weer te geven.
+ De geometrische geldigheid is verbeterd. val3dity meldt aanzienlijk minder fouten door niet-manifolde geometrieën, zelf-intersecties en niet-waterdichte objecten.
+ Fouten waardoor dakdelen soms een verkeerde en zelfs extreem hoge ligging kregen, zijn verholpen.
+ Het model voor het schatten van het aantal bouwlagen (`b3_bouwlagen`) is bijgewerkt.
+ De [structuur van de GPKG-bestanden](../../delivery/gpkg/) is aangepast.
+ De 3DBAG-API is sneller geworden.
+ De oppervlakteattributen voor dakvlakken met gaten zijn gecorrigeerd.
+ `b3_h_*` heet nu `b3_z_*` om duidelijk te maken dat het om hoogteliggingen gaat en niet om de hoogte van het gebouw zelf.
+ `on_footprint_edge` heet nu `b3_op_bag_lijnstuk` en is in de documentatie opgenomen.
+ De waarde `_LATEST_BUT_OUTDATED` van `b3_pw_selectie_reden` heet nu `_LATEST`.
+ De attributen `b3_dd_id`, `b3_pand_deel_id` en `labels`, die alleen in de GeoPackage-bestanden voorkwamen, zijn verwijderd.
+ Nieuwe service-endpoints: api.3dbag.nl/latest/wfs, https://api.3dbag.nl/latest/wms, en https://api.3dbag.nl/latest/features
+ Vorige releases zijn nu beschikbar via het domein archive.3dbag.nl in plaats van data.3dbag.nl. Zie de [donwload pagina](https://3bag.nl/nl/viewer?&download=archive). Oude links werken ook momenteel ook nog.

#### Toegevoegd
+ De gebouwmodellen zijn actueler dankzij het gebruik van AHN6 waar dat beschikbaar is (grofweg ten noorden van de Waal en Nijmegen).
    + Nieuwe attributen: `b3_mutatie_ahn5_ahn6`, `b3_nodata_fractie_ahn6`, `b3_nodata_radius_ahn6` en `b3_puntdichtheid_ahn6`.
+ Onderdoorgangen in LoD 2.2-gebouwen.
    + Nieuwe attributen: `b3_bevat_overbouw`, `b3_overbouw_betrouwbaarheidsscore`, `b3_overbouw_hoogtebron` en `b3_overbouw_is_doorgang`.
+ We filteren ondergrondse BAG-objecten uit de gegevens als er geen noemenswaardige overlap is met de bijbehorende BGT-geometrie.
+ Objecten waarvoor de puntenwolk onvoldoende gegevens bevat voor een 3D-reconstructie, zijn nu ook opgenomen. Ze bevatten alleen de LoD 0-grondvlakgeometrie.
+ Verbeteringen aan de viewer
    + De modernere, eenvoudigere gebruikersinterface laat meer schermruimte over voor de 3D-viewer.
    + Je kunt nu rechtstreeks in de 3D-viewer tegels selecteren om te downloaden.
    + Nieuwe adreszoekfunctie (geocoder)
        + De zoekfunctie gebruikt de PDOK Locatieserver.
        + Bij elk resultaat staat het type (gemeente, straat, woonplaats of postcode).
        + Je kunt zoeken op postcode en BAG-ID (het attribuut `identificatie`).
        + Als de zoekopdracht overeenkomt met een 3DBAG-object, licht dat object automatisch op.
    + Het informatiepaneel toont het adres van het pand en een link naar de BAG Viewer van het Kadaster voor meer informatie.
    + We gebruiken nu MapLibre met
        + terreinhoogtes op basis van de Mapterhorn-pijplijn en AHN-gegevens
        + een achtergrondkaart met vectortegels van OpenFreeMap
    + De onderkant van elk gebouw ligt nu op de juiste hoogte ten opzichte van het terrein.
+ Het nieuwe objectattribuut `b3_h_gebouw` wordt berekend als `b3_z_max - b3_z_maaiveld`. Hierbij is `b3_z_max` de hoogste waarde over alle dakvlakken.
+ Het nieuwe attribuut `b3_gebouwpositie` geeft aan hoe een gebouw ten opzichte van de omliggende gebouwen staat.
+ Het nieuwe attribuut `b3_aantal_vbo` geeft het aantal verblijfsobjecten (`vbo`) met een woonfunctie per BAG-pand.

#### Bekende problemen
+ De OBJ-bestanden bevatten geen materiaalkleuren.
+ `b3_aantal_vbo` telt alleen verblijfsobjecten met een woonfunctie.
+ `b3_overbouw_is_doorgang` is nog experimenteel en geeft niet altijd de juiste waarde.

## 2025.09.03

*Publicatiedatum: 09 september 2025*

Vandaag brengen we een nieuwe versie van 3DBAG uit. De belangrijkste toevoegingen zijn twee uitvoerformaten: [3D Tiles](https://www.ogc.org/standards/3dtiles/) voor webvisualisatie en [IFC](https://technical.buildingsmart.org/standards/ifc/ifc-schema-specifications/) voor BIM-gebruikers. Er zijn ook kleinere verbeteringen, zoals het nieuwe attribuut `b3_h_nok` voor de hoogteligging van de hoofdnok. In de documentatie vinden ontwikkelaars nu onder meer verwijzingen naar onze [3dbag-scripts](https://github.com/3DBAG/3dbag-scripts).

Ook achter de schermen hebben we de software [op veel punten verbeterd](https://github.com/3DBAG/3dbag-pipeline/releases/tag/2025.09.03). Daardoor kunnen we nieuwe versies van 3DBAG sneller en betrouwbaarder uitbrengen. Zo kunnen we met een [nieuw centraal attributenschema](https://github.com/3DBAG/3dbag-specs) voor alle uitvoerformaten dezelfde set attributen vastleggen en afdwingen. Uit dit schema genereren we ook automatisch de documentatie van de attributen. Zo blijft die correct en actueel zonder handmatige aanpassingen.

We maken 3DBAG volledig met [opensourcesoftware](https://github.com/3DBAG). Voor deze versie gebruikten we versie 1.0.0-beta-5 van onze software voor gebouwreconstructie [*roofer*](https://innovation.3dbag.nl/roofer/). Wil je de software van 3DBAG gebruiken of bijdragen aan 3DBAG? Je bent welkom in onze [Zulip-chat](https://3dbag.zulipchat.com).

Deze versie bevat 10 771 547 BAG-objecten met een 3D-gebouwmodel en is gefinancierd door het [3DBAG-innovatieplatform](https://innovation.3dbag.nl).

Speciale dank aan Amir Hakim voor zijn werk aan de IFC-export.

#### Gewijzigd / Opgelost
+ Het attribuut `b3_kwaliteitsindicator` is toegevoegd aan de CityJSON-uitvoer.
+ Het probleem waardoor `b3_kwaliteitsindicator` altijd de waarde `false` had, is verholpen.
+ Het attribuut `b3_succes` is verwijderd.
+ Extreem lage en negatieve dakhoogtes bij sommige gebouwen zijn gecorrigeerd.
+ Oplossingen voor de kaart waarop je tegels kunt downloaden
    + [De transparantie nam af bij het verschuiven van de kaart.](https://github.com/3DBAG/3dbag-viewer/issues/95)
    + De kaart opent nu in het midden van Nederland.
+ De [documentatie](../../schema/attributes/) heeft een nieuwe pagina over het attributenschema.

#### Toegevoegd
+ Nieuwe uitvoerformaten
    + [3D Tiles versie 1.1](../../delivery/webservices/#3d-tiles)
    + [IFC versie 4](../../delivery/ifc/)
+ Nieuwe attributen:
    + [`b3_h_nok`](../../schema/attributes/#b3_z_nok)
    + [`b3_n_nok`](../../schema/attributes/#b3_n_nok)
+ Het [gestructureerde attributenschema](https://github.com/3DBAG/3dbag-specs/blob/master/resources/attributes.json) wordt gebruikt om 3DBAG en de documentatie te genereren.
+ Op de downloadpagina staat bij de metadata nu een lijst van ontbrekende BAG-objecten.
+ De documentatie bevat nu verwijzingen naar 3dbag-scripts en beschrijvingen van de nieuwe exportformaten IFC en 3D Tiles.

#### Bekende problemen
+ In de uitvoer ontbreken 397 512 BAG-objecten zonder 3D-model. Meestal ontbreken daarvoor voldoende hoogtegegevens.
+ Bij de berekening van `b3_opp_dak_*` en `b3_opp_grond` wordt geen rekening gehouden met gaten in de polygoon.
+ In de GPKG-uitvoer zijn de datum- en tijdattributen van de BAG opgeslagen als tekst.

## 2024.12.16

*Publicatiedatum: 20 december 2024*

Vanaf deze versie gebruiken we ook de AHN5-puntenwolk als bron voor 3DBAG. Daarmee hebben we de gebouwen in het noordwesten, westen en zuiden van Nederland bijgewerkt. Er zijn enkele nieuwe attributen. De CityJSON-uitvoer bevat nu ook BAG-objecten waarvoor we door een gebrek aan hoogtegegevens of om een andere reden geen 3D-model konden reconstrueren. De reden kun je afleiden uit de objectattributen.

Dit is de eerste versie van 3DBAG die we met de verbeterde verwerkingspijplijn hebben gemaakt. Een WaU-subsidie van het [Kadaster](https://www.kadaster.nl) maakte deze verbeteringen mogelijk. Dankzij deze aanpassingen kunnen we 3DBAG ook in de toekomst blijven bijwerken. Al onze software is [open source](https://github.com/3DBAG).

Deze versie bevat 10 796 210 BAG-objecten met een 3D-gebouwmodel en is gefinancierd door het [3DBAG-innovatieplatform](https://innovation.3dbag.nl).

#### Gewijzigd / Opgelost
+ Het probleem waardoor `b3_azimut` en `b3_hellingshoek` voor veel gebouwen de waarde `null` hadden, is verholpen.
+ Het attribuut `b3_reconstructie_onvolledig` is vervangen door `b3_extrusie` en `b3_pw_onvoldoende`.
+ Voor de berekening van `b3_rmse_*` gebruiken we nu alle AHN-gebouwpunten in plaats van alleen de punten op dakvlakken.
+ Gebouwen met een grondvlak groter dan 30 000 m² en zeer complexe gebouwen met meer dan 900 dakvlakken reconstrueren we alleen nog in LoD1.1.


#### Toegevoegd
+ De attributen `b3_azimut` en `b3_hellingshoek` zijn nu ook beschikbaar in CityJSON.
+ De CityJSON-uitvoer bevat alle gebouwen, ook die zonder 3D-model.
+ Nieuwe attributen:
    + [`b3_n_vlakken`](../../schema/attributes/#b3_n_vlakken)
    + [`b3_is_glas_dak`](../../schema/attributes/#b3_is_glas_dak)
    + [`b3_extrusie`](../../schema/attributes/#b3_extrusie)
    + [`b3_succes`](../../schema/attributes/)
    + [`b3_mutatie_ahn4_ahn5`](../../schema/attributes/#b3_mutatie_ahn4_ahn5)
    + [`b3_puntdichtheid_ahn5`](../../schema/attributes/#b3_puntdichtheid_ahn5)
    + [`b3_nodata_fractie_ahn5`](../../schema/attributes/#b3_nodata_fractie_ahn5)
    + [`b3_nodata_radius_ahn5`](../../schema/attributes/#b3_nodata_radius_ahn5)
    + [`b3_pw_onvoldoende`](../../schema/attributes/#b3_pw_onvoldoende)


#### Bekende problemen
+ In de GPKG-uitvoer zijn de datum- en tijdattributen van de BAG opgeslagen als tekst.
+ Een klein aantal getrianguleerde gebouwen in de OBJ-uitvoer vertoont grote pieken.
+ Het attribuut `b3_kwaliteitsindicator` ontbreekt in de CityJSON-uitvoer.

## 2024.04.20 – bèta

*Publicatiedatum: 25 april 2024*

__Patch voor versie 2024.02.28__

Deze versie verhelpt enkele problemen uit de vorige versie. Het aantal ontbrekende gebouwen is sterk afgenomen. Met 10 413 738 gereconstrueerde gebouwen is dit de grootste versie van 3DBAG tot nu toe. Ook hebben we een probleem met het attribuut `b3_bouwlagen` bij gebouwen met een negatieve minimale dakhoogte verholpen.

#### Gewijzigd / Opgelost
+ Bij gebouwen met een negatieve minimale dakhoogte had `b3_bouwlagen` de waarde `null`. Dit is verholpen.
+ Er ontbreken 40 842 gebouwen minder dan in de vorige versie.

#### Bekende problemen
+ In de GPKG-uitvoer zijn de datum- en tijdattributen van de BAG opgeslagen als tekst.
+ De attributen `b3_kwaliteitsindicator`, `b3_azimut` en `b3_hellingshoek` ontbreken in de CityJSON-uitvoer.

## 2024.02.28 – bèta

*Publicatiedatum: 28 februari 2024*

De belangrijkste toevoeging is het attribuut `b3_bouwlagen`, dat een schatting geeft van het aantal bouwlagen van een gebouw. We hebben het [werk van Ellie Roy](https://repository.tudelft.nl/islandora/object/uuid%3A6de4255c-ab2b-49c2-a282-ed779de092a1) hiervoor aangepast en geïntegreerd in de verwerkingspijplijn van 3DBAG. Voorlopig geven we alleen schattingen tot en met vijf bouwlagen, omdat het model bij hogere gebouwen minder nauwkeurig is. Door beperkingen in de gebruikte gebouwkenmerken ontbreken ook voor sommige lagere gebouwen nog schattingen. Die komen in een volgende versie beschikbaar.

Hieronder vind je ook de overige toevoegingen en foutcorrecties.

#### Gewijzigd / Opgelost
+ De BAG-brongegevens zijn bijgewerkt. Zie de [metadata](https://3dbag.nl/nl/download#metadata) voor meer informatie.
+ We corrigeren polygonen met dubbele hoekpunten vóór de triangulatie. Daardoor ontbreken er aanzienlijk minder vlakken in de OBJ-uitvoer en de 3D-viewer.
+ De semantische labels voor grond- en dakvlakken in OBJ en GPKG zijn gecorrigeerd (attribuut `labels`).
+ De CityJSON-uitvoer is bijgewerkt naar CityJSON v2.0.
+ Het metadataobject in CityJSON bevat nu de gegevens van `PointOfContact`, het versienummer van 3DBAG (`version`) en een link naar het volledige metadatabestand.
+ Aan de herkomstinformatie in de metadata zijn verwerkingsstappen (`processStep`) toegevoegd.
+ De URL-structuur voor downloads is gewijzigd.

#### Toegevoegd
+ Nieuw attribuut [`b3_bouwlagen`](../../schema/attributes/#b3_bouwlagen)
+ Nieuw attribuut [`b3_kwaliteitsindicator`](../../schema/attributes/#b3_kwaliteitsindicator)
+ Nieuw attribuut [`b3_azimut`](../../schema/attributes/#b3_azimut)
+ Nieuw attribuut [`b3_hellingshoek`](../../schema/attributes/#b3_hellingshoek)
+ De tegelindex is nu als FlatGeobuf-bestand beschikbaar op de downloadpagina.
+ Het [kwaliteitsdashboard](https://3dbag.nl/dashboard) geeft een analyse van verschillende kwaliteitsaspecten van deze versie.
+ Op de downloadpagina staan nu ook eerdere versies van 3DBAG, vanaf versie 2023.10.08.

#### Bekende problemen
+ In de GPKG-uitvoer zijn de datum- en tijdattributen van de BAG opgeslagen als tekst.
+ Bij gebouwen met een negatieve minimale dakhoogte heeft `b3_bouwlagen` de waarde `null`.
+ De attributen `b3_kwaliteitsindicator`, `b3_azimut` en `b3_hellingshoek` ontbreken in de CityJSON-uitvoer.
+ In de 2D-laag van de GPKG-uitvoer ontbreken mogelijk attributen voor de tegels 9/500/596, 7/528/608 en 7/384/496.

## 2023.10.08 – bèta

*Publicatiedatum: 18 oktober 2023*

De belangrijkste wijzigingen zijn nieuwe attributen met oppervlakteschattingen voor onder meer scheidingsmuren, buitenmuren, daken en vloeren, en een experimentele REST-API op [`api.3dbag.nl`](https://api.3dbag.nl). De nieuwe API levert de volledige 3D-geometrie en alle attributen in het [CityJSONFeatures-formaat](https://www.cityjson.org/specs/2.0.0/#text-sequences-and-streaming-with-cityjsonfeature). De WFS- en WMS-API’s blijven ook beschikbaar.

Deze versie verhelpt ook een aantal fouten. Hieronder vind je alle details.

#### Gewijzigd / Opgelost

+ De BAG-brongegevens zijn bijgewerkt. Zie de [metadata](https://3dbag.nl/nl/download#metadata) voor meer informatie.
+ [Een fout](https://geoforum.nl/t/discrepancies-between-3d-bag-version-21-09-8-and-the-ahn3-dataset/8513/4?u=ylannl) in het attribuut `b3_mutatie_ahn3_ahn4` door een probleem met de AHN3-brontegels is verholpen. Dit betrof slechts een klein aantal gebouwen.
+ Gebouwen op basis van overlappende BAG-polygonen worden beter weergegeven.
+ Dubbele objecten in de GPKG-dump zijn verwijderd.
+ De 3D-lagen van de GPKG-bestanden bevatten weer semantische labels voor vlakken. Het attribuut heet nu `labels` en heette voorheen `semantic_values`.
+ Het oude API-eindpunt `https://data.3dbag.nl/api/BAG3D_v2` is verwijderd.

#### Toegevoegd

+ De nieuwe 3D-API op [`api.3dbag.nl`](https://api.3dbag.nl) levert [CityJSONFeatures](https://www.cityjson.org/specs/2.0.0/#text-sequences-and-streaming-with-cityjsonfeature) met 3D-geometrie. Deze bètaversie voldoet nog niet aan de OGC-standaarden. We streven ernaar om daar in een volgende versie aan te voldoen.
+ Het attribuut `b3_bag_bag_overlap` geeft de oppervlakte van de overlap tussen BAG-polygonen in m².
+ De volgende attributen zijn toegevoegd in een project dat de Rijksdienst voor Ondernemend Nederland (RVO) financierde. We hebben een methode geïmplementeerd om per 3DBAG-gebouw het volume en de oppervlakten van muren, daken en beganegrondvloeren te berekenen. Bij muren onderscheiden we vlakken die in contact staan met de buitenlucht (`buitenmuur`) en vlakken waarvoor dat niet geldt (`scheidingsmuur`). Dit was het lastigste onderdeel van het project, omdat we de geometrie moesten bepalen van de muurdelen die een gebouw deelt met een ander 3DBAG-gebouw. Alle berekeningen zijn gebaseerd op de LoD2.2-geometrieën. De oppervlakten betreffen alleen de bovengrondse delen, omdat we voor ondergrondse delen geen hoogtegegevens hebben.
    + `b3_opp_grond`
    + `b3_opp_dak_plat`
    + `b3_opp_dak_schuin`
    + `b3_opp_scheidingsmuur`
    + `b3_opp_buitenmuur`

#### Bekende problemen
+ In de GPKG-uitvoer zijn de datum- en tijdattributen van de BAG opgeslagen als tekst.
+ In de GPKG-bestanden van de tegels `9/336/672` en `8/560/352` ontbreken lagen.
+ De volgende tegels ontbreken volledig: `7/480/912`, `8/488/560`, `9/476/592`, `10/498/592`, `8/720/344`, `9/424/692`, `10/364/472`, `7/672/192`, `8/256/536`, `7/544/720`, `9/1000/1068`, `9/1000/1072`.
+ Minder dan 1% van de 3D-modellen heeft een ongeldige geometrie.

## 2023.08.09 – bèta

*Publicatiedatum: 9 augustus 2023*

__Patch voor versie 2023.06.22__

In versie 2023.06.22 van 3DBAG weken de waarden van de attributen `h_dak_min`, `h_dak_50p`, `h_dak_70p` en `h_dak_max` in GPKG en WFS 15 meter af. Deze versie verhelpt die fout.

#### Gewijzigd / Opgelost
+ De afwijking van 15 meter in de attributen `h_dak_min`, `h_dak_50p`, `h_dak_70p` en `h_dak_max` van dakdelen in GPKG en WFS is gecorrigeerd.

## 2023.06.22 – bèta

*Publicatiedatum: 22 juni 2023*

Dit is de derde openbare bètaversie van 3DBAG. Sinds de tweede versie is er enige tijd verstreken. Het kost ons naast onze drukke banen behoorlijk wat werk om 3DBAG goed te onderhouden en bij te werken. Gelukkig hebben we financiering van de ERC gekregen om 3DBAG duurzaam te kunnen onderhouden en doorontwikkelen. Dit is de eerste van drie versies die de ERC financiert en een eerste stap naar een stabiele, open 3DBAG-dienst. Het doet ons veel plezier dat zoveel mensen 3DBAG gebruiken voor hun bedrijf, onderzoek of hobbyprojecten. We blijven ons inzetten om 3DBAG ook in de toekomst als open dataset te onderhouden.

[Het team achter 3DBAG](../group/) is veranderd. Sommige teamleden hebben een andere baan gevonden. Anderen werken nu aan 3DBAG vanuit [3DGI](https://3dgi.xyz), een spin-off van de onderzoeksgroep [tudelft3d](https://3d.bk.tudelft.nl/). Ook hebben we een [nieuw teamlid](http://3d.bk.tudelft.nl/gstavropoulou) verwelkomd.

De grootste technische verandering is het gebruik van de AHN4-puntenwolk, die tussen 2020 en 2022 is ingewonnen. De gebouwmodellen zijn daardoor veel actueler dan in de vorige versie, die volledig op AHN3 was gebaseerd (ingewonnen vanaf 2014). We combineren AHN3 en AHN4 op een slimme manier. In AHN4 ontdekten we namelijk kwaliteitsproblemen die een klein maar relevant deel van de gebouwen raken. Daarom kiezen onze algoritmen per gebouw automatisch de beste beschikbare puntenwolk. Daarbij kijken ze vooral naar de dekking van het dakoppervlak met AHN-punten en *in het bijzonder* naar grote gaten in die dekking. AHN3 komt alleen in aanmerking als het gebouw ten opzichte van AHN4 niet is veranderd. Voor ongeveer 8,5% van de gebouwen gebruiken we AHN3, voor de rest AHN4.

Ook de viewer en de downloadpagina zijn veranderd. Bij het openen van de website brengt de viewer je naar een willekeurig gekozen bezienswaardigheid. Je kunt nu alle 3DBAG-attributen in de viewer bekijken. Op de downloadpagina staat een metadatabestand voor de hele dataset, inclusief de herkomst van de gegevens. Op verzoek van verschillende gebruikers hebben we de PostgreSQL-dump vervangen door één groot GPKG-bestand.

Achter de schermen hebben we *veel werk* verzet om de automatische verwerkingspijplijn voor gebouwreconstructie helemaal opnieuw op te bouwen. Zo kunnen we voortaan op betrouwbare wijze nieuwe versies van 3DBAG maken. Voor gebruikers is het voordeel al merkbaar. Er ontbreken veel minder gebouwen dan in eerdere versies. We blijven de pijplijn en onze interne werkprocessen verder verbeteren.

Deze versie bevat een recordaantal van 10 383 384 gebouwen. Ook de geometrische geldigheid volgens val3dity bereikt een record. Van de LoD2.2-geometrieën is 99,15% geldig, tegenover 98,25% in de vorige versie.

Bedankt dat je 3DBAG gebruikt! Je kunt zoals altijd onze [feedbackformulieren](https://forms.gle/NZg83heXM75pAmfVA) invullen. We lezen alle e-mails die we op info@3dbag.nl ontvangen.

-- Het 3DBAG-team

#### Update 11-07-2023
* We hebben de 3D Tiles opnieuw gegenereerd om weergaveproblemen in de 3DBAG-viewer te verhelpen. Zo stond de markering van zoekresultaten soms op de verkeerde plek.

#### Toegevoegd

+ De identificatie van het panddeel (`pand_deel_id`) is toegevoegd aan de 3D-lagen. Voorheen stond die alleen in de 2D-lagen.
+ Reconstructiealgoritme
    + Het algoritme kiest per gebouw automatisch de meest geschikte puntenwolk voor de reconstructie (AHN3 of AHN4).
    + De oppervlakten van gebouwen worden nu berekend en opgenomen in de uitvoer.
    + De berekeningsmethode voor hoogteattributen van dakdelen is gewijzigd.
+ Op de downloadpagina staat nu een metadatabestand met informatie over de huidige versie, waaronder de versies van de gebruikte bronbestanden en software. Het bestand bundelt informatie die voorheen over verschillende formaten verspreid was.
+ 3DBAG-viewer
    + De viewer opent bij een willekeurig gekozen bezienswaardigheid.
    + Je kunt alle attributen rechtstreeks in de viewer bekijken.
    + Klik op een attribuutnaam in de tabel om naar de bijbehorende uitleg in de documentatie te gaan.
    + De achtergrondkaart is bijgewerkt naar Luchtfoto Actueel.
+ Nieuwe kwaliteitsattributen geven informatie over de automatische selectie van de puntenwolk.
+ 3DGI is toegevoegd aan de bronvermelding.
+ Volg het nieuwe [Twitter-account van 3DBAG](https://twitter.com/3D_BAG) voor updates en andere aankondigingen.
+ De WMS/WFS-laag `tiles` bevat SHA-256-hashes voor de downloadbare bestanden.
+ De WMS/WFS-laag `tiles` bevat een downloadlink voor elk formaat.
+ Alle gegevensformaten worden uitgebreider getest. De resultaten staan in de WMS/WFS-laag `tiles`.

#### Gewijzigd / Opgelost

+ De vectorgegevens zijn bijgewerkt naar de versies van 5 juni 2023 (TOP10NL) en 8 juni 2023 (BAG).
+ De brongegevens voor de puntenwolken zijn bijgewerkt. We gebruiken nu AHN3 en AHN4.
+ Dankzij de vernieuwde verwerkingspijplijn ontbreken er aanzienlijk minder gebouwen.
+ De geometrische geldigheid is verbeterd. Nu is 99,15% van de gebouwen geometrisch geldig.
+ De downloads hebben een nieuwe tegelindeling.
+ De bestandsnamen zijn gewijzigd.
+ Het versienummer van 3DBAG bestaat nu uit een volledige datum. Voorheen combineerden we een datum met een volgnummer.
+ Alle attributen die specifiek zijn voor 3DBAG beginnen nu met `b3_`.
+ De PostgreSQL-dump is vervangen door één groot GPKG-bestand, gecomprimeerd als [seek-optimized ZIP (SOZip)](https://gdal.org/programs/sozip.html#sozip).
+ Verbeteringen aan het reconstructiealgoritme
    + Een nieuwe methode detecteert overlap tussen gebouwen en zorgt ervoor dat elk punt in het overlappende gebied aan slechts één gebouw wordt toegewezen.
    + De drempelwaarden voor het laten samenvallen van punten (snapping) zijn verfijnd om de geometrische geldigheid te verbeteren.
    + Diverse kleine verbeteringen.
+ De laag `ondergrond` is verwijderd.
+ De WFS/WMS-naamruimte is gewijzigd van `BAG3D_v2` in `BAG3D`.
+ Wijzigingen in de attributen:

| v21.09                          |v2023.06 (release) |
|---------------------------------|------------------------|
| gid                             |- |
| fid                             |- |
| pand_deel_id                    |b3_pand_deel_id |
| dd_id                           |b3_dd_id |
| -                               |tijdstipregistratie |
| -                               |eindregistratie |
| h_maaiveld                      |b3_h_maaiveld |
| dak_type                        |b3_dak_type |
| pw_datum                        |b3_pw_datum |
| pw_actueel                      |- |
| pw_bron                         |b3_pw_bron |
| reconstructie_methode           |- |
| versie_methode                  |- |
| kas_warenhuis                   |b3_kas_warenhuis |
| ondergronds_type                |- |
| reconstruction_skipped          |b3_reconstructie_onvolledig |
| lod11_replace                   |- |
| h_dak_min                       |b3_h_dak_min |
| h_dak_50p                       |b3_h_dak_50p |
| h_dak_70p                       |b3_h_dak_70p |
| h_dak_max                       |b3_h_dak_max |
| val3dity_codes_lod12            |b3_val3dity_lod12 |
| val3dity_codes_lod13            |b3_val3dity_lod13 |
| val3dity_codes_lod22            |b3_val3dity_lod22 |
| semantics_values                | - |
| rmse_lod12                      |b3_rmse_lod12 |
| rmse_lod13                      |b3_rmse_lod13 |
| rmse_lod22                      |b3_rmse_lod22 |
| rn                              |- |
| -                               |b3_mutatie_ahn3_ahn4 |
| -                               |b3_nodata_fractie_ahn3 |
| -                               |b3_nodata_fractie_ahn4 |
| -                               |b3_nodata_radius_ahn3 |
| -                               |b3_nodata_radius_ahn4 |
| -                               |b3_pw_selectie_reden |
| -                               |b3_puntdichtheid_ahn3 |
| -                               |b3_puntdichtheid_ahn4 |
| -                               |b3_volume_lod12 |
| -                               |b3_volume_lod13 |
| -                               |b3_volume_lod22 |

#### Bekende problemen
+ In de GPKG-uitvoer zijn de datum- en tijdattributen van de BAG opgeslagen als tekst.
+ Op de downloadpagina ontbreken de tegels `7/1008/656`, `8/720/344` en `9/1000/1068`. In de 3DBAG-viewer ontbreken mogelijk nog andere tegels.
+ Minder dan 1% van de 3D-modellen heeft een ongeldige geometrie.
+ In de WMS/WFS-lagen ontbreken enkele attributen.
+ De GPKG-dump bevat een klein aantal dubbele objecten.
+ De GPKG-bestanden bevatten onjuiste hoogteattributen (`b3_h_*`).

## 21.09.8 – bèta

*Publicatiedatum: 29 september 2021*

Dit is de tweede openbare bètaversie van de vernieuwde 3DBAG. Voordat we de wijzigingen toelichten, willen we iedereen bedanken die de eerste versie heeft gedownload en gebruikt. Het is inspirerend om te zien hoe mensen uit allerlei vakgebieden 3DBAG toepassen in hun werk! Zie ook onze nieuwe pagina [In de media](../media/). Bijzondere dank aan iedereen die onze feedbackformulieren heeft ingevuld of op een andere manier heeft gereageerd. We waarderen dat enorm!

Voor deze tweede versie hebben we ons vooral gericht op de kwaliteit en verspreiding van de gegevens. Het aandeel geometrisch geldige 3D-modellen is gestegen van ongeveer 89% naar 98,25%. Op verzoek van verschillende gebruikers leveren we de 3D-geometrieën nu ook zonder triangulatie. Deze wijzigingen maken het makkelijker om de modellen in andere software te gebruiken. Hieronder lichten we deze en andere wijzigingen toe.

Deze versie van 3DBAG bevat 9 692 978 gebouwen. Dat is 7,72% minder dan in de BAG, vooral doordat de brongegevens verouderd of om andere redenen ontoereikend zijn. We hopen binnenkort een versie op basis van het actuelere AHN4 uit te brengen. Deze versie is nog gebaseerd op AHN3.

Bedankt dat je 3DBAG gebruikt!

#### Toegevoegd

+ De identificatie van het panddeel (`pand_deel_id`) is toegevoegd aan de 3D-lagen. Voorheen stond die alleen in de 2D-lagen.
+ De nieuwe laag `ondergrond` bevat de delen van gebouwpolygonen die tijdens de reconstructie zijn afgesneden omdat ze als maaiveld zijn herkend.

#### Gewijzigd / Opgelost

+ De brongegevens (BAG, BGT en TOP10NL) zijn bijgewerkt naar de versies van 7 september 2021.
+ De 3D-geometrieën in CityJSON, GeoPackage en PostgreSQL zijn **niet meer getrianguleerd**. In OBJ blijven ze getrianguleerd.
+ De CityJSON-export is herschreven.
    - Semantische vlakken van het type `WallSurface` hebben een nieuw booleaans attribuut `on_footprint`. Dit geeft aan of de muur op de rand van het grondvlak ligt.
    - Elk object bevat nu het oorspronkelijke BAG-grondvlak.
    - De ID’s van CityObjects zijn nu gebaseerd op het BAG-attribuut `identificatie`.
+ Verbeteringen aan het reconstructiealgoritme
    + Een nieuwe stap op basis van triangulatie laat vrijwel samenvallende hoekpunten in de 2D-dakindeling samenvallen (snapping). Zo verwijderen we dubbele en bijna dubbele punten zonder topologische problemen te introduceren. Dit verhelpt onder meer pieken door ongeldige coördinaten en ontbrekende vlakken in de uiteindelijke 3D-modellen. Volgens onze controle met [val3dity](https://github.com/tudelft3d/val3dity) is nu meer dan 98% van de geometrieën geldig, tegenover 89% in de vorige versie.
    + Voor pixels zonder waarde in het hoogteveld dat we bij de optimalisatie gebruiken, passen we nu interpolatie op basis van naburige pixels toe. Elke lege pixel krijgt de laagste waarde uit zijn omgeving (momenteel binnen een straal van 10 cm). Dit moet het aantal onterechte dunne verticale ‘schermen’ in de gebouwmodellen verminderen. Sommige komen nog voor.
    + Diverse kleinere foutcorrecties en verbeteringen.

+ In OBJ-bestanden gebruiken we de BAG-ID (`identificatie`) als object-ID in plaats van een volgnummer.
+ Gewijzigde attribuutnamen:

| Van                     | Naar                     |
|-------------------------|------------------------|
| _lod11_replace          | lod11_replace          |
| _semantics_values       | semantics_values       |
| _tile_id                | tile_id                |
| _reconstruction_skipped | reconstruction_skipped |
| _t_run                  | q_t_run                |
| _roofplane_cnt          | q_roofplane_cnt        |
| _data_area              | q_data_area            |
| _nodata_area            | q_nodata_area          |
| _data_coverage          | q_data_coverage        |
| _roof_pt_cnt            | q_roof_pt_cnt          |
| _wall_pt_cnt            | q_wall_pt_cnt          |
| _unsegmented_pt_cnt     | q_unsegmented_pt_cnt   |
| _pc2m_error_hist        | q_pc2m_error_hist      |
| _m2pc_error_hist        | q_m2pc_error_hist      |
| _m2pc_error_max         | q_m2pc_error_max       |
| _rmse                   | q_rmse                 |

+ De nummering van dakdelen (`dd_id`) begint nu bij 0. Voorheen begon die bij 1.
+ De waarde `could not detect` van het attribuut `dak_type` is gewijzigd in `no planes`.
+ In GPKG blijft de object-ID (`fid`) in de laag `pand` behouden, zodat je de andere lagen via `fid` kunt koppelen.
+ Dubbele objecten in de uitvoer zijn verwijderd.
+ De export van 3D Tiles en de weergave ervan in de viewer zijn verbeterd.

#### Bekende problemen
+ In sommige gebouwmodellen komen nog kunstmatige verticale ‘schermen’ voor.
+ Van de gebouwen is 1,75% geometrisch ongeldig. Aan het attribuut `val3dity_codes` kun je zien om welke gebouwen het gaat.
+ De volgende tegels ontbreken in alle downloadformaten: 10, 41, 42, 117, 143, 228, 301, 381, 776, 1485, 1876, 2178, 2333, 2436, 2511, 2662, 2713, 5158, 5186, 5228, 6813, 7364. In de 3D-viewer ontbreken mogelijk nog andere tegels.
+ Bij gebouwen met een gedetecteerd dakvlak dat tot onder `h_maaiveld` reikt, kan de geometrie zichzelf doorsnijden.
+ De geometrie van gebouwen met glazen daken is mogelijk onnauwkeurig.
+ Als de oorspronkelijke BAG-grondvlakken overlappen, kunnen de 3D-geometrieën elkaar doorsnijden.
+ CityJSON-bestanden kunnen dubbele hoekpunten bevatten.

## 21.03.1 – bèta

*Publicatiedatum: 26 maart 2021*

#### Toegevoegd

+ Een geheel nieuwe 3D-viewer.
+ Meerdere detailniveaus (LoD1.2, LoD1.3 en LoD2.2).
+ Alle detailniveaus zijn beschikbaar in 2D en 3D. De 3D-modellen zijn getrianguleerd.
+ Dankzij de nieuwe reconstructiemethode berekenen we de hoogte nauwkeuriger.
+ We verwijderen ondergrondse en zwevende gebouwen en snijden ondergrondse delen van de modellen af. Daarvoor verwijderen we de ondergrondse delen uit de oorspronkelijke BAG-grondvlakken.
+ Validatie van de 3D-modellen met val3dity is geïntegreerd in de verwerking.
+ De gegevensformaten OBJ en CityJSON.
+ Volledig herziene documentatie.
+ Via een formulier kun je problemen met afzonderlijke gebouwen melden en algemene feedback geven.

#### Gewijzigd

+ Je kunt de gegevens per tegel downloaden. Alleen de PostgreSQL-back-up is uitsluitend voor heel Nederland beschikbaar.
+ We zijn overgestapt op BAG 2.0.
+ Vrijwel alle attributen zijn gewijzigd. Door de nieuwe reconstructiemethode is ook de betekenis van de hoogtepercentielen `h_dak` veranderd. Voor de maaiveldhoogte hadden we voorheen meerdere percentielen. Nu is er één waarde voor `h_maaiveld`.
+ Alle URL’s zijn gewijzigd.
+ De contactgegevens zijn bijgewerkt.

#### Verwijderd

+ Het CSV-formaat.

#### Bekende problemen

+ Sommige gebouwen vertonen een piek. Dit is een grote afwijking in de geometrie door één hoekpunt met een onjuiste coördinaat (alleen bij 3D-modellen).
+ Sommige gebouwen zijn geometrisch ongeldig, bijvoorbeeld doordat een vlak ontbreekt. Dit kun je aflezen aan het attribuut `val3dity_codes` (alleen bij 3D-modellen).
+ De volgende tegels ontbreken in alle formaten: 6, 8, 10, 20, 42, 50, 51, 52, 53, 57, 309, 736, 1389, 2178, 3647. Daarnaast ontbreken de volgende tegels in CityJSON: 19, 251, 298, 365, 381, 702, 1051, 1812, 2535, 2700, 2962, 2996, 3173, 3324, 3381, 3796, 4248, 4511, 4615, 4729, 5316, 5411, 6237, 6690, 6986, 7290, 7470, 7597, 8061.
