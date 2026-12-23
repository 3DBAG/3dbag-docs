---
title: Data sources
---

The quality and characteristics of the 3DBAG depend partly on the source data we use: the better the input, the better the 3DBAG. Several of our choices were driven by the characteristics of these datasets. To understand the 3DBAG, it therefore helps to look at its data sources first.

## AHN

The [National Height Model of the Netherlands (AHN)](https://www.ahn.nl/) is the openly available elevation dataset of the Netherlands. It is acquired through airborne laser scanning (LiDAR). AHN is published in several editions, but for the 3DBAG we only consider editions from AHN3 onwards. Each edition's metadata lists its acquisition seasons, which can include flights from the preceding calendar year. Official flight-line downloads are available from the [AHN data room](https://www.ahn.nl/dataroom).

| Edition | Acquisition seasons | Dates in the published flight lines |
| --- | --- | --- |
| AHN3 | 2014–2019 | 2013-12-20 to 2019-03-28 |
| AHN4 | 2020–2022 | 2019-11-22 to 2022-03-25 |
| AHN5 | 2023–2024 | 2022-12-13 to 2024-03-26 |
| AHN6 | 2025–2026 | 2025-01-13 to 2026-04-07 |

For the last few 3DBAG releases, we have used all available AHN editions in the reconstruction process. This is intended to guarantee the best possible 3D reconstruction for each building. If a building has been modified, the most recent edition is preferred. If a building has not changed since the earliest acquisition (AHN3), we pick the point cloud with the best point coverage. This reduces the odds that a building contains small errors due to large data gaps (occlusions) in the point cloud. The attribute `b3_pw_bron` records which AHN edition (AHN3–AHN6) was used to reconstruct the model. Additionally, the `b3_mutatie_ahn*_ahn*` attribute flags whether a significant change was detected in the building between two editions.

The [AHN acquisition programme](https://rapportage.hetwaterschapshuis.nl/wp-content/uploads/2026/03/hWh-begroting-2027-V1.0.pdf#page=29) schedules further AHN6 acquisition for 2027. The published flight lines and seasons above were checked on 9 December 2026 and were the ones used for the latest 3DBAG release. Note that modifications, demolitions or new buildings that postdate the latest local AHN flight are not reflected in the point cloud or in the reconstructed models.

Point density has increased substantially since the earliest editions: the most recent edition, AHN6, is specified at a minimum of 10 points per square meter. Point density can vary between buildings and even within a single building. Data gaps can also occur in the point cloud, caused by occlusion from objects, water ponds on roofs or the scan angle. The number of available points, their distribution and the accuracy of their classification have a very significant impact on the quality of the reconstructed models. This information is documented through several [attributes](../../schema/attributes/) in our output. Specifically, `b3_puntdichtheid_ahn*` gives the point density in points per square meter within the BAG polygon for each edition, and `b3_nodata_fractie_ahn*` gives the fraction of the footprint without point data. Both consider only points classified as building or ground.



## BAG

The [Register of Buildings and Addresses](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bag) (BAG) is the most detailed, openly available dataset on buildings and addresses in the Netherlands. It contains data on all addresses and buildings in the Netherlands, such as year of construction, surface area, usage and registration status. An overview of the attributes of the BAG can be found [in the BAG manual](https://imbag.github.io/praktijkhandleiding/attributen).

Municipalities are source holders of the BAG - they are responsible for the acquisition, maintenance and quality assurance of the data within their boundaries. The dataset is regularly updated as new buildings are registered, built or demolished. The data from all municipalities together are centralised and published by Kadaster.

The BAG contains several types of geometrical objects. For the 3DBAG, only the *buildings* are used. The polygons in the BAG represent the outline of a building projected from above (including underground parts). Several exceptions apply to the elements included in the BAG geometry. Roof overhangs are only included when they are building elements that create an actual enclosed and usable interior space. Consequently, roof overhangs that do not enclose usable space, as well as eaves, gutters, projecting roof edges, entrance canopies and similar sheltering structures, are not included in the BAG geometry. As the source for the 3DBAG, we always use the most recent [BAG 2.0](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bag/bag-2.0-producten/bag-2.0-wat-is-er-veranderd) data.

## BGT

The [Basisregistratie Grootschalige Topografie (BGT)](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/bgt) is the Key Register for Large-scale Topography of the Netherlands. It provides detailed topographic information with a geometric accuracy of 30 cm or better, covering roads, water bodies, terrain, buildings and other features. It is maintained jointly by municipalities, provinces, water boards and Rijkswaterstaat.

The BGT contains ground-level, or footprint, geometry: the boundary of a building where it meets the ground. This often coincides with the BAG geometry. For buildings on columns or stilts, for example, the BGT includes the columns' footprint when they are structurally load-bearing or enclose the overhanging section. More details on BAG and BGT differences can be found [here](https://geonovum.github.io/IMGeo-objectenhandboek/pand).

In the 3DBAG pipeline, BGT data provides context and validation for building footprints, helps detect building overhangs, and improves the understanding of the surrounding topography.



## TOP10NL

The TOP10NL is one of the [TOPNL datasets](https://www.kadaster.nl/zakelijk/producten/geo-informatie/topnl), which belong to the [Topographic Register](https://www.kadaster.nl/zakelijk/registraties/basisregistraties/brt) of the Netherlands. The TOP10NL can be used at various scales, ranging from 1:5,000 to 1:25,000. It models several object types, including buildings and their function. The TOPNL data can be used as a data source as well as for base maps in visualisations.

From the TOP10NL, we only use the buildings to identify greenhouses and large warehouses among the BAG objects. Because of their glass roofs, greenhouses are problematic for our reconstruction algorithm. Therefore, we only model them with a simplified shape.



## CBS

The [**Kerncijfers wijken en buurten**](https://opendata.cbs.nl) of Statistics Netherlands (CBS) provide neighbourhood-level statistics, including population density, the share of multi-family dwellings and the average distance to shops and hospitality. The [**Wijk- en buurtkaart**](https://www.cbs.nl/nl-nl/dossier/nederland-regionaal/geografische-data/wijk-en-buurtkaart) provides the neighbourhood boundaries used to join these figures to BAG buildings. Together they form input features for estimating the number of storeys (`b3_bouwlagen`) of each building.

## Street LiDAR

The City of Amsterdam contributed private street-level LiDAR to the 3DBAG Innovation Platform. It supplies measured ceiling heights for underpasses, and its licence is unknown. The height estimation can also use terrain elevations from the AHN5 and AHN6 5 m digital terrain models. The release inventory credits these sources when they contribute to measured heights. [Street-level LiDAR processing](../release_notes/#building-overhangs)

