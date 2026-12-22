---
title: Data Layers
---

![3dbag_layers](../images/3d_bag_layers_en.png)

The diagram above shows the relation between a building in the real world and how it is modelled in the 3DBAG. The [BAG](../../overview/sources/#bag) models buildings based on their largest extent as viewed from above, including underground structures. Therefore, the **BAG polygon** may also include parts of the building that are below terrain level, as shown above.

In order to create an accurate model of the <span style="color:#24a1c8ff">**above terrain**</span> parts of a building, we cut off the <span style="color:#ff0000ff">**below terrain**</span> parts from the BAG polygon, based on the [AHN data](../overview/sources.md#ahn); if the BAG polygon overlaps with the AHN pointcloud data that is classified as "terrain" then the overlapping part it considered "below terrain" and it is cut off from the polygon.  

From the parts above terrain we then generate the 3D models in LoD1.2, 1.3 and 2.2. The building footprints are provided as a LoD0 layer in most formats or  in building_multisurface_lod0 layer in gpkg. Because of this cropping of below terrain areas the 3dbag footpring are no identical to the BAG polygons. 

:::note[b3_kas_warenhuis]
    In the case of greenhouses and large warehouses we do not cut off any parts of the BAG model; we take the polygon as is and only generate an LoD1.1 blockmodel (`b3_extrusie` = `lod11_fallback`). Thus, such buildings only have an LoD1.1 model. This model is available in all LoD layers of 3DBAG and is marked with the attribute value [`b3_kas_warenhuis`](../attributes/#b3_kas_warenhuis)` = true`.
:::

Buildings for which no 3D model could be generated (`b3_extrusie` = `skip`) are still included in the LoD0 layer, with only their footprint and attributes. The [`b3_extrusie`](../attributes/#b3_extrusie) attribute records which method was used for each building.

A BAG object (a *feature*) can have multiple geometry parts depending on the representation.

Some buildings have multiple disjoint parts above the terrain, while they are connected with an underground garage for instance. Each part is modelled as a separate `BuildingPart` with its own `cityobject_id`, linked to the `Building` that it belongs to.

The figure below illustrates the relation between the **feature** and the various geometry parts <span style="color:#24a1c8ff">**above terrain**</span>.

<img src="/images_common/3d_bag_layers_reference.png" alt="3dbag_ref" width="100%" />

## Overhangs

A building overhang (*overbouw*), such as a passageway under a building, is a part of a building that extends over open space at ground level.

Overhangs are derived from the difference between two source datasets: the [BAG](../../overview/sources/#bag) models the building's largest extent as seen from above, including overhanging parts, while the [BGT](../../overview/sources/#bgt) contains the ground-level footprint - the boundary of the building where it meets the ground. Where the BAG outline extends beyond the BGT footprint, the building spans open space at ground level.

The clearance beneath an overhang is measured with street-level lidar where available (in Amsterdam, provided by the City of Amsterdam); elsewhere a conservative estimate of 2.4 m is used. The attribute [`b3_overbouw_hoogtebron`](../attributes/#b3_overbouw_hoogtebron) records which source was used, [`b3_overbouw_betrouwbaarheidsscore`](../attributes/#b3_overbouw_betrouwbaarheidsscore) gives a confidence score for the estimated ceiling height, and [`b3_overbouw_is_doorgang`](../attributes/#b3_overbouw_is_doorgang) indicates whether the overhang is a passage with more than one exterior opening. At building level, [`b3_bevat_overbouw`](../attributes/#b3_bevat_overbouw) indicates whether a building has at least one overhang.

Overhangs are modelled in LoD2.2: the underside of an overhang is a semantic surface of type `OuterCeilingSurface`. They are not visible in the 2D layers, since those are projections of the roof surfaces, but they can be viewed through the semantic surfaces, for example by filtering the `semantics` layer on `semantic_type = 'OuterCeilingSurface'`.

![3dbag_layers](../images/3d_bag_overhangs_en.png)

## Calculation of elevation values

Each building in the 3DBAG has one ground elevation (`b3_z_maaiveld`) and one or more roof elevations (`b3_z_dak_*`). All elevations are given in RD/NAP (EPSG:7408, part of EPSG:7415).

The ground elevation is determined as the 5th elevation percentile of all the AHN ground points that were found in a 4 meter radius around the BAG polygon of a building.

The roof elevations ([`b3_z_dak_*`](../attributes/#b3_z_dak_50p)) of a building are based on the most detailed reconstructed 3D model (LoD2.2). Per roof surface we always compute the 0th (minimum), 50th (median), 70th and 100th (maximum) percentiles. For instance [`b3_z_dak_50p`](../attributes/#b3_z_dak_50p) means the median elevation of the roof surface.

:::note[Elevation picking in the 3D webviewer]
    If you click on a building in our 3D webviewer, you'll notice an elevation value shown in the bottom left corner of the screen. This is the height of the building at the clicked location as measured from the base of the building, i.e. `b3_z_maaiveld` is already subtracted from this.
:::
