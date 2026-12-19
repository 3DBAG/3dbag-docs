---
title: Wavefront OBJ
---

[Wavefront OBJ](http://paulbourke.net/dataformats/obj/) is an open data format for 3D graphics. It does not contain any attributes or semantics, only the 3D geometry of the building models. This format is primarily suitable for importing the 3DBAG geometries into 3D graphics applications or 3D CAD applications (this might require additional format conversion).

The OBJ files for the 3DBAG contain the 3D geometries only and [each 3D layer](../../schema/layers/) is stored in a separate file. Per tile there are three OBJ files, one for each LoD1.2,LoD 1.3 , LoD 2.2, compressed into a single ZIP file.

Note: In the newest release the OBJ output does not include material colours (no `.mtl` material file is provided). This is a known issue.

Note: To automatically download multiple 3DBAG tiles in OBJ format, please refer to [this script](https://github.com/3DBAG/3dbag-scripts/blob/main/tile_download.py).

## Blender

<figure>
  <a href="/images_common/blender.png">
    <img src="/images_common/blender.png" />
  </a>
  <figcaption>A portion of the 3DBAG data opened in Blender.</figcaption>
</figure>

OBJ files can be directly opened in Blender. Besides, there is also a [plugin for importing CityJSON files](https://github.com/cityjson/Up3date) into Blender.

The objects in the files use a real-world coordinate system. Therefore they have very large coordinates. When the file is imported into Blender, they are not centered around the origin (0, 0, 0) which causes the surfaces to flicker. Therefore, it is recommended to move the objects to the origin.

<figure>
  <a href="/images_common/blender2.png">
    <img src="/images_common/blender2.png" width="600" />
  </a>
</figure>

When importing the OBJ file, choose the option `Z Up`, so that the objects are correctly oriented. If you turn off the `Split by Object`, then all objects (the buildings) are imported as a single Blender object, which makes it easier to move the whole file content. After the import, you can focus the camera to the objects by selecting `Scene Collection` on the right of the screen, then pressing `.` on the numpad (the regular `.` on the keyboard does not work).

<figure>
  <a href="/images_common/blender3.png">
    <img src="/images_common/blender3.png" width="450" />
  </a>
</figure>

Then select the object (or all individual objects if you split them on import) and press `Tab` to open the *Edit Mode*. Then click on the small arrow that is marked in the screenshot above.

<figure>
  <a href="/images_common/blender4.png">
    <img src="/images_common/blender4.png" width="300" />
  </a>
</figure>

Then change the X and Y values to `0`. Press `.` on the numpad again to re-focus the camera on the model.
