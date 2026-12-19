---
title: Data Layers
---

![3dbag_layers](../images/3d_bag_layers_en.png)

The diagram above shows the relation between a building in the real world and how it is modelled in the 3DBAG.
The BAG models buildings with their largest extent as viewed from above. In practice this means a single 2D polygon per building, as it is displayed by the black polygon in the figure. Therefore, the **BAG polygon** may also include parts of the building that are below terrain level.

In order to create an accurate model of the <span style="color:#24a1c8ff">**above terrain**</span> parts of a building, we cut off the <span style="color:#ff0000ff">**below terrain**</span> parts from the BAG polygon. We only consider the parts above the terrain, because we do not have data on the 3D extent of the parts below the terrain.

From the parts above terrain we then generate the 3D models in LoD1.2, 1.3 and 2.2. In addition, the building footprint is provided as a LoD0 layer together with the building attributes.

:::note[b3_kas_warenhuis]
    In case of greenhouses and large warehouses we do not cut off any parts of the BAG model and take the polygon as is, and only generate an LoD1.1 blockmodel. Thus, such buildings only have an LoD1.1 model and are marked with the attribute value [`b3_kas_warenhuis`](../attributes/#b3_kas_warenhuis)` = true`.
:::

A BAG object (a *feature*) can have multiple geometry parts depending on the representation.

Some buildings have multiple disjoint parts above the terrain, while they are connected with an underground garage for instance. In such cases, the [`b3_pand_deel_id`](../attributes/#b3_pand_deel_id) can identify these parts within the same feature.

The figure below illustrates the relation between the **feature** and the various geometry parts <span style="color:#24a1c8ff">**above terrain**</span>.

<img src="/images_common/3d_bag_layers_reference.png" alt="3dbag_ref" width="100%" />


## Calculation of elevation values

Each building in the 3DBAG has one ground elevation (`b3_z_maaiveld`) and one or more roof elevations (`b3_z_dak_*`). All elevations are given in RD/NAP (EPSG:7408, part of EPSG:7415).

The ground elevation is determined as the 5th elevation percentile of all the AHN ground points that were found in a 4 meter radius around the BAG polygon of a building.

The roof elevations ([`b3_z_dak_*`](../attributes/#b3_z_dak_50p)) of a building are based on the most detailed reconstructed 3D model (LoD2.2). Per roof surface we always compute the 0th (minimum), 50th (median), 70th and 100th (maximum) percentiles. For instance [`b3_z_dak_50p`](../attributes/#b3_z_dak_50p) means the median elevation of the roof surface.

### Elevations in the layers
The building-level elevations are stored as attributes on the building layer (`building_multisurface_lod0`). The elevation of each roof surface is also stored on the individual surfaces in the `semantics` layer.

:::note[Elevation picking in the 3D webviewer]
    If you click on a building in our 3D webviewer, you'll notice an elevation value shown in the bottom left corner of the screen. This is the height of the building at the clicked location as measured from the base of the building, i.e. `b3_z_maaiveld` is already subtracted from this.
:::

:::note[2D layers]
    The 2D projection layers (`lod12`, `lod13` and `lod22`) are only available through the 2D webservices (WFS and WMS), see [Webservices](../../delivery/webservices/). The GeoPackage contains only 3D geometry.
:::

<!-- start layers (DO NOT REMOVE THIS MARKER AND DO NOT EDIT THE TEXT BELOW. SEE README.) -->
## `building_multisurface_lod0`

The LoD0 footprint (`MultiSurface`) of each building, with all attributes of the building. The column `cityobject_id` contains the BAG identificatie and can be used to join the layers. Attributes are stored in columns prefixed with `attribute__`.


## `buildingpart_solid_lod1_2`

The building parts at LoD1.2. The geometry of each surface is stored in `semantics`; `geometry_id` links a building part to its surfaces.


## `buildingpart_solid_lod1_3`

The building parts at LoD1.3. The geometry of each surface is stored in `semantics`; `geometry_id` links a building part to its surfaces.


## `buildingpart_solid_lod2_2`

The building parts at LoD2.2. The geometry of each surface is stored in `semantics`; `geometry_id` links a building part to its surfaces.


## `semantics`

One row per semantic surface of the 3D models, with the surface geometry, its type (`semantic_type`) and surface attributes (e.g. `b3_z_dak_50p` and `b3_hellingshoek`). `geometry_id` links a surface to its building part, and `primitive_ix`, `shell_ix` and `surface_ix` locate it within the solid.


## `cityobject_hierarchy`

Parent/child relations between city objects: each `Building` is linked to its `BuildingPart`s.


## `semantic_hierarchy`

Parent/child relations between semantic surfaces.

<!-- end layers (DO NOT REMOVE THIS MARKER) -->
