---
title: Databronnen
---

De kwaliteit en kenmerken van de 3DBAG hangen deels af van de brongegevens die we gebruiken: hoe beter de input, hoe beter de 3DBAG. Verscheidene van onze keuzes zijn ingegeven door de kenmerken van deze datasets. Om de 3DBAG te begrijpen, helpt het daarom om eerst naar de databronnen te kijken.

## AHN

Het [Actueel Hoogtebestand Nederland (AHN)](https://www.ahn.nl/) is de openbaar beschikbare hoogtedataset van Nederland. De data wordt ingewonnen met airborne laserscanning (LiDAR). Het AHN verschijnt in meerdere edities, maar voor de 3DBAG gebruiken we alleen edities vanaf AHN3. In de metadata van elke editie staan de inwinseizoenen, die vluchten uit het voorafgaande kalenderjaar kunnen bevatten. Officiële downloads van vlieglijnen zijn beschikbaar via de [AHN-dataroom](https://www.ahn.nl/dataroom).

| Editie | Inwinseizoenen | Datums in de gepubliceerde vlieglijnen |
| --- | --- | --- |
| AHN3 | 2014–2019 | 2013-12-20 tot 2019-03-28 |
| AHN4 | 2020–2022 | 2019-11-22 tot 2022-03-25 |
| AHN5 | 2023–2024 | 2022-12-13 tot 2024-03-26 |
| AHN6 | 2025–2026 | 2025-01-13 tot 2026-04-07 |

Voor de laatste paar 3DBAG-releases hebben we alle beschikbare AHN-edities in het reconstructieproces gebruikt. Dit is bedoeld om voor elk gebouw de best mogelijke 3D-reconstructie te garanderen. Als een gebouw is gewijzigd, krijgt de meest recente editie de voorkeur. Als een gebouw sinds de vroegste inwinning (AHN3) niet is veranderd, kiezen we de puntenwolk met de beste puntdekking. Dit verkleint de kans dat een gebouw kleine fouten bevat door grote gaten in de data (occlusies) in de puntenwolk. Het attribuut `b3_pw_bron` legt vast welke AHN-editie (AHN3–AHN6) is gebruikt om het model te reconstrueren. Daarnaast geeft het attribuut `b3_mutatie_ahn*_ahn*` aan of er tussen twee edities een significante wijziging in het gebouw is gedetecteerd.

Het [AHN-inwinningsprogramma](https://rapportage.hetwaterschapshuis.nl/wp-content/uploads/2026/03/hWh-begroting-2027-V1.0.pdf#page=29) plant voor 2027 nog meer AHN6-inwinning. De hierboven genoemde gepubliceerde vlieglijnen en seizoenen zijn gecontroleerd op 9 december 2026 en zijn gebruikt voor de laatste 3DBAG-release. Let op: wijzigingen, sloop of nieuwbouw die na de laatste lokale AHN-vlucht hebben plaatsgevonden, zijn niet terug te vinden in de puntenwolk of in de gereconstrueerde modellen.

De puntdichtheid is sinds de vroegste edities flink toegenomen: voor de meest recente editie, AHN6, geldt een minimum van 10 punten per vierkante meter. De puntdichtheid kan verschillen tussen gebouwen en zelfs binnen één gebouw. Ook kunnen er gaten in de puntenwolk voorkomen, veroorzaakt door occlusie door objecten, waterplassen op daken of de scanhoek. Het aantal beschikbare punten, de verdeling daarvan en de nauwkeurigheid van hun classificatie hebben een zeer grote invloed op de kwaliteit van de gereconstrueerde modellen. Deze informatie wordt vastgelegd in verschillende [attributen](../../schema/attributes/) in onze output. Concreet geeft `b3_puntdichtheid_ahn*` per editie de puntdichtheid in punten per vierkante meter binnen het BAG-polygoon, en `b3_nodata_fractie_ahn*` het aandeel van de voetafdruk zonder puntdata. Beide kijken alleen naar punten die als gebouw of grond zijn geclassificeerd.

## BAG

De [Basisregistratie Adressen en Gebouwen (BAG)](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bag) is de meest gedetailleerde, openbaar beschikbare dataset over gebouwen en adressen in Nederland. De BAG bevat gegevens over alle adressen en gebouwen in Nederland, zoals bouwjaar, oppervlakte, gebruik en registratiestatus. Een overzicht van de attributen van de BAG is te vinden in de [BAG-handleiding](https://imbag.github.io/praktijkhandleiding/attributen).

Gemeenten zijn de bronhouders van de BAG en verantwoordelijk voor de inwinning, het onderhoud en de kwaliteitsborging van de gegevens binnen hun grenzen. De dataset wordt regelmatig bijgewerkt wanneer nieuwe gebouwen worden geregistreerd, gebouwd of gesloopt. De gegevens van alle gemeenten samen worden gecentraliseerd en gepubliceerd door het Kadaster.

De BAG bevat verschillende soorten geometrische objecten. Voor de 3DBAG worden alleen de *panden* gebruikt. De polygonen in de BAG geven de omlijning van een gebouw weer, geprojecteerd van bovenaf (inclusief ondergrondse delen). Voor de elementen die in de BAG-geometrie worden opgenomen, gelden verschillende uitzonderingen. Dakoverstekken worden alleen opgenomen wanneer het bouwelementen zijn die daadwerkelijk een afgesloten en bruikbare binnenruimte creëren. Daarom worden dakoverstekken die geen bruikbare ruimte omsluiten, evenals dakranden, goten, overstekende dakranden, entree-overkappingen en vergelijkbare beschuttende constructies, niet opgenomen in de BAG-geometrie. Als bron voor de 3DBAG gebruiken we altijd de meest recente [BAG 2.0](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bag/bag-2.0-producten/bag-2.0-wat-is-er-veranderd) gegevens.

## BGT

De [Basisregistratie Grootschalige Topografie (BGT)](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bgt) is de basisregistratie voor grootschalige topografie van Nederland. De BGT levert gedetailleerde topografische informatie met een geometrische nauwkeurigheid van 30 cm of beter, waaronder wegen, water, terrein, gebouwen en andere objecten. De registratie wordt gezamenlijk onderhouden door gemeenten, provincies, waterschappen en Rijkswaterstaat.

De BGT bevat maaiveld- of voetafdrukgeometrie: de begrenzing van een gebouw waar het de grond raakt. Deze valt vaak samen met de BAG-geometrie. Bij gebouwen op kolommen of palen neemt de BGT bijvoorbeeld de voetafdruk van de kolommen mee wanneer deze constructief dragend zijn of het overstekende deel omsluiten. Meer details over de verschillen tussen BAG en BGT zijn [hier](https://geonovum.github.io/IMGeo-objectenhandboek/pand) te vinden.

In de 3DBAG-pipeline biedt BGT-data context en validatie voor gebouwvoetafdrukken, helpt het bij het detecteren van overbouw en verbetert het daarmee ons begrip van de omliggende topografie.

## TOP10NL

TOP10NL is een van de [TOPNL-datasets](https://www.kadaster.nl/zakelijk/producten/geo-informatie/topnl), die behoren tot de [Basisregistratie Topografie (BRT)](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/brt) van Nederland. TOP10NL kan op verschillende schalen worden gebruikt, van 1:5.000 tot 1:25.000. Het bevat verschillende objecttypen, waaronder gebouwen en hun functie. De TOPNL-data kunnen zowel als databron als voor achtergrondkaarten in visualisaties worden gebruikt.

Uit de TOP10NL gebruiken we alleen de gebouwen om kassen en grote warenhuizen onder de BAG-objecten te identificeren. Door hun glazen daken vormen kassen een probleem voor ons reconstructiealgoritme. Daarom modelleren we ze alleen in vereenvoudigde vorm.

## CBS

De [**Kerncijfers wijken en buurten**](https://opendata.cbs.nl) van het Centraal Bureau voor de Statistiek (CBS) leveren statistieken op buurtniveau, waaronder bevolkingsdichtheid, het aandeel meergezinswoningen en de gemiddelde afstand tot handel en horeca. De [**Wijk- en buurtkaart**](https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart) levert de buurtgrenzen die worden gebruikt om die cijfers aan BAG-panden te koppelen. Samen vormen ze invoerkenmerken voor het schatten van het aantal bouwlagen (`b3_bouwlagen`) per gebouw.

## Straat-lidar

De gemeente Amsterdam heeft private straat-lidar beschikbaar gesteld aan het 3DBAG-innovatieplatform. Deze levert gemeten plafondhoogtes voor onderdoorgangen, en de licentie is onbekend. Voor de hoogteschatting kunnen ook terreinhoogtes uit de 5 m digitale terreinmodellen van AHN5 en AHN6 worden gebruikt. De release-inventarisatie vermeldt deze bronnen wanneer ze bijdragen aan gemeten hoogtes. [Verwerking van straat-lidar](../release_notes/#overbouw)
